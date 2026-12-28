import argparse
from pyspark.sql import SparkSession, functions as F, Window

def run(orders_path, returns_path, output):
    spark=SparkSession.builder.appName("EcommerceReturnsBatch").getOrCreate()
    spark.sparkContext.setLogLevel("WARN")
    raw_o=spark.read.option("header",True).option("inferSchema",True).csv(orders_path)
    raw_r=spark.read.option("header",True).option("inferSchema",True).csv(returns_path)
    o=raw_o.withColumn("order_date",F.to_date("order_date")).withColumn("amount",F.col("amount").cast("double"))
    valid=(F.col("order_id").isNotNull() & (F.trim("order_id")!="") &
           F.col("customer_id").isNotNull() & (F.trim("customer_id")!="") &
           F.col("order_date").isNotNull() & F.col("amount").isNotNull() & (F.col("amount")>0))
    rejected=o.filter(~valid)
    w=Window.partitionBy("order_id").orderBy(F.col("order_date").desc())
    clean_o=o.filter(valid).withColumn("_rn",F.row_number().over(w)).filter("_rn=1").drop("_rn")
    r=raw_r.withColumn("return_date",F.to_date("return_date"))
    clean_r=r.filter(F.col("return_id").isNotNull() & F.col("order_id").isNotNull() & F.col("return_date").isNotNull())
    matched=clean_r.join(clean_o.select("order_id"),"order_id","inner")
    orphan=clean_r.join(clean_o.select("order_id"),"order_id","left_anti")
    returned=matched.select("order_id").distinct().withColumn("is_returned",F.lit(1))
    summary=(clean_o.join(returned,"order_id","left").fillna({"is_returned":0})
      .groupBy(F.date_format("order_date","yyyy-MM").alias("order_month"))
      .agg(F.countDistinct("order_id").alias("orders"),F.sum("amount").alias("gross_order_value"),
           F.sum("is_returned").alias("returned_orders"))
      .withColumn("return_rate",F.round(F.col("returned_orders")/F.col("orders"),4)))
    base=output.rstrip("/")
    clean_o.write.mode("overwrite").parquet(base+"/clean_orders")
    matched.write.mode("overwrite").parquet(base+"/clean_returns")
    orphan.write.mode("overwrite").parquet(base+"/orphan_returns")
    rejected.write.mode("overwrite").option("header",True).csv(base+"/rejected_orders")
    summary.write.mode("overwrite").parquet(base+"/returns_summary")
    print("Valid orders:",clean_o.count(),"Matched returns:",matched.count(),"Orphan returns:",orphan.count())
    spark.stop()

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--orders",required=True); ap.add_argument("--returns",required=True); ap.add_argument("--output",required=True)
    a=ap.parse_args(); run(a.orders,a.returns,a.output)
