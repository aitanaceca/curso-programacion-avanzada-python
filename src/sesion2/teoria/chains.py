from functools import reduce

# 1 - Con zip, combina dos listas: ["a","b","c"] y [1,2,3] → [("a",1),("b",2),("c",3)].
l1 = ["a","b","c"]
l2 = [1,2,3]
print(list(zip(l1, l2)))

# 2 - Con any, determina si en [0,0,0,5] hay algún valor distinto de cero.
l3 = [0,0,0,5]
print(any(value != 0 for value in l3))

# 3 - Con all, comprueba si todas las palabras en ["sol","silla","sopa"] empiezan por “s”.
l4 = ["sol","silla","sopa"]
print(all(letter[0] == "s" for letter in l4))

# 4 - Con map, convierte una lista de strings en enteros: ["1","2","3"] → [1,2,3].
l5 = ["1","2","3"]
ints = list(map(lambda x: int(x), l5))
print(l5, " -> ", ints)

# 5 - Con filter, quédate solo con las palabras de más de 5 letras en ["python","c","java","go"].
l6 = ["python","c","java","go"]
palabras_mayores = list(filter(lambda x: len(x) > 5, l6))
print(palabras_mayores)

# 6 - Con reduce, calcula la suma de cuadrados de [1,2,3] → 14.
l7 = [1,2,3]
suma_cuadrados = reduce(lambda suma, x: suma + x**2, l7, 0)
print(suma_cuadrados)