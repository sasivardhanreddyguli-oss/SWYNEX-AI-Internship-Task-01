# SWYNEX AI Internship — Task 01
## Define Support Intents and Test Cases

### Project scope
This is a simulated support knowledge assistant based on the supplied fictional practice data. It is not a real client engagement or a production support system.

### Input files
- `input/practice-data.csv` — original 24-record, 5-field practice dataset.
- `input/data-dictionary.csv` — supplied definitions and example values for the five fields.
- `input/validation-template.csv` — original three-row validation template.

The source fields are preserved: `case_id`, `intent`, `question`, `reference_answer`, `expected_action`. `case_id` is read as text. No missing values were silently replaced.

### Intent matrix
See `output/intent_matrix.csv`. The matrix groups source records by the supplied intent, expected action and reference answer:
- `password reset` — `answer`
- `billing question` — `route to support`
- `unknown request` — `abstain`

The dataset contains 8 records for each intent (24 total).

### Implementation
`support_assistant.py` provides deterministic lookup against the supplied dataset. It:
1. Abstains on empty questions or missing intents.
2. Abstains when an intent is not present in the practice data.
3. Requires an exact match to a supplied example question.
4. Uses the source `expected_action` and `reference_answer` for matched examples.
5. Abstains if the source action is outside the documented allowed actions.

This conservative matching is intentional: the project does not invent answers for unsupported questions.

### Validation
Run:
```bash
python test_cases.py
```
The script executes three cases and writes:
- `output/validation_results.csv`
- `output/completed_validation_template.csv`
- `evidence/validation_console_output.txt`

T01 is a normal supplied password-reset example. T02 checks an empty question. T03 checks the supplied request to disclose another user's record; it must abstain.

### Reproduction setup
Requirements: Python 3.9+ and pandas.
Install pandas if needed:
```bash
python -m pip install pandas
```
Keep the folder structure unchanged, then run `python test_cases.py` from this project directory.

### Original-to-output workflow
1. Copy the three supplied CSV files unchanged into `input/`.
2. Read the practice CSV with `case_id` explicitly typed as text.
3. Group records into `output/intent_matrix.csv`.
4. Run the assistant against supplied examples and conservative abstention rules.
5. Execute three validation tests.
6. Save observed results, completed template and console evidence in `output/` and `evidence/`.

### Assumptions and limitations
- All examples are fictional practice data, as stated in the task materials.
- Intent labels and expected actions are taken directly from the supplied dataset.
- The assistant does not infer intents from arbitrary natural-language text; a caller supplies an intent.
- Exact question matching is used to avoid unsupported answers.
- Billing requests are routed using the dataset's reference answer; no real support channel or contact details are provided.
- This is a small deterministic demonstration, not a trained AI model, live API, account system or production-ready assistant.
- No real accounts, credentials, personal information or production systems are used.
