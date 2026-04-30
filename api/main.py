from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from schemas import PredictionInput, PredictionOutput
from utils import load_model, preprocess_input
import logging

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialisation de l'API
app = FastAPI(
    title="Marketing ROI Prediction API",
    description="API pour prédire les ventes basées sur les budgets marketing",
    version="1.0.0"
)

# CORS (pour permettre au dashboard d'appeler l'API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Chargement du modèle au démarrage
try:
    model = load_model("models/model.pkl")
    scaler = load_model("models/scaler.pkl")  # Si vous avez un scaler
    logger.info("Model loaded successfully")
except Exception as e:
    logger.error(f"Failed to load model: {e}")
    model = None
    scaler = None

# Route principale
@app.get("/")
def read_root():
    return {
        "message": "Marketing ROI Prediction API",
        "version": "1.0.0",
        "endpoints": ["/predict", "/health", "/model-info"]
    }

# Endpoint de prédiction
@app.post("/predict", response_model=PredictionOutput)
def predict(input_data: PredictionInput):
    """
    Prédit les ventes basées sur les budgets marketing
    """
    if model is None:
        raise HTTPException(
            status_code=503, 
            detail="Model not loaded"
        )
    
    try:
        # Préparer les données
        df = preprocess_input(input_data.dict())
        
        # Appliquer le scaling si nécessaire
        if scaler is not None:
            features = scaler.transform(df)
        else:
            features = df.values
        
        # Faire la prédiction
        prediction = model.predict(features)
        
        # Si classification, récupérer aussi la probabilité
        if hasattr(model, 'predict_proba'):
            proba = model.predict_proba(features)
            confidence = float(proba.max())
        else:
            confidence = None
        
        logger.info(f"Prediction made: {prediction[0]}")
        
        return PredictionOutput(
            prediction=float(prediction[0]),
            unit="millions",  # Adapter selon votre cas
            confidence=confidence
        )
        
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )

# Health check
@app.get("/health")
def health_check():
    """
    Vérifie que l'API et le modèle sont opérationnels
    """
    return {
        "status": "healthy" if model is not None else "unhealthy",
        "model_loaded": model is not None,
        "scaler_loaded": scaler is not None
    }

# Informations sur le modèle (optionnel)
@app.get("/model-info")
def model_info():
    """
    Retourne des informations sur le modèle chargé
    """
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    return {
        "model_type": type(model).__name__,
        "features": ["TV", "Radio", "Social_Media", "Influencer"],
        "target": "Sales",
        # Ajouter d'autres infos si disponibles
    }