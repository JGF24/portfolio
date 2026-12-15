# Portfolio para Instagram

> **English:** Source of my freelance portfolio website, live at https://julian-dev.pages.dev. It is hand-written HTML and CSS with no framework, bilingual (Spanish and English), and shows 11 projects for businesses, led by Agenda Local (websites, web and mobile apps with payments and databases, WhatsApp bots with AI, and automations), plus two of my own tools in a small "Other projects" section. The site is in `web/`, and `herramientas/` holds the small Python scripts that generate its images. The Instagram material described below is kept locally and is not in this repository.
>
> **Español:** en este repositorio está la web del portafolio (`web/`) y los scripts que generan sus imágenes (`herramientas/`). El material de Instagram que se describe abajo (carruseles y reels) se queda en local y no está subido.

Portfolio de Julián (sin el bot de Inversion), en dos formatos: la web, con 11 proyectos para negocios y un apartado pequeño «Otros proyectos», y el carrusel de Instagram, con 9 (la app móvil, la web en WordPress y «De Excel a base de datos» solo están en la web).

| Carpeta | Qué es |
|---|---|
| `carrusel/carrusel.html` | Las 11 diapositivas del carrusel (1080×1350): portada, 9 proyectos y cierre. |
| `carrusel/png/` | Las imágenes listas para subir a Instagram, en orden (01 a 11). |
| `carrusel/texto-publicacion.txt` | Texto y hashtags para la publicación. |
| `carrusel/carrusel-en.html`, `carrusel/png-en/`, `carrusel/texto-publicacion-en.txt` | Lo mismo en inglés. |
| `web/` | Web del portfolio para el enlace de la bio (HTML y CSS, sin nada que instalar). |
| `carrusel-ayuda/` | Carrusel de 8 imágenes para dueños de negocio: «5 cosas que tu negocio puede dejar de hacer a mano». Se genera con `python herramientas/exportar_carrusel.py ayuda`. |
| `semana-peluquerias/` | Lo que se sube la semana de peluquerías: tres historias, un carrusel y los textos (ver `semana-peluquerias/LEEME.md`). |
| `reel-peluqueria/` | Reel vertical para peluquerías, con la demo «Lúa Estudio» (ver `reel-peluqueria/README.md`). |
| `semana-clinicas/` | Lo que se sube la semana de clínicas y restaurantes: cuatro historias, el carrusel «Antes y después» y los textos (ver `semana-clinicas/LEEME.md`). |
| `reel-fisioterapia/` | Reel vertical para clínicas, con la demo «FisioMar» (ver `reel-fisioterapia/README.md`). |
| `reel-restaurante/` | Reel vertical para restaurantes, con la demo «Casa Breogán» (ver `reel-restaurante/README.md`). |
| `reel-presentacion/` | Reel vertical de presentación para cualquier negocio: las tres demos seguidas, sin salir en cámara (ver `reel-presentacion/README.md`). |
| `semana-talleres-pastelerias/` | Lo que se sube la semana de talleres y pastelerías (14-20 dic): tres historias, el carrusel «4 errores con los encargos de Navidad» y los textos (ver `semana-talleres-pastelerias/LEEME.md`). |
| `reel-taller/` | Reel vertical de la web de un taller mecánico, demo Rías Motor (ver `reel-taller/README.md`). |
| `reel-pasteleria/` | Reel vertical de la web de una pastelería con encargos, demo Pastelería Lareira (ver `reel-pasteleria/README.md`). |
| `semana-gimnasios/` | Semana de gimnasios, **aplazada** (no subida; gimnasios ya había salido antes): tres historias, el carrusel «Enero está a la vuelta» y los textos (ver `semana-gimnasios/LEEME.md`). |
| `reel-app-gimnasio/` | Reel vertical de la app para socios de un gimnasio (ver `reel-app-gimnasio/README.md`). |
| `reel-bot-gimnasio/` | Reel vertical del asistente de WhatsApp de un gimnasio (ver `reel-bot-gimnasio/README.md`). |
| `reel/` | Reel vertical que enseña cómo funciona Forja Gestión, con su guion y su texto (ver `reel/README.md`). |
| `herramientas/exportar_carrusel.py` | Vuelve a generar las PNG después de cambiar el HTML. |
| `herramientas/imagen_forja_app.py` | Monta la imagen de la ficha de la app móvil (`web/img/forja-app.jpg`) con tres capturas de la app. |
| `herramientas/imagen_og.py` | Genera `web/img/og.jpg`, la imagen que sale al compartir el enlace de la web. Cuenta los proyectos de `web/index.html`, así que hay que ejecutarlo cada vez que se añada uno. |

