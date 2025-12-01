                         #Universidad Tecnica Particular de Loja
#Nombre: Jhonatan Javier Chuquirima Sarango


#Sistema de facturación y analisis de venta

#Agregamos arreglos para guardar la informacion de los clientes
lnombre = []
lapellido = []
lcantidad = []
lprecio = []
ltotal = []

# Pedimos cantidad de ventas
venta = int(input("Ingrese la cantidad de ventas: "))

# Ciclo for para registrar cada venta
for i in range(venta):
    print(f"\n--- Venta {i+1} ---")

    # Datos del cliente
    nombre = input("Ingrese el nombre del cliente: ")
    apellido = input("Ingrese el apellido del cliente: ")
    cantidad = int(input("Ingrese la cantidad de libros: "))
    precio = float(input("Ingrese el precio del libro: "))

    # Calcular subtotal
    subtotal = cantidad * precio

    # Determinar descuento
    if cantidad == 1:
        descuento = 0.05
    else:
        if 2 <= cantidad <= 3:
            descuento = 0.10
        else:
            if 4 <= cantidad <= 5:
                descuento = 0.30
            else:
                descuento = 0.40

    # Calcular total a pagar
    descuento_subtotal = subtotal * descuento
    total_pagar = subtotal - descuento_subtotal

    # Guardar datos en las listas
    lnombre.append(nombre)
    lapellido.append(apellido)
    lcantidad.append(cantidad)
    lprecio.append(precio)
    ltotal.append(total_pagar)

# Mostrar las ventas
print("\n------ VENTAS  ------")
for i in range(venta):
    print(f"\nCliente {i+1}: {lnombre[i]} {lapellido[i]}")
    print(f"Cantidad de libros: {lcantidad[i]}")
    print(f"Precio del libro: ${lprecio[i]:.2f}")
    print(f"Total a pagar: ${ltotal[i]:.2f}")

promedio = sum(ltotal) / venta
venta_mayor = max(ltotal)
venta_menor = min(ltotal)

#Mostrar resultado general de las ventas

print("\n------------RESULTADOS----------")
print(f"EL Promedio de ventas es: ${promedio:.2f}")
print(f"La venta más alta es: ${venta_mayor:.2f}")
print(f"La venta más baja es: ${venta_menor:.2f}")