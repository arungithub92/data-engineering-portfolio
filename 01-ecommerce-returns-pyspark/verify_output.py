

import os
import sys

os.environ["SPARK_LOCAL_IP"] = "127.0.0.1"
os.environ["SPARK_LOCAL_HOSTNAME"] = "localhost"
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable
os.environ["HADOOP_HOME"] = r"C:\hadoop"

from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("VerifyETLOutput")
    .master("local[2]")
    .config("spark.driver.host", "127.0.0.1")
    .config("spark.driver.bindAddress", "127.0.0.1")
    .config("spark.pyspark.python", sys.executable)
    .config("spark.hadoop.io.native.lib.available", "false")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

base = "data/output/"

print("\n========== DATASET COUNTS ==========")

orders = spark.read.parquet(base + "clean_orders")
returns = spark.read.parquet(base + "clean_returns")
orphans = spark.read.parquet(base + "orphan_returns")
summary = spark.read.parquet(base + "returns_summary")

print("Clean orders:", orders.count())
print("Matched returns:", returns.count())
print("Orphan returns:", orphans.count())

print("\n========== MONTHLY RETURNS SUMMARY ==========")
summary.orderBy("order_month").show(20, False)

print("\n========== REJECTED RECORDS ==========")

rejected = (
    spark.read
    .option("header", True)
    .csv(base + "rejected_orders")
)

print("Rejected orders:", rejected.count())
rejected.show(5, False)

print("\n========== VERIFICATION COMPLETE ==========")

spark.stop()
