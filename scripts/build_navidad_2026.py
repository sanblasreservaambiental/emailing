# Genera el correo de Navidad 2026 para clientes del hotel (huéspedes y visitantes):
# HTML, texto plano y .eml en español e inglés.
# Uso, desde la raíz del repositorio: python scripts/build_navidad_2026.py
# Escribe hotel/navidad-2026/{es,en}.{html,txt,eml}. No envía nada.
import re, json
from pathlib import Path
from urllib.parse import quote
from email.message import EmailMessage
from email.policy import SMTP

M = "https://sanblasreservaambiental.org/materiales/"
ROOT = Path(__file__).resolve().parents[1]
WEB = "https://emailing.sanblasreservaambiental.org/"
BASE = WEB + "hotel/navidad-2026/"
IMG = WEB + "assets/img/navidad-2026/"
CAMP = "navidad2026-clientes"
MAIL = "tenerife.ambiental-res@barcelo.com"

def u(url, contenido, idioma):
    if "sanblasreservaambiental.org" not in url:
        return url
    base, _, ancla = url.partition("#")
    sep = "&" if "?" in base else "?"
    r = f"{base}{sep}utm_source=email&utm_medium=email&utm_campaign={CAMP}&utm_content={contenido}-{idioma}"
    return r + ("#" + ancla if ancla else "")

def h(url):
    return url.replace("&", "&amp;")

def mailto(asunto, cuerpo=""):
    s = f"mailto:{MAIL}?subject={quote(asunto)}"
    if cuerpo:
        s += f"&body={quote(cuerpo)}"
    return s

# Paleta y tipografías: las mismas del correo de profesorado
BASALTO="#1a1614"; IGN="#eee3c9"; ALM="#a8492a"; TAB="#5d7a3a"; TABC="#e1efd4"
CIELO="#2f6d9b"; CIELOC="#dceff2"; SUAVE="#574c43"; LINEA="#d8ccb4"; ORO="#e2b850"
SANS="Arial,Helvetica,sans-serif"; SERIF="Georgia,'Times New Roman',serif"
P = "margin:0 0 16px;"

I = {
 "cabecera": IMG + "cabecera.jpg",
 "barranco": IMG + "barranco.jpg",
 "logo": WEB + "assets/img/logo-blanco.png",
 "guias": IMG + "guias-campo.jpg",
 "tabaiba": IMG + "tabaiba-dulce.jpg",
 "geologia": IMG + "guia-geologia.jpg",
 "mono": IMG + "monograma-gd.png",
}
FOTO_TABAIBA = "https://www.inaturalist.org/photos/131279577"
INAT = "https://www.inaturalist.org/projects/san-blas-reserva-ambiental"

