# Pipeline PySpark pour la Prédiction d'Attrition Client Bancaire

## 📋 Table des Matières

1. [Contexte du Projet](#contexte-du-projet)
2. [Architecture](#architecture)
3. [Étapes du Pipeline](#étapes-du-pipeline)
4. [Installation et Configuration](#installation-et-configuration)
5. [Utilisation](#utilisation)
6. [Structure du Projet](#structure-du-projet)

## 🎯 Contexte du Projet

Dans le secteur bancaire, anticiper la perte de clients est essentiel pour réduire le taux d'attrition et renforcer la fidélisation. Ce projet exploite la puissance de **PySpark** pour analyser de grands volumes de données, **MLlib** pour entraîner un modèle prédictif, **MongoDB** pour stocker les données transformées, et **Streamlit** pour visualiser les résultats et faciliter la prise de décision.

En tant que développeur en intelligence artificielle, ce projet vous permet de concevoir et d'implémenter l'ensemble du pipeline de machine learning, depuis la préparation des données jusqu'au déploiement du modèle.

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Données Brutes (CSV)                    │
└──────────────────────────┬──────────────────────────────────┘
                           │
                ┌──────────▼──────────┐
                │ Étape 1: Configuration │
                │   Spark Session      │
                └──────────┬──────────┘
                           │
                ┌──────────▼──────────┐
                │ Étape 2: Chargement │
                │ CSV → DataFrame     │
                └──────────┬──────────┘
                           │
                ┌──────────▼──────────┐
                │ Étape 3: EDA         │
                │ Stats & Outliers    │
                └──────────┬──────────┘
                           │
                ┌──────────▼──────────┐
                │ Étape 4: Prétraitement
                │ Nettoyage & Encodage│
                └──────────┬──────────┘
                           │
                ┌──────────▼──────────┐
                │ Étape 5: MongoDB    │
                │ Stockage Données    │
                └──────────┬──────────┘
                           │
                ┌──────────▼──────────┐
                │ Étape 6: Pipeline ML │
                │ Features Assembly   │
                └──────────┬──────────┘
                           │
         ┌─────────────────┴─────────────────┐
         │                                   │
    ┌────▼────┐                        ┌────▼─────┐
    │ Train   │                        │Test Set  │
    │  Set    │                        │(20%)     │
    │  (80%)  │                        └────┬─────┘
    └────┬────┘                             │
         │         ┌──────────────────────┐ │
         └────────▶│ Étape 7: Entraînement │◀┘
                  │ & Validation Croisée  │
                  └──────────┬────────────┘
                             │
                  ┌──────────▼──────────┐
                  │ Étape 8: Évaluation │
                  │ AUC, Acc, F1-Score  │
                  └──────────┬──────────┘
                             │
                  ┌──────────▼──────────┐
                  │ Étape 9: Déploiement │
                  │ Modèle + Streamlit  │
                  └─────────────────────┘
```

## 📊 Étapes du Pipeline

### **Étape 1 : Configuration et Initialisation de Spark** ✅
- Créer une session Spark optimisée pour le traitement distribué
- Vérifier la version de Spark
- Configurer les paramètres de performance

### **Étape 2 : Chargement des Données** ✅
- Charger les données brutes au format CSV
- Afficher le schéma des colonnes
- Afficher un aperçu des données (5 premières lignes)

### **Étape 3 : Analyse Exploratoire des Données (EDA)** ✅
- Statistiques descriptives globales
- Identification des valeurs manquantes
- Détection des outliers (méthode IQR)
- Analyse groupée avec agrégations

### **Étape 4 : Prétraitement des Données** ✅
- Suppression des colonnes non pertinentes
- Imputation des valeurs manquantes (stratégie: mean)
- Encodage des variables catégorielles (StringIndexer + OneHotEncoder)

### **Étape 5 : Stockage Intermédiaire dans MongoDB** ✅
- Conversion DataFrame Spark → Pandas → Dictionnaires
- Insertion dans MongoDB pour industrialisation

### **Étape 6 : Construction du Pipeline ML** (À venir)
- Récupération des données prétraitées
- Gestion du déséquilibre de classes
- Assemblage des features (VectorAssembler)
- Normalisation des features (StandardScaler)
- Séparation train/test (80/20)

### **Étape 7 : Entraînement et Validation Croisée** (À venir)
- Optimisation des hyperparamètres (ParamGridBuilder)
- Cross-validation avec BinaryClassificationEvaluator
- Entraînement du modèle final

### **Étape 8 : Évaluation du Modèle** (À venir)
- Prédictions sur le jeu de test
- Calcul des métriques: AUC-ROC, Accuracy, Precision, Recall, F1-score
- Matrice de confusion

### **Étape 9 : Sauvegarde et Déploiement** (À venir)
- Sauvegarde du modèle au format natif Spark
- Interface de prédiction avec Streamlit

## 🚀 Installation et Configuration

### Prérequis
- Python 3.8+
- PySpark 3.0+
- MongoDB (optionnel, pour étape 5)
- Jupyter Notebook

### Installation

1. **Cloner le projet**
   ```bash
   git clone <repository-url>
   cd Pr-diction-de-l-Attrition-Client-Bancaire-apache-spark-
   ```

2. **Créer un environnement virtuel**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Installer les dépendances**
   ```bash
   pip install pyspark pandas numpy pymongo jupyter streamlit scikit-learn
   ```

4. **Configurer MongoDB** (optionnel)
   ```bash
   # Installation MongoDB: https://docs.mongodb.com/manual/installation/
   # ou utiliser Docker:
   docker run -d -p 27017:27017 --name mongodb mongo:latest
   ```

## 📖 Utilisation

### Exécuter le notebook principal

```bash
jupyter notebook notebooks/01_spark_pipeline.ipynb
```

### Structure du notebook

Le notebook est divisé en cellules correspondant à chaque étape:

- **Cellules 1-3**: Étape 1 - Configuration Spark
- **Cellules 4-6**: Étape 2 - Chargement des données
- **Cellules 7-10**: Étape 3 - EDA complète
- **Cellules 11-13**: Étape 4 - Prétraitement
- **Cellules 14-15**: Étape 5 - MongoDB

### Personnaliser la configuration

Éditer le fichier `config.py` pour modifier:
- Chemins des données
- Paramètres Spark
- Configuration MongoDB
- Hyperparamètres du modèle

```python
# config.py
SPARK_DRIVER_MEMORY = "2g"
MONGO_URI = "mongodb://localhost:27017/"
TRAIN_TEST_SPLIT_RATIO = [0.8, 0.2]
```

## 📁 Structure du Projet

```
.
├── README.md                          # Ce fichier
├── config.py                          # Configuration du projet
├── notebooks/
│   └── 01_spark_pipeline.ipynb       # Notebook principal (Étapes 1-5)
├── data/
│   └── bank_churn_sample.csv         # Données d'exemple
├── src/
│   └── utils.py                       # Fonctions utilitaires
├── models/                            # Modèles entraînés (À remplir)
│   ├── churn_model/                  # Modèle optimisé
│   └── pipeline/                     # Pipeline complet
└── streamlit_app.py                  # Interface Streamlit (À venir)
```

## 💡 Points Importants

### Optimisation Spark
- ✅ Chaîner plusieurs transformations avant une action finale
- ✅ Profiter de l'optimisation du plan logique
- ⚠️ Utiliser `cache()` ou `persist()` avec parcimonie (mémoire limitée)

### Exemple de bonnes pratiques

```python
# ✅ BON: Transformations chaînées
df_processed = df \
    .filter(col("Age") > 18) \
    .withColumn("age_group", categorize_age(col("Age"))) \
    .cache()  # Cache une seule fois
result = df_processed.count()  # Action déclenchant les calculs

# ❌ MAUVAIS: Trop de caches
df = df.cache()
df = df.withColumn("col1", ...).cache()
df = df.filter(...).cache()  # Gaspille la mémoire
```

## 📊 Dataset d'Exemple

Le fichier `data/bank_churn_sample.csv` contient:
- **CustomerID**: Identifiant unique du client
- **Age**: Âge du client
- **Tenure**: Années d'ancienneté
- **CreditScore**: Score de crédit
- **Balance**: Solde bancaire
- **NumOfProducts**: Nombre de produits
- **IsActiveMember**: Statut de membre actif (0/1)
- **HasCrCard**: Possession d'une carte de crédit (0/1)
- **Salary**: Salaire annuel
- **Exited**: Attrition du client (0/1) - **Variable cible**

## 🔄 Prochaines Étapes

Pour compléter le pipeline:

1. ✅ Étapes 1-5: Implémentées dans `01_spark_pipeline.ipynb`
2. 📝 Créer `02_model_training.ipynb` pour étapes 6-7
3. 📝 Créer `03_model_evaluation.ipynb` pour étape 8
4. 📝 Créer `streamlit_app.py` pour étape 9

## 📚 Ressources

- [PySpark Documentation](https://spark.apache.org/docs/latest/api/python/)
- [MLlib Guide](https://spark.apache.org/docs/latest/ml-guide.html)
- [MongoDB PyMongo](https://pymongo.readthedocs.io/)
- [Streamlit Documentation](https://docs.streamlit.io/)

## 🤝 Contribution

Suggestions et améliorations bienvenues!

## 📄 Licence

Ce projet est fourni à titre éducatif.
