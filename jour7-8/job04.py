def fct(message, decalage ):
    alphabet= "abcdefghijklmnopqrstuvwxyz"
    resultat= "" 

    for char in message.lower():
        if char in alphabet:
            #alphabet.index(char) donne la position de la lettre dans l’alphabet
            index = (alphabet.index(char)+ decalage)% 26
            #on prend la lettre à la position calculée (alphabet[index]) et on l’ajoute à la fin de la chaîne resultat
            resultat += alphabet[index]
        else:
            resultat += char  # on garde les autres caractères
    return resultat

print(fct("bonjour",3))

