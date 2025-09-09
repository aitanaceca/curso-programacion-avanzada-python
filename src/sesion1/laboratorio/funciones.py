
from typing import Literal, Tuple, List, Any, Callable, Dict, Optional
from validaciones import (
    validar_email, validar_telefono_es, validar_password,
    normalizar_espacios, solo_digitos
)

# Tipos base
Validador = Callable[[Any], bool]
Normalizador = Callable[[Any], Any]
ResultadoCampo = Tuple[bool, List[str], Any]  # (ok, errores, valor_normalizado)

Nivel = Literal["warning", "error"]
ValidadorConNivel = Tuple[Callable[[Any], bool], str, Nivel]
ResultadoCampoDet = Tuple[bool, List[str], List[str], Any]  # ok, errores, avisos, valor

BeforeHook = Callable[[Dict[str, Any], Dict[str, Dict[str, Any]]], None]
AfterHook  = Callable[[Dict[str, Any]], None]

# --- Normalizadores de ejemplo ---
def norm_email(v: str) -> str:
    return normalizar_espacios(v).lower()

def norm_tel_es(v: str) -> str:
    return solo_digitos(v)

def norm_pwd(v: str) -> str:
    return (v or "").strip()

def _normalizar_claves(**campos) -> dict:
    """
    Devuelve un nuevo dict con claves normalizadas via ALIAS (case-insensitive).
    Las claves sin alias permanecen igual.
    """
    out = {}
    for k, v in campos.items():
        key = ALIAS.get(k.lower(), k)
        out[key] = v
    return out

# --- Validadores “en forma de función” para composición ---
def v_email(v: str) -> bool:
    return validar_email(v)

def v_tel_es(v: str) -> bool:
    return validar_telefono_es(v)

def v_pwd_relajada(v: str) -> bool:
    return validar_password(v, strict=False)

def v_pwd_estricta(v: str) -> bool:
    return validar_password(v, strict=True)

# --- Reglas por campo (editable por cada formulario) ---
REGLAS_BASE: Dict[str, Dict[str, Any]] = {
    "email": {
        "normalizadores": [norm_email],
        "validadores": [(v_email, "Email inválido")],
        "requerido": True,
    },
    "telefono": {
        "normalizadores": [norm_tel_es],
        "validadores": [(v_tel_es, "Teléfono ES inválido (9 dígitos)")],
        "requerido": False,
    },
    "password": {
        "normalizadores": [norm_pwd],
        "validadores": [(v_pwd_relajada, "Contraseña no cumple requisitos básicos")],
        "requerido": True,
    },
}

ALIAS = {
    "tel": "telefono",
    "phone": "telefono",
    "movil": "telefono",
    "mail": "email",
    "correo": "email",
    "pwd": "password",
    "pass": "password",
}

REGLAS_PRIORIDAD = {
    "email": {
        "normalizadores": [norm_email],
        "validadores": [
            (v_email, "Email inválido", "error"),
        ],
        "requerido": True,
    },
    "telefono": {
        "normalizadores": [norm_tel_es],
        "validadores": [
            (v_tel_es, "Formato de teléfono no reconocido", "warning"),  # p. ej. lo aceptas pero avisas
        ],
        "requerido": False,
    },
    "password": {
        "normalizadores": [norm_pwd],
        "validadores": [
            (v_pwd_relajada, "Contraseña débil", "error"),
            (v_pwd_estricta, "Se recomienda contraseña estricta", "warning"),
        ],
        "requerido": True,
    },
}


def aplicar_normalizadores(valor: Any, normalizadores: List[Normalizador]) -> Any:
    for f in normalizadores or []:
        valor = f(valor)
    return valor

def validar_valor(valor: Any, validadores: List[Tuple[Validador, str]]) -> ResultadoCampo:
    errores: List[str] = []
    ok = True
    for val_fn, msg in validadores or []:
        if not val_fn(valor):
            ok = False
            errores.append(msg)
    return ok, errores, valor


def validar_valor_con_nivel(valor: Any, validadores: List[ValidadorConNivel]) -> ResultadoCampoDet:
    errores: List[str] = []
    avisos:  List[str] = []
    ok = True
    for val_fn, msg, nivel in validadores or []:
        passed = val_fn(valor)
        if not passed:
            if nivel == "error":
                ok = False
                errores.append(msg)
            else:
                avisos.append(msg)
    return ok, errores, avisos, valor

