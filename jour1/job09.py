#Définir un produit

nom_propuit= "cahier"
prix_unitaire= 2.5
quantite_stock= 100

#Afficher les informations du produit 

""" print(Produit , "nom_propuit")
print(Prix unitaire + "prix_unitaire")
print(Quantité en stock + "quantite_stock") """

print(f"Nom du produit : {nom_propuit}")
print(f"Prix unitaire : {prix_unitaire}")
print(f"Quantité en stock : {quantite_stock}")

# Ajouter des produits en stock

ajout = int(input("Entrez la quantité de produits à ajouter en stock : "))
quantite_stock += ajout
print(f"Le stock a été mis à jour. Nouveau stock : {quantite_stock}")


achat = int(input("Entrez la quantité de produits que vous souhaitez acheter : "))

if achat <= quantite_stock:
    quantite_stock -= achat
    print(f"Achat confirmé. Nouveau stock : {quantite_stock}")
else:
    print("Quantité insuffisante en stock pour cet achat.")



prix_unitaire *= 1.10  # Augmentation de 10%
print("Le prix du produit a augmenté de 10 % suite à l'inflation.")

print("\n=== Informations mises à jour du produit ===")
print(f"Nom du produit : {nom_propuit}")
print(f"Nouveau prix unitaire : {prix_unitaire:.2f} €")
print(f"Quantité actuelle en stock : {quantite_stock}")
print(f"Valeur totale actuelle en stock : {prix_unitaire * quantite_stock:.2f} €")
