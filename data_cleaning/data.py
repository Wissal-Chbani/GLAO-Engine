import pandas as pd

df = pd.read_excel("data\input_data.xlsx", engine="openpyxl")

#Etablissement de la connection à MongoDB
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["analyse_marche"]
collection = db["appels_offres"]


# Convertir le DataFrame en dictionnaires (format MongoDB)
data = df.to_dict(orient="records")

# Insérer dans MongoDB
collection.delete_many({})
collection.insert_many(data)


