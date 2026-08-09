import re



PATRON_USUARIO = r'^[A-Za-z0-9_]{4,20}$'


def validarFormatoUsuario(usuario):
    try:
        return re.fullmatch(PATRON_USUARIO, usuario) is not None
    except Exception:
        return False



PATRON_NOMBRE = r'^[A-Za-zÁÉÍÓÚáéíóúÑñ ]+$'


def validar_nombre(nombre):
    try:
        return re.fullmatch(PATRON_NOMBRE, nombre) is not None
    except Exception:
        return False



PATRON_CONTRASENA = r'^(?=.*[A-Za-z])(?=.*[0-9]).{6,}$'


def validar_contrasena(contrasena):
    try:
        return re.fullmatch(PATRON_CONTRASENA, contrasena) is not None
    except Exception:
        return False



def validar_usuario(usuario):
    return validarFormatoUsuario(usuario)