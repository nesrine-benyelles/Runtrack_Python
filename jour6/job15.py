# Liste donnée
nombres = [22.4, 4.0, 16.22, 9.10, 11.00, 12.22, 14.20, 5.20, 17.50]

arrondis = []

# ---- Trouver la longueur de la liste sans len() ----
longueur = 0
for _ in nombres:
    longueur += 1

# ---- Arrondir manuellement sans round() ----
i = 0
while i < longueur:
    num = nombres[i]

    entier = int(num)        # partie entière
    decimal = num - entier   # partie décimale

    if decimal >= 0.5:
        entier = entier + 1

    arrondis += [entier]     # équivalent à append()
    i += 1

# ---- Trier manuellement sans sort(), range() ni len() ----
i = 0
while i < longueur:
    j = i + 1
    while j < longueur:
        if arrondis[i] > arrondis[j]:
            # échange des valeurs
            temp = arrondis[i]
            arrondis[i] = arrondis[j]
            arrondis[j] = temp
        j += 1
    i += 1

print(arrondis)
