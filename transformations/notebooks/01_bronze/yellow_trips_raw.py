# Databricks notebook source
from pyspark.sql.functions import current_timestamp
from dateutil.relativedelta import relativedelta
from datetime import datetime

# COMMAND ----------

# Obtains the year-month for 2 months prior to the current month in yyyy-MM format

today = datetime.strptime("2025-08-17", "%Y-%m-%d")
two_months_ago = today - relativedelta(months=2)
#two_months_ago = date.today() - relativedelta(months=2)

formatted_date = two_months_ago.strftime("%Y-%m")

# Read all Parquet files for the specified month from the landing directory into a DataFrame
df = spark.read.format("parquet").load(f"/Volumes/myctaxi/00_landing/data_sources/nyctaxi_yellow/{formatted_date}")


# COMMAND ----------

#df.display()

df = df.withColumn("processed_timestamp", current_timestamp())


# COMMAND ----------

df.write.mode("append").saveAsTable("myctaxi.01_bronze.yellow_trips_raw")