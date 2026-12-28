import csv, random
from pathlib import Path
from datetime import date, timedelta
random.seed(21)
Path("data").mkdir(exist_ok=True)
orders=[]
for i in range(1,1001):
    orders.append({"order_id":f"O{i:05d}","customer_id":f"C{random.randint(1,250):04d}",
      "order_date":(date(2026,1,1)+timedelta(days=random.randint(0,180))).isoformat(),
      "amount":round(random.uniform(100,12000),2),"status":random.choice(["DELIVERED","SHIPPED","CANCELLED"])})
orders += [orders[10].copy(),{"order_id":"O_BAD","customer_id":"","order_date":"bad","amount":-50,"status":"UNKNOWN"}]
returns=[]
for i in range(1,1001):
    if random.random()<0.18:
        returns.append({"return_id":f"R{i:05d}","order_id":f"O{i:05d}",
          "return_date":(date(2026,2,1)+timedelta(days=random.randint(0,150))).isoformat(),
          "reason":random.choice(["DAMAGED","WRONG_ITEM","SIZE","OTHER"])})
returns.append({"return_id":"R_ORPHAN","order_id":"O99999X","return_date":"2026-06-01","reason":"OTHER"})
for name, rows in [("orders.csv",orders),("returns.csv",returns)]:
    with open(Path("data")/name,"w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print("Synthetic input generated in data/.")
