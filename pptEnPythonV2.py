print("ESTE ALGORITMO JUEGA A PIEDRA, PAPEL O TIJERAS")

from random import randint

ganados = 0
perdidos = 0
empatados = 0

while True:
    print("VAMOS A JUGAR, ESCOGE UNA OPCIÓN")
    print(" 0.- SALIR")
    print(" 1.- PIEDRA")
    print(" 2.- PAPEL")
    print(" 3.- TIJERA")

    op = int(input("ELIGE UNA OPCIÓN (0,1,2,3): "))
 
    while op < 0 or op > 3:
        print("OPCIÓN NO VÁLIDA, OPCIÓN FUERA DE RANGO")
        op = int(input("ELIGE UNA OPCIÓN (0,1,2,3): "))

    if op == 0:
        print("SALISTE DEL JUEGO")
        break

    opM = randint(1, 3)
    opciones = ["SALIR","PIEDRA", "PAPEL", "TIJERA"]

    print(f"TÚ ELEGISTE: {opciones[op]}")
    print(f"YO ESCOGÍ: {opciones[opM]}")

    if op == opM:
        print("EMPATE")
        empatados += 1
    elif (op == 1 and opM == 3) or (op == 2 and opM == 1) or (op == 3 and opM == 2):
        print("GANASTE")
        ganados += 1
    else:
        print("PERDISTE")
        perdidos += 1

# Mostrar resultados finales
print("RESUMEN DEL JUEGO:")
print("GANASTE ", ganados, "veces.")
print("PERDISTE", perdidos, "veces.")
print("EMPATASTE", empatados, "veces.")

