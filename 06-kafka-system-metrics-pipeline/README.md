# Kafka System Metrics Streaming Pipeline
**Stack:** Python, Apache Kafka, MySQL, Docker Compose

A Python producer generates synthetic CPU/memory/disk metrics, Kafka transports JSON events, and a consumer validates and inserts them into MySQL.

```bash
docker compose up -d
pip install -r requirements.txt
```
Terminal 1: `python src/consumer.py`
Terminal 2: `python src/producer.py --count 30 --interval 1`

Query:
```sql
SELECT DATE_FORMAT(event_time,'%Y-%m-%d %H:%i') AS minute_bucket,
       ROUND(AVG(cpu_percent),2) AS avg_cpu,
       ROUND(AVG(memory_percent),2) AS avg_memory
FROM system_metrics GROUP BY minute_bucket ORDER BY minute_bucket;
```
Events are synthetic and do not represent an actual device.
