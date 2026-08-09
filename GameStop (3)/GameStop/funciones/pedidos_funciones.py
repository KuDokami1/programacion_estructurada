from utils.colores import Color, Emoji
from crud.pedidos_crud import insertarPedido, consultarPedidos
from crud.videojuegos_crud import buscarVideojuego
from funciones.videojuegos_funciones import mostrarVideojuegos

def realizarPedido(usuarioActivo,conexionBD):
    print(f"\t\t{Color.MORADO}....:::: {Emoji.CARRITO} REALIZAR PEDIDO {Emoji.CARRITO} ::::...{Color.FIN}\n")
    mostrarVideojuegos(conexionBD)
    id_juego=input(f"{Color.CIAN}Ingresa el codigo del videojuego que deseas pedir: {Color.FIN}").strip()
    juego=buscarVideojuego(id_juego,conexionBD)
    if juego!=None:
        cantidad=int(input(f"{Color.CIAN}Ingresa la cantidad: {Color.FIN}").strip())
        if cantidad<=juego[5]:
            total=float(juego[4])*cantidad
            respuesta=insertarPedido(usuarioActivo[0],id_juego,cantidad,total,conexionBD)
            if respuesta:
                input(f"...{Color.VERDE}¡Pedido Realizado con Exito! {Emoji.CHECK} Total a pagar: {Emoji.DINERO}${total}...{Color.FIN}")
            else:
                input(f"...{Color.ROJO}¡No fue posible realizar esta Accion intentalo nuevamente! {Emoji.ERROR}...{Color.FIN}")
        else:
            input(f"...{Color.ROJO}¡No hay suficiente stock disponible! {Emoji.ERROR}...{Color.FIN}")
    else:
        input(f"...{Color.ROJO}¡Ese videojuego no existe! {Emoji.ERROR}...{Color.FIN}")

def mostrarPedidos(usuarioActivo,conexionBD):
    print(
        f"\t\t{Color.MORADO}....:::: {Emoji.LISTA} MIS PEDIDOS "
        f"{Emoji.LISTA} ::::...{Color.FIN}\n"
    )

    pedidos = consultarPedidos(usuarioActivo[0], conexionBD)

    contadorPedidos = 0
    acumuladorTotal = 0

    if len(pedidos) > 0:

        print(
            f"{Color.AMARILLO}"
            f"\tCódigo\t\tVideojuego\t\tCantidad\t\tTotal\t\tFecha"
            f"{Color.FIN}"
        )

        for i in pedidos:

            print(
                f"\t{i[0]}\t\t{i[1]}\t\t{i[2]}"
                f"\t\t{Emoji.DINERO}${i[3]}\t\t{i[4]}"
            )

            contadorPedidos += 1
            acumuladorTotal += float(i[3])

        print(f"\n{Color.CIAN}Cantidad de pedidos: {contadorPedidos}{Color.FIN}")
        print(
            f"{Color.VERDE}Total de pedidos: "
            f"${acumuladorTotal:.2f}{Color.FIN}"
        )

    else:

        print(
            f"...{Color.ROJO}"
            f"¡No hay pedidos que mostrar por el momento! "
            f"{Emoji.ERROR}..."
            f"{Color.FIN}"
        )

    input(
        f"...{Color.CIAN}"
        f"¡Oprima cualquier tecla para continuar!..."
        f"{Color.FIN}"
    )