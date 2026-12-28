import csv, random
from pathlib import Path
from datetime import date,timedelta
random.seed(8); Path("data").mkdir(exist_ok=True)
members=[{"member_id":f"M{i:04d}","plan":random.choice(["BASIC","PLUS","PREMIUM"])} for i in range(1,101)]
providers=[{"provider_id":f"P{i:03d}","specialty":random.choice(["GP","CARDIOLOGY","ORTHOPEDICS"])} for i in range(1,21)]
claims=[]
for i in range(1,2001):
    claims.append({"claim_id":f"CL{i:06d}","member_id":f"M{random.randint(1,100):04d}",
      "provider_id":f"P{random.randint(1,20):03d}",
      "claim_date":(date(2026,1,1)+timedelta(days=random.randint(0,300))).isoformat(),
      "claim_amount":round(random.uniform(250,50000),2),"status":random.choice(["APPROVED","PENDING","REJECTED"])})
for name,rows in [("members.csv",members),("providers.csv",providers),("claims.csv",claims)]:
    with open(Path("data")/name,"w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
