from traitement.lecture import explorer_donnees, nettoyer_donnees
from traitement.enrichissement import enrichir_donnees
from traitement.analyse import ca_par_departement, ca_par_produit, statistiques_numpy, top5_villes, correlation_ca_population
from traitement.export import exporter_csv, exporter_json

FICHIER = "1_commandes.csv"


def afficher_exploration(exploration):
    print("===== EXPLORATION =====")
    print(f"Forme du fichier : {exploration['forme'][0]} lignes, {exploration['forme'][1]} colonnes")
    print("Colonnes et types :")
    for colonne, type_colonne in exploration["types"].items():
        print(f"  - {colonne} : {type_colonne}")
    print("Valeurs manquantes par colonne :")
    for colonne, nb in exploration["manquantes"].items():
        print(f"  - {colonne} : {nb}")
    print(f"Colonnes qui devraient etre numeriques mais ne le sont pas : {exploration['non_numeriques']}")
    print()


def afficher_bilan(lignes_lues, lignes_retenues, rejets):
    total_rejets = lignes_lues - lignes_retenues
    taux_rejet = total_rejets / lignes_lues * 100
    print("===== BILAN DU NETTOYAGE =====")
    print(f"Lignes lues : {lignes_lues}")
    print(f"Lignes retenues : {lignes_retenues}")
    print(f"Lignes rejetees : {total_rejets}")
    for motif, nb in rejets.items():
        print(f"  - {motif} : {nb}")
    print(f"Taux de rejet : {taux_rejet:.1f} %")
    print()


def main():
    exploration = explorer_donnees(FICHIER)
    afficher_exploration(exploration)

    df, lignes_lues, lignes_retenues, rejets = nettoyer_donnees(FICHIER)
    afficher_bilan(lignes_lues, lignes_retenues, rejets)

    df, appels_api = enrichir_donnees(df)
    nb_inconnus = len(df.loc[df["codeDepartement"] == "inconnu"])
    print("===== ENRICHISSEMENT API =====")
    print(f"Appels API effectues : {appels_api} (un par code postal distinct)")
    print(f"Commandes sans departement trouve : {nb_inconnus}")
    print()

    departements = ca_par_departement(df)
    produits = ca_par_produit(df)
    stats = statistiques_numpy(df)
    top5 = top5_villes(df)
    correlation = correlation_ca_population(df)

    print("===== CA PAR DEPARTEMENT =====")
    for ligne in departements.itertuples():
        print(f"  {ligne.codeDepartement} : {ligne.chiffre_affaires:.2f} EUR ({ligne.nb_commandes} commandes)")
    print()

    print("===== CA PAR PRODUIT =====")
    for ligne in produits.itertuples():
        print(f"  {ligne.produit} : {ligne.chiffre_affaires:.2f} EUR ({ligne.quantite_vendue} unites)")
    print()

    print("===== STATISTIQUES NUMPY =====")
    print(f"Panier moyen : {stats['panier_moyen']:.2f} EUR")
    print(f"Ecart-type : {stats['ecart_type']:.2f} EUR")
    print(f"Mediane : {stats['mediane']:.2f} EUR")
    print(f"Commandes au-dessus de la moyenne : {stats['nb_commandes_au_dessus_moyenne']}")
    print()

    print("===== TOP 5 DES VILLES =====")
    rang = 1
    for ligne in top5.itertuples():
        print(f"  {rang}. {ligne.ville} : {ligne.chiffre_affaires:.2f} EUR, population {ligne.population}")
        rang = rang + 1
    print(f"Correlation CA / population (toutes les villes) : {correlation}")
    print()

    exporter_csv(df, "rapport.csv")
    synthese = {
        "source": FICHIER,
        "lignes_lues": lignes_lues,
        "lignes_retenues": lignes_retenues,
        "rejets": rejets,
        "appels_api": appels_api,
        "resultats": {
            "statistiques": stats,
            "ca_par_departement": departements.to_dict(orient="records"),
            "ca_par_produit": produits.to_dict(orient="records"),
            "top5_villes": top5.to_dict(orient="records"),
            "correlation_ca_population": correlation,
        },
    }
    exporter_json(synthese, "rapport.json")
    print("Fichiers generes : rapport.csv et rapport.json")


if __name__ == "__main__":
    main()
