"""Monta la imagen de la ficha «App móvil» del portfolio: tres pantallas de la
app, cada una dentro de un marco de móvil.

Uso:
    python herramientas/imagen_forja_app.py

Las pantallas salen de la prueba automática de la app
(Desktop/Proyectos/forja-app/herramientas/capturas). Guarda web/img/forja-app.jpg.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

RAIZ = Path(__file__).resolve().parent.parent
CAPTURAS = RAIZ.parent / "forja-app" / "herramientas" / "capturas"
SALIDA = RAIZ / "web" / "img" / "forja-app.jpg"
ANCHO, ALTO = 1600, 900


def fondo() -> Image.Image:
    """Oscuro, con un resplandor naranja detrás de los móviles."""
    imagen = Image.new("RGB", (ANCHO, ALTO), (13, 13, 15))
    luz = Image.new("RGB", (ANCHO, ALTO), (13, 13, 15))
    ImageDraw.Draw(luz).ellipse([ANCHO * 0.2, ALTO * 0.15, ANCHO * 0.8, ALTO * 1.15], fill=(120, 44, 16))
    return Image.blend(imagen, luz.filter(ImageFilter.GaussianBlur(170)), 0.9)


def movil(captura: str, alto: int) -> Image.Image:
    """La captura dentro de un marco negro con las esquinas redondeadas."""
    pantalla = Image.open(CAPTURAS / captura).convert("RGB")
    ancho = round(alto * pantalla.width / pantalla.height)
    pantalla = pantalla.resize((ancho, alto), Image.LANCZOS)
    borde = round(alto * 0.016)
    radio = round(alto * 0.07)
    marco = Image.new("RGBA", (ancho + 2 * borde, alto + 2 * borde), (0, 0, 0, 0))
    dibujo = ImageDraw.Draw(marco)
    dibujo.rounded_rectangle([0, 0, marco.width - 1, marco.height - 1], radius=radio + borde, fill=(8, 8, 10, 255), outline=(60, 60, 70, 255), width=2)
    mascara = Image.new("L", (ancho, alto), 0)
    ImageDraw.Draw(mascara).rounded_rectangle([0, 0, ancho - 1, alto - 1], radius=radio, fill=255)
    marco.paste(pantalla, (borde, borde), mascara)
    return marco


def poner(lienzo: Image.Image, pieza: Image.Image, centro_x: int, arriba: int) -> None:
    x = centro_x - pieza.width // 2
    sombra = Image.new("RGBA", lienzo.size, (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rounded_rectangle([x + 6, arriba + 26, x + pieza.width + 6, arriba + pieza.height + 26], radius=60, fill=(0, 0, 0, 170))
    lienzo.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(28)))
    lienzo.alpha_composite(pieza, (x, arriba))


lienzo = fondo().convert("RGBA")
poner(lienzo, movil("1-entrar.png", 700), 400, 130)
poner(lienzo, movil("5-plan.png", 700), 1200, 130)
poner(lienzo, movil("3-reservada.png", 800), 800, 50)
lienzo.convert("RGB").save(SALIDA, quality=88, optimize=True)
print("ok", SALIDA, lienzo.size)
