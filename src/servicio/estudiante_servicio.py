from modelo.estudiante import Estudiante
from basedato.conexion import db

class EstudianteServicio:
    @staticmethod  # Permite utilizar el método, sin crear objetos.
    def crear_tabla():
        db.connect()
        db.create_tables([Estudiante], safe=True)  # Asegura que la tabla solo se cree si no existe.
        db.close()

    @staticmethod
    def crear(nombre, apellido, fecha_de_nacimiento, dni):
        estudiante = Estudiante.create(nombre=nombre, apellido=apellido, fecha_de_nacimiento=fecha_de_nacimiento, dni=dni)
        return estudiante

    @staticmethod
    def listar():
        return list(Estudiante.select())
    
