# funcion que reciba un indice y devuelva el siguiente numero de la sucesion de fibonacci
def fab (num)  :
    if num < 0:
        raise ValueError("ERROR: no se puede con números negativos.")
    suc = []
    a,b= 0,1
    for _ in range(n):
        suc.append(a)
        a, b = b, a + b
    
    return suc

#-------------------------------

try:
    n = int(input("¿Cuántos términos quieres?: "))
    serie = fab(n)
    print("Sucesión de Fibonacci:")
    print(serie)

except ValueError as error:
    print(error)
    