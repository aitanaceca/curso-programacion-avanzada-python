# 1 - Usa una lambda para calcular el cubo de un número.
cubo_num = lambda x: x**3
print(cubo_num(3))


# 2 - Ordena la lista ["Python","C","JavaScript","Go"] por longitud usando sorted con lambda.
lista = ["Python","C","JavaScript","Go"]
lista_ord = sorted(lista, key=lambda x: len(x))
print(lista_ord)


# 3 - Con list comprehension, genera una lista con los cuadrados de los números del 1 al 20 que sean múltiplos de 3.
nums = list(range(1, 21))
cuadrados_multiplos_tres = [n**2 for n in nums if n % 3 == 0]
print(cuadrados_multiplos_tres)

# 4 - Crea un dict comprehension que mapee palabras de una frase a su longitud.
frase = "Hola que tal me llamo pepe y soy de albacete"
palabraas = frase.split(" ")
dict_comp = {n: len(n) for n in palabraas}
print(dict_comp)