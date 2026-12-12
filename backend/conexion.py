# parametros y funcion de conexion a MySQL

import mysql.connector

CONFIG_BD = {
    "host": "localhost",      # o la IP del servidor
    "port": 3306,
    "user": "root",           # tu usuario
    "password": "Comida2610",  # <- tu contraseña real
    "database": "patata",
}


def conectar():
    return mysql.connector.connect(**CONFIG_BD)