# ---------------------------------------------------------------- textos
T = {
"es": dict(
 online_url = BASE + "es.html",
 asunto = "Feliz Navidad desde San Blas, la reserva natural del sur de Tenerife",
 pre = "Un barranco que guarda una erupción de hace 170.000 años, a los antiguos canarios y el cardonal-tabaibal. Y guías gratis en cinco idiomas para descubrirlo.",
 titulo_doc = "Feliz Navidad 2026 · San Blas Reserva Ambiental",
 ver = "¿No ven bien este correo?", ver_enlace = "Ábranlo en el navegador",
 alt_cab = "La presa de San Blas entre paredes de ignimbrita, bajo una estrella dorada",
 antetitulo = "Navidad 2026 &nbsp;&#10022;&nbsp; Felices fiestas",
 h1 = "Feliz Navidad desde el barranco de San Blas",
 sub = "Un rincón del sur de Tenerife donde la naturaleza y la historia de Canarias se recorren a pie.",
 saludo = "Estimados huéspedes y visitantes:",
 intro = [
  "En nombre de todo el equipo de San Blas Reserva Ambiental, les deseamos una feliz Navidad y un 2027 lleno de buenos paseos.",
  "Tanto si ya recorrieron el barranco como si todavía lo tienen pendiente, queremos contarles qué hace especial este rincón de San Miguel de Abona y compartir con ustedes lo que preparamos este otoño para disfrutarlo todavía más.",
 ],
 s1_ante = "Naturaleza y patrimonio canario",
 s1_tit = "Un barranco que cuenta la historia de Canarias",
 alt_barranco = "Un grupo recorre el sendero entre las paredes de ignimbrita del barranco de San Blas",
 s1_intro = "En un paseo corto, el barranco de San Blas reúne mucho de lo que hace única a Tenerife:",
 pasos = [
  ("La tierra", "paredes de ignimbrita, la roca que dejó una gran erupción hace unos 170.000 años, con capas de pómez y basalto que se leen como las páginas de un libro."),
  ("La vida", "el cardonal-tabaibal, el paisaje de plantas que vive con muy poca agua, y los animales que lo habitan: el lagarto, el perenquén y aves como el cernícalo."),
  ("La gente", "las cuevas y los restos arqueológicos de los antiguos canarios, y la presa y los eres que cuentan cómo los agricultores del sur aprovecharon cada gota de agua."),
 ],
 s1_cierre = "En la Reserva encontrarán además el Centro de Interpretación, el Museo y el Túnel de la Experiencia Histórica, y un sendero de unos 2 km de dificultad fácil.",
 s2_ante = "Gratis y en cinco idiomas",
 s2_tit = "Lleven San Blas en el bolsillo",
 alt_guias = "Portadas de las guías de campo de plantas, vertebrados e insectos de San Blas",
 g_tit = "Guías de campo: plantas, vertebrados e insectos",
 g_txt = "Tres láminas de dos páginas para reconocer en el sendero las plantas del cardonal-tabaibal; el lagarto, el perenquén, el conejo y las aves que se ven de día; y los insectos de la Reserva. Con fotos de iNaturalist y un código QR que lleva al catálogo de especies. En español, inglés, alemán, neerlandés y francés.",
 g_bot = ("Plantas", "Vertebrados", "Insectos"), g_idioma = "es",
 g_otros = "Otros idiomas: English, Deutsch, Nederlands, Français",
 c_tit = "Catálogo de especies",
 c_txt = "82 especies de la Reserva y su entorno, con su nombre canario, cuáles son endémicas (y de qué islas) y su estado de conservación. Se guarda en el móvil para usarlo sin conexión durante el paseo. En español, inglés y alemán.",
 c_bot = "Abrir el catálogo", c_lang = "",
 alt_tabaiba = "Tabaiba dulce, una de las plantas del cardonal-tabaibal",
 foto_tabaiba = "Foto: tabaiba dulce · CC0 · iNaturalist",
 geo_tit = "Guía de geología",
 geo_txt = "17 fichas para leer las paredes del barranco: la ignimbrita de El Abrigo, la pómez, el basalto y la costa. Con sus fuentes citadas y también disponible sin conexión.",
 geo_bot = "Abrir la guía",
 alt_geo = "Lámina de la guía de geología: capas de basalto, pómez e ignimbrita",
 geo_pie = "Lámina dibujada para la guía",
 inat_tit = "Su mirada también cuenta",
 inat_txt = "Si fotografían una planta, un insecto o un ave durante su visita, pueden compartirla en iNaturalist. El catálogo de la Reserva crece con las observaciones de quienes la visitan.",
 inat_bot = "Ver el proyecto en iNaturalist",
 v_ante = "2027",
 v_tit = "Vengan a conocernos",
 v_intro = "Dos formas de descubrir San Blas, siempre con una persona guía:",
 mod = [
  ("La visita completa", "Paseo por el barranco + Centro de Interpretación, Museo y Túnel", "De martes a sábado, 09:30", "3 h", "Adultos 15 € · niños (3–11) 8 €"),
  ("La opción cómoda", "Solo interiores: Centro de Interpretación, Museo y Túnel", "Martes, jueves y viernes, 11:30", "1 h", "10 € por entrada"),
 ],
 l_horario = "Horario", l_dur = "Duración", l_precio = "Precio para huéspedes",
 v_notas = "Plazas limitadas: reserven con antelación. Punto de encuentro: mostrador de la Reserva, en la planta 2 del hotel. Visitas garantizadas en español e inglés. Para la visita completa, calzado cómodo, agua y protección solar. Tarifas para no huéspedes y fechas disponibles, en la ficha de la actividad.",
 v_bot = "Ver la actividad y reservar", ficha_url = "https://emailing.sanblasreservaambiental.org/hotel/es/",
 v_otros = "También pueden reservar en la recepción del hotel (desde la habitación, marquen el 3) o directamente con la Reserva:",
 tel_txt = "(teléfono o", wa = "WhatsApp",
 despedida = "Gracias por interesarse por este pedazo de Canarias. Que estas fiestas les traigan descanso y buena compañía, y que 2027 nos encuentre en el barranco.",
 felicita = "¡Feliz Navidad y próspero 2027!",
 firma = "El equipo de San Blas Reserva Ambiental",
 pie_lugar = "San Blas Reserva Ambiental, San Miguel de Abona, Tenerife.",
 lema = "Aprender del territorio. Escuchar su memoria. Compartirla entre generaciones.",
 baja_pre = "Si no quieren recibir más correos nuestros, respondan a este mensaje con la palabra",
 baja = "BAJA",
 creditos = "Foto de la tabaiba dulce: CC0, vía iNaturalist. Guías de campo con fotos de iNaturalist; autoría y licencia en cada guía.",
 gd_title = "Diseño: Gofio Design",
 txt_ver = "¿No ven bien este correo? Ábranlo en el navegador:",
 txt_guias = "Plantas", txt_vert = "Vertebrados", txt_ins = "Insectos", txt_otros = "Otros idiomas",
 txt_contacto = "Contacto",
),
"en": dict(
 online_url = BASE + "en.html",
 asunto = "Season's greetings from San Blas, the nature reserve in the south of Tenerife",
 pre = "A ravine that holds a 170,000-year-old eruption, the ancient Canarians and the cardón-tabaiba scrub. Plus free field guides in five languages to discover it.",
 titulo_doc = "Season's greetings 2026 · San Blas Environmental Reserve",
 ver = "Can't see this email properly?", ver_enlace = "Open it in your browser",
 alt_cab = "The San Blas dam between ignimbrite walls, under a golden star",
 antetitulo = "Christmas 2026 &nbsp;&#10022;&nbsp; Season's greetings",
 h1 = "Merry Christmas from the San Blas ravine",
 sub = "A corner of southern Tenerife where you can walk through the nature and history of the Canary Islands.",
 saludo = "Dear guests and visitors,",
 intro = [
  "On behalf of the whole team at San Blas Reserva Ambiental, we wish you a merry Christmas and a 2027 full of good walks.",
  "Whether you have already explored the ravine or it is still on your list, we would like to tell you what makes this corner of San Miguel de Abona special, and share what we prepared this autumn to help you enjoy it even more.",
 ],
 s1_ante = "Canarian nature and heritage",
 s1_tit = "A ravine that tells the story of the Canary Islands",
 alt_barranco = "A group walks the path between the ignimbrite walls of the San Blas ravine",
 s1_intro = "On a short walk, the San Blas ravine brings together much of what makes Tenerife unique:",
 pasos = [
  ("The land", "walls of ignimbrite, the rock left by a huge eruption some 170,000 years ago, with layers of pumice and basalt you can read like the pages of a book."),
  ("The life", "the cardón-tabaiba scrub, a plant landscape that thrives on very little water, and the animals that live in it: the lizard, the gecko and birds such as the kestrel."),
  ("The people", "caves and archaeological remains of the ancient Canarians, and the dam and wells (<em>eres</em>) that show how farmers in the dry south made the most of every drop of water."),
 ],
 s1_cierre = "The Reserve also has an Interpretation Centre, a Museum and the Historical Experience Tunnel, and an easy trail of about 2 km.",
 s2_ante = "Free, in five languages",
 s2_tit = "Take San Blas in your pocket",
 alt_guias = "Covers of the San Blas field guides to plants, vertebrates and insects",
 g_tit = "Field guides: plants, vertebrates and insects",
 g_txt = "Three two-page sheets to identify along the trail the plants of the cardón-tabaiba scrub; the lizard, the gecko, the rabbit and the birds you can see by day; and the Reserve's insects. With photos from iNaturalist and a QR code that opens the species catalogue. In English, Spanish, German, Dutch and French.",
 g_bot = ("Plants", "Vertebrates", "Insects"), g_idioma = "en",
 g_otros = "Other languages: Español, Deutsch, Nederlands, Français",
 c_tit = "Species catalogue",
 c_txt = "82 species of the Reserve and its surroundings, with their Canarian names, which are endemic (and to which islands) and their conservation status. Save it on your phone and use it offline on the trail. In English, Spanish and German.",
 c_bot = "Open the catalogue", c_lang = "?lang=en",
 alt_tabaiba = "Sweet tabaiba, one of the plants of the cardón-tabaiba scrub",
 foto_tabaiba = "Photo: sweet tabaiba · CC0 · iNaturalist",
 geo_tit = "Geology guide",
 geo_txt = "17 cards to read the ravine walls: the El Abrigo ignimbrite, pumice, basalt and the coast. With cited sources and available offline. In Spanish.",
 geo_bot = "Open the guide",
 alt_geo = "Illustration from the geology guide: layers of basalt, pumice and ignimbrite",
 geo_pie = "Illustration drawn for the guide",
 inat_tit = "What you see matters too",
 inat_txt = "If you photograph a plant, an insect or a bird during your visit, you can share it on iNaturalist. The Reserve's catalogue grows with the observations of the people who visit.",
 inat_bot = "See the project on iNaturalist",
 v_ante = "2027",
 v_tit = "Come and visit us",
 v_intro = "Two ways to discover San Blas, always with a guide:",
 mod = [
  ("The complete visit", "Walk through the ravine + Interpretation Centre, Museum and Tunnel", "Tuesday to Saturday, 09:30", "3 hours", "Adults €15 · children (3–11) €8"),
  ("The comfortable option", "Indoors only: Interpretation Centre, Museum and Tunnel", "Tuesday, Thursday and Friday, 11:30", "1 hour", "€10 per ticket"),
 ],
 l_horario = "Schedule", l_dur = "Duration", l_precio = "Hotel guest price",
 v_notas = "Limited places: please book in advance. Meeting point: the Reserve desk on floor 2 of the hotel. Guided visits guaranteed in English and Spanish. For the complete visit, bring comfortable footwear, water and sun protection. Rates for non-guests and available dates are on the activity page.",
 v_bot = "See the activity and book", ficha_url = "https://emailing.sanblasreservaambiental.org/hotel/",
 v_otros = "You can also book at hotel reception (dial 3 from your room) or directly with the Reserve:",
 tel_txt = "(phone or", wa = "WhatsApp",
 despedida = "Thank you for your interest in this little piece of the Canary Islands. We hope the holidays bring you rest and good company, and that 2027 brings you to the ravine.",
 felicita = "Merry Christmas and a happy 2027!",
 firma = "The San Blas Reserva Ambiental team",
 pie_lugar = "San Blas Reserva Ambiental, San Miguel de Abona, Tenerife (Canary Islands, Spain).",
 lema = "Learning from the land. Listening to its memory. Sharing it across generations.",
 baja_pre = "If you no longer wish to receive our emails, reply to this message with the word",
 baja = "UNSUBSCRIBE",
 creditos = "Sweet tabaiba photo: CC0, via iNaturalist. Field guides use iNaturalist photos; author and licence in each guide.",
 gd_title = "Design: Gofio Design",
 txt_ver = "Can't see this email properly? Open it in your browser:",
 txt_guias = "Plants", txt_vert = "Vertebrates", txt_ins = "Insects", txt_otros = "Other languages",
 txt_contacto = "Contact",
),
}

