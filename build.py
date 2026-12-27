import re
import hashlib
import os
from html import escape
from urllib.parse import quote

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")

TRY = True

MENU_FONT = "play"
TEXT_FONT = "sans"
CASE = "upper"

SIZE = 2

WIDE_PHONE = 0

PREFETCH = True


MAP = "https://maps.app.goo.gl/cGDRxN7hfWVA5GmQ8"
INSTAGRAM = "https://instagram.com/olliesberlin"
EMAIL = "hello@ollies.berlin"

PHONE = {}
START_PICS = ["innen.jpg", "aussen.jpg"]
START_SHOWN = "innen.jpg"
WIR_PICS = ["ollie_phone.png", "sofa.jpg"]
WIR_SHOWN = "ollie_phone.png"

DISH_PICS = {
    "rinderbacken": ["rinderbacken.jpg", "rinderbacken_2.jpg", "rinderbacken_3.jpg"],
    "backfisch": ["backfisch.jpg", "backfisch_2.jpg", "backfisch_3.jpg"],
    "veganes_cheesesteak": ["veganes_cheesesteak.jpg", "veganes_cheesesteak_2.jpg",
                            "veganes_cheesesteak_film.mp4", "veganes_cheesesteak_stopmotion.webp",
                            "veganes_cheesesteak_mix.mp4"],
}
DISH_SHOWN = {
    "rinderbacken": "rinderbacken_2.jpg",
    "backfisch": "backfisch_3.jpg",
    "veganes_cheesesteak": "veganes_cheesesteak_2.jpg",
}
NO_PHOTO_YET = ["rosenkohl"]

KARTE = [
    ("", "sandwiches", "", False, ""),
    ("rinderbacken", "Rinderbäckchen",
     "Miso-Selleriepüree, Zwiebel-Bacon-Ragout, eingelegte Chili, Röstzwiebeln, Rucola", True, "^__^"),
    ("schweinenacken", "Schweinenacken",
     "Honig-Senf-Parmesan-Mayo, Kohlrabi-Coleslaw, Salsa Verde, hausgemachte Sriracha, geriebener Parmesan", True, "^(oo)^"),
    ("backfisch", "Backfisch",
     "Sauce Tartare, eingelegte Chili, Kräutersalat, Pommes, geröstete Zwiebeln", True, "><(°>"),
    ("veganes_cheesesteak", "Veganes Cheesesteak",
     "geröstete Cashew-Creme, Tofu, Rucola, Zwiebeln auf 3 Arten: karamellisiert, eingelegt und knusprig", True, "^o^"),
    ("", "vorspeisen", "", False, ""),
    ("haehnchenkroketten", "Hähnchenkroketten",
     "Sesam-Chili-Mayo, Limettenabrieb", True, "(°>"),
    ("rosenkohl", "Rosenkohl",
     "frittiert, Aioli mit frittierten Kapern, Zitronenspalte (vegan)", True, "(@)"),
    ("kartoffelgratin", "Kartoffelgratin",
     "gewürfelt, Cacio-e-Pepe-Mayo, Parmesan, Zitronenabrieb (vegan möglich)", True, "^.^"),
    ("hausgemachte_pickles", "Hausgemachte Pickles",
     "", True, ">_<"),
    ("", "nachspeise", "", False, ""),
    ("layali_beirut", "Layali Beirut",
     "Mastix-Grießpudding, Schlagsahne, Geraniensirup, Pistazien", True, "@}->--"),
]

HERZ = [
    ("rabia_salfiti", "rabia salfiti", "https://rabiasalfiti.com/",
     "Holzschnitt auf Leinwand, eigens für Raum gemacht.", "rabiasalfiti.com"),
    ("dahlia_barakat", "dahlia barakat", "https://instagram.com/dahlias.cloud",
     "Druck auf Hanf aus einem Projekt, das die Arbeit und den Kampf von Bäuerinnen und Bauern im Südlibanon archiviert.", "@dahlias.cloud"),
    ("daniella_rosenblat", "daniella rosenblat", "https://www.instagram.com/__maadani__/",
     "Fotografie.", "@__maadani__"),
    ("tabea_bruns", "tabea bruns", "https://www.instagram.com/tabeardesign",
     "Fotografie.", "@tabeardesign"),
]

