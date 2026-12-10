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