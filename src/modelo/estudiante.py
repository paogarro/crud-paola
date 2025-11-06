from peewee import *
from basedato.conexion import db

class Estudiante(Model):
    nombre = CharField()
    apellido = CharField()
    fecha_de_nacimiento = CharField()
    dni = IntegerField()

    class Meta:
        database = db  # Indica la base de datos donde se guardará esta tabla
        table_name = "estudiantes"  # Nombre de la tabla en la base de datos