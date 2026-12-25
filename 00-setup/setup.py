# Databricks notebook source
# MAGIC %md
# MAGIC # Setup check — Databricks Master Series
# MAGIC Run this notebook top to bottom. It only checks your environment; it needs no credentials.

# COMMAND ----------
import sys, platform
print("Python:", sys.version)
print("Platform:", platform.platform())

# COMMAND ----------
try:
    import pyspark
    print("PySpark:", pyspark.__version__)
except Exception as e:
    print("PySpark not available in this environment:", e)

# COMMAND ----------
# MAGIC %md
# MAGIC If Python prints and (on Databricks) PySpark is available, you are ready for Episode 1.
