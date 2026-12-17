"""Configuración privada; nunca almacenar credenciales en Git."""
import os
import secrets
from pathlib import Path
from dotenv import load_dotenv

PRIVADO = Path(os.environ.get("ANDREA_DATA_DIR") or (
    Path(os.environ.get("LOCALAPPDATA", Path.home() / ".local" / "share")) / "ANDREA"
))
PRIVADO.mkdir(parents=True, exist_ok=True)
load_dotenv(PRIVADO / ".env", override=False)

def token_acceso():
    token = os.getenv("ANDREA_TOKEN")
    if token:
        if len(token) < 32:
            raise RuntimeError("ANDREA_TOKEN debe tener al menos 32 caracteres.")
        return token
    ruta = PRIVADO / "access_token.txt"
    if not ruta.exists():
        try:
            with ruta.open("x", encoding="utf-8") as f:
                f.write(secrets.token_urlsafe(32))
        except FileExistsError:
            pass
    return ruta.read_text(encoding="utf-8").strip()

if __name__ == "__main__":
    token_acceso()
    print("Configuración privada:", PRIVADO)
    print("Token de acceso: abrir access_token.txt de forma privada, no compartir.")
