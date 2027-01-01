# ============================================================
# tests/test_data_prep_case.py
# ============================================================
# WHY: Smoke test the example module to illustrate the role
# of tests in professional project workflows.
#
# Run:
#   uv run python -m pytest

from bizintel import data_prep_case


def test_data_prep_case_has_main() -> None:
    """Verify the example module exposes a main function."""
    assert callable(data_prep_case.main)
