from controlador.estudiante_controlador import EstudianteControlador
from servicio.estudiante_servicio import EstudianteServicio

def mostrar_estudiantes():
    estudiantes = EstudianteControlador.listar()
    print("\nID | nombre | apellido | fecha de nacimiento | dni ")
    print("---------------------------------------")
    for estudiante in estudiantes:
        print(f"{estudiante.id} {estudiante.nombre} | {estudiante.apellido} | {estudiante.fecha_de_nacimiento} | {estudiante.dni}")
    print()

def agregar_estudiante():
    nombre = input("nombre: ")
    apellido = input("apellido: ")
    fecha_de_nacimiento = input("fecha de nacimiento: ")
    dni = input("dni: ")

    if not apellido or not nombre:
        ("dato inválido")
    else:
        EstudianteControlador.crear(nombre, apellido, fecha_de_nacimiento, dni)
        print("estudiante agregado")

def main():
    while True:
        print("=== Sistema de estudiantes ===")
        print("1. Listar estudiantes")
        print("2. Agregar estudiante")
        print("3. Salir")
        opcion = input("opción: ")

        if opcion == "1":
            mostrar_estudiantes()
        elif opcion == "2":
            agregar_estudiante()
        elif opcion == "3":
            print("¡Chau!")
            break
        else:
            print("opcion invalida")

if __name__ == "__main__":
    EstudianteServicio.crear_tabla()
    main()
