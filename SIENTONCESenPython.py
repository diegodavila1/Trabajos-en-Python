# Seleccion sencilla
#if condicion:
    #sentencia

#Seleccion doble
 #if condicion:
 #       sentencia
 #       else  
   #     sentencia

#Seleccion multiple
#if condicion:
 #     sentencia
#else
  #    if concidicion:
        #    sentencia
    #  else  
           
print("ESTE ALGORITMO CALCULA EL VALOR ABSOLUTO DE UN NUMERO:")    
   
x = int(input("INTRODUCE UN NUMERO REAL:"))

if x >= 0:
    ValAbs = x
else:
    ValAbs = -x

print ('|',x ,"| es el valor absoluto.")
