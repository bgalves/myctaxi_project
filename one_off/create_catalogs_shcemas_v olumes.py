# Databricks notebook source
spark.sql("create schema if not exists myctaxi.00_landing")
spark.sql("create schema if not exists myctaxi.01_bronze")
spark.sql("create schema if not exists myctaxi.02_silver")
spark.sql("create schema if not exists myctaxi.03_gold")

# COMMAND ----------

spark.sql("create volume if not exists myctaxi.00_landing.data_sources")


# COMMAND ----------

