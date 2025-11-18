def fct_1(type, saison):
    if type== "fruits" and saison=="hiver":
        print("Orange, madarine et kiwi")
    elif type== "fruits" and saison=="été":
        print("Poire, fraise, cassis")
    elif type== "légume" and saison=="hiver":
        print("carotte, topinambour, endive")
    elif type== "légume" and saison=="été":
        print("artichaut, aubergine, navet")
    else:
        print("")


fct_1("fruits","hiver")
fct_1("fruits","été")
fct_1("légume","hiver")
fct_1("légume","été")
fct_1("fruits","légume")
