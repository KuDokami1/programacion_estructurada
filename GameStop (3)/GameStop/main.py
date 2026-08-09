from config.conexion import conectar
from utils.colores import Color, Emoji
from funciones.usuarios_funciones import registrarUsuarios, iniciarSesion
from menus.menus import menuAdministrador, menuCliente

#Crear o establecer la conexion con la BD
conexionBD=conectar()
opc=""
while opc!="3":
    print("\033c")
    print(f"\t\t{Color.MORADO}{Color.NEGRITA}....:::: {Emoji.JOYSTICK} G A M E S T O P {Emoji.JOYSTICK} ::::...{Color.FIN}\n")
    opc=input(f"\n\t{Color.CIAN}1.- Iniciar Sesion {Emoji.CANDADO}\n\t2.- Registrarse {Emoji.USUARIO}\n\t3.- Salir {Emoji.SALIR}\n\t\tEscribe una opción: {Color.FIN}").strip()
    match opc:
        case "1":
            print("\033c")
            usuarioActivo=iniciarSesion(conexionBD)
            if usuarioActivo!=None:
                if usuarioActivo[4]=="CLIENTE":
                    menuCliente(usuarioActivo,conexionBD)
                else:
                    menuAdministrador(usuarioActivo,conexionBD)
        case "2":
            print("\033c")
            registrarUsuarios(conexionBD)
        case "3":
            print("\033c")
            input(f"....:::: {Color.VERDE}GRACIAS POR UTILIZAR NUESTRO SISTEMA {Emoji.ESTRELLA}, \n  vuelve pronto ::::...{Color.FIN}")
        case _:
            input(f"\n\t{Color.ROJO}.... ¡Opcion invalidad, vuelve a intentarlo! {Emoji.ERROR}....{Color.FIN} ")
