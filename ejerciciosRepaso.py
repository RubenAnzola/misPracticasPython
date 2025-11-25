"""
suma de 2 numeros
"""
"""
a= int (input("Introduce un numero 1"))
b= int(input("introduce numero 2 2"))
print("la suma es :" , a + b)
"""

"""
Recorer un array y sumar sus valores
"""
"""
edades=[3,8,26,2,5,7,9,3,4]
suma=0

for i in edades:
    suma+= i
print(suma)
"""

"""
Recorer un array y multiplica sus valores
"""


numeros1 = [3,8,26,2,5,7,9,3,4]

producto = 1  # importante para in actualizando el valor a medida que el indice va rodando de posicion

for i in range(len(numeros1)):
    producto = producto * numeros1[i]

print(producto)    



"""
Recorer dos array y multiplica sus valores
"""

"""
numeros1=[3,8,26,2,5,7,9,3,4]
numeros2=[3,8,26,2,5,7,9,3,4]
resultado=[]

for i in range(len(numeros1)):
        producto= numeros1[i] * numeros2[i]
        resultado.append(producto)
print(resultado)        
"""

"""
Recorer el array y mostrar el valor mayor
"""

numeros = [12, 4, 66, 8, 1, 99, 33]

mayor = numeros[0]

for i in numeros:
    if i > mayor:
        mayor = i

print(mayor)