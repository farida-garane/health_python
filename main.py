from models.user import User
from services import storage, manager, analysis
from config import APP_NOM, APP_VERSION

def afficher_menu():
    titre="Mon application Sante"
    largeur=50

    print("\n"+ "="*largeur)
    print(titre.center(largeur))
    print("="*largeur)
    print("1.Gérer mon profil")
    print ("2. Ajouter une mesure ")
    print ("3. Voir toutes les mesures")
    print ("4. Filtrer par type")
    print ("5. Statistiques")
    print(" 6. Alertes santé")
    print(" 7. Résumé complet")
    print(" 0. Quitter")
    print("="*largeur)

def menu_profil():
    while True:
        print("\n--- Mon Profil ---")1
        
        print("  1. Voir mon profil")
        print("  2. Créer / modifier mon profil")
        print("  0. Retour")

        choix=input ("\n Votre choix:").strip()
        if choix == "1":
            user = storage.charger_user()
            if  user:
                print(user)
            else:
                print("Aucun profil trouvé.")
        elif choix == "2":
            user=User.creer_depuis_saisie()
            storage.sauvegarder_user(user)
            print("Profil mis à jour.")
        elif choix == "0":
            break
        else:
            print("Choix invalide.")

def menu_statistiques():
    while True:
        print("\n-----Statistiques-----")
        print("1. Poids")
        print("2. Tension")
        print("  3. Glycémie")
        print("  4. Température")
        print("  5. Cardiaque")
        print("  6. Sommeil")
        print("  0. Retour")

        choix = input("\nVotre choix : ").strip()

        types = {
            "1": "poids",
            "2": "tension",
            "3": "glycemie",
            "4": "temperature",
            "5": "cardiaque",
            "6": "sommeil"
        }
        if choix in types:
            analysis.calculer_stats(types[choix])
            analysis.detecter_tendance(types[choix])
        elif choix == "0":
            break
        else:
            print("Choix invalide.")


def main():
    print(f"\nBienvenue dans {APP_NOM} !")
    user = storage.charger_user()
    if not user:
        print("\nAucun profil détecté. Créons votre profil d'abord.")
        user = User.creer_depuis_saisie()
        storage.sauvegarder_user(user)


    while True:
        afficher_menu()
        choix = input("\nVotre choix : ").strip()

        if choix == "1":
            menu_profil()
        elif choix == "2":
            manager.ajouter_mesure()
        elif choix == "3":
            manager.afficher_mesures()
        elif choix == "4":
            manager.recherche_type()
        elif choix == "5":
            menu_statistiques()
        elif choix == "6":
            analysis.verifier_alertes()
        elif choix == "7":
            analysis.resume_complet()
        elif choix == "0":
            print("\nAu revoir ! ")
            break
        else:
            print("\nChoix invalide. Réessayez.")


if __name__ == "__main__":
    main()

    






