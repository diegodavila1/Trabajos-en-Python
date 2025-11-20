# UNA FUNCION QUE CALCULE EL FACTORIAL DE UN NUMERO
# SI ES NEGATIVO, LANZA UNA EXCEPCION

def CalcularFactorial(n):
    if n < 0:
        raise ValueError("ERROR: no existe factorial de números negativos.")
    
    fact = 1
    for i in range(2, n + 1):
        fact *= i
    return fact


# ----------------------------------------

print("ESTE ALGORITMO CALCULA FACTORIALES")

try:
    n = int(input("Número: "))
    resultado = CalcularFactorial(n)
    print(f"{n}! = {resultado}")

except ValueError as error:
    print(error)
