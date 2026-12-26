#!/usr/bin/env python3
# Writes the plain HTML pages of the Ollie's site into ./site
# Run:  python3 build.py
# Change the menu, the names or the texts below, run it again, upload ./site.
# It writes the .html files and prefetch.js. Pictures, fonts, style.css, karte.js and try.js are left alone.
# The looks are in site/style.css. Only wir carries a few extra lines of style of its own.

import re
import hashlib
import os
from html import escape
from urllib.parse import quote

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")

# The small menu at the bottom right for trying fonts, sizes, capitals and pictures (site/try.js).
# False = it is left out of every page, and every page shows what is set below.
TRY = True

# The fonts a visitor sees, and how the first line (ollie's karte wir <3) is written.
# MENU_FONT, the first line:  ""  = typewriter,  "play" = playfair display
# TEXT_FONT, all other text:  ""  = typewriter,  "play" = playfair display,
#                             "sans" = the plain font the phone or computer already has
#                             (Roboto on Android, San Francisco on iPhone and Mac, Segoe on Windows)
# CASE, the first line:       ""  = small letters, as written,  "title" = every word starts with a capital,
#                             "upper" = all capitals, 1pt smaller
MENU_FONT = "play"
TEXT_FONT = "sans"
CASE = "upper"

# The size of all text. 0 = the first, smaller size, 2 = everything 2pt bigger (what a visitor sees),
# 4 = everything 4pt bigger.
SIZE = 2

# On phones as wide as an iPhone 17 or wider (402 to 600 wide) the text is this many pt bigger instead of SIZE.
# The style knows 3 and 4 (.wide-3 and .wide-4 in site/style.css). 0 = the same size on every phone.
WIDE_PHONE = 3

# After a page has loaded, fetch the other pages in the background, so the next click is instant (site/prefetch.js).
# False = leave it out.
PREFETCH = True

# ---------------------------------------------------------------- content

MAP = "https://maps.app.goo.gl/cGDRxN7hfWVA5GmQ8"
INSTAGRAM = "https://instagram.com/olliesberlin"
EMAIL = "hello@ollies.berlin"

# Pictures for the first page and for wir. They sit in the middle of the window, like the food pictures.
# PICS:  the files to choose from, in the page's folder. In the try-menu they are img1, img2, ...
# SHOWN: the one a visitor sees. "" = no picture.
# PHONE: a picture can have a second file that phones show instead (same folder), like {"big.png": "small.png"}.
#        not in use now: the dog drawing ollie_phone.png (cut close around the dog) is shown on every screen.
#        ollie.png, the same drawing with a lot of empty space around the dog, is not used any more.
PHONE = {}
START_PICS = ["innen.jpg", "aussen.jpg"]
START_SHOWN = "innen.jpg"
WIR_PICS = ["ollie_phone.png", "sofa.jpg"]
WIR_SHOWN = "ollie_phone.png"

# The pictures that exist for a dish, in site/karte. This list is only a reminder of what is there, in case we
# want to switch back: no page reads it, and no file is deleted when another one is shown.
# A dish that is not listed here has only its own picture, <name>.jpg.
# A film is written as "<file>.mp4". It plays without sound, again and again. "<file>.jpg" next to it is a still
# picture: it shows until the film has arrived, and it stays if a phone does not start films by itself.
# A ".webp" file can be a row of still pictures that follow each other (stop motion). It is used like a photo.
DISH_PICS = {
    "rinderbacken": ["rinderbacken.jpg", "rinderbacken_2.jpg", "rinderbacken_3.jpg"],
    "backfisch": ["backfisch.jpg", "backfisch_2.jpg", "backfisch_3.jpg"],
    "veganes_cheesesteak": ["veganes_cheesesteak.jpg", "veganes_cheesesteak_2.jpg",
                            "veganes_cheesesteak_film.mp4", "veganes_cheesesteak_stopmotion.webp",
                            "veganes_cheesesteak_mix.mp4"],
}
# The one a visitor sees. A dish that is not listed here shows <name>.jpg.
DISH_SHOWN = {
    "rinderbacken": "rinderbacken_2.jpg",
    "backfisch": "backfisch_3.jpg",
    "veganes_cheesesteak": "veganes_cheesesteak_2.jpg",
}
# Dishes whose picture is still the empty white square. In the karte the square shows, so we see what is missing.
# The flat try-out page (karteflat.html) leaves it out.
NO_PHOTO_YET = ["rosenkohl"]

