#!/usr/bin/env python
"""
Diagnostic script for Spark initialization issues
"""

import time
import os
import sys

print("=" * 60)
print("DIAGNOSTIC SPARK INITIALIZATION")
print("=" * 60)

# 1. Check Java
print("\n1. Checking Java installation:")
os.system("java -version")

# 2. Check PySpark
print("\n2. Checking PySpark installation:")
try:
    import pyspark
    print(f"✓ PySpark version: {pyspark.__version__}")
    print(f"✓ PySpark location: {pyspark.__file__}")
except:
    print("✗ PySpark not found")

# 3. Check environment variables
print("\n3. Environment variables:")
print(f"JAVA_HOME: {os.environ.get('JAVA_HOME', 'NOT SET')}")
print(f"SPARK_HOME: {os.environ.get('SPARK_HOME', 'NOT SET')}")
print(f"HADOOP_HOME: {os.environ.get('HADOOP_HOME', 'NOT SET')}")

# 4. Test fast Spark session
print("\n4. Testing FAST Spark initialization...")
print("   (Using minimal config)")

try:
    from pyspark.sql import SparkSession
    
    start = time.time()
    
    spark = SparkSession.builder \
        .appName("Test") \
        .master("local[1]") \
        .config("spark.driver.memory", "512m") \
        .config("spark.sql.shuffle.partitions", "1") \
        .config("spark.default.parallelism", "1") \
        .config("spark.driver.maxResultSize", "512m") \
        .getOrCreate()
    
    spark.sparkContext.setLogLevel("ERROR")
    
    elapsed = time.time() - start
    
    print(f"✓ Spark initialized in {elapsed:.1f} seconds")
    
    # Test basic operation
    start = time.time()
    test_df = spark.createDataFrame([(1, "a"), (2, "b")], ["id", "val"])
    count = test_df.count()
    elapsed = time.time() - start
    
    print(f"✓ Basic operation completed in {elapsed:.1f} seconds")
    
    spark.stop()
    
except Exception as e:
    print(f"✗ Error: {str(e)}")

print("\n" + "=" * 60)
print("RECOMMENDATIONS:")
print("=" * 60)
print("""
If initialization is still slow (> 30 seconds):

1. Reduce memory allocation:
   spark.config("spark.driver.memory", "512m")  # Instead of 2g

2. Use single core:
   spark.master("local[1]")  # Instead of local[*]

3. Increase parallelism:
   spark.config("spark.default.parallelism", "1")

4. Check for antivirus/network delays:
   - Disable antivirus temporarily
   - Check network connectivity
   
5. Restart Python kernel:
   - Clear all variables
   - Reconnect Spark
""")
print("=" * 60)
