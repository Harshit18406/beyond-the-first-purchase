"""Rebuild the published analysis from the nine original Olist CSV files."""
import os
from pathlib import Path

import matplotlib
import nbformat
from IPython.display import display

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent


def run_notebook(path):
    """Run one notebook in a fresh namespace without saving customer outputs."""
    namespace = {"display": display, "__name__": "__main__"}
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    for index, cell in enumerate(notebook.cells, 1):
        if cell.cell_type == "code":
            exec(compile(cell.source, f"{path.name} cell {index}", "exec"), namespace)
            plt.close("all")


if __name__ == "__main__":
    os.chdir(ROOT)
    if not (ROOT / "data/raw/olist_orders_dataset.csv").exists():
        raise SystemExit("Missing source data. See data/README.md.")
    for path in sorted((ROOT / "notebooks").glob("[0-9][0-9]_*.ipynb")):
        print(f"Running {path.name}", flush=True)
        run_notebook(path)
    print("Analysis complete. See reports/retention and dashboard.")
