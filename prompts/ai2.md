# AI 2 prompt record

- Date: 2026-12-17
- Agent: Copilot general-purpose coding agent
- Runtime model/version: Not exposed to this run; not guessed.

Exact prompt received:

```text
Perform a bounded implementation task in this repository: independently author the second AI-generated pytest suite for the documented `calc.py` API, using the current fixed implementation. Replace `tests_ai2/test_calc.py` with a focused suite that covers total_score valid output bounds, exactly-one-invalid-field error contracts for att/lab/quiz1/quiz2/exam (all other fields valid), and at least one monotonic/metamorphic property. Include useful coverage for the other documented APIs only if it stays focused. Do not use @example or xfail; tests should pass against current code. Update `prompts/ai2.md` to record the exact prompt you received, date 2026-12-17, and accurately identify this as a Copilot general-purpose coding agent run (not ChatGPT); if runtime model/version is not exposed, explicitly say so rather than guessing. Run the tests for tests_ai2/test_calc.py and report the exact count and model metadata actually available. Do not touch README or any results files. Stop after these files and test report; do not commit or push.
```
