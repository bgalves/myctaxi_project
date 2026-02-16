# Databricks notebook source
from datetime import datetime
from delta.tables import DeltaTable
from pyspark.sql.functions import current_timestamp, lit, col
from pyspark.sql.types import TimestampType, IntegerType, StringType

# COMMAND ----------

df = spark.read.format("CSV").\
        option("header", True).\
        load("/Volumes/myctaxi/00_landing/data_sources/lookup/taxi_zone_lookup.csv")

# COMMAND ----------

df = df.select(
        col("LocationID").cast(IntegerType()).alias("location_id"),
        col("Borough").alias("borough"),
        col("Zone").alias("zone"),
        col("service_zone"),
        current_timestamp().alias("effective_date"),
        lit(None).cast(TimestampType()).alias("end_date"),
)

# COMMAND ----------

# This logic has been included to force updates and insertions to the source taxi zone lookup data for demonstration purposes only
# THIS SHOULD NOT BE INCLUDED IN THE FINAL PROJECT CODE

from pyspark.sql.functions import *

# Insert new record to the source DataFrame
df_new = spark.createDataFrame(
    [(999, "New Borough", "New Zone", "New Service Zone")],
    schema="location_id int, borough string, zone string, service_zone string"
).withColumn("effective_date", current_timestamp()) \
 .withColumn("end_date", lit(None).cast("timestamp"))

df = df_new.union(df)

# Updating record for location_id 1
df = df.withColumn("borough", when(col("location_id")==1, "NEWARK AIRPORT").otherwise(col("borough")))

# COMMAND ----------

# Fixed point-in-time used to "close" any changed active records
# Using a Python timestamp ensures the exact same value is written and can be referenced if needed
end_timestamp = datetime.now()

# Load the SCD2 Delta table
dt = DeltaTable.forName(spark, "myctaxi.02_silver.taxi_zone_lookup")

# COMMAND ----------

# -----------------------------
# PASS 1: Clone any active rowns whose tracked attributes changed
# -----------------------------

dt.alias("t").\
    merge(
        source = df.alias("s"),
        condition = "t.location_id = s.location_id AND t.end_date IS NULL AND (t.borough != s.borough OR t.zone != s.zone OR t.service_zone != s.service_zone)").\
        whenMatchedUpdate(
            set = {
                "t.end_date": lit(end_timestamp).cast(TimestampType())
            }
        ).\
        execute()
    


# COMMAND ----------

# -----------------------------
# PASS 2: Insert new current versions
# -----------------------------

# get the lists of IDs that have been anything
insert_id_list = [row.location_id for row in dt.toDF().filter(f"end_date = '{end_timestamp}' ").select("location_id").collect()]

# If the list is empty, don't try to insert anything
if len(insert_id_list) == 0:
    print("No updated records to insert")
else:
    dt.alias("t").\
        merge(
            source = df.alias("s"),
            condition = f"s.location_id not in ({', '.join(map(str, insert_id_list))})"
        ).\
        whenNotMatchedInsert(
            values = {
                "t.location_id": "s.location_id",
                "t.borough": "s.borough",
                "t.zone": "s.zone",
                "t.service_zone": "s.service_zone",
                "t.effective_date": current_timestamp(),
                "t.end_date": lit(None).cast(TimestampType())
            }
        ).\
        execute()

# COMMAND ----------


# -----------------------------
# PASS 3: Insert brand-new keys (no historical row in target)
# -----------------------------

dt.alias("t").\
    merge(
        source = df.alias("s"),
        condition= "t.location_id = s.location_id"
    ).\
    whenNotMatchedInsert(
        values = {
            "t.location_id": "s.location_id",
            "t.borough": "s.borough",
            "t.zone": "s.zone",
            "t.service_zone": "s.service_zone",
            "t.effective_date": current_timestamp(),
            "t.end_date": lit(None).cast(TimestampType())
        }
    ).\
    execute()