# ---------------------------------------------------------------- piezas
def boton(texto, href, fondo, color):
    return f'''<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>
<td align="center" bgcolor="{fondo}" style="border-radius:999px;background:{fondo};mso-padding-alt:14px 28px;"><a href="{h(href)}" style="display:inline-block;padding:14px 28px;font-family:{SANS};font-size:16px;line-height:20px;font-weight:bold;color:{color};text-decoration:none;border-radius:999px;">{texto}</a></td>
</tr></table>'''

def boton_peq(texto, href):
    return f'<td class="bp" style="padding:0 8px 8px 0;"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="#ffffff" style="border:2px solid {BASALTO};border-radius:999px;mso-padding-alt:7px 16px;"><a href="{h(href)}" style="display:inline-block;padding:7px 16px;font-family:{SANS};font-size:14px;line-height:18px;font-weight:bold;color:{BASALTO};text-decoration:none;">{texto}</a></td></tr></table></td>'

def botones_peq(*pares):
    return '<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>' + ''.join(boton_peq(t, l) for t, l in pares) + '</tr></table>'

def titulo_sec(ante, titulo, color=ALM):
    return f'''<p style="margin:0 0 6px;font-family:{SANS};font-size:13px;line-height:18px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:{color};">{ante}</p>
<h2 class="h2" style="margin:0 0 14px;font-family:{SANS};font-size:24px;line-height:30px;font-weight:bold;color:{BASALTO};">{titulo}</h2>'''

