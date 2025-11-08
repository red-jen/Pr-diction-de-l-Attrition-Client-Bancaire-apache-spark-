# Utilitaires - PySpark Bank Churn Pipeline

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, when, isnan
from pyspark.sql.types import IntegerType, DoubleType, FloatType, StringType

def create_spark_session(app_name="Bank_Churn"):
    """Créer une session Spark optimisée"""
    spark = SparkSession.builder \
        .appName(app_name) \
        .config("spark.driver.memory", "2g") \
        .config("spark.sql.adaptive.enabled", "true") \
        .getOrCreate()
    return spark

def load_data(spark, path):
    """Charger CSV → DataFrame Spark"""
    return spark.read.csv(path, header=True, inferSchema=True)

def get_numeric_cols(df):
    """Retourner les colonnes numériques"""
    return [f.name for f in df.schema.fields 
            if isinstance(f.dataType, (IntegerType, DoubleType, FloatType))]

def get_categorical_cols(df):
    """Retourner les colonnes catégorielles"""
    return [f.name for f in df.schema.fields if isinstance(f.dataType, StringType)]

def count_missing_values(df):
    """Compter les valeurs manquantes par colonne"""
    return df.select([
        count(when(isnan(col(c)) | col(c).isNull(), c)).alias(c) 
        for c in df.columns
    ])

def detect_outliers_iqr(df, column):
    """Détecter les outliers avec la méthode IQR"""
    q1, q3 = df.approxQuantile(column, [0.25, 0.75], 0.05)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    outlier_count = df.filter((col(column) < lower) | (col(column) > upper)).count()
    return {
        'Q1': q1, 'Q3': q3, 'IQR': iqr,
        'lower_bound': lower, 'upper_bound': upper,
        'outlier_count': outlier_count
    }
