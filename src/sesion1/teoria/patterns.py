import re

# patron para obtener letras seguidas
pat = re.compile(r"[A-Za-z]+")

m1 = pat.match("Hola Mundo")

print(m1.group()) # Hola

m2 = pat.match("  Hola Mundo")

print(m2) # None
#print(m2.group()) Da error por intentar agrupar un None