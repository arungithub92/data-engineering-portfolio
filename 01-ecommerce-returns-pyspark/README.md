# E-commerce Returns Batch Processing
**Stack:** Python, PySpark, Spark SQL, Parquet, pytest

Reads synthetic order/return CSV files, validates and deduplicates orders, joins returns to orders, calculates monthly return metrics and writes curated Parquet datasets.

## Run (Python 3.10/3.11; Java 11 or 17)
```bash
python -m venv .venv
# activate .venv, then:
pip install -r requirements.txt
python generate_data.py
spark-submit src/pipeline.py --orders data/orders.csv --returns data/returns.csv --output data/output
```
Outputs: `clean_orders`, `clean_returns`, `orphan_returns`, `rejected_orders`, `returns_summary`.
