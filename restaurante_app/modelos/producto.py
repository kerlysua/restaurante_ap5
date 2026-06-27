# Clase que representa un producto en el restaurante

class Producto:
    
    def __init__(self, nombre: str, precio: float, descripcion: str, disponible: bool):
        self.nombre = nombre
        self.precio = precio
        self.descripcion = descripcion
        self.disponible = disponible

    def __str__(self):
        estado = "Disponible" if self.disponible else "No disponible"
        return f"{self.nombre} | ${self.precio:.2f} | {self.descripcion} | {estado}"
    