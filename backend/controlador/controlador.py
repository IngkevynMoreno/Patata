#gestion peticiones https

import os
import sys

from flask import Flask, request, send_from_directory

# permite importar la carpeta "modelo" (backend/modelo)
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from modelo import model

app= Flask (__name__)

@app.route("/")
def inicio():
    return send_from_directory("../../front", "index.html")

@app.route("/formulario", methods=["GET", "POST"])
def formulario():
    datos = request.values          # junta los datos de GET (args) y de POST (form)
    nombre   = datos.get("nombre")
    correo   = datos.get("correo")
    password = datos.get("password")
    sexo     = datos.get("sexo")
    telefono = datos.get("telefono")

    id_usuario = model.insertar_usuario(nombre, correo, sexo, telefono)
    return f"Usuario guardado con id {id_usuario}: {nombre}, {correo}, {sexo}, {telefono}"

@app.route("/usuarios")
def usuarios():
    return model.obtener_usuarios()   # Flask lo devuelve como JSON

if __name__ == "__main__":
    app.run(debug=True)
