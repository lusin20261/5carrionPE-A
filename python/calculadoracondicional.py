print("=======================================================")
print("=======BIENVENIDOS A MI CALCULADORA DE LOS CRAKS=======")
print("=======================================================")

while True:
    print("")
    print("¿QUE OPERACION QUIERES ASER PAPU TODAS SON CRAKS?")
    print("a) SUMA PAPULANDIA")
    print("b) RESTA DE YUPILANDIA")
    print("c) MULTIPLICACION DE LOS 67")
    print("d) DIVICION DE LOS MINIONS 67")
    print("e) POTENCIAM PAPU")
    print("f) RADICACION PAPU")
    print("g) SALIR DE LA CALCULADORA DE LOS MEJORES EXITOSOS")
    print("---------------------------------------------------")

    opcion = input("ELIGE UNA OPCION DE LOS PAPUS:")

    if opcion == "a":
        num1 = input("INGRESA EL PRIMER NUMERO CRAK:")
        print("")
        num1 = int(num1)
        num2 = input("INGRESA EL SEGUNDO NUMERO EXITOSO:")
        print("")
        num2 = int(num2)
        print("el resultado de la suma papu es:",num1+num2)

    elif opcion == "b":
        num1 = input("ingresa el primer numero crak de los papus: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero papu: ")
        num2 = int(num2)
        print("el resultado de la resta papu es: ",num1-num2)

    elif opcion == "c":
        num1 = input("ingresa el primer numero exitoso:")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero de los papus: ")
        num2 = int(num2)
        print("el resultado de la multiplicacion es: ",num1*num2)

    elif opcion == "d":
        num1 = input("ingresa el numero de yupilandia xd: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero de papulandia")
        num2 = int(num2)
        print("el resultado de la divicion es: ",num1/num2)

    elif opcion == "e":
        num1 = input("ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("ingrasa el segundo numero: ")
        num2 = int(num2)
        print("el tresultado es: ",num1**num2)

    elif opcion == "f":
        num1 = input("ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero: ")
        num2 = int(num2)
        print("el resultado es: ",num1**(1/num2))

    elif opcion == "g":
        print("gracias por estar en la calculadora papu")
        break

    else:
        print("opcion incorrecta JAJAJASJAJAAJ")

print("gracias por su preferencia a la calculadora")
print("---------------------------------------------------------------")