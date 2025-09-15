from app.modelos import Usuario, Admin, Invitado, BaseUsuario

if __name__ == "__main__":
    u1 = Usuario("Ana", "ana@test.com")
    u2 = Usuario("Luis", "luis@test.com", activo=False)
    u3 = Usuario("Eva", "eva@test.com")

    print("Presentaciones:")
    print(u1.presentarse())
    print(u2.presentarse())
    print(u3.presentarse())

    print("\nEstados:")
    print(str(u1))
    print(str(u2))

    print("\nActivar/Desactivar:")
    u2.activar()
    print(str(u2))
    u1.desactivar()
    print(str(u1))

    print("\nContador de instancias:", Usuario.contador)

    print("\nrepr para debugging:")
    print(repr(u3))

    print("Nuevos cambios")
    
    # STAGE 1 - RETO 1
    try:
        u1.email = "a@b.com"
    except AttributeError:
        print("OK: email no se puede asignar directamente")

    u1.cambiar_email("nuevo@test.com")
    print("Email cambiado:", u1.email)

    # STAGE 1 - RETO 2
    a = Usuario("Ana", "ANA@test.com  ")
    b = Usuario("Otra", "ana@test.com")
    print("Iguales por email:", a == b)  # True

    # STAGE 1 - RETO 3
    u4 = Usuario.desde_tupla(("Pepe", "pepe@test.com", "admin")) # En este paso en vez de admin se pasaba un True
    print("Factory:", u4.presentarse())

    # STAGE 2 - RETO 1
    for malo in ["sin-arroba", "x@", "@x", "a@b", "a@b.", "a@.com", "a@-dominio.com"]:
        try:
            u1.email = malo
            print("ERROR: debería fallar:", malo)
        except ValueError:
            print("Email inválido OK:", malo)

    # STAGE 2 - RETO 2
    u1 = Usuario("A", "X@Y.com")
    u2 = Usuario("B", "x@y.com")
    print("Igualdad por email OK:", u1 == u2)
    print("Set compacta OK:", len({u1, u2}) == 1)

    # STAGE 3 - RETO 3
    try:
        Usuario.add_rol("editor-jr")
        u3 = Usuario("C", "c@x.com", rol="editor-jr")
        print("Rol extendido OK:", u3.rol in Usuario.ROLES_VALIDOS, "->", u3.rol)
    except ValueError as e:
        print("Fallo al extender rol:", e)

    # Casos negativos
    for r in ["", "Admin", "editor jr", "usuario"]:
        try:
            Usuario.add_rol(r)
            print("ERROR: no debería aceptarse:", r)
        except ValueError:
            print("Rechazo de rol OK:", r)

    # Caso feliz
    u = Usuario("Ana", "ANA@Test.com", rol="admin")
    u.set_password("secreta!")
    print(u.presentarse(), u.rol, u.check_password("secreta!"))

    # Email inválido
    try:
        u.email = "sin-arroba"
    except ValueError as e:
        print("Email inválido OK:", e)

    # Rol inválido
    try:
        u.rol = "superuser"
    except ValueError as e:
        print("Rol inválido OK:", e)

    # desde_dict
    datos = {"nombre": "Luis", "email": "luis@test.com", "rol": "invitado", "activo": False}
    u2 = Usuario.desde_dict(datos)
    print(repr(u2))

    # Password mínima
    try:
        u2.set_password("123")
    except ValueError as e:
        print("Password corta OK:", e)

    a = Admin("Root", "root@corp.com")
    g = Invitado("Visitante", "guest@mail.org")
    u = Usuario("Ana", "ana@test.com")

    print(a.presentarse(), a.permisos(), a.tiene_permiso("borrar"))
    print(g.presentarse(), g.permisos(), g.tiene_permiso("borrar"))
    print(u.presentarse(), u.permisos(), u.tiene_permiso("ver"))

    try:
        BaseUsuario()  # ❌ debe fallar: clase abstracta
    except TypeError as e:
        print("Abstracta OK:", e)
