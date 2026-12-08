import requests

URL_API = "https://geo.api.gouv.fr/communes"


def chercher_commune(code_postal):
    params = {"codePostal": code_postal, "fields": "nom,codeDepartement,population"}
    try:
        reponse = requests.get(URL_API, params=params, timeout=5)
    except requests.exceptions.RequestException:
        return None
    if reponse.status_code == 200:
        donnees = reponse.json()
        if len(donnees) == 0:
            return None
        meilleure = donnees[0]
        for commune in donnees:
            if commune.get("population", 0) > meilleure.get("population", 0):
                meilleure = commune
        return {"codeDepartement": meilleure.get("codeDepartement"), "population": meilleure.get("population", 0)}
    return None
