# Healthcare Claims Lakehouse — Local Medallion Demo
**Stack:** PySpark, Python, Parquet

Synthetic claims, member and provider data flow through Bronze (raw), Silver (validated/enriched) and Gold (aggregated) layers. Local folders model object storage concepts such as ADLS Gen2/S3.

```bash
pip install -r requirements.txt
python generate_data.py
spark-submit src/lakehouse.py --input data --output lakehouse
```
All data is synthetic and contains no patient information.
