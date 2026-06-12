"""

 
 Sets.- 
  Es un tipo de datos para tener una coleccion de valores pero no tiene ni indice ni orden

  Set es una colección desordenada, inmutable* y no indexada. No hay miembros duplicados.
"""
print("\033c")

set1={"python","SQL","estructurado"}
print(set1) 

for i in set1:
    print(i)

set2={"hola",True,33,3.1416}
print(set2)

set2_respaldo=set2.copy()
set2.clear()
print(set2)
print(set2_respaldo)

set3={""}
print(set3) 

set3.add("hola")
set3.add(3)
set3.add(3.1416)
set3.add("3")
print(set3)
set3.add(3)
print(set3)

set3.pop()
set3.pop()
print(set3)
set3.clear()
print(set3)
set3.add("hola")

lista=[10,9.5,8.2,7.5,6.8]
conjunto=set(lista)
lista=list(conjunto)
print(lista) 
#ejemplo Crear un programa que solicite los email de los alumnos de la UTD almacenar en una lista y posteriormente mostrar en pantalla los email sin duplicados

lista_email = []
set_email = set()
opc="S"

while opc=="S":
    email = input("Ingrese el email del alumno: ")
    lista_email.append(email)
    set_email.add(email)
    opc = input("¿Desea agregar otro email? (S/N): ").upper().strip()

set_email=set(lista_email)
lista_email=list(set_email)
print(lista_email)

#Solucion 1
print("Emails sin duplicados (usando lista):")
email = []
resp = "SI"
while resp == "SI":
    email.append(input("Email: ").strip())
    resp = input("¿Desea agregar otro email? (si/no): ").upper().strip()
    if resp == "NO":
        break
email_sin_duplicados = list(set(email))
for email in email_sin_duplicados:
    print(email)
    
#Solucion 2
emails = []

resp = True
while resp:
    emails.append(input("Email: ").strip())
    resp = input("¿Desea agregar otro email? (si/no): ").upper().strip() == "SI"
emails_sin_duplicados = list(set(emails))
for email in emails_sin_duplicados:
    print(email)
