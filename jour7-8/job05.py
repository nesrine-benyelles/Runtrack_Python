def distance_parcoure(marche, hauteur_cm):
    distance_parcoure= marche * hauteur_cm
    distance_aller_retour = 2*(marche* hauteur_cm)
    distance_par_jour= 5* (2* marche* hauteur_cm)
    distance_par_semaine_cm= 7*5*(2* marche* hauteur_cm)
    distance_par_semaine_m= distance_par_semaine_cm / 100
    print(f"pour {marche} marches de {hauteur_cm} cm , le gardien parcourt {distance_par_semaine_m:.2f}m par semaine.")

distance_parcoure(100,  20)