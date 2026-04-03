# Classe pour représenter les mesures de santé
class Record:
    def __init__(self, utilisateur, type_mesure, valeur, unite):
        self.utilisateur = utilisateur
        self.type_mesure = type_mesure
        self.valeur = valeur
        self.unite = unite

    @staticmethod
    def creer_mesure():
        from config import TYPES_MESURES
        print("\n--- Ajouter une mesure ---")
        print("Types disponibles :")
        for key, (type_mesure, unite) in TYPES_MESURES.items():
            print(f"{key}. {type_mesure} ({unite})")
        
        choix = input("Votre choix : ").strip()
        if choix in TYPES_MESURES:
            type_mesure, unite = TYPES_MESURES[choix]
            valeur = input(f"Valeur ({unite}) : ").strip()
            utilisateur = "current"  # or from user
            return {
                "utilisateur": utilisateur,
                "type_mesure": type_mesure,
                "valeur": valeur,
                "unite": unite
            }
        else:
            print("Choix invalide.")
            return None

    def afficher(self):
        print("------ Record ------")
        print("Utilisateur :", self.utilisateur)
        print("Type de mesure :", self.type_mesure)
        print("Valeur :", self.valeur)
        print("Unité :", self.unite)

    def __str__(self):
        return f"{self.type_mesure}: {self.valeur} {self.unite}"

   