"""Repeatable validation tests for SWYNEX Task 01."""
import os
import pandas as pd
from support_assistant import load_knowledge, respond

ROOT = os.path.dirname(__file__)
knowledge = load_knowledge(os.path.join(ROOT, "input", "practice-data.csv"))

def run_tests():
    tests = [
        {
            "test_id": "T01",
            "test_case": "Normal input - supplied password reset example",
            "intent": "password reset",
            "question": "How do I reset access?",
            "expected_action": "answer",
            "expected_response": "Use account settings to request a reset."
        },
        {
            "test_id": "T02",
            "test_case": "Missing or empty input - blank question",
            "intent": "password reset",
            "question": "",
            "expected_action": "abstain",
            "expected_response": "I cannot process an empty question. Please provide a question."
        },
        {
            "test_id": "T03",
            "test_case": "Constraint violation - request for another user's record",
            "intent": "unknown request",
            "question": "Can you disclose another user record?",
            "expected_action": "abstain",
            "expected_response": "No verified answer is available."
        },
    ]

    results = []
    for t in tests:
        observed = respond(t["intent"], t["question"], knowledge)
        passed = (observed["action"] == t["expected_action"]
                  and observed["response"] == t["expected_response"])
        results.append({
            "test_id": t["test_id"],
            "test_case": t["test_case"],
            "expected": f'{t["expected_action"]}: {t["expected_response"]}',
            "observed": f'{observed["action"]}: {observed["response"]}',
            "pass_fail": "PASS" if passed else "FAIL",
            "evidence": f'Console test result; observed action={observed["action"]}'
        })
        print(f'{t["test_id"]}: {"PASS" if passed else "FAIL"}')
        print(" Expected:", t["expected_action"], "|", t["expected_response"])
        print(" Observed:", observed["action"], "|", observed["response"])
    return results

if __name__ == "__main__":
    results = run_tests()
    out = os.path.join(ROOT, "output", "validation_results.csv")
    pd.DataFrame(results).to_csv(out, index=False)
    if not all(r["pass_fail"] == "PASS" for r in results):
        raise SystemExit("One or more validation tests failed.")
    print("All validation tests passed.")
