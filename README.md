# Marketing ROI Prediction API

API REST pour prédire les ventes basées sur les budgets marketing.

## Installation

```bash
pip install -r requirements.txt
```

## Lancement

```bash
uvicorn main:app --reload
```
uvicorn main:app --reload --host 0.0.0.0 --port 8081
L'API sera accessible sur http://localhost:8081

## Documentation interactive

Swagger UI: http://localhost:8081/docs

## Endpoints

### POST /predict
Prédit les ventes basées sur les budgets marketing.

**Exemple de requête:**
```json
{
  "TV": 150.5,
  "Radio": 30.2,
  "Social_Media": 45.8,
  "Influencer": "Mega"
}
```

**Exemple de réponse:**
```json
{
  "prediction": 18.5,
  "unit": "millions",
  "confidence": 0.95
}
```

### GET /health
Vérifie l'état de l'API.

### GET /model-info
Informations sur le modèle chargé.

## Tests

```bash
python test_api.py
```