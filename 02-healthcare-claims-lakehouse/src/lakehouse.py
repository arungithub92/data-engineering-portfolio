import argparse
from pyspark.sql import SparkSession,functions as F,Window

def run(input_dir,output_dir):
    s=SparkSession.builder.appName("ClaimsLakehouse").getOrCreate(); s.sparkContext.setLogLevel("WARN")
    c0=s.read.option("header",True).option("inferSchema",True).csv(input_dir+"/claims.csv")
    m=s.read.option("header",True).csv(input_dir+"/members.csv")
    p=s.read.option("header",True).csv(input_dir+"/providers.csv")
    for name,df in [("claims",c0),("members",m),("providers",p)]:
        df.write.mode("overwrite").parquet(output_dir+"/bronze/"+name)
    c=c0.withColumn("claim_date",F.to_date("claim_date")).withColumn("claim_amount",F.col("claim_amount").cast("double"))
    c=c.filter(F.col("claim_id").isNotNull() & F.col("member_id").isNotNull() &
      F.col("provider_id").isNotNull() & F.col("claim_date").isNotNull() & (F.col("claim_amount")>0))
    w=Window.partitionBy("claim_id").orderBy(F.col("claim_date").desc())
    silver=c.withColumn("_rn",F.row_number().over(w)).filter("_rn=1").drop("_rn")
    silver=silver.join(m,"member_id","inner").join(p,"provider_id","inner")
    silver.write.mode("overwrite").partitionBy("status").parquet(output_dir+"/silver/claims")
    gold=(silver.groupBy(F.date_format("claim_date","yyyy-MM").alias("claim_month"))
      .agg(F.countDistinct("claim_id").alias("claim_count"),
           F.round(F.sum("claim_amount"),2).alias("total_claim_amount"),
           F.round(F.avg("claim_amount"),2).alias("average_claim_amount")))
    gold.write.mode("overwrite").parquet(output_dir+"/gold/monthly_claims")
    print("Curated claims:",silver.count()); s.stop()

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("--input",default="data"); ap.add_argument("--output",default="lakehouse")
    a=ap.parse_args(); run(a.input,a.output)
