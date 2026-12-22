# data/

| Folder | Purpose |
|---|---|
| `raw/` | Source files exactly as received. **Raw data stays out of the repo unless it is explicitly permitted to share it** (`data/raw/*.csv` is gitignored). |
| `cleaned/` | Outputs of `notebooks/02_cleaning.ipynb` or `scripts/load_and_profile.py` (`<name>_cleaned.csv`). |

Place the interview dataset in `data/raw/` (e.g. `data/raw/dataset.csv`) and update the file name in the notebooks.
Only `.gitkeep` files and this README are tracked, so the folder structure is kept in git without any data.
