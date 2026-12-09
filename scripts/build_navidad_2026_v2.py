#!/usr/bin/env python3
"""Versión 2 (corta) de los correos de Navidad 2026 (huéspedes ES/EN y profesorado ES).

Cada correo hace tres cosas: captar (reservar), pedir valoración a quien ya vino
y animar a recomendar San Blas a otra persona.

Uso: python scripts/build_navidad_2026_v2.py   (no envía nada)
"""
from email.message import EmailMessage
from email.policy import SMTP
from html import escape
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parent.parent
WEB = "https://emailing.sanblasreservaambiental.org"
IMG = f"{WEB}/assets/img"
RESENAS = "https://app.fastreview.pro/home/A5q3G8kVo1eM6Zr"  # reseñas de la Reserva (profesorado)
# Huéspedes: las reseñas van al hotel Barceló Tenerife, no a la Reserva.
RESENAS_HOTEL = {"es": "https://www.tripadvisor.es/Hotel_Review-d1234433",
                 "en": "https://www.tripadvisor.co.uk/Hotel_Review-d1234433"}
CORREO = "tenerife.ambiental-res@barcelo.com"
WHATSAPP = "https://wa.me/34922097040"

SERIF = "Georgia,'Times New Roman',serif"
SANS = "Arial,Helvetica,sans-serif"


def utm(url, campana, contenido):
    if "?" in url or "#" in url:
        base, _, ancla = url.partition("#")
        sep = "&" if "?" in base else "?"
        url = f"{base}{sep}utm_source=email&utm_medium=email&utm_campaign={campana}&utm_content={contenido}"
        return url + (f"#{ancla}" if ancla else "")
    return f"{url}?utm_source=email&utm_medium=email&utm_campaign={campana}&utm_content={contenido}"


def boton(texto, url, relleno="#a8492a", color="#ffffff", centrado=False):
    u = escape(url)
    al = ' align="center"' if centrado else ""
    return (
        f'<table role="presentation"{al} cellpadding="0" cellspacing="0" border="0"><tr>'
        f'<td bgcolor="{relleno}" style="background:{relleno};border-radius:999px;mso-padding-alt:12px 26px;">'
        f'<a href="{u}" style="display:inline-block;padding:12px 26px;font-family:{SANS};font-size:16px;'
        f'line-height:20px;font-weight:bold;color:{color};text-decoration:none;">{texto}</a></td></tr></table>'
    )


def bloque(etiqueta, color, titulo, parrafos, cta_html, fondo="#ffffff", borde=True,
           imagen=None, alt="", oscuro=False, centrado=False):
    tinta = "#ffffff" if oscuro else "#1a1614"
    cuerpo = "#eee3c9" if oscuro else "#1a1614"
    ps = "".join(f'<p style="margin:0 0 14px;">{p}</p>' for p in parrafos)
    linea = "border-top:1px solid #d8ccb4;" if borde and not oscuro else ""
    alin = "center" if centrado else "left"
    img = ""
    if imagen:
        img = (f'<tr><td class="pad" style="padding:0;"><img src="{imagen}" width="600" alt="{alt}" '
               f'style="display:block;width:100%;max-width:600px;height:auto;border:0;"></td></tr>')
    return img + f"""
    <tr><td class="pad" align="{alin}" bgcolor="{fondo}" style="background:{fondo};{linea}padding:30px 40px 32px;text-align:{alin};">
      <p style="margin:0 0 6px;font-family:{SANS};font-size:13px;line-height:18px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:{color};">{etiqueta}</p>
      <h2 class="h2" style="margin:0 0 12px;font-family:{SANS};font-size:26px;line-height:32px;font-weight:bold;color:{tinta};">{titulo}</h2>
      <div class="texto" style="font-family:{SERIF};font-size:17px;line-height:27px;color:{cuerpo};">{ps}</div>
      {cta_html}
    </td></tr>"""


