"""Smoke-test the loopback Compose application using the synthetic FIN-001 fixture."""

import json
import os
from pathlib import Path
from urllib.request import Request, urlopen


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def read_json(url, payload=None):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    headers = {} if data is None else {"Content-Type": "application/json"}
    with urlopen(Request(url, data=data, headers=headers), timeout=15) as response:
        return json.load(response), response.headers


def main():
    api = "http://127.0.0.1:" + os.environ.get("API_HOST_PORT", "8000")
    web = "http://127.0.0.1:" + os.environ.get("WEB_HOST_PORT", "8080")
    fixtures = Path(__file__).resolve().parents[1] / "tests/fixtures/financial-calculation-reference.json"
    profile = next(case["input"] for case in json.loads(fixtures.read_text(encoding="utf-8"))["success_cases"]
                   if case["id"] == "FIN-001")

    for endpoint, status in (("live", "live"), ("ready", "ready")):
        result, _ = read_json(f"{api}/health/{endpoint}")
        require(result["status"] == status, f"Unexpected {endpoint} status")
    with urlopen(web, timeout=15) as response:
        require(b"RetirementIQ" in response.read(), "Frontend document unavailable")

    default, headers = read_json(f"{web}/api/v1/projections", profile)
    annual, _ = read_json(f"{web}/api/v1/projections?detail=annual", profile)
    require(headers.get("Cache-Control") == "no-store", "Guest response is missing no-store")
    require(default["projected_corpus_inr"] == "58949977.83", "FIN-001 corpus differs")
    require(default["required_corpus_inr"] == "76135765.40", "FIN-001 target differs")
    require(annual["annual_projection_inr"][-1] == default["projected_corpus_inr"], "Annual final value differs")
    require("annual_projection_inr" not in default, "Default response includes opt-in details")

    payload = {"baseline": profile, "change": {"field": "retirement_age_years", "value": 61}}
    comparison, _ = read_json(f"{web}/api/v1/scenario-comparisons", payload)
    require(comparison["baseline"] == default, "Comparison mutated the baseline")
    require(comparison["variant"]["projected_corpus_inr"] == "65033083.66", "Unexpected age-61 corpus")
    require(not comparison["same_retirement_horizon"], "A different horizon was not reported")
    print("Compose smoke passed: frontend, health, FIN-001, annual balance, comparison and no-store.")


if __name__ == "__main__":
    main()
