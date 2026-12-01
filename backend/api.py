"""Versioned guest routes and dependency-free health probes."""

from collections.abc import Callable
from decimal import Decimal
from typing import Annotated, Literal

from fastapi import APIRouter, Query
from pydantic import AfterValidator, BaseModel, ConfigDict, Field, ValidationInfo, field_validator
from pydantic_core import PydanticCustomError

from backend.errors import ErrorEnvelope
from backend.finance import DECIMAL_LIMITS, MAX_AGE, MIN_AGE, Inputs, annual_growth_projection, compare, project

API_PREFIX = "/api/v1"
PROJECTION_PATH = "/projections"
COMPARISON_PATH = "/scenario-comparisons"
GUEST_POST_PATHS = frozenset(API_PREFIX + path for path in (PROJECTION_PATH, COMPARISON_PATH))
ERROR_RESPONSES = {status: {"model": ErrorEnvelope} for status in (400, 413, 422, 429, 500)}
guest_router = APIRouter(tags=["Guest projections"])
health_router = APIRouter(tags=["Health"])

Money = Annotated[str, Field(pattern=r"^(0|[1-9][0-9]{0,9})(\.[0-9]{1,2})?$")]
Rate = Annotated[str, Field(pattern=r"^-?(0|[1-9][0-9]*)(\.[0-9]{1,6})?$", max_length=12)]
Age = Annotated[int, Field(ge=MIN_AGE, le=MAX_AGE)]


def within_bounds(field: str) -> Callable[[str], str]:
    low, high, _ = DECIMAL_LIMITS[field]

    def validate(value: str) -> str:
        if not low <= Decimal(value) <= high:
            raise PydanticCustomError("financial_range", "Use a value within the supported range.")
        return value

    return validate


Savings = Annotated[Money, AfterValidator(within_bounds("existing_savings_inr"))]
Contribution = Annotated[Money, AfterValidator(within_bounds("monthly_contribution_inr"))]
Expenses = Annotated[Money, AfterValidator(within_bounds("monthly_expenses_today_inr"))]
AnnualReturn = Annotated[Rate, AfterValidator(within_bounds("annual_return"))]
AnnualInflation = Annotated[Rate, AfterValidator(within_bounds("annual_inflation"))]
UnsignedResult = Annotated[str, Field(pattern=r"^(0|[1-9][0-9]*)\.[0-9]{2}$")]
SignedResult = Annotated[str, Field(pattern=r"^-?(0|[1-9][0-9]*)\.[0-9]{2}$")]
MonthlyRateResult = Annotated[str, Field(pattern=r"^-?0\.[0-9]{12}$")]


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class ProjectionInput(StrictModel):
    current_age_years: Age
    retirement_age_years: Age
    existing_savings_inr: Savings
    monthly_contribution_inr: Contribution
    monthly_expenses_today_inr: Expenses
    annual_return: AnnualReturn
    annual_inflation: AnnualInflation

    @field_validator("retirement_age_years")
    @classmethod
    def validate_retirement_age(cls, value: int, info: ValidationInfo) -> int:
        current_age = info.data.get("current_age_years")
        if current_age is not None and value < current_age:
            raise PydanticCustomError("age_order", "Retirement age must be at least current age.")
        return value

    def to_domain(self) -> Inputs:
        values = self.model_dump()
        return Inputs(**{
            field: value if isinstance(value, int) else Decimal(value)
            for field, value in values.items()
        })


class RetirementAgeChange(StrictModel):
    field: Literal["retirement_age_years"]
    value: Age


class ContributionChange(StrictModel):
    field: Literal["monthly_contribution_inr"]
    value: Contribution


class InflationChange(StrictModel):
    field: Literal["annual_inflation"]
    value: AnnualInflation


ScenarioChange = RetirementAgeChange | ContributionChange | InflationChange


