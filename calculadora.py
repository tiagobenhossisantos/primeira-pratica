while True:
    operador = input("Qual calculo [+ ou -]? ")

    if operador == "+":
        numero_1 = int(input("Digite o primeiro numero: "))
        numero_2 = int(input("Digite o segundo numero: "))
        print(f"Resultado: {numero_1 + numero_2}")
        break  # Sai do loop após calcular
        
    elif operador == "-":
        numero_1 = int(input("Digite o primeiro numero: "))
        numero_2 = int(input("Digite o segundo numero: "))
        print(f"Resultado: {numero_1 - numero_2}")
        break  # Sai do loop após calcular
        
    else:
        print("Opção inválida! Tem que digitar + ou -.")
        # Como não tem 'break' aqui, ele volta para o início do while

