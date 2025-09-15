from __future__ import annotations
from abc import ABC, abstractmethod
from app.utils import normalizar_email

class BaseUsuario(ABC):
    @abstractmethod
    def permisos(self) -> list[str]:
        """Lista de permisos concedidos al usuario."""
        ...

    def tiene_permiso(self, permiso: str) -> bool:
        return permiso in self.permisos()

class Usuario(BaseUsuario):
    # atributo de clase (contador de instancias)
    contador = 0
    ROLES_VALIDOS = {"usuario", "admin", "invitado"}

    def __init__(self, nombre: str, email: str, rol: str = "usuario", activo: bool = True):
        self.nombre = nombre
        # Encapsulados
        self._email: str | None = None
        self.email = email  # dispara setter (valida y normaliza)
        self._rol: str | None = None
        self.rol = rol      # dispara setter (valida)
        self.activo = activo
        # Privado (name mangling)
        self.__password_hash: str | None = None

        Usuario.contador += 1

    def presentarse(self) -> str:
        # TODO: devolver "Soy {nombre} ({email})"
        return f"Soy {self.nombre} ({self._email})"

    def activar(self) -> None:
        self.activo = True

    def desactivar(self) -> None:
        self.activo = False

    def __str__(self) -> str:
        # TODO: legible para humanos
        estado = "activo" if self.activo else "inactivo"
        return f"{self.nombre} <{self._email}> [{estado}]"

    def __repr__(self) -> str:
        # TODO: representación para debugging
        return (f"Usuario(nombre={self.nombre!r}, email={self._email!r}, "
                f"activo={self.activo!r})")
    
    # ------------------ Rol (propiedad) ------------------
    @property
    def rol(self) -> str:
        return self._rol or "usuario"

    @rol.setter
    def rol(self, value: str) -> None:
        v = (value or "").strip().lower()
        if v not in self.ROLES_VALIDOS:
            raise ValueError(f"Rol inválido: {value!r}. Válidos: {sorted(self.ROLES_VALIDOS)}")
        self._rol = v

    # ------------------ Password (privado simulado) ------------------
    def set_password(self, p: str) -> None:
        if not p or len(p) < 6:
            raise ValueError("La contraseña debe tener al menos 6 caracteres")
        # Simulación: NO uses esto en producción
        self.__password_hash = f"hash::{p}"

    def check_password(self, p: str) -> bool:
        return self.__password_hash == f"hash::{p}"

    # ------------------ Constructores alternativos ------------------
    @classmethod
    def desde_dict(cls, datos: dict) -> "Usuario":
        """
        Espera claves: nombre, email, rol?, activo?
        """
        return cls(
            nombre=datos.get("nombre", ""),
            email=datos.get("email", ""),
            rol=datos.get("rol", "usuario"),
            activo=bool(datos.get("activo", True)),
        )
    
    # Permisos por defecto del rol "usuario"
    def permisos(self) -> list[str]:
        return ["ver"]
    
    # RETO 1
    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        self._email = normalizar_email(value)
        
    def cambiar_email(self, nuevo_email: str) -> None:
        self._email = nuevo_email

    # RETO 2
    @staticmethod
    def _norm_email(e: str) -> str:
        return (e or "").strip().lower()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Usuario):
            return NotImplemented
        return self.email == other.email  # ya normalizado por el setter

    def __hash__(self) -> int:
        return hash(self.email)
    
    # RETO 3
    @classmethod
    def desde_tupla(cls, t):
        nombre, email, activo = t
        return cls(nombre, email, activo)
    
    # STAGE 2 - RETO 3
    @classmethod
    def add_rol(cls, rol: str) -> None:
        r = (rol or "").strip().lower()
        if not r or r in cls.ROLES_VALIDOS:
            raise ValueError(f"Rol ya existe o vacío: {rol!r}")
        if not all(c.islower() or c == "-" for c in r):
            raise ValueError("Formato de rol inválido (usa minúsculas y guiones)")
        cls.ROLES_VALIDOS.add(r)

# --- Subclases por rol ---
class Admin(Usuario):
    def __init__(self, nombre: str, email: str, activo: bool = True):
        super().__init__(nombre, email, rol="admin", activo=activo)

    def permisos(self) -> list[str]:
        return ["ver", "crear", "editar", "borrar"]


class Invitado(Usuario):
    def __init__(self, nombre: str, email: str, activo: bool = True):
        super().__init__(nombre, email, rol="invitado", activo=activo)

    def permisos(self) -> list[str]:
        return ["ver"]

    def __str__(self) -> str:
        return f"[INVITADO] {super().__str__()}"
