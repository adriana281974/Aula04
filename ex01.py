n1 = int(input("Número 1: "))
n2 = int(input("Número 2: "))
n3 = int(input("Escolha um Número qualquer: "))
print("1 - Primeiro Número é Par ou Ímpar?")
print("2 - Qual Número é maior ? ")
print("3 - Escolha um Número qualquer ")
op = input("Escolha uma opção: ")
match op:
    case "1":
        print("1 - Par ou ímpar")
        if n1 %2==0:
             print(f"{n1} é par ")
        else:
            print(f"{n1} é impar.")
    case "2":
        if n1 > n2:
            print(f"{n1} é maior que {n2}")
        elif n1 < n2:
            print(f"{n1} é menor que {n2} ")
        else:
            print(f"{n1} é igual a {n2} ")
    case "3":
        n3 * 2
        print(f"{n3 * 2} é o dobro de {n3}")