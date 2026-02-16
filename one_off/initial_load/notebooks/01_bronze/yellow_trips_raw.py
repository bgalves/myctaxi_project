# Databricks notebook source
from pyspark.sql.functions import current_timestamp

# COMMAND ----------

df = spark.read.format("parquet").load("/Volumes/myctaxi/00_landing/data_sources/nyctaxi_yellow/*")


# COMMAND ----------

#df.display()

df = df.withColumn("processed_timestamp", current_timestamp())


# COMMAND ----------

df.write.mode("overwrite").saveAsTable("myctaxi.01_bronze.yellow_trips_raw")