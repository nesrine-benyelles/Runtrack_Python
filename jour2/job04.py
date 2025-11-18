N = int(input("Entrez un entier superieur à zéro pour N : " ))
for i in range(1, N+1):
    print(f"\Table de multiplication de {i} : ")
    for j in range(0, 10):
        print(f"{i}*{j}={i*j}")
