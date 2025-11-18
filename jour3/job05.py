for i in range(2,1001):
    N = True
    for j in range(2, i):
        if i % j == 0:
            N= False
            break
    if N :
        print(i,end=" ")