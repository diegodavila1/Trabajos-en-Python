abecedario = "abcdefghijklmnopqrstuvwxyz"
mensaje = "los naranjeros de hermosillo van a quedar campeones"
clave = 3
cifrado = ""

for letra in mensaje:
    if letra in abecedario:
        pos = abecedario.index(letra)
        nueva_pos = (pos + clave) % 26
        cifrado += abecedario[nueva_pos]
    else:
        cifrado += letra   # espacios y otras cosas

print("MENSAJE CIFRADO:")
print(cifrado)
