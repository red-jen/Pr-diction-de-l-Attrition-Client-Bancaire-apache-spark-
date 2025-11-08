# ÉTAPES COMPLÉTÉES DU PIPELINE

## ✅ Étapes 1-5 : COMPLÉTÉES

### Étape 1 : Configuration et Initialisation de Spark ✅
**Fichier**: `notebooks/01_spark_pipeline.ipynb` (Cellule 1-3)

**Implémentation**:
- Création d'une session Spark optimisée avec configuration distribuée
- Affichage de la version de Spark
- Configuration des paramètres de performance (driver memory, executor memory, adaptive optimization)

**Code exemple**:
```python
spark = SparkSession.builder \
    .appName("Bank_Churn_Prediction") \
    .config("spark.driver.memory", "2g") \
    .config("spark.executor.memory", "2g") \
    .config("spark.sql.adaptive.enabled", "true") \
    .getOrCreate()

print(f"✓ Spark version: {spark.version}")
```

---

### Étape 2 : Chargement des Données ✅
**Fichier**: `notebooks/01_spark_pipeline.ipynb` (Cellule 4-6)

**Implémentation**:
- Chargement des données CSV dans un DataFrame Spark
- Affichage du schéma complet avec `printSchema()`
- Affichage d'un aperçu des 5 premières lignes

**Code exemple**:
```python
df = spark.read.csv(
    "../data/bank_churn_sample.csv",
    header=True,
    inferSchema=True,
    sep=","
)

df.printSchema()
df.show(5)
```

---

### Étape 3 : Analyse Exploratoire des Données (EDA) ✅
**Fichier**: `notebooks/01_spark_pipeline.ipynb` (Cellule 7-10)

**Implémentation**:

#### 3.1 - Statistiques Descriptives
```python
df.describe().show()
```
Affiche min, max, mean, stddev pour toutes les colonnes numériques

#### 3.2 - Identification des Valeurs Manquantes
```python
missing_counts = df.select([
    count(when(isnan(col) | col.isNull(), col)).alias(col)
    for col in df.columns
])
```
- Compte le nombre de valeurs manquantes par colonne
- Calcule le pourcentage de manquants

#### 3.3 - Détection des Outliers (Méthode IQR)
```python
quantiles = df.approxQuantile(column, [0.25, 0.75], 0.05)
Q1, Q3 = quantiles[0], quantiles[1]
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
```
- Utilise les quantiles approximatifs pour performance
- Identifie les valeurs en dehors des limites [Q1-1.5*IQR, Q3+1.5*IQR]

#### 3.4 - Analyse Groupée
```python
df.groupBy("Exited").agg(
    count("*").alias("Count"),
    (count("*") / total_rows * 100).alias("Percentage")
).show()
```
- Distribution de la variable cible (Exited)
- Taux d'attrition par groupe d'âge
- Taux d'attrition par statut de membre actif
- Taux d'attrition par nombre de produits

---

### Étape 4 : Prétraitement des Données ✅
**Fichier**: `notebooks/01_spark_pipeline.ipynb` (Cellule 11-13)

**Implémentation**:

#### 4.1 - Suppression des Colonnes Non Pertinentes
```python
df_cleaned = df.drop("CustomerID")
```
- Supprime CustomerID (identifiant non prédictif)

#### 4.2 - Imputation des Valeurs Manquantes
```python
imputer = Imputer(
    inputCols=numeric_cols,
    outputCols=numeric_cols,
    strategy="mean"
)
df_imputed = imputer.fit(df_cleaned).transform(df_cleaned)
```
- Stratégie: Moyenne (mean)
- Alternative possible: median, mode
- Appliquée uniquement aux colonnes numériques

#### 4.3 - Encodage des Variables Catégorielles
```python
string_indexers = [
    StringIndexer(inputCol=col, outputCol=f"{col}_indexed")
    for col in categorical_cols
]

one_hot_encoders = [
    OneHotEncoder(inputCol=f"{col}_indexed", outputCol=f"{col}_encoded")
    for col in categorical_cols
]
```
- Utilise StringIndexer pour transformer les catégories en indices
- Utilise OneHotEncoder pour créer des features binaires

---

### Étape 5 : Stockage Intermédiaire dans MongoDB ✅
**Fichier**: `notebooks/01_spark_pipeline.ipynb` (Cellule 14-15)

**Implémentation**:

#### 5.1 - Conversion et Sauvegarde
```python
from pymongo import MongoClient

# Conversion Spark → Pandas → Dictionnaires
df_pandas = df_final.toPandas()
records = df_pandas.to_dict("records")

# Insertion dans MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["bank_churn_db"]
collection = db["preprocessed_data"]
collection.insert_many(records)
```

**Configuration MongoDB**:
- URI: `mongodb://localhost:27017/`
- Base de données: `bank_churn_db`
- Collection: `preprocessed_data`
- Nombre de documents: `df.count()`

