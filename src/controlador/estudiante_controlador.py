from servicio.estudiante_servicio import EstudianteServicio

class EstudianteControlador:
    def crear(nombre, apellido, fecha_de_nacimiento, dni):
        return EstudianteServicio.crear(nombre, apellido, fecha_de_nacimiento, dni)

    def listar():
        return EstudianteServicio.listar()