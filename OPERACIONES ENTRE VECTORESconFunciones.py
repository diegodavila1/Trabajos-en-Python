import math

def mostrar_menu():
    print("                 MENU                            ")
    print("1- SUMA DE DOS VECTORES")
    print("2- RESTA DE DOS VECTORES")
    print("3- PRODUCTO PUNTO DE DOS VECTORES")
    print("4- PRODUCTO DE UN VECTOR POR UN ESCALAR (NUMERO REAL)")
    print("5- NORMA (MAGNITUD) DE UN VECTOR")
    print("6- SALIR")
 
def pedir_vector(nombre, dim):
    vector = []
    print(f"INTRODUCE LOS VALORES DEL VECTOR {nombre}:")
    for i in range(dim):
        valor = float(input(f"{nombre}[{i+1}]: "))
        vector.append(valor)
    return vector
 
def Dimension ():
 dim = int(input("DIMENSION:"))
 while dim <2:
    print("VALOR NO VALIDO")
    dim = int(input("DIMENSION:")) 
 return dim

def SumaVectores (vectorA,vectorB,dim):
    suma = [vectorA[i] + vectorB[i] for i in range(dim)]
    print("La suma es:", suma)

def RestaVectores (vectorA,vectorB,dim):
    resta = [vectorA[i] - vectorB[i] for i in range(len(vectorA))]
    print("La resta es:", resta)

def ProductoPunto (vectorA,vectorB,dim):
    productoPunto = sum(vectorA[i] * vectorB[i] for i in range(dim))  
    print("El producto punto es:", productoPunto)
    

def ProductoEscalar(vectorA, dim):
    escalar = float(input("ELIGE TU ESCALAR:"))
    productoEscalar = [escalar * vectorA[i] for i in range(dim)]
    print("El resultado es:", productoEscalar)

def NormaVector(vectorA, dim):
    norma = math.sqrt(sum(vectorA[i] ** 2 for i in range(dim)))
    print("La norma (magnitud) del vector es:", round(norma, 4))

#-------------------------------------------------------------------------------------

while True:
    mostrar_menu()
    op = int(input("ELIGE UNA OPCION (solamente el numero que corresponde a la opcion): "))

    if op == 6:
        print("FIN DEL PROGRAMA")
        break

    dim = Dimension()

    vectorA = []
    vectorB = []

    if op in [1, 2, 3, 4, 5]:
        vectorA = pedir_vector("A", dim)

    if op in [1, 2, 3]:
        vectorB = pedir_vector("B", dim)

    if op == 1:
        print("SUMA DE DOS VECTORES")
        SumaVectores(vectorA, vectorB, dim)

    elif op == 2:
        print("RESTA DE DOS VECTORES")
        RestaVectores(vectorA, vectorB, dim)

    elif op == 3:
        print("PRODUCTO PUNTO DE DOS VECTORES")
        ProductoPunto(vectorA, vectorB, dim)

    elif op == 4:
        print("PRODUCTO DE UN VECTOR POR UN ESCALAR (NUMERO REAL)")
        ProductoEscalar(vectorA, dim)

    elif op == 5:
        print("NORMA (MAGNITUD) DE UN VECTOR")
        NormaVector(vectorA, dim)

    else:
        print("OPCION NO VALIDA")