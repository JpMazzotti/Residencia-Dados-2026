qtdPaes = int(input("Quantidade de paes: "))
qtdBroas = int(input("Quantidade de broas: "))

custoPaes = qtdPaes*0.50
custoBroas = qtdBroas*5.00
total = custoBroas+custoPaes
poupanca = total*0.10

print(f"A quantidade de paes é {qtdPaes} e a quantidade de broas é {qtdBroas} , o total será {total} e o arrecadado para a poupança é de {poupanca}")