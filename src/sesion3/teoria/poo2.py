from abc import ABC, abstractmethod

# 1 - Crea una clase CuentaBancaria con un atributo protegido _saldo y un método depositar. Añade un método retirar que valide que no se 
#     quede en negativo.
class CuentaBancaria:
    def __init__(self, saldo):
        self._saldo = saldo

    def es_retirada_valida(self, cantidad):
        return cantidad >= 0 and (self._saldo - cantidad) >= 0

    def retirar(self, cantidad):
        if (self.es_retirada_valida(cantidad)):
            self._saldo -= cantidad
        else:
            print("LA CANTIDAD QUE QUEDA EN LA CUENTA DEBE SER POSITIVA.")

cb = CuentaBancaria(3000)
print(f"Saldo inicial: {cb._saldo}")

cb.retirar(200)
print(f"Saldo tras retirar: {cb._saldo}")

cb.retirar(-45)
cb.retirar(6000)
print("#####################################")

# 2 - Define una clase Vehiculo como abstracta con método mover(). Implementa Coche y Bicicleta que hereden de ella.
class Vehiculo(ABC):
    @abstractmethod
    def mover(self):
        pass

class Coche(Vehiculo):
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def mover(self):
        return f"Marca: {self.marca}, Modelo: {self.modelo}"
    
class Bicicleta(Vehiculo):
    def __init__(self, marca, tipo):
        self._marca = marca
        self._tipo = tipo

    def mover(self):
        return f"Marca: {self._marca}, Modelo: {self._tipo}"
    
c = Coche("BMW", "X6")
print(c.mover())
b = Bicicleta("BMX", "Carretera")
print(b.mover())
print("#####################################")

# 3 - Implementa @property en una clase Empleado para que el atributo salario nunca pueda ser menor que 1000.

class Empleado:
    def __init__(self, nombre, salario):
        self._nombre = nombre
        self._salario = salario

    @property
    def salario(self):
        return self._salario

    @salario.setter
    def salario(self, nuevo_salario):
        if nuevo_salario < 1000:
            raise ValueError("El salario no puede ser menor que 1000")
        self._salario = nuevo_salario

e = Empleado("Aitana", 2000)
print(e._salario)
e.salario = 2500
print(e._salario)
e.salario = 900