class ComparisonInput(StrictModel):
    baseline: ProjectionInput
    change: Annotated[ScenarioChange, Field(discriminator="field")]

    @field_validator("change")
    @classmethod
    def validate_change(cls, change: ScenarioChange, info: ValidationInfo) -> ScenarioChange:
        baseline = info.data.get("baseline")
        if baseline is None:
            return change
        if isinstance(change, RetirementAgeChange) and change.value < baseline.current_age_years:
            raise PydanticCustomError("scenario_age_order", "Retirement age must be at least current age.")
        if Decimal(change.value) == Decimal(getattr(baseline, change.field)):
            raise PydanticCustomError("scenario_unchanged", "Choose a value different from the baseline.")
        return change


class Projection(StrictModel):
    calculation_version: Annotated[str, Field(max_length=64)]
    currency: Literal["INR"]
    money_basis: Literal["nominal_at_retirement"]
    retirement_age_years: Age
    years_to_retirement: Annotated[int, Field(ge=0, le=MAX_AGE - MIN_AGE)]
    months_to_retirement: Annotated[int, Field(ge=0, le=12 * (MAX_AGE - MIN_AGE))]
    monthly_effective_return: MonthlyRateResult
    projected_corpus_inr: UnsignedResult
    monthly_expenses_at_retirement_inr: UnsignedResult
    annual_expenses_at_retirement_inr: UnsignedResult
    required_corpus_inr: UnsignedResult
    funding_ratio_percent: UnsignedResult | None
    shortfall_inr: UnsignedResult
    net_funding_position_inr: SignedResult
    funding_status: Literal["shortfall", "surplus", "balanced_to_paise", "zero_target"]


class AnnualProjection(Projection):
    annual_projection_inr: Annotated[tuple[UnsignedResult, ...], Field(max_length=MAX_AGE - MIN_AGE)]
    annual_projection_basis: Literal["nominal_at_each_year_end"]


class ProjectionDetails(AnnualProjection):
    assumptions: tuple[str, ...]
    limitations: tuple[str, ...]


class Comparison(StrictModel):
    baseline: Projection
    variant: Projection
    changed_field: Literal["retirement_age_years", "monthly_contribution_inr", "annual_inflation"]
    same_retirement_horizon: bool


class AnnualComparison(Comparison):
    baseline: AnnualProjection
    variant: AnnualProjection


class Live(BaseModel):
    status: Literal["live"]


class Ready(BaseModel):
    status: Literal["ready"]


@guest_router.post(
    PROJECTION_PATH,
    response_model=Projection | ProjectionDetails,
    responses=ERROR_RESPONSES,
    summary="Calculate a stateless guest retirement projection",
    description="Amounts in the baseline result are nominal at retirement. Request annual details for a"
    " year-end series and methodology notes. Expenses submitted in the profile are in today's INR.",
)
def run_projection(
    payload: ProjectionInput,
    detail: Annotated[Literal["annual"] | None, Query(description="Include annual balances and methodology notes.")] = None,
):
    inputs = payload.to_domain()
    result = project(inputs)
    if detail is None:
        return result
    return {
        **result,
        "annual_projection_inr": annual_growth_projection(inputs),
        "annual_projection_basis": "nominal_at_each_year_end",
        "assumptions": (
            "Contributions enter at month-end and stay constant in nominal INR.",
            "Annual investment return and pre-retirement inflation are constant.",
        ),
        "limitations": (
            "The 25-times-annual-expenses target is a simplified heuristic.",
            "Taxes, fees, pensions, market volatility and retirement drawdown are excluded.",
        ),
    }


@guest_router.post(
    COMPARISON_PATH,
    response_model=Comparison | AnnualComparison,
    responses=ERROR_RESPONSES,
    summary="Compare a baseline with one stateless scenario change",
    description="Change one retirement age, monthly contribution, or inflation assumption. Results are"
    " nominal at their respective retirement dates. Annual details are available on request.",
)
def run_comparison(
    payload: ComparisonInput,
    detail: Annotated[Literal["annual"] | None, Query(description="Include year-end balances for both runs.")] = None,
):
    baseline = payload.baseline.to_domain()
    change = payload.change
    value = change.value if isinstance(change.value, int) else Decimal(change.value)
    return compare(baseline, change.field, value, include_annual=detail == "annual")


@health_router.get("/health/live", response_model=Live)
def liveness():
    return {"status": "live"}


@health_router.get("/health/ready", response_model=Ready)
def readiness():
    return {"status": "ready"}
