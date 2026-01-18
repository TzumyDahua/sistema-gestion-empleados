# main.py
from modelos.empleado import Empleado
from modelos.gerente import Gerente
from servicios.nomina import SistemaNomina

def main():
    # 1. Instanciamos el sistema
    sistema = SistemaNomina()

    # 2. Creamos los objetos
    emp1 = Empleado("Juan Perez", "juan@correo.com", 500.0)
    ger1 = Gerente("Maria Lopez", "maria@correo.com", 1200.0, "Ventas")

    # 3. Los agregamos a la nómina
    sistema.agregar_empleado(emp1)
    sistema.agregar_empleado(ger1)

    # 4. Mostramos el reporte
    sistema.mostrar_todos()

    # 5. Buscamos a alguien (Prueba extra)
    print("\n--- BUSQUEDA ---")
    encontrado = sistema.buscar_empleado("Juan Perez")
    if encontrado:
        print(f"Encontrado: {encontrado}")

if __name__ == "__main__":
    main()