# AI 2 prompt record

- AI: Google Gemini web app
- Mode/model shown in UI: Auto
- Underlying model/version: Not exposed by the UI
- Date: 2026-12-17
- Output: `tests_ai2/test_calc.py`

Prompt sent:

```text
Now author an independent pytest test module for this grading API. The specification is: total_score(att, lab, quiz1, quiz2, exam) requires attendance 0-10, lab 0-40, each quiz 0-10, exam 0-30; any single out-of-range field must raise ValueError; valid output is the sum and lies in 0-100. Please output a complete focused Python test module using pytest. Include tests for valid boundary values, parameterized per-field low/high rejection where exactly one field is invalid and all others are valid, and a monotonic/metamorphic property (increase a valid component by a positive amount within its cap and the result increases by that amount). Do not use @example or xfail. Do not change implementation. Return only the full test code in one fenced code block. This code will be independently run against the implementation.
```
