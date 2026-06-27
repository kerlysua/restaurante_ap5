# Clase que representa un cliente en el restaurante

class Cliente:
    def __init__(self, nombre: str, edad: int, telefono: str, activo: bool):
        self.nombre = nombre
        self.edad = edad
        self.telefono = telefono
        self.activo = activo

    def __str__(self):
        estado = "Activo" if self.activo else "Inactivo"
        return f"{self.nombre} | Edad: {self.edad}| Tel: {self.telefono} | {estado}"
    
    