def estrellas(url, texto, color_txt="#1a1614"):
    return (
        f'<a href="{escape(url)}" aria-label="{texto}" title="{texto}" style="font-family:\'Segoe UI Symbol\','
        f'\'Arial Unicode MS\',Arial,sans-serif;font-size:44px;line-height:56px;color:#e2b850;letter-spacing:8px;'
        f'text-decoration:none;">&#9733;&#9733;&#9733;&#9733;&#9733;</a>'
        f'<p style="margin:4px 0 0;font-family:{SANS};font-size:15px;line-height:20px;">'
        f'<a href="{escape(url)}" style="color:{color_txt};font-weight:bold;">{texto} &rarr;</a></p>'
    )


def pagina(c):
    bloques = "".join(bloque(**b) for b in c["bloques"])
    return f"""<!doctype html>
<html lang="{c['lang']}">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex, nofollow">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="x-apple-disable-message-reformatting">
<meta name="format-detection" content="telephone=no, date=no, address=no, email=no">
<meta name="color-scheme" content="light">
<title>{c['title']}</title>
<style>
  body {{ margin:0; padding:0; background:#eee3c9; -webkit-text-size-adjust:100%; }}
  a {{ color:#2f6d9b; }}
  @media (max-width:620px) {{
    .contenedor {{ width:100% !important; }}
    .pad {{ padding-left:22px !important; padding-right:22px !important; }}
    .h1 {{ font-size:29px !important; line-height:35px !important; }}
    .h2 {{ font-size:22px !important; line-height:28px !important; }}
  }}
</style>
</head>
<body style="margin:0;padding:0;background:#eee3c9;">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;mso-hide:all;color:#eee3c9;">{c['preheader']}{'&#847;&zwnj;&nbsp;' * 40}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#eee3c9;">
<tr><td align="center" style="padding:12px 8px 28px;">
<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td><![endif]-->
  <table role="presentation" class="contenedor" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;">
    <tr><td class="pad" align="center" style="padding:6px 24px 14px;font-family:{SANS};font-size:13px;line-height:18px;color:#574c43;">
      {c['online_txt']} <a href="{escape(c['online'])}" style="color:#1a1614;font-weight:bold;">{c['online_link']}</a>
    </td></tr>
  </table>
  <table role="presentation" class="contenedor" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#ffffff;">
    <tr><td bgcolor="#1a1614" style="background:#1a1614;">
      <img src="{IMG}/navidad-2026/cabecera.jpg" width="600" height="320" alt="{c['alt']}" style="display:block;width:100%;max-width:600px;height:auto;border:0;">
    </td></tr>
    <tr><td class="pad" bgcolor="#1a1614" style="background:#1a1614;padding:8px 40px 32px;">
      <img src="{IMG}/logo-blanco.png" width="80" alt="San Blas Reserva Ambiental, Tenerife" style="display:block;border:0;margin:0 0 20px;">
      <p style="margin:0 0 10px;font-family:{SANS};font-size:13px;line-height:18px;font-weight:bold;letter-spacing:1.5px;text-transform:uppercase;color:#e2b850;">{c['kicker']}</p>
      <h1 class="h1" style="margin:0;font-family:{SANS};font-size:34px;line-height:40px;font-weight:bold;color:#ffffff;">{c['h1']}</h1>
    </td></tr>
    <tr><td height="4" bgcolor="#a8492a" style="height:4px;line-height:4px;font-size:4px;background:#a8492a;">&nbsp;</td></tr>
    <tr><td class="pad" style="padding:34px 40px 6px;font-family:{SERIF};font-size:17px;line-height:27px;color:#1a1614;">
      <p style="margin:0 0 14px;font-family:{SANS};font-size:19px;font-weight:bold;">{c['saludo']}</p>
      {''.join(f'<p style="margin:0 0 14px;">{p}</p>' for p in c['intro'])}
    </td></tr>
    {bloques}
    <tr><td class="pad" style="border-top:1px solid #d8ccb4;padding:26px 40px 30px;font-family:{SERIF};font-size:17px;line-height:27px;color:#1a1614;">
      <p style="margin:0 0 6px;">{c['despedida']}</p>
      <p style="margin:0 0 14px;font-family:{SANS};font-weight:bold;">{c['firma']}</p>
      <p style="margin:0;font-family:{SANS};font-size:14px;line-height:22px;color:#574c43;">
        <a href="mailto:{CORREO}" style="color:#574c43;">{CORREO}</a> · <a href="{WHATSAPP}" style="color:#574c43;">+34 922 097 040 ({c['tel']})</a></p>
    </td></tr>
  </table>
  <table role="presentation" class="contenedor" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;">
    <tr><td class="pad" align="center" style="padding:18px 24px 0;font-family:{SANS};font-size:12px;line-height:18px;color:#574c43;">
      San Blas Reserva Ambiental · San Miguel de Abona, Tenerife<br>
      <a href="mailto:{CORREO}?subject={c['baja']}" style="color:#574c43;">{c['baja_txt']}</a>
    </td></tr>
  </table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body></html>
"""


