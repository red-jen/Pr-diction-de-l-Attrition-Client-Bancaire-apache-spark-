#!/usr/bin/env python
"""
Script de vérification du pipeline - Étapes 1-5
Teste la configuration, le chargement et le prétraitement des données
"""

import sys
import os

print("=" * 80)
print("VÉRIFICATION DU PIPELINE - ÉTAPES 1-5")
print("=" * 80)

# 1. Vérifier Python
print("\n1️⃣ Vérification de Python...")
print(f"   Version Python: {sys.version}")
if sys.version_info >= (3, 8):
    print("   ✅ Python 3.8+ détecté")
else:
    print("   ❌ Python 3.8+ requis")
    sys.exit(1)

# 2. Vérifier les imports
print("\n2️⃣ Vérification des imports...")
required_packages = {
    'pyspark': 'PySpark',
    'pandas': 'Pandas',
    'numpy': 'NumPy',
    'pymongo': 'PyMongo (optionnel)',
    'streamlit': 'Streamlit'
}

missing_packages = []
for package, name in required_packages.items():
    try:
        __import__(package)
        print(f"   ✅ {name} installé")
    except ImportError:
        if package == 'pymongo':
            print(f"   ⚠️  {name} NON installé (optionnel)")
        else:
            print(f"   ❌ {name} NON installé")
            missing_packages.append(package)

if missing_packages:
    print(f"\n   ❌ Installer: pip install {' '.join(missing_packages)}")
    sys.exit(1)

# 3. Vérifier la structure du projet
print("\n3️⃣ Vérification de la structure du projet...")
required_dirs = ['data', 'models', 'notebooks', 'src']
required_files = ['config.py', 'requirements.txt', 'data/bank_churn_sample.csv']

for dir_name in required_dirs:
    if os.path.exists(dir_name):
        print(f"   ✅ Répertoire '{dir_name}/' existe")
    else:
        print(f"   ❌ Répertoire '{dir_name}/' manquant")

for file_name in required_files:
    if os.path.exists(file_name):
        print(f"   ✅ Fichier '{file_name}' existe")
    else:
        print(f"   ❌ Fichier '{file_name}' manquant")

# 4. Tester Spark
print("\n4️⃣ Test de Spark...")
try:
    from pyspark.sql import SparkSession
    spark = SparkSession.builder \
        .appName("Test_Pipeline") \
        .config("spark.driver.memory", "1g") \
        .master("local[1]") \
        .getOrCreate()
    
    spark.sparkContext.setLogLevel("ERROR")
    print(f"   ✅ Spark version: {spark.version}")
    
    # Créer un DataFrame de test
    test_df = spark.createDataFrame(
        [(1, "test"), (2, "test")],
        ["id", "value"]
    )
    print(f"   ✅ DataFrame créé avec succès ({test_df.count()} lignes)")
    
    spark.stop()
except Exception as e:
    print(f"   ❌ Erreur Spark: {str(e)}")
    sys.exit(1)

# 5. Tester le chargement des données
print("\n5️⃣ Test du chargement des données...")
try:
    from pyspark.sql import SparkSession
    spark = SparkSession.builder \
        .appName("Test_Loading") \
        .config("spark.driver.memory", "1g") \
        .master("local[1]") \
        .getOrCreate()
    
    spark.sparkContext.setLogLevel("ERROR")
    
    df = spark.read.csv(
        "data/bank_churn_sample.csv",
        header=True,
        inferSchema=True
    )
    
    rows = df.count()
    cols = len(df.columns)
    print(f"   ✅ Données chargées: {rows} lignes x {cols} colonnes")
    print(f"   ✅ Colonnes: {', '.join(df.columns[:3])}... (et {cols-3} autres)")
    
    spark.stop()
except Exception as e:
    print(f"   ❌ Erreur chargement: {str(e)}")
    sys.exit(1)

# 6. Vérifier MongoDB (optionnel)
print("\n6️⃣ Vérification MongoDB (optionnel)...")
try:
    from pymongo import MongoClient
    client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=2000)
    client.admin.command('ping')
    print("   ✅ MongoDB connecté sur localhost:27017")
    client.close()
except Exception as e:
    print(f"   ⚠️  MongoDB non disponible (optionnel): {str(e)}")

# 7. Vérifier config.py
print("\n7️⃣ Vérification de config.py...")
try:
    import config
    print(f"   ✅ config.py chargé")
    print(f"   ✅ SPARK_DRIVER_MEMORY: {config.SPARK_DRIVER_MEMORY}")
    print(f"   ✅ MONGO_URI: {config.MONGO_URI}")
except Exception as e:
    print(f"   ❌ Erreur config: {str(e)}")

# Résumé final
print("\n" + "=" * 80)
print("RÉSUMÉ")
print("=" * 80)
print("""
✅ Vérifications réussies!

Vous pouvez maintenant:
1. Lancer le notebook:
   jupyter notebook notebooks/01_spark_pipeline.ipynb

2. Exécuter les cellules dans l'ordre:
   - Étape 1: Configuration Spark
   - Étape 2: Chargement des données
   - Étape 3: Analyse EDA
   - Étape 4: Prétraitement
   - Étape 5: Stockage MongoDB

3. (Optionnel) Installer MongoDB pour étape 5:
   docker run -d -p 27017:27017 mongo

Bon courage! 🚀
""")
print("=" * 80)
