# AI Eval Practice

A small Python test harness for evaluating AI agent decisions:
rule-based checks on a fake AI's actions, repeated runs, and pytest tests,
including a negative test for bad input.

## Run it
pip install pytest
python3 -m pytest AI_eval.py -q

## Next
- Finish make_scorecard (pass rate per rule + overall) and re-enable its test
- Fix run_eval so it checks every case, not just the last
- Add coverage (pytest --cov) and linting (ruff)