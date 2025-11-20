print ("ESTE ALGORITMO CALCULA FACTORIALES")

n = int(input("Numero:"))
while n < 0:
    n = int(input("Numero:"))

fact = 1

for i  in range (2, n+1):
    fact = fact * i

print (n, "! =", fact)    