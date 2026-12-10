import json
import pandas as pd


def exporter_csv(df, chemin="rapport.csv"):
    df.to_csv(chemin, index=False, encoding="utf-8")
    return chemin


def exporter_json(donnees, chemin="rapport.json"):
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(donnees, f, indent=2, ensure_ascii=False)
    return chemin


if __name__ == "__main__":
    df_test = pd.DataFrame({"reference": ["CMD-0001"], "code_postal": ["06000"], "total_commande": [59.0]})
    print(exporter_csv(df_test, "test_rapport.csv"))
    print(exporter_json({"source": "test", "lignes_lues": 1}, "test_rapport.json"))