def guardar(ruta_base, c):
    html = pagina(c)
    ruta_base.with_suffix(".html").write_text(html, encoding="utf-8")
    ruta_base.with_suffix(".txt").write_text(c["texto"], encoding="utf-8")
    m = EmailMessage(policy=SMTP)
    m["From"] = f"San Blas Reserva Ambiental <{CORREO}>"
    m["Subject"] = c["asunto"]
    m["X-Unsent"] = "1"
    m.set_content(c["texto"])
    m.add_alternative(html, subtype="html")
    ruta_base.with_suffix(".eml").write_bytes(m.as_bytes())
    print(f"{ruta_base.relative_to(RAIZ)}: {len(c['texto'].split())} palabras")


# ---------------------------------------------------------------- huéspedes
def huespedes(lang):
    camp = "navidad2026-clientes-v2"
    es = lang == "es"
    ficha = utm(f"{WEB}/hotel/{lang}/", camp, f"reservar-{lang}")
    catalogo = utm("https://sanblasreservaambiental.org/materiales/catalogo/", camp, f"catalogo-{lang}")
    resenas = RESENAS_HOTEL[lang]
    online = utm(f"{WEB}/hotel/navidad-2026/{lang}-v2.html", camp, f"ver-online-{lang}")
    comparte_txt = (
        "Mira esto si vienes a Tenerife: San Blas Reserva Ambiental, un barranco con volcanes, "
        "plantas canarias y la historia de los antiguos canarios. " + f"{WEB}/hotel/es/"
        if es else
        "Have a look if you're coming to Tenerife: San Blas Reserva Ambiental, a ravine with volcanic rock, "
        "Canarian plants and the story of the ancient islanders. " + f"{WEB}/hotel/en/"
    )
    wa = "https://wa.me/?text=" + quote(comparte_txt)
    if es:
        t = dict(
            lang="es", title="Feliz Navidad · San Blas Reserva Ambiental",
            asunto="🎄 Su regalo de Navidad desde San Blas",
            preheader="Les esperamos en 2027. Y si ya nos visitaron, cuéntennos qué les pareció.",
            online_txt="¿No ven bien este correo?", online_link="Ábranlo en el navegador", online=online,
            alt="La presa de San Blas entre paredes de ignimbrita, bajo una estrella dorada",
            kicker="Navidad 2026 &nbsp;&#10022;&nbsp; Felices fiestas",
            h1="Feliz Navidad desde San Blas Reserva Ambiental",
            saludo="Estimados huéspedes y visitantes:",
            intro=["Todo el equipo de San Blas Reserva Ambiental les desea una feliz Navidad y un 2027 lleno de buenos paseos.",
                   f'Nuestro regalo: el <a href="{escape(catalogo)}" style="color:#2f6d9b;font-weight:bold;">catálogo de especies</a> de la Reserva. 82 plantas y animales, con su nombre canario. Funciona en el móvil, también sin conexión.'],
            despedida="¡Feliz Navidad y próspero 2027!", firma="El equipo de San Blas Reserva Ambiental",
            tel="teléfono o WhatsApp", baja="BAJA",
            baja_txt="Si no quieren recibir más correos nuestros, respondan con el asunto BAJA.",
        )
        b = [
            dict(etiqueta="¿Aún no nos conocen?", color="#46602b",
                 titulo="San Blas Reserva Ambiental",
                 parrafos=["La roca de una erupción de hace 170.000 años, el cardonal-tabaibal y las huellas de los antiguos canarios, siempre con una persona guía.",
                           "<strong>Visita completa</strong> (3 h): de martes a sábado, 9:30. Adultos 15 €, niños 8 €.<br>"
                           "<strong>Opción cómoda</strong>, solo interiores (1 h): martes, jueves y viernes, 11:30. 10 €."],
                 cta_html=boton("Ver fechas y reservar", ficha), borde=False,
                 imagen=f"{IMG}/img_tour_walking_family.jpg", alt="Una familia camina con la guía por el sendero del barranco"),
            dict(etiqueta="¿Ya nos visitaron?", color="#e2b850",
                 titulo="Cuéntennos qué les pareció",
                 parrafos=["Dediquen un minuto a valorar su estancia en el Barceló Tenerife y, si quieren, mencionen la visita a San Blas. Su opinión ayuda a otros viajeros."],
                 cta_html=estrellas(resenas, "Valorar mi estancia en Tripadvisor", "#ffffff"), fondo="#1a1614", oscuro=True, centrado=True),
            dict(etiqueta="Pasen la voz", color="#ffe7a8",
                 titulo="¿Conocen a alguien que viene a Tenerife?",
                 parrafos=["Reenvíenle este correo o mándenle la visita por WhatsApp. Las mejores recomendaciones llegan de quien ya ha estado."],
                 cta_html=boton("Compartir por WhatsApp", wa, relleno="#ffffff", color="#a8492a", centrado=True), fondo="#a8492a", oscuro=True, centrado=True),
        ]
        texto = f"""¿No ven bien este correo? Ábranlo en el navegador:
{online}

FELIZ NAVIDAD DESDE SAN BLAS RESERVA AMBIENTAL

Estimados huéspedes y visitantes:

Todo el equipo de San Blas Reserva Ambiental les desea una feliz Navidad y un 2027 lleno de buenos paseos.

Nuestro regalo: el catálogo de especies de la Reserva. 82 plantas y animales, con su nombre canario. Funciona en el móvil, también sin conexión.
{catalogo}

¿AÚN NO NOS CONOCEN? SAN BLAS RESERVA AMBIENTAL
La roca de una erupción de hace 170.000 años, el cardonal-tabaibal y las huellas de los antiguos canarios, siempre con una persona guía.
- Visita completa (3 h): de martes a sábado, 9:30. Adultos 15 €, niños 8 €.
- Opción cómoda, solo interiores (1 h): martes, jueves y viernes, 11:30. 10 €.
Ver fechas y reservar: {ficha}

¿YA NOS VISITARON? CUÉNTENNOS QUÉ LES PARECIÓ
Dediquen un minuto a valorar su estancia en el Barceló Tenerife y, si quieren, mencionen la visita a San Blas.
Valorar mi estancia en Tripadvisor: {resenas}

PASEN LA VOZ
¿Conocen a alguien que viene a Tenerife? Reenvíenle este correo o mándenle la visita por WhatsApp.
{wa}

¡Feliz Navidad y próspero 2027!
El equipo de San Blas Reserva Ambiental
{CORREO} · +34 922 097 040 (teléfono o WhatsApp)

--
Si no quieren recibir más correos nuestros, respondan con el asunto BAJA.
"""
    else:
        t = dict(
            lang="en", title="Merry Christmas · San Blas Reserva Ambiental",
            asunto="🎄 A Christmas gift for you from San Blas",
            preheader="We hope to see you in 2027. And if you've already visited, tell us what you thought.",
            online_txt="Can't see this email properly?", online_link="Open it in your browser", online=online,
            alt="The San Blas dam between ignimbrite walls, under a golden star",
            kicker="Christmas 2026 &nbsp;&#10022;&nbsp; Season's greetings",
            h1="Merry Christmas from San Blas Reserva Ambiental",
            saludo="Dear guests and visitors,",
            intro=["Everyone at San Blas Reserva Ambiental wishes you a merry Christmas and a 2027 full of good walks.",
                   f'Our gift to you: the Reserve\'s <a href="{escape(catalogo)}" style="color:#2f6d9b;font-weight:bold;">species catalogue</a>. 82 plants and animals, with their Canarian names. It works on your phone, even offline.'],
            despedida="Merry Christmas and a happy 2027!", firma="The San Blas Reserva Ambiental team",
            tel="phone or WhatsApp", baja="UNSUBSCRIBE",
            baja_txt="To stop receiving our emails, reply with the subject UNSUBSCRIBE.",
        )
        b = [
            dict(etiqueta="Haven't visited yet?", color="#46602b",
                 titulo="San Blas Reserva Ambiental",
                 parrafos=["Rock from an eruption 170,000 years ago, the cardonal-tabaibal scrubland and the traces of the ancient Canarians, always with a guide.",
                           "<strong>Complete visit</strong> (3 h): Tuesday to Saturday, 9:30. Adults €15, children €8.<br>"
                           "<strong>The easy option</strong>, indoors only (1 h): Tuesday, Thursday and Friday, 11:30. €10."],
                 cta_html=boton("See dates and book", ficha), borde=False,
                 imagen=f"{IMG}/img_tour_walking_family.jpg", alt="A family walks with the guide along the ravine trail"),
            dict(etiqueta="Already visited?", color="#e2b850",
                 titulo="Tell us what you thought",
                 parrafos=["Take a minute to review your stay at Barceló Tenerife and, if you like, mention your visit to San Blas. Your review helps other travellers."],
                 cta_html=estrellas(resenas, "Review my stay on Tripadvisor", "#ffffff"), fondo="#1a1614", oscuro=True, centrado=True),
            dict(etiqueta="Spread the word", color="#ffe7a8",
                 titulo="Know someone coming to Tenerife?",
                 parrafos=["Forward them this email or send them the visit on WhatsApp. The best recommendations come from people who've been."],
                 cta_html=boton("Share on WhatsApp", wa, relleno="#ffffff", color="#a8492a", centrado=True), fondo="#a8492a", oscuro=True, centrado=True),
        ]
        texto = f"""Can't see this email properly? Open it in your browser:
{online}

MERRY CHRISTMAS FROM SAN BLAS RESERVA AMBIENTAL

Dear guests and visitors,

Everyone at San Blas Reserva Ambiental wishes you a merry Christmas and a 2027 full of good walks.

Our gift to you: the Reserve's species catalogue. 82 plants and animals, with their Canarian names. It works on your phone, even offline.
{catalogo}

HAVEN'T VISITED YET? SAN BLAS RESERVA AMBIENTAL
Rock from an eruption 170,000 years ago, the cardonal-tabaibal scrubland and the traces of the ancient Canarians, always with a guide.
- Complete visit (3 h): Tuesday to Saturday, 9:30. Adults €15, children €8.
- The easy option, indoors only (1 h): Tuesday, Thursday and Friday, 11:30. €10.
See dates and book: {ficha}

ALREADY VISITED? TELL US WHAT YOU THOUGHT
Take a minute to review your stay at Barceló Tenerife and, if you like, mention your visit to San Blas.
Review my stay on Tripadvisor: {resenas}

SPREAD THE WORD
Know someone coming to Tenerife? Forward them this email or send them the visit on WhatsApp.
{wa}

Merry Christmas and a happy 2027!
The San Blas Reserva Ambiental team
{CORREO} · +34 922 097 040 (phone or WhatsApp)

--
To stop receiving our emails, reply with the subject UNSUBSCRIBE.
"""
    t["bloques"] = b
    t["texto"] = texto
    guardar(RAIZ / "hotel" / "navidad-2026" / f"{lang}-v2", t)