# file name, name in the list, description (may be empty), has a photo, face
# a line with an empty file name starts a new group. the word is not shown: there is just an empty line
# the file name is also the dish's address inside the karte page: karte/#backfisch opens the backfisch
# the face was the tab title while every dish had a page of its own. it is not shown now, only kept
KARTE = [
    ("", "sandwiches", "", False, ""),
    ("rinderbacken", "rinderbacken",
     "Miso-Selleriepüree, Zwiebel-Bacon-Ragout, eingelegte Chili, Röstzwiebeln, Rucola", True, "^__^"),
    ("schweinenacken", "schweinenacken",
     "Honig-Senf-Parmesan-Mayo, Kohlrabi-Coleslaw, Salsa Verde, hausgemachte Sriracha, geriebener Parmesan", True, "^(oo)^"),
    ("backfisch", "backfisch",
     "Sauce Tartare, eingelegte Chili, Kräutersalat, Pommes, geröstete Zwiebeln", True, "><(°>"),
    ("veganes_cheesesteak", "veganes_cheesesteak",
     "geröstete Cashew-Creme, Tofu, Rucola, Zwiebeln auf 3 Arten: karamellisiert, eingelegt und knusprig", True, "^o^"),
    ("", "vorspeisen", "", False, ""),
    ("haehnchenkroketten", "hähnchenkroketten",
     "Sesam-Chili-Mayo, Limettenabrieb", True, "(°>"),
    ("rosenkohl", "rosenkohl",
     "Aioli mit frittierten Kapern, Zitronenspalte (vegan)", True, "(@)"),
    ("kartoffelgratin", "kartoffelgratin",
     "Cacio-e-Pepe-Mayo, Parmesan, Zitronenabrieb (vegan möglich)", True, "^.^"),
    ("hausgemachte_pickles", "hausgemachte_pickles",
     "", True, ">_<"),
    ("", "nachspeise", "", False, ""),
    ("layali_beirut", "layali_beirut",
     "Mastix-Grießpudding, Schlagsahne, Geraniensirup, Pistazien", True, "@}->--"),
]

# file name, name in the list, where the picture links to (may be empty), line shown under the open name,
# and the words shown at the inside bottom of the picture, which say where the picture leads to ("" = no words)
HERZ = [
    ("rabia_salfiti", "rabia salfiti", "https://rabiasalfiti.com/",
     "Holzschnitt auf Leinwand, eigens für Raum gemacht.", "rabiasalfiti.com"),
    ("dahlia_barakat", "dahlia barakat", "https://instagram.com/dahlias.cloud",
     "Druck auf Hanf aus einem Projekt, das die Arbeit und den Kampf von Bäuerinnen und Bauern im Südlibanon archiviert.", "@dahlias.cloud"),
]

# the text of the wir page. one entry per paragraph. an empty line stands between them on the page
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

# A notice on the first page, under the opening hours. "" = no notice.
# A day number is tied to its month ("4. Januar" is never split over two lines).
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

# the impressum link stands alone at the bottom of the first page
START_FOOT = '<div class="foot"><a href="impressum/">impressum</a></div>'

# only the first page needs this: the page is at least as high as the window, and the impressum link
# is pushed down to its bottom. if the text does not fit into the window, the link simply follows the text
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

# ---------------------------------------------------------------- style

# UP is replaced by the way back to the top folder ("" or "../")
# The looks of the site are in site/style.css, which every page loads.
# Only what a single page needs is written into that page, in a small <style>:

