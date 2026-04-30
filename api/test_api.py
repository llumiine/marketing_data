import requests

BASE_URL = "http://localhost:8081"

# Test 1: Health check
response = requests.get(f"{BASE_URL}/health")
print("Health:", response.json())

# Test 2: Prédiction valide
data = {
    "TV": 150.5,
    "Radio": 30.2,
    "Social_Media": 45.8,
    "Influencer": "Mega"
}
response = requests.post(f"{BASE_URL}/predict", json=data)
print("Prediction:", response.json())

# Test 3: Données invalides (budget négatif)
invalid_data = {
    "TV": -10,
    "Radio": 30.2,
    "Social_Media": 45.8,
    "Influencer": "Mega"
}
response = requests.post(f"{BASE_URL}/predict", json=invalid_data)
print("Error test:", response.status_code, response.json())