WIR = [
    "Für Ollie's haben wir uns einzigartige Sandwiches und Vorspeisen ausgedacht. In der Küche bereiten "
    "wir alles selbst zu. Vom Saucen-Fond bis zu den Pickles. Teile der Karte wechseln mit der Saison. "
    "Es gibt Sandwiches mit Fleisch und mit Fisch sowie auch vegane. Wir verwenden Zutaten "
    "von der Wurzel bis zum Knochen und werfen nichts weg.",

    "Das hat Amjad Issawy, Mitgründer und Koch, zu Hause in Nazareth gelernt. Dort geht seine Familie "
    "seit Generationen jagen und Kräuter sammeln. Amjad und seine Brüder sind in der Küche ihrer Mutter "
    "groß geworden, die Konditorin ist. Später hat er sieben Jahre in gehobenen Restaurants in Belgien, "
    "Irland und London gearbeitet. Jetzt kocht er in Prenzlauer Berg. Ach ja, und seine Hündin heißt Ollie.",

    "Gegründet hat er Ollie's zusammen mit Nathan Fain. Der Anstoß, miteinander etwas anzufangen, kam von "
    "Nathan, der schon lange in Berlin lebt und viel Zeit mit Protestplakaten verbracht hat. Als die "
    "Nachrichten in den letzten Jahren kaum noch auszuhalten waren, wollte er in seiner Wahlheimat etwas "
    "aufbauen. Mit Amjad entstand eine Küche, aus der richtig gutes Essen kommt.",
]

NOTICE = "Winterpause 22.12. bis 4.1."
NOTICE_LINES = ""
if NOTICE:
    tied = re.sub("([0-9]+[.]) ", lambda m: m.group(1) + "&nbsp;", escape(NOTICE))
    NOTICE_LINES = tied + "<br>\n<br>\n"

START = f"""<br>
Dienstag bis Freitag, 11 bis 17 Uhr<br>
Samstag, 11 bis 18 Uhr<br>
<br>
{NOTICE_LINES}<a href="{escape(MAP)}">Schönhauser Allee 56</a><br>
<br>
ig: <a href="{INSTAGRAM}">@olliesberlin</a>"""

START_FOOT = '<div class="foot"><a href="impressum/">Impressum</a></div>'

START_STYLE = """
body { min-height: 100vh; min-height: 100svh; box-sizing: border-box; display: flex; flex-direction: column; padding-bottom: 0; }
.foot { margin-top: auto; padding: var(--line) 0; }
.foot a { background: #fdfcfa; }
"""

IMPRESSUM = """<div class="text">
<br>
Amira's Kitchen GmbH c/o Ollie's<br>
Schönhauser Allee 56, 10437 Berlin<br>
<br>
Amtsgericht Charlottenburg, HRB 282967 B<br>
USt-IdNr. DE460444103<br>
Geschäftsführer: Nathan Fain<br>
<br>
<a href="mailto:hello@ollies.berlin">hello@ollies.berlin</a><br>
<a href="tel:+4915228967699">+49 1522 8967699</a><br>
<br>
Datenschutz<br>
Diese Seite setzt keine Cookies und lädt nichts von anderen Servern.
Beim Aufruf verarbeitet der Server technische Daten wie IP-Adresse, Zeitpunkt und aufgerufene
Seite, damit die Seite ausgeliefert werden kann (Art. 6 Abs. 1 lit. f DSGVO). Die Links zur
Karte und zu Instagram führen zu anderen Anbietern, dort gelten deren eigene Regeln.
Verantwortlich ist die Amira's Kitchen GmbH, Anschrift und Kontakt wie oben.
</div>
"""


WIR_STYLE = """
.pic { top: auto; bottom: max(50px, calc(50% - 320px)); transform: translateX(-50%); }
.pic img { max-height: min(640px, 60vh); }
.pic img[src*="ollie"] { max-height: min(273px, 26vh); }
@media (min-width: 1000px) and (max-height: 879px) {
  .pic { --textright: calc(4 * var(--space) + BEFORE * 0.6 * var(--big) + 42 * var(--small));
         left: calc(var(--textright) - 3 * var(--space)); transform: none; }
  .pic img { max-width: calc(100vw - var(--textright)); max-height: 45vh; }
}
@media (max-width: 600px) {
  .row > i { display: none; }
  .pic { position: relative; left: auto; bottom: auto; transform: none; z-index: -1; margin-top: calc(-3 * var(--line)); }
  .pic img, .pic img[src*="ollie"] { max-height: 70vh; max-height: 70svh; }
}
"""

