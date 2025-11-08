# 🚀 GUIDE DE DÉMARRAGE RAPIDE

## ⚡ Démarrage en 5 minutes

### 1️⃣ Installation des dépendances

```bash
# Windows (PowerShell)
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python -m venv venv
source venv/bin/activate

# Installation des packages
pip install -r requirements.txt
```

### 2️⃣ Lancer Jupyter Notebook

```bash
jupyter notebook notebooks/01_spark_pipeline.ipynb
```

### 3️⃣ Exécuter les cellules séquentiellement

Le notebook contient automatiquement les étapes 1-5:

| Étape | Description | Status |
|-------|-------------|--------|
| 1 | Configuration Spark | ✅ FAIT |
| 2 | Chargement CSV | ✅ FAIT |
| 3 | Analyse EDA | ✅ FAIT |
| 4 | Prétraitement | ✅ FAIT |
| 5 | MongoDB Storage | ✅ FAIT |

---

## 📋 Checklist de Configuration

- [ ] Python 3.8+ installé
- [ ] PySpark 3.0+ installé (`pip install pyspark`)
- [ ] Jupyter installé (`pip install jupyter`)
- [ ] MongoDB lancé (optionnel): `docker run -d -p 27017:27017 mongo`
- [ ] Données CSV dans `data/bank_churn_sample.csv`
- [ ] Notebook ouvert et prêt

---

## 🎯 Résumé de chaque étape

### Étape 1: Configuration Spark ✅
```python
spark = SparkSession.builder \
    .appName("Bank_Churn_Prediction") \
    .config("spark.driver.memory", "2g") \
    .getOrCreate()
```
**Sortie attendue**: Version de Spark affichée (ex: "3.5.0")

---

### Étape 2: Chargement Données ✅
```python
df = spark.read.csv("../data/bank_churn_sample.csv", header=True, inferSchema=True)
df.printSchema()
df.show(5)
```
**Sortie attendue**: 
- Schéma de 10 colonnes
- Aperçu de 5 lignes

---

### Étape 3: EDA ✅
```python
# Statistiques
df.describe().show()

# Valeurs manquantes
df.select([count(when(isnan(col) | col.isNull(), col)).alias(col) for col in df.columns]).show()

# Outliers (IQR)
df.approxQuantile("Age", [0.25, 0.75], 0.05)

# Groupby
df.groupBy("Exited").agg(count("*"), (sum("Exited")/count("*")*100)).show()
```
**Sortie attendue**:
- Min/Max/Mean pour chaque colonne
- Nombre de valeurs manquantes: 0 (données propres)
- Limites d'outliers par colonne
- Distribution de la cible (Exited)

---

### Étape 4: Prétraitement ✅
```python
# Suppression
df_cleaned = df.drop("CustomerID")

# Imputation
imputer = Imputer(inputCols=numeric_cols, outputCols=numeric_cols, strategy="mean")
df_imputed = imputer.fit(df_cleaned).transform(df_cleaned)

# Encodage
string_indexers = [StringIndexer(inputCol=col, outputCol=f"{col}_indexed") for col in categorical_cols]
one_hot_encoders = [OneHotEncoder(inputCol=f"{col}_indexed", outputCol=f"{col}_encoded") for col in categorical_cols]
```
**Sortie attendue**:
- DataFrame final: 20 lignes x ~15-20 colonnes
- Pas de valeurs manquantes
- Variables catégorielles encodées en binaires

---

### Étape 5: MongoDB ✅
```python
from pymongo import MongoClient

df_pandas = df_final.toPandas()
records = df_pandas.to_dict("records")

client = MongoClient("mongodb://localhost:27017/")
collection = client["bank_churn_db"]["preprocessed_data"]
collection.insert_many(records)
```
**Sortie attendue**:
- ✓ X documents insérés dans MongoDB
- Collection: `bank_churn_db.preprocessed_data`

---

## 📊 Résultats Attendus

### Avant Prétraitement
```
10 colonnes
20 lignes
1 colonne non pertinente (CustomerID)
Mélange de types: numériques, binaires, chaînes
```

### Après Prétraitement
```
~15-20 features
20 lignes
Toutes numériques/encodées
Prêt pour ML
```

---

## 🔧 Troubleshooting

### ❌ "ModuleNotFoundError: No module named 'pyspark'"
```bash
pip install pyspark
```

### ❌ "MongoDB connection refused"
```bash
# Option 1: Lancer MongoDB avec Docker
docker run -d -p 27017:27017 mongo

# Option 2: Ignorer MongoDB (skip étape 5)
# Les étapes 1-4 fonctionnent sans MongoDB
```

### ❌ "Memory error in Spark"
```python
# Augmenter la mémoire dans config.py
SPARK_DRIVER_MEMORY = "4g"  # au lieu de "2g"
SPARK_EXECUTOR_MEMORY = "4g"
```

### ❌ "CSV file not found"
```bash
# Vérifier le chemin relatif
# Doit être exécuté depuis le répertoire racine du projet
# ou adapter le chemin dans la cellule 2 du notebook
```

---

## 💾 Fichiers de Configuration

### `config.py` - Configuration Principale
Adapter ces valeurs selon vos besoins:
```python
SPARK_DRIVER_MEMORY = "2g"           # Augmenter si données volumineuses
MONGO_URI = "mongodb://localhost:27017/"
DATA_PATH = "./data/bank_churn_sample.csv"
```

### `.env.example` - Variables d'Environnement
Copier vers `.env.local` et adapter:
```bash
SPARK_DRIVER_MEMORY=2g
MONGO_URI=mongodb://localhost:27017/
```

---

## 📚 Documentation Supplémentaire

- **`IMPLEMENTATION_ETAPES_1_5.md`** - Détail technique complet
- **`README_NEW.md`** - Architecture globale du projet
- **`src/utils.py`** - Fonctions utilitaires réutilisables

---

## ✨ Que Faire Après ?

### Étapes 6-9 (Prochaines):

1. **Étape 6**: Pipeline ML complet
   - VectorAssembler, StandardScaler
   - Train/test split (80/20)

2. **Étape 7**: Entraînement & Cross-validation
   - ParamGridBuilder pour hyperparamètres
   - BinaryClassificationEvaluator

3. **Étape 8**: Évaluation
   - AUC-ROC, Accuracy, F1-score
   - Matrice de confusion

4. **Étape 9**: Déploiement
   - Streamlit app pour prédictions
   - Interface utilisateur

---

## 🎓 Ressources d'Apprentissage

- [PySpark Documentation](https://spark.apache.org/docs/latest/api/python/)
- [PySpark Cheat Sheet](https://databricks.com/python/spark-cheat-sheet)
- [MLlib Algorithms](https://spark.apache.org/docs/latest/ml-guide.html)

---

## 🆘 Besoin d'Aide ?

1. Vérifier les errors dans le notebook (output des cellules)
2. Consulter `IMPLEMENTATION_ETAPES_1_5.md` pour détails techniques
3. Vérifier que toutes les dépendances sont installées: `pip list`

---

**Bon courage! 🚀**
