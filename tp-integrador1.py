total_sin_descuento = 0
total_con_descuento = 0
ahorro = 0 
promedio_productos = 0
acumulador_texto = ""

nombre_cliente = input("Ingrese su nombre: ")

while not nombre_cliente.isalpha():
    print("El nombre no puede contener números o caracteres especiales. Por favor, ingrese un nombre válido.")
    nombre_cliente = input("Ingrese su nombre: ")

cantidad_productos = input("Ingrese la cantidad de productos que desea comprar: ")

while not cantidad_productos.isdigit() or int(cantidad_productos) <= 0:
    print("La cantidad de productos debe ser un número entero positivo. Por favor, ingrese una cantidad válida.")
    cantidad_productos = input("Ingrese la cantidad de productos que desea comprar: ")

cantidad_productos = int(cantidad_productos)

for i in range(cantidad_productos):
    precio_producto = input(f"Ingrese el precio del producto {i + 1}: ")

    while not precio_producto.isdigit():
        print("El precio del producto debe ser un número entero. Por favor, ingrese un precio válido.")
        precio_producto = input(f"Ingrese el precio del producto {i + 1}: ")
        
    precio_producto = int(precio_producto)
    total_sin_descuento += precio_producto

    isDescuento = input(f"¿El producto {i + 1} tiene descuento? (s/n): ").lower()
    while isDescuento not in ['s', 'n']:
        print("Por favor, ingrese 's' para sí o 'n' para no.")
        isDescuento = input(f"¿El producto {i + 1} tiene descuento? (s/n): ").lower()

    if isDescuento == 's':
        total_con_descuento += precio_producto *0.9
    else: 
        total_con_descuento += precio_producto

    acumulador_texto += f"Producto {i + 1} - Precio: {precio_producto} - Descuento: {'Sí' if isDescuento == 's' else 'No'}\n "

ahorro += total_sin_descuento - total_con_descuento
promedio_productos = total_con_descuento / cantidad_productos

print(f' Cliente: {nombre_cliente} \n Cantidad de productos: {cantidad_productos} \n {acumulador_texto}')
print(f' Total sin descuento: ${total_sin_descuento}\n Total con descuento: ${total_con_descuento}\n Ahorro: ${ahorro}\n Promedio por producto: ${promedio_productos}')