afirmacion= True
def registrar_estudiantes():
    print("Registrar estudiantes")
    nombre_estudiante = input("Ingrese el nombre del estudiante: ")
    asignatura = (input("Ingrese la asignatura: "))
    calificacion = float(input("Ingrese la calificación: "))

    print(f"Se registró al estudiante {nombre_estudiante} de la asignatura {asignatura} con calificación {calificacion}.")
    estudiantes.append({"nombre": nombre_estudiante, "asignatura": asignatura, "calificacion": calificacion})
def mostrar_estudiantes():
    print("Mostrar estudiantes agregados")
    for estudiante in estudiantes:
     print(estudiante)

def promedio_de_notas():
    print("Cálculo del promedio de notas")

    if not estudiantes:
        print("No hay estudiantes registrados.")
        return

    total_calificaciones = sum(estudiante["calificacion"] for estudiante in estudiantes)
    promedio = total_calificaciones / len(estudiantes)
    print(f"El promedio de las calificaciones es: {promedio}")
def buscar_una_calificacion():
    print("¿Qué estudiante quiere buscar?")
    nombre_estudiante = input("Ingrese el nombre del estudiante: ")
    for estudiante in estudiantes:
        if estudiante["nombre"] == nombre_estudiante:
            print(f"Calificación de {nombre_estudiante}: {estudiante['calificacion']}")
            break
    else:
        print("Estudiante no encontrado.")

mensaje="""
__________________________________________
|                                         |
|                                         |
|          NOTAS DE ESTUDIANTES           |
|                                         |
|_________________________________________|
|                                         |
|  1 Registrar estudiantes                |
|  2 Mostrar estudiantes                   |
|  3 Calcular promedio de notas           |
|  4 Buscar una calificación              |
|  5 Salir                                |
|_________________________________________|

"""
estudiantes = []
while afirmacion:
    print(mensaje)
    opt= int(input("Seleccione una opción: "))
    if opt==1:
        registrar_estudiantes()
    elif opt==2:
        mostrar_estudiantes()
    elif opt==3:
        promedio_de_notas()
    elif opt==4:
        buscar_una_calificacion()
