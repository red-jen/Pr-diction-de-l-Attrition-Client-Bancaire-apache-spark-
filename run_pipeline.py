#!/usr/bin/env python
"""
Quick start - Exécute directement le pipeline sans Jupyter
Alternative rapide pour tester sans interface Jupyter
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.ml.feature import Imputer, StringIndexer, OneHotEncoder
from pyspark.sql.types import IntegerType, DoubleType, FloatType, StringType

# ===== ÉTAPE 1: Configuration Spark =====
print("ÉTAPE 1: Configuration Spark")
spark = SparkSession.builder \
    .appName("Bank_Churn") \
    .config("spark.driver.memory", "2g") \
    .getOrCreate()

print(f"✓ Spark version: {spark.version}")
print(f"✓ Master: {spark.sparkContext.master}\n")

# ===== ÉTAPE 2: Chargement des données =====
print("ÉTAPE 2: Chargement des données")
df = spark.read.csv("data/bank_churn_sample.csv", header=True, inferSchema=True)

print(f"✓ Données chargées: {df.count()} lignes, {len(df.columns)} colonnes")
print(f"✓ Colonnes: {df.columns}\n")
print("Schéma:")
df.printSchema()
print("\nAperçu (3 premières lignes):")
df.show(3)

# ===== ÉTAPE 3: Analyse Exploratoire (EDA) =====
print("\n" + "="*50)
print("ÉTAPE 3: Analyse Exploratoire")
print("="*50)

# Statistiques descriptives
print("\n1. Statistiques descriptives:")
df.describe().show()

# Valeurs manquantes
print("\n2. Valeurs manquantes:")
missing = df.select([count(when(isnan(col(c)) | col(c).isNull(), c)).alias(c) for c in df.columns])
missing.show()

# Outliers
print("\n3. Outliers détectés (exemples):")
numeric_cols = [f.name for f in df.schema.fields if isinstance(f.dataType, (IntegerType, DoubleType, FloatType))]

for col_name in numeric_cols[:3]:
    q1, q3 = df.approxQuantile(col_name, [0.25, 0.75], 0.05)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    outliers = df.filter((col(col_name) < lower) | (col(col_name) > upper)).count()
    print(f"  {col_name}: Q1={q1:.1f}, Q3={q3:.1f}, Outliers={outliers}")

# Taux d'attrition
print("\n4. Taux d'attrition:")
df.groupBy("Exited").agg(
    count("*").alias("Count"),
    (sum("Exited")/count("*")*100).alias("ChurnRate %")
).show()

# ===== ÉTAPE 4: Prétraitement =====
print("\n" + "="*50)
print("ÉTAPE 4: Prétraitement")
print("="*50)

# Supprimer CustomerID
df_clean = df.drop("CustomerID")
print(f"\n✓ CustomerID supprimée")

# Imputation
numeric_cols = [f.name for f in df_clean.schema.fields if isinstance(f.dataType, (IntegerType, DoubleType, FloatType))]
imputer = Imputer(inputCols=numeric_cols, outputCols=numeric_cols, strategy="mean")
df_imputed = imputer.fit(df_clean).transform(df_clean)
print(f"✓ Imputation effectuée")

# Encodage
cat_cols = [f.name for f in df_imputed.schema.fields if isinstance(f.dataType, StringType)]
indexers = [StringIndexer(inputCol=col, outputCol=f"{col}_idx", handleInvalid="keep") for col in cat_cols]
encoders = [OneHotEncoder(inputCol=f"{col}_idx", outputCol=f"{col}_enc") for col in cat_cols]

df_processed = df_imputed
for indexer in indexers:
    df_processed = indexer.fit(df_processed).transform(df_processed)
for encoder in encoders:
    df_processed = encoder.fit(df_processed).transform(df_processed)

# Sélectionner features finales
feature_cols = numeric_cols + [f"{col}_enc" for col in cat_cols]
df_final = df_processed.select(feature_cols + ["Exited"])

print(f"✓ Encodage effectué")
print(f"✓ Données finales: {df_final.count()} lignes x {len(df_final.columns)} colonnes")
print("\nAperçu données prétraitées:")
df_final.show(3)

# ===== ÉTAPE 5: MongoDB =====
print("\n" + "="*50)
print("ÉTAPE 5: Stockage MongoDB")
print("="*50)

try:
    from pymongo import MongoClient
    
    MONGO_URI = "mongodb://localhost:27017/"
    MONGO_DB = "bank_churn"
    MONGO_COLLECTION = "preprocessed_data"
    
    df_pandas = df_final.toPandas()
    records = df_pandas.to_dict("records")
    
    client = MongoClient(MONGO_URI)
    db = client[MONGO_DB]
    collection = db[MONGO_COLLECTION]
    
    collection.delete_many({})
    result = collection.insert_many(records)
    
    print(f"✓ {len(result.inserted_ids)} documents insérés dans MongoDB")
    
    client.close()
    
except ImportError:
    print("⚠️ PyMongo non installé - skip MongoDB")
except Exception as e:
    print(f"⚠️ MongoDB non disponible: {str(e)}")

print("\n" + "="*50)
print("✓ PIPELINE COMPLÉTÉ")
print("="*50)
print(f"Données finales: {df_final.count()} lignes x {len(df_final.columns)} colonnes")
print("Prêt pour les étapes 6-9 (ML training, evaluation, deployment)")

spark.stop()