# wir. it has a lot of text, so its picture is a bit smaller and sits low:
# at most 60% of the window height, standing on the same bottom line as the other pictures.
# on a phone the text starts at the left edge, and the picture comes under the text
# but starts 3 lines before the text ends. the text lies on top of it.
# 60vh and 3 are the numbers to change
WIR_STYLE = """
.pic { top: auto; bottom: max(50px, calc(50% - 320px)); transform: translateX(-50%); }
.pic img { max-height: min(640px, 60vh); }
/* the dog drawing is kept small: as big as the dog was while its file still had empty space around it */
.pic img[src*="ollie"] { max-height: min(273px, 26vh); }
/* a low window on a computer: the text fills the window, so a picture in the middle would be hidden behind it.
   there the picture stands at the right end of the text and overlaps the ends of the lines by three letters.
   --textright is where the text ends: the page's left edge, the words before "wir" in the first line, and the text */
@media (min-width: 1000px) and (max-height: 879px) {
  .pic { --textright: calc(4 * var(--space) + BEFORE * 0.6 * var(--big) + 42 * var(--small));
         left: calc(var(--textright) - 3 * var(--space)); transform: none; }
  .pic img { max-width: calc(100vw - var(--textright)); max-height: 45vh; }       /* a photo is a bit smaller here */
}
@media (max-width: 600px) {
  .row > i { display: none; }
  .pic { position: relative; left: auto; bottom: auto; transform: none; z-index: -1; margin-top: calc(-3 * var(--line)); }
  .pic img, .pic img[src*="ollie"] { max-height: 70vh; max-height: 70svh; }
}
"""

# karte. all dishes are on this one page, as one list. a dish is a <details>: a tap on its name opens its
# description and picture right under the name. the browser does that by itself, there is no script for it.
# closed, a name is crossed out like the links of the other lists. open, it is plain.
KARTE_STYLE = """
details { display: block; }
summary { display: block; list-style: none; cursor: pointer; }
summary::-webkit-details-marker { display: none; }
summary span { background: #fdfcfa; text-decoration: underline line-through; }
details[open] summary span { text-decoration: underline; }
/* an address like karte/#backfisch opens that dish and goes to its picture. this keeps the name in view above it */
.pic { scroll-margin-top: calc(3 * var(--line)); }
@media (max-width: 600px) {
  /* the next dish follows directly under the picture. if the open dish is the last of its group,
     the empty line between the groups is left out too */
  details .pic { margin-bottom: 0; }
  details[open] + br { display: none; }
  /* karte.js brings a dish into view when it opens low on the screen. this keeps two lines free under it,
     so the next lines of the list show too */
  details { scroll-margin-bottom: calc(2 * var(--line)); }
}
"""

# karteflat.html, a try-out that no page links to: every dish with its picture, one under the other, nothing to tap.
# on a computer too the pictures stand in the page under their dish (on the other pages a picture sits in the
# middle of the window)
FLAT_STYLE = """
.dish { margin-bottom: var(--line); }
.dish u { background: #fdfcfa; }
.dish .pic { margin-bottom: 0; }
.gap { height: var(--line); }
@media (min-width: 601px) {
  .pic { position: static; transform: none; z-index: auto; }
  .over { position: absolute; z-index: 1; }
}
"""

# ---------------------------------------------------------------- pages

# word in the first line, folder it lives in
# the impressum is not in this line. its link is at the bottom of the first page only
WORDS = [("ollie's", ""), ("karte", "karte"), ("wir", "wir"), ("<3", "<3")]


def first_line(open_word, up, home=False):
    """The one line of words. The open word is shown small.
    On the first page "ollie's" is plain text: no link, no underline."""
    out = []
    for word, folder in WORDS:
        # a link to a folder, like karte/ or ../ . the web server shows the index.html of that folder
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
    """Invisible copy of the words left of the open word. It pushes a list under its word."""
    left = []
    for word, _ in WORDS:
        if word == open_word:
            break
        left.append(word)
    return "<i>" + escape(" ".join(left) + " ", quote=False) + "</i>"


