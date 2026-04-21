"""
CrimeIQ — PySpark Analytics Engine
8 distributed analytics jobs on crime data
Run: python spark_analysis.py
"""
import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col, avg, count, sum as spark_sum, max as spark_max,
    min as spark_min, round as spark_round, when, desc, asc,
    stddev
)

CSV = os.path.join(os.path.dirname(__file__),"../data/crime_data.csv")

def main():
    print("\n" + "═"*62)
    print("  🚔  CrimeIQ — PySpark Big Data Analytics Engine")
    print("═"*62 + "\n")

    spark = SparkSession.builder \
        .appName("CrimeIQ_Analytics") \
        .master("local[*]") \
        .getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")

    df = spark.read.csv(CSV, header=True, inferSchema=True)
    total = df.count()
    print(f"📂  Loaded {total:,} crime records into Spark DataFrame\n")

    # 1. Crime Type Summary
    print("─"*62)
    print("📊  JOB 1 — Crime Type Summary")
    print("─"*62)
    df.groupBy("crime_type").agg(
        count("*").alias("incidents"),
        spark_sum("arrests_made").alias("arrests"),
        spark_round(avg("response_time_min"),1).alias("avg_response_min"),
        spark_round(spark_sum("property_damage_usd"),2).alias("total_damage_usd")
    ).orderBy(desc("incidents")).show(truncate=False)

    # 2. City Risk Ranking
    print("─"*62)
    print("📊  JOB 2 — City Risk Ranking")
    print("─"*62)
    df.groupBy("city").agg(
        count("*").alias("total_incidents"),
        count(when(col("severity")=="Critical",1)).alias("critical"),
        spark_round(avg("response_time_min"),1).alias("avg_response"),
        spark_sum("arrests_made").alias("total_arrests"),
        spark_round(spark_sum("property_damage_usd"),2).alias("total_damage")
    ).withColumn("arrest_rate_pct",
        spark_round(col("total_arrests")/col("total_incidents")*100,1)
    ).orderBy(desc("total_incidents")).show(truncate=False)

    # 3. Time Pattern Analysis
    print("─"*62)
    print("📊  JOB 3 — Time Pattern Analysis (Shift)")
    print("─"*62)
    df.groupBy("shift").agg(
        count("*").alias("incidents"),
        count(when(col("severity")=="Critical",1)).alias("critical"),
        spark_round(avg("response_time_min"),1).alias("avg_response"),
        spark_sum("arrests_made").alias("arrests")
    ).orderBy(desc("incidents")).show(truncate=False)

    # 4. High-Risk Zones (District + City)
    print("─"*62)
    print("📊  JOB 4 — Top 15 High-Risk Districts")
    print("─"*62)
    df.groupBy("city","district").agg(
        count("*").alias("incidents"),
        count(when(col("severity").isin(["High","Critical"]),1)).alias("high_critical"),
        spark_round(avg("response_time_min"),1).alias("avg_response")
    ).orderBy(desc("incidents")).show(15, truncate=False)

    # 5. Weapon Analysis
    print("─"*62)
    print("📊  JOB 5 — Weapon Usage Analysis")
    print("─"*62)
    df.groupBy("weapon_used").agg(
        count("*").alias("incidents"),
        spark_sum("arrests_made").alias("arrests"),
        spark_round(avg("response_time_min"),1).alias("avg_response")
    ).orderBy(desc("incidents")).show(truncate=False)

    # 6. Weather Impact
    print("─"*62)
    print("📊  JOB 6 — Weather Impact on Crime")
    print("─"*62)
    df.groupBy("weather").agg(
        count("*").alias("incidents"),
        count(when(col("severity")=="Critical",1)).alias("critical"),
        spark_round(avg("response_time_min"),1).alias("avg_response")
    ).orderBy(desc("incidents")).show(truncate=False)

    # 7. Victim Demographics
    print("─"*62)
    print("📊  JOB 7 — Victim Demographics")
    print("─"*62)
    df.groupBy("victim_age_group","victim_gender").agg(
        count("*").alias("victims"),
        spark_round(avg("response_time_min"),1).alias("avg_response")
    ).orderBy(desc("victims")).show(20, truncate=False)

    # 8. Property Damage Report
    print("─"*62)
    print("📊  JOB 8 — Property Damage Analysis")
    print("─"*62)
    df.filter(col("property_damage_usd") > 0).groupBy("crime_type").agg(
        spark_round(spark_sum("property_damage_usd"),2).alias("total_damage"),
        spark_round(avg("property_damage_usd"),2).alias("avg_damage"),
        spark_round(spark_max("property_damage_usd"),2).alias("max_damage"),
        count("*").alias("incidents")
    ).orderBy(desc("total_damage")).show(truncate=False)

    print(f"\n✅  All 8 PySpark jobs complete — {total:,} records processed\n")
    spark.stop()

if __name__ == "__main__":
    main()