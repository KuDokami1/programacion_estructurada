def registrarUsuario(nombre,usuario,contraseña,rol,conexionBD):
    try:
        if conexionBD!=None:
            cursor=conexionBD.cursor()
            cursor.execute("insert into usuarios (nombre,usuario,contraseña,rol) values (%s,%s,%s,%s)",(nombre,usuario,contraseña,rol))
            conexionBD.commit()
            return True
        else:
            return False
    except Exception as e:
        print("DEBUG ERROR AL REGISTRAR:",e)
        return False

def validarUsuario(usuario,contraseña,conexionBD):
    try:
        if conexionBD!=None:
            cursor=conexionBD.cursor()
            print("DEBUG usuario escrito:",repr(usuario))
            print("DEBUG contraseña escrita:",repr(contraseña))
            cursor.execute("select id,nombre,usuario,contraseña,rol from usuarios where usuario=%s and contraseña=%s",(usuario,contraseña))
            resultado=cursor.fetchone()
            print("DEBUG resultado de la consulta:",resultado)
            return resultado
        else:
            return None
    except Exception as e:
        print("DEBUG ERROR REAL AL VALIDAR:",e)
        return None


import os
import hashlib
import binascii


class contraseña:
    """Clase para manejo de contraseñas: generar hash seguro y verificar.

    Métodos:
    - generar_hash(password): devuelve un hash seguro en formato salt$hash
    - verificar(password, stored): verifica si password corresponde al hash almacenado
    """

    def __init__(self, iterations=100000, salt_size=16, hash_name='sha256'):
        self.iterations = iterations
        self.salt_size = salt_size
        self.hash_name = hash_name

    def generar_hash(self, password):
        if password is None:
            raise ValueError('password no puede ser None')
        salt = os.urandom(self.salt_size)
        dk = hashlib.pbkdf2_hmac(self.hash_name, password.encode('utf-8'), salt, self.iterations)
        return "{}${}${}".format(self.hash_name, binascii.hexlify(salt).decode('ascii'), binascii.hexlify(dk).decode('ascii'))

    def verificar(self, password, stored):
        if password is None or stored is None:
            return False
        try:
            parts = stored.split('$')
            if len(parts) != 3:
                return False
            hash_name, salt_hex, dk_hex = parts
            salt = binascii.unhexlify(salt_hex)
            dk_stored = binascii.unhexlify(dk_hex)
            dk_check = hashlib.pbkdf2_hmac(hash_name, password.encode('utf-8'), salt, self.iterations)
            return hashlib.compare_digest(dk_check, dk_stored)
        except Exception:
            return False
