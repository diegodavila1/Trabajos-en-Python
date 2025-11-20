print ("ESTE ALGORITMO CREARA UN CUADRADO RELLENO SEGUN SUS MEDIDAS")

permitido = ["*", "#", "$", "%", "&", "!", "~", "?", "@"]

#   CUADRADO
simbolo = str(input("SIMBOLO:"))
while simbolo not in permitido :
      print("SIMBOLO NO VALIDO, PRUEBA CON ESTOS:", permitido)
      simbolo = str(input("SIMBOLO:"))

base = int(input("BASE:"))
while base <= 0:
      print ("VALOR NO VALIDO")
      base = int(input("BASE:"))

altura = int(input("ALTURA:"))      
while altura <= 0:
      print ("VALOR NO VALIDO")
      altura = int(input("ALTURA:"))

J = 1
K = 1


for J in range (1, altura+1):
      for K in range(1,base+1):
            if J == 1 or J == altura or K == 1 or K == base:
                  print (simbolo, end= "")
            else:
                  print (" ", end = "")

      print ("")            