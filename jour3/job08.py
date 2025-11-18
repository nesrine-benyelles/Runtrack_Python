a= float(input("Longuer a : "))
b= float(input("Longuer b :" ))
c= float(input("Longuer c : "))

if a+b>c and a+c>b and b+c>a :
    print("les longuers peut contruire un triangle")
    equilateral = (a == b == c)
    #print("passe ici")
    isoscele = (a == b or a == c or b == c)
    rectangle = (a**2 == b**2 + c**2 or
             b**2 == a**2 + c**2 or
            c**2 == a**2 + b**2)
    #print("passe ici 2")
    if  rectangle and  isoscele:
        print(" un triangle rectangle et isocèle ")
    elif rectangle: 
        print("un triangle rectangle")
    elif isoscele:
        print("un triangle isocèle")
    elif equilateral:
        print("un triangle équilatéral")
    else:
        print("triangle quelconque")
else:
    print("les longuers ne peut pas contruire un triangle")
