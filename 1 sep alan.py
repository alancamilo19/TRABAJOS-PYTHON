afirmacion= True
def registrar_inventario():
    print("Registrar producto")

    nombre_producto = input("Ingrese el nombre del producto: ")
    cantidad = int(input("Ingrese la cantidad del producto: "))
    precio = float(input("Ingrese el precio del producto: "))

    print(f"se registro {nombre_producto} de cantidad {cantidad} y precio {precio}.")
    inventario.append({"nombre": nombre_producto, "cantidad": cantidad, "precio": precio})
def mostrar_inventario():
    print("Mostrar inventario")
    for producto in inventario:
     print(producto)

def calcula_el_valor():
    print("aca se calcula el valor del inventario")

    valor_total = 0
    for producto in inventario:
        valor_total += producto["cantidad"] * producto["precio"]
    print(f"El valor total de tu inventario es: {valor_total}")
def buscar_un_producto():
    print("¿Qué producto quiere buscar?")
    found = False
    nombre_producto = input("Ingrese el nombre del producto: ")
    for producto in inventario:
        if producto["nombre"] == nombre_producto:
         found = True
         print(producto)
    if not found:
        print("Producto no encontrado o añadido en el inventario.")
def comprar_producto():
    print("¿Qué producto va a comprar?")
    nombre_producto = input("Ingrese el nombre del producto que quiere comprar: ")
    for producto in inventario:
        if producto["nombre"] == nombre_producto:
            cantidad_a_comprar = int(input("Cantidad que quiere comprar: "))
            if cantidad_a_comprar <= producto["cantidad"]:
                producto["cantidad"] -= cantidad_a_comprar
                total_a_pagar = cantidad_a_comprar * producto["precio"]
                print(f"Has comprado {cantidad_a_comprar} de {nombre_producto}. Total a pagar: {total_a_pagar}")
            else:
                print("No hay suficiente stock para completar la compra.")
            break
mensaje="""
__________________________________________
|                                         |
|                                         |
|           MENU DE INVENTARIO            |
|              EMPRESARIAL                |
|                                         |
|_________________________________________|
|                                         |
|  1 Registrar producto                   |
|  2 Mostrar inventario                   |
|  3 Calcular valor total del inventario  |
|  4 Buscar producto                      |
|  5 Registrar venta                      |
|  6 Salir                                |
|_________________________________________|

"""
inventario = []
while afirmacion:
    print(mensaje)
    opt= int(input("Seleccione una opción: "))
    if opt==1:
        registrar_inventario()
    elif opt==2:
        mostrar_inventario()
    elif opt==3:
        calcula_el_valor()
    elif opt==4:
        buscar_un_producto()
    elif opt==5:
      comprar_producto()