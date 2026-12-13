"""CSV loading with delimiter detection for the documented dataset."""
from pathlib import Path
import pandas as pd

def load_dataset(path: str | Path):
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"Dataset not found: {path}. Place the real CSV in data/raw/.")
    # sep=None lets the Python engine inspect common delimiters, including semicolons.
    return pd.read_csv(path, sep=None, engine="python")
