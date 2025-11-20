while True:
    try:
        x = int(input("Introduce un numero entero:"))
        if x < 1:
            raise Exception ("Valor fuera de rango")
    except ValueError:
        print ("ERROR: no es un entero")
    except Exception as error:
        print("ERROR:",error)    
    else:
        break    