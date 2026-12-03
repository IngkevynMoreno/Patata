# create database patata
# use patata
#select * from usuarios
# CREATE TABLE usuarios (nombre VARCHAR(20),edad INT,sexo VARCHAR(255),correo VARCHAR(10),cargo VARCHAR(10),id_usuarios VARCHAR(10) NOT NULL PRIMARY KEY,telefono VARCHAR(255),id_rol VARCHAR(10),FOREIGN KEY (id_rol) REFERENCES roles(id_rol));
# create table rol(id_rol varchar (10) primary key not null , nombre varchar(20))
# create table vocacion(id_vocacion varchar (10) primary key not null , nombre varchar(20))


describe  vocacion