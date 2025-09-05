A=input("digite um inteiro")
B=input("digite outro inteiro")
C=input("mais um inteiro")
soma=int(A)+int(B)+int(C)
media=soma/3
print(soma)
print(media)

 while True:
    Escolha = input("Escolha um local: ")
    encontrado = False

    for local in locais:
        if Escolha == local["name"]:
            print(local["description"])
            encontrado = True
            break

    if encontrado:
        break  # Sai do loop se encontrou o local
    else:
        print("Local não encontrado. Por favor, tente novamente.")