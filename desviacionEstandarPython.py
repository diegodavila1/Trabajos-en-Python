import math
print("ESTE ALGORITMO CALCULA LA DESVIACION ESTANDAR")

numDatos = int(input("NUMERO DE DATOS (MINIMO DOS): "))
while numDatos < 2:
    print("SE ESPERAN DOS DATOS O MAS")
    numDatos = int(input("NUMERO DE DATOS (MINIMO DOS): "))

dato = []
resultado = 0

for i in range(numDatos):
    num = float(input(f"DATO {i+1}: "))
    dato.append(num)
    resultado += num

prom = resultado / numDatos

Desviacion = 0
for i in range(numDatos):
    Desviacion += (dato[i] - prom) ** 2

Desviacion = math.sqrt(Desviacion / (numDatos - 1))

print("LA SUMA DE LOS DATOS ES:", resultado)
print("EL PROMEDIO ES:", prom)
print("LA DESVIACION ESTANDAR ES:", Desviacion)
