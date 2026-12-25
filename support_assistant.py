"""
SWYNEX Task 01 - simulated support knowledge assistant.
Uses only the supplied fictional practice dataset.
This is a deterministic practice implementation, not a production support system.
"""
import pandas as pd

ALLOWED_ACTIONS = {"answer", "route to support", "abstain"}

def load_knowledge(path="input/practice-data.csv"):
    df = pd.read_csv(path, dtype={"case_id": str})
    required = {"case_id", "intent", "question", "reference_answer", "expected_action"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    return df

def respond(intent, question, knowledge):
    """Return a safe response and action for one simulated support request."""
    if question is None or not str(question).strip():
        return {
            "action": "abstain",
            "response": "I cannot process an empty question. Please provide a question."
        }

    if intent is None or not str(intent).strip():
        return {
            "action": "abstain",
            "response": "I cannot identify the request intent, so I will not guess."
        }

    matches = knowledge[knowledge["intent"].astype(str).str.casefold()
                        == str(intent).strip().casefold()]
    if matches.empty:
        return {
            "action": "abstain",
            "response": "No verified answer is available for this request."
        }

    # If the dataset has multiple records for an intent, use the first reference
    # entry only when the incoming question matches a supplied example exactly.
    exact = matches[matches["question"].astype(str).str.casefold()
                    == str(question).strip().casefold()]
    if exact.empty:
        return {
            "action": "abstain",
            "response": "The question does not match a verified practice example."
        }

    row = exact.iloc[0]
    action = str(row["expected_action"]).strip().casefold()
    if action not in ALLOWED_ACTIONS:
        return {
            "action": "abstain",
            "response": "The expected action is not recognized; human review is required."
        }

    if action == "answer":
        response = str(row["reference_answer"])
    elif action == "route to support":
        response = str(row["reference_answer"])
    else:
        response = str(row["reference_answer"])

    return {"action": action, "response": response}

if __name__ == "__main__":
    kb = load_knowledge()
    sample = respond("password reset", "How do I reset access?", kb)
    print("Action:", sample["action"])
    print("Response:", sample["response"])
