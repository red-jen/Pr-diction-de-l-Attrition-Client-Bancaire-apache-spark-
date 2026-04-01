# 🏦 Prédiction Attrition Client Bancaire - PySpark

Pipeline complet de Machine Learning avec PySpark pour prédire l'attrition des clients bancaires.

## 🚀 Démarrage Rapide

### 1. Installation
```powershell
pip install -r requirements.txt
```

### 2. Lancer le Pipeline
Ouvrir `notebooks/complete_pipeline.ipynb` dans Jupyter/VS Code

### 3. Si Spark est LENT (40+ minutes)
**Exécutez d'abord la cellule de diagnostic** dans le notebook !

**Problème probable**: Java non installé ou mal configuré

**Solution**:
1. Installer Java JDK 11: https://adoptium.net/
2. Ajouter `JAVA_HOME` aux variables d'environnement
3. Redémarrer VS Code

## 📁 Structure
```
├── notebooks/
│   └── complete_pipeline.ipynb    # Pipeline complet (9 étapes)
├── data/
│   └── bank_churn_sample.csv      # Données d'exemple
├── app.py                          # Application Streamlit
├── config.py                       # Configuration Spark
└── requirements.txt                # Dépendances
```

## 🎯 Pipeline (9 Étapes)
1. ⚙️ Configuration Spark
2. 📊 Chargement données CSV
3. 🔍 Analyse exploratoire (EDA)
4. 🛠️ Prétraitement
5. 💾 Stockage MongoDB
6. 🤖 Pipeline ML (RandomForest)
7. 🔄 Cross-validation
8. 📈 Évaluation
9. 🌐 Déploiement Streamlit

## ⚡ Problèmes Courants

### Spark lent à démarrer?
- **Normal**: 10-30 secondes première fois
- **Problème**: 40+ minutes = Java manquant/mal configuré
- **Fix**: Cellule de diagnostic dans le notebook

### MongoDB requis?
- Non pour étapes 1-4 et 6-9
- Oui seulement pour étape 5 (stockage)

## 📦 Déploiement
```powershell
streamlit run app.py
```
Pipeline de Machine Learning Distribué avec Apache Spark
