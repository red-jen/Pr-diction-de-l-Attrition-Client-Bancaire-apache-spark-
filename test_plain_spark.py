#!/usr/bin/env python3
"""
Simple PySpark test outside notebook - Approach #8
"""

print("🚀 Testing PySpark in plain Python...")

try:
    import pyspark
    print(f"✅ PySpark version: {pyspark.__version__}")
    
    from pyspark.sql import SparkSession
    print("✅ SparkSession imported")
    
    # Minimal session
    spark = SparkSession.builder.appName("PlainPythonTest").getOrCreate()
    print(f"✅ SUCCESS! Spark version: {spark.version}")
    
    # Quick test
    data = [("Alice", 1), ("Bob", 2)]
    df = spark.createDataFrame(data, ["name", "id"])
    df.show()
    
    spark.stop()
    print("✅ Test completed successfully!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()