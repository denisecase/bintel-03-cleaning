# ============================================================
# tests/test_utils.py
# ============================================================
# WHY: Smoke test the shared helper functions.
# OBS: These tests only check that the helpers run without error.
#
# Run:
#   uv run python -m pytest

import matplotlib.pyplot as plt
import pandas as pd

from bizintel import utils_data, utils_viz

# A tiny example table. Any small table works.
DF = pd.DataFrame({"name": ["a", "b"], "amount": [1, 2]})


def test_data_helpers_run() -> None:
    """Verify the data helpers run without error."""
    utils_data.inspect_basic(DF, "example")
    utils_data.check_quality(DF, "example")
    utils_data.summarize_numeric(DF, "example")


def test_chart_helpers_run() -> None:
    """Verify the chart helpers run without error."""
    plt.switch_backend("Agg")  # WHY: Draw in memory, without opening a window.
    utils_viz.plot_bar(DF, "name", "amount", "Example", "Name", "Amount")
    utils_viz.plot_line(DF, "name", "amount", "Example", "Name", "Amount")
    plt.close("all")
