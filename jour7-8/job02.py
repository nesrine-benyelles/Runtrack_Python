def draw_triangle(height):
    # Chaque ligne sauf la dernière
    for i in range(height - 1):
        # Calculer le nombre d'espaces à gauche pour centrer
        espaces = height - 1 - i
        # Calculer le nombre d'espaces à l'intérieur du triangle
        espaces_interieur = i * 2
        # Afficher la ligne
        print(" " * espaces + "/" + " " * espaces_interieur + "\\")
    
    # Afficher la base du triangle
    print("/" + "_" * ((height - 1) * 2) + "\\")

# Exemple : triangle de hauteur 
draw_triangle(100)

