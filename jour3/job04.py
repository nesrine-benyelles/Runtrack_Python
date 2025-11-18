for i in range(1,101,1):
    n=i%3
    N=i%5
    if n==0 and N==0 :
        print("FizzBuzz")
    elif N ==0 : 
        print("Buzz")
    elif n==0:
        print("Fizz")
    else:
        print(i)
