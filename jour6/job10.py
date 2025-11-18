L = [8, 24, 27, 48, 2,16, 9, 102, 7, 84, 91]
produit=1
for i in L :
    if 25 <= i <= 90 : 
        produit*= i
        print(i)

print("le produit de toutes les valeurs de la liste comprises entre 25 et 90 : ", produit)