#### 5.2 - Résumé du Prétraitement
- Colonnes supprimées: 1 (CustomerID)
- Valeurs manquantes: Imputées (stratégie: mean)
- Variables catégorielles: Encodées (StringIndexer + OneHotEncoder)
- Données prétraitées: Sauvegardées dans MongoDB

---

## 📊 RÉSULTATS DU PRÉTRAITEMENT

### Données d'Entrée
- Nombre d'observations: 20 (exemple)
- Nombre de colonnes: 10
- Variable cible: Exited (0: non attrition, 1: attrition)
- Taux d'attrition: ~50% (sur données d'exemple)

### Données de Sortie
- Nombre d'observations: 20 (inchangé)
- Nombre de features: ~15-20 (après one-hot encoding)
- Colonnes supprimées: CustomerID
- Colonnes encodées: Variables catégorielles

---

## 📁 FICHIERS CRÉÉS

### Fichiers de Configuration
- `config.py` - Configuration centralisée du projet
- `requirements.txt` - Dépendances Python
- `.env.example` - Variables d'environnement
- `README_NEW.md` - Documentation complète

### Fichiers de Code
- `notebooks/01_spark_pipeline.ipynb` - Notebook principal avec étapes 1-5
- `src/utils.py` - Fonctions utilitaires réutilisables
- `data/bank_churn_sample.csv` - Données d'exemple

### Fichiers de Données
- `models/` - Répertoire pour modèles entraînés
- `data/` - Répertoire pour données

---

## 🔄 PROCHAINES ÉTAPES (À IMPLÉMENTER)

### Étape 6 : Construction du Pipeline ML
**À faire dans**: `02_model_training.ipynb`

Tâches:
- [ ] Récupérer les données prétraitées de MongoDB
- [ ] Gestion du déséquilibre de classes (undersampling ou SMOTE)
- [ ] VectorAssembler: assembler toutes les features
- [ ] StandardScaler ou MinMaxScaler: normaliser les features
- [ ] Split train/test: randomSplit([0.8, 0.2], seed=42)
- [ ] Construire un Pipeline MLlib complet

### Étape 7 : Entraînement et Validation Croisée
**À faire dans**: `02_model_training.ipynb`

Tâches:
- [ ] Définir le modèle: LogisticRegression (ou RandomForest, GradientBoostedTrees)
- [ ] ParamGridBuilder: définir grille d'hyperparamètres
- [ ] CrossValidator: validation croisée 5-fold
- [ ] Entraîner le modèle final sur train_df
- [ ] Sauvegarder le meilleur modèle

### Étape 8 : Évaluation du Modèle
**À faire dans**: `03_model_evaluation.ipynb`

Tâches:
- [ ] model.transform(test_df): faire des prédictions
- [ ] Calculer AUC-ROC, Accuracy, Precision, Recall, F1-score
- [ ] Générer une matrice de confusion
- [ ] Afficher des graphiques d'évaluation
- [ ] Analyser les erreurs de prédiction

### Étape 9 : Sauvegarde et Déploiement
**À faire dans**: `streamlit_app.py`

Tâches:
- [ ] model.write().save(): sauvegarder le modèle
- [ ] Créer une interface Streamlit pour prédictions en temps réel
- [ ] Charger le modèle dans l'app
- [ ] Formulaire d'entrée utilisateur
- [ ] Affichage des résultats avec probabilités
- [ ] Dashboard de métriques du modèle

---

## ✨ BONNES PRATIQUES APPLIQUÉES

### Optimisation Spark ✅
- Transformations chaînées avant action finale
- Optimisation du plan logique par Spark
- Cache utilisé avec parcimonie

### Code Quality ✅
- Fonctions bien documentées dans `utils.py`
- Configuration centralisée dans `config.py`
- Fichiers organisés par répertoires logiques
- Noms de variables explicites

### Reproductibilité ✅
- Random seed défini (42)
- Configuration externalizada
- Données d'exemple fournies

### Documentation ✅
- README complet avec architecture
- Comments dans le code
- Fichiers requirements.txt

---

## 🚀 COMMENT UTILISER

### Installation
```bash
pip install -r requirements.txt
```

### Lancer le notebook
```bash
jupyter notebook notebooks/01_spark_pipeline.ipynb
```

### Configurer MongoDB (optionnel)
```bash
docker run -d -p 27017:27017 --name mongodb mongo:latest
```

### Personnaliser
Éditer `config.py` pour adapter les paramètres à vos besoins.

---

## 📞 SUPPORT

Pour questions sur les étapes complétées ou le code, consultez:
1. Les comments dans le notebook
2. Les docstrings dans `utils.py`
3. La documentation Spark: https://spark.apache.org/docs/
4. La documentation MLlib: https://spark.apache.org/docs/latest/ml-guide.html
