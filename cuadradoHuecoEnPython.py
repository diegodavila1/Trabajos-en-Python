print("ESTE ALGORITMO CREARA UN RELOJ DE ARENA RELLENO SEGUN SUS MEDIDAS")

permitido = ["*", "#", "$", "%", "&", "!", "~", "?", "@"]

print("SIMBOLOS PERMITIDOS: [*, #, $, %, &, !, ~, ?, @]")

#   RELOJ DE ARENA
simbolo = str(input("SIMBOLO: "))
while simbolo not in permitido:
    print("SIMBOLO NO VALIDO, PRUEBA CON ESTOS:", permitido)
    simbolo = str(input("SIMBOLO: "))

print("NOTA: LA DIMENSION TIENE QUE SER UN VALOR NUMERICO IMPAR")
dim = int(input("DIMENSION (1-21): "))
while dim <= 0 or dim > 21 or dim % 2 == 0:
    print("VALOR FUERA DE RANGO")
    dim = int(input("DIMENSION (1-21): "))

fila = dim
I = 1
J = 1

# PARTE SUPERIOR 
while fila >= 1:
    espacios = dim - fila
    for i in range(espacios):
        print(" ", end="")

    limite = 2 * fila - 1
    for j in range(limite):
        print(simbolo, end="")

    print("")  # salto de línea
    fila -= 1  # reduce la fila para hacer más pequeña la figura

# PARTE INFERIOR 
for fila in range(2, dim + 1):
    espacios = dim - fila
    for i in range(espacios):
        print(" ", end="")

    limite = 2 * fila - 1
    for j in range(limite):
        print(simbolo, end="")

    print("")  