def small_list(items, open_item, note="", pic="", mid=False):
    """The small list. Links are crossed out by the style. The open item is plain text, not a link.
    note is a line of text shown right under the open item.
    pic is the picture of the open item. It is written right after the open item and its note:
    on a computer the style lifts it into the middle of the window,
    on a phone it opens there, inside the list, right under the name, and the note lies on top of it.
    mid: on a phone too the picture stays in the middle of the screen and the list is not pushed down."""
    lines = []
    for name, label, *_ in items:
        if not name:                      # a new group: an empty line, but not before the first one
            if lines:
                lines.append("")
        elif name == open_item:           # the open one
            line = f"<u>{escape(label)}</u>"
            if note:
                over = " over" if pic and not mid else ""       # on a phone the note lies over the picture
                line += f'<br>\n<span class="note{over}"><span>{escape(note, quote=False)}</span></span>'
            if pic:
                cls = "pic mid" if mid else "pic"
                line += f'\n<div class="{cls}">{pic}</div>'
            lines.append(line)
        else:
            lines.append(f'<a href="{name}.html">{escape(label)}</a>')
    return '<div class="sub">\n' + "<br>\n".join(lines) + "\n</div>"


def under(open_word, inner):
    """Things under the open word: the small list, and whatever follows it."""
    return f'<div class="row">{gap(open_word)}<div>\n{inner}\n</div></div>'


def picture(file, alt="", lazy=False):
    """A photo, or a film (.mp4) that plays without sound, again and again. try.js writes the same lines.
    lazy: the browser fetches the photo only when it is about to be seen."""
    if file.endswith(".mp4"):
        return (f'<video src="{file}" poster="{file[:-4]}.jpg" autoplay muted loop playsinline'
                f' aria-label="{alt}"></video>')
    return f'<img src="{file}" alt="{alt}"' + (' loading="lazy">' if lazy else '>')


def fold_list(items):
    """The karte: all dishes as one list on one page. Every dish is a <details>. A tap on its name opens its
    description and its picture right under the name, a second tap closes it. All dishes carry name="karte",
    so opening one closes the one that was open (older browsers do not know this: site/karte.js does it there).
    The picture is only fetched when its dish is opened.
    The picture's <div> carries the dish's file name as id, so the address karte/#backfisch opens the backfisch."""
    lines = []
    for name, label, text, photo, face in items:
        if not name:                      # a new group: an empty line, but not before the first one
            if lines:
                lines.append("<br>")
            continue
        inner = ""
        if text:
            over = " over" if photo else ""                     # on a phone the description lies over the picture
            inner += f'<span class="note{over}"><span>{escape(text, quote=False)}</span></span>\n'
        if photo:
            shown = DISH_SHOWN.get(name, name + ".jpg")
            inner += f'<div class="pic" id="{name}">{picture(shown, escape(label), lazy=True)}</div>\n'
        lines.append(f'<details name="karte"><summary><span>{escape(label)}</span></summary>\n{inner}</details>')
    return '<div class="sub">\n' + "\n".join(lines) + "\n</div>"


def flat_list(items, folder):
    """The flat try-out: every dish with its description and picture, one under the other. folder is where
    the pictures are, seen from the page."""
    out, first = [], True
    for name, label, text, photo, face in items:
        if not name:                      # a new group: one more empty line
            if out:
                out.append('<div class="gap"></div>')
            continue
        photo = photo and name not in NO_PHOTO_YET
        line = f'<div class="dish"><u>{escape(label)}</u><br>\n'
        if text:
            over = " over" if photo else ""
            line += f'<span class="note{over}"><span>{escape(text, quote=False)}</span></span>\n'
        if photo:
            shown = DISH_SHOWN.get(name, name + ".jpg")
            line += f'<div class="pic">{picture(folder + shown, escape(label), lazy=not first)}</div>'
        out.append(line + "</div>")
        first = False
    return '<div class="sub">\n' + "\n".join(out) + "\n</div>"


def forward(path, to, face, label):
    """A page that only sends the visitor on to another address. Every dish had a page of its own once
    (karte/backfisch.html). These addresses are kept this way, so an old link still arrives at the dish."""
    html = f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta http-equiv="refresh" content="0; url={to}">
