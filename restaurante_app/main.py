# Archivo principal de la aplicación de restaurante

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

#Crear restaurante
restaurante = Restaurante("Restaurante El Buen Sabor")

# Crear productos
producto1 = Producto("Pizza Familiar", 18.50, "Comida", True)
producto2 = Producto("Jugo Natural", 3.25, "Bebida", True)


# Crear clientes
cliente1 = Cliente("Alexandra Suarez", 40, "0939357948", True)
cliente2 = Cliente("María García", 35, "0939394884", True)

# Agregar productos y clientes al restaurante
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar información del restaurante
print("=" * 40)
print(restaurante.nombre)
print("=" * 40)

restaurante.mostrar_productos()
restaurante.mostrar_clientes()