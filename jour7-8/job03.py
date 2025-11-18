def draw_varpet(n):
    for i in range(n+1):  # chaque ligne
        for j in range(n+1):  # chaque colonne
            if i == n-j :    # diagonale 
                print("X",end="")
            else :
                print("*", end="")
            
        print() # pour revenir a la ligne 
            

draw_varpet(10)