## Cambiar algo del carrusel
1. Edita `carrusel/carrusel.html` (cada diapositiva es un bloque `<section class="slide">`).
2. Ejecuta `python herramientas/exportar_carrusel.py`: usa Edge en modo invisible y guarda las PNG en `carrusel/png/`.
3. Para el inglés, cambia también `carrusel/carrusel-en.html` y ejecuta `python herramientas/exportar_carrusel.py en` (sale en `carrusel/png-en/`).

## Proyectos
Desde el 13/12/2026, CuentaLimpia y Sórteamelo ya no van entre los proyectos principales de la web, porque son herramientas propias y no el tipo de web que se vende a un negocio. Están en el apartado «Otros proyectos» (`#otros-proyectos`), con fichas pequeñas que usan `<article class="otro">`, así que `imagen_og.py` no las cuenta. Desde el 15/12/2026, el primer proyecto es **Agenda Local**, como proyecto estrella: ocupa todo el ancho (`<article class="p" data-destacado>`, para que `imagen_og.py` lo siga contando) y enlaza a la demo en vivo, https://agenda-local.julian-dev-es.workers.dev, y al código, JGF24/agenda-local. Sus tres capturas (`web/img/agenda-local-*.jpg`) salen de `docs/capturas` de ese repo.

1. CuentaLimpia (web propia, cuentalimpia.es)
2. Sórteamelo (web propia, sorteamelo.es)
3. Psaber (cliente, psaber.com)
4. Asistente de WhatsApp con IA (demo, Forja Gym)
5. Chatbot con IA para una web (demo, Forja Gym)
6. Webs para negocios locales (3 demos)
7. Landing page de gimnasio (demo, Forja Gym)
8. Informe de Excel automático (demo, Python)
9. Aplicación de gestión para un gimnasio (demo, Forja Gestión): en la web y en el carrusel va en cuarto lugar, después de Psaber. Enlaza a https://forja-gestion.julian-dev-es.workers.dev. Añadida el 28/11/2026.
10. App móvil para los socios de un gimnasio (demo, Forja App): solo en la web, en quinto lugar, después de la aplicación de gestión. Enlaza a https://forja-app.julian-dev-es.workers.dev. Añadida el 2/12/2026.
11. De Excel a base de datos (demo, La Molienda): solo en la web, en décimo lugar, antes del informe de Excel. Enlaza a https://excel-a-base-de-datos.julian-dev-es.workers.dev. El código está en `Desktop\Freelance\plantillas\excel-a-postgres`. Añadida el 3/12/2026.
12. Web de gimnasio en WordPress con reservas y tienda (demo, Forja Gym): solo en la web, en sexto lugar, después de la app móvil. Enlaza a la demo de `web/wordpress/` (https://julian-dev.pages.dev/wordpress/), que monta WordPress dentro del navegador con WordPress Playground y no necesita servidor. Esa carpeta no se edita a mano: se vuelve a generar con `node herramientas/publicar-demo.mjs <ruta de web/wordpress>` desde `Desktop\Proyectos\forja-wordpress`, donde está el código. Las imágenes de la ficha salen de su carpeta `capturas`. Añadida el 10/12/2026.

Las capturas salen de `Desktop\Freelance\capturas`, y las imágenes recortadas y reducidas están en `web/img/`.

## Publicada
La web está en **https://julian-dev.pages.dev**, en el proyecto `julian-dev` de Cloudflare Pages de tu cuenta. El botón de contacto lleva a instagram.com/julian.dev_.

Desde el 10/12/2026 la cabecera habla del resultado para el cliente, debajo va la valoración de Pablo (Psaber) copiada literal de Workana, y la sección de servicios son tres paquetes con precio «desde» y plazo (web con reservas 250 €, bot de WhatsApp 300 €, sistema completo 900 €). Los precios los aprobó Julián; si cambian, se cambian en `web/index.html`, en español y en inglés.

Es bilingüe: cada texto tiene su traducción en el atributo `data-en` (o `data-en-html` y `data-en-alt`). Si cambias un texto, cambia también su inglés.

Para volver a subirla después de cambiar algo:
```
npx wrangler@4 pages deploy web --project-name=julian-dev --branch=main
```
