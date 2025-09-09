import re

# Patrones compilados (reutilizables y performantes)
EMAIL_RE = re.compile(r'^[\w\.-]+@[\w\.-]+\.\w{2,}$')
TEL_ES_RE = re.compile(r'^\d{9}$')
PASSWORD_RE = re.compile(r'^(?=.*[A-Z])(?=.*\d).{8,}$')
PASSWORD_STRICT_RE = re.compile(r'^(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&+=!]).{8,}$')
PASSWORD_AUN_MAS_STRICT_RE = re.compile(r'^(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&+=!]{2,}).{12,}$')
POSTAL_CODE = re.compile(r'^[0-9]{5}$')
LONG_TLD_EMAIL = re.compile(r'^[A-Za-z0-9-_.]+@([A-Za-z0-9-_.]{2,24})[.][a-zA-Z]{2,5}$')

def validar_email(valor: str) -> bool:
    return EMAIL_RE.match(valor or "") is not None

def validar_telefono_es(valor: str) -> bool:
    return TEL_ES_RE.match(valor or "") is not None

def validar_password(valor: str, *, strict: bool = False) -> bool:
    patron = PASSWORD_STRICT_RE if strict else PASSWORD_RE
    return patron.match(valor or "") is not None

# Helpers genéricos
def normalizar_espacios(s: str) -> str:
    """Colapsa espacios múltiples a uno y recorta extremos."""
    return re.sub(r'\s+', ' ', (s or '').strip())

def solo_digitos(s: str) -> str:
    """Extrae solo dígitos (útil para normalizar teléfonos)."""
    return re.sub(r'\D+', '', s or '')

def validate_cp(cp: str) -> bool:
    try:
        first_chr = cp[:2]
        first_nums = int(first_chr)
    except:
        return False
    return first_nums > 1 and first_nums < 53 and POSTAL_CODE.match(cp or "") is not None

def validate_long_tld(email: str) -> bool:
    return LONG_TLD_EMAIL.match(email or "") is not None

if __name__ == "__main__":
    # Pruebas rápidas manuales
    print("email ok:", validar_email("usuario@test.com"))
    print("tel ok:", validar_telefono_es("612345678"))
    print("pwd ok:", validar_password("Python123!"))
    print("pwd strict ok:", validar_password("Python123!", strict=True))

    tel_raw = "612 345 678 f"
    tel_norm = solo_digitos(tel_raw)
    ok = validar_telefono_es(tel_norm)
    print(f"Tel ok: {tel_norm}, {ok}, {tel_raw}")

    # Demo simple
    ejemplos = {
        "email": ["a@b.com", "mal@com", "user.name@mail.co", "x@y"],
        "tel": ["612345678", "612 345 678", "12345", "612-345-678"],
        "pwd": ["python123", "Python123", "Python123!", "Short1!"],
        "cp": ["23456", "896753", "65746", "12121", "", " hola", " ", "53456", "53000", "52999"],
        "long_email": ["hola@adios.com", "hola.adios@adios.invalido", "hola.adios.hola@adios.adios.adios.adios.adios.net", "", " ", "hola.hola@adios.que.cosas.es"]
    }

    for e in ejemplos["email"]:
        print(e, "->", validar_email(e))
    for t in ejemplos["tel"]:
        print(t, "->", validar_telefono_es(solo_digitos(t)))
    for p in ejemplos["pwd"]:
        print(p, "->", validar_password(p), "(strict)", validar_password(p, strict=True))
    for c in ejemplos["cp"]:
        print(c, "->", validate_cp(c))
    for le in ejemplos["long_email"]:
        print(le, "->", validate_long_tld(le))