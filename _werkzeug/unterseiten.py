"""Baut die Platzhalter-Unterseiten aus index.html (Kopf, Nav, Fuß werden übernommen).
Nach Änderungen an Nav/Kopf in index.html einfach neu laufen lassen:  python3 _werkzeug/unterseiten.py"""
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
idx = (root / "index.html").read_text()

PAGES = [
  ("team", "Team", "Unser Team", "Lehrerinnen, Lehrer und Schulleitung der Volksschule Teesdorf."),
  ("schulprofil", "Schulprofil", "Schulprofil", "Schwerpunkte und Angebote, die unseren Schulalltag prägen."),
  ("leitvorstellungen", "Leitvorstellungen", "Leitvorstellungen", "Die Freude am Lernen stärken: wofür wir als Schule stehen."),
  ("nachmittagsbetreuung", "Nachmittagsbetreuung", "Nachmittagsbetreuung", "Ganztagsschule seit 2018/19, gemeinsam mit der Volkshilfe."),
  ("elternverein", "Elternverein", "Elternverein", "Gemeinsam für unsere Kinder: Eltern, die mitgestalten."),
]

# 1) Untermenü in index.html korrekt verlinken
sub = idx[idx.index('<div class="sub">'):idx.index('</div></div></li>', idx.index('<div class="sub">'))]
new = sub
for slug, *_ in PAGES:
    new = new.replace('<a href="#schule">', f'<a href="{slug}.html">', 1)
idx = idx.replace(sub, new)
idx = idx.replace('<a class="tlink" href="#">Schulprofil, Team und Klassen</a>', '<a class="tlink" href="schulprofil.html">Schulprofil, Team und Klassen</a>')
(root / "index.html").write_text(idx)

head, rest = idx.split("<main>", 1)
foot = rest.split("</main>", 1)[1]
svg = re.search(r'<svg class="waves".*?</svg>', idx, re.S).group(0)

# Kopf/Fuß für Unterseiten: Anker auf die Startseite umbiegen
def fix(html):
    html = re.sub(r'href="#(aktuelles|schule|eltern|kontakt)"', r'href="index.html#\1"', html)
    html = html.replace('class="brand" href="#"', 'class="brand" href="index.html"')
    html = html.replace('<a href="#" aria-label="Zurück nach oben" data-tip="Nach oben">', '<a href="index.html" aria-label="Zur Startseite" data-tip="Zur Startseite">')
    return html

CSS = """  .hero.page{min-height:440px;align-items:flex-end}
  .hero.page .text{padding:170px 0 70px;max-width:640px}
  .hero.page h1{font-size:clamp(2.8rem,5.5vw,4.4rem)}
  .crumbs{font-size:.88rem;color:#DCE7D7;margin-bottom:18px}
  .crumbs a{color:#fff;text-decoration:none;border-bottom:1px solid rgba(255,255,255,.4)}
  .page-body{padding:90px 0 110px}
  .page-body .wrap{max-width:860px}
  .page-body h2{margin-top:56px}
  .page-body h2:first-child{margin-top:0}
  .page-body p{margin-top:14px}
  .ph-note{display:flex;gap:14px;align-items:flex-start;padding:18px 20px;border-radius:16px;background:var(--sand);border:1px dashed var(--line);color:var(--muted);font-size:.95rem;margin-bottom:48px}
  .ph-note .ic{color:var(--coral-ink);margin-top:2px}
  .ph{background:rgba(201,113,79,.12);color:var(--coral-ink);padding:0 4px;border-radius:4px}
  .team{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:22px;margin-top:28px}
  .team figure{margin:0;padding:18px;border-radius:18px;background:#fff;box-shadow:0 0 0 1px var(--line);text-align:center}
  .team img{width:96px;height:96px;border-radius:50%;object-fit:cover;background:#FAF8F2;margin:0 auto 12px;opacity:.85}
  .team b{display:block;color:var(--forest)}
  .team small{color:var(--muted)}
  .facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px;margin-top:26px}
  .facts div{padding:22px;border-radius:18px;background:#fff;box-shadow:0 0 0 1px var(--line)}
  .facts b{display:flex;gap:10px;align-items:center;color:var(--forest);margin-bottom:6px}
  .next{display:flex;flex-wrap:wrap;gap:10px;margin-top:70px;padding-top:30px;border-top:1px solid var(--line)}
  .next span{width:100%;font-size:.84rem;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);font-weight:600}
  .next a{padding:8px 16px;border-radius:14px;background:#fff;box-shadow:0 0 0 1px var(--line);color:var(--forest);text-decoration:none;font-weight:500;transition:background .25s ease}
  .next a:hover{background:var(--sand)}
"""

