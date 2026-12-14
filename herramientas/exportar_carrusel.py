"""Exporta carrusel/carrusel.html a imágenes de 1080x1350 para Instagram.

Uso:  python herramientas/exportar_carrusel.py        -> español: carrusel/png/01.png ... 11.png
      python herramientas/exportar_carrusel.py en     -> inglés:  carrusel/png-en/01.png ... 11.png
      python herramientas/exportar_carrusel.py ayuda  -> el carrusel «cómo puedo ayudar a tu negocio»: carrusel-ayuda/png/
      python herramientas/exportar_carrusel.py carpeta/archivo.html [alto]
                                                      -> cualquier otro: deja las imágenes en carpeta/png/.
                                                         El alto es 1350 (carrusel) si no se dice; para historias, 1920.
Abre el HTML con Edge en modo invisible y lo recorta en diapositivas.
"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
CUAL = sys.argv[1] if len(sys.argv) > 1 else ""
EN = CUAL == "en"
ANCHO, ALTO = 1080, 1350
if CUAL.endswith(".html"):
    HTML = (RAIZ / CUAL).resolve()
    SALIDA = HTML.parent / "png"
    if len(sys.argv) > 2:
        ALTO = int(sys.argv[2])
elif CUAL == "ayuda":
    HTML = RAIZ / "carrusel-ayuda" / "carrusel.html"
    SALIDA = RAIZ / "carrusel-ayuda" / "png"
else:
    HTML = RAIZ / "carrusel" / ("carrusel-en.html" if EN else "carrusel.html")
    SALIDA = RAIZ / "carrusel" / ("png-en" if EN else "png")
NAVEGADORES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
]


def main():
    n = HTML.read_text(encoding="utf-8").count('<section class="slide')
    SALIDA.mkdir(exist_ok=True)
    # ignore_cleanup_errors: un navegador que falla puede dejar archivos abiertos en su perfil temporal.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        captura = Path(tmp) / "todo.png"
        # Si un navegador no saca la captura (por ejemplo, Edge a medio actualizar), se prueba el siguiente.
        for navegador in (p for p in NAVEGADORES if os.path.exists(p)):
            subprocess.run([
                navegador, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                f"--user-data-dir={tmp}{os.sep}perfil-{Path(navegador).stem}", "--force-device-scale-factor=1",
                "--virtual-time-budget=15000",
                f"--window-size={ANCHO},{ALTO * n}",
                f"--screenshot={captura}", HTML.as_uri(),
            ], capture_output=True)
            if captura.exists():
                break
        else:
            sys.exit("Ningún navegador ha podido sacar la captura.")
        todo = Image.open(captura).convert("RGB")
        for i in range(n):
            todo.crop((0, i * ALTO, ANCHO, (i + 1) * ALTO)).save(SALIDA / f"{i + 1:02d}.png", optimize=True)
    print(f"{n} diapositivas en {SALIDA}")


if __name__ == "__main__":
    main()
