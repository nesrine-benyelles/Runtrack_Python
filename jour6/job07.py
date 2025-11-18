L= [8,24,48,2,16]
compteur=0
for i in L:
    if i%3==0:
        compteur+=1
        
print(f"les nombre de multiples de 3 : {compteur}")