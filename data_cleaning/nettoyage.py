from pymongo import MongoClient
import pandas as pd
import re
import numpy as np
import unicodedata

######################################
# 1. Connexion à MongoDB
######################################

client = MongoClient("mongodb://localhost:27017")
db = client["analyse_marche"]
collection = db["appels_offres"]

######################################
# 2. Chargement des données
######################################

docs = list(collection.find())
df = pd.DataFrame(docs)

######################################
# 3. Suppression des colonnes inutiles
######################################

df = df.drop(columns=["_id", "CPS"], errors='ignore')

######################################
# 4. Renommage des colonnes pour simplifier les noms
######################################

renommage_colonnes = {
    "N° référence": "reference",
    "N° ordre": "ordre",
    "N°": "numero",
    "D. Limite": "date_limite",
    "Heure": "heure",
    "Organisme": "organisme",
    "Objet": "objet",
    "Caution": "caution",
    "Budget": "budget",
    "Ville": "ville",
    "Lots": "lots",
    "Classification": "classification",
}
df.rename(columns=renommage_colonnes, inplace=True)

######################################
# 5. Nettoyage des textes
######################################

import unicodedata

def nettoyer_texte(val):
    if isinstance(val, str):
        val = val.strip()
        val = val.lower()  # tout en minuscule
        val = unicodedata.normalize('NFD', val)  # décomposer les accents
        val = val.encode('ascii', 'ignore').decode('utf-8')  # enlever accents
        val = re.sub(r"[^\w\s]", " ", val)  # enlever ponctuation
        val = re.sub(r"\s+", " ", val)  # supprimer espaces multiples
        return val.strip()
    return val

colonnes_texte = list(renommage_colonnes.values())
for col in colonnes_texte:
    if col in df.columns:
        df[col] = df[col].apply(nettoyer_texte)
    
######################################
# 6. Suppression des doublons
######################################

df.drop_duplicates(subset=["ordre"], inplace=True)

######################################
# 7. Gestion des valeurs manquantes
######################################

df.fillna("", inplace=True)  # remplacer les NaN par des chaînes vides

######################################
# 8. Nettoyage de la classification
######################################

# Charger le dictionnaire de classifications
df_desc = pd.read_csv("data/classification_dic.csv")
classification_dict = dict(zip(df_desc["Code_Classification"], df_desc["Description_metier"]))

def nettoyer_classification(val):
    if pd.isna(val) or not isinstance(val, str):
        return val

    parts = re.split(r'[\|\n]+', val)
    codes = []
    for part in parts:
        match = re.match(r'([A-Z]+\d*)', part.strip())
        if match:
            codes.append(match.group(1))
        else:
            codes += re.findall(r'[A-Z]+\d*', part)

    codes = list(dict.fromkeys(codes))
    resultat = [f"{code}: {classification_dict.get(code, 'description inconnue')}" for code in codes]
    return " | ".join(resultat)

df["classification"] = df["classification"].apply(nettoyer_classification)

######################################
# 10. Réinjection dans une nouvelle collection
######################################

collection_clean = db["donnees_nettoyees"]
collection_clean.delete_many({})
collection_clean.insert_many(df.to_dict(orient="records"))