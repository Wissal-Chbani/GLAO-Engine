import pandas as pd

# Charger le fichier Excel
df = pd.read_excel("data\input_data.xlsx")

# Récupérer les valeurs uniques du champ "Classification" en ignorant les NaN
classifications = df["Classification"].dropna().unique()

# Créer un DataFrame pour le dictionnaire
dictionnaire_df = pd.DataFrame({
    "Code_Classification": classifications,
})

# Sauvegarder dans un fichier CSV
dictionnaire_df.to_csv("data\classification.csv", index=False, encoding="utf-8-sig")

print("✅ Fichier 'classification_dictionnaire.csv' généré avec succès.")
