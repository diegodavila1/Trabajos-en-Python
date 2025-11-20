abc = "AaBbCcDdEeFfGgHhIiJjKkLlMmNnOoPpQqRrSsTtUuVvWwXxYyZ  " 
print("CARACTERES DISPONIBLES:", abc)
mensaje = input("ESCRIBE TU MENSAJE:") 
clave = int(input("DEFINE EL VALOR DE LA CLAVE (NUMERO DE LETRAS QUE SE RECORRE):"))
cifrado = ""

for letra in mensaje:
    if letra in abc:
        pos = abc.index(letra)
        nueva_pos = (pos + clave) % len(abc)
        cifrado += abc[nueva_pos]
    else:
        cifrado += letra   # espacios y otras cosas

print("MENSAJE CIFRADO:")
print(cifrado)

descifrado = mensaje

for letra in mensaje:
    if letra in abc:
        pos = abc.index(letra)
        nueva_pos = (pos - clave) % len(abc)
        cifrado += abc[nueva_pos]
    else:
        cifrado += letra   # espacios y otras cosas
        
print("MENSAJE DESCIFRADO:")
print(descifrado)        
