paises = ["Brasil", "Estados Unidos", "China", "Chile", "Bolivia"]
pais = input("Insira o país que será removido da lista: ")

if pais in paises:
    paises.remove(pais)
print(paises)

