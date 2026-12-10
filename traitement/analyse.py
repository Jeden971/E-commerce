import numpy as np
import pandas as pd


def ca_par_departement(df):
    resultat = df.groupby("codeDepartement").agg(
        chiffre_affaires=("total_commande", "sum"),
        nb_commandes=("total_commande", "count"),
    )
    resultat = resultat.sort_values("chiffre_affaires", ascending=False).reset_index()
    resultat["chiffre_affaires"] = resultat["chiffre_affaires"].round(2)
    return resultat


def ca_par_produit(df):
    resultat = df.groupby("produit").agg(
        chiffre_affaires=("total_commande", "sum"),
        quantite_vendue=("quantite", "sum"),
    )
    resultat = resultat.sort_values("chiffre_affaires", ascending=False).reset_index()
    resultat["chiffre_affaires"] = resultat["chiffre_affaires"].round(2)
    return resultat

def statistiques_numpy(df):
    totaux = np.array(df["total_commande"])
    moyenne = totaux.mean()
    stats = {
        "panier_moyen": round(float(moyenne), 2),
        "ecart_type": round(float(totaux.std()), 2),
        "mediane": round(float(np.median(totaux)), 2),
        "nb_commandes_au_dessus_moyenne": int((totaux > moyenne).sum()),
    }
    return stats

def ca_par_ville(df):
    resultat = df.groupby("ville").agg(
        population=("population", "first"),
        chiffre_affaires=("total_commande", "sum"),
        nb_commandes=("total_commande", "count"),
    )
    resultat = resultat.sort_values("chiffre_affaires", ascending=False).reset_index()
    resultat["chiffre_affaires"] = resultat["chiffre_affaires"].round(2)
    return resultat


def top5_villes(df):
    villes = ca_par_ville(df)
    top5 = villes.head(5).copy()
    return top5


def correlation_ca_population(df):
    villes = ca_par_ville(df)
    villes = villes.loc[villes["population"] > 0]
    if len(villes) < 2:
        return None
    ca = np.array(villes["chiffre_affaires"])
    population = np.array(villes["population"])
    correlation = np.corrcoef(ca, population)[0, 1]
    return round(float(correlation), 3)


if __name__ == "__main__":
    df_test = pd.DataFrame({
        "ville": ["Rennes", "Rennes", "Nice"],
        "codeDepartement": ["35", "35", "06"],
        "produit": ["Webcam HD", "Souris sans fil", "Webcam HD"],
        "quantite": [1, 2, 3],
        "population": [227000, 227000, 348000],
        "total_commande": [59.0, 69.0, 177.0],
    })
    print(ca_par_departement(df_test))
    print(ca_par_produit(df_test))
    print(statistiques_numpy(df_test))
    print(top5_villes(df_test))
    print(correlation_ca_population(df_test))