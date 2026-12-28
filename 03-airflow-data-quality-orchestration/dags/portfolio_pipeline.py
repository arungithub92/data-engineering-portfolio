from datetime import datetime,timedelta
from pathlib import Path
import csv
from airflow import DAG
from airflow.operators.python import PythonOperator

BASE=Path("/opt/airflow/include")
SRC=BASE/"orders.csv"; OUT=BASE/"curated_orders.csv"; AUDIT=BASE/"audit.txt"

def ingest():
    BASE.mkdir(parents=True,exist_ok=True)
    rows=[{"order_id":"O1","customer_id":"C1","amount":"1200"},
          {"order_id":"O2","customer_id":"C2","amount":"850"}]
    with SRC.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)

def validate():
    with SRC.open() as f: rows=list(csv.DictReader(f))
    seen=set()
    for r in rows:
        if not r["order_id"] or not r["customer_id"] or float(r["amount"])<=0: raise ValueError(r)
        if r["order_id"] in seen: raise ValueError("Duplicate order_id: "+r["order_id"])
        seen.add(r["order_id"])

def transform():
    with SRC.open() as f: rows=list(csv.DictReader(f))
    with OUT.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=["order_id","customer_id","amount"]); w.writeheader()
        for r in rows:
            r["amount"]=f"{float(r['amount']):.2f}"; w.writerow(r)

def audit():
    with OUT.open() as f: count=sum(1 for _ in csv.DictReader(f))
    AUDIT.write_text(f"curated_rows={count}\nrun_utc={datetime.utcnow().isoformat()}Z\n")

with DAG(dag_id="portfolio_batch_quality_pipeline",start_date=datetime(2026,1,1),
         schedule="0 6 * * *",catchup=False,
         default_args={"retries":2,"retry_delay":timedelta(minutes=2)},
         tags=["portfolio","etl","quality"]) as dag:
    a=PythonOperator(task_id="ingest_source",python_callable=ingest)
    b=PythonOperator(task_id="validate_source",python_callable=validate)
    c=PythonOperator(task_id="transform_and_curate",python_callable=transform)
    d=PythonOperator(task_id="write_audit",python_callable=audit)
    a>>b>>c>>d
