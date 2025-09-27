def registrar_empleado():
   
    print("\n" + "="*50)
    print("REGISTRO DE NUEVO EMPLEADO")
    print("="*50)
    
    nombre = input("Ingrese el nombre del empleado: ").strip()
    while not nombre:
        nombre = input("El nombre no puede estar vacío. Ingrese el nombre: ").strip()
    
    indicadores = ("Calidad", "Puntualidad", "Colaboración", "Eficiencia")
    
    print(f"\nIngrese las calificaciones semanales para {nombre}")
    print("Escala de calificación: 1-10 (donde 10 es excelente)")
    print("-" * 50)
    
    calificaciones_semanales = {}
    
    num_semanas = 4
    for semana in range(1, num_semanas + 1):
        print(f"\n--- SEMANA {semana} ---")
        calificaciones_semana = []
        
        for indicador in indicadores:
            while True:
                try:
                    calificacion = float(input(f"{indicador}: "))
                    if 1 <= calificacion <= 10:
                        calificaciones_semana.append(calificacion)
                        break
                    else:
                        print("La calificación debe estar entre 1 y 10.")
                except ValueError:
                    print("Por favor, ingrese un número válido.")
        
        calificaciones_semanales[f"Semana_{semana}"] = calificaciones_semana
    

    empleado = {
        "nombre": nombre,
        "indicadores": indicadores,
        "calificaciones": calificaciones_semanales,
        "promedio": 0,  
        "estado": ""    
    }
    
    return empleado

def calcular_promedio_empleado(empleado):
   
    total_calificaciones = []
    
    
    for semana, calificaciones in empleado["calificaciones"].items():
        total_calificaciones.extend(calificaciones)
    
    if total_calificaciones:
        promedio = sum(total_calificaciones) / len(total_calificaciones)
        return round(promedio, 2)
    return 0

def clasificar_desempeno(promedio):
    
    if promedio >= 8.5:
        return "Sobresaliente"
    elif promedio >= 5:
        return "Aceptable"
    else:
        return "Bajo"

def generar_reporte(equipo_proyecto):
    
    print("\n" + "="*80)
    print("REPORTE FINAL DE DESEMPEÑO DEL EQUIPO")
    print("="*80)
    
    print(f"{'EMPLEADO':<25} {'PROMEDIO':<12} {'ESTADO':<15}")
    print("-" * 80)
    
    sobresalientes = 0
    aceptables = 0
    bajos = 0
    
    for empleado in equipo_proyecto:
        nombre = empleado["nombre"]
        promedio = empleado["promedio"]
        estado = empleado["estado"]
        
        print(f"{nombre:<25} {promedio:<12} {estado:<15}")
        
        if estado == "Sobresaliente":
            sobresalientes += 1
        elif estado == "Aceptable":
            aceptables += 1
        else:
            bajos += 1
    
    print("-" * 80)
    print("\nESTADÍSTICAS DEL EQUIPO:")
    print(f"• Total de empleados: {len(equipo_proyecto)}")
    print(f"• Desempeño Sobresaliente: {sobresalientes}")
    print(f"• Desempeño Aceptable: {aceptables}")
    print(f"• Desempeño Bajo: {bajos}")
    
    if equipo_proyecto:
        promedio_equipo = sum(emp["promedio"] for emp in equipo_proyecto) / len(equipo_proyecto)
        print(f"• Promedio general del equipo: {round(promedio_equipo, 2)}")
    
    print("\nRECOMENDACIONES:")
    if sobresalientes > 0:
        print("✓ Reconocer y premiar a los empleados con desempeño sobresaliente")
    if bajos > 0:
        print("⚠ Implementar planes de mejora para empleados con bajo desempeño")
    if aceptables == len(equipo_proyecto):
        print("• El equipo mantiene un desempeño estable, considerar estrategias de motivación")

def mostrar_detalle_empleado(empleado):
   
    print(f"\n--- DETALLE DE {empleado['nombre'].upper()} ---")
    
    for semana, calificaciones in empleado["calificaciones"].items():
        print(f"\n{semana.replace('_', ' ')}:")
        for i, indicador in enumerate(empleado["indicadores"]):
            print(f"  {indicador}: {calificaciones[i]}")
        
        promedio_semanal = sum(calificaciones) / len(calificaciones)
        print(f"  Promedio semanal: {round(promedio_semanal, 2)}")

def main():
    print("*" * 80)
    print("SISTEMA DE GESTIÓN DE DESEMPEÑO DE EMPLEADOS")
    print("EMPRESA DE TECNOLOGÍA - ANÁLISIS POR PROYECTOS")
    print("*" * 80)
    

    equipo_proyecto = []
    
    while True:
        try:
            num_empleados = int(input("\n¿Cuántos empleados desea registrar? (mínimo 3): "))
            if num_empleados >= 3:
                break
            else:
                print("Debe registrar al menos 3 empleados.")
        except ValueError:
            print("Por favor, ingrese un número válido.")
    
    for i in range(num_empleados):
        print(f"\n--- EMPLEADO {i + 1} DE {num_empleados} ---")
        empleado = registrar_empleado()
        
        promedio = calcular_promedio_empleado(empleado)
        empleado["promedio"] = promedio
        
        estado = clasificar_desempeno(promedio)
        empleado["estado"] = estado
        
        equipo_proyecto.append(empleado)
        
        print(f"\n {empleado['nombre']} registrado exitosamente")
        print(f"  Promedio: {promedio} - Estado: {estado}")
    
    while True:
        print("\n" + "="*50)
        print("OPCIONES DEL SISTEMA")
        print("="*50)
        print("1. Ver reporte general del equipo")
        print("2. Ver detalle de un empleado")
        print("3. Salir")
        
        try:
            opcion = int(input("\nSeleccione una opción: "))
            
            if opcion == 1:
                generar_reporte(equipo_proyecto)
            
            elif opcion == 2:
                print("\nEmpleados disponibles:")
                for i, emp in enumerate(equipo_proyecto, 1):
                    print(f"{i}. {emp['nombre']}")
                
                try:
                    seleccion = int(input("Seleccione el número del empleado: ")) - 1
                    if 0 <= seleccion < len(equipo_proyecto):
                        mostrar_detalle_empleado(equipo_proyecto[seleccion])
                    else:
                        print("Selección inválida.")
                except ValueError:
                    print("Por favor, ingrese un número válido.")
            
            elif opcion == 3:
                print("\n¡Gracias por usar el Sistema de Gestión de Desempeño!")
                print("Programa finalizado.")
                break
            
            else:
                print("Opción inválida. Por favor, seleccione 1, 2 o 3.")
        
        except ValueError:
            print("Por favor, ingrese un número válido.")

if __name__ == "__main__":
    main()