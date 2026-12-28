import os
import psycopg
from pymongo import MongoClient,UpdateOne
dsn=os.getenv("PG_DSN","host=localhost port=5433 dbname=portfolio user=portfolio password=portfolio_local_only")
with psycopg.connect(dsn) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT o.order_id,o.order_date,o.amount,o.status,c.customer_id,c.customer_name,c.city FROM orders o JOIN customers c USING(customer_id)")
        rows=cur.fetchall()
client=MongoClient(os.getenv("MONGO_URI","mongodb://localhost:27017"))
coll=client["portfolio_nosql"]["order_documents"]
ops=[]
for oid,dt,amt,status,cid,name,city in rows:
    doc={"_id":oid,"order_date":dt.isoformat(),"amount":float(amt),"status":status,
         "customer":{"customer_id":cid,"name":name,"city":city}}
    ops.append(UpdateOne({"_id":oid},{"$set":doc},upsert=True))
if ops:
    result=coll.bulk_write(ops)
    print("Upserted:",result.upserted_count,"Modified:",result.modified_count)
print("Document count:",coll.count_documents({}))
client.close()
