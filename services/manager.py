import services.storage as storage
from models.record import Record

# Ajouter une mesure 
def ajouter_mesure():
    records = storage.charger_records()
    nouveau = Record.creer_mesure()
    if nouveau is None:
        return
    records.append(nouveau)
    storage.sauvegarder_records(records)
    print("Mesure ajoutée")

# Afficher toutes les mesures
def afficher_mesures():
    records = storage.charger_records()
    if not records:
        print("Aucune mesure")
        return
    for i, record in enumerate(records, start=1):
        print(f"{i}. {record['type_mesure']}: {record['valeur']} {record['unite']}")

# Rechercher les mesures par type
def recherche_type():
    records = storage.charger_records()
    type_rechercher = input("Type de mesure: ").strip().lower()
    trouve = False
    for record in records:
        if record["type_mesure"].lower() == type_rechercher:
            print(f"{record['type_mesure']}: {record['valeur']} {record['unite']}")
            trouve = True
    if not trouve:
        print("Aucune mesure trouvée pour ce type")

# Supprimer une mesure
def supprimer_mesure():
    records = storage.charger_records()
    if not records:
        print("Aucune mesure à supprimer")
        return

    afficher_mesures()

    try:
        num = int(input("Numéro à supprimer: "))
        if 1 <= num <= len(records):
            records.pop(num - 1)
            storage.sauvegarder_records(records)
            print("Mesure supprimée")
        else:
            print("Numéro invalide")
    except ValueError:
        print("Veuillez entrer un nombre valide")