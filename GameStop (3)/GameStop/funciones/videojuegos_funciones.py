from utils.colores import Color, Emoji
from crud.videojuegos_crud import insertarVideojuego, consultarVideojuegos, actualizarVideojuego, eliminarVideojuego

def agregarVideojuego(conexionBD):
    print(f"\t\t{Color.MORADO}....:::: {Emoji.JOYSTICK} AGREGAR VIDEOJUEGO {Emoji.JOYSTICK} ::::...{Color.FIN}\n")
    nombre=input(f"{Color.CIAN}Ingresa el nombre del videojuego: {Color.FIN}").upper().strip()
    categoria=input(f"{Color.CIAN}Ingresa la categoria: {Color.FIN}").upper().strip()
    plataforma=input(f"{Color.CIAN}Ingresa la plataforma: {Color.FIN}").upper().strip()
    precio=input(f"{Color.CIAN}Ingresa el precio: {Color.FIN}").strip()
    stock=input(f"{Color.CIAN}Ingresa el stock disponible: {Color.FIN}").strip()
    respuesta=insertarVideojuego(nombre,categoria,plataforma,precio,stock,conexionBD)
    if respuesta:
        input(f"...{Color.VERDE}¡Accion Realizada con Exito! {Emoji.CHECK}...{Color.FIN}")
    else:
        input(f"...{Color.ROJO}¡No fue posible realizar esta Accion intentalo nuevamente! {Emoji.ERROR}...{Color.FIN}")

def mostrarVideojuegos(conexionBD):
    print(f"\t\t{Color.MORADO}....:::: {Emoji.LISTA} CATALOGO DE VIDEOJUEGOS {Emoji.LISTA} ::::...{Color.FIN}\n")
    juegos=consultarVideojuegos(conexionBD)
    if len(juegos)>0:
        print(f"{Color.AMARILLO}\tCódigo\t\tNombre\t\tCategoria\t\tPlataforma\t\tPrecio\t\tStock{Color.FIN}")
        for i in juegos:
            print(f"\t{i[0]}\t\t{i[1]}\t\t{i[2]}\t\t{i[3]}\t\t{Emoji.DINERO}{i[4]}\t\t{i[5]}")
    else:
        print(f"...{Color.ROJO}¡No hay videojuegos que mostrar por el momento! {Emoji.ERROR}...{Color.FIN}")
    input(f"...{Color.CIAN}¡Oprima cualquier tecla para contunuar!...{Color.FIN}")

def editarVideojuego(conexionBD):
    print(f"\t\t{Color.MORADO}....:::: EDITAR VIDEOJUEGO ::::...{Color.FIN}\n")
    mostrarVideojuegos(conexionBD)
    id_juego=input(f"{Color.CIAN}Ingresa el codigo del videojuego a editar: {Color.FIN}").strip()
    precio=input(f"{Color.CIAN}Nuevo precio: {Color.FIN}").strip()
    stock=input(f"{Color.CIAN}Nuevo stock: {Color.FIN}").strip()
    respuesta=actualizarVideojuego(id_juego,precio,stock,conexionBD)
    if respuesta:
        input(f"...{Color.VERDE}¡Accion Realizada con Exito! {Emoji.CHECK}...{Color.FIN}")
    else:
        input(f"...{Color.ROJO}¡No fue posible realizar esta Accion intentalo nuevamente! {Emoji.ERROR}...{Color.FIN}")

def borrarVideojuego(conexionBD):
    print(f"\t\t{Color.MORADO}....:::: ELIMINAR VIDEOJUEGO ::::...{Color.FIN}\n")
    mostrarVideojuegos(conexionBD)
    id_juego=input(f"{Color.CIAN}Ingresa el codigo del videojuego a eliminar: {Color.FIN}").strip()
    respuesta=eliminarVideojuego(id_juego,conexionBD)
    if respuesta:
        input(f"...{Color.VERDE}¡Accion Realizada con Exito! {Emoji.CHECK}...{Color.FIN}")
    else:
        input(f"...{Color.ROJO}¡No fue posible realizar esta Accion intentalo nuevamente! {Emoji.ERROR}...{Color.FIN}")
