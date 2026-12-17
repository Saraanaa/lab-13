# AI 3 prompt record

- AI: Anthropic Claude
- Model/version shown in UI: Sonnet 5.5 Medium
- Date: 2026-12-18
- Output: `tests_ai3/test_calc.py`

The final test code was generated after the following initial prompt and
repository-specific follow-up:

Initial prompt:

```text
Write a focused pytest test module for this grading API based only on the following contract: total_score(att, lab, quiz1, quiz2, exam) requires attendance 0-10, lab 0-40, each quiz 0-10, exam 0-30; any single out-of-range field raises ValueError; valid output is the sum and lies in 0-100. Include valid boundary tests, parameterized per-field low/high rejection with exactly one invalid field and every other field valid, and at least one monotonic/metamorphic test proving that increasing a valid component within its cap increases the total by exactly that amount. Do not use @example or xfail. Do not change implementation. Return only complete Python test code in one fenced code block.
```

Follow-up prompt:

```text
Regenerate that module for this repository: its module is calc.py, so import total_score from calc (not grading). Keep the suite focused and avoid redundant duplicate properties. Include valid minimum/maximum and sum checks, low/high out-of-range values for each of the five fields with all other fields valid, and one parameterized additive monotonic property covering every component. Output only the complete Python test code in one fenced code block.
```
