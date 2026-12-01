nome = input("Nome do cliente: ")
saldo = float(input("Digite o saldo do cliente: "))
saque = float(input("Digite o valor do saque: "))

if saque <= 0:
    print("Saque inválido")
elif saque > saldo :
    print("Saldo insuficiente")
else:
    saldo -= saque
    print(f"Saque valido.\n Seu saldo é R${saldo:.2f}")
    
