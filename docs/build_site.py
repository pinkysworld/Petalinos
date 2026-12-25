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
    svg("faecher", 128, 160, put("topf", 14, 52, 104) + put("faecher", 13, 2, 102))
    svg("regenwolke", 128, 160, put("pfuetze", 26, 96, 76) + "".join(put("tropfen", x, y, 18) for x, y in ((34, 88), (56, 98), (80, 86))) + put("regenwolke", 8, 4, 112))
    svg("chamaeleon", 128, 160, put("chamaeleon", 0, 24, 128))
    svg("blasendose", 128, 160, put("blasendose", 4, 24, 120))
    pet = "".join(put("blatt_bluete", 96, 4, 128, f'transform="rotate({i * 45} 160 168)"') for i in range(8))
    svg("blume", 320, 336, pet + put("blume_froh", 96, 104, 128))
    for n in ("tor", "busch", "baum", "stern"):
        svg(n, 128, 128, put(n, 0, 0, 128))

T = {
"en": dict(file="index.html", other="de.html", otxt="Deutsch", lang="en",
  title="Petalinos – a garden tower defense game for kids aged 6 to 8",
  desc="Lay the garden path, place helpers and shoo the cheeky wasps away from the big flower. Six gardens, 24 levels, no ads and no in-app purchases.",
  head="A garden game for kids aged 6 to 8",
  lead="The wasps want to nibble the big flower. Kids lay a path through the garden, put helpers next to it and shoo the wasps away.",
  soon="For Windows: €3.99 in Germany, one-time purchase, with a free trial.<br>Android comes later, no date yet.", ms="en", ms_alt="Download from the Microsoft Store", trailer="Trailer with sound, 52 seconds",
  how="How to play", steps=[("path", "Lay the path", "The tiles join up on their own. A longer way gives the helpers more time."),
    ("build", "Place helpers", "Tap one or drag it into the garden. Tap it again to move it."),
    ("play", "Shoo!", "The wasps vanish in a puff of cloud and fly home in a huff.")],
  who="The garden helpers", helpers=[("faecher", "Fan", "Quick, and always after one wasp."), ("regenwolke", "Rain cloud", "Wet wings make slow wasps."),
    ("chamaeleon", "Chameleon", "Catches a wasp with its tongue and spits it out again. Yuck!"), ("blasendose", "Bubble pot", "Wraps a whole group in soap bubbles.")],
  gard="Six gardens, 24 levels", gardt="Meadow, orchard, pond, moon, pumpkin and magic garden. Each one has four rounds, and every round is a bit trickier than the last.",
  boss="Here comes the hornet", bosst="She is big, round and grumpy. If she reaches the flower, it says “Try again!” and there is an extra helper for the next go.",
  won="A meadow full of stickers", wont="Every finished level earns a sticker. Kids can stick it wherever they like on their own meadow.",
  par="For parents", parl=["For children aged 6 to 8. There is hardly any text to read: a pointing hand shows what to do.", "Nobody loses. A round can be tried again as often as you like, and unfinished gardens are saved.", "The wasps are shooed away, not killed. In a real garden: stay calm and don’t swat.",
    "No ads, no in-app purchases, no account and no links out of the game.", "The game collects no data and works without internet.", "A calm display setting with less movement.", "34 languages. The full privacy policy in the game is in English and German."],
  by="A game by", nav="For parents", cookies="This page sets no cookies.", imp="Legal notice", priv="Website privacy", game="Game privacy policy", gfile="privacy.html",
  alts={"path": "Garden with a gap in the path, marked by dashed circles", "build": "Fans, rain cloud, chameleon and bubble pots along the path in the pumpkin garden", "play": "Helpers shooing wasps in the orchard", "hornet": "The hornet arrives", "won": "Meadow with collected stickers", "pond": "The pond garden with water lilies", "magic": "The magic garden with crystals"}),
"de": dict(file="de.html", other="index.html", otxt="English", lang="de",
  title="Petalinos – Tower Defense im Garten für Kinder von 6 bis 8 Jahren",
  desc="Gartenweg legen, Helfer aufstellen und freche Wespen von der großen Blume verscheuchen. Sechs Gärten, 24 Stufen, keine Werbung und keine In-App-Käufe.",
  head="Ein Gartenspiel für Kinder von 6 bis 8 Jahren",
  lead="Die Wespen wollen an der großen Blume naschen. Kinder legen einen Weg durch den Garten, stellen Helfer daneben und verscheuchen sie.",
  soon="Für Windows: 3,99 € in Deutschland, einmalig, mit kostenloser Testversion.<br>Android kommt später, noch ohne Termin.", ms="de", ms_alt="Vom Microsoft Store herunterladen", trailer="Trailer mit Ton, 52 Sekunden",
  how="So wird gespielt", steps=[("path", "Weg legen", "Die Plättchen verbinden sich von selbst. Ein Umweg gibt den Helfern mehr Zeit."),
    ("build", "Helfer aufstellen", "Antippen oder in den Garten ziehen. Noch mal antippen, und er kann woanders hin."),
    ("play", "Husch!", "Die Wespen verschwinden in einer Puff-Wolke und fliegen beleidigt nach Hause.")],
  who="Die Gartenhelfer", helpers=[("faecher", "Fächer", "Flott, aber immer nur hinter einer Wespe her."), ("regenwolke", "Regenwolke", "Nasse Flügel machen Wespen langsam."),
    ("chamaeleon", "Chamäleon", "Schnappt eine Wespe mit der Zunge und spuckt sie wieder aus. Bäh!"), ("blasendose", "Seifenblasen-Dose", "Hüllt eine ganze Gruppe in Blasen.")],
  gard="Sechs Gärten, 24 Stufen", gardt="Wiese, Obstgarten, Teichgarten, Mondgarten, Kürbisgarten und Zaubergarten. Jeder hat vier Runden, und jede ist ein bisschen kniffliger als die davor.",
  boss="Da kommt die Hornisse", bosst="Sie ist groß, rund und schlecht gelaunt. Kommt sie bis zur Blume, heißt es „Nochmal!“, und für den nächsten Versuch gibt es einen Helfer dazu.",
  won="Eine Wiese voller Sticker", wont="Für jede geschaffte Stufe gibt es einen Sticker. Kinder kleben ihn auf ihrer Wiese dorthin, wo sie möchten.",
  par="Für Eltern", parl=["Für Kinder von 6 bis 8 Jahren. Zu lesen gibt es kaum etwas: Eine Hand zeigt, was zu tun ist.", "Niemand verliert. Eine Runde lässt sich beliebig oft wiederholen, und angefangene Gärten werden gespeichert.", "Die Wespen werden verscheucht, nicht getötet. Im echten Garten gilt: ruhig bleiben und nicht schlagen.",
    "Keine Werbung, keine In-App-Käufe, kein Konto und keine Links aus dem Spiel heraus.", "Das Spiel sammelt keine Daten und läuft ohne Internet.", "Ruhige Darstellung mit weniger Bewegung einstellbar.", "34 Sprachen. Die vollständige Datenschutzerklärung im Spiel gibt es auf Deutsch und Englisch."],
  by="Ein Spiel von", nav="Für Eltern", cookies="Diese Seite setzt keine Cookies.", imp="Impressum", priv="Datenschutz der Website", game="Datenschutz im Spiel", gfile="datenschutz.html",
  alts={"path": "Garten mit Lücke im Weg, markiert durch gestrichelte Kreise", "build": "Fächer, Regenwolke, Chamäleon und Seifenblasen-Dosen am Weg im Kürbisgarten", "play": "Helfer verscheuchen Wespen im Obstgarten", "hornet": "Die Hornisse kommt", "won": "Wiese mit gesammelten Stickern", "pond": "Der Teichgarten mit Seerosen", "magic": "Der Zaubergarten mit Kristallen"}),
}
CSS = """
:root{--ink:#4a2d1c;--sky:#7cc9f5;--grass:#a5dc62;--cream:#fff8e6;--pink:#b8396f}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--cream);color:var(--ink);font:18px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
h1,h2,h3{font-family:ui-rounded,"SF Pro Rounded","Arial Rounded MT Bold","Trebuchet MS",system-ui,sans-serif;font-weight:800;line-height:1.18;margin:0 0 .5em;text-wrap:balance}
h1{font-size:clamp(28px,4.4vw,46px)}h2{font-size:clamp(27px,3.8vw,38px)}h3{font-size:22px;margin-bottom:.2em}p{margin:0 0 14px}
img,video{max-width:100%;height:auto;display:block}.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
a{color:#0b5e86}a:focus-visible,video:focus-visible{outline:3px solid var(--pink);outline-offset:3px}
nav{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:16px 0}
nav a{white-space:nowrap;color:var(--ink);text-decoration:none;font-weight:700}.brand{display:flex;align-items:center;gap:10px;font-size:20px}.brand img{width:42px;height:42px;border-radius:11px}.links{display:flex;gap:20px}
.hero{background:linear-gradient(var(--sky),#c9ecff);text-align:center;position:relative;overflow:hidden;padding-bottom:150px}
.logo{width:min(560px,88%);margin:14px auto 18px}.lead{font-size:clamp(18px,2.2vw,21px);max-width:660px;margin:0 auto 16px}
.ms{display:block;width:200px;margin:4px auto 16px}.ms img{width:200px}.ms:focus-visible{outline:3px solid var(--pink);outline-offset:3px}
.soon{display:inline-block;background:#fff;border:3px solid var(--ink);border-radius:20px;padding:7px 20px;font-weight:700;margin-bottom:46px}
.shot{width:100%;border:4px solid var(--ink);border-radius:22px;box-shadow:0 8px 0 rgba(74,45,28,.16);background:#a6e0ff}
.film{position:relative;z-index:2;max-width:920px;margin:0 auto}.film .cap{margin:12px 0 0;font-size:16px}
.film .fly{position:absolute;width:104px;z-index:3;pointer-events:none;animation:bob 3.4s ease-in-out infinite}.f1{left:-62px;top:-46px}.f2{right:-56px;top:38%;animation-delay:-1.6s!important}
.hill{position:absolute;left:-10%;width:120%;bottom:-1px;height:190px}
@keyframes bob{50%{translate:10px 14px;rotate:5deg}}
section{padding:60px 0}.grass{background:var(--grass)}.sky{background:#dff3ff}
.steps{display:grid;gap:26px;grid-template-columns:repeat(3,1fr)}.steps .shot{margin-bottom:16px}
.cards{display:grid;gap:20px;grid-template-columns:repeat(4,1fr)}.card{background:var(--cream);border:4px solid var(--ink);border-radius:24px;padding:20px 18px;text-align:center}.card img{height:140px;margin:0 auto 12px}.card p{margin:0}
.two{display:grid;grid-template-columns:1fr 1fr;gap:24px}.feature{display:grid;grid-template-columns:1fr 1.35fr;gap:36px;align-items:center}.feature+.feature{margin-top:52px}.feature.r .txt{order:2}.feature.r{grid-template-columns:1.35fr 1fr}
.parents{background:#fff;border-block:4px solid var(--ink)}ul{padding-left:1.15em;margin:0;max-width:820px}li{margin:0 0 9px}li::marker{color:var(--pink)}
footer{text-align:center;padding:36px 0 46px;font-size:16px}footer p{margin:10px 0 0}.studio{display:inline-block;color:var(--ink);text-decoration:none;margin-bottom:16px}.studio img{width:270px;margin:6px auto 0}.flinks{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 22px}
@media(max-width:1100px){.film .fly{width:76px}.f1{left:-8px;top:-52px}.f2{display:none}}
@media(max-width:820px){.links{gap:14px;font-size:16px}.steps,.two,.feature,.feature.r{grid-template-columns:1fr}.feature{gap:20px}.feature.r .txt{order:0}.cards{grid-template-columns:repeat(2,1fr);gap:14px}.card{padding:16px 12px}.card img{height:104px}section{padding:44px 0}.hero{padding-bottom:110px}.hill{height:120px}}
@media(prefers-reduced-motion:reduce){.fly{animation:none!important}html{scroll-behavior:auto}}
"""

