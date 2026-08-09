import mysql.connector
from utils.colores import Color, Emoji

def conectar():
    try:
        conexion=mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="",
            database="bd_gamestop"
        )
        return conexion
    except Exception as e:
        print("\033c")
        print(f"DEBUG ERROR DE CONEXION: {e}")
        input(f"...{Color.ROJO}¡Por el momento no es posible establecer una comunicacion entre el sistema o aplicacion y la base de datos por intentelo mas tarde! {Emoji.ERROR}...{Color.FIN}")
        return None
