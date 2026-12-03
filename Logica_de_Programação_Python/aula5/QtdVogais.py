palavra = input("Digite uma palavra: ")
QTDvogais = 0

for i in palavra:
    if i in "aeiou":
        QTDvogais +=1
print(f"A quantidade de vogais é/são {QTDvogais}")           
    