KARTE_STYLE = """
details { display: block; }
summary { display: block; list-style: none; cursor: pointer; }
summary::-webkit-details-marker { display: none; }
summary span { background: #fdfcfa; text-decoration: underline line-through; }
details[open] summary span { text-decoration: underline; }
.gap { height: var(--line); }
.dish { scroll-margin-top: calc(3 * var(--line)); }
@media (min-width: 601px) {
  .dish .note, .dish .pic { display: none; }
  details[open] ~ .note { display: inline-block; }
  details[open] ~ .pic { display: block; }
}
@media (max-width: 600px) {
  .dish { margin-bottom: var(--line); scroll-margin-top: var(--line); }
  summary { pointer-events: none; cursor: auto; }
  summary span { text-decoration: underline; }
  .dish .pic { margin-bottom: 0; aspect-ratio: 1 / 1; max-height: 70vh; max-height: 70svh; }
  .dish .empty { display: none; }
}
"""

HERZ_STYLE = """
@media (max-width: 600px) {
  .row > i { min-width: 0; overflow: hidden; }
  .row > div { min-width: min-content; }
  .sub > a, .sub > u { white-space: nowrap; margin-right: var(--space); }
}
"""


WORDS = [("ollie's", ""), ("menu", "menu"), ("wir", "wir"), ("<3", "<3")]


def first_line(open_word, up, home=False):
    out = []
    for word, folder in WORDS:
        href = (up + quote(folder) + "/") if folder else (up or "./")
        w = escape(word, quote=False)
        if home and not folder:
            out.append(w)
        elif word == open_word:
            out.append(f'<span class="on"><i>{w}</i><a href="{href}">{w}</a></span>')
        else:
            out.append(f'<a href="{href}">{w}</a>')
    return "<nav>" + " ".join(out) + "</nav>"


def gap(open_word):
    left = []
    for word, _ in WORDS:
        if word == open_word:
            break
        left.append(word)
    return "<i>" + escape(" ".join(left) + " ", quote=False) + "</i>"


def small_list(items, open_item, note="", pic="", mid=False, link=""):
    lines = []
    for name, label, *_ in items:
        if not name:
            if lines:
                lines.append("")
        elif name == open_item:
            line = f"<u>{escape(label)}</u>"
            if note or link:
                over = " over" if pic and not mid else ""
                words = escape(note, quote=False) + ("<br>\n" if note and link else "") + link
                line += f'<br>\n<span class="note{over}"><span>{words}</span></span>'
            if pic:
                cls = "pic mid" if mid else "pic"
                line += f'\n<div class="{cls}">{pic}</div>'
            lines.append(line)
        else:
            lines.append(f'<a href="{name}.html">{escape(label)}</a>')
    return '<div class="sub">\n' + "<br>\n".join(lines) + "\n</div>"


def under(open_word, inner):
    return f'<div class="row">{gap(open_word)}<div>\n{inner}\n</div></div>'


def picture(file, alt="", lazy=False):
    if file.endswith(".mp4"):
        return (f'<video src="{file}" poster="{file[:-4]}.jpg" autoplay muted loop playsinline'
                f' aria-label="{alt}"></video>')
    return f'<img src="{file}" alt="{alt}"' + (' loading="lazy">' if lazy else '>')


def dish_list(items):
    out, first = [], True
    for name, label, text, photo, face in items:
        if not name:
            if out:
                out.append('<div class="gap"></div>')
            continue
        real = photo and name not in NO_PHOTO_YET
        inner = f'<details name="karte"><summary><span>{escape(label)}</span></summary></details>\n'
        if text:
            over = " over" if real else ""
            inner += f'<span class="note{over}"><span>{escape(text, quote=False)}</span></span>\n'
        if photo:
            shown = DISH_SHOWN.get(name, name + ".jpg")
            cls = "pic" if real else "pic empty"
            inner += f'<div class="{cls}">{picture(shown, escape(label), lazy=not first)}</div>\n'
        out.append(f'<div class="dish" id="{name}">\n{inner}</div>')
        first = False
    return '<div class="sub">\n' + "\n".join(out) + "\n</div>"


