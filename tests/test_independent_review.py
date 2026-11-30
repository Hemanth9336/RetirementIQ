"""Independent closed-form oracle and guest contract regression checks."""

import copy
import json
import re
from decimal import Context, Decimal, ROUND_HALF_EVEN, localcontext
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from backend import main
from backend.finance import Inputs, project

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = json.loads((ROOT / "tests/fixtures/financial-calculation-reference.json").read_text(encoding="utf-8"))
CONTRACT = json.loads((ROOT / "docs/openapi.json").read_text(encoding="utf-8"))
SAMPLE = FIXTURES["success_cases"][0]["input"]
PROJECTIONS = "/api/v1/projections"
COMPARISONS = "/api/v1/scenario-comparisons"


def reference(data):
    """Calculate with annual powers and a closed-form ordinary annuity."""
    with localcontext(Context(prec=100, rounding=ROUND_HALF_EVEN)):
        years = data["retirement_age_years"] - data["current_age_years"]
        savings, contribution, expense, annual_return, inflation = map(
            Decimal, (data[key] for key in (
                "existing_savings_inr", "monthly_contribution_inr", "monthly_expenses_today_inr",
                "annual_return", "annual_inflation",
            ))
        )
        annual_growth = 1 + annual_return
        monthly_rate = (annual_growth.ln() / 12).exp() - 1
        growth = annual_growth ** years
        deposits = contribution * ((growth - 1) / monthly_rate if monthly_rate else 12 * years)
        corpus = savings * growth + deposits
        future_expense = expense * (1 + inflation) ** years
        target = 300 * future_expense
        deficit = max(Decimal(0), target - corpus)

        def render(value, quantum="0.01"):
            rounded = value.quantize(Decimal(quantum))
            return format(rounded if rounded else rounded.copy_abs(), "f")

        return {
            "years_to_retirement": years,
            "months_to_retirement": years * 12,
            "monthly_effective_return": render(monthly_rate, "0.000000000001"),
            "monthly_expenses_at_retirement_inr": render(future_expense),
            "annual_expenses_at_retirement_inr": render(12 * future_expense),
            "projected_corpus_inr": render(corpus),
            "required_corpus_inr": render(target),
            "shortfall_inr": render(deficit),
            "net_funding_position_inr": render(corpus - target),
            "funding_ratio_percent": render(100 * corpus / target) if target else None,
        }


ADDITIONAL = [
    {"annual_return": "0.000001"},
    {"annual_return": "-0.000001"},
    {"annual_return": "-0.90"},
    {"monthly_expenses_today_inr": "0.10", "annual_inflation": "0.05", "retirement_age_years": 27},
    {"monthly_expenses_today_inr": "0.30", "annual_inflation": "0.05", "retirement_age_years": 27},
    {"retirement_age_years": 26, "annual_return": "-0.90"},
]


@pytest.mark.parametrize("data", [case["input"] for case in FIXTURES["success_cases"]]
                         + [{**SAMPLE, **values} for values in ADDITIONAL])
def test_closed_form_oracle(data):
    expected = reference(data)
    actual = project(Inputs(**{key: Decimal(value) if isinstance(value, str) else value
                              for key, value in data.items()}))
    assert {key: actual[key] for key in expected} == expected


@pytest.fixture
def review_client(monkeypatch):
    from collections import deque
    monkeypatch.setattr(main, "recent_requests", deque())
    return TestClient(main.app)


def assert_contract(schema, value):
    """Check JSON types, keys and string formats used by the P0 response schemas."""
    if "$ref" in schema:
        return assert_contract(CONTRACT["components"]["schemas"][schema["$ref"].split("/")[-1]], value)
    if "oneOf" in schema:
        matches = 0
        for option in schema["oneOf"]:
            try:
                assert_contract(option, value)
            except AssertionError:
                continue
            matches += 1
        assert matches == 1
        return
    kind = schema.get("type")
    types = {"object": dict, "integer": int, "string": str, "array": list, "null": type(None), "boolean": bool}
    assert type(value) is types[kind]
    if "enum" in schema:
        assert value in schema["enum"]
    if "pattern" in schema:
        assert re.fullmatch(schema["pattern"], value)
    if "minimum" in schema:
        assert schema["minimum"] <= value <= schema["maximum"]
    if kind == "object":
        assert set(schema.get("required", [])) <= value.keys()
        if not schema.get("additionalProperties", True):
            assert value.keys() <= schema["properties"].keys()
        for key, item in value.items():
            assert_contract(schema["properties"][key], item)
    elif kind == "array":
        for item in value:
            assert_contract(schema["items"], item)


@pytest.mark.parametrize(("field", "value"), [
    ("retirement_age_years", 65),
    ("monthly_contribution_inr", "18000.00"),
    ("annual_inflation", "0.07"),
])
def test_comparison_matches_independent_values(review_client, field, value):
    body = {"baseline": copy.deepcopy(SAMPLE), "change": {"field": field, "value": value}}
    response = review_client.post(COMPARISONS, json=body)
    assert response.status_code == 200
    result = response.json()
    assert_contract(CONTRACT["components"]["schemas"]["Comparison"], result)
    for key, inputs in (("baseline", SAMPLE), ("variant", {**SAMPLE, field: value})):
        oracle = reference(inputs)
        assert {name: result[key][name] for name in oracle} == oracle
    assert body["baseline"] == SAMPLE
    assert result["same_retirement_horizon"] is (field != "retirement_age_years")
    assert response.headers["cache-control"] == "no-store"


def test_review_error_contract_and_location(review_client):
    invalid = {"baseline": SAMPLE, "change": {"field": "annual_inflation", "value": "fake-marker"}}
    response = review_client.post(COMPARISONS, json=invalid)
    assert response.status_code == 422
    assert_contract(CONTRACT["components"]["schemas"]["Error"], response.json())
    assert response.json()["error"]["fields"][0]["path"] == "/change/value"
    assert "fake-marker" not in response.text
    malformed = review_client.post(PROJECTIONS, content="{", headers={"content-type": "application/json"})
    assert malformed.status_code == 400
    assert_contract(CONTRACT["components"]["schemas"]["Error"], malformed.json())


def test_review_projection_response_contract(review_client):
    for case in FIXTURES["success_cases"]:
        response = review_client.post(PROJECTIONS, json=case["input"])
        assert response.status_code == 200
        assert_contract(CONTRACT["components"]["schemas"]["Projection"], response.json())


def test_request_admission_limit(review_client, monkeypatch):
    monkeypatch.setattr(main, "REQUESTS_PER_MINUTE", 2)
    for _ in range(2):
        response = review_client.post(PROJECTIONS, json=SAMPLE)
        assert response.status_code == 200
    denied = review_client.post(PROJECTIONS, json=SAMPLE)
    assert denied.status_code == 429
    assert 1 <= int(denied.headers["retry-after"]) <= 61
    assert denied.json()["error"]["code"] == "RATE_LIMITED"
