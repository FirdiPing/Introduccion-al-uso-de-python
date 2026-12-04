from abc import ABC, abstractmethod
import math


class Empleado(ABC):
    def __init__(self, id_empleado, nombre, salario=0):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.salario = salario

    @abstractmethod
    def calcular_salario(self):
        pass

    @abstractmethod
    def obtener_rol(self):
        pass
    
    def __str__ (self):
        return f"[{self.id_empleado}] {self.nombre} | Rol: {self.obtener_rol()} | Salario: {self.calcular_salario()} "
    
    def __gt__(self, empleado):
        if(self.salario > empleado.salario):
            return True
        else:
            return False
        
    
    
class EmpleadoTiempoCompleto(Empleado):

    def __init__(self, id_empleado, nombre, salario=0, bono_fijo=100):
        super().__init__(id_empleado, nombre, salario)
        
        self.bono_fijo = bono_fijo

    def calcular_salario(self):
        return self.salario+self.bono_fijo


    def obtener_rol(self):
        return "Tiempo Completo"    
    
    
    
class EmpleadoTiempoParcial(Empleado):

    def __init__(self, id_empleado, nombre, horas, salario_hora):
        super().__init__(id_empleado, nombre)
        
        self.horas=horas
        self.salario_hora=salario_hora

    def calcular_salario(self):
        return self.salario_hora*self.horas

    def obtener_rol(self):
        return "Tiempo Parcial"    
    
    
class Gerente(Empleado):

    def __init__(self, id_empleado, nombre, salario=0, empleados_a_cargo=0,comision_por_empleado=0,):
        super().__init__(id_empleado, nombre, salario)
        
        self.empleados_a_cargo=empleados_a_cargo
        self.comision_por_empleado=comision_por_empleado

    def calcular_salario(self):
        return self.salario + (self.empleados_a_cargo*self.comision_por_empleado)


    def obtener_rol(self):
        return "Gerente"



empleado1 = EmpleadoTiempoCompleto(1,"Pikachu", 1000, 200)
empleado2 = EmpleadoTiempoParcial(2,"Charizard", 40, 7.5)
empleado3 = Gerente(3,"Bulbasaur", 1500, 10, 50)

print("Salario 1: ",empleado1.calcular_salario())
print("Salario 2: ",empleado2.calcular_salario())
print("Salario 3: ",empleado3.calcular_salario())
print()
