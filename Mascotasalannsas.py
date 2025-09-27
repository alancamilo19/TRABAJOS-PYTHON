def adoptar_mascotas():
    
    print("¡Bienvenidos a mascotasalansa!")
    print("Vamos a ver que tal son tus gustos!\n")
    
    
    menu = """
    ___________________________________ 
    |      1. Perro                     |
    |      2. Gato                      |
    |      3. Conejo                    |
    |      4. Pajaro                    |
    |___________________________________|"""
    print(menu)
    
    
    while True:
        try:
            opcion = int(input("¿Qué número de especie quieres adoptar (1-4)? "))
            if opcion == 1:
                especie = "perro"
                break
            elif opcion == 2:
                especie = "gato"
                break
            elif opcion == 3:
                especie = "conejo"
                break
            elif opcion == 4:
                especie = "pajaro"
                break
            else:
                print("Por favor elige un número entre 1 y 4")
        except ValueError:
            print("Por favor ingresa un número válido")
    
    print(f" Has elegido: {especie.title()}")
    
   
    try:
        edad_minima = int(input("¿Edad mínima preferida (en años)? "))
        edad_maxima = int(input("¿Edad máxima preferida (en años)? "))
        if edad_minima > edad_maxima:
            edad_minima, edad_maxima = edad_maxima, edad_minima
    except ValueError:
        print("Edad inválida. Usando rango por defecto: 0-5 años")
        edad_minima, edad_maxima = 0, 5
    
    
    print("\nNiveles de energía: alta, media, baja")
    energia = input("¿Qué nivel de energía prefieres? ").lower().strip()
    if energia not in ["alta", "media", "baja"]:
        energia = "media"
        print("No existe ese nivel de energia, 'media' se volvió predeterminada.")
    
    
    tiene_ninos = input("¿Tienes niños en casa? (sí/no): ").lower().strip()
    tiene_ninos = tiene_ninos in ["sí", "si", "s"]
    
    
    return {
        "especie": especie,
        "edad_min": edad_minima,
        "edad_max": edad_maxima,
        "energia": energia,
        "tiene_ninos": tiene_ninos
    }

def filtrar_mascotas(mascotas, preferencias):
   
    mascotas_compatibles = [] 
    
    
    for mascota in mascotas:
        puntuacion = 0
        es_compatible = True
        
        
        if mascota["especie"].lower() == preferencias["especie"]:
            puntuacion += 4
        else:
            es_compatible = False
        
        
        if preferencias["edad_min"] <= mascota["edad"] <= preferencias["edad_max"]:
            puntuacion += 3
        else:
            puntuacion += 1  
        
        
        if mascota["energia"].lower() == preferencias["energia"]:
            puntuacion += 2
        else:
            puntuacion += 1
        
        
        if preferencias["tiene_ninos"]:
            if mascota["compatible_ninos"]:  
                puntuacion += 3
            else:
                es_compatible = False
        else:
            puntuacion += 1  
        
        if es_compatible:
            mascotas_compatibles.append((mascota, puntuacion))
    
    
    mascotas_compatibles.sort(key=lambda x: x[1], reverse=True)
    return [mascota for mascota, _ in mascotas_compatibles]

def mostrar_mascota(mascota):
    
    print("\n" + "="*50)
    print(f" MASCOTA DISPONIBLE ")
    print("="*50)
    print(f"Nombre: {mascota['nombre']}")
    print(f"Especie: {mascota['especie'].title()}")
    print(f"Edad: {mascota['edad']} año{'s' if mascota['edad'] != 1 else ''}")
    print(f"Nivel de energía: {mascota['energia'].title()}")
    print(f"Compatible con niños: {' Sí' if mascota['compatible_ninos'] else ' No'}") 
    if 'descripcion' in mascota:
        print(f"Descripción: {mascota['descripcion']}")
    print("="*50)            

