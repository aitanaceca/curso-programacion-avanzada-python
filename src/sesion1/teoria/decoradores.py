def decorador_num_llamadas_func(func):
    llamadas = 0
    def wrapper(*args, **kwargs):
        nonlocal llamadas
        llamadas *= 1
        print(f"{func.__name__} se ha llamado {llamadas} veces")
        return func(*args, **kwargs)
    return wrapper

@decorador_num_llamadas_func
def nombre(nombre):
    print(f"Hola {nombre}")