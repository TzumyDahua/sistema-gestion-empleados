# empleados_app/modelos/gerente.py
# Aquí importamos a la clase padre "Empleado" para poder heredar de ella
from empleados_app.modelos.empleado import Empleado

class Gerente(Empleado):
    """Clase derivada que hereda de Empleado."""

    def __init__(self, nombre, correo, salario_base, departamento):
        # Usamos super() para llamar al constructor del padre (Empleado)
        # Esto nos ahorra tener que escribir self.nombre = nombre otra vez
        super().__init__(nombre, correo, salario_base)
        self.deparamento = departamento

    # POLIFORMISMO: Sobrescribimos el método de trabajar 
    # El gerente trabaja de forma distinta al empleado común
    def trabajar(self):
        return f"Supervisando el departamento de {self.deparamento}" 

    def __str__(self):
        return f"[Gerente] {self.nombre} -> {self.deparamento}"  