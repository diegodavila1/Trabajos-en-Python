print("ESTE ALGORITMO CALCULA LAS COMBINACIONES DE N EN R")

n = int(input("N:"))
while n < 0:
    print ("VALOR NO VALIDO")
    n = int(input("N:"))

r = int(input("R:"))
while r < 0 or r > n:
    print ("VALOR NO VALIDO")
    r = int(input("R:"))

fact = 1
for i  in range (2, n+1):
    fact = fact * i

factr = 1 
for i  in range (2, r+1):
    factr = factr * i

factnr = 1
nr = n - r
for i  in range (2, nr+1):
    factnr = factnr * i

combi = fact / (factr*factnr)

print ("LA COMBINACION ES: ", combi)
