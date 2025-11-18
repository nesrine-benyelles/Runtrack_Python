def my_sort(liste):
    coups = 0
    n = len(liste)

    # On parcourt la liste plusieurs fois jusqu'à ce qu'elle soit triée
    for i in range(n):
        for j in range(0, n - 1 - i):
            # Si l'élément courant est plus grand que le suivant → on échange
            if liste[j] > liste[j + 1]:
                liste[j], liste[j + 1] = liste[j + 1], liste[j]
                coups += 1  # On compte l'échange

    print(f"Nombre total de coups : {coups}")
    return liste


# Exemple d'utilisation :
print(my_sort([5, 3, 8, 1, 4]))



