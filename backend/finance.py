"""Deterministic retirement arithmetic with no application dependencies."""

from dataclasses import dataclass, replace
from decimal import Context, Decimal, ROUND_HALF_EVEN, localcontext

VERSION = "baseline-25x-v1"
PAISE = Decimal("0.01")
MIN_AGE, MAX_AGE = 18, 100
DECIMAL_LIMITS = {
    "existing_savings_inr": (Decimal("0"), Decimal("1000000000"), 2),
    "monthly_contribution_inr": (Decimal("0"), Decimal("100000000"), 2),
    "monthly_expenses_today_inr": (Decimal("0"), Decimal("100000000"), 2),
    "annual_return": (Decimal("-0.90"), Decimal("0.30"), 6),
    "annual_inflation": (Decimal("-0.10"), Decimal("0.25"), 6),
}


@dataclass(frozen=True)
class Inputs:
    current_age_years: int
    retirement_age_years: int
    existing_savings_inr: Decimal
    monthly_contribution_inr: Decimal
    monthly_expenses_today_inr: Decimal
    annual_return: Decimal
    annual_inflation: Decimal

    def __post_init__(self):
        for field in ("current_age_years", "retirement_age_years"):
            value = getattr(self, field)
            if type(value) is not int or not MIN_AGE <= value <= MAX_AGE:
                raise ValueError(field)
        if self.retirement_age_years < self.current_age_years:
            raise ValueError("retirement_age_years")
        for field, (low, high, scale) in DECIMAL_LIMITS.items():
            value = getattr(self, field)
            if not isinstance(value, Decimal) or not value.is_finite():
                raise ValueError(field)
            if not low <= value <= high or value.as_tuple().exponent < -scale:
                raise ValueError(field)


def _monthly_growth(inputs: Inputs) -> Decimal:
    return (1 + inputs.annual_return) ** (Decimal(1) / 12)


def _advance_year(balance: Decimal, growth: Decimal, contribution: Decimal) -> Decimal:
    for _ in range(12):
        balance = balance * growth + contribution
    return balance


def annual_growth_projection(inputs: Inputs) -> tuple[str, ...]:
    """Return nominal year-end corpus amounts in INR, starting at year one."""
    with localcontext(Context(prec=65, rounding=ROUND_HALF_EVEN)):
        growth = _monthly_growth(inputs)
        balance = inputs.existing_savings_inr
        balances = []
        for _ in range(inputs.retirement_age_years - inputs.current_age_years):
            balance = _advance_year(balance, growth, inputs.monthly_contribution_inr)
            amount = balance.quantize(PAISE)
            balances.append(format(amount if amount else amount.copy_abs(), "f"))
        return tuple(balances)


def project(inputs: Inputs) -> dict[str, str | int | None]:
    with localcontext(Context(prec=65, rounding=ROUND_HALF_EVEN)):

        def rounded(value: Decimal, quantum: Decimal = PAISE) -> str:
            amount = value.quantize(quantum)
            return format(amount if amount else amount.copy_abs(), "f")

        years = inputs.retirement_age_years - inputs.current_age_years
        months = years * 12
        growth = _monthly_growth(inputs)
        balance = inputs.existing_savings_inr
        for _ in range(years):
            balance = _advance_year(balance, growth, inputs.monthly_contribution_inr)
        monthly_expenses = inputs.monthly_expenses_today_inr * (1 + inputs.annual_inflation) ** years
        annual_expenses = monthly_expenses * 12
        target = annual_expenses * 25
        position = balance - target
        if not target:
            status = "zero_target"
        elif not position.quantize(PAISE):
            status = "balanced_to_paise"
        else:
            status = "surplus" if position > 0 else "shortfall"

        return {
            "calculation_version": VERSION,
            "currency": "INR",
            "money_basis": "nominal_at_retirement",
            "retirement_age_years": inputs.retirement_age_years,
            "years_to_retirement": years,
            "months_to_retirement": months,
            "monthly_effective_return": rounded(growth - 1, Decimal("0.000000000001")),
            "projected_corpus_inr": rounded(balance),
            "monthly_expenses_at_retirement_inr": rounded(monthly_expenses),
            "annual_expenses_at_retirement_inr": rounded(annual_expenses),
            "required_corpus_inr": rounded(target),
            "funding_ratio_percent": rounded(balance * 100 / target) if target else None,
            "shortfall_inr": rounded(max(Decimal(0), -position)),
            "net_funding_position_inr": rounded(position),
            "funding_status": status,
        }


def compare(
    baseline: Inputs, field: str, value: int | Decimal, *, include_annual: bool = False,
) -> dict:
    if field not in {"retirement_age_years", "monthly_contribution_inr", "annual_inflation"}:
        raise ValueError(field)
    if getattr(baseline, field) == value:
        raise ValueError(field)
    variant = replace(baseline, **{field: value})
    baseline_result = dict[str, object](project(baseline))
    variant_result = dict[str, object](project(variant))
    if include_annual:
        for result, inputs in ((baseline_result, baseline), (variant_result, variant)):
            result["annual_projection_inr"] = annual_growth_projection(inputs)
            result["annual_projection_basis"] = "nominal_at_each_year_end"
    return {
        "baseline": baseline_result,
        "variant": variant_result,
        "changed_field": field,
        "same_retirement_horizon": baseline.retirement_age_years == variant.retirement_age_years,
    }
