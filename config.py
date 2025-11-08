# Configuration simple - Prédiction d'Attrition Client Bancaire

# Spark
SPARK_APP_NAME = "Bank_Churn"
SPARK_DRIVER_MEMORY = "2g"

# Données
DATA_PATH = "./data/bank_churn_sample.csv"

# MongoDB
MONGO_URI = "mongodb://localhost:27017/"
MONGO_DB = "bank_churn"
MONGO_COLLECTION = "preprocessed_data"

# Preprocessing
COLUMNS_TO_DROP = ["CustomerID"]
IMPUTATION_STRATEGY = "mean"

# ML
TRAIN_TEST_RATIO = 0.8
RANDOM_SEED = 42
CV_FOLDS = 5
