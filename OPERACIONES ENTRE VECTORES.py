print ("ESTE ALGORITMO CALCULA OPERACIONES ENTRE VECTORES")

import math
 
while True:
 print ("                 MENU                            ")
 print ("1- SUMA DE DOS VECTORES")
 print ("2- RESTA DE DOS VECTORES" )
 print ("3- PRODUCTO PUNTO DE DOS VECTORES")
 print ("4- PRODUCTO DE UN VECTOR POR UN ESCALAR (NUMERO REAL)")
 print ("5- NORMA (MAGNITUD) DE UN VECTOR")
 print ("6- SALIR")

 op = int(input("ELIGE UNA OPCION (solamente el numero que corresponde a la opcion): "))

 if op == 6:
    print ("FIN DEL PROGRAMA")  
    break
 dim = int(input("DIMENSION:"))
 while dim <2:
    print("VALOR NO VALIDO")
    dim = (input("DIMENSION:"))
    
 vectorA = []
 vectorB = []
 
 if op in [1, 2, 3, 4, 5]:
        print("INTRODUCE LOS VALORES DEL VECTOR A:")
        for i in range(dim):
            valor = float(input(f"A[{i+1}]: "))
            vectorA.append(valor)

 if op in [1, 2, 3]:
        print("INTRODUCE LOS VALORES DEL VECTOR B:")
        for i in range(dim):
            valor = float(input(f"B[{i+1}]: "))
            vectorB.append(valor)
 
 if op == 1:
     print ("SUMA DE DOS VECTORES")   
     suma = [vectorA[i] + vectorB[i] for i in range(dim)]
     print("La suma es:", suma)
    
 elif op == 2:
     print ("RESTA DE DOS VECTORES")   
     resta = [vectorA[i] - vectorB[i] for i in range(dim)]
     print("La resta es:", resta)
     
 elif op == 3:
    print ("PRODUCTO PUNTO DE DOS VECTORES")     
    productoPunto = sum(vectorA[i] * vectorB[i] for i in range(dim))
    print("El producto punto es:", productoPunto)
    
 elif op == 4:
     print ("PRODUCTO DE UN VECTOR POR UN ESCALAR (NUMERO REAL)")   
     escalar = float(input("ELIGE TU ESCALAR:"))
     productoEscalar = [escalar * vectorA[i] for i in range(dim)]
     print("El resultado es:", productoEscalar)
      
 elif op == 5:
     print ("NORMA (MAGNITUD) DE UN VECTOR")   
     norma = math.sqrt(sum(vectorA[i] ** 2 for i in range(dim)))
     print("La norma (magnitud) del vector es:", round(norma, 4))
 
     
     
  