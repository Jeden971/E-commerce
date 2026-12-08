from traitement.lecture import explorer_donnees, nettoyer_donnees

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


if __name__ == "__main__":
    main()
