def tri_croissant(L):
   # compter les elements sans len() ( taille contient le nombre d'elements de la liste)
    taille= 0
    for _ in L : 
        taille = taille +1
  #  la premier boucle indique combien de fois on a parcouru le liste ( compteur de passage )
    i=0
    while i <taille-1 :
  #  la deuxieme boucle fait la comparaison des elements 
        j=0
        while j < taille-1 :
# on fait la comparaison et échange 
            if L[j] > L[j + 1]:
                Sauv= L[j]
                L[j]=L[j+1]
                L[j+1]= Sauv
            j=j+1
        i=i+1
    return L

liste=[8, 3, 90, 2, 200, 6]
liste_triee= tri_croissant(liste)
# L = sorted(liste)
print(liste_triee)
         