# ------------------------------------------------------------
# API REUTILIZABLE
# ------------------------------------------------------------
def procesar_formulario(*checks_globales: Callable[[Dict[str, Any]], Tuple[bool, str]],
                        reglas: Dict[str, Dict[str, Any]] = None,
                        **campos) -> Dict[str, Any]:
    """
    Procesa un formulario con reglas por campo y checks globales opcionales.
    - *checks_globales: funciones que reciben el dict de campos normalizados y devuelven (ok, error_msg)
    - reglas: diccionario de reglas por campo (normalizadores, validadores, requerido)
    - **campos: pares clave/valor del formulario
    Retorna dict con:
    {
        "ok": bool,
        "errores": {campo: [mensajes...] , "_global": [mensajes...]},
        "valores": {campo: valor_normalizado}
    }
    """
    reglas = reglas or REGLAS_BASE
    errores: Dict[str, List[str]] = {}
    valores_norm: Dict[str, Any] = {}

    # 1) Normalizar y validar cada campo definido en 'reglas'
    for campo, spec in reglas.items():
        requerido = spec.get("requerido", False)
        normalizadores = spec.get("normalizadores", [])
        validadores = spec.get("validadores", [])

        bruto = campos.get(campo, "")
        valor = aplicar_normalizadores(bruto, normalizadores)

        if requerido and (valor is None or str(valor).strip() == ""):
            errores.setdefault(campo, []).append("Campo requerido")
            valores_norm[campo] = valor
            continue

        ok, errs, val_out = validar_valor(valor, validadores)
        if not ok:
            errores.setdefault(campo, []).extend(errs)
        valores_norm[campo] = val_out

    # 2) Checks globales (e.g., coherencia entre campos)
    global_errs: List[str] = []
    for chk in checks_globales or []:
        ok, msg = chk(valores_norm)
        if not ok and msg:
            global_errs.append(msg)

    if global_errs:
        errores["_global"] = global_errs

    ok_total = len(errores) == 0
    return {"ok": ok_total, "errores": errores, "valores": valores_norm}

def procesar_formulario_aliases(*checks_globales,
                                reglas: dict = None,
                                **campos) -> dict:
    """
    Variante con soporte de alias de campos.
    """
    # 0) Normalizar claves
    campos = _normalizar_claves(**campos)

    # Reutiliza tu lógica original a partir de aquí:
    reglas = reglas or REGLAS_BASE
    errores, valores_norm = {}, {}

    for campo, spec in reglas.items():
        req = spec.get("requerido", False)
        norms = spec.get("normalizadores", [])
        vals  = spec.get("validadores", [])

        bruto = campos.get(campo, "")
        valor = aplicar_normalizadores(bruto, norms)

        if req and (valor is None or str(valor).strip() == ""):
            errores.setdefault(campo, []).append("Campo requerido")
            valores_norm[campo] = valor
            continue

        ok, errs, val_out = validar_valor(valor, vals)
        if not ok:
            errores.setdefault(campo, []).extend(errs)
        valores_norm[campo] = val_out

    global_errs = []
    for chk in checks_globales or []:
        ok, msg = chk(valores_norm)
        if not ok and msg:
            global_errs.append(msg)
    if global_errs:
        errores["_global"] = global_errs

    return {"ok": not errores, "errores": errores, "valores": valores_norm}

def procesar_formulario_prioridades(*checks_globales,
                                    reglas: Dict[str, Dict[str, Any]] = None,
                                    **campos) -> Dict[str, Any]:
    """
    Variante con severidades. Estructura de reglas:
      "validadores": [(fn, "mensaje", "error"|"warning"), ...]
    """
    reglas = reglas or REGLAS_BASE
    errores: Dict[str, List[str]] = {}
    avisos:  Dict[str, List[str]] = {}
    valores_norm: Dict[str, Any] = {}

    for campo, spec in reglas.items():
        req = spec.get("requerido", False)
        norms = spec.get("normalizadores", [])
        vals  = spec.get("validadores", [])

        bruto = campos.get(campo, "")
        valor = aplicar_normalizadores(bruto, norms)

        if req and (valor is None or str(valor).strip() == ""):
            errores.setdefault(campo, []).append("Campo requerido")
            valores_norm[campo] = valor
            continue

        ok, errs, warns, val_out = validar_valor_con_nivel(valor, vals)
        if errs:
            errores.setdefault(campo, []).extend(errs)
        if warns:
            avisos.setdefault(campo, []).extend(warns)
        valores_norm[campo] = val_out

    global_errs: List[str] = []
    global_warns: List[str] = []
    for chk in checks_globales or []:
        ok, msg, nivel = chk(valores_norm)  # espera (ok, msg, "error"|"warning")
        if not ok and msg:
            if nivel == "error":
                global_errs.append(msg)
            else:
                global_warns.append(msg)

    if global_errs:
        errores["_global"] = global_errs
    if global_warns:
        avisos["_global"] = global_warns

    ok_total = len(errores) == 0  # warnings no bloquean
    return {"ok": ok_total, "errores": errores, "avisos": avisos, "valores": valores_norm}

