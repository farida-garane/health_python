import json
from config import FICHIER_USER, FICHIER_RECORDS

def sauvegarder_user(user):
    with open(FICHIER_USER, "w") as f:
        json.dump({
            "nom": user.nom,
            "prenom": user.prenom,
            "age": user.age,
            "pays": user.pays,
            "ville": user.ville,
            "sexe": user.sexe
        }, f, indent=4)


def charger_user():
    try:
        with open(FICHIER_USER, "r") as f:
            data = json.load(f)
            from models.user import User
            return User(
                data["nom"],
                data["prenom"],
                int(data["age"]),
                data["pays"],
                data["ville"],
                data["sexe"].upper()
            )
    except FileNotFoundError:
        return None
    except json.JSONDecodeError:
        print("Erreur : fichier user.json corrompu.")
        return None
    except Exception as e:
        print("Erreur chargement user :", e)
        return None


def sauvegarder_records(records):
    with open(FICHIER_RECORDS, "w") as f:
        json.dump(records, f, indent=4)


def charger_records():
    try:
        with open(FICHIER_RECORDS, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Erreur : fichier records.json corrompu.")
        return []
    except Exception as e:
        print("Erreur chargement records :", e)
        return []