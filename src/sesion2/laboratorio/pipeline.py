from functools import reduce

# STAGE 1
PRODUCTOS = [
    "   Teclado USB   ",
    "RATÓN inalámbrico",
    " monitor 24'' ",
    "CABLE HDMI ",
    " alfombrilla  "
]

PRODUCTOS_DUPLICADOS = [
    "   Teclado USB   ",
    "   Teclado USB   ",
    "   Teclado USB   ",
    "RATÓN inalámbrico",
    " monitor 24'' ",
    "CABLE HDMI ",
    "CABLE HDMI ",
    " alfombrilla  "
]

def normalizar_lista(datos):
    return [item.strip().lower() for item in datos]


# STAGE 2
# Datos “paralelos” (mismo orden que PRODUCTOS)
PRECIOS = [" 19.90 ", "9,50", "129.00", " 4.99", "7.00"]
STOCK   = [10, 0, 5, 25, 3]  # unidades

def to_float(s: str) -> float:
    return float(s.strip().replace(",", "."))

def normalizar_precio_lista(precios):
    return list(map(to_float, precios))

def combinar_catalogo(nombres_norm, precios_float, stock):
    combinado = zip(nombres_norm, precios_float, stock)
    con_stock = filter(lambda t: t[2] > 0, combinado)
    # Devuelve dicts legibles
    return [{"nombre": n, "precio": p, "stock": s} for (n, p, s) in con_stock]

def aplicar_descuento(items, porcentaje: float):
    factor = (100.0 - porcentaje) / 100.0
    return list(map(lambda it: {**it, "precio_final": round(it["precio"] * factor, 2)}, items))

if __name__ == "__main__":
    # STAGE 1
    print("Original:", PRODUCTOS)
    print("Normalizado:", normalizar_lista(PRODUCTOS))
    normalizado = normalizar_lista(PRODUCTOS)
    capitalizados = list(map(lambda s: s.title(), normalizado))
    print("Capitalizados:", capitalizados)
    resumen = [(p.upper(), len(p)) for p in capitalizados]
    print("Resumen:", resumen)

    # 1 - A partir de PRODUCTOS, genera un diccionario {producto_normalizado: longitud} usando dict comprehension.
    dict_comp = {n: len(n) for n in normalizado}
    print(dict_comp)

    # 2 - Quita duplicados de la lista usando un set comprehension.
    lista_sin_dup = {x for x in PRODUCTOS_DUPLICADOS}
    print(lista_sin_dup)


    # 3 - Escribe una función buscar_productos(letra) que devuelva una lista de los productos cuyo nombre empieza por esa letra.
    def buscar_productos(letra: str):
        return [product for product in normalizado if product.lower()[0] == letra.lower()]
    
    print(buscar_productos("A"))
    print(buscar_productos("c"))
    print(buscar_productos("r"))
    print(buscar_productos("M"))
    print(buscar_productos("t"))


    # STAGE 2
    precios = normalizar_precio_lista(PRECIOS)
    print("Precios:", precios)

    catalogo = combinar_catalogo(normalizado, precios, STOCK)
    print("Catálogo con stock:", catalogo)

    catalogo_desc = aplicar_descuento(catalogo, 10.0)  # 10% dto.
    print("Catálogo con descuento:", catalogo_desc)

    # 1 - Varios descuentos encadenados Crea aplicar_descuentos(items, *porcentajes) que aplique secuencialmente varios % (p. ej. 10, 5). 
    # Tip: convierte porcentajes a un factor acumulado con un bucle o functools.reduce.

    def aplicar_descuentos(items, *porcentajes):
        porc = reduce(lambda suma_porc, x: suma_porc + x, porcentajes, 0)
        return list(map(lambda it: {**it, "precio_final": round(it["precio"] * porc, 2)}, items))

    print("Catálogo con secuencia de descuentos: ", aplicar_descuentos(catalogo, 12, 4, 5, 3))

    # 2 - Top-N por valor en inventario Añade top_n(items, n=2) que ordene por precio * stock y devuelva los n más valiosos.
    def top_n(items, n=2):
        lista_ord = sorted(items, key=lambda x: x['precio'] * x['stock'], reverse=True)
        return lista_ord[:n]

    print("Top n del catalogo: ", top_n(catalogo))

    # 3 - Validación de integridad con zip “seguro” Si las listas no tienen la misma longitud, trátalo (p. ej., trunca con zip, 
    # o usa itertools.zip_longest y descarta incompletos).
    