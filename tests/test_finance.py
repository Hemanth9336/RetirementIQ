import json
from decimal import Decimal
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from backend.finance import Inputs, project
from backend.main import app

FIXTURES = json.loads(
    (Path(__file__).parent / "fixtures" / "financial-calculation-reference.json").read_text(encoding="utf-8")
)
client = TestClient(app)


@pytest.mark.parametrize("case", FIXTURES["success_cases"], ids=lambda case: case["id"])
def test_financial_reference(case):
    inputs = Inputs(**{
        key: Decimal(value) if isinstance(value, str) else value
        for key, value in case["input"].items()
    })
    result = project(inputs)
    assert result == project(inputs)
    assert {key: result[key] for key in case["expected"]} == case["expected"]
    response = client.post("/api/v1/projections", json=case["input"])
    assert response.status_code == 200
    assert response.json() == result


@pytest.mark.parametrize("case", FIXTURES["invalid_cases"], ids=lambda case: case["id"])
def test_invalid_financial_inputs(case):
    response = client.post("/api/v1/projections", json=case["input"])
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "VALIDATION_FAILED"
    assert response.headers["cache-control"] == "no-store"


def test_comparison_keeps_baseline_and_omits_cross_date_delta():
    inputs = FIXTURES["success_cases"][0]["input"]
    ref = client.post("/api/v1/projections", json=inputs).json()
    change = {"field": "retirement_age_years", "value": 61}
    response = client.post("/api/v1/scenario-comparisons", json={"baseline": inputs, "change": change})
    assert response.status_code == 200
    result = response.json()
    assert result["baseline"] == ref
    assert result["variant"]["retirement_age_years"] == 61
    assert not result["same_retirement_horizon"]
    assert not any("delta" in key for key in result)
    change["value"] = 60
    assert client.post("/api/v1/scenario-comparisons", json={"baseline": inputs, "change": change}).status_code == 422


def test_half_even_and_negative_return_with_contributions():
    inputs = Inputs(59, 60, Decimal("0"), Decimal("0.10"), Decimal("0.10"), Decimal("0"), Decimal("0.05"))
    assert project(inputs)["monthly_expenses_at_retirement_inr"] == "0.10"
    negative = Inputs(59, 60, Decimal("10000"), Decimal("100"), Decimal("1000"), Decimal("-0.10"), Decimal("0"))
    result = project(negative)
    assert Decimal(result["projected_corpus_inr"]) > Decimal("9000")
    assert Decimal(result["projected_corpus_inr"]) < Decimal("10200")


def test_health_and_deferred_routes():
    assert client.get("/health/live").json() == {"status": "live"}
    assert client.get("/health/ready").json() == {"status": "ready"}
    assert client.get("/api/v1/scenarios").status_code == 404
    assert client.post("/api/v1/ai/explanations", json={}).status_code == 404


def test_bounded_input_and_safe_errors():
    response = client.post("/api/v1/projections", json={"oversized": "X" * 9000})
    assert response.status_code == 413
    response = client.post("/api/v1/projections", content="{invalid", headers={"Content-Type": "application/json"})
    assert response.status_code == 400
    response = client.post("/api/v1/projections", json={"private-marker": "fictional"})
    assert "private-marker" not in response.text