# -------------------------------------------------------------- profesorado
def profesorado():
    camp = "navidad2026-profesorado-v2"
    materiales = utm("https://sanblasreservaambiental.org/materiales/", camp, "materiales")
    reservar = utm("https://sanblasreservaambiental.org/dossier/#reservar", camp, "reservar")
    dossier = utm("https://sanblasreservaambiental.org/dossier/", camp, "dossier")
    online = utm(f"{WEB}/profesorado/navidad-2026/es-v3.html", camp, "ver-online")
    compartir = (
        "mailto:?subject=" + quote("Una salida para tu grupo: San Blas Reserva Ambiental")
        + "&body=" + quote(
            "Hola:\n\nTe paso esto por si te interesa para tu grupo. San Blas Reserva Ambiental (San Miguel de Abona) "
            "hace visitas guiadas para 3º de Primaria a Bachillerato y FP, y tiene materiales gratuitos para el aula:\n"
            "https://sanblasreservaambiental.org/materiales/\n\nInformación y reservas para 2027:\n"
            "https://sanblasreservaambiental.org/dossier/\n")
    )
    alta = "mailto:" + CORREO + "?subject=" + quote("Abonarme a novedades educativas")
    t = dict(
        lang="es", title="Feliz Navidad · San Blas Reserva Ambiental",
        asunto="🎄 Gracias por este curso: materiales gratis y fechas para 2027",
        preheader="Gracias por un curso de descubrimientos. Materiales nuevos y fechas para 2027.",
        online_txt="¿No ven bien este correo?", online_link="Ábranlo en el navegador", online=online,
        alt="La presa de San Blas entre paredes de ignimbrita, bajo una estrella dorada",
        kicker="Navidad 2026 &nbsp;&#10022;&nbsp; Felices fiestas",
        h1="Feliz Navidad desde San Blas Reserva Ambiental",
        saludo="Estimada comunidad educativa:",
        intro=["Todo el equipo de San Blas Reserva Ambiental les desea una feliz Navidad y un 2027 lleno de buenas preguntas.",
               "Gracias a los 43 grupos escolares y a los más de 2.300 alumnos y alumnas que eligieron San Blas el curso pasado para aprender fuera del aula."],
        despedida="¡Feliz Navidad y próspero 2027!", firma="El equipo de San Blas Reserva Ambiental",
        tel="teléfono o WhatsApp", baja="BAJA",
        baja_txt="Si no quieren recibir más correos nuestros, respondan con el asunto BAJA.",
    )
    t["bloques"] = [
        dict(etiqueta="Nuevo este otoño · Gratis", color="#46602b",
             titulo="Materiales para antes, durante y después de la visita",
             parrafos=["Guías de campo de plantas, vertebrados e insectos en cinco idiomas, el catálogo de 82 especies y la guía de geología, que funcionan sin conexión. "
                       "También dossieres de fuentes para ESO y Bachillerato y los cuadernos pre-visita y post-visita. "
                       "Todo adaptado por niveles y en Word para editarlo."],
             cta_html=boton("Ver los materiales", materiales, relleno="#46602b"), borde=False,
             imagen=f"{IMG}/navidad-2026/guias-campo.jpg", alt="Portadas de las guías de campo de plantas, vertebrados e insectos"),
        dict(etiqueta="Curso 2026–2027", color="#a8492a",
             titulo="¿Incluimos San Blas en su programación de 2027?",
             parrafos=["Visita guiada de 2,5 a 3 h, de 3º de Primaria a Bachillerato y FP, para grupos de 20 a 100. "
                       "Alumnado de Tenerife: 10 €; no residente: 22,50 €; profesorado acompañante: gratis.",
                       f'Cuéntennos el centro, los cursos, el número aproximado de alumnos y dos o tres fechas posibles. <a href="{escape(dossier)}" style="color:#2f6d9b;">Dossier de la visita</a>.'],
             cta_html=boton("Solicitar una fecha", reservar)),
        dict(etiqueta="¿Ya vinieron con su grupo?", color="#e2b850",
             titulo="Su opinión nos ayuda a llegar a más centros",
             parrafos=["Valorar la visita les llevará un minuto. Así otros docentes sabrán qué pueden esperar."],
             cta_html=estrellas(RESENAS, "Valorar la visita", "#ffffff"), fondo="#1a1614", oscuro=True, centrado=True),
        dict(etiqueta="Pasen la voz", color="#ffe7a8",
             titulo="¿Algún compañero o compañera planea salidas?",
             parrafos=["Reenvíenle este correo o mándenle la información con un clic. "
                       f'Si quiere recibir nuestras novedades, que nos escriba <a href="{escape(alta)}" style="color:#ffffff;font-weight:bold;">con el asunto «Abonarme a novedades educativas»</a>.'],
             cta_html=boton("Enviar a un compañero", compartir, relleno="#ffffff", color="#a8492a", centrado=True), fondo="#a8492a", oscuro=True, centrado=True),
    ]
    t["texto"] = f"""¿No ven bien este correo? Ábranlo en el navegador:
{online}

FELIZ NAVIDAD DESDE SAN BLAS RESERVA AMBIENTAL

Estimada comunidad educativa:

Todo el equipo de San Blas Reserva Ambiental les desea una feliz Navidad y un 2027 lleno de buenas preguntas.

Gracias a los 43 grupos escolares y a los más de 2.300 alumnos y alumnas que eligieron San Blas el curso pasado para aprender fuera del aula.

NUEVO ESTE OTOÑO · GRATIS
Materiales para antes, durante y después de la visita: guías de campo de plantas, vertebrados e insectos en cinco idiomas, el catálogo de 82 especies y la guía de geología, que funcionan sin conexión. También dossieres de fuentes para ESO y Bachillerato y los cuadernos pre-visita y post-visita. Todo adaptado por niveles y en Word para editarlo.
Ver los materiales: {materiales}

¿INCLUIMOS SAN BLAS EN SU PROGRAMACIÓN DE 2027?
Visita guiada de 2,5 a 3 h, de 3º de Primaria a Bachillerato y FP, para grupos de 20 a 100. Alumnado de Tenerife: 10 €; no residente: 22,50 €; profesorado acompañante: gratis.
Cuéntennos el centro, los cursos, el número aproximado de alumnos y dos o tres fechas posibles.
Solicitar una fecha: {reservar}
Dossier de la visita: {dossier}

¿YA VINIERON CON SU GRUPO?
Valorar la visita les llevará un minuto. Así otros docentes sabrán qué pueden esperar.
Valorar la visita: {RESENAS}

PASEN LA VOZ
¿Algún compañero o compañera planea salidas? Reenvíenle este correo. Si quiere recibir nuestras novedades, que nos escriba a {CORREO} con el asunto «Abonarme a novedades educativas».

¡Feliz Navidad y próspero 2027!
El equipo de San Blas Reserva Ambiental
{CORREO} · +34 922 097 040 (teléfono o WhatsApp)

--
Si no quieren recibir más correos nuestros, respondan con el asunto BAJA.
"""
    guardar(RAIZ / "profesorado" / "navidad-2026" / "es-v3", t)


if __name__ == "__main__":
    huespedes("es")
    huespedes("en")
    profesorado()