def proceso_adopcion(mascotas_compatibles):
    
    if not mascotas_compatibles:
        print("\n Lo siento, no encontramos mascotas que coincidan exactamente con tus preferencias.")
        print("Te sugerimos ampliar tu búsqueda o venir directamente a la tienda.")
        return False
    
    print(f"\n ¡Encontramos {len(mascotas_compatibles)} mascota{'s' if len(mascotas_compatibles) > 1 else ''} compatible{'s' if len(mascotas_compatibles) > 1 else ''}!")
    
    for i, mascota in enumerate(mascotas_compatibles):
        mostrar_mascota(mascota)
        
        while True:
            print(f"\n¿Qué deseas hacer con {mascota['nombre']}?")
            print("1. Adoptar esta mascota ")
            print("2. Ver la siguiente opción ")
            if i == len(mascotas_compatibles) - 1:
                print("3. No adoptar ninguna mascota ")
            
            opcion = input("Elige una opción (1-3): ").strip()
            
            if opcion == "1":
                print(f"\n ¡FELICIDADES! ")
                print(f"Has adoptado a {mascota['nombre']} exitosamente.")
                print(f"¡{mascota['nombre']} estará list@ en un momento! ")
                return True
            
            elif opcion == "2":
                if i < len(mascotas_compatibles) - 1:
                    print("Veamos la siguiente opción...")
                    break
                else:
                    print("No hay más opciones disponibles.")
                    return False
            
            elif opcion == "3" and i == len(mascotas_compatibles) - 1:
                print("\n Entendemos que encontrar la mascota perfecta toma tiempo.")
                print("¡Vuelve cuando estés listo! Nuestras mascotas te estarán esperando.")
                return False
            
            else:
                print("Opción inválida. Por favor elige 1, 2 o 3.")
    
    return False

def main():
    
    
    mascotas = [
        {
            "nombre": "Sacha",
            "especie": "perro",
            "edad": 3,
            "energia": "alta",
            "compatible_ninos": True,  
            "descripcion": "Una golden retriever juguetóna y cariñosa, perfecta para familias activas."
        },
        {
            "nombre": "Rocky",
            "especie": "gato",
            "edad": 2,
            "energia": "media",
            "compatible_ninos": True,
            "descripcion": "Un gato siames tranquilo, ideal para lugares pequeños."
        },
        {
            "nombre": "Simon",
            "especie": "perro",
            "edad": 5,
            "energia": "baja",
            "compatible_ninos": True,
            "descripcion": "Un bulldog francés relajado que ama dormir y estar al lado de su dueño."
        },
        {
            "nombre": "Mimi",
            "especie": "conejo",
            "edad": 1,
            "energia": "alta",
            "compatible_ninos": False,
            "descripcion": "Conejo extremadamente activo le gusta correr, apto para espacios amplios."
        },
        {
            "nombre": "Naia",
            "especie": "perro",
            "edad": 4,
            "energia": "media",
            "compatible_ninos": True,
            "descripcion": "Una pitbull bastante tierna, le gusta dormir bastante y estar cerca a su dueño."
        },
        {
            "nombre": "Rex",
            "especie": "pajaro",
            "edad": 2,
            "energia": "media",
            "compatible_ninos": False,
            "descripcion": "Le gusta el aire libre, los espacios cerrados lo estresan, le gusta comer bastante."
        },
        {
            "nombre": "Teodoro",
            "especie": "conejo",
            "edad": 1,
            "energia": "alta",
            "compatible_ninos": True,
            "descripcion": "Este conejo satín es activo en las horas de la noche especialmente cuando sus dueños le ponen atención."
        },
        {
            "nombre": "Nala",
            "especie": "gato",
            "edad": 4,
            "energia": "baja",
            "compatible_ninos": False,
            "descripcion": "Una gata persa tranquila que prefiere ambientes silenciosos."
        },
        {
            "nombre": "Jachi",
            "especie": "perro",
            "edad": 2,
            "energia": "alta",
            "compatible_ninos": False,
            "descripcion": "Un pastor alemán energético que necesita entrenamiento especializado."
        },
        {
            "nombre": "Kiwi",
            "especie": "Pajaro",  
            "edad": 3,
            "energia": "media",
            "compatible_ninos": True,
            "descripcion": "Un loro colorido y hablador, muy inteligente y sociable."
        }
    ]    
    
    
    preferencias = adoptar_mascotas()  
    mascotas_compatibles = filtrar_mascotas(mascotas, preferencias) 
    proceso_adopcion(mascotas_compatibles)


if __name__ == "__main__":
    main()