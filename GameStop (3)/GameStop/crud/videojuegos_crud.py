def insertarVideojuego(nombre,categoria,plataforma,precio,stock,conexionBD):
    try:
        if conexionBD!=None:
            cursor=conexionBD.cursor()
            cursor.execute("insert into videojuegos (nombre,categoria,plataforma,precio,stock) values (%s,%s,%s,%s,%s)",(nombre,categoria,plataforma,precio,stock))
            conexionBD.commit()
            return True
        else:
            return False
    except Exception as e:
        print("DEBUG ERROR AL INSERTAR VIDEOJUEGO:",e)
        return False

def consultarVideojuegos(conexionBD):
    try:
        if conexionBD!=None:
            cursor=conexionBD.cursor()
            cursor.execute("select id,nombre,categoria,plataforma,precio,stock from videojuegos")
            return cursor.fetchall()
        else:
            return []
    except Exception as e:
        print("DEBUG ERROR AL CONSULTAR VIDEOJUEGOS:",e)
        return []

def buscarVideojuego(id_juego,conexionBD):
    try:
        if conexionBD!=None:
            cursor=conexionBD.cursor()
            cursor.execute("select id,nombre,categoria,plataforma,precio,stock from videojuegos where id=%s",(id_juego,))
            return cursor.fetchone()
        else:
            return None
    except Exception as e:
        print("DEBUG ERROR AL BUSCAR VIDEOJUEGO:",e)
        return None

def actualizarVideojuego(id_juego,precio,stock,conexionBD):
    try:
        if conexionBD!=None:
            cursor=conexionBD.cursor()
            cursor.execute("update videojuegos set precio=%s, stock=%s where id=%s",(precio,stock,id_juego))
            conexionBD.commit()
            return True
        else:
            return False
    except Exception as e:
        print("DEBUG ERROR AL ACTUALIZAR VIDEOJUEGO:",e)
        return False

def eliminarVideojuego(id_juego,conexionBD):
    try:
        if conexionBD!=None:
            cursor=conexionBD.cursor()
            cursor.execute("delete from videojuegos where id=%s",(id_juego,))
            conexionBD.commit()
            return True
        else:
            return False
    except Exception as e:
        print("DEBUG ERROR AL ELIMINAR VIDEOJUEGO:",e)
        return False
