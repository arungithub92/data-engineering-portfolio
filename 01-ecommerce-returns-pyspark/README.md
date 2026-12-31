# E-commerce Returns Batch ETL Pipeline

A reproducible batch data-engineering project built with **Python, PySpark, Spark SQL and Apache Parquet**. It ingests synthetic e-commerce orders and returns, applies data-quality rules, separates matched and orphan returns, and produces monthly return-rate metrics.

> Portfolio note: the source data is synthetic and generated locally. The metrics below are the results observed from the deterministic sample run in Ubuntu 22.04 / WSL2 with Python 3.10.12, Java 17 and PySpark 3.5.3.

## Project highlights

- CSV ingestion for order and return records.
- Data validation for required identifiers, valid dates and positive order amounts.
- Duplicate-order handling using a Spark window function.
- Inner join to identify matched returns and left-anti join to isolate orphan returns.
- Monthly aggregation of order count, gross order value, returned orders and return rate.
- Curated Parquet outputs, with rejected orders retained as CSV.
- A separate output-verification script and pytest unit tests for the sample quality rules.

## Architecture

```mermaid
flowchart TD
    A[orders.csv] --> C[PySpark batch pipeline]
    B[returns.csv] --> C
    C --> D[Parse and validate records]
    D --> E[Deduplicate valid orders]
    E --> F[Join returns to orders]
    F --> G[Matched returns]
    F --> H[Orphan returns]
    E --> I[Monthly return metrics]
    D --> J[Rejected orders]
    G --> K[(clean_returns - Parquet)]
    E --> L[(clean_orders - Parquet)]
    H --> M[(orphan_returns - Parquet)]
    I --> N[(returns_summary - Parquet)]
    J --> O[(rejected_orders - CSV)]
```

## Technology stack

| Area | Technology |
|---|---|
| Language | Python 3.10+ |
| Distributed processing | Apache Spark / PySpark 3.5.3 |
| Transformations | Spark DataFrame API and Spark SQL functions |
| Storage format | Apache Parquet |
| Input format | CSV |
| Runtime | Ubuntu 22.04 / WSL2, Java 17 |
| Testing | pytest |
| Version control | Git and GitHub |

## Repository structure

```text
01-ecommerce-returns-pyspark/
├── data/                         # Generated locally; ignored by Git
├── src/
│   └── pipeline.py               # Main PySpark ETL pipeline
├── tests/
│   └── test_quality_rules.py     # Unit tests for record-quality rules
├── .gitignore
├── generate_data.py              # Reproducible synthetic input generator
├── requirements.txt
├── verify_output.py              # Output and data-quality verification
└── README.md
```

## Data flow and transformation rules

1. Read the order and return CSV files with headers and inferred input types.
2. Parse order and return dates and cast order amount to a numeric value.
3. Reject orders with missing/blank order or customer identifiers, invalid dates, missing amounts or non-positive amounts.
4. Deduplicate valid orders by `order_id`, retaining the latest `order_date` record.
5. Inner-join valid returns to valid orders to create matched returns.
6. Use a left-anti join to identify returns whose order ID is not present in the valid order dataset.
7. Aggregate valid orders by calendar month and calculate the return rate as returned orders divided by orders.
8. Write the curated datasets to separate output folders.

### Data-quality checks

| Check | Handling |
|---|---|
| Missing or blank order ID | Reject order |
| Missing or blank customer ID | Reject order |
| Invalid order date | Reject order |
| Missing, non-numeric or non-positive amount | Reject order |
| Duplicate order ID | Retain one latest-dated record |
| Return references an unknown order | Route to orphan returns |
| Monthly return rate | Calculate as returned orders / orders |

## Sample execution results

The deterministic sample run produced the following counts:

| Output | Records |
|---|---:|
| Clean, deduplicated orders | 1,000 |
| Matched returns | 202 |
| Orphan returns | 1 |
| Rejected orders | 1 |

### Monthly return metrics

| Month | Orders | Gross order value | Returned orders | Return rate |
|---|---:|---:|---:|---:|
| 2026-01 | 167 | 993,636.35 | 32 | 19.16% |
| 2026-02 | 157 | 883,965.02 | 29 | 18.47% |
| 2026-03 | 164 | 954,492.42 | 38 | 23.17% |
| 2026-04 | 160 | 1,013,715.22 | 29 | 18.13% |
| 2026-05 | 182 | 1,120,597.97 | 37 | 20.33% |
| 2026-06 | 170 | 1,062,294.94 | 37 | 21.76% |

**Observation:** March has the highest monthly return rate in this sample (23.17%); April has the lowest (18.13%). These are sample-data observations, not production business results.

## Run locally

### Prerequisites

- Python 3.10 or 3.11
- Java 17
- Linux, macOS, or Windows through WSL2
- Git

### 1. Create and activate a virtual environment

**Ubuntu / WSL2 / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -3.10 -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Generate the sample CSV inputs

Run from this project directory:

```bash
python generate_data.py
```

This creates `data/orders.csv` and `data/returns.csv`.

### 4. Execute the batch pipeline

```bash
python src/pipeline.py \
  --orders data/orders.csv \
  --returns data/returns.csv \
  --output data/output
```

### 5. Verify the generated datasets

```bash
python verify_output.py --output data/output
```

### 6. Run unit tests

```bash
pytest -q
```

## Output datasets

| Output path | Format | Description |
|---|---|---|
| `clean_orders/` | Parquet | Valid and deduplicated order records |
| `clean_returns/` | Parquet | Return records matched to valid orders |
| `orphan_returns/` | Parquet | Return records with no matching valid order |
| `returns_summary/` | Parquet | Monthly order and return metrics |
| `rejected_orders/` | CSV | Order records that failed quality rules |

Spark writes each dataset as a directory containing one or more part files and a success marker. Read the directory path with Spark rather than assuming a fixed part-file name.

## Engineering considerations and possible extensions

- Add incremental processing and idempotent partition replacement for production-style daily batches.
- Introduce explicit schemas instead of relying on CSV schema inference.
- Add structured logging, run metadata and audit counts.
- Add orchestration with Apache Airflow and retry/alert handling.
- Add cloud object storage and a warehouse target such as Amazon S3 and Redshift.
- Add data contracts and a broader Spark integration-test suite.

## Author

**G Arun Kumar**  
Data Engineering Portfolio  
[GitHub profile](https://github.com/arungithub92)
