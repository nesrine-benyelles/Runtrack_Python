L=[8,24,27,48,2,16,9,7,84,91]
somme =0
for i in L :
    if i%2==0:
        somme+=i
        print(f"les nombres pairs : {i}")
print(f"la somme des valeurs pairs : ",somme )