print("ESTE ALGORITMO DA EL AREA DE UN TRIANGULO")

base = float (input( "base: " ))
while base < 0:
    print ("SE ESPERABA UN VALOR POSITIVO.")
    base = float (input( "base: " ))

altura = float (input( "altura: " ))
while altura < 0:
    print ("SE ESPERABA UN VALOR POSITIVO.")
    altura = float (input( "altura: " ))

area = base*altura/2

print("TU AREA ES:", area)