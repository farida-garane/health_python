
class User:
    def __init__(self, nom, prenom, age, pays, ville, sexe):
        self.nom = nom
        self.prenom = prenom
        self.age = age
        self.sexe = sexe
        self.pays = pays
        self.ville = ville

    def afficher_infos(self):
        print("\nInformations sur l'utilisateur")
        print("Nom:", self.nom)
        print("Prénom:", self.prenom)
        print("Âge:", self.age)
        print("Sexe:", self.sexe)
        print("Pays:", self.pays)
        print("Ville:", self.ville)

    def __str__(self):
        return f"Nom: {self.nom}, Prénom: {self.prenom}, Âge: {self.age}, Sexe: {self.sexe}, Pays: {self.pays}, Ville: {self.ville}"

    @staticmethod
    def creer_depuis_saisie():
        print("\n--- Création / Modification du profil ---")

        nom = input("Nom : ").strip()
        prenom = input("Prénom : ").strip()

        while True:
            try:
                age = int(input("Âge : ").strip())
                break
            except ValueError:
                print("Veuillez entrer un âge valide.")

        pays = input("Pays : ").strip()
        ville = input("Ville : ").strip()

        while True:
            sexe = input("Sexe (H/F) : ").strip().upper()
            if sexe in ["H", "F"]:
                break
            print("Veuillez entrer H ou F.")

        return User(nom, prenom, age, pays, ville, sexe)