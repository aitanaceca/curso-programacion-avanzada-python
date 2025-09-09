def crear_alumno(**kwargs):
    for clave, valor in kwargs.items():
        print(f"{clave}: {valor}")

crear_alumno(nombre="Aitana", apellidos="Cerezo Camino", edad=26)


def media_numeros_kwargs(**kwargs):
    media = 0
    for _, num in kwargs.items():
        media += num
    print(media / len(kwargs.items()))

media_numeros_kwargs(x=1, y=3, z=4, a=5, b=7, c=12, d=23, e=45)

def media_numeros_args(*args):
    media = 0
    for num in args:
        media += num
    print(media / len(args))

media_numeros_args(1, 3, 4, 5, 7, 12, 23, 45)

def media_y_user(*args, **kwargs):
    media_numeros_args(1, 3, 4, 5, 7, 12, 23, 45)
    crear_alumno(nombre="Aitana", apellidos="Cerezo Camino", edad=26)

def ejecutar(func, *args, **kwargs):
    print("EJECUTANDO FUNCION")
    func(args, kwargs)

ejecutar(media_y_user, 1, 3, 4, 5, 7, 12, 23, 45, nombre="Aitana", apellidos="Cerezo Camino", edad=26)