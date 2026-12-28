import json,os,time
import mysql.connector
from kafka import KafkaConsumer

def mysql_connection():
    for attempt in range(30):
        try:
            return mysql.connector.connect(host=os.getenv("MYSQL_HOST","localhost"),port=3306,
              user=os.getenv("MYSQL_USER","portfolio"),password=os.getenv("MYSQL_PASSWORD","portfolio_local_only"),
              database=os.getenv("MYSQL_DATABASE","metrics"))
        except mysql.connector.Error:
            if attempt==29: raise
            time.sleep(2)

db=mysql_connection(); cur=db.cursor()
consumer=KafkaConsumer("system-metrics",bootstrap_servers=["localhost:9092"],
  auto_offset_reset="earliest",enable_auto_commit=True,value_deserializer=lambda b:json.loads(b.decode()))
print("Waiting for events...")
for msg in consumer:
    e=msg.value
    keys=["event_id","event_time","host_name","cpu_percent","memory_percent","disk_percent"]
    if not all(k in e for k in keys):
        print("Skipping malformed event"); continue
    cur.execute("INSERT IGNORE INTO system_metrics(event_id,event_time,host_name,cpu_percent,memory_percent,disk_percent) VALUES(%s,%s,%s,%s,%s,%s)",
      (e["event_id"],e["event_time"],e["host_name"],e["cpu_percent"],e["memory_percent"],e["disk_percent"]))
    db.commit(); print("Stored",e["event_id"])
