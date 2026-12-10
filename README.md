# Projet Python - Sujet 1 : Commandes e-commerce

Projet réalisé par le groupe 1 : Jeden Silo, Amyas Amrouni, Maxence Talaouit, Manuel Payong, Mouhamed Sow et Côme Dereims.

## Présentation

Le programme lit le fichier brut `1_commandes.csv` (302 commandes), le nettoie, l'enrichit avec l'API Géo du gouvernement (`https://geo.api.gouv.fr/communes`) pour récupérer le département et la population de chaque code postal, analyse les ventes puis produit trois sorties :

- `rapport.csv` : une ligne par commande valide, avec les colonnes d'origine, `total_commande`, `codeDepartement` et `population` ;
- `rapport.json` : la synthèse (lignes lues, retenues, rejets par motif, nombre d'appels API et résultats de l'analyse) ;
- la console : l'exploration du fichier, le bilan du nettoyage, le taux de rejet, l'enrichissement API, le CA par département, le CA par produit, les statistiques NumPy et le top 5 des villes.

Le fichier `1_commandes.csv` n'est jamais modifié : tout le nettoyage est fait dans le code.

## Structure du projet

```
E-commerce/
├── main.py                  point d'entrée, fait tous les affichages
├── 1_commandes.csv          données brutes fournies
├── requirements.txt
├── README.md
├── .gitignore
└── traitement/
    ├── __init__.py
    ├── lecture.py           exploration et nettoyage
    ├── enrichissement.py    appels à l'API Géo avec cache
    ├── analyse.py           groupby, NumPy, top 5
    └── export.py            écriture de rapport.csv et rapport.json
```

## Installation

```bash
python -m venv .venv
```

Activation de l'environnement :

- Windows : `.venv\Scripts\activate`
- macOS / Linux : `source .venv/bin/activate`

Puis :

```bash
pip install -r requirements.txt
```

## Lancement

```bash
python main.py
```

Une connexion internet est nécessaire pour l'API. Si l'API ne répond pas, la fonction `chercher_commune` renvoie `None` et la commande est marquée avec le département `inconnu` (le programme ne plante pas).

## Règles de nettoyage

Les tests sont faits dans cet ordre, car l'ordre décide des compteurs :

1. **Champ vide** : une ligne est écartée si une des 8 colonnes est vide ou ne contient que des espaces. Ce test est fait en premier : sinon une quantité vide serait comptée plus tard comme « illisible » alors qu'elle est simplement absente.
2. **Doublon** : la colonne `reference` identifie une commande. On retire les espaces et on la met en majuscules avant de comparer, puis on garde la première ligne. Une référence en double correspond à une commande saisie deux fois.
3. **Code postal** : on retire les espaces de toutes les colonnes texte et on homogénéise la casse de `ville` et `client` (par exemple `  POITIERS  ` devient `Poitiers`). Le code postal reste du texte : `int("06000")` donnerait `6000` et l'API ne trouverait rien pour Nice. Un code postal doit avoir exactement 5 chiffres (`750010`, `abcde`, `3100` et `690O2` avec la lettre O sont rejetés).
4. **Valeur illisible** : `quantite` et `prix_unitaire` sont convertis en nombres (la virgule est remplacée par un point). Si la conversion échoue (`deux`, `gratuit`), la ligne est écartée.
5. **Valeur aberrante** : une quantité ou un prix négatif ou nul (`-2`, `0`, `-15.00`) n'a pas de sens pour une commande, la ligne est écartée.

Ensuite on calcule `total_commande = quantite * prix_unitaire`, arrondi à 2 décimales.

### Bilan obtenu

| Motif | Lignes rejetées |
|---|---|
| champ_vide | 8 |
| doublon | 7 |
| code_postal | 4 |
| valeur_illisible | 2 |
| valeur_aberrante | 3 |
| **Total** | **24** |

Lignes lues : 302, lignes retenues : 278, taux de rejet : 7,9 %.

## Enrichissement avec l'API

Les 278 commandes ne contiennent que 40 codes postaux distincts. On fait donc un seul appel par code postal (40 appels au lieu de 278) et on range les réponses dans un dictionnaire `cache`. On vérifie `status_code == 200` avant d'appeler `.json()`, et on renvoie `None` si la liste reçue est vide. Quand un code postal couvre plusieurs communes, on garde celle qui a la plus grande population.

## Résultats principaux

- Chiffre d'affaires total : 37 236,90 EUR sur 278 commandes.
- Panier moyen : 133,95 EUR, écart-type : 147,59 EUR, médiane : 84,45 EUR.
- 87 commandes sont au-dessus du panier moyen. La médiane est bien plus basse que la moyenne : quelques grosses commandes (écrans 27 pouces, stations d'accueil) tirent la moyenne vers le haut.
- Produit le plus rentable : l'écran 27 pouces (9 711,00 EUR pour 39 unités).

CA par département (5 premiers) :

| Département | CA (EUR) | Commandes |
|---|---|---|
| 49 | 2 385,10 | 14 |
| 56 | 2 191,90 | 14 |
| 25 | 1 865,80 | 10 |
| 06 | 1 772,20 | 8 |
| 54 | 1 676,50 | 7 |

## Le CA est-il proportionnel à la population ?

Top 5 des villes par chiffre d'affaires. Les populations proviennent de l'API Géo (valeurs affichées dans la console) :

| Rang | Ville | CA (EUR) | Commandes | Population | CA pour 1 000 habitants |
|---|---|---|---|---|---|
| 1 | Angers | 2 385,10 | 14 | 159 022 | 15,00 |
| 2 | Besancon | 1 865,80 | 10 | 118 489 | 15,75 |
| 3 | Nice | 1 772,20 | 8 | 357 737 | 4,95 |
| 4 | Nancy | 1 676,50 | 7 | 103 671 | 16,17 |
| 5 | Tours | 1 506,00 | 9 | 139 259 | 10,81 |

**Réponse : non, le CA n'est pas proportionnel à la population.**

- Si c'était proportionnel, le CA pour 1 000 habitants serait à peu près le même partout. Or il va de 4,95 EUR à Nice à 16,17 EUR à Nancy, soit plus de 3 fois plus.
- Nice a environ 3,5 fois plus d'habitants que Nancy, mais un CA presque identique (1 772,20 EUR contre 1 676,50 EUR).
- Les trois plus grandes villes de France sont loin du top 5 : Paris fait 1 055,80 EUR (8 commandes), Marseille 742,60 EUR (7 commandes) et Lyon seulement 528,40 EUR (5 commandes), alors qu'elles ont chacune bien plus d'habitants que Angers.
- Le CA dépend surtout du nombre de commandes et des produits achetés : Angers est premier grâce à 14 commandes, et une seule commande de 4 écrans 27 pouces vaut 996 EUR.

Le programme calcule aussi le coefficient de corrélation entre le CA et la population (`np.corrcoef`), affiché dans la console et enregistré dans `rapport.json`. Il vaut **0,045** : c'est très proche de 0, donc il n'y a pratiquement aucun lien linéaire entre la taille d'une ville et son chiffre d'affaires. Avec seulement 278 commandes réparties sur 40 villes (environ 7 commandes par ville en moyenne), l'échantillon est trop petit pour que la taille de la ville se retrouve dans le chiffre d'affaires.
