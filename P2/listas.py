import os

#Ejemplo 1 Crear una lista de numeros e imprimir el contenido
numeros=[10,34,25,45]
print(numeros)

lista="["
for i in numeros:
    lista+=f"{i}, "
print(f"{lista}]")

lista="["
for i in range (0,len (numeros)):
    lista+=f"{numeros[i]}, "
print(f"{lista}]")

lista="["
i = 0
while i < len(numeros):
    lista += f"{numeros[i]}, "
    i += 1
print(f"{lista}]")



#Ejemplo 2 Crear una lista de palabras y posteriormente buscar la coincidencia de una palabra 
palabras=["UTD","segundo","TI","MTI"]
Palabra=input("Ingrese la palabra a buscar: ").split()
if Palabra[0] in palabras:
    print(f"encontre la palabra en la lista")
else:
    print(f"No encontre la palabra en la lista")


#2DA FORMA
for i in palabras:
    if i == Palabra[0]:
        print(f"encontre la palabra en la lista")
        encotrado = True
        if encotrado:
            print(f"encontre la palabra en la lista")
else:   
    print(f"No encontre la palabra en la lista")
#3er FORMA
for i in range (0, len(palabras)):
    if palabras[i] == Palabra[0]:
        print(f"encontre la palabra en la lista")
        encotrado = True
        if encotrado:
            print(f"encontre la palabra en la lista")
else:   
    print(f"No encontre la palabra en la lista")

#4ta FORMA
i = 0
while i < len(palabras):
    if palabras[i] == Palabra[0]:
        print(f"encontre la palabra en la lista")
        encotrado = True
        if encotrado:
            print(f"encontre la palabra en la lista")
    i += 1
else:   
    print(f"No encontre la palabra en la lista")
#Ejemplo 3 Añadir elementos a la lista
lista=[]

true=True
while true:
    dato=input("Ingrese un dato a la lista o escriba salir para terminar: ").upper().strip()
    lista.append(dato) 
    true=input("¿Desea agregar otro dato? (s/n): ").lower() == "s"
    if true=="no":
        true=False

#version 2 
true="si"
while true=="si":
    dato=input("Ingrese un dato a la lista o escriba salir para terminar: ").upper().strip()
    lista.append(dato) 
    true=input("¿Desea agregar otro dato? (s/n): ").lower().strip()
print(lista)

#Ejemplo 4 Crear una lista multidimensional que permita almacenar el nombre y telefono de una agenda

agenda=[
    ["juan", "6183716269"],
    ["maria", "6183716280"],
    ["pedro", "6183716281"],
]

print(agenda)

for i in agenda:
    print(i)
    
for c in range(0, 2):
    for r in range(0,3):
        print(agenda[c],[r])

lista=""
for r in range(0,3):
    for c in range(0,2):
        lista+=f"{agenda[r][c]} "
    lista+="\n"
    print("["+lista+"]")
    
    

