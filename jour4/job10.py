def verifier_nombre(nombre):
    if not isinstance(nombre, int) or nombre < 0:
        print("Erreur : la valeur doit etre entier positif")
        return
    
    if nombre %2 == 0:
        print(f"le nombre {nombre} est pair ")
    else:
        print(f"le nombre {nombre} est impair")


verifier_nombre(10)     
verifier_nombre(7)      
verifier_nombre(-4)     
verifier_nombre(3.14)   
verifier_nombre(0)      
