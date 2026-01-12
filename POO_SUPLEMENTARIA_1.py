# Clase base
class Empleado:
    def __init__(self, nombre, salario_base):
        self.nombre = nombre
        self.salario_base = salario_base

    def calcular_salario(self):
        return self.salario_base


# Empleado a tiempo completo
class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, nombre, salario_base, bono):
        super().__init__(nombre, salario_base)
        self.bono = bono

    def calcular_salario(self):
        return self.salario_base + self.bono


# Empleado a medio tiempo
class EmpleadoMedioTiempo(Empleado):
    def __init__(self, nombre, horas_trabajadas, tarifa_hora):
        super().__init__(nombre, 0)
        self.horas_trabajadas = horas_trabajadas
        self.tarifa_hora = tarifa_hora

    def calcular_salario(self):
        return self.horas_trabajadas * self.tarifa_hora


# Prueba del sistema (polimorfismo)
if __name__ == "__main__":
    empleados = [
        EmpleadoTiempoCompleto("Carlos", 800, 200),
        EmpleadoMedioTiempo("Ana", 80, 6)
    ]

    for empleado in empleados:
        print(f"Empleado: {empleado.nombre}")
        print(f"Salario calculado: ${empleado.calcular_salario()}")
        print("-" * 30


              