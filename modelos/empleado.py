# empleados_app/modelos/empleado.py

class Empleado:
    """Clase base que representa un empleado genérico."""
    
    def __init__(self, nombre, correo, salario_base):
        self.nombre = nombre
        self.correo = correo
        # CORRECCIÓN IMPORTANTE: Aquí ponemos los dos guiones bajos
        self.__salario = salario_base

    def obtener_salario(self):
        """Getter para permitir leer el salario de forma segura."""
        return self.__salario

    def trabajar(self):
        """Método genérico que demostrara polimorfismo más adelante."""
        return "Realizando labores administrativas generales."

    def __str__(self):
        return f"Empleado: {self.nombre} | Correo: {self.correo}"