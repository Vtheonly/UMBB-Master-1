# 02 — Sales Inventory Pipeline

Modular text-processing pipeline: raw inventory lines to `Product` objects and valuation charts.

## Contents
- `utils/helpers.py` — `clean_lines`, `clean_lines_loop`, `parse_products`, `save_processed_data` (unit-tested).
- `utils/product.py` — the `Product` class with `total_value()` and a formatted `__str__`.
- [raw/data.txt](../Datasets/02_Sales_Inventory_Pipeline/raw/data.txt) — raw inventory data including a deliberately corrupted row (real project data, do not delete).
- `data/processed/` — generated pipeline output (cleaned lines + CSV summary), created on demand and ignored by Git.
- `scripts/create_products.py` — CLI pipeline; paths resolve from the project folder, so it runs from any CWD.
- `notebooks/analysis.ipynb` — loop-vs-comprehension cleaning comparison, `Product.__str__` showcase, processed-data persistence, valuation bar chart.

## Run
```bash
python scripts/create_products.py     # works from repo root, project dir, or scripts/
```

Each run writes two artifacts under `data/processed/`: `cleaned_data.txt`
(the cleaned `name,price,quantity` lines) and `products_summary.csv` (the
same records with a computed `total_value` column).