<link rel="canonical" href="./">
<title>{escape(face, quote=False)}</title>
</head>
<body>
<a href="{to}">{escape(label)}</a>
</body>
</html>
"""
    with open(os.path.join(SITE, path), "w", encoding="utf-8") as f:
        f.write(html)



def choice(pics, shown, mid=False):
    """The picture of the first page or of wir. try.js can swap it for one of the others in pics.
    mid: on a phone too the picture stays in the middle of the screen (see "mid" in style.css)."""
    img = ""
    if shown and shown in PHONE:        # a second file for phones
        img = f'<picture><source media="(max-width: 600px)" srcset="{PHONE[shown]}"><img src="{shown}" alt=""></picture>'
    elif shown:
        img = picture(shown)
    hidden = "" if shown else " hidden"
    n = pics.index(shown) + 1 if shown else 0
    phone = " ".join(PHONE.get(f, "-") for f in pics)
    cls = "pic choice mid" if mid else "pic choice"
    return f'<div class="{cls}" data-pics="{" ".join(pics)}" data-phone="{phone}" data-shown="{n}"{hidden}>{img}</div>'


def mark(file):
    """A short mark made from what is in a file of the site, like "?v=3fa9c1". Every page writes it behind the
    address of style.css and of the scripts. When one of these files changes, its mark changes, so a browser
    fetches the new file and does not go on using the old copy it kept."""
    with open(os.path.join(SITE, file), "rb") as f:
        return "?v=" + hashlib.md5(f.read()).hexdigest()[:6]


def page(path, face, open_word, body, about="", style=""):
    """face is the title in the browser tab. about is a short text for search engines (first page only).
    style is what only this page needs on top of style.css."""
    up = "../" * path.count("/")
    about = f'\n<meta name="description" content="{escape(about)}">' if about else ""
    # the one line that brings in the try-menu. without it the page is complete as it is
    trying = f'\n<script src="{up}try.js{mark("try.js")}"></script>' if TRY else ""
    fetching = f'\n<script src="{up}prefetch.js{mark("prefetch.js")}"></script>\n' if PREFETCH else ""
    # the karte also loads karte.js: it closes the other dishes in older browsers, and brings a dish into view
    # when it opens low on the screen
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


PREFETCH_JS = """// prefetch.js
// (build.py writes this file. change the lists there, not here.)
//
// A little while after a page has finished loading, this quietly fetches the other pages, one after the other.
// The browser keeps them, so the next click needs no waiting.
// Order: first the pages of the top line, then every dish, then the <3 pages.
// It does this once per visit: the next page carries on where this one stopped, or does nothing if all is fetched.

var MENU = %s;

var KARTE = %s;

var HERZ = %s;

// the folder this file is in. the lists above start from there
var ROOT = document.currentScript.src.replace(/prefetch\\.js.*$/, '');

// how long to wait after the page is completely there, in thousandths of a second
var WAIT = 1500;

// how many files of the list are fetched already in this visit. the browser tab remembers the number,
// so nothing is fetched twice while someone clicks from page to page
function fetchedSoFar() {
  try { return Number(sessionStorage.getItem('ollies_fetched')) || 0; } catch (e) { return 0; }
}
function remember(count) {
  try { sessionStorage.setItem('ollies_fetched', count); } catch (e) {}
}

// fetch one file, all of it. 'force-cache' means: if the browser has a copy already, it takes that
// and does not ask the server at all. if it fails, never mind
function fetchOne(file) {
  return fetch(ROOT + file, { cache: 'force-cache' })
    .then(function (answer) { return answer.blob(); })
    .catch(function () {});
}

// fetch a list of files, one after the other, in the order of the list.
// it starts after the files that were fetched on the pages before
function fetchInOrder(files) {
  var n = fetchedSoFar();
  function next() {
    if (n >= files.length) return;
    fetchOne(files[n]).then(function () { n++; remember(n); next(); });
  }
  next();
}

// a phone can ask to save data. then the photos are left out and only the pages are fetched
function withoutPhotos(files) {
  return files.filter(function (file) { return !/\\.(jpg|png|webp|mp4)$/.test(file); });
}

