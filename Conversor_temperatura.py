print("----------Conversor de Temperatura-----------")
print("")
print("1 - Celsius")
print("2 - Fahrenheit")
print("3 - Kelvin")

valido = False

while not valido:
    escolha = int(input("Qual temperatura deseja converter? "))
    match escolha:
        case 1:
            celsius = float(input("Digite a temperatura em Celsius: "))
            valido = True
        case 2:
            farenheit = float(input("Digite uma temperatura em Farenheit: "))
            valido = True
        case 3:
            kelvin = float(input("Digite a temperatura em Kelvin: "))
            valido = True
        case _:
            print("Opção inválida")

valido = False

while not valido:
    destino = int(input("Digite o destino da conversão: "))
    match destino:
        case 1:
            if escolha == 1:
                print("A temperatura em Celsius é: ",celsius)
            elif escolha == 2:
                celsius = (farenheit - 32) * 5/9
                print("A temperatura em Celsius é: ",celsius)
            else:
                celsius = kelvin - 273.15
                print("A temperatura em Celsius é: ",celsius)
            valido = True
        case 2:
            if escolha == 2:
                print("A temperatura em Fahrenheit é: ",farenheit)
            elif escolha == 1:
                farenheit = (celsius * 9/5) + 32
                print("A temperatura em Fahrenheit é: ",farenheit)
            else:
                farenheit = (kelvin - 273.15) * 9/5 + 32
                print("A temperatura em Fahrenheit é: ",farenheit)
            valido = True
        case 3:
            if escolha == 3:
                print("A temperatura em Kelvin é: ",kelvin)
            elif escolha == 1:
                kelvin = celsius + 273.15
                print("A temperatura em Kelvin é: ",kelvin)
            else:
                kelvin = (farenheit - 32) * 5/9 + 273.15
                print("A temperatura em Kelvin é: ",kelvin)
            valido = True
        case _:
            print("Opção inválida")