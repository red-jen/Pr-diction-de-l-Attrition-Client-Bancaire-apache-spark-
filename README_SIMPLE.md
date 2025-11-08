# PySpark Bank Churn Prediction Pipeline

Pipeline ML pour prédire l'attrition de clients bancaires avec PySpark et MongoDB.

## Installation rapide

```bash
# Créer environnement virtuel
python -m venv venv
venv\Scripts\activate  # Windows ou source venv/bin/activate

# Installer dépendances
pip install -r requirements.txt

# Lancer le notebook
jupyter notebook notebooks/pipeline.ipynb
```

## Architecture

**Étape 1**: Configuration Spark  
**Étape 2**: Chargement CSV → DataFrame  
**Étape 3**: Analyse EDA (stats, outliers, groupby)  
**Étape 4**: Prétraitement (imputation, encodage)  
**Étape 5**: Sauvegarde MongoDB  

## Exécution

1. Ouvrir `notebooks/pipeline.ipynb` dans Jupyter
2. Exécuter les cellules dans l'ordre
3. Les résultats s'affichent directement

## Données

- Source: `data/bank_churn_sample.csv`
- 20 lignes exemple (adapter avec vos données)
- Colonnes: Age, CreditScore, Balance, Salary, IsActiveMember, Exited (target), etc.

## Configuration

Éditer `config.py` pour:
- Chemin des données
- URI MongoDB
- Paramètres Spark

## Options

- **MongoDB**: Sauvegarde optionnelle des données prétraitées
- **Spark**: Adapter `SPARK_DRIVER_MEMORY` selon vos ressources

## Note

Ce pipeline implémente les étapes 1-5. Les étapes 6-9 (entraînement, évaluation, déploiement) sont à ajouter.