// start only when this page is completely there and has had a moment to settle, so it is never slowed down
window.addEventListener('load', function () {
  var files = MENU.concat(KARTE, HERZ);
  if (navigator.connection && navigator.connection.saveData) files = withoutPhotos(files);
  setTimeout(function () { fetchInOrder(files); }, WAIT);
});
"""


def write_prefetch():
    """Writes site/prefetch.js with the pages and photos of this build, in the order they are fetched."""
    def js(files):
        return "[\n" + ",\n".join(f'  "{quote(f, safe="/._")}"' for f in files) + "\n]"

    menu = []
    for word, folder in WORDS:
        menu.append(folder + "/" if folder else "./")        # the same addresses the links use
    if START_SHOWN:
        menu.append(START_SHOWN)
    if WIR_SHOWN:
        menu.append("wir/" + WIR_SHOWN)
        if WIR_SHOWN in PHONE:
            menu.append("wir/" + PHONE[WIR_SHOWN])

    karte = []
    for name, label, text, photo, face in KARTE:
        if name:
            if photo:      # the picture a visitor sees. of a film only its still picture: the film itself is big
                shown = DISH_SHOWN.get(name, name + ".jpg")
                karte.append("karte/" + (shown[:-4] + ".jpg" if shown.endswith(".mp4") else shown))

    herz = []
    for name, *_ in HERZ:
        herz += [f"<3/{name}.html", f"<3/{name}.jpg"]

    with open(os.path.join(SITE, "prefetch.js"), "w", encoding="utf-8") as f:
        f.write(PREFETCH_JS % (js(menu), js(karte), js(herz)))


def build():
    if PREFETCH:
        write_prefetch()

    # start
    # the text of the first page starts one empty line under the first line
    # the first page has the name in its title, so search engines show it
    page("index.html", "ollie's <3", None,
         f'<div class="row"><div>\n<span class="back">{START}</span>\n{choice(START_PICS, START_SHOWN, mid=True)}\n</div></div>\n\n{START_FOOT}',
         style=START_STYLE,
         about="Ollie's, Sandwiches in Prenzlauer Berg. Schönhauser Allee 56, 10437 Berlin. "
               "Dienstag bis Freitag 11 bis 17 Uhr, Samstag 11 bis 18 Uhr.")

    # karte: one page with all dishes
    page("karte/index.html", "(===)", "karte", under("karte", fold_list(KARTE)), style=KARTE_STYLE)
    # the old address of every dish sends on to the dish in that page
    for name, label, text, photo, face in KARTE:
        if name:
            forward(f"karte/{name}.html", f"./#{name}", face, label)
    # the flat try-out. no page links to it: its address is karteflat.html
    page("karteflat.html", "(===)", "karte", under("karte", flat_list(KARTE, "karte/")), style=FLAT_STYLE)

    # wir
    # the text drops down under its word, like a list. the picture sits in the middle, behind the text
    empty_line = "<br>\n<br>\n"
    story = empty_line.join(escape(paragraph, quote=False) for paragraph in WIR)
    text = (f'<div class="text"><span class="back">\n{story}{empty_line}'
            f'Wir freuen uns immer, von unseren Gästen und aus der Nachbarschaft zu hören. '
            f'Schreibt uns gern an <a href="mailto:{EMAIL}">{EMAIL}</a> oder auf Instagram, '
            f'<a href="{INSTAGRAM}">@olliesberlin</a>, und lasst uns ein &lt;3 da.\n</span></div>')
    before = sum(len(word) + 1 for word, folder in WORDS[:[folder for word, folder in WORDS].index("wir")])   # "ollie's karte " = 14
    page("wir/index.html", "u_u", "wir", under("wir", text + "\n" + choice(WIR_PICS, WIR_SHOWN)),
         style=WIR_STYLE.replace("BEFORE", str(before)))

    # <3
    page("<3/index.html", "<3", "<3", under("<3", small_list(HERZ, None)))
    for name, label, link, note, link_words in HERZ:
        img = f'<img src="{name}.jpg" alt="{escape(label)}">'
        if link:        # the picture is a link, and the words at its inside bottom are part of that link
            words = f'<span class="cap">{escape(link_words)}</span>' if link_words else ""
            img = f'<a href="{escape(link)}">{img}{words}</a>'
        page(f"<3/{name}.html", "<3", "<3", under("<3", small_list(HERZ, name, note, img, mid=True)))

    # impressum
    page("impressum/index.html", "[§]", None, f'<div class="row">{IMPRESSUM}</div>')


if __name__ == "__main__":
    build()
    print("ok:", SITE)
