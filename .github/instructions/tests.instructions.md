---
applyTo: "tests/**/*.py"
---
# Tests
- Use pytest with plain `assert` and `pytest.approx` for floats.
- Mirror the `src/scr_engine` package layout under `tests/`.
- Prefer small, deterministic synthetic inputs (Polars DataFrames built inline).
- Test the maths and aggregation against hand-computed values.
- No network, no real policyholder data in tests.
