import requests

URL_API = "https://geo.api.gouv.fr/communes"


def chercher_commune(code_postal):
    params = {"codePostal": code_postal, "fields": "nom,codeDepartement,population"}
    reponse = None
    for essai in range(3):
        try:
            reponse = requests.get(URL_API, params=params, timeout=5)
            break
        except requests.exceptions.RequestException:
            reponse = None
    if reponse is None:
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


def enrichir_donnees(df):
    df = df.copy()
    codes_postaux = set(df["code_postal"])
    cache = {}
    for code_postal in codes_postaux:
        cache[code_postal] = chercher_commune(code_postal)
    departements = {}
    populations = {}
    for code_postal, resultat in cache.items():
        if resultat is None:
            departements[code_postal] = "inconnu"
            populations[code_postal] = 0
        else:
            departements[code_postal] = resultat["codeDepartement"]
            populations[code_postal] = resultat["population"]
    df["codeDepartement"] = df["code_postal"].map(departements)
    df["population"] = df["code_postal"].map(populations).astype(int)
    return df, len(cache)


if __name__ == "__main__":
    print(chercher_commune("06000"))
    print(chercher_commune("35000"))
    print(chercher_commune("00000"))
