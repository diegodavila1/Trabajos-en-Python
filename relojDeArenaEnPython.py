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

# PARTE SUPERIOR
fila = dim
while fila >= 1:
    espacios = (dim - fila) // 2
    for i in range(espacios):
        print(" ", end="")
    for j in range(fila):
        print(simbolo, end="")
    print("")
    fila -= 2  # baja de 7→5→3→1

# PARTE INFERIOR
fila = 3
while fila <= dim:
    espacios = (dim - fila) // 2
    for i in range(espacios):
        print(" ", end="")
    for j in range(fila):
        print(simbolo, end="")
    print("")
    fila += 2  # sube de 3→5→7
