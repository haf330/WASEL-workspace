"""Explicit offline entry point; --full-reference opts into the private local catalog."""

import runpy
from pathlib import Path

if __name__ == "__main__":
    runpy.run_path(
        str(Path(__file__).resolve().parents[2] / "WASEL/scripts/talabetak_candidate_baseline.py"),
        run_name="__main__",
    )
