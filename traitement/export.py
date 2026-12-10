import json
import pandas as pd


def exporter_csv(df, chemin="rapport.csv"):
    df.to_csv(chemin, index=False, encoding="utf-8")
    return chemin
