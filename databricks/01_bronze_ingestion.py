# Databricks notebook source

from pyspark.sql import functions as F

# Test Serverless PySpark
data = [
    (101, "Patient_A", 72),
    (102, "Patient_B", 85),
    (103, "Patient_C", 68)
]

df = spark.createDataFrame(
    data,
    ["patient_id", "patient_name", "heart_rate"]
)

df.show()

print("Healthcare Data Platform - Serverless test successful")