def forward(path, to, face, label):
    html = f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta http-equiv="refresh" content="0; url={to}">
<link rel="canonical" href="{to.split("#")[0]}">
<title>{escape(face, quote=False)}</title>
</head>
<body>
<a href="{to}">{escape(label)}</a>
</body>
</html>
"""
    full = os.path.join(SITE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)


def choice(pics, shown, mid=False):
    img = ""
    if shown and shown in PHONE:
        img = f'<picture><source media="(max-width: 600px)" srcset="{PHONE[shown]}"><img src="{shown}" alt=""></picture>'
    elif shown:
        img = picture(shown)
    hidden = "" if shown else " hidden"
    n = pics.index(shown) + 1 if shown else 0
    phone = " ".join(PHONE.get(f, "-") for f in pics)
    cls = "pic choice mid" if mid else "pic choice"
    return f'<div class="{cls}" data-pics="{" ".join(pics)}" data-phone="{phone}" data-shown="{n}"{hidden}>{img}</div>'


def mark(file):
    with open(os.path.join(SITE, file), "rb") as f:
        return "?v=" + hashlib.md5(f.read()).hexdigest()[:6]


def page(path, face, open_word, body, about="", style=""):
    up = "../" * path.count("/")
    about = f'\n<meta name="description" content="{escape(about)}">' if about else ""
    trying = f'\n<script src="{up}try.js{mark("try.js")}"></script>' if TRY else ""
    fetching = f'\n<script src="{up}prefetch.js{mark("prefetch.js")}"></script>\n' if PREFETCH else ""
    scrolling = f'\n<script src="{up}karte.js{mark("karte.js")}"></script>' if "<details" in body else ""
    classes = " ".join(c for c in [f"menu-{MENU_FONT}" if MENU_FONT else "", f"text-{TEXT_FONT}" if TEXT_FONT else "",
                                   f"case-{CASE}" if CASE else "", f"size-{SIZE}" if SIZE else "",
                                   f"wide-{WIDE_PHONE}" if WIDE_PHONE and WIDE_PHONE != SIZE else ""] if c)
    font = f' class="{classes}"' if classes else ""
    own = f"\n<style>{style}</style>" if style else ""
    html = f"""<!doctype html>
<html lang="de"{font}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(face, quote=False)}</title>{about}
<link rel="icon" href="{up}favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="{up}icon.png">
<link rel="stylesheet" href="{up}style.css{mark("style.css")}">{own}{trying}
</head>
<body>

{first_line(open_word, up, home=(path == "index.html"))}

{body.strip()}
{scrolling}{fetching}
</body>
</html>
"""
    full = os.path.join(SITE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)


PREFETCH_JS = """var MENU = %s;

var KARTE = %s;

var HERZ = %s;

var ROOT = document.currentScript.src.replace(/prefetch\\.js.*$/, '');

var WAIT = 1500;

function fetchedSoFar() {
  try { return Number(sessionStorage.getItem('ollies_fetched')) || 0; } catch (e) { return 0; }
}
function remember(count) {
  try { sessionStorage.setItem('ollies_fetched', count); } catch (e) {}
}

function fetchOne(file) {
  return fetch(ROOT + file, { cache: 'force-cache' })
    .then(function (answer) { return answer.blob(); })
    .catch(function () {});
}

function fetchInOrder(files) {
  var n = fetchedSoFar();
  function next() {
    if (n >= files.length) return;
    fetchOne(files[n]).then(function () { n++; remember(n); next(); });
  }
  next();
}

function withoutPhotos(files) {
  return files.filter(function (file) { return !/\\.(jpg|png|webp|mp4)$/.test(file); });
}

