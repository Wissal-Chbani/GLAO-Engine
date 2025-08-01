import pandas as pd
from pymongo import MongoClient

from rules.rules import SECTEUR_MOTS_CLES, detect_secteur

client = MongoClient("mongodb://localhost:27017")
db = client["analyse_marche"]
collection = db["donnees_nettoyees"]

docs = list(collection.find())
df = pd.DataFrame(docs)

# Combiner 'objet' et 'organisme' pour l'analyse
df["texte_analyse"] = df["objet"].fillna('') + " " + df["organisme"].fillna('')

# Application de la fonction
df["secteur"] = df["texte_analyse"].apply(lambda x: detect_secteur(x, SECTEUR_MOTS_CLES))

database = client["sector_db"]
collection_sector = database["sector_attributes"]
collection_sector.delete_many({})
collection_sector.insert_many(df.to_dict(orient="records"))

# Optionnel : vérification rapide
print("done")
