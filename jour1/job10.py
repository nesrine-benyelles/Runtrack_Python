# job10.py
# Simulation financière d’un investissement

# Étape 1 : Initialisation des variables
montant_initial = 20000     # montant de départ en euros
taux_rendement = 5          # taux annuel en pourcentage (%)

# Étape 2 : Calcul du gain annuel
gain_annuel = montant_initial * (taux_rendement / 100)
print("=== Situation initiale ===")
print(f"Montant initial : {montant_initial:.2f} €")
print(f"Taux de rendement : {taux_rendement:.2f} %")
print(f"Gain annuel : {gain_annuel:.2f} €")

# Étape 3 : L’investisseur augmente son capital et le taux augmente aussi
montant_initial += 5000          # il ajoute 5000 €
taux_rendement += 2              # le taux augmente de 2 %

gain_annuel = montant_initial * (taux_rendement / 100)
print("\n=== Après ajout de capital ===")
print(f"Nouveau montant investi : {montant_initial:.2f} €")
print(f"Nouveau taux de rendement : {taux_rendement:.2f} %")
print(f"Nouveau gain annuel : {gain_annuel:.2f} €")

# Étape 4 : L’investisseur retire 10% du montant total
montant_initial -= montant_initial * 0.10    # retrait de 10%
taux_rendement -= 1                          # rendement diminue de 1%

gain_annuel = montant_initial * (taux_rendement / 100)
print("\n=== Après retrait de 10% ===")
print(f"Montant après retrait : {montant_initial:.2f} €")
print(f"Nouveau taux de rendement : {taux_rendement:.2f} %")
print(f"Nouveau gain annuel : {gain_annuel:.2f} €")
