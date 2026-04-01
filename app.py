"""
Streamlit App for Bank Customer Churn Prediction
Interface interactive pour prédire l'attrition des clients
"""

import streamlit as st
import pandas as pd
from pyspark.sql import SparkSession
from pyspark.ml import PipelineModel
import warnings
warnings.filterwarnings('ignore')

# Configuration page
st.set_page_config(
    page_title="Bank Churn Predictor",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Bank Customer Churn Prediction")
st.markdown("---")

# Initialiser Spark avec fix Java 21
@st.cache_resource
def get_spark():
    import os
    # Fix Java 21 compatibility issue
    os.environ['JAVA_HOME'] = r'C:\Program Files\Java\jdk-21'
    os.environ['HADOOP_HOME'] = os.path.join(os.getcwd(), 'hadoop')
    
    return SparkSession.builder \
        .appName("ChurnPredictor") \
        .master("local[2]") \
        .config("spark.driver.memory", "1g") \
        .config("spark.driver.extraJavaOptions", "-Djava.security.manager=allow") \
        .config("spark.executor.extraJavaOptions", "-Djava.security.manager=allow") \
        .getOrCreate()

# Charger le modèle
@st.cache_resource
def load_model():
    spark = get_spark()
    try:
        # Try different model paths
        import os
        model_paths = [
            "./models/my_first_model",
            "./models/best_churn_model",
            "models/my_first_model",
            "models/best_churn_model"
        ]
        
        model = None
        for path in model_paths:
            if os.path.exists(path):
                try:
                    from pyspark.ml.classification import RandomForestClassificationModel
                    model = RandomForestClassificationModel.load(path)
                    st.success(f"✅ Modèle chargé depuis: {path}")
                    break
                except:
                    continue
        
        if model is None:
            st.error("❌ Aucun modèle trouvé! Veuillez d'abord entraîner le modèle dans le notebook.")
            return None, spark
            
        return model, spark
    except Exception as e:
        st.error(f"Erreur chargement modèle: {str(e)}")
        return None, spark

# Interface utilisateur
st.sidebar.header("📋 Client Information")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=18, max_value=100, value=40, step=1)
    tenure = st.number_input("Tenure (Years)", min_value=0, max_value=10, value=5, step=1)
    credit_score = st.number_input("Credit Score", min_value=300, max_value=850, value=700, step=1)
    
with col2:
    balance = st.number_input("Balance (€)", min_value=0, max_value=500000, value=50000, step=1000)
    num_products = st.selectbox("Number of Products", options=[1, 2, 3, 4])
    salary = st.number_input("Salary (€)", min_value=0, max_value=200000, value=100000, step=1000)

has_cr_card = st.selectbox("Has Credit Card?", options=[0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
is_active = st.selectbox("Is Active Member?", options=[0, 1], format_func=lambda x: "Yes" if x == 1 else "No")

# Bouton de prédiction
if st.button("🔮 Predict Churn", use_container_width=True):
    model, spark = load_model()
    
    if model is not None:
        try:
            # Créer DataFrame de prédiction
            data = {
                'Age': [age],
                'Tenure': [tenure],
                'CreditScore': [credit_score],
                'Balance': [balance],
                'NumOfProducts': [num_products],
                'HasCrCard': [has_cr_card],
                'IsActiveMember': [is_active],
                'Salary': [salary]
            }
            
            df_pred = spark.createDataFrame(pd.DataFrame(data))
            prediction = model.transform(df_pred)
            
            result = prediction.select("prediction", "probability").collect()[0]
            pred_label = int(result['prediction'])
            probabilities = result['probability'].toArray()
            
            # Afficher résultats
            st.markdown("---")
            st.subheader("📊 Prediction Result")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if pred_label == 0:
                    st.success("✅ Client will STAY")
                    st.metric("Churn Probability", f"{probabilities[1]*100:.1f}%")
                else:
                    st.error("⚠️ Client will LEAVE")
                    st.metric("Churn Probability", f"{probabilities[1]*100:.1f}%")
            
            with col2:
                st.info(f"Confidence: {max(probabilities)*100:.1f}%")
            
            # Afficher probabilités détaillées
            st.markdown("**Detailed Probabilities:**")
            prob_df = pd.DataFrame({
                'Class': ['Stay (0)', 'Leave (1)'],
                'Probability': probabilities
            })
            st.bar_chart(prob_df.set_index('Class'))
            
        except Exception as e:
            st.error(f"Erreur prédiction: {str(e)}")
    else:
        st.warning("Modèle non disponible. Assurez-vous qu'il est sauvegardé dans ./models/")

# Afficher infos
st.markdown("---")
st.markdown("""
### 📖 About
This app predicts whether a bank customer is likely to leave (churn) based on:
- Demographic information (age)
- Account details (tenure, balance, products)
- Banking habits (active status, credit card ownership)

The prediction model was trained using **PySpark ML** with **RandomForest Classifier**
""")
