from utils.colores import Color, Emoji

from funciones.videojuegos_funciones import (
    agregarVideojuego,
    mostrarVideojuegos,
    editarVideojuego,
    borrarVideojuego
)

from funciones.pedidos_funciones import (
    realizarPedido,
    mostrarPedidos
)

from utils.Reportes import (
    generar_txt,
    generar_pdf,
    generar_xls
)

from crud.pedidos_crud import consultarPedidos


def menuAdministrador(usuarioActivo, conexionBD):

    opc = ""

    while opc != "6":

        print("\033c")

        print(
            f"\t\t{Color.MORADO}{Color.NEGRITA}"
            f"....:::: {Emoji.ESTRELLA} MENU "
            f"{usuarioActivo[4]} ({usuarioActivo[1]}) "
            f"{Emoji.ESTRELLA} ::::..."
            f"{Color.FIN}\n"
        )

        print(
            f"""
{Color.CIAN}
1.- Agregar Videojuego {Emoji.JOYSTICK}
2.- Mostrar Videojuegos {Emoji.LISTA}
3.- Editar Videojuego ✏️
4.- Eliminar Videojuego {Emoji.ERROR}
5.- GENERAR REPORTE 📄
6.- Cerrar Sesion {Emoji.SALIR}
{Color.FIN}
"""
        )

        opc = input(
            f"\t{Color.CIAN}Escribe una opción: {Color.FIN}"
        ).strip()

        match opc:

            case "1":
                print("\033c")
                agregarVideojuego(conexionBD)

            case "2":
                print("\033c")
                mostrarVideojuegos(conexionBD)

            case "3":
                print("\033c")
                editarVideojuego(conexionBD)

            case "4":
                print("\033c")
                borrarVideojuego(conexionBD)

            case "5":
                print("\033c")
                menuReportes(usuarioActivo, conexionBD)

            case "6":
                print("\033c")

            case _:
                input(
                    f"\n\t{Color.ROJO}"
                    f"❌ Opción inválida."
                    f"{Color.FIN}"
                )


def menuCliente(usuarioActivo, conexionBD):

    opc = ""

    while opc != "5":

        print("\033c")

        print(
            f"\t\t{Color.MORADO}{Color.NEGRITA}"
            f"....:::: {Emoji.USUARIO} MENU CLIENTE "
            f"({usuarioActivo[1]}) {Emoji.USUARIO} ::::..."
            f"{Color.FIN}\n"
        )

        print(
            f"""
{Color.CIAN}
1.- Ver Catalogo {Emoji.LISTA}
2.- Realizar Pedido {Emoji.CARRITO}
3.- Mis Pedidos {Emoji.LISTA}
4.- GENERAR REPORTE 📄
5.- Cerrar Sesion {Emoji.SALIR}
{Color.FIN}
"""
        )

        opc = input(
            f"\t{Color.CIAN}Escribe una opción: {Color.FIN}"
        ).strip()

        match opc:

            case "1":
                print("\033c")
                mostrarVideojuegos(conexionBD)

            case "2":
                print("\033c")
                realizarPedido(usuarioActivo, conexionBD)

            case "3":
                print("\033c")
                mostrarPedidos(usuarioActivo, conexionBD)

            case "4":
                print("\033c")
                menuReportes(usuarioActivo, conexionBD)

            case "5":
                print("\033c")

            case _:
                input(
                    f"\n\t{Color.ROJO}"
                    f"❌ Opción inválida."
                    f"{Color.FIN}"
                )


def menuReportes(usuarioActivo, conexionBD):

    # Obtener los pedidos reales del usuario
    pedidos = consultarPedidos(
        usuarioActivo[0],
        conexionBD
    )

    # Contador
    contadorPedidos = 0

    # Acumulador
    totalAcumulado = 0

    # Datos para los archivos
    titulo = f"REPORTE DE PEDIDOS - {usuarioActivo[1]}"

    encabezados = [
        "Codigo",
        "Videojuego",
        "Cantidad",
        "Total",
        "Fecha"
    ]

    filas = []

    for pedido in pedidos:

        filas.append([
            pedido[0],
            pedido[1],
            pedido[2],
            pedido[3],
            pedido[4]
        ])

        contadorPedidos += 1

        totalAcumulado += float(pedido[3])

    # Agregar resumen al reporte
    filas.append([])
    filas.append([
        "Cantidad de pedidos:",
        contadorPedidos
    ])

    filas.append([
        "Total acumulado gastado:",
        f"${totalAcumulado:.2f}"
    ])

    opc = ""

    while opc != "4":

        print("\033c")

        print(
            f"""
{Color.MORADO}{Color.NEGRITA}
================================
       GENERAR REPORTES
================================
{Color.FIN}

{Color.CIAN}
1.- Generar TXT
2.- Generar PDF
3.- Generar XLSX
4.- Regresar
{Color.FIN}
"""
        )

        print(
            f"{Color.VERDE}"
            f"Pedidos encontrados: {contadorPedidos}\n"
            f"Total acumulado: ${totalAcumulado:.2f}"
            f"{Color.FIN}"
        )

        opc = input(
            f"{Color.CIAN}Selecciona una opción: {Color.FIN}"
        ).strip()

        try:

            match opc:

                case "1":

                    ruta = generar_txt(
                        titulo,
                        encabezados,
                        filas,
                        f"pedidos_{usuarioActivo[2]}"
                    )

                    input(
                        f"\n{Color.VERDE}"
                        f"✅ TXT generado correctamente.\n"
                        f"Archivo: {ruta}\n"
                        f"Presiona ENTER para continuar..."
                        f"{Color.FIN}"
                    )

                case "2":

                    ruta = generar_pdf(
                        titulo,
                        encabezados,
                        filas,
                        f"pedidos_{usuarioActivo[2]}"
                    )

                    input(
                        f"\n{Color.VERDE}"
                        f"✅ PDF generado correctamente.\n"
                        f"Archivo: {ruta}\n"
                        f"Presiona ENTER para continuar..."
                        f"{Color.FIN}"
                    )

                case "3":

                    ruta = generar_xls(
                        titulo,
                        encabezados,
                        filas,
                        f"pedidos_{usuarioActivo[2]}"
                    )

                    input(
                        f"\n{Color.VERDE}"
                        f"✅ XLSX generado correctamente.\n"
                        f"Archivo: {ruta}\n"
                        f"Presiona ENTER para continuar..."
                        f"{Color.FIN}"
                    )

                case "4":
                    pass

                case _:

                    input(
                        f"\n{Color.ROJO}"
                        f"❌ Opción inválida."
                        f"{Color.FIN}"
                    )

        except Exception as error:

            input(
                f"\n{Color.ROJO}"
                f"❌ Error al generar el reporte:\n"
                f"{error}\n"
                f"{Color.FIN}"
                f"Presiona ENTER para continuar..."
            )