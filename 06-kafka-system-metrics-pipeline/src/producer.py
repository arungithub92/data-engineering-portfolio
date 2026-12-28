import argparse,json,random,socket,time,uuid
from datetime import datetime
from kafka import KafkaProducer
ap=argparse.ArgumentParser(); ap.add_argument("--count",type=int,default=30); ap.add_argument("--interval",type=float,default=1)
a=ap.parse_args()
producer=KafkaProducer(bootstrap_servers=["localhost:9092"],value_serializer=lambda x:json.dumps(x).encode())
for _ in range(a.count):
    event={"event_id":str(uuid.uuid4()),"event_time":datetime.utcnow().isoformat(timespec="milliseconds"),
      "host_name":socket.gethostname(),"cpu_percent":round(random.uniform(2,95),2),
      "memory_percent":round(random.uniform(20,90),2),"disk_percent":round(random.uniform(10,80),2)}
    producer.send("system-metrics",event); producer.flush(); print("Produced",event); time.sleep(a.interval)
producer.close()
