"""
TP 02 : Manipulation des données JSON.
"""

import json

user = {
    "id": 1,
    "nom": "Mamadou",
    "formation": "Informatique",
    "competences": ["Python", "SQL", "API"]
}

# Transformer un dictionnaire en JSON
json_data = json.dumps(user, indent=4, ensure_ascii=False)

print("Données JSON :")
print(json_data)

# Transformer JSON en dictionnaire Python
python_data = json.loads(json_data)

print("\nNom :", python_data["nom"])
print("Formation :", python_data["formation"])
print("Compétences :", python_data["competences"])