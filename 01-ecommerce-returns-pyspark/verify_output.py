import argparse
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F


def main():
    parser = argparse.ArgumentParser(
        description="Validate the datasets produced by the e-commerce returns ETL."
    )
    parser.add_argument(
        "--output",
        default="data/output",
        help="Pipeline output directory (default: data/output)",
    )
    args = parser.parse_args()

    base = Path(args.output)
    required_paths = [
        "clean_orders",
        "clean_returns",
        "orphan_returns",
        "returns_summary",
        "rejected_orders",
    ]

    missing = [name for name in required_paths if not (base / name).exists()]
    if missing:
        raise FileNotFoundError(
            "Missing pipeline output(s): " + ", ".join(missing)
            + ". Run src/pipeline.py first."
        )

    spark = (
        SparkSession.builder
        .appName("VerifyEcommerceReturnsETL")
        .master("local[2]")
        .getOrCreate()
    )
    spark.sparkContext.setLogLevel("ERROR")

    try:
        orders = spark.read.parquet(str(base / "clean_orders"))
        matched = spark.read.parquet(str(base / "clean_returns"))
        orphans = spark.read.parquet(str(base / "orphan_returns"))
        summary = spark.read.parquet(str(base / "returns_summary"))
        rejected = (
            spark.read
            .option("header", True)
            .csv(str(base / "rejected_orders"))
        )

        counts = {
            "Clean orders": orders.count(),
            "Matched returns": matched.count(),
            "Orphan returns": orphans.count(),
            "Rejected orders": rejected.count(),
        }

        print("\n========== DATASET COUNTS ==========")
        for label, count in counts.items():
            print(f"{label}: {count}")

        duplicate_order_ids = (
            orders.select("order_id").distinct().count() != counts["Clean orders"]
        )
        invalid_orders = orders.filter(
            F.col("order_id").isNull()
            | (F.trim(F.col("order_id")) == "")
            | F.col("customer_id").isNull()
            | (F.trim(F.col("customer_id")) == "")
            | F.col("order_date").isNull()
            | F.col("amount").isNull()
            | (F.col("amount") <= 0)
        ).count()

        invalid_rates = summary.filter(
            F.col("return_rate").isNull()
            | (F.col("return_rate") < 0)
            | (F.col("return_rate") > 1)
        ).count()

        checks = {
            "No duplicate order IDs in clean_orders": not duplicate_order_ids,
            "No invalid records in clean_orders": invalid_orders == 0,
            "Monthly return rates are between 0 and 1": invalid_rates == 0,
            "Monthly summary contains at least one row": summary.count() > 0,
        }

        print("\n========== MONTHLY SUMMARY ==========")
        summary.orderBy("order_month").show(50, truncate=False)

        print("\n========== QUALITY CHECKS ==========")
        for label, passed in checks.items():
            print(f"{'PASS' if passed else 'FAIL'}: {label}")

        if not all(checks.values()):
            raise SystemExit("Output verification failed.")

        print("\n========== VALIDATION COMPLETE ==========")
    finally:
        spark.stop()


if __name__ == "__main__":
    main()
