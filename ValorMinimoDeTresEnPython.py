print ("ESTE ALGORITMO TE DARA EL VALOR MINIMO DE TRES VALORES")

val1 = int(input("ESCRIBE EL PRIMER NUMERO:"))
val2 = int(input("ESCRIBE EL SEGUNDO NUMERO:"))
val3 = int(input("ESCRIBE EL TERCER NUMERO:"))

if val1 <= val2 and val1 <= val3:
	print(val1," es el valor mínimo.")
elif  val2 <= val3:
		
	print(val2," es el valor mínimo.")
else:
	print(val3," es el valor mínimo.")