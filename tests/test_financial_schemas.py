"""Schema and guest API validation using synthetic inputs."""

from decimal import Decimal

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from backend.api import ComparisonInput, Projection, ProjectionInput
from backend.main import app

BASELINE = {
    "current_age_years": 26,
    "retirement_age_years": 60,
    "existing_savings_inr": "500000",
    "monthly_contribution_inr": "15000",
    "monthly_expenses_today_inr": "35000",
    "annual_return": "0.10",
    "annual_inflation": "0.06",
}
PROJECTIONS = "/api/v1/projections"
COMPARISONS = "/api/v1/scenario-comparisons"


@pytest.mark.parametrize("annual_return", ["-0.90", "0", "0.30"])
def test_inclusive_limits_and_zero_horizon(annual_return):
    payload = {
        **BASELINE,
        "current_age_years": 100,
        "retirement_age_years": 100,
        "existing_savings_inr": "1000000000.00",
        "monthly_contribution_inr": "100000000.00",
        "monthly_expenses_today_inr": "100000000.00",
        "annual_return": annual_return,
        "annual_inflation": "-0.100000",
    }
    assert ProjectionInput.model_validate(payload).to_domain().annual_return == Decimal(annual_return)
    with TestClient(app) as client:
        response = client.post(PROJECTIONS, json=payload)
    assert response.status_code == 200
    result = Projection.model_validate(response.json())
    assert result.months_to_retirement == 0
    assert result.projected_corpus_inr == "1000000000.00"


@pytest.mark.parametrize(("field", "value", "code"), [
    ("current_age_years", True, "INVALID_FIELD"),
    ("current_age_years", 17, "OUT_OF_RANGE"),
    ("retirement_age_years", 25, "AGE_ORDER"),
    ("existing_savings_inr", "-1", "INVALID_FIELD"),
    ("existing_savings_inr", "1000000000.01", "OUT_OF_RANGE"),
    ("monthly_contribution_inr", "100000000.01", "OUT_OF_RANGE"),
    ("monthly_expenses_today_inr", "0.001", "INVALID_FIELD"),
    ("annual_return", "-0.900001", "OUT_OF_RANGE"),
    ("annual_return", "NaN", "INVALID_FIELD"),
    ("annual_inflation", "Infinity", "INVALID_FIELD"),
    ("annual_inflation", "0.250001", "OUT_OF_RANGE"),
    ("annual_inflation", 0.06, "INVALID_FIELD"),
])
def test_invalid_fields_fail_in_pydantic_and_api(field, value, code):
    payload = {**BASELINE, field: value}
    with pytest.raises(ValidationError) as raised:
        ProjectionInput.model_validate(payload)
    assert raised.value.errors()[0]["loc"] == (field,)
    with TestClient(app) as client:
        response = client.post(PROJECTIONS, json=payload)
    assert response.status_code == 422
    error = response.json()["error"]
    assert error["code"] == "VALIDATION_FAILED"
    assert error["request_id"] == response.headers["x-request-id"]
    assert error["fields"][0]["path"] == f"/{field}"
    assert error["fields"][0]["code"] == code


def test_missing_unsupported_and_malformed_input():
    payload = {**BASELINE, "extra-private-marker": "private-value", "life_expectancy_years": 90}
    del payload["annual_return"]
    with TestClient(app) as client:
        rejected = client.post(PROJECTIONS, json=payload)
        malformed = client.post(PROJECTIONS, content="{", headers={"Content-Type": "application/json"})
    assert rejected.status_code == 422
    fields = {(item["path"], item["code"]) for item in rejected.json()["error"]["fields"]}
    assert fields == {("/annual_return", "REQUIRED_FIELD"), ("/", "UNSUPPORTED_FIELD")}
    assert all(item not in rejected.text for item in ("extra-private-marker", "private-value", "life_expectancy_years"))
    assert malformed.status_code == 400
    assert malformed.json()["error"]["code"] == "MALFORMED_REQUEST"


@pytest.mark.parametrize(("field", "value", "code"), [
    ("retirement_age_years", 25, "AGE_ORDER"),
    ("monthly_contribution_inr", "15000.00", "NO_SCENARIO_CHANGE"),
    ("annual_inflation", "-0.100001", "OUT_OF_RANGE"),
])
def test_comparison_checks_change_before_calculation(field, value, code):
    payload = {"baseline": BASELINE, "change": {"field": field, "value": value}}
    with pytest.raises(ValidationError):
        ComparisonInput.model_validate(payload)
    with TestClient(app) as client:
        rejected = client.post(COMPARISONS, json=payload)
    assert rejected.status_code == 422
    error = rejected.json()["error"]["fields"][0]
    assert (error["path"], error["code"]) == ("/change/value", code)


@pytest.mark.parametrize(("field", "value"), [
    ("projected_corpus_inr", "42.0"),
    ("shortfall_inr", "-0.01"),
    ("monthly_effective_return", "0.001"),
    ("funding_ratio_percent", 100.00),
])
def test_response_schema_enforces_units_and_wire_precision(field, value):
    with TestClient(app) as client:
        response = client.post(PROJECTIONS, json=BASELINE)
    assert response.status_code == 200
    Projection.model_validate(response.json())
    with pytest.raises(ValidationError) as raised:
        Projection.model_validate({**response.json(), field: value})
    assert raised.value.errors()[0]["loc"] == (field,)
