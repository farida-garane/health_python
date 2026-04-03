import services.storage as storage

# Seuils médicaux normaux pour chaque type de mesure
SEUILS = {
    "tension":     {"min": 90,   "max": 130,  "unite": "mmHg",   "conseil_bas": "Hydratez-vous, consultez un médecin si persistant.", "conseil_haut": "Réduisez le sel, reposez-vous, consultez un médecin."},
    "glycemie":    {"min": 70,   "max": 110,  "unite": "mg/dL",  "conseil_bas": "Mangez sucré immédiatement (jus, sucre). Consultez si récurrent.", "conseil_haut": "Limitez les sucres rapides, consultez un médecin."},
    "temperature": {"min": 36.1, "max": 37.5, "unite": "°C",     "conseil_bas": "Couvrez-vous, buvez chaud. Consultez si < 35°C.", "conseil_haut": "Prenez un antipyrétique, buvez de l'eau. Consultez si > 39°C."},
    "poids":       {"min": 40,   "max": 120,  "unite": "kg",     "conseil_bas": "Augmentez vos apports caloriques, consultez un nutritionniste.", "conseil_haut": "Équilibrez votre alimentation, pratiquez du sport."},
    "cardiaque":   {"min": 60,   "max": 100,  "unite": "bpm",    "conseil_bas": "Reposez-vous, consultez un cardiologue si < 50 bpm.", "conseil_haut": "Évitez la caféine, reposez-vous. Consultez si persistant."},
    "sommeil":     {"min": 7,    "max": 9,    "unite": "heures", "conseil_bas": "Couchez-vous plus tôt, évitez les écrans avant le sommeil.", "conseil_haut": "Une longue durée peut signaler fatigue chronique, consultez si persistant."},
}

# ─── Utilitaire : convertir valeur en float (gère format tension "120/80") ───
def _convertir_valeur(valeur_str, type_mesure):
    """
    Retourne la valeur numérique d'un record.
    Pour la tension (format "120/80"), on prend la valeur systolique (la première).
    """
    try:
        if type_mesure == "tension" and "/" in str(valeur_str):
            return float(str(valeur_str).split("/")[0])
        return float(valeur_str)
    except (ValueError, TypeError):
        return None


# ─── Récupérer les valeurs numériques d'un type de mesure ────────────────────
def obtenir_valeurs(type_mesure):
    records = storage.charger_records()
    valeurs = []
    for record in records:
        if record["type_mesure"] == type_mesure:
            val = _convertir_valeur(record["valeur"], type_mesure)
            if val is not None:
                valeurs.append(val)
    return valeurs


# ─── Évaluer si une valeur est normale, basse ou haute ───────────────────────
def _evaluer_valeur(type_mesure, valeur):
    """Retourne 'NORMAL', 'BAS' ou 'HAUT' selon les seuils."""
    if type_mesure not in SEUILS:
        return "NORMAL"
    seuil = SEUILS[type_mesure]
    if valeur < seuil["min"]:
        return "BAS"
    elif valeur > seuil["max"]:
        return "HAUT"
    return "NORMAL"


# ─── Statistiques avec interprétation ────────────────────────────────────────
def calculer_stats(type_mesure):
    valeurs = obtenir_valeurs(type_mesure)

    if len(valeurs) == 0:
        print("  Aucune donnée enregistrée pour ce type.")
        return

    moyenne = sum(valeurs) / len(valeurs)
    val_min = min(valeurs)
    val_max = max(valeurs)

    unite = SEUILS[type_mesure]["unite"] if type_mesure in SEUILS else ""
    seuil = SEUILS.get(type_mesure)

    print(f"  Nombre de mesures : {len(valeurs)}")
    print(f"  Moyenne           : {moyenne:.1f} {unite}")
    print(f"  Minimum           : {val_min} {unite}")
    print(f"  Maximum           : {val_max} {unite}")

    if seuil:
        print(f"  Seuils normaux    : {seuil['min']} – {seuil['max']} {unite}")
        etat = _evaluer_valeur(type_mesure, moyenne)
        if etat == "NORMAL":
            print(f"  ✅ Moyenne dans la zone normale.")
        elif etat == "BAS":
            print(f"  ⚠️  Moyenne TROP BASSE — {seuil['conseil_bas']}")
        else:
            print(f"  ⚠️  Moyenne TROP HAUTE — {seuil['conseil_haut']}")


