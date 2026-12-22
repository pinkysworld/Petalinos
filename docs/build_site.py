#!/usr/bin/env python3
"""Baut index.html (Englisch) und de.html (Deutsch) sowie die Figuren aus dem Spielprojekt."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
GFX = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/Developer/GartenBastion/assets/gfx")
URL = "https://minh.systems/Petalinos/"

def part(n):
    t = open(os.path.join(GFX, n + ".svg")).read()
    return re.search(r'viewBox="([^"]+)"', t).group(1), t[t.index(">") + 1:t.rindex("</svg>")]

def put(n, x, y, s, extra=""):
    vb, inner = part(n)
    g = f'<svg x="{x}" y="{y}" width="{s}" height="{s}" viewBox="{vb}" overflow="visible">{inner}</svg>'
    return f"<g {extra}>{g}</g>" if extra else g

def svg(name, w, h, body):
    open(os.path.join(HERE, "img", name + ".svg"), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{body}</svg>\n')

def figures():
    wings = lambda x, y, s: "".join(put("fluegel", x, y, s, f'transform="rotate({a} {x + s * .2} {y + s * .95})"') for a in (-24, 6))
    svg("wespe", 128, 128, wings(36, 0, 62) + put("wespe", 0, 0, 128))
    svg("hornisse", 128, 140, wings(38, 0, 62) + put("hornisse", 0, 12, 128))
    svg("biene", 128, 128, wings(34, 4, 58) + put("biene", 0, 0, 128))
    svg("klatsche", 128, 160, put("klatsche_topf", 14, 52, 104) + put("klatsche", 16, 2, 98))
    svg("regenwolke", 128, 160, put("pfuetze", 26, 96, 76) + "".join(put("tropfen", x, y, 18) for x, y in ((34, 88), (56, 98), (80, 86))) + put("regenwolke", 8, 4, 112))
    svg("chamaeleon", 128, 160, put("chamaeleon", 0, 24, 128))
    svg("spray", 128, 160, put("spray", 4, 24, 120))
    pet = "".join(put("blatt_bluete", 96, 4, 128, f'transform="rotate({i * 45} 160 168)"') for i in range(8))
    svg("blume", 320, 336, pet + put("blume_froh", 96, 104, 128))
    for n in ("tor", "busch", "baum", "stern"):
        svg(n, 128, 128, put(n, 0, 0, 128))

T = {
"en": dict(file="index.html", other="de.html", otxt="Deutsch", lang="en",
  title="Petalinos – a garden tower defense for children (in development)",
  desc="A garden game for children in development: lay the path, set up funny garden helpers and shoo the cheeky wasps away from the flower.",
  badge="In development", tag="Shoo, cheeky wasps!",
  lead="The wasps want to nibble the big flower. Lay the garden path, set up funny helpers and send the wasps off in a huff. At the end, the big fat hornet comes buzzing in.",
  how="How it works", steps=[("path", "1. Lay the path", "Path tiles join up by themselves, nothing needs turning. A longer way gives you more time."),
    ("build", "2. Set up helpers", "Tap or drag a helper into the garden. If you change your mind, tap it and place it again."),
    ("play", "3. Shoo!", "The wasps disappear in a puff of cloud and fly off, very offended.")],
  who="Your garden helpers", helpers=[("klatsche", "Fly swatter", "Swats quickly, one wasp at a time."), ("regenwolke", "Rain cloud", "Makes wings wet, and wet wasps are slow."),
    ("chamaeleon", "Chameleon", "Snaps with its tongue, then spits the wasp out again. Yuck!"), ("spray", "Scent spray", "A puff of scent for a whole group.")],
  boss="And then: the hornet", bosst="Big, round and in a very bad mood. If she does get to nibble the flower, nothing is lost: it says “Try again!”, the flower is whole again and you get an extra helper.",
  par="For parents", parl=["Intended for children aged about 5 to 8.", "Hardly any text: symbols and a pointing hand show what to do.", "Wasps are shooed away, never killed. Bees are the good ones.", "The prototype has no ads, no in-app purchases, no links and collects no data. We plan to keep it that way.", "Works by touch in landscape format and also with a mouse."],
  state="Where things stand", statet="There is a first playable prototype with three gardens, each of which can be played a second time as a star round. The game is not available yet, and there is no release date.",
  shots="Pictures from the prototype", made="Made with Godot Engine.", cookies="This page sets no cookies.", imp="Imprint", priv="Website privacy", game="Game privacy policy", gfile="privacy.html",
  alts={"path": "Garden with a gap in the path marked by dashed circles", "build": "Placing a helper beside the path", "play": "Helpers shooing wasps on the path", "hornet": "The hornet makes her entrance", "won": "Sticker reward after winning"}),
"de": dict(file="de.html", other="index.html", otxt="English", lang="de",
  title="Petalinos: Die Blumenbande – Garten-Tower-Defense für Kinder (in Entwicklung)",
  desc="Ein Gartenspiel für Kinder in Entwicklung: Weg legen, lustige Gartenhelfer aufstellen und freche Wespen von der Blume vertreiben.",
  badge="In Entwicklung", tag="Husch, freche Wespen!",
  lead="Die Wespen wollen an der großen Blume naschen. Leg den Gartenweg, stell lustige Helfer auf und schick die Wespen beleidigt nach Hause. Zum Schluss brummt die fette Hornisse heran.",
  how="So geht’s", steps=[("path", "1. Weg legen", "Wegplättchen verbinden sich von selbst, nichts muss gedreht werden. Ein Umweg verschafft dir mehr Zeit."),
    ("build", "2. Helfer aufstellen", "Antippen oder in den Garten ziehen. Anders überlegt? Noch einmal antippen und neu hinstellen."),
    ("play", "3. Husch!", "Die Wespen verschwinden in einer Puff-Wolke und fliegen beleidigt davon.")],
  who="Deine Gartenhelfer", helpers=[("klatsche", "Fliegenklatsche", "Klatscht flott, immer eine Wespe."), ("regenwolke", "Regenwolke", "Macht Flügel nass, und nasse Wespen sind langsam."),
    ("chamaeleon", "Chamäleon", "Schnappt mit der Zunge zu und spuckt die Wespe wieder aus. Bäh!"), ("spray", "Duft-Spray", "Eine Duftwolke für die ganze Gruppe.")],
  boss="Und dann: die Hornisse", bosst="Groß, rund und richtig schlecht gelaunt. Nascht sie doch an der Blume, ist nichts verloren: Dann heißt es „Nochmal!“, die Blume ist wieder heil und du bekommst einen Helfer dazu.",
  par="Für Eltern", parl=["Gedacht für Kinder von etwa 5 bis 8 Jahren.", "Kaum Text: Symbole und eine zeigende Hand machen vor, was zu tun ist.", "Wespen werden vertrieben, nie getötet. Bienen sind die Guten.", "Der Prototyp enthält keine Werbung, keine In-App-Käufe und keine Links und erhebt keine Daten. So soll es bleiben.", "Bedienung per Finger im Querformat, mit der Maus geht es auch."],
  state="Wie weit ist das Spiel?", statet="Es gibt einen ersten spielbaren Prototyp mit drei Gärten, die sich ein zweites Mal als Sternenrunde spielen lassen. Das Spiel ist noch nicht erhältlich, und es gibt noch keinen Termin.",
  shots="Bilder aus dem Prototyp", made="Erstellt mit der Godot Engine.", cookies="Diese Seite setzt keine Cookies.", imp="Impressum", priv="Datenschutz der Website", game="Datenschutz im Spiel", gfile="datenschutz.html",
  alts={"path": "Garten mit Lücke im Weg, markiert durch gestrichelte Kreise", "build": "Ein Helfer wird neben den Weg gestellt", "play": "Helfer vertreiben Wespen auf dem Weg", "hornet": "Großer Auftritt der Hornisse", "won": "Sticker als Belohnung nach dem Sieg"}),
}
CSS = """
:root{--ink:#4a2d1c;--sky:#a6e0ff;--grass:#a5dc62;--cream:#fff8e6;--wood:#c98b4f;--pink:#b8396f;--sun:#ffd23f}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--cream);color:var(--ink);font:18px/1.6 ui-rounded,"SF Pro Rounded","Nunito",system-ui,"Segoe UI",Roboto,sans-serif}
img{max-width:100%;height:auto;display:block}.wrap{max-width:1100px;margin:0 auto;padding:0 22px}
a{color:#0b5e86}a:focus-visible{outline:3px solid var(--pink);outline-offset:3px}
h1{font-size:clamp(38px,6.4vw,68px);line-height:1.08;margin:14px 0;font-weight:800;text-wrap:balance}
h2{font-size:clamp(28px,4vw,40px);line-height:1.15;margin:0 0 22px;font-weight:800;text-wrap:balance}h3{margin:14px 0 4px;font-size:22px}p{margin:0 0 12px}
.hero{background:linear-gradient(#a6e0ff 0 62%,#8fd06a 62% 100%);position:relative;overflow:hidden}
.hero:after{content:"";position:absolute;left:-20%;right:-20%;top:57%;height:900px;border-radius:50%;background:var(--grass)}
.hero .wrap{position:relative;z-index:1;display:grid;grid-template-columns:1.15fr 1fr;gap:28px;align-items:center;min-height:620px;padding-top:80px;padding-bottom:48px}
.tag{font-size:clamp(24px,3.4vw,34px);line-height:1.2;font-weight:800;color:var(--pink)}.lead{font-size:20px;max-width:34em}.badge{display:inline-block;background:var(--cream);border:3px solid var(--wood);border-radius:99px;padding:3px 16px;font-weight:700;font-size:15px}
.lang{position:absolute;z-index:3;top:16px;right:22px;background:var(--cream);border-radius:99px;padding:9px 18px;font-weight:700;text-decoration:none;color:var(--ink)}
.stage{position:relative;aspect-ratio:1;max-width:440px;margin:auto;width:100%}
.stage .f{position:absolute;inset:16% 4% 0 16%;width:80%}.stage .w{position:absolute;width:32%;animation:bob 3s ease-in-out infinite}
.w1{left:0;top:2%}.w2{right:0;top:0;animation-delay:-1.4s!important}
@keyframes bob{50%{translate:14px 12px;rotate:4deg}}@media(prefers-reduced-motion:reduce){.stage .w{animation:none}html{scroll-behavior:auto}}
section{padding:64px 0}.g{background:#e9f7cf}.b{background:#dff3ff}
.steps,.helpers{display:grid;gap:24px;grid-template-columns:repeat(3,1fr)}.helpers{grid-template-columns:repeat(4,1fr)}
.steps img,.shot{border-radius:18px;border:5px solid var(--wood)}
.helpers div{text-align:center}.helpers img{height:150px;margin:0 auto}
.two{display:grid;grid-template-columns:1fr 1.25fr;gap:36px;align-items:center}
ul{padding-left:1.2em;margin:0}li{margin:0 0 10px}li::marker{color:var(--pink)}
footer{background:var(--ink);color:#fbe9cf;padding:30px 0;font-size:16px}footer a{color:#ffe08a}footer .wrap{display:flex;flex-wrap:wrap;gap:8px 24px}
@media(max-width:820px){.hero .wrap,.two,.steps{grid-template-columns:1fr}.helpers{grid-template-columns:repeat(2,1fr)}.hero .wrap{padding-top:76px;min-height:0}.stage{max-width:300px}section{padding:46px 0}}
"""

def page(t):
    L = "de" if t["lang"] == "de" else "en"
    im = lambda n, lazy=True, cls="": f'<img src="img/{L}_{n}.jpg" width="1280" height="800" alt="{t["alts"][n]}"{" loading=lazy" if lazy else ""}{cls}>'
    steps = "".join(f"<div>{im(n)}<h3>{h}</h3><p>{p}</p></div>" for n, h, p in t["steps"])
    helpers = "".join(f'<div><img src="img/{n}.svg" alt="" width="120" height="150"><h3>{h}</h3><p>{p}</p></div>' for n, h, p in t["helpers"])
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title><meta name="description" content="{t['desc']}">
<meta property="og:title" content="{t['title']}"><meta property="og:description" content="{t['desc']}"><meta property="og:type" content="website"><meta property="og:image" content="{URL}img/{L}_play.jpg">
<link rel="canonical" href="{URL}{'' if L == 'en' else 'de.html'}"><link rel="alternate" hreflang="en" href="{URL}"><link rel="alternate" hreflang="de" href="{URL}de.html">
<link rel="icon" href="img/icon.svg" type="image/svg+xml"><style>{CSS}</style></head><body>
<header class="hero"><a class="lang" href="{t['other']}" hreflang="{'en' if L == 'de' else 'de'}">{t['otxt']}</a><div class="wrap"><div>
<span class="badge">{t['badge']}</span><h1>Petalinos</h1><p class="tag">{t['tag']}</p><p class="lead">{t['lead']}</p></div>
<div class="stage"><img class="f" src="img/blume.svg" alt="" width="320" height="336"><img class="w w1" src="img/wespe.svg" alt="" width="128" height="128"><img class="w w2" src="img/biene.svg" alt="" width="128" height="128"></div></div></header>
<main><section><div class="wrap"><h2>{t['how']}</h2><div class="steps">{steps}</div></div></section>
<section class="g"><div class="wrap"><h2>{t['who']}</h2><div class="helpers">{helpers}</div></div></section>
<section class="b"><div class="wrap two"><div><h2>{t['boss']}</h2><p>{t['bosst']}</p></div>{im('hornet', cls=' class="shot"')}</div></section>
<section><div class="wrap two"><div><h2>{t['par']}</h2><ul>{''.join(f'<li>{x}</li>' for x in t['parl'])}</ul></div>{im('won', cls=' class="shot"')}</div></section>
<section class="g"><div class="wrap"><h2>{t['state']}</h2><p class="lead">{t['statet']}</p></div></section></main>
<footer><div class="wrap"><span>© 2026 <a href="https://minh.systems/">Minh Nguyen Studios</a></span><a href="https://minh.systems/impressum/">{t['imp']}</a><a href="{t['gfile']}">{t['game']}</a><a href="https://minh.systems/datenschutz/">{t['priv']}</a><span>{t['made']}</span><span>{t['cookies']}</span></div></footer>
</body></html>
"""

MAIL = "mip [at] gmx.biz"
P = {
"en": dict(file="privacy.html", other="datenschutz.html", otxt="Deutsch", home="index.html", back="← Petalinos", title="Privacy Policy – Petalinos",
  desc="Privacy policy for the game Petalinos: no ads, no tracking, no accounts, no data collection.", date="As of 22 December 2026",
  parts=[("In short", "Petalinos has no ads, no in-app purchases, no analytics or tracking tools, no accounts and no server of its own. The game does not send us any personal data."),
    ("Who is responsible", f'Michel Nguyen, Minh Nguyen Studios. The postal address is in the <a href="https://minh.systems/impressum/">legal notice</a>. Email: {MAIL}'),
    ("What is stored on the device", "Collected stickers, unfinished gardens, the sound and music settings and the chosen language. The game needs this so that children can carry on later. On Windows the game also writes a technical log file. All of this stays on the device. Uninstalling the Android version deletes the saved game."),
    ("Internet and permissions", "The Android version asks for no permissions and has no internet access. The game’s data is excluded from Android’s automatic backup. The Windows version sends no data to us either."),
    ("Children", "Petalinos is made for children. There are no links out of the game, no chat and no way to contact other people. We do not knowingly collect any data from children."),
    ("The stores", "If you get the game from Google Play or the Microsoft Store, the store handles the download, payment and updates under its own privacy policy. Stores can show us summarised figures, such as downloads or crashes. These do not tell us who you are."),
    ("If you write to us", "We use your email address and your message only to answer you, and delete them when they are no longer needed for that and no legal duty to keep them applies (Art. 6(1)(b) or (f) GDPR)."),
    ("Your rights", 'Under the GDPR you have the right to access, rectification, erasure, restriction of processing, data portability and objection, and you can complain to a data protection authority. As we receive no data from the game, this mainly concerns emails to us. Details and the authority responsible for us are in the <a href="https://minh.systems/datenschutz/">privacy policy of our websites</a>, which also covers this page.'),
    ("Changes", "If the game changes in a way that affects data, we will update this page first.")]),
"de": dict(file="datenschutz.html", other="privacy.html", otxt="English", home="de.html", back="← Petalinos", title="Datenschutzerklärung – Petalinos",
  desc="Datenschutzerklärung für das Spiel Petalinos: keine Werbung, kein Tracking, keine Konten, keine Datenerhebung.", date="Stand: 22. Dezember 2026",
  parts=[("Kurz gesagt", "Petalinos hat keine Werbung, keine In-App-Käufe, keine Analyse- oder Tracking-Werkzeuge, keine Konten und keinen eigenen Server. Das Spiel sendet uns keine personenbezogenen Daten."),
    ("Wer verantwortlich ist", f'Michel Nguyen, Minh Nguyen Studios. Die Anschrift steht im <a href="https://minh.systems/impressum/">Impressum</a>. E-Mail: {MAIL}'),
    ("Was auf dem Gerät gespeichert wird", "Gesammelte Sticker, angefangene Gärten, die Einstellungen für Ton und Musik und die gewählte Sprache. Das braucht das Spiel, damit Kinder später weiterspielen können. Unter Windows schreibt das Spiel außerdem eine technische Protokolldatei. Alles bleibt auf dem Gerät. Wird die Android-Version deinstalliert, ist der Spielstand gelöscht."),
    ("Internet und Berechtigungen", "Die Android-Version verlangt keine Berechtigungen und hat keinen Zugriff auf das Internet. Die Daten des Spiels sind von der automatischen Android-Sicherung ausgenommen. Auch die Windows-Version sendet uns keine Daten."),
    ("Kinder", "Petalinos ist für Kinder gemacht. Es gibt keine Links aus dem Spiel heraus, keinen Chat und keine Möglichkeit, mit anderen in Kontakt zu treten. Wir erheben wissentlich keine Daten von Kindern."),
    ("Die Stores", "Wer das Spiel über Google Play oder den Microsoft Store bezieht, für den wickelt der Store Laden, Bezahlen und Updates nach seinen eigenen Datenschutzbestimmungen ab. Die Stores können uns zusammengefasste Zahlen zeigen, etwa zu Downloads oder Abstürzen. Daraus erfahren wir nicht, wer du bist."),
    ("Wenn du uns schreibst", "Wir verwenden deine E-Mail-Adresse und deine Nachricht nur, um dir zu antworten, und löschen sie, sobald sie dafür nicht mehr nötig sind und keine gesetzliche Aufbewahrungspflicht besteht (Art. 6 Abs. 1 lit. b bzw. f DSGVO)."),
    ("Deine Rechte", 'Nach der DSGVO hast du das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch und kannst dich bei einer Datenschutzbehörde beschweren. Da wir aus dem Spiel keine Daten erhalten, betrifft das vor allem E-Mails an uns. Einzelheiten und die für uns zuständige Behörde stehen in der <a href="https://minh.systems/datenschutz/">Datenschutzerklärung unserer Websites</a>, die auch für diese Seite gilt.'),
    ("Änderungen", "Ändert sich am Spiel etwas, das Daten betrifft, passen wir zuerst diese Seite an.")]),
}

def privacy(L, t):
    body = "".join(f"<h2>{h}</h2><p>{p}</p>" for h, p in t["parts"])
    return f"""<!DOCTYPE html>
<html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title><meta name="description" content="{t['desc']}">
<link rel="canonical" href="{URL}{t['file']}"><link rel="alternate" hreflang="en" href="{URL}privacy.html"><link rel="alternate" hreflang="de" href="{URL}datenschutz.html">
<link rel="icon" href="img/icon.svg" type="image/svg+xml"><style>{CSS}
.doc{{max-width:760px;padding-top:26px;padding-bottom:56px}}.doc h1{{font-size:clamp(28px,5vw,46px);hyphens:auto}}.doc h2{{font-size:23px;margin:30px 0 6px}}.doc nav{{display:flex;justify-content:space-between;font-weight:700}}</style></head><body>
<main class="wrap doc"><nav><a href="{t['home']}">{t['back']}</a><a href="{t['other']}" hreflang="{'en' if L == 'de' else 'de'}">{t['otxt']}</a></nav>
<h1>{t['title'].split(' – ')[0]}</h1><p>Petalinos · {t['date']}</p>{body}</main></body></html>
"""

figures()
for t in T.values():
    open(os.path.join(HERE, t["file"]), "w").write(page(t))
for L, t in P.items():
    open(os.path.join(HERE, t["file"]), "w").write(privacy(L, t))
print("fertig")
