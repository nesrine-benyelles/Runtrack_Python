 #chaine= "abcdefghijklmnopqrstuvwxyz"*6

# for i in range(1, len(chaine)+1 ):
#     print(chaine[:i])
#     if i == 26:
#         break

# i= 1 
# while i <= len(chaine):
#     print(chaine[:i])
#     i+=2

# chaine = "abcdefghijklmnopqrstuvwxyz"*10
# for i in range(1, 27):  # On limite à 26 caractères (longueur de l'alphabet)
#     print(chaine[:i])

# import string

# string = string.ascii_lowercase
# lea=len(string)

# #pour chaque i associe a un chiffre, il afichera l'index de 0 à i ce qui fera une suite pyramidale
# for i in range (lea+1) :
#         print(string[:i])
 

chaine = "abcdefghijklmnopqrstuvwxyz" * 10 #initialisation de la chaîne
indexe = 0 #indexe sert à choisir quelle lettre afficher dans la chaîne
resultat = "" #on initialise l'affichage
pas= 1
while indexe < len(chaine):
    resultat = resultat  + chaine[indexe:indexe + pas] 
    print(resultat)  
    indexe = indexe + pas# on ajoute une lettre à la suite
    pas= pas + 1 # on passe à la lettre suivante