def page(t):
    L = "de" if t["lang"] == "de" else "en"
    im = lambda n: f'<img class="shot" src="img/{L}_{n}.jpg" width="1280" height="800" alt="{t["alts"][n]}" loading="lazy">'
    steps = "".join(f"<div>{im(n)}<h3>{h}</h3><p>{p}</p></div>" for n, h, p in t["steps"])
    helpers = "".join(f'<div class="card"><img src="img/{n}.svg" alt="" width="112" height="140"><h3>{h}</h3><p>{p}</p></div>' for n, h, p in t["helpers"])
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title><meta name="description" content="{t['desc']}">
<meta property="og:title" content="{t['title']}"><meta property="og:description" content="{t['desc']}"><meta property="og:type" content="website"><meta property="og:image" content="{URL}img/{L}_play.jpg">
<link rel="canonical" href="{URL}{'' if L == 'en' else 'de.html'}"><link rel="alternate" hreflang="en" href="{URL}"><link rel="alternate" hreflang="de" href="{URL}de.html">
<link rel="icon" href="img/icon.svg" type="image/svg+xml"><style>{CSS}</style></head><body>
<header class="hero"><div class="wrap"><nav><a class="brand" href="{'./' if L == 'en' else 'de.html'}"><img src="img/icon.svg" alt="" width="42" height="42">Petalinos</a><div class="links"><a href="#eltern">{t['nav']}</a><a href="{t['other']}" hreflang="{'en' if L == 'de' else 'de'}">{t['otxt']}</a></div></nav>
<img class="logo" src="img/schriftzug.svg" alt="Petalinos" width="1500" height="438"><h1>{t['head']}</h1><p class="lead">{t['lead']}</p><a class="ms" href="https://apps.microsoft.com/detail/9NVDCH9370ML?cid=website"><img src="img/ms-store-{t['ms']}.svg" alt="{t['ms_alt']}" width="200" height="55"></a><p class="soon">{t['soon']}</p>
<div class="film"><img class="fly f1" src="img/wespe.svg" alt="" width="128" height="128"><img class="fly f2" src="img/biene.svg" alt="" width="128" height="128"><video class="shot" controls playsinline preload="none" poster="img/{L}_trailer.jpg" width="1280" height="720" aria-label="{t['trailer']}"><source src="img/trailer_{L}.mp4" type="video/mp4"></video><p class="cap">{t['trailer']}</p></div></div>
<svg class="hill" viewBox="0 0 1200 190" preserveAspectRatio="none" aria-hidden="true"><path d="M0 90Q300 0 620 70T1200 50V190H0z" fill="#8fd06a"/><path d="M0 150Q340 60 700 120T1200 110V190H0z" fill="#fff8e6"/></svg></header>
<main><section><div class="wrap"><h2>{t['how']}</h2><div class="steps">{steps}</div></div></section>
<section class="grass"><div class="wrap"><h2>{t['who']}</h2><div class="cards">{helpers}</div></div></section>
<section><div class="wrap"><h2>{t['gard']}</h2><p class="intro">{t['gardt']}</p><div class="two">{im('pond')}{im('magic')}</div></div></section>
<section class="sky"><div class="wrap"><div class="feature"><div class="txt"><h2>{t['boss']}</h2><p>{t['bosst']}</p></div>{im('hornet')}</div><div class="feature r">{im('won')}<div class="txt"><h2>{t['won']}</h2><p>{t['wont']}</p></div></div></div></section>
<section class="parents" id="eltern"><div class="wrap"><h2>{t['par']}</h2><ul>{''.join(f'<li>{x}</li>' for x in t['parl'])}</ul></div></section></main>
<footer class="wrap"><a class="studio" href="https://minh.systems/">{t['by']}<img src="img/studio.svg" alt="Minh Nguyen Studios"></a><div class="flinks"><a href="{t['gfile']}">{t['game']}</a><a href="https://minh.systems/datenschutz/">{t['priv']}</a><a href="https://minh.systems/impressum/">{t['imp']}</a></div><p>© 2026 Minh Nguyen Studios. {t['cookies']}</p></footer>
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
open(os.path.join(HERE, "img", "schriftzug.svg"), "w").write(open(os.path.join(GFX, "schriftzug.svg")).read())
for t in T.values():
    open(os.path.join(HERE, t["file"]), "w").write(page(t))
for L, t in P.items():
    open(os.path.join(HERE, t["file"]), "w").write(privacy(L, t))
print("fertig")
