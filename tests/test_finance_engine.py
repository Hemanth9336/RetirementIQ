"""Verify the deterministic engine without importing the HTTP application."""

import json
from decimal import Decimal
from pathlib import Path

import pytest

from backend.finance import Inputs, annual_growth_projection, compare, project

FIXTURES = json.loads(
    (Path(__file__).parent / "fixtures" / "financial-calculation-reference.json").read_text(encoding="utf-8")
)


@pytest.mark.parametrize("case", FIXTURES["success_cases"], ids=lambda case: case["id"])
def test_pure_engine_matches_independent_fixture(case):
    inputs = Inputs(**{
        field: Decimal(value) if isinstance(value, str) else value
        for field, value in case["input"].items()
    })
    result = project(inputs)
    assert {field: result[field] for field in case["expected"]} == case["expected"]
    balances = annual_growth_projection(inputs)
    assert len(balances) == inputs.retirement_age_years - inputs.current_age_years
    if balances:
        assert balances[-1] == case["expected"]["projected_corpus_inr"]


@pytest.mark.parametrize(("savings", "contribution", "rate", "expected"), [
    ("100000", "1000", "0", ("112000.00", "124000.00")),
    ("100000", "0", "-0.10", ("90000.00", "81000.00")),
    ("100000", "0", "0.10", ("110000.00", "121000.00")),
])
def test_annual_growth_matches_whole_year_reference(savings, contribution, rate, expected):
    inputs = Inputs(58, 60, Decimal(savings), Decimal(contribution), Decimal(0), Decimal(rate), Decimal(0))
    assert annual_growth_projection(inputs) == expected


def test_independent_variants_at_zero_return():
    inputs = Inputs(58, 60, Decimal("1000"), Decimal("100"), Decimal("10"), Decimal("0"), Decimal("0"))
    early = compare(inputs, "retirement_age_years", 58, include_annual=True)
    high = compare(inputs, "monthly_contribution_inr", Decimal("200"), include_annual=True)
    low = compare(inputs, "monthly_contribution_inr", Decimal("0"), include_annual=True)
    assert early["variant"]["annual_projection_inr"] == ()
    assert early["variant"]["projected_corpus_inr"] == "1000.00"
    assert high["variant"]["annual_projection_inr"] == ("3400.00", "5800.00")
    assert low["variant"]["annual_projection_inr"] == ("1000.00", "1000.00")
    assert early["baseline"] == high["baseline"] == low["baseline"]
    assert inputs.monthly_contribution_inr == Decimal("100")
    assert project(inputs)["projected_corpus_inr"] == "3400.00"
