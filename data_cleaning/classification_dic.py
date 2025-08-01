import pandas as pd
import re

# Chargement du fichier source
df = pd.read_csv("data\classification.csv")

# Ton dictionnaire de correspondance
classification_dict = {
    "D3": "Études techniques - Conception initiale ou diagnostic",
    "D4": "Études techniques - Aménagement urbain ou rural",
    "D5": "Études techniques - Voirie et infrastructures routières",
    "D9": "Assistance technique - Suivi de projets agricoles ou hydrauliques",
    "D10": "Études techniques - Ressources en eau",
    "D13": "Expertise technique - Bâtiments et infrastructures",
    "D14": "Contrôle technique - Suivi des travaux de construction",
    "D15": "Études géotechniques - Sols et fondations",
    "D16": "Architecture - Conception et suivi de travaux",
    "D17": "Urbanisme - Aménagement des espaces publics",
    "D18": "Études techniques - Infrastructures rurales",
    "D19": "Études d'impact environnemental",
    "D20": "Études techniques - Irrigation et réseaux hydrauliques",
    "D21": "Études techniques - Équipements éducatifs",
    "EL": "Expertise de laboratoire",
    "EL1": "Expertise de laboratoire - Catégorie 1 (spécifique au projet)",
    "CQ": "Contrôle de qualité",
    "CQ1": "Contrôle de qualité - Matériaux de construction",
    "CQ3": "Contrôle de qualité - Travaux agricoles",
    "CQ5": "Contrôle de qualité - Revêtements routiers",
    "CQ7": "Contrôle de qualité - Pistres rurales",
    "CQ16": "Contrôle de qualité - Signalisation routière",
    "CQ17": "Contrôle de qualité - Installations électriques",
    "EG": "Études géotechniques",
    "EG1": "Études géotechniques - Sols de fondation",
    "X": "Équipements de sécurité",
    "X2": "Équipements de sécurité routière",
    "J": "Installations électriques",
    "J4": "Éclairage public"
}

# Fonction pour extraire un code valide
def extraire_code_classification(val):
    if pd.isna(val):
        return ""
    matches = re.findall(r"\b([A-Z]{1,3}[0-9]{0,2})\b", str(val))
    for code in matches:
        if code in classification_dict:
            return code
    return str(val).strip()

# Application du nettoyage + mapping
df["Code_Classification"] = df["Code_Classification"].apply(extraire_code_classification)
df["Description_metier"] = df["Code_Classification"].apply(lambda x: classification_dict.get(x, ""))

# Sauvegarde dans un nouveau fichier CSV
df.to_csv("data\classification_dic.csv", index=False, encoding="utf-8-sig")

print("✅ Fichier 'classification_dic.csv' généré avec succès.")