SEP = f'''<tr><td align="center" style="padding:30px 40px 0;font-family:{SERIF};font-size:16px;line-height:16px;color:#c99a2e;" aria-hidden="true">&#8212;&#8212;&nbsp;&nbsp;&#10022;&nbsp;&nbsp;&#8212;&#8212;</td></tr>'''

def paso(titulo, texto, color):
    return f'''<tr><td valign="top" width="14" style="padding:4px 0 18px;"><div style="width:10px;height:10px;border-radius:5px;background:{color};margin-top:6px;font-size:0;line-height:0;">&nbsp;</div></td>
<td valign="top" style="padding:0 0 18px 12px;font-family:{SERIF};font-size:16px;line-height:25px;color:{BASALTO};"><span style="font-family:{SANS};font-weight:bold;">{titulo}:</span> {texto}</td></tr>'''

def generar(lg):
    t = T[lg]
    gi = t["g_idioma"]
    L = {
     "online": u(t["online_url"], "ver-online", lg),
     "plantas": u(M + f"guias/guia-plantas-san-blas-{gi}.pdf", "guia-plantas", lg),
     "vertebrados": u(M + f"guias/guia-vertebrados-san-blas-{gi}.pdf", "guia-vertebrados", lg),
     "insectos": u(M + f"guias/guia-insectos-san-blas-{gi}.pdf", "guia-insectos", lg),
     "guias": u(M + "#guias", "guias-idiomas", lg),
     "catalogo": u(M + "catalogo/" + t["c_lang"], "catalogo", lg),
     "geologia": u(M + "geologia/", "geologia", lg),
     "ficha": u(t["ficha_url"], "boton-reservar", lg),
     "baja": mailto(t["baja"], t["baja"]),
     "correo": f"mailto:{MAIL}",
     "tel": "tel:+34922097040",
     "wa": "https://wa.me/34922097040",
     "gd": "https://gofiodesign.eu/",
    }
    def mod_html(m):
        nombre, que, hor, dur, precio = m
        fila = lambda et, val: f'<tr><td valign="top" style="padding:4px 10px 4px 0;font-family:{SANS};font-size:13px;line-height:19px;color:{IGN};white-space:nowrap;">{et}</td><td valign="top" style="padding:4px 0;font-family:{SANS};font-size:15px;line-height:19px;font-weight:bold;color:#ffffff;">{val}</td></tr>'
        return f'''<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top:1px solid #4a403a;margin:0 0 14px;"><tr><td style="padding:12px 0 0;">
<p style="margin:0 0 2px;font-family:{SANS};font-size:17px;line-height:22px;font-weight:bold;color:{ORO};">{nombre}</p>
<p style="margin:0 0 8px;font-family:{SERIF};font-size:14px;line-height:21px;color:{IGN};">{que}</p>
<table role="presentation" cellpadding="0" cellspacing="0" border="0">{fila(t["l_horario"], hor)}{fila(t["l_dur"], dur)}{fila(t["l_precio"], precio)}</table>
</td></tr></table>'''
    mods_html = "".join(mod_html(m) for m in t["mod"])
    colores = [ORO, TAB, ALM]
    pasos_html = "".join(paso(a, b, c) for (a, b), c in zip(t["pasos"], colores))
    intro_html = "".join(f'<p style="{P}">{p}</p>' for p in t["intro"][:-1]) + f'<p style="margin:0;">{t["intro"][-1]}</p>'

    html = f'''<!doctype html>
<html lang="{lg}" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex, nofollow">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="x-apple-disable-message-reformatting">
<meta name="format-detection" content="telephone=no, date=no, address=no, email=no">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<title>{t["titulo_doc"]}</title>
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml></noscript><![endif]-->
<style>
  body {{ margin:0; padding:0; background:{IGN}; -webkit-text-size-adjust:100%; }}
  a {{ color:{CIELO}; }}
  img {{ -ms-interpolation-mode:bicubic; }}
  @media (max-width:620px) {{
    .contenedor {{ width:100% !important; }}
    .pad {{ padding-left:22px !important; padding-right:22px !important; }}
    .col {{ display:block !important; width:100% !important; padding-left:0 !important; padding-right:0 !important; }}
    .col-img img {{ max-width:100% !important; }}
    .bp {{ display:inline-block !important; }}
    .h1 {{ font-size:29px !important; line-height:35px !important; }}
    .h2 {{ font-size:22px !important; line-height:28px !important; }}
    .texto {{ font-size:17px !important; line-height:27px !important; }}
  }}
</style>
</head>
<body style="margin:0;padding:0;background:{IGN};">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;mso-hide:all;color:{IGN};">{t["pre"]}{"&#847;&zwnj;&nbsp;" * 40}</div>

<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{IGN};">
<tr><td align="center" style="padding:12px 8px 28px;">
<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td><![endif]-->

  <!-- Ver online -->
  <table role="presentation" class="contenedor" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;">
    <tr><td class="pad" align="center" style="padding:6px 24px 14px;font-family:{SANS};font-size:13px;line-height:18px;color:{SUAVE};">
      {t["ver"]} <a href="{h(L['online'])}" style="color:{BASALTO};font-weight:bold;">{t["ver_enlace"]}</a>
    </td></tr>
  </table>

  <table role="presentation" class="contenedor" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#ffffff;">

    <!-- Cabecera -->
    <tr><td bgcolor="{BASALTO}" style="background:{BASALTO};">
      <img src="{I['cabecera']}" width="600" height="320" alt="{t['alt_cab']}" style="display:block;width:100%;max-width:600px;height:auto;border:0;">
    </td></tr>
    <tr><td class="pad" bgcolor="{BASALTO}" style="background:{BASALTO};padding:8px 40px 36px;">
      <img src="{I['logo']}" width="80" alt="San Blas Reserva Ambiental, Tenerife" style="display:block;border:0;margin:0 0 22px;">
      <p style="margin:0 0 10px;font-family:{SANS};font-size:13px;line-height:18px;font-weight:bold;letter-spacing:1.5px;text-transform:uppercase;color:{ORO};">{t["antetitulo"]}</p>
      <h1 class="h1" style="margin:0 0 14px;font-family:{SANS};font-size:34px;line-height:40px;font-weight:bold;color:#ffffff;">{t["h1"]}</h1>
      <p style="margin:0;font-family:{SERIF};font-size:17px;line-height:26px;color:{IGN};">{t["sub"]}</p>
    </td></tr>
    <tr><td height="4" bgcolor="{ALM}" style="height:4px;line-height:4px;font-size:4px;background:{ALM};">&nbsp;</td></tr>

    <!-- Felicitación -->
    <tr><td class="pad texto" style="padding:38px 40px 0;font-family:{SERIF};font-size:17px;line-height:27px;color:{BASALTO};">
      <p style="margin:0 0 16px;font-family:{SANS};font-size:19px;font-weight:bold;">{t["saludo"]}</p>
      {intro_html}
    </td></tr>

{SEP}

    <!-- Naturaleza y patrimonio -->
    <tr><td class="pad" style="padding:26px 40px 0;">
      {titulo_sec(t["s1_ante"], t["s1_tit"], "#46602b")}
    </td></tr>
    <tr><td class="pad" style="padding:4px 40px 0;">
      <img src="{I['barranco']}" width="520" alt="{t['alt_barranco']}" style="display:block;width:100%;max-width:520px;height:auto;border:0;border-radius:8px;">
    </td></tr>
    <tr><td class="pad texto" style="padding:20px 40px 0;font-family:{SERIF};font-size:17px;line-height:27px;color:{BASALTO};">
      <p style="margin:0 0 20px;">{t["s1_intro"]}</p>
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{pasos_html}</table>
      <p style="margin:2px 0 0;">{t["s1_cierre"]}</p>
    </td></tr>

{SEP}

    <!-- Guías, catálogo y geología -->
    <tr><td class="pad" style="padding:26px 40px 0;">
      {titulo_sec(t["s2_ante"], t["s2_tit"])}
    </td></tr>
    <tr><td class="pad" style="padding:4px 40px 0;">
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border:1px solid {LINEA};border-radius:8px;">
        <tr><td style="padding:0;">
          <a href="{h(L['guias'])}"><img src="{I['guias']}" width="518" alt="{t['alt_guias']}" style="display:block;width:100%;max-width:518px;height:auto;border:0;border-radius:8px 8px 0 0;"></a>
        </td></tr>
        <tr><td style="padding:20px 22px 14px;font-family:{SERIF};font-size:16px;line-height:25px;color:{BASALTO};">
          <p style="margin:0 0 6px;font-family:{SANS};font-size:19px;line-height:24px;font-weight:bold;">{t["g_tit"]}</p>
          <p style="margin:0 0 14px;">{t["g_txt"]}</p>
          {botones_peq((t["g_bot"][0], L['plantas']), (t["g_bot"][1], L['vertebrados']), (t["g_bot"][2], L['insectos']))}
          <p style="margin:4px 0 0;font-family:{SANS};font-size:14px;"><a href="{h(L['guias'])}" style="color:{CIELO};font-weight:bold;">{t["g_otros"]}</a></p>
        </td></tr>
      </table>
    </td></tr>
    <tr><td class="pad" style="padding:20px 40px 0;">
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
        <tr>
          <td class="col" width="50%" valign="top" style="padding:0 10px 20px 0;">
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border:1px solid {LINEA};border-radius:8px;">
              <tr><td class="col-img" style="padding:0;"><a href="{h(L['catalogo'])}"><img src="{I['tabaiba']}" width="248" alt="{t['alt_tabaiba']}" style="display:block;width:100%;max-width:248px;height:auto;border:0;border-radius:8px 8px 0 0;"></a></td></tr>
              <tr><td style="padding:6px 16px 0;font-family:{SANS};font-size:11px;line-height:15px;color:{SUAVE};"><a href="{FOTO_TABAIBA}" style="color:{SUAVE};">{t["foto_tabaiba"]}</a></td></tr>
              <tr><td style="padding:12px 16px 14px;font-family:{SERIF};font-size:15px;line-height:23px;color:{BASALTO};">
                <p style="margin:0 0 6px;font-family:{SANS};font-size:18px;line-height:23px;font-weight:bold;">{t["c_tit"]}</p>
                <p style="margin:0 0 14px;">{t["c_txt"]}</p>
                {botones_peq((t["c_bot"], L['catalogo']))}
              </td></tr>
            </table>
          </td>
          <td class="col" width="50%" valign="top" style="padding:0 0 20px 10px;">
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border:1px solid {LINEA};border-radius:8px;">
              <tr><td class="col-img" style="padding:0;"><a href="{h(L['geologia'])}"><img src="{I['geologia']}" width="248" alt="{t['alt_geo']}" style="display:block;width:100%;max-width:248px;height:auto;border:0;border-radius:8px 8px 0 0;"></a></td></tr>
              <tr><td style="padding:6px 16px 0;font-family:{SANS};font-size:11px;line-height:15px;color:{SUAVE};">{t["geo_pie"]}</td></tr>
              <tr><td style="padding:12px 16px 14px;font-family:{SERIF};font-size:15px;line-height:23px;color:{BASALTO};">
                <p style="margin:0 0 6px;font-family:{SANS};font-size:18px;line-height:23px;font-weight:bold;">{t["geo_tit"]}</p>
                <p style="margin:0 0 14px;">{t["geo_txt"]}</p>
                {botones_peq((t["geo_bot"], L['geologia']))}
              </td></tr>
            </table>
          </td>
        </tr>
      </table>
    </td></tr>

    <!-- iNaturalist -->
    <tr><td class="pad" style="padding:0 40px 0;">
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{TABC}" style="background:{TABC};border-radius:8px;">
        <tr><td style="padding:22px 24px 16px;font-family:{SERIF};font-size:15px;line-height:23px;color:{BASALTO};">
          <p style="margin:0 0 6px;font-family:{SANS};font-size:18px;line-height:23px;font-weight:bold;color:#46602b;">&#10022; {t["inat_tit"]}</p>
          <p style="margin:0 0 14px;">{t["inat_txt"]}</p>
          {botones_peq((t["inat_bot"], INAT))}
        </td></tr>
      </table>
    </td></tr>

{SEP}

    <!-- Visita 2027 (datos pendientes) -->
    <tr><td class="pad" style="padding:26px 40px 0;">
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{BASALTO}" style="background:{BASALTO};border-radius:8px;">
        <tr><td style="padding:26px 26px 28px;font-family:{SANS};color:{IGN};">
          <p style="margin:0 0 6px;font-size:13px;line-height:18px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:{ORO};">{t["v_ante"]}</p>
          <p style="margin:0 0 14px;font-size:21px;line-height:27px;font-weight:bold;color:#ffffff;">{t["v_tit"]}</p>
          <p style="margin:0 0 16px;font-family:{SERIF};font-size:16px;line-height:24px;">{t["v_intro"]}</p>
          {mods_html}
          <p style="margin:4px 0 20px;font-family:{SERIF};font-size:14px;line-height:22px;color:{IGN};">{t["v_notas"]}</p>
          {boton(t["v_bot"], L['ficha'], ORO, BASALTO)}
          <p style="margin:20px 0 0;font-family:{SERIF};font-size:15px;line-height:23px;">{t["v_otros"]}</p>
          <p style="margin:8px 0 0;font-size:15px;line-height:24px;">
            <a href="{L['correo']}" style="color:#ffffff;font-weight:bold;text-decoration:none;">{MAIL}</a><br>
            <a href="{L['tel']}" style="color:#ffffff;font-weight:bold;text-decoration:none;">+34 922 097 040</a> <span style="color:{IGN};">{t["tel_txt"]} </span><a href="{L['wa']}" style="color:{IGN};">{t["wa"]}</a><span style="color:{IGN};">)</span>
          </p>
        </td></tr>
      </table>
    </td></tr>

    <!-- Despedida -->
    <tr><td class="pad texto" style="padding:34px 40px 40px;font-family:{SERIF};font-size:17px;line-height:27px;color:{BASALTO};">
      <p style="{P}">{t["despedida"]}</p>
      <p style="margin:0;">{t["felicita"]}<br><span style="font-family:{SANS};font-size:15px;font-weight:bold;">{t["firma"]}</span></p>
    </td></tr>
  </table>

  <!-- Pie -->
  <table role="presentation" class="contenedor" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;">
    <tr><td class="pad" align="center" style="padding:22px 30px 0;font-family:{SANS};font-size:12px;line-height:18px;color:{SUAVE};">
      {t["pie_lugar"]}<br>
      {t["lema"]}<br><br>
      {t["baja_pre"]} <a href="{h(L['baja'])}" style="color:{SUAVE};font-weight:bold;">{t["baja"]}</a>.<br>
      {t["creditos"]}
    </td></tr>
    <tr><td align="center" style="padding:16px 0 0;">
      <a href="{L['gd']}" title="{t['gd_title']}"><img src="{I['mono']}" width="20" height="20" alt="Gofio Design" style="display:block;border:0;width:20px;height:20px;"></a>
    </td></tr>
  </table>

<!--[if mso]></td></tr></table><![endif]-->
</td></tr>
</table>
</body>
</html>
'''
    quitar = lambda s: re.sub(r"<[^>]+>", "", s).replace("&nbsp;", " ").replace("&#10022;", "·")
    pasos_txt = "\n".join(f"- {a}: {quitar(b)}" for a, b in t["pasos"])
    intro_txt = "\n\n".join(t["intro"])
    mods_txt = "\n".join(f"{n.upper()}\n{q}\n- {t['l_horario']}: {hh}\n- {t['l_dur']}: {d}\n- {t['l_precio']}: {pr}\n" for n, q, hh, d, pr in t["mod"])
    raya = "-" * 40
    txt = f'''{t["txt_ver"]}
{t["online_url"]}

{quitar(t["antetitulo"]).upper()}
{t["h1"]}

{t["saludo"]}

{intro_txt}

{raya}
{t["s1_tit"].upper()}
{t["s1_ante"]}
{raya}
{t["s1_intro"]}
{pasos_txt}

{t["s1_cierre"]}

{raya}
{t["s2_tit"].upper()}
{t["s2_ante"]}
{raya}

{t["g_tit"].upper()}
{t["g_txt"]}
- {t["txt_guias"]}: {M}guias/guia-plantas-san-blas-{gi}.pdf
- {t["txt_vert"]}: {M}guias/guia-vertebrados-san-blas-{gi}.pdf
- {t["txt_ins"]}: {M}guias/guia-insectos-san-blas-{gi}.pdf
- {t["txt_otros"]}: {M}#guias

{t["c_tit"].upper()}
{t["c_txt"]}
{M}catalogo/{t["c_lang"]}

{t["geo_tit"].upper()}
{t["geo_txt"]}
{M}geologia/

{t["inat_tit"].upper()}
{t["inat_txt"]}
{INAT}

{raya}
{t["v_tit"].upper()} · {t["v_ante"]}
{raya}
{t["v_intro"]}

{mods_txt}
{t["v_notas"]}

{t["v_bot"]}: {t["ficha_url"]}

{t["v_otros"]}
{MAIL}
+34 922 097 040 {t["tel_txt"]} {t["wa"]})

{t["despedida"]}

{t["felicita"]}
{t["firma"]}

--
{t["pie_lugar"]}
{t["lema"]}
{t["baja_pre"]} {t["baja"]}.
{t["creditos"]}
'''
    return t, html, txt