# ─── Tendance : évolution dans le temps avec interprétation ──────────────────
def detecter_tendance(type_mesure):
    valeurs = obtenir_valeurs(type_mesure)

    if len(valeurs) < 2:
        print("  (Pas assez de mesures pour calculer une tendance — minimum 2 requis)")
        return

    derniere = valeurs[-1]
    avant_derniere = valeurs[-2]
    difference = derniere - avant_derniere
    seuil = SEUILS.get(type_mesure)

    if difference > 0:
        direction = "📈 En hausse"
    elif difference < 0:
        direction = "📉 En baisse"
    else:
        direction = "➡️  Stable"

    etat_actuel = _evaluer_valeur(type_mesure, derniere)
    unite = seuil["unite"] if seuil else ""

    print(f"  Tendance : {direction} ({abs(difference):.1f} {unite} de variation)")

    if etat_actuel == "NORMAL":
        print(f"  ✅ Dernière valeur ({derniere} {unite}) dans la zone normale.")
    elif etat_actuel == "BAS":
        print(f"  ⚠️  Dernière valeur ({derniere} {unite}) TROP BASSE — {seuil['conseil_bas']}")
    else:
        print(f"  ⚠️  Dernière valeur ({derniere} {unite}) TROP HAUTE — {seuil['conseil_haut']}")


# ─── Alertes santé : vérifier chaque mesure par rapport aux seuils ───────────
def verifier_alertes():
    records = storage.charger_records()

    if not records:
        print("  Aucune mesure enregistrée.")
        return

    alertes_trouvees = False

    for record in records:
        type_mesure = record["type_mesure"]
        if type_mesure not in SEUILS:
            continue  # type sans seuil (ex: maladie)

        valeur = _convertir_valeur(record["valeur"], type_mesure)
        if valeur is None:
            continue

        seuil = SEUILS[type_mesure]
        unite = seuil["unite"]

        if valeur < seuil["min"]:
            print(f"  🔴 ALERTE — {type_mesure.upper()} trop bas : {valeur} {unite} (normal ≥ {seuil['min']})")
            print(f"     Conseil : {seuil['conseil_bas']}")
            alertes_trouvees = True
        elif valeur > seuil["max"]:
            print(f"  🔴 ALERTE — {type_mesure.upper()} trop haut : {valeur} {unite} (normal ≤ {seuil['max']})")
            print(f"     Conseil : {seuil['conseil_haut']}")
            alertes_trouvees = True

    if not alertes_trouvees:
        print("  ✅ Toutes vos mesures sont dans les limites normales. Continuez ainsi !")


# ─── Résumé complet ───────────────────────────────────────────────────────────
def resume_complet():
    print("\n" + "=" * 55)
    print("         RÉSUMÉ COMPLET DE VOTRE SANTÉ")
    print("=" * 55)

    types_mesures = ["poids", "tension", "glycemie", "temperature", "cardiaque", "sommeil"]
    au_moins_une = False

    for type_mesure in types_mesures:
        if obtenir_valeurs(type_mesure):
            au_moins_une = True
            print(f"\n--- {type_mesure.upper()} ---")
            calculer_stats(type_mesure)
            detecter_tendance(type_mesure)

    if not au_moins_une:
        print("\n  Aucune mesure enregistrée. Ajoutez des mesures d'abord.")

    print("\n" + "-" * 55)
    print("ALERTES SANTÉ")
    print("-" * 55)
    verifier_alertes()
    print("=" * 55)


if __name__ == "__main__":
    resume_complet()