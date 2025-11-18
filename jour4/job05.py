def calcule(num1, operator, num2):
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        return num1 / num2
    elif operator == "%":
        return num1 % num2
    else:
        return "Opérateur inconnu"
    
print(calcule(5, "+", 3))  
print(calcule(10, "-", 4)) 
print(calcule(6, "*", 7))  
print(calcule(20, "/", 5)) 
print(calcule(10, "%", 3)) 
print(calcule(5, "^", 2))  


    