"""Genera web/img/og.jpg: la imagen que sale al compartir el enlace de la web (WhatsApp, Instagram, LinkedIn…).

Uso:  python herramientas/imagen_og.py

Es la portada del carrusel, recortada a 1200x630. El número de proyectos no se escribe a mano:
se cuenta en web/index.html, así que basta con volver a ejecutarlo cuando se añada un proyecto.
"""
import os
import re
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
CARRUSEL = RAIZ / "carrusel" / "carrusel.html"
WEB = RAIZ / "web" / "index.html"
SALIDA = RAIZ / "web" / "img" / "og.jpg"
NAVEGADORES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
]
ANCHO, ALTO = 1200, 630          # tamaño de la imagen para compartir
ESCALA = 0.65                    # la portada (1080 de ancho) se reduce a 702 y se centra
DESDE = 148                      # se salta la franja de arriba de la portada («Julián Graña · Portfolio»)
FONDO = (16, 17, 21)             # el mismo fondo que la portada
CAPTURAS = {                     # captura de la portada del carrusel → captura de Agenda Local
    "sorteamelo.jpg": "agenda-local-estadisticas.jpg",
    "cuentalimpia.jpg": "agenda-local-web.jpg",
}
ESTILO_CAPTURAS = ".collage .browser img.al { height: 315px; object-fit: cover; object-position: left top; }"


def main():
    proyectos = WEB.read_text(encoding="utf-8").count('<article class="p"')
    texto = f"{proyectos} proyectos reales: webs, apps, bots de WhatsApp con IA y automatizaciones."

    html = CARRUSEL.read_text(encoding="utf-8")
    cabecera = html[: html.index("<body>")]
    portada = re.search(r'<section class="slide cover">.*?</section>', html, re.S).group(0)
    portada = re.sub(r'<p class="sub">.*?</p>', f'<p class="sub">{texto}</p>', portada, count=1, flags=re.S)
    # El proyecto estrella de la web es Agenda Local: sus capturas sustituyen a las de la portada del carrusel
    # (que no se toca). Son anchas (1536x639), así que se recortan a la proporción de las originales.
    for viejo, nuevo in CAPTURAS.items():
        portada = portada.replace(f'src="../web/img/{viejo}"', f'class="al" src="../web/img/{nuevo}"')
    cabecera = cabecera.replace("</style>", f"{ESTILO_CAPTURAS}\n</style>", 1)

    # El archivo temporal va en la carpeta del carrusel para que las imágenes (../web/img/…) se encuentren.
    temporal = CARRUSEL.parent / "_og.html"
    temporal.write_text(f"{cabecera}<body>\n{portada}\n</body>\n</html>\n", encoding="utf-8")
    navegador = next(p for p in NAVEGADORES if os.path.exists(p))
    try:
        with tempfile.TemporaryDirectory() as tmp:
            captura = Path(tmp) / "portada.png"
            subprocess.run([
                navegador, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                f"--user-data-dir={tmp}", "--force-device-scale-factor=1",
                "--virtual-time-budget=15000", "--window-size=1080,1350",
                f"--screenshot={captura}", temporal.as_uri(),
            ], check=True, capture_output=True)
            portada_img = Image.open(captura).convert("RGB")
    finally:
        temporal.unlink(missing_ok=True)

    alto_recorte = round(ALTO / ESCALA)
    trozo = portada_img.crop((0, DESDE, 1080, DESDE + alto_recorte))
    trozo = trozo.resize((round(1080 * ESCALA), ALTO), Image.LANCZOS)
    imagen = Image.new("RGB", (ANCHO, ALTO), FONDO)
    imagen.paste(trozo, ((ANCHO - trozo.width) // 2, 0))
    imagen.save(SALIDA, quality=88, optimize=True)
    print(f"{SALIDA}: «{texto}»")


if __name__ == "__main__":
    main()
