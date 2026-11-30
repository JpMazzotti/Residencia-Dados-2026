num1 = int(input("Primeiro numero: "))
num2 = int(input("Segundo numero: "))

if num1 % num2 == 0:
    print(f"{num1} é múltiplo de {num2}")
elif num2 % num1 == 0:
    print(f"{num2} é múltiplo de {num1}")
else:
    print("Os números não são múltiplos entre si")