P = lambda t: f'<p>{t}</p>'
X = '<span class="ph">[Platzhalter]</span>'
def facts(items): return '<div class="facts">' + ''.join(f'<div><b><svg class="ic"><use href="#{i}"/></svg>{h}</b><span>{t}</span></div>' for i,h,t in items) + '</div>'

BODY = {
 "team": '<h2>Schulleitung</h2>' + P(f'Kurze Vorstellung der Schulleitung mit Foto. {X}') +
   '<h2>Lehrerinnen und Lehrer</h2>' + P(f'Porträts nur mit Einverständnis jeder Lehrkraft. {X}') +
   '<div class="team">' + ''.join(f'<figure><img src="assets/maskottchen.jpg" alt=""><b>Name</b><small>{r}</small></figure>' for r in ["Schulleitung","Klasse 1a","Klasse 1b","Klasse 2a","Klasse 2b","Klasse 3a","Vorschulklasse","Religion"]) + '</div>' +
   '<h2>Weitere Personen</h2>' + P(f'Sekretariat, Schulwart, Freizeitpädagogik. {X}'),
 "schulprofil": '<h2>Was uns ausmacht</h2>' + P(f'Einleitender Absatz zum Profil der Schule. {X}') +
   facts([("i-sun","Ganztags","Mittagessen und gelenkte Lernzeit, gemeinsam mit der Volkshilfe."),("i-book","Lesen","Lesepartnerschaften zwischen älteren und jüngeren Klassen."),("i-leaf","Draußen","Wandertage, Lehrausgänge und Projekttage.")]) +
   '<h2>Unterricht und Angebote</h2>' + P(f'Unverbindliche Übungen, Schwerpunkte, Projekte. {X}'),
 "leitvorstellungen": '<h2>Die Freude am Lernen stärken</h2>' + P(f'Unser Leitgedanke in einigen Sätzen erklärt. {X}') +
   '<h2>Wofür wir stehen</h2>' + facts([("i-people","Gemeinschaft",f"Text folgt. {X}"),("i-pen","Lernen",f"Text folgt. {X}"),("i-leaf","Verantwortung",f"Text folgt. {X}")]) +
   '<h2>Zusammenarbeit mit Eltern</h2>' + P(f'Wie Schule und Familie zusammenarbeiten. {X}'),
 "nachmittagsbetreuung": '<h2>Ganztagsschule seit 2018/19</h2>' + P(f'Ablauf des Nachmittags in Kürze. {X}') +
   facts([("i-meal","Mittagessen",f"Anbieter und Ablauf. {X}"),("i-pen","Lernzeit",f"Gelenkte Lernzeit mit Lehrpersonen. {X}"),("i-sun","Freizeit",f"Spiel, Bewegung und Ruhe. {X}")]) +
   '<h2>Anmeldung und Kosten</h2>' + P(f'Fristen, Formulare und Ansprechperson bei der Volkshilfe. {X}'),
 "elternverein": '<h2>Wer wir sind</h2>' + P(f'Vorstellung des Elternvereins und des Vorstands. {X}') +
   '<h2>Was wir unterstützen</h2>' + facts([("i-heart","Feste",f"Schulfeste und Feiern. {X}"),("i-leaf","Ausflüge",f"Zuschüsse für Lehrausgänge. {X}"),("i-book","Anschaffungen",f"Bücher, Spiele, Ausstattung. {X}")]) +
   '<h2>Mitmachen</h2>' + P(f'Mitgliedsbeitrag, Kontakt und nächste Termine. {X}'),
}

for slug, menu, title, lede in PAGES:
    h = fix(head).replace("</style>", CSS + "</style>", 1)
    h = re.sub(r"<title>.*?</title>", f"<title>{title} – Volksschule Teesdorf (Entwurf)</title>", h)
    h = h.replace(f'<a href="{slug}.html">', f'<a href="{slug}.html" aria-current="page">', 1)
    others = "".join(f'<a href="{s}.html">{m}</a>' for s, m, *_ in PAGES if s != slug)
    main = f'''<main>
  <div class="hero page" data-dark>
    {svg}
    <div class="wrap">
      <div class="text">
        <div class="crumbs"><a href="index.html">Start</a> · <a href="index.html#schule">Unsere Schule</a> · {menu}</div>
        <h1>{title}</h1>
        <p class="sub">{lede}</p>
      </div>
    </div>
  </div>
  <section class="page-body">
    <div class="wrap">
      <div class="ph-note"><svg class="ic"><use href="#i-info"/></svg><span>Platzhalterseite im Entwurf. Die Texte stimmt die Schule ab, Fotos von Personen kommen nur mit Einverständnis.</span></div>
      {BODY[slug]}
      <div class="next"><span>Mehr über unsere Schule</span>{others}</div>
    </div>
  </section>
</main>'''
    (root / f"{slug}.html").write_text(h + main + fix(foot))
    print("gebaut:", slug)
