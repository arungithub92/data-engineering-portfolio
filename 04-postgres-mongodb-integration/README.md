# PostgreSQL to MongoDB Integration
**Stack:** Python, PostgreSQL, MongoDB, SQL

Extracts normalized customer/order rows from PostgreSQL, transforms them into nested order documents, and upserts those documents into MongoDB.

```bash
docker compose up -d
pip install -r requirements.txt
python src/seed_postgres.py
python src/transfer_to_mongo.py
```
PostgreSQL: `localhost:5433`; MongoDB: `localhost:27017`. Demo-only credentials are in compose; override them for anything beyond local practice.
