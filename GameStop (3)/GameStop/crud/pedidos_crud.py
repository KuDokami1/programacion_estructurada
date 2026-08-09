from datetime import datetime

def insertarPedido(id_usuario,id_juego,cantidad,total,conexionBD):
    try:
        if conexionBD!=None:
            cursor=conexionBD.cursor()
            cursor.execute("insert into pedidos (id_usuario,id_videojuego,cantidad,total,fecha) values (%s,%s,%s,%s,%s)",(id_usuario,id_juego,cantidad,total,datetime.now()))
            conexionBD.commit()
            cursor.execute("update videojuegos set stock=stock-%s where id=%s",(cantidad,id_juego))
            conexionBD.commit()
            return True
        else:
            return False
    except Exception as e:
        print("DEBUG ERROR AL INSERTAR PEDIDO:",e)
        return False

def consultarPedidos(id_usuario,conexionBD):
    try:
        if conexionBD!=None:
            cursor=conexionBD.cursor()
            cursor.execute("select p.id, v.nombre, p.cantidad, p.total, p.fecha from pedidos p inner join videojuegos v on p.id_videojuego=v.id where p.id_usuario=%s",(id_usuario,))
            return cursor.fetchall()
        else:
            return []
    except Exception as e:
        print("DEBUG ERROR AL CONSULTAR PEDIDOS:",e)
        return []
