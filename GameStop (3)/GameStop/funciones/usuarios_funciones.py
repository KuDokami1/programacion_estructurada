from utils.colores import Color, Emoji
from crud.usuarios_crud import registrarUsuario, validarUsuario

from utils.validaciones import (
    validar_nombre,
    validarFormatoUsuario,
    validar_contrasena
)


def registrarUsuarios(conexionBD):

    print(
        f"\t\t{Color.MORADO}"
        f"....:::: {Emoji.USUARIO} REGISTRO DE USUARIO "
        f"{Emoji.USUARIO} ::::..."
        f"{Color.FIN}\n"
    )

    # ==========================================
    # VALIDAR NOMBRE
    # ==========================================

    while True:

        nombre = input(
            f"{Color.CIAN}Ingresa tu nombre completo: {Color.FIN}"
        ).strip().upper()

        if validar_nombre(nombre):
            break

        print(
            f"{Color.ROJO}"
            "❌ El nombre solo puede contener letras y espacios."
            f"{Color.FIN}"
        )

    # ==========================================
    # VALIDAR USUARIO CON REGEX
    # ==========================================

    while True:

        usuario = input(
            f"{Color.CIAN}Ingresa un nombre de usuario: {Color.FIN}"
        ).strip()

        if validarFormatoUsuario(usuario):
            break

        print(
            f"{Color.ROJO}"
            "❌ El usuario debe tener entre 4 y 20 caracteres "
            "y solo puede contener letras, números y _."
            f"{Color.FIN}"
        )

    # ==========================================
    # VALIDAR CONTRASEÑA
    # ==========================================

    while True:

        contrasena = input(
            f"{Color.CIAN}Ingresa una contraseña: {Color.FIN}"
        ).strip()

        if validar_contrasena(contrasena):
            break

        print(
            f"{Color.ROJO}"
            "❌ La contraseña debe tener mínimo 6 caracteres "
            "y contener al menos una letra y un número."
            f"{Color.FIN}"
        )

    # ==========================================
    # SELECCIONAR ROL
    # ==========================================

    rolOpc = input(
        f"\n\t{Color.CIAN}"
        "Selecciona tu rol:\n"
        "\t1.- Cliente\n"
        "\t2.- Empleado\n"
        "\t3.- Gerente\n"
        "\t4.- Dueño\n"
        "\t\tEscribe una opción: "
        f"{Color.FIN}"
    ).strip()

    match rolOpc:

        case "1":
            rol = "CLIENTE"

        case "2":
            rol = "EMPLEADO"

        case "3":
            rol = "GERENTE"

        case "4":
            rol = "DUEÑO"

        case _:
            rol = "CLIENTE"

    # ==========================================
    # REGISTRAR EN BASE DE DATOS
    # ==========================================

    respuesta = registrarUsuario(
        nombre,
        usuario,
        contrasena,
        rol,
        conexionBD
    )

    if respuesta:

        input(
            f"...{Color.VERDE}"
            f"¡Registro Exitoso, ahora puedes iniciar sesion! "
            f"{Emoji.CHECK}..."
            f"{Color.FIN}"
        )

    else:

        input(
            f"...{Color.ROJO}"
            f"¡No fue posible realizar el registro, el usuario ya existe "
            f"o intentalo nuevamente! "
            f"{Emoji.ERROR}..."
            f"{Color.FIN}"
        )


def iniciarSesion(conexionBD):

    print(
        f"\t\t{Color.MORADO}"
        f"....:::: {Emoji.CANDADO} INICIO DE SESION "
        f"{Emoji.CANDADO} ::::..."
        f"{Color.FIN}\n"
    )

    usuario = input(
        f"{Color.CIAN}Usuario: {Color.FIN}"
    ).strip()

    contrasena = input(
        f"{Color.CIAN}Contraseña: {Color.FIN}"
    ).strip()

    resultado = validarUsuario(
        usuario,
        contrasena,
        conexionBD
    )

    if resultado is not None:

        input(
            f"...{Color.VERDE}"
            f"¡Bienvenido {resultado[1]}! "
            f"{Emoji.CHECK}..."
            f"{Color.FIN}"
        )

        return resultado

    else:

        input(
            f"...{Color.ROJO}"
            f"¡Usuario o contraseña incorrectos! "
            f"{Emoji.ERROR}..."
            f"{Color.FIN}"
        )

        return None