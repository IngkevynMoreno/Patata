# acceso a la base de datos (MySQL)

import uuid

from conexion import conectar   # los datos de conexion viven en backend/conexion.py


def insertar_usuario(nombre, correo, sexo, telefono):
    """Guarda un usuario en la tabla usuarios y devuelve su id."""
    id_usuario = uuid.uuid4().hex[:10]  # id_usuarios es VARCHAR(10) y no es autoincremental
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        # Los %s evitan inyeccion SQL: nunca metas los valores con f-strings
        cursor.execute(
            "INSERT INTO usuarios (id_usuarios, nombre, correo, sexo, telefono) "
            "VALUES (%s, %s, %s, %s, %s)",
            (id_usuario, nombre, correo, sexo, telefono),
        )
        conexion.commit()  # sin commit no se guarda nada
        return id_usuario
    finally:
        conexion.close()


def obtener_usuarios():
    conexion = conectar()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM usuarios")
        return cursor.fetchall()
    finally:
        conexion.close()