def procesar_formulario_hooks(*checks_globales,
                              reglas: Dict[str, Dict[str, Any]] = None,
                              before_validate: Optional[BeforeHook] = None,
                              after_validate:  Optional[AfterHook]  = None,
                              **campos) -> Dict[str, Any]:
    """
    Variante con hooks:
      - before_validate(valores_brutos, reglas) -> None
      - after_validate(resultado_dict) -> None
    """
    reglas = reglas or REGLAS_BASE

    # Llamada pre-validación
    if before_validate:
        try:
            before_validate(dict(campos), reglas)
        except Exception as e:
            # No bloquear procesamiento por errores del hook
            pass

    errores: Dict[str, List[str]] = {}
    valores_norm: Dict[str, Any] = {}

    # Validación por campo (igual que la base)
    for campo, spec in reglas.items():
        req = spec.get("requerido", False)
        norms = spec.get("normalizadores", [])
        vals  = spec.get("validadores", [])

        bruto = campos.get(campo, "")
        valor = aplicar_normalizadores(bruto, norms)

        if req and (valor is None or str(valor).strip() == ""):
            errores.setdefault(campo, []).append("Campo requerido")
            valores_norm[campo] = valor
            continue

        ok, errs, val_out = validar_valor(valor, vals)
        if not ok:
            errores.setdefault(campo, []).extend(errs)
        valores_norm[campo] = val_out

    # Checks globales
    global_errs: List[str] = []
    for chk in checks_globales or []:
        ok, msg = chk(valores_norm)
        if not ok and msg:
            global_errs.append(msg)
    if global_errs:
        errores["_global"] = global_errs

    resultado = {"ok": len(errores) == 0, "errores": errores, "valores": valores_norm}

    # Llamada post-validación
    if after_validate:
        try:
            after_validate(dict(resultado))
        except Exception:
            pass

    return resultado

# ------------------------------------------------------------
# Checks globales de ejemplo (se pasan por *args)
# ------------------------------------------------------------
def check_email_telefono(valores: Dict[str, Any]) -> Tuple[bool, str]:
    """
    Ejemplo: exige que exista teléfono si el email es de dominio corporativo.
    """
    email = valores.get("email", "")
    tel = valores.get("telefono", "")
    if email.endswith("@empresa.com") and not tel:
        return False, "Si el email es corporativo, el teléfono es obligatorio"
    return True, ""

def check_pwd_fuerte(valores: Dict[str, Any]) -> Tuple[bool, str]:
    """
    Ejemplo: para perfiles de alto privilegio, podrías exigir v_pwd_estricta.
    Aquí solo muestra cómo podrías reforzar.
    """
    pwd = valores.get("password", "")
    if not v_pwd_estricta(pwd):
        return False, "Password debe ser estricta (mayúscula, dígito y símbolo)"
    return True, ""

def mi_before(valores, reglas):
    # p. ej., logging o rellenar valores por defecto
    if "telefono" not in valores:
        valores["telefono"] = ""  # solo para observación; no muta el flujo principal

def mi_after(resultado):
    # p. ej., enviar métricas o auditoría
    print("[AUDIT] ok?", resultado["ok"], "errores:", list(resultado["errores"].keys()))

if __name__ == "__main__":
    # Ejemplo 1: formulario básico
    salida = procesar_formulario(
        check_email_telefono,
        reglas=REGLAS_BASE,
        email="  Usuario@TEST.com ",
        telefono="612 345 678",
        password="Python123!"
    )
    print("BÁSICO:", salida)

    # Ejemplo 2: sin teléfono con email corporativo (falla check global)
    salida2 = procesar_formulario(
        check_email_telefono,
        reglas=REGLAS_BASE,
        email="admin@empresa.com",
        password="Python123!"
    )
    print("CORP SIN TEL:", salida2)

    # Ejemplo 3: password estricta requerida globalmente
    salida3 = procesar_formulario(
        check_pwd_fuerte,
        reglas=REGLAS_BASE,
        email="root@empresa.com",
        telefono="612-345-678",
        password="Python123"   # sin símbolo -> debe fallar check global
    )
    print("PWD FUERTE:", salida3)

    salida4 = procesar_formulario_hooks(
        check_email_telefono,   # mismos checks de tu base si quieres
        reglas=REGLAS_BASE,
        before_validate=mi_before,
        after_validate=mi_after,
        email="admin@empresa.com",
        password="Python123!"
    )

# Check global con nivel:
def check_email_corporativo_tel(valores: Dict[str, Any]):
    email = valores.get("email", "")
    tel = valores.get("telefono", "")
    if email.endswith("@empresa.com") and not tel:
        return False, "Para correo corporativo, añade teléfono", "error"
    return True, "", "warning"  # da igual este nivel si ok=True