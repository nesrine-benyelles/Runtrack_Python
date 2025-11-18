def time_to_text(nombre_entier):
    if not isinstance(nombre_entier, int) or nombre_entier < 0:
        print("Erreur : la valeur doit etre entier positif")
        return
    
    heures = nombre_entier // 60
    minutes= nombre_entier% 60
    print(f"{heures} heures et {minutes} minutes")

time_to_text(300)
time_to_text(150)
time_to_text(45)
time_to_text(-100)
