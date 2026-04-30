import joblib
import pandas as pd
from typing import Dict

def load_model(model_path: str):
    """Charge le modèle depuis un fichier"""
    try:
        model = joblib.load(model_path)
        return model
    except Exception as e:
        raise Exception(f"Error loading model: {e}")

def preprocess_input(data: Dict) -> pd.DataFrame:
    """
    Prépare les données pour la prédiction
    Applique le même preprocessing qu'à l'entraînement
    """
    # Convertir en DataFrame
    df = pd.DataFrame([data])
    
    # Encoder la variable Influencer (à adapter selon votre preprocessing)
    # Option 1: Label Encoding
    influencer_map = {"Nano": 0, "Micro": 1, "Macro": 2, "Mega": 3}
    df['Influencer'] = df['Influencer'].map(influencer_map)
    
    # Option 2: One-Hot Encoding (si c'est ce que vous avez fait)
    # df = pd.get_dummies(df, columns=['Influencer'], drop_first=True)
    
    return df