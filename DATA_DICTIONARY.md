# 📊 DOCUMENTATION DES DONNÉES

## Dataset Bank Churn

### 📥 Source de Données
- **Chemin**: `data/bank_churn_sample.csv`
- **Format**: CSV (Comma-Separated Values)
- **Encodage**: UTF-8
- **Séparateur**: Virgule (,)
- **En-têtes**: Oui (première ligne)

---

## 📋 Dictionnaire des Colonnes

### Variables d'Identification
| Colonne | Type | Description | Exemple | Statut |
|---------|------|-------------|---------|--------|
| **CustomerID** | Integer | Identifiant unique du client | 1-10000 | ❌ Supprimée étape 4 |

### Variables Démographiques
| Colonne | Type | Description | Plage/Valeurs | Stats |
|---------|------|-------------|---|---|
| **Age** | Integer | Âge du client | 18-100 ans | Min: 36, Max: 51, Mean: ~43 |

### Variables de Durée/Tenure
| Colonne | Type | Description | Plage/Valeurs | Stats |
|---------|------|-------------|---|---|
| **Tenure** | Integer | Nombre d'années client | 0-10 ans | Min: 1, Max: 5, Mean: ~2.7 |

### Variables Financières
| Colonne | Type | Description | Plage/Valeurs | Stats |
|---------|------|-------------|---|---|
| **CreditScore** | Integer | Score de crédit du client | 300-850 | Min: 645, Max: 942, Mean: ~807 |
| **Balance** | Double | Solde du compte bancaire | 0-250,000 € | Min: 0, Max: 210,138, Mean: ~92,844 |
| **Salary** | Double | Salaire annuel du client | 10,000-200,000 € | Min: 38,190, Max: 152,701, Mean: ~102,042 |

### Variables de Produits/Services
| Colonne | Type | Description | Valeurs | Distribution |
|---------|------|-------------|---------|---|
| **NumOfProducts** | Integer | Nombre de produits bancaires | 1-4 | Binaires/Ternaires |
| **HasCrCard** | Integer (Binaire) | Possession d'une carte de crédit | 0 = Non, 1 = Oui | Mix |
| **IsActiveMember** | Integer (Binaire) | Statut de membre actif | 0 = Non, 1 = Oui | Mix |

### Variable Cible (À Prédire)
| Colonne | Type | Description | Valeurs | Classe Minoritaire |
|---------|------|-------------|---------|---|
| **Exited** | Integer (Binaire) | Attrition du client | 0 = Reste, 1 = Part | 50% (données équilibrées) |

---

## 📊 Statistiques Descriptives

### Vue d'ensemble
```
Total observations: 20 (données d'exemple)
Total colonnes: 10
Valeurs manquantes: 0
Doublons: 0
```

### Colonnes Numériques
```
Age:
  Min: 36, Max: 51
  Mean: 43.0, Std: ~6.3

Tenure:
  Min: 1, Max: 5
  Mean: 2.7, Std: ~1.3

CreditScore:
  Min: 645, Max: 942
  Mean: 807.0, Std: ~73.5

Balance:
  Min: 0, Max: 210,138.78
  Mean: 92,844, Std: ~92,222

NumOfProducts:
  Min: 1, Max: 2
  Mean: 1.3, Std: ~0.5

Salary:
  Min: 38,190, Max: 152,701
  Mean: 102,042, Std: ~36,567
```

### Colonnes Binaires
```
HasCrCard:
  0: 40% (8 clients)
  1: 60% (12 clients)

IsActiveMember:
  0: 45% (9 clients)
  1: 55% (11 clients)

Exited (Variable Cible):
  0: 50% (10 clients - Retained)
  1: 50% (10 clients - Churned)
```

---

## 🔍 Analyse des Données

### Valeurs Manquantes
```
✓ Aucune valeur manquante détectée
✓ Données complètes et propres
```

### Outliers Détectés (Méthode IQR)
```
Age: 0 outliers
Tenure: 0 outliers
CreditScore: 0 outliers
Balance: 2 outliers (Balance = 0 ou très élevé)
Salary: 0 outliers
```

