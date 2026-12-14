import os
import sys
import uuid

from flask import Flask, request, send_from_directory

# primero se añade la carpeta backend a la ruta de busqueda...
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
# ...y despues ya se puede importar lo que hay dentro
from conexion import conectar
# from modelo import model

app = Flask(__name__)

# ---------- funciones de base de datos (ANTES de app.run) ----------





def select():
    query = "select 1 "
    conexion = conectar()          # 1. abrir conexión (sin argumentos)
    try:
        cursor = conexion.cursor() # 2. crear cursor
        cursor.execute(query)      # 3. ejecutar la query
        resultado = cursor.fetchall()  # 4. leer las filas
        print(resultado)
        return resultado
    finally:
        conexion.close()  
    

       # cerrar siempre


def insert(id_usuarios, nombre, edad, sexo, correo, cargo, telefono):
    query = ("INSERT INTO usuarios (id_usuarios, nombre, edad, sexo, correo, cargo, telefono) "
             "VALUES (%s, %s, %s, %s, %s, %s, %s)")
    valores = (id_usuarios, nombre, edad, sexo, correo, cargo, telefono)
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(query, valores)
        conexion.commit()          # <- imprescindible
        return cursor.rowcount
    finally:
        conexion.close()


def insertar_usuario(respuestas):
    """
    respuestas = {"nombre": "pablo", "edad": "21", "idolo": "Messi", ...}
    Guarda cada valor en su tabla catalogo y luego la fila de usuarios con los ids.
    Todo va en una sola transaccion: si algo falla no queda nada a medias.
    Devuelve el id_usuarios creado.
    """


    datos = request.form
    nombre   = datos.get("nombre")
    edad     = datos.get("edad")
    sexo     = datos.get("sexo")
    correo   = datos.get("correo")
    cargo    = datos.get("cargo")
    telefono = datos.get("telefono")

    conexion = conectar()
    try:
        cursor = conexion.cursor()

        ids = {}
        for campo, valor in respuestas.items():
            if campo not in CATALOGOS:
                raise ValueError(f"Campo no permitido: {campo}")
            if valor in VALORES_VACIOS:
                continue
            ids[f"id_{campo}"] = obtener_o_crear_id(cursor, campo, valor)

        columnas = ", ".join(ids)
        marcadores = ", ".join(["%s"] * len(ids))
        cursor.execute(
            f"INSERT INTO usuarios ({columnas}) VALUES ({marcadores})",
            tuple(ids.values()),
        )
        conexion.commit()  # sin commit no se guarda nada
        return cursor.lastrowid
    except Exception:
        conexion.rollback()
        raise
    finally:
        conexion.close()




def delete(id_usuarios):
    query = "DELETE FROM usuarios WHERE id_usuarios = %s"
    valores = (id_usuarios,)  # tupla de un elemento: la coma es obligatoria
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(query, valores)
        conexion.commit()          # <- imprescindible
        return cursor.rowcount
    finally:
        conexion.close()


# ---------- rutas ----------

@app.route("/")
def inicio():
    return send_from_directory(os.path.join(os.path.dirname(__file__), "..", "..", "front"), "index.html")


@app.route("/formulario", methods=["POST"])
def formulario():
    datos = request.form  # SOLO aqui dentro: request existe cuando llega el envio del formulario
    # cada clave es el atributo name="..." del input en el HTML
    nombre   = datos.get("nombre")
    edad     = datos.get("edad")
    sexo     = datos.get("sexo")
    correo   = datos.get("correo")
    telefono = datos.get("telefono")
    idolo =  datos.get("idolo")
    etnia = datos.get ("etnia")
    social = datos.get("condicionsocial")
    nacionalidad = datos.get("nacionalidad")
    religion = datos.get("religion")
    

    
  #  insert(id_usuarios, nombre, edad, sexo, correo, cargo, telefono)
    
    return f"Usuario guardado con id : {nombre}, {edad}, {sexo}, {correo}, {telefono},{idolo},{etnia},{social},{nacionalidad},{religion}", print(datos)



@app.route("/usuarios")
def usuarios():
    return model.obtener_usuarios()


# app.run va SIEMPRE al final: se queda bloqueado mientras el servidor esta encendido
if __name__ == "__main__":
    app.run(debug=True)

