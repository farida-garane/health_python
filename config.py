# chemins des fichiers
DOSSIER_DATA    = "data"
FICHIER_USER    = f"{DOSSIER_DATA}/user.json"
FICHIER_RECORDS = f"{DOSSIER_DATA}/records.json"

# seuils médicaux normaux
SEUILS = {
    "tension"     : {"min": 90,   "max": 130},
    "glycemie"    : {"min": 70,   "max": 110},
    "temperature" : {"min": 36.1, "max": 37.5},
    "cardiaque"   : {"min": 60,   "max": 100},
    "sommeil"     : {"min": 7,    "max": 9},
    "poids"       : {"min": 40,   "max": 120}
}

# types de mesures disponibles
TYPES_MESURES = {
    "1": ("poids",       "kg"),
    "2": ("tension",     "mmHg"),
    "3": ("glycemie",    "mg/dL"),
    "4": ("temperature", "°C"),
    "5": ("cardiaque",   "bpm"),
    "6": ("sommeil",     "heures"),
    "7": ("maladie",     "")
}

# informations de l'application
APP_NOM     = "Health Data Manager"
APP_VERSION = "1.0"