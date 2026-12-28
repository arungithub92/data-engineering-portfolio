import os
from pathlib import Path
import psycopg
dsn=os.getenv("PG_DSN","host=localhost port=5433 dbname=portfolio user=portfolio password=portfolio_local_only")
with psycopg.connect(dsn) as conn:
    with conn.cursor() as cur:
        cur.execute(Path("sql/schema.sql").read_text())
        cur.execute("INSERT INTO customers VALUES (%s,%s,%s) ON CONFLICT DO NOTHING",("C01","Asha Rao","Bengaluru"))
        cur.execute("INSERT INTO customers VALUES (%s,%s,%s) ON CONFLICT DO NOTHING",("C02","Vikram Das","Hyderabad"))
        cur.execute("INSERT INTO orders VALUES (%s,%s,%s,%s,%s) ON CONFLICT DO NOTHING",("O1001","C01","2026-06-01",1499,"DELIVERED"))
        cur.execute("INSERT INTO orders VALUES (%s,%s,%s,%s,%s) ON CONFLICT DO NOTHING",("O1002","C02","2026-06-03",899,"RETURNED"))
print("PostgreSQL sample data is ready.")
