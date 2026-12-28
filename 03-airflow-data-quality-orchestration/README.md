# Airflow Batch Orchestration and Data Quality
**Stack:** Apache Airflow, Python, Docker Compose

Local DAG demonstrates ingestion → validation → transformation → audit, including retries and task dependencies.

```bash
docker compose up -d
```
Open `http://localhost:8080`. The Airflow standalone command prints/generated local login details in container logs; inspect with `docker compose logs airflow`. Enable and trigger `portfolio_batch_quality_pipeline`.

```bash
docker compose down
```
Use this only as a local demo; do not expose an unsecured Airflow instance publicly.
