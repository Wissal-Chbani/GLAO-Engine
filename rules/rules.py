import re

SECTEUR_MOTS_CLES = {
    "btp construction": [
        "travaux", "construction", "rehabilitation", "batiment", "genie civil", 
        "maconnerie", "gros oeuvre", "vrd", "beton", "refection", "cloture", "mur", "extension"
    ],
    "voirie routes": [
        "voirie", "route", "bitume", "goudronnage", "trottoir", "chaussee", "autoroute"
    ],
    "electricite energie mines industrie": [
        "electricite", "energie", "solaire", "photovoltaïque", "gaz", "renouvelable", 
        "reseau electrique", "dts", "hydrocarbures", "mines", "forage", "extraction", "genie electrique"
    ],
    "assainissement eau hydraulique": [
        "assainissement", "canalisation", "egout", "eau", "eau potable", 
        "forage", "hydraulique", "adduction", "barrage", "station de pompage"
    ],
    "transport mobilite": [
        "transport", "vehicule", "voiture", "bus", "train", "tramway", 
        "logistique", "parking", "portuaire", "flotte"
    ],
    "informatique digital": [
        "informatique", "logiciel", "serveur", "reseau", "cloud", 
        "cybersecurite", "data", "plateforme", 
        "digitale", "e-learning", "formation", "numerique",
        "tracabilite", "acces", "privilege", "site web", 
        "application web", "application mobile", "systeme d'information", 
        "donnees", "oracle", "database", "appliance", "data", "data center", "dynatrace",
        "virtualisation", "support technique", "reparation", "mise a jour", 
        "backup", "monitoring", "programmation","web", "mobile", 
        "interface utilisateur", "experience utilisateur", "UI/UX", "design", 
        "ergonomie", "test", "qualite logiciel", "QA", "debogage", "debugging", "analyse fonctionnelle",
        "analyse technique", "devops", "agile", "scrum", "kanban", "suivi de projet",
        "automatisation", "scripting", "framework", "bibliotheque", 
        "API", "microservices", "conteneurs", "orchestration", "IaaS", "PaaS", "SaaS",
        "stockage", "intelligence artificielle", "IA", "reconnaissance d'image", 
        "reconnaissance vocale", "chatbots", "assistants virtuels", "automatisation des processus", 
        "logiciels", "IoT", "objets connectes"
    ],
    "telecommunications": [
        "telecom", "fibre", "5g", "reseau mobile", "antenne", "telephonie", "internet",
        "communication", "connexion", "transmission", "cable", "fibre optique", "haut debit"
    ],
    "nettoyage entretien dechets": [
        "nettoyage", "desinfection", "balayage", "entretien", "ordures", 
        "dechets", "collecte", "traitement", "recyclage", "environnement", "blanchisserie"
    ],
    "fournitures bureau": [
        "fournitures", "mobilier", "papeterie", "materiel de bureau", "consommables"
    ],
    "securite defense": [
        "securite", "surveillance", "camera", "gardiennage", "police", "armee", "alarme"
    ],
    "education formation": [
        "ecole", "universite", "education", "formation", "enseignants", 
        "cours", "restauration", "stagiaires", "collective", "internat", 
        "equipement scolaire", "dar talib", "soutien educatif", 
        "plateforme numerique", "education digitale", "creche"
    ],
    "sante": [
        "sante", "hopital", "chu", "medicaments", "clinique", "pharmacie", "soins", "ambulance"
    ],
    "agriculture peche": [
        "agriculture", "agriculteur", "peche", "elevage", "irrigation", 
        "semences", "cooperative", "laitiere", "plantation", "agriculteurs", "developpement rural", 
        "agricoles", "culture", "recolte", "fertilisation", "pesticides", "agroalimentaire", 
        "production alimentaire", "transformation alimentaire", "mer", "aquaculture", 
        "halieutique", "pisciculture", "intensification", "communes rurales", "agricole"
    ],
    "industrie": [
        "industrie", "usine", "equipement industriel", "maintenance industrielle", "fabrication"
    ],
    "commerce distribution": [
        "achat", "vente", "commerce", "marche", "distribution", "grossiste", "etalage"
    ],
    "tourisme culture": [
        "tourisme", "hotel", "patrimoine", "evenement", "spectacle", 
        "musee", "festival", "fete", "carnaval", "exposition", "foire", "artisanat"
    ],
    "finances banque assurance": [
        "banque", "finance", "assurance", "fiscalite", "comptabilite", "budgetisation", "economie", 
        "audit", "financier", "assurance", "courtier", "police d'assurance", "federation", 
        "assurance sportive", "sntl", "gestion de patrimoine", "gestion de fonds", "investissement", 
        "cnra", "cnss", "caisse de retraite"
    ],
    "social inclusion": [
        "ong", "insertion", "developpement social", "handicap", "jeunesse", "femmes", 
        "solidarite", "foyer", "feminins", "enfants", "situation", "difficile", "centre"
    ],
    "juridique gouvernance": [
        "justice", "notariat", "reglementation", "loi", "conseil juridique", "cadre legal", 
        "etude", "valorisation", "gestion", "contentieux", "mise en uvre", "solution", "conformite",
        "contrat", "accord", "litige", "arbitrage", "med"
    ],
    "urbanisme amenagement": [
        "urbanisme", "amenagement", "plan", "ville", "paysage", 
        "occupation temporaire", "domaine public", "schema directeur", "lotissement", 
        "equipements", "signaletiques", "installation", "mise en place", "cite des metiers"
    ],
    "aeronautique spatial": [
        "aeroport", "avion", "spatial", "satellite"
    ],
    "recherche innovation": [
        "innovation", "recherche", "laboratoire", "projet pilote"
    ],
    "immobilier social logement": [
        "logement", "collectif", "location", "habitat social", "appartement",  "fourniture", 
        "pose", "stores", "agence regionale", "immobilier"
    ],
    "aeronautique spatial industrie": [
        "geophysique", "aeroportee", "campagne", "sondage", "geologie"
    ],
    "environnement gouvernance juridique": [
        "chasse", "droit", "gestion des territoires", "environnement", "association", "impact"
    ],
    "social inclusion culture": [
        "foyer", "social", "inclusion", "femmes", "communaute", 
        "association", "festival", "evenement", "fete", "spectacle", "carnaval"
    ],
    "logistique": [
        "logistique", "stockage", "gestion des flux", "chaine d'approvisionnement", "entrepot", "portuaire", "distribution", "entreposage"
    ],
}

def detect_secteur(text, dictionnaire):
    if not isinstance(text, str):
        return None
    text = text.lower()
    for secteur, mots_cles in dictionnaire.items():
        for mot in mots_cles:
            if re.search(rf"\b{re.escape(mot)}\b", text):
                return secteur
    return None
