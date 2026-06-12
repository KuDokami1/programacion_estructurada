from paquete1 import modulos 
def borrar_pantalla():
    modulos.borrarpantalla()

nom="nombre"
ape= "apellido"

nombre,apellido=modulos.funcion4(nom,ape)
edad=modulos.solicitaredad()
print(f"El nombre del alumno es: {nombre} {apellido}\nEdad:{edad}") 

def solicitaredad():
    edad=int(input("edad: "))
    return edad
