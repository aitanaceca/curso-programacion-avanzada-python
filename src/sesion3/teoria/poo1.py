# 1 - Crea una clase Coche con atributos marca y modelo, y un método descripcion() que devuelva "Marca Modelo".
class Coche:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def descripcion(self):
        return f"Marca {self.marca}, Modelo: {self.modelo}"
    
c1 = Coche("BMW", "X6")
print(c1.descripcion())
print("#####################################")


# 2 - Implementa un contador de instancias en la clase Empleado (atributo de clase).
class Empleado:
    cont = 0

    def __init__(self, empleado):
        self.empleado = empleado
        Empleado.cont += 1

    @classmethod
    def total(clase):
        return clase.cont
    

e1 = Empleado("Hola")
e2 = Empleado("Adios")
e3 = Empleado("jeje")

print(Empleado.total())
print("#####################################")


# 3 - Crea una clase CuentaBancaria con método depositar(cantidad) y retirar(cantidad). 
#       Añade un método estático es_valida(cantidad) que devuelva True si la cantidad es positiva.
class CuentaBancaria:
    def __init__(self, saldo):
        self.saldo = saldo

    def es_valida(self, cantidad):
        return cantidad >= 0
    
    def depositar(self, cantidad):
        if (self.es_valida(cantidad)):
            self.saldo += cantidad
        else:
            print("LA CANTIDAD DEBE SER POSITIVA.")

    def retirar(self, cantidad):
        if (self.es_valida(cantidad)):
            self.saldo -= cantidad
        else:
            print("LA CANTIDAD DEBE SER POSITIVA.")
    
cb = CuentaBancaria(3000)
print(f"Saldo inicial: {cb.saldo}")

cb.depositar(1000)
print(f"Saldo despues de depositar: {cb.saldo}")

cb.retirar(200)
print(f"Saldo tras retirar: {cb.saldo}")

cb.depositar(-45)
print("#####################################")

# 4 - Define una clase Persona con __str__ para imprimir "Nombre (Edad)".
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __str__(self):
        return f"Soy {self.nombre} ({self.edad})"

p1 = Persona("Aitana", 26)
p2 = Persona("Alberto", 27)

print(p1)
print(p2)