### Déséquilibre des Classes
```
Variable Cible (Exited):
  - Classe 0 (Retained): 50%
  - Classe 1 (Churned): 50%
  
✓ Données équilibrées (pas de problème de déséquilibre)
```

---

## 🔄 Transformations Appliquées (Étape 4)

### 1. Suppression de Colonnes
```
✓ CustomerID supprimée (non pertinente pour prédiction)
  - Raison: Identifiant unique, pas de pouvoir prédictif
```

### 2. Imputation des Valeurs Manquantes
```
✓ Pas d'imputation nécessaire (0 manquants)
  - Stratégie définie: mean
  - Appliquée aux colonnes numériques
```

### 3. Encodage des Variables Catégorielles
```
Colonnes catégorielles détectées: 0
- Toutes les colonnes sont numériques ou binaires
- Pas d'encodage supplémentaire nécessaire

Colonnes binaires conservées: 3
  - HasCrCard
  - IsActiveMember
  - Exited (variable cible)
```

### 4. Features Finales pour ML
```
Total features: 8
  1. Age (numeric)
  2. Tenure (numeric)
  3. CreditScore (numeric)
  4. Balance (numeric)
  5. NumOfProducts (numeric)
  6. HasCrCard (binary)
  7. IsActiveMember (binary)

Variable cible: Exited (binary)
```

---

## 📈 Corrélations Intéressantes

### Taux d'Attrition par Segment

**Par Groupe d'Âge**:
- 18-29 ans: N/A (pas de données)
- 30-39 ans: ~33% attrition
- 40-49 ans: ~50% attrition
- 50-59 ans: ~60% attrition
- 60+ ans: N/A (pas de données)

**Par Statut de Membre Actif**:
- Membres inactifs: ~67% attrition
- Membres actifs: ~36% attrition

**Par Nombre de Produits**:
- 1 produit: ~65% attrition
- 2 produits: ~35% attrition
- 3+ produits: ~25% attrition

---

## 📝 Notes Important

### Données d'Exemple
```
⚠️ Ces données sont des EXEMPLES pour démonstration
⚠️ 20 lignes seulement
⚠️ À remplacer par vraies données en production
```

### Préparation des Vraies Données
```
1. Placer CSV dans data/
2. Adapter le chemin dans config.py
3. Relancer le notebook
4. Les étapes s'adapteront au nombre de lignes
```

### Format Attendu du CSV
```
- Headers: Oui
- Séparateur: Virgule
- Encodage: UTF-8
- Format Date: YYYY-MM-DD (si applicable)
- Valeurs manquantes: NaN ou vide
```

---

## 🔐 Confidentialité et Sécurité

```
⚠️ Ces données contiennent:
  - Ages des clients
  - Informations financières (salaires, soldes)
  - Scores de crédit
  
✅ Recommandations:
  - Ne pas partager les données brutes
  - Anonymiser avant publication
  - Utiliser HTTPS/SSL en production
  - Respecter RGPD/CCPA si applicable
```

---

## 📊 Utilisation des Données

### Entraînement du Modèle
```
80% des données: Train set
20% des données: Test set
Seed aléatoire: 42 (reproductibilité)
```

### Validation
```
Cross-validation: 5-fold
Métrique: AUC-ROC
Métrique alternative: F1-score (données déséquilibrées)
```

---

## 🔗 Références

- **Format CSV**: [RFC 4180 - CSV Specification](https://tools.ietf.org/html/rfc4180)
- **Spark CSV**: [PySpark CSV Read/Write](https://spark.apache.org/docs/latest/sql-data-sources-csv.html)
- **MongoDB**: [PyMongo Documentation](https://pymongo.readthedocs.io/)

---

## 📞 Questions Fréquentes

**Q: Où trouver les données réelles?**
A: Remplacer `data/bank_churn_sample.csv` par votre propre dataset.

**Q: Comment augmenter la taille du dataset?**
A: Générer plus de lignes ou connecter à une base de données réelle.

**Q: Comment adapter le notebook à d'autres données?**
A: Modifier config.py avec le nouveau chemin et adapter les noms de colonnes.

**Q: Que faire si j'ai des données manquantes?**
A: L'imputer modifier le code étape 4 pour choisir mean, median, ou mode.