window.addEventListener('load', function () {
  var files = MENU.concat(KARTE, HERZ);
  if (navigator.connection && navigator.connection.saveData) files = withoutPhotos(files);
  setTimeout(function () { fetchInOrder(files); }, WAIT);
});
"""


def write_prefetch():
    def js(files):
        return "[\n" + ",\n".join(f'  "{quote(f, safe="/._")}"' for f in files) + "\n]"

    menu = []
    for word, folder in WORDS:
        menu.append(folder + "/" if folder else "./")
    if START_SHOWN:
        menu.append(START_SHOWN)
    if WIR_SHOWN:
        menu.append("wir/" + WIR_SHOWN)
        if WIR_SHOWN in PHONE:
            menu.append("wir/" + PHONE[WIR_SHOWN])

    karte = []
    for name, label, text, photo, face in KARTE:
        if name:
            if photo:
                shown = DISH_SHOWN.get(name, name + ".jpg")
                karte.append("menu/" + (shown[:-4] + ".jpg" if shown.endswith(".mp4") else shown))

    herz = []
    for name, *_ in HERZ:
        herz.append(f"<3/{name}.html")
        if os.path.exists(os.path.join(SITE, "<3", name + ".jpg")):
            herz.append(f"<3/{name}.jpg")

    with open(os.path.join(SITE, "prefetch.js"), "w", encoding="utf-8") as f:
        f.write(PREFETCH_JS % (js(menu), js(karte), js(herz)))


def build():
    if PREFETCH:
        write_prefetch()

    page("index.html", "ollie's <3", None,
         f'<div class="row"><div>\n<span class="back">{START}</span>\n{choice(START_PICS, START_SHOWN, mid=True)}\n</div></div>\n\n{START_FOOT}',
         style=START_STYLE,
         about="Ollie's, Sandwiches in Prenzlauer Berg. Schönhauser Allee 56, 10437 Berlin. "
               "Dienstag bis Freitag 11 bis 17 Uhr, Samstag 11 bis 18 Uhr.")

    page("menu/index.html", "(===)", "menu", under("menu", dish_list(KARTE)), style=KARTE_STYLE)
    forward("karte/index.html", "../menu/", "(===)", "Menu")
    for name, label, text, photo, face in KARTE:
        if name:
            forward(f"karte/{name}.html", f"../menu/#{name}", face, label)
    forward("karteflat.html", "menu/", "(===)", "Menu")

    empty_line = "<br>\n<br>\n"
    story = empty_line.join(escape(paragraph, quote=False) for paragraph in WIR)
    text = (f'<div class="text"><span class="back">\n{story}{empty_line}'
            f'Wir freuen uns immer, von unseren Gästen und aus der Nachbarschaft zu hören. '
            f'Schreibt uns gern an <a href="mailto:{EMAIL}">{EMAIL}</a> oder auf Instagram, '
            f'<a href="{INSTAGRAM}">@olliesberlin</a>, und lasst uns ein &lt;3 da.\n</span></div>')
    before = sum(len(word) + 1 for word, folder in WORDS[:[folder for word, folder in WORDS].index("wir")])
    page("wir/index.html", "u_u", "wir", under("wir", text + "\n" + choice(WIR_PICS, WIR_SHOWN)),
         style=WIR_STYLE.replace("BEFORE", str(before)))

    page("<3/index.html", "<3", "<3", under("<3", small_list(HERZ, None)), style=HERZ_STYLE)
    for name, label, link, note, link_words in HERZ:
        if os.path.exists(os.path.join(SITE, "<3", name + ".jpg")):
            img = f'<img src="{name}.jpg" alt="{escape(label)}">'
            if link:
                words = f'<span class="cap">{escape(link_words)}</span>' if link_words else ""
                img = f'<a href="{escape(link)}">{img}{words}</a>'
            page(f"<3/{name}.html", "<3", "<3", under("<3", small_list(HERZ, name, note, img, mid=True)), style=HERZ_STYLE)
        else:
            out = f'<a href="{escape(link)}">{escape(link_words)}</a>' if link else ""
            page(f"<3/{name}.html", "<3", "<3", under("<3", small_list(HERZ, name, note, link=out)), style=HERZ_STYLE)

    page("impressum/index.html", "[§]", None, f'<div class="row">{IMPRESSUM}</div>')


if __name__ == "__main__":
    build()
    print("ok:", SITE)
