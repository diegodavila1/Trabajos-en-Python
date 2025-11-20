print ("ESTE ALGORITMO ORDENA LOS VALORES DE MENOR A MAYOR")

val1 = int(input("NUMERO 1: "))
val2 = int(input("NUMERO 2: "))
val3 = int(input("NUMERO 3: "))

if val1 > val2:
    val1,val2 = val2, val1
if val2 > val3:
    val2,val3 = val3, val2    
if  val1 > val2:
   val1,val2 = val2, val1   
   
print("NUMEROS ORDENADOS:", val1,val2,val3)