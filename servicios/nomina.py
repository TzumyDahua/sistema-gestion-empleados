# empleados_app/servicios/nomina.py
from empleados_app.modelos.empleado import Empleado

class SistemaNomina:
    def __init__(self):
        # Esta lista es privada para proteger los datos
        self.__lista_empleados = []

    def agregar_empleado(self, empleado):
        self.__lista_empleados.append(empleado)

    def mostrar_todos(self):
        print("\n--- LISTA DE PERSONAL ---")
        for emp in self.__lista_empleados:
            # Aquí ocurre la magia del Polimorfismo:
            # Python detecta automáticamente si es Empleado o Gerente y usa el trabajar() correcto
            print(f"{emp} | Acción: {emp.trabajar()}")
            
    def buscar_empleado(self, nombre):
        # Buscamos en la lista ignorando mayúsculas/minúsculas
        for emp in self.__lista_empleados:
            if emp.nombre.lower() == nombre.lower():
                return emp
        return None