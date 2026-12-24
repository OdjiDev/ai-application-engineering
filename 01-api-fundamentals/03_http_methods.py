"""
TP 03 : Découverte des méthodes HTTP.
"""

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def main():

    # GET : récupérer une ressource
    response = requests.get(
        f"{BASE_URL}/posts/1",
        timeout=10
    )
    print("GET :", response.status_code)

    # POST : créer une ressource
    new_post = {
        "title": "Apprendre les API",
        "body": "Mon premier projet API avec Python",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=new_post,
        timeout=10
    )

    print("POST :", response.status_code)
    print("Réponse :", response.json())


if __name__ == "__main__":
    main()