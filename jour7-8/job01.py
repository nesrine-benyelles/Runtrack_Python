def draw_rectangle(width, height):
    # width c'est le nombre de - entre les deux |
    # height c'est le nombre de | de haut en bas 
    print("|" + "-" * width + "|")
    print("|" + " " * width + "|")
    print("|" + "-" * width + "|")

draw_rectangle(10, 3)