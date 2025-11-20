# nombre del archivo: saludo.py
# descripcion: imprime un saludo
# autor: diego
# fecha: 28/10/2025



nombre = " Diego Ivan Davila "
edad = 19
peso = 90.7

nombre = input()
print ( nombre," , tienes ",edad," anos y pesas ",peso," kg",sep = " ") # sep = quita los espacios
print ( "{0:25}{1:8}{2:12}".format(" Nombre","Edad"," Peso" ))
print ("%-25s %-8d %-12.2f"%(nombre,edad,peso))

nombre = input()
print ( nombre," , tienes ",edad," anos y pesas ",peso," kg",sep = " ")