# Comprueba que horarios y precios coinciden con la ficha de huéspedes
DATA = json.loads((ROOT / "mailing" / "emails" / "hotel-content.json").read_text(encoding="utf-8"))
for lg in ("es", "en"):
    d = DATA[lg]; m = T[lg]["mod"]
    for clave, valor in (("fullPrice", m[0][4]), ("insidePrice", m[1][4]), ("fullDuration", m[0][3]), ("insideDuration", m[1][3])):
        if d[clave].replace("€", "").strip() not in valor:
            raise ValueError(f"{lg}: {clave} = {d[clave]!r} no coincide con el correo ({valor!r})")
    for clave, valor in (("fullSchedule", m[0][2]), ("insideSchedule", m[1][2])):
        if d[clave].replace(" · ", ", ") != valor:
            raise ValueError(f"{lg}: {clave} = {d[clave]!r} no coincide con el correo ({valor!r})")

out = ROOT / "hotel" / "navidad-2026"
out.mkdir(parents=True, exist_ok=True)
for lg in ("es", "en"):
    t, html, txt = generar(lg)
    (out / f"{lg}.html").write_text(html, encoding="utf-8")
    (out / f"{lg}.txt").write_text(txt, encoding="utf-8")
    msg = EmailMessage(policy=SMTP)
    msg["From"] = f"San Blas Reserva Ambiental <{MAIL}>"
    msg["Subject"] = t["asunto"]
    msg["X-Unsent"] = "1"
    msg.set_content(txt, cte="quoted-printable")
    msg.add_alternative(html, subtype="html", cte="quoted-printable")
    (out / f"{lg}.eml").write_bytes(msg.as_bytes())
    print(lg, len(html.encode()), "bytes HTML")
