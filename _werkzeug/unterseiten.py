"""Baut Nav (eine Quelle) und alle Unterseiten des Entwurfs.
index.html liefert Kopf-CSS, Icons und Fuß; die Nav wird hier definiert und in ALLE Seiten geschrieben.
Aufruf:  python3 _werkzeug/unterseiten.py
"""
import re, pathlib, html
root = pathlib.Path(__file__).resolve().parent.parent
idx_path = root / "index.html"
idx = idx_path.read_text()

TBD = '<span class="tbd">[Platzhalter]</span>'

# ---------------------------------------------------------------- Menü (eine Quelle)
SCHULE = [
  ("team", "Team", "Lehrerinnen, Lehrer und Schulleitung", "i-people"),
  ("schulprofil", "Schulprofil", "Schwerpunkte und Angebote", "i-book"),
  ("leitvorstellungen", "Leitvorstellungen", "Wofür wir als Schule stehen", "i-leaf"),
  ("nachmittagsbetreuung", "Nachmittagsbetreuung", "Ganztagsschule mit der Volkshilfe", "i-sun"),
  ("elternverein", "Elternverein", "Gemeinsam für unsere Kinder", "i-heart"),
  ("chronik", "Chronik", "Vier Gemeinden, eine Schule", "i-clock"),
]
ELTERN = [
  ("termine", "Termine & Ferien", "Schuljahr 2026/27 im Überblick", "i-cal"),
  ("unterrichtszeiten", "Unterrichtszeiten", "Stunden, Pausen, Ganztag", "i-clock"),
  ("krankmeldung", "Krankmeldung", "Wenn Ihr Kind nicht kommen kann", "i-bed"),
  ("schuleinschreibung", "Schuleinschreibung", "Ablauf für Schulanfänger", "i-pen"),
  ("downloads", "Downloads", "Formulare und Informationsblätter", "i-file"),
]

def sub(items, current):
    out = []
    for slug, title, desc, ic in items:
        cur = ' aria-current="page"' if slug == current else ""
        out.append(f'          <a href="{slug}.html"{cur}><span class="ib"><svg class="ic"><use href="#{ic}"/></svg></span><span><b>{title}</b><small>{desc}</small></span></a>')
    return "\n".join(out)

def nav(current, home):
    top = '<a href="#top" aria-label="Zurück nach oben" data-tip="Nach oben">' if home else '<a href="index.html" aria-label="Zur Startseite" data-tip="Zur Startseite">'
    on = lambda group: ' class="on"' if current in group else ""
    return f'''<nav id="menu" class="glass"><ul>
      <li class="nav-logo">{top}<img src="assets/logo.png" alt=""><span>VS Teesdorf</span></a></li>
      <li><a href="aktuelles.html"{' class="on"' if current in ("aktuelles","beitrag") else ""}>Aktuelles</a></li>
      <li class="has-sub"><a href="team.html"{on([s[0] for s in SCHULE])} aria-haspopup="true">Unsere Schule<i class="caret" aria-hidden="true"></i></a>
        <div class="subnav"><div class="sub-in">
{sub(SCHULE, current)}
        </div></div></li>
      <li class="has-sub"><a href="termine.html"{on([s[0] for s in ELTERN])} aria-haspopup="true">Für Eltern<i class="caret" aria-hidden="true"></i></a>
        <div class="subnav"><div class="sub-in">
{sub(ELTERN, current)}
        </div></div></li>
      <li class="search"><button type="button" aria-label="Suche öffnen" aria-expanded="false"><svg class="ic"><use href="#i-search"/></svg></button><form role="search"><svg class="ic"><use href="#i-search"/></svg><input type="search" placeholder="Website durchsuchen …" aria-label="Website durchsuchen"><small>Enter springt zum nächsten Treffer</small><div class="sres" hidden></div></form></li>
      <li><a class="pill" href="kontakt.html"{' aria-current="page"' if current=="kontakt" else ""}>Kontakt</a></li>
    </ul></nav>'''

NAV_RE = re.compile(r'<nav id="menu" class="glass">.*?</ul></nav>', re.S)

# ---------------------------------------------------------------- Startseite: Nav + Links
idx = NAV_RE.sub(lambda m: nav("index", True), idx, count=1)
idx = idx.replace('<a class="brand" href="#">', '<a class="brand" href="#top">')
REPL = [
  ('<a class="tlink" href="#">Alle Beiträge', '<a class="tlink" href="aktuelles.html">Alle Beiträge'),
  ('<a class="more" href="#">Alle Termine 2026/27', '<a class="more" href="termine.html">Alle Termine 2026/27'),
  ('<a class="more" href="#">Stundentafel', '<a class="more" href="unterrichtszeiten.html">Stundentafel'),
  ('<li><a href="#"><svg class="ic"><use href="#i-meal"/>', '<li><a href="nachmittagsbetreuung.html"><svg class="ic"><use href="#i-meal"/>'),
  ('<li><a href="#"><svg class="ic"><use href="#i-people"/>', '<li><a href="team.html"><svg class="ic"><use href="#i-people"/>'),
  ('<li><a href="#"><svg class="ic"><use href="#i-pen"/>', '<li><a href="schuleinschreibung.html"><svg class="ic"><use href="#i-pen"/>'),
  ('<a class="tlink" href="#eltern">Alle Termine</a>', '<a class="tlink" href="termine.html">Alle Termine</a>'),
  ('<a href="#">Impressum</a><a href="#">Datenschutz</a>', '<a href="impressum.html">Impressum</a><a href="datenschutz.html">Datenschutz</a>'),
]
for a, b in REPL:
    idx = idx.replace(a, b)
idx = re.sub(r'<a class="post" href="#">', '<a class="post" href="beitrag-landwirtschaftstag.html">', idx, count=1)
idx = re.sub(r'<a class="post" href="#">', '<a class="post" href="aktuelles.html">', idx)
idx_path.write_text(idx)

head, rest = idx.split("<main>", 1)
foot = rest.split("</main>", 1)[1]
svg = re.search(r'<svg class="waves".*?</svg>', idx, re.S).group(0)

CSS = """  .hero.page{min-height:420px;align-items:flex-end}
  .hero.page .text{padding:170px 0 64px;max-width:680px}
  .hero.page h1{font-size:clamp(2.6rem,5.2vw,4.2rem)}
  .crumbs{font-size:1rem;color:#DCE7D7;margin-bottom:18px}
  .crumbs a{color:#fff;text-decoration:none;border-bottom:1px solid rgba(255,255,255,.4)}
  .pagebody{padding:84px 0 110px}
  .pagebody>.wrap{max-width:880px}
  .pagebody.wide>.wrap{max-width:1100px}
  .pagebody h2{margin-top:60px;font-size:clamp(1.7rem,2.8vw,2.2rem)}
  .pagebody h2:first-child,.ph-note+h2{margin-top:0}
  .pagebody h3{font:500 1.3rem/1.25 var(--serif);color:var(--forest);margin:34px 0 0}
  .pagebody p{margin-top:14px}
  .pagebody ul.list{margin:16px 0 0;padding-left:1.2em}
  .pagebody ul.list li{margin-top:6px}
  .ph-note{display:flex;gap:14px;align-items:flex-start;padding:16px 20px;border-radius:16px;background:var(--sand);border:1px dashed var(--line);color:var(--muted);font-size:1rem;margin-bottom:52px}
  .ph-note .ic{color:var(--coral-ink);margin-top:2px}
  .tbd{background:rgba(201,113,79,.12);color:var(--coral-ink);padding:0 5px;border-radius:4px;white-space:nowrap}
  .intro-row{display:grid;grid-template-columns:1fr 200px;gap:40px;align-items:center}
  .intro-row img{width:200px;height:200px;object-fit:contain}
  .cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px;margin-top:26px}
  .cards>div,.cards>a{padding:24px;border-radius:18px;background:#fff;box-shadow:0 0 0 1px var(--line);color:inherit;text-decoration:none}
  .cards b{display:flex;gap:10px;align-items:center;font-weight:600;color:var(--forest);margin-bottom:8px}
  .cards b .ic{color:var(--coral-ink)}
  .cards span{color:var(--muted);font-size:1rem}
  a.card{transition:box-shadow .3s ease,transform .3s var(--ease)}
  a.card:hover{transform:translateY(-3px);box-shadow:0 0 0 1px var(--line),0 18px 36px -24px rgba(31,61,46,.5)}
  .team{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:20px;margin-top:26px}
  .team figure{margin:0;padding:20px 16px;border-radius:18px;background:#fff;box-shadow:0 0 0 1px var(--line);text-align:center}
  .team img{width:92px;height:92px;border-radius:50%;object-fit:cover;background:#FAF8F2;margin:0 auto 12px;opacity:.85}
  .team b{display:block;color:var(--forest);font-weight:600}
  .team small{color:var(--muted);font-size:1rem}
  table.t{width:100%;border-collapse:collapse;margin-top:22px;font-variant-numeric:tabular-nums}
  table.t th{text-align:left;font:600 .8rem var(--sans);letter-spacing:.16em;text-transform:uppercase;color:var(--muted);padding:0 0 10px;border-bottom:1px solid var(--line)}
  table.t td{padding:13px 0;border-bottom:1px solid rgba(36,49,42,.08)}
  table.t td:last-child,table.t th:last-child{text-align:right}
  table.t td b{font-weight:600;color:var(--forest)}
  table.t tr.is-past td{color:#626963}
  table.t tr.is-next td{color:var(--coral-ink)}
  .steps{counter-reset:s;list-style:none;margin:26px 0 0;padding:0}
  .steps li{counter-increment:s;position:relative;padding:0 0 26px 62px}
  .steps li::before{content:counter(s);position:absolute;left:0;top:-4px;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:var(--forest);color:#fff;font:500 1.1rem var(--serif)}
  .steps li::after{content:"";position:absolute;left:19.5px;top:42px;bottom:4px;width:1px;background:var(--line)}
  .steps li:last-child::after{display:none}
  .steps b{display:block;color:var(--forest);font-weight:600}
  .steps span{color:var(--muted)}
  .callout{display:flex;gap:18px;align-items:center;padding:24px 26px;border-radius:20px;background:var(--forest);color:#E3ECDF;margin-top:30px}
  .callout b{display:block;font:400 1.6rem/1.2 var(--serif);color:#fff}
  .callout .ic{width:30px;height:30px;color:#E8B9A4}
  .callout a{color:#fff}
  .callout .tbd{background:rgba(255,255,255,.14);color:#F4C9B6}
  .files{list-style:none;margin:22px 0 0;padding:0}
  .files li a{display:flex;gap:16px;align-items:center;padding:16px 4px;border-bottom:1px solid var(--line);color:inherit;text-decoration:none;transition:background .25s ease}
  .files li a:hover{background:rgba(255,255,255,.6)}
  .files .ic{color:var(--coral-ink)}
  .files b{font-weight:600;color:var(--forest)}
  .files small{margin-left:auto;color:var(--muted);white-space:nowrap;font-size:1rem}
  .timeline{list-style:none;margin:26px 0 0;padding:0;border-left:1px solid var(--line)}
  .timeline li{position:relative;padding:0 0 30px 32px}
  .timeline li::before{content:"";position:absolute;left:-6px;top:8px;width:11px;height:11px;border-radius:50%;background:var(--coral);box-shadow:0 0 0 4px var(--cream)}
  .timeline time{font:500 1.35rem var(--serif);color:var(--forest)}
  .timeline p{margin-top:4px;color:var(--muted)}
  .filter{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:34px}
  .filter button{font:500 1rem var(--sans);padding:8px 16px;border-radius:14px;border:1px solid var(--line);background:#fff;color:var(--ink);cursor:pointer;transition:background .25s ease,color .25s ease,border-color .25s ease}
  .filter button:hover{border-color:var(--forest)}
  .filter button.on{background:var(--forest);border-color:var(--forest);color:#fff}
  .news.all{grid-template-columns:repeat(3,1fr)}
  .news .post[hidden]{display:none}
  .article{max-width:720px}
  .article .meta{color:var(--muted);font-size:.95rem}
  .article figure{margin:30px 0}
  .article figure img{width:100%;border-radius:18px;aspect-ratio:16/10;object-fit:cover}
  .article figcaption{font-size:1rem;color:var(--muted);margin-top:8px}
  .gallery{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:20px}
  .gallery img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:14px}
  .back{display:inline-flex;gap:8px;align-items:center;margin-top:50px}
  .contact-grid{display:grid;grid-template-columns:1.1fr 1fr;gap:40px;align-items:start}
  .kgrid{display:grid;grid-template-columns:1fr 1.05fr;gap:56px;align-items:start}
  .kinfo h2{margin:0}
  .kinfo .ilink{margin-top:10px;border:0}
  .kblock{padding:20px 0;border-bottom:1px solid var(--line)}
  .kblock:last-child{border-bottom:0}
  .kblock h3{display:flex;align-items:center;gap:10px;margin:0 0 6px;font:600 .8rem var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
  .kblock h3 .ic{width:18px;height:18px;color:var(--coral-ink)}
  .kblock p{margin:0}
  .kblock .big{font:400 1.45rem/1.25 var(--serif);color:var(--forest)}
  .kblock .big a{text-decoration:none}
  .kblock .big a:hover{color:var(--coral-ink)}
  .kblock small{display:block;color:var(--muted);font-size:.95rem;margin-top:4px}
  .kcard{background:#fff;border-radius:24px;padding:32px;box-shadow:0 30px 60px -40px rgba(31,61,46,.55);border:1px solid rgba(36,49,42,.06)}
  .kcard h2{margin:0 0 4px}
  .kcard>p{color:var(--muted);margin:0}
  .form .row2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
  .form .check{display:flex;gap:10px;align-items:flex-start;font-weight:400;font-size:.95rem;color:var(--muted)}
  .form .check input{margin-top:4px;accent-color:var(--green);width:18px;height:18px;padding:0}
  .form input:focus,.form textarea:focus,.form select:focus{outline:2px solid rgba(46,91,69,.35);outline-offset:1px;border-color:var(--green)}
  .form button{transition:background .3s ease,transform .3s var(--ease)}
  .form button:hover{background:var(--coral-ink);transform:translateY(-2px)}
  .sent{display:none;text-align:center;padding:30px 10px}
  .sent img{width:130px}
  .sent h3{font:400 1.6rem var(--serif);color:var(--forest);margin:10px 0 6px}
  .sent p{color:var(--muted);margin:0}
  .kcard.done .form,.kcard.done>p{display:none}
  .kcard.done .sent{display:block}
  .anfahrt{margin-top:80px}
  .anfahrt-grid{display:grid;grid-template-columns:2fr 1fr;gap:32px;align-items:stretch;margin-top:24px}
  .anfahrt .map{aspect-ratio:16/10}
  .ways{display:grid;gap:14px;align-content:start}
  .way{padding:20px 22px;border-radius:18px;background:#fff;box-shadow:0 18px 40px -32px rgba(31,61,46,.5)}
  .way b{display:flex;align-items:center;gap:10px;font:400 1.2rem var(--serif);color:var(--forest);margin-bottom:4px}
  .way b .ic{color:var(--coral-ink);width:20px;height:20px}
  .way p{margin:0;color:var(--muted);font-size:1rem}
  .form{display:grid;gap:14px;margin-top:22px}
  .form label{display:grid;gap:6px;font-weight:500;font-size:1rem}
  .form input,.form textarea,.form select{font:400 1rem var(--sans);padding:12px 14px;border-radius:12px;border:1px solid var(--line);background:#fff;color:var(--ink)}
  .form textarea{min-height:130px;resize:vertical}
  .form button{justify-self:start;font:600 1rem var(--sans);padding:12px 22px;border-radius:14px;border:0;background:#B05A3A;color:#fff;cursor:pointer}
  .next{display:flex;flex-wrap:wrap;gap:10px;margin-top:74px;padding-top:30px;border-top:1px solid var(--line)}
  .next span{width:100%;font-size:.84rem;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);font-weight:600}
  .next a{padding:8px 16px;border-radius:14px;background:#fff;box-shadow:0 0 0 1px var(--line);color:var(--forest);text-decoration:none;font-weight:500;transition:background .25s ease}
  .next a:hover{background:var(--sand)}
  .err{text-align:center;padding:40px 0}
  .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
  .hero.page.photo{min-height:0;align-items:center}
  .hero.page.photo .wrap{display:grid;grid-template-columns:1fr 1.15fr;gap:56px;align-items:center;padding-top:120px;padding-bottom:80px}
  .hero.page.photo .text{padding:0}
  .polar{margin:0;background:#FBF9F3;padding:14px 14px 56px;border-radius:6px;transform:rotate(2.2deg);box-shadow:0 30px 50px -24px rgba(0,0,0,.55);position:relative;animation:rise 1s var(--ease) both .15s}
  .polar img{width:100%;aspect-ratio:4/3.3;object-fit:cover;object-position:50% 12%;border-radius:3px;display:block}
  .polar figcaption{position:absolute;left:0;right:0;bottom:14px;text-align:center;font:italic 400 1.35rem var(--serif);color:var(--forest)}
  .polar::before{content:"";position:absolute;top:-14px;left:50%;width:110px;height:30px;transform:translateX(-50%) rotate(-3deg);background:rgba(232,185,164,.75);border-radius:3px;z-index:1}
  .team.real figure{position:relative;padding:0;aspect-ratio:4/5;overflow:hidden;box-shadow:0 18px 36px -26px rgba(31,61,46,.55);text-align:left;background:#ddd}
  .team.real img{position:absolute;inset:0;width:100%;height:100%;margin:0;border-radius:0;opacity:1;object-fit:cover;object-position:50% 22%;transition:transform .6s var(--ease)}
  .team.real figure:hover img{transform:scale(1.04)}
  .team.real figcaption{position:absolute;left:10px;bottom:10px;max-width:calc(100% - 20px);padding:6px 10px;border-radius:9px;hyphens:none;-webkit-hyphens:none;background:var(--cream);box-shadow:0 8px 20px -12px rgba(0,0,0,.5)}
  .team.real b{display:block;font:500 1rem/1.2 var(--serif);color:var(--forest)}
  .team.real small{display:block;margin-top:2px;font:600 .74rem/1.2 var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--coral-ink)}
  .lead{display:grid;grid-template-columns:200px 1fr;gap:30px;align-items:center;margin-top:24px;padding:22px;border-radius:20px;background:#fff;box-shadow:0 0 0 1px var(--line)}
  .lead img{width:200px;aspect-ratio:4/5;object-fit:cover;object-position:50% 25%;border-radius:14px}
  .lead b{display:block;font:500 1.6rem var(--serif);color:var(--forest)}
  .lead span{color:var(--muted)}
  @media (max-width:760px){.lead{grid-template-columns:1fr}.lead img{width:100%;max-width:260px}.hero.page.photo .wrap{grid-template-columns:1fr;gap:34px;padding-top:110px;padding-bottom:50px}.polar{transform:rotate(1.5deg)}}
  .err img{width:220px;margin:0 auto 10px;display:block}
  .intro-row img,.err img{mix-blend-mode:multiply;-webkit-mask-image:radial-gradient(circle at 50% 50%,#000 52%,transparent 71%);mask-image:radial-gradient(circle at 50% 50%,#000 52%,transparent 71%)}
  @media (max-width:760px){
    .intro-row,.contact-grid,.kgrid,.anfahrt-grid,.form .row2{grid-template-columns:1fr}
    .kcard{padding:22px}
    .intro-row img{width:150px;height:150px}
    .news.all,.gallery{grid-template-columns:1fr 1fr}
    .hero.page{min-height:340px}
    .hero.page .text{padding:130px 0 44px}
  }
"""

def P(t): return f"<p>{t}</p>"
def cards(items, link=False):
    if link:
        return '<div class="cards">' + "".join(f'<a class="card" href="{h}"><b><svg class="ic"><use href="#{i}"/></svg>{t}</b><span>{d}</span></a>' for i, t, d, h in items) + "</div>"
    return '<div class="cards">' + "".join(f'<div><b><svg class="ic"><use href="#{i}"/></svg>{t}</b><span>{d}</span></div>' for i, t, d in items) + "</div>"
def mascot(file, text):
    return f'<div class="intro-row"><div>{text}</div><img src="assets/{file}" alt=""></div>'

NEWS = [
  ("beitrag-landwirtschaftstag", "news-landwirtschaft.jpg", "Hühner auf einer Wiese", "November 2026", "1. Klassen", "2026/27", "Ein Landwirtschaftstag in den 1. Klassen", "Bäuerinnen aus allen vier Gemeinden waren zu Besuch, mit Getreide, Melkversuch und einem echten Huhn."),
  ("", "news-herbst.jpg", "Herbstwald im Gegenlicht", "12. November 2026", "1. Klassen", "2026/27", "Herbstfest mit Laternenumzug", "Lieder, Gedichte und ein kleines Theaterstück in der Aula, danach leuchteten die Laternen durch Teesdorf."),
  ("", "news-kompass.jpg", "Kompass", "Oktober 2026", "3b", "2026/27", "Mit dem Kompass auf Schatzsuche", "Die 3b lernt die Himmelsrichtungen kennen und findet den Schatz am Sportplatz."),
  ("", "schule-buecher.jpg", "Stapel bunter Kinderbücher", "September 2026", "Ganze Schule", "2026/27", "Lesepartnerschaften starten", "Ältere Klassen lesen ab sofort einmal pro Woche mit den Jüngeren. Beispielbeitrag."),
  ("", "hero.jpg", "Aquarell-Landschaft", "Juni 2026", "4. Klassen", "2025/26", "Abschlussfest der 4. Klassen", "Beispielbeitrag aus dem Vorjahr, um den Filter nach Schuljahr zu zeigen."),
  ("", "hero-alt.jpg", "Aquarell-Landschaft", "Mai 2026", "2. Klassen", "2025/26", "Wandertag in die Feuchte Ebene", "Beispielbeitrag aus dem Vorjahr."),
]
def news_cards():
    out = []
    for slug, img, alt, date, cls, year, title, teaser in NEWS:
        href = f"{slug}.html" if slug else "beitrag-landwirtschaftstag.html"
        out.append(f'<a class="post" href="{href}" data-year="{year}"><span class="frame"><img src="assets/{img}" alt="{alt}"></span><time>{date} · {cls}</time><h3>{title}</h3><p>{teaser}</p></a>')
    return "\n".join(out)

FREI = [  # (Bezeichnung, Wochentag/Spanne, Startdatum ISO, Enddatum ISO)
  ("Allerseelen (schulfrei)", "Mo <b>2.11.</b>", "2026-11-02", "2026-11-02"),
  ("Mariä Empfängnis", "Di <b>8.12.</b>", "2026-12-08", "2026-12-08"),
  ("Weihnachtsferien", "<b>24.12.</b> – <b>6.1.</b>", "2026-12-24", "2027-01-06"),
  ("Semesterferien", "<b>1.2.</b> – <b>7.2.</b>", "2027-02-01", "2027-02-07"),
  ("Osterferien", "<b>20.3.</b> – <b>29.3.</b>", "2027-03-20", "2027-03-29"),
  ("Staatsfeiertag", "Sa <b>1.5.</b>", "2027-05-01", "2027-05-01"),
  ("Christi Himmelfahrt", "Do <b>6.5.</b>", "2027-05-06", "2027-05-06"),
  ("Pfingstferien", "<b>15.5.</b> – <b>17.5.</b>", "2027-05-15", "2027-05-17"),
  ("Fronleichnam", "Do <b>27.5.</b>", "2027-05-27", "2027-05-27"),
  ("Sommerferien", "ab <b>3.7.</b>", "2027-07-03", "2027-09-05"),
]

PAGES = {}
def page(slug, menu, title, lede, body, group=None, crumb=None, wide=False, nexts=None, photo=None):
    PAGES[slug] = dict(menu=menu, title=title, lede=lede, body=body, group=group, crumb=crumb, wide=wide, nexts=nexts, photo=photo)

NOTE = '<div class="ph-note"><svg class="ic"><use href="#i-info"/></svg><span>{}</span></div>'
NOTE_STD = NOTE.format("Entwurf: Texte mit Platzhalter-Markierung stimmt die Schule ab. Fotos von Personen kommen nur mit Einverständnis.")

# ---- Unsere Schule
page("team", "Team", "Unser Team", "Schulleitung, Lehrerinnen und Lehrer der Volksschule Teesdorf.", NOTE.format("Entwurf: Fotos und Namen stammen von der bisherigen Schulwebsite. Klasse bzw. Fach je Person ergänzt die Schule.") +
  '<h2>Schulleitung</h2><div class="lead"><img src="assets/team/dietrich.jpg" alt="Isabella Dietrich"><div><b>Isabella Dietrich</b><span>Schulleiterin</span>' + P(f"Ein paar Sätze zur Begrüßung durch die Schulleitung. {TBD}") + '</div></div>' +
  "<h2>Lehrerinnen und Lehrer</h2>" +
  f'<div class="team real"><figure><img src="assets/team/bauer.jpg" alt="Manuela Bauer" loading="lazy"><figcaption><b>Manuela Bauer</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/christ.jpg" alt="Katharina Christ" loading="lazy"><figcaption><b>Katharina Christ</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/edelbacher.jpg" alt="Barbara Edelbacher" loading="lazy"><figcaption><b>Barbara Edelbacher</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/froehlich.jpg" alt="Corina Fröhlich" loading="lazy"><figcaption><b>Corina Fröhlich</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/grassl.jpg" alt="Manuela Grassl" loading="lazy"><figcaption><b>Manuela Grassl</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/griessler.jpg" alt="Julia Griessler" loading="lazy"><figcaption><b>Julia Griessler</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/ilter.jpg" alt="Emine Ilter" loading="lazy"><figcaption><b>Emine Ilter</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/koeymen.jpg" alt="Sinem Köymen" loading="lazy"><figcaption><b>Sinem Köymen</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/laufer.jpg" alt="Andrea Laufer" loading="lazy"><figcaption><b>Andrea Laufer</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/lendway.jpg" alt="Iris Lendway" loading="lazy"><figcaption><b>Iris Lendway</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/maucha-hager.jpg" alt="Elisabeth Maucha-Hager" loading="lazy"><figcaption><b>Elisabeth Maucha-Hager</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/mitterecker.jpg" alt="Ulrike Mitterecker" loading="lazy"><figcaption><b>Ulrike Mitterecker</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/oguz.jpg" alt="Zeynep Oguz" loading="lazy"><figcaption><b>Zeynep Oguz</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/panzenboeck.jpg" alt="Martina Panzenböck" loading="lazy"><figcaption><b>Martina Panzenböck</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/schalk.jpg" alt="Maritta Schalk" loading="lazy"><figcaption><b>Maritta Schalk</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/schierhuber.jpg" alt="Barbara Schierhuber" loading="lazy"><figcaption><b>Barbara Schierhuber</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/seidl.jpg" alt="Nina Seidl" loading="lazy"><figcaption><b>Nina Seidl</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/stahleder.jpg" alt="Alina Stahleder" loading="lazy"><figcaption><b>Alina Stahleder</b><small>Klasse/Fach</small></figcaption></figure><figure><img src="assets/team/stock.jpg" alt="Magdalena Stock" loading="lazy"><figcaption><b>Magdalena Stock</b><small>Klasse/Fach</small></figcaption></figure></div>' +
  "<h2>Außerdem bei uns</h2>" + cards([("i-phone", "Sekretariat", f"Name und Erreichbarkeit {TBD}"), ("i-sun", "Freizeitpädagogik", f"Team der Volkshilfe {TBD}"), ("i-leaf", "Schulwart", f"Name {TBD}")]), "schule", photo=("assets/team/lehrerteam.jpg", "Das Lehrerteam der Volksschule Teesdorf auf der Treppe im Schulhaus"))
page("schulprofil", "Schulprofil", "Schulprofil", "Schwerpunkte und Angebote, die unseren Schulalltag prägen.", NOTE_STD +
  mascot("m-lesen.png", "<h2>Was uns ausmacht</h2>" + P("Rund 260 Kinder aus Teesdorf, Tattendorf, Günselsdorf und Blumau-Neurißhof lernen bei uns, in der Vorschulklasse und in zwölf Klassen.") + P(f"Ein bis zwei Sätze zum besonderen Profil der Schule. {TBD}")) +
  cards([("i-sun", "Ganztags", "Mittagessen und gelenkte Lernzeit, gemeinsam mit der Volkshilfe."), ("i-book", "Lesen", "Lesepartnerschaften zwischen älteren und jüngeren Klassen."), ("i-leaf", "Draußen", "Wandertage, Lehrausgänge und Projekttage.")]) +
  "<h2>Unterricht und Angebote</h2>" + P(f"Unverbindliche Übungen, Schwerpunkte, Projekte. {TBD}") +
  '<ul class="list"><li>Unverbindliche Übung 1 ' + TBD + '</li><li>Unverbindliche Übung 2 ' + TBD + '</li><li>Projekt ' + TBD + '</li></ul>', "schule")
page("leitvorstellungen", "Leitvorstellungen", "Leitvorstellungen", "Die Freude am Lernen stärken: wofür wir als Schule stehen.", NOTE_STD +
  "<h2>Die Freude am Lernen stärken</h2>" + P(f"Unser Leitgedanke in einigen Sätzen erklärt. {TBD}") +
  "<h2>Wofür wir stehen</h2>" + cards([("i-people", "Gemeinschaft", f"Text folgt {TBD}"), ("i-pen", "Lernen", f"Text folgt {TBD}"), ("i-leaf", "Verantwortung", f"Text folgt {TBD}")]) +
  "<h2>Zusammenarbeit mit Eltern</h2>" + P(f"Wie Schule und Familie zusammenarbeiten. {TBD}"), "schule")
page("nachmittagsbetreuung", "Nachmittagsbetreuung", "Nachmittagsbetreuung", "Ganztagsschule seit 2018/19, gemeinsam mit der Volkshilfe.", NOTE_STD +
  mascot("m-essen.png", "<h2>So läuft der Nachmittag</h2>" + P(f"Nach dem Unterricht essen die Kinder gemeinsam, dann folgt die gelenkte Lernzeit und danach Freizeit. Uhrzeiten {TBD}")) +
  cards([("i-meal", "Mittagessen", f"Anbieter und Ablauf {TBD}"), ("i-pen", "Lernzeit", "Gelenkte Lernzeit mit Lehrpersonen."), ("i-sun", "Freizeit", "Spiel, Bewegung und Ruhe.")]) +
  "<h2>Anmeldung und Kosten</h2>" + P(f"Fristen, Formulare und Ansprechperson bei der Volkshilfe. {TBD}"), "schule")
page("elternverein", "Elternverein", "Elternverein", "Gemeinsam für unsere Kinder: Eltern, die mitgestalten.", NOTE_STD +
  mascot("m-herz.png", "<h2>Wer wir sind</h2>" + P(f"Vorstellung des Elternvereins und des Vorstands. {TBD}")) +
  "<h2>Was wir unterstützen</h2>" + cards([("i-heart", "Feste", f"Schulfeste und Feiern {TBD}"), ("i-leaf", "Ausflüge", f"Zuschüsse für Lehrausgänge {TBD}"), ("i-book", "Anschaffungen", f"Bücher, Spiele, Ausstattung {TBD}")]) +
  "<h2>Mitmachen</h2>" + P(f"Mitgliedsbeitrag, Kontakt und nächste Termine. {TBD}"), "schule")
page("chronik", "Chronik", "Chronik", "Vier Gemeinden, eine Schule: wie die Volksschule Teesdorf wurde, was sie ist.", NOTE.format("Entwurf: Die Jahreszahlen bis auf 1977 und 2018/19 sind Platzhalter. Der Text der alten Chronik wird übernommen.") +
  '<ul class="timeline">' +
  f'<li><time>{TBD}</time><p>Anfänge des Schulwesens in den vier Ortschaften.</p></li>' +
  '<li><time>1977</time><p>Teesdorf, Tattendorf, Günselsdorf und Blumau-Neurißhof teilen sich seither ihre Volksschule.</p></li>' +
  f'<li><time>{TBD}</time><p>Umbau oder Erweiterung des Schulhauses.</p></li>' +
  '<li><time>2018/19</time><p>Die Schule wird Ganztagsschule, gemeinsam mit der Volkshilfe.</p></li>' +
  '<li><time>2026/27</time><p>Rund 260 Kinder in der Vorschulklasse und zwölf Klassen.</p></li></ul>', "schule")

# ---- Für Eltern
rows = "".join(f'<tr data-from="{a}" data-to="{b}"><td>{n}</td><td>{d}</td></tr>' for n, d, a, b in FREI)
page("termine", "Termine & Ferien", "Termine & Ferien", "Schulfreie Tage und Ferien im Schuljahr 2026/27.", NOTE.format("Entwurf: Ferien laut Ferienordnung Niederösterreich, schulautonome Tage fehlen noch. Vergangene Termine werden automatisch grau, der nächste ist hervorgehoben.") +
  mascot("m-kalender.png", "<h2>Schuljahr 2026/27</h2>" + P("Unterrichtsbeginn war Montag, 7. September 2026. Das Schuljahr endet mit Freitag, 2. Juli 2027.")) +
  f'<table class="t" id="frei"><thead><tr><th>Anlass</th><th>Datum</th></tr></thead><tbody>{rows}</tbody></table>' +
  "<h2>Schulautonome Tage</h2>" + P(f"Die Schule legt zusätzlich einige freie Tage selbst fest. {TBD}"), "eltern")
page("unterrichtszeiten", "Unterrichtszeiten", "Unterrichtszeiten", "Stunden, Pausen und Ganztag auf einen Blick.", NOTE_STD +
  '<table class="t"><thead><tr><th>Stunde</th><th>Zeit</th></tr></thead><tbody>' +
  "".join(f"<tr><td>{s}</td><td><b>{z}</b></td></tr>" for s, z in [("1. Stunde", "8:10–9:00"), ("2. Stunde", "9:05–9:55"), ("Große Pause", "9:55–10:10"), ("3. Stunde", "10:10–11:00"), ("4. Stunde", "11:05–11:55"), ("5. Stunde", "12:00–12:50")]) +
  "</tbody></table>" +
  "<h2>Ganztag</h2>" + P(f"Mittagessen, Lernzeit und Freizeit bis {TBD}. Mehr auf der Seite <a class=\"tlink\" href=\"nachmittagsbetreuung.html\">Nachmittagsbetreuung</a>.") +
  "<h2>Stundentafel</h2>" + P(f"Wochenstunden je Schulstufe als Tabelle oder PDF. {TBD}"), "eltern")
page("krankmeldung", "Krankmeldung", "Krankmeldung", "Wenn Ihr Kind nicht in die Schule kommen kann.", NOTE.format("Entwurf: Die Regel (bis wann, auf welchem Weg) legt die Schule fest. Die Zeit 7:45 ist ein Platzhalter.") +
  '<div class="callout"><svg class="ic"><use href="#i-phone"/></svg><div><span>Bitte bis 7:45 Uhr melden ' + TBD + '</span><b><a href="tel:+43225381660">02253 / 81660</a></b></div></div>' +
  "<h2>So gehen Sie vor</h2>" +
  '<ol class="steps"><li><b>Am Morgen melden</b><span>Telefonisch im Sekretariat oder bei der Klassenlehrerin ' + TBD + '</span></li><li><b>Entschuldigung nachreichen</b><span>Schriftlich, wenn Ihr Kind wieder kommt. Vorlage unter Downloads.</span></li><li><b>Längere Krankheit</b><span>Ab dem ' + TBD + '. Tag eine ärztliche Bestätigung.</span></li></ol>' +
  "<h2>Freistellung vom Unterricht</h2>" + P(f"Für planbare Abwesenheiten (Familienfeier, Arzttermin) vorher einen Antrag stellen. {TBD}"), "eltern")
page("schuleinschreibung", "Schuleinschreibung", "Schuleinschreibung", "Der Weg in die erste Klasse: Ablauf für Schulanfängerinnen und Schulanfänger.", NOTE_STD +
  '<ol class="steps"><li><b>Einladung</b><span>Die Gemeinde schreibt die Familien schulpflichtiger Kinder an. ' + TBD + '</span></li><li><b>Einschreibung</b><span>Termin in der Schule, mit Kind. Mitzubringen: Geburtsurkunde, Meldezettel, e-card ' + TBD + '</span></li><li><b>Schnuppern</b><span>Kennenlernvormittag im Frühsommer ' + TBD + '</span></li><li><b>Erster Schultag</b><span>Anfang September, mit Begrüßung in der Aula ' + TBD + '</span></li></ol>' +
  "<h2>Vorschulklasse</h2>" + P(f"Für Kinder, die schulpflichtig, aber noch nicht schulreif sind. {TBD}"), "eltern")
page("downloads", "Downloads", "Downloads", "Formulare und Informationsblätter zum Herunterladen.", NOTE.format("Entwurf: Die Dateien sind noch nicht hinterlegt. Die Betreuerin lädt sie später selbst im CMS hoch.") +
  '<ul class="files">' + "".join(f'<li><a href="#"><svg class="ic"><use href="#i-file"/></svg><b>{n}</b><small>PDF · {TBD}</small></a></li>' for n in ["Entschuldigung (Vorlage)", "Antrag auf Freistellung", "Anmeldung Nachmittagsbetreuung", "Schulbuchliste", "Hausordnung"]) + "</ul>", "eltern")

# ---- Aktuelles
page("aktuelles", "Aktuelles", "Aktuelles", "Aus dem Schulleben: Feste, Ausflüge und Projekte unserer Klassen.",
  NOTE.format("Entwurf: Beiträge legt die Betreuerin später selbst im CMS an. Hier stehen Beispiele, um Übersicht und Filter zu zeigen.") +
  '<div class="filter" role="group" aria-label="Nach Schuljahr filtern"><button class="on" data-y="all">Alle</button><button data-y="2026/27">2026/27</button><button data-y="2025/26">2025/26</button></div>' +
  f'<h2 class="sr">Alle Beiträge</h2><div class="news all">{news_cards()}</div>', wide=True)
page("beitrag-landwirtschaftstag", "Beitrag", "Ein Landwirtschaftstag in den 1. Klassen", "November 2026 · 1. Klassen",
  '<div class="article">' + NOTE.format("Beispielbeitrag: So sieht ein Beitrag aus, den die Betreuerin im CMS schreibt (Titel, Datum, Klasse, Text, Titelbild, Galerie).") +
  P("Bäuerinnen aus allen vier Gemeinden waren zu Besuch, mit Getreide, Melkversuch und einem echten Huhn. " + TBD) +
  '<figure><img src="assets/news-landwirtschaft.jpg" alt="Hühner auf einer Wiese"><figcaption>Platzhalterfoto (Unsplash)</figcaption></figure>' +
  P(f"Ein zweiter Absatz erzählt, was die Kinder gelernt und erlebt haben. {TBD}") +
  "<h2>Fotos</h2>" + '<div class="gallery"><img src="assets/news-herbst.jpg" alt=""><img src="assets/schule-buecher.jpg" alt=""><img src="assets/news-kompass.jpg" alt=""></div>' +
  '<a class="tlink back" href="aktuelles.html">← Alle Beiträge</a></div>', crumb=("aktuelles.html", "Aktuelles"))

# ---- Kontakt & Rechtliches
MAPSVG = r'''<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
            <rect width="400" height="300" fill="#EEF0E4"/>
            <path d="M0 210 C90 190 150 240 240 215 S360 170 400 185 V300 H0Z" fill="#DCE5D2"/>
            <path d="M-10 120 C80 110 160 150 230 128 S350 90 410 100" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round"/>
            <path d="M200 -10 C195 80 215 150 205 310" stroke="#fff" stroke-width="10" fill="none"/>
            <path d="M40 260 C120 230 170 280 260 250" stroke="#fff" stroke-width="7" fill="none"/>
            <path d="M300 0 C310 60 290 120 320 300" stroke="#9FC2D6" stroke-width="6" fill="none" opacity=".7"/>
            <g fill="#C9D8BF"><circle cx="70" cy="60" r="16"/><circle cx="95" cy="70" r="12"/><circle cx="340" cy="230" r="18"/><circle cx="360" cy="250" r="11"/><circle cx="130" cy="190" r="10"/></g>
            <g fill="#E6DCCB"><rect x="240" y="60" width="26" height="18" rx="3"/><rect x="150" y="70" width="20" height="16" rx="3"/><rect x="250" y="160" width="22" height="16" rx="3"/><rect x="120" y="140" width="18" height="14" rx="3"/></g>
          </svg>'''
page("kontakt", "Kontakt", "Kontakt", "So erreichen Sie uns, schreiben uns oder finden zu uns.",
  '<div class="kgrid"><div class="kinfo">' +
  '<h2>Volksschule Teesdorf</h2>' +
  '<div class="ilist"><div class="irow"><span class="ib"><svg class="ic"><use href="#i-pin"/></svg></span><div><small>Adresse</small><b>Alfred-Schedewy-Straße 10<br>2524 Teesdorf</b></div></div><a class="irow" href="tel:+43225381660"><span class="ib"><svg class="ic"><use href="#i-phone"/></svg></span><div><small>Telefon</small><b>02253 / 81660</b></div><i class="go" aria-hidden="true">→</i></a><a class="irow" href="mailto:vs.teesdorf@noeschule.at"><span class="ib"><svg class="ic"><use href="#i-mail"/></svg></span><div><small>E-Mail</small><b>vs.teesdorf@noeschule.at</b></div><i class="go" aria-hidden="true">→</i></a></div><div class="ibox"><span class="ib"><svg class="ic"><use href="#i-clock"/></svg></span><div><small>Sekretariat</small><b>Öffnungszeiten ' + TBD + '</b><span>Gespräche mit Lehrerinnen und Lehrern bitte vorab über das Sekretariat vereinbaren.</span></div></div>' +
  '<a class="irow ilink" href="krankmeldung.html"><span class="ib"><svg class="ic"><use href="#i-bed"/></svg></span><div><small>Kind krank?</small><b>So melden Sie Ihr Kind ab</b></div><i class="go" aria-hidden="true">→</i></a>' +
  '</div><div class="kcard" id="kcard">' +
  '<h2>Nachricht schreiben</h2><p>Wir melden uns in der Regel innerhalb von zwei Schultagen.</p>' +
  '<form class="form" onsubmit="event.preventDefault();document.getElementById(\'kcard\').classList.add(\'done\')">' +
  '<div class="row2"><label>Name<input name="name" autocomplete="name" required></label><label>E-Mail<input type="email" name="email" autocomplete="email" required></label></div>' +
  '<label>Worum geht es?<select name="thema"><option>Allgemeine Anfrage</option><option>Schuleinschreibung</option><option>Nachmittagsbetreuung</option><option>Termin mit einer Lehrperson</option><option>Sonstiges</option></select></label>' +
  '<label>Nachricht<textarea name="nachricht" required></textarea></label>' +
  '<label class="check"><input type="checkbox" required><span>Ich bin einverstanden, dass meine Angaben zur Beantwortung gespeichert werden (<a class="tlink" href="datenschutz.html">Datenschutz</a>).</span></label>' +
  '<button>Nachricht senden</button></form>' +
  '<div class="sent" role="status"><img src="assets/m-winken-frei.png" alt=""><h3>Danke für Ihre Nachricht!</h3><p>Im Entwurf wird nichts versendet. Später geht die Nachricht direkt ans Sekretariat.</p></div>' +
  '</div></div>' +
  '<section class="anfahrt" style="padding:0"><span class="over">Anfahrt</span><h2>So finden Sie zu uns</h2>' +
  '<div class="anfahrt-grid"><div class="mapbox"><img class="mapguide" src="assets/m-winken-frei.png" alt=""><span class="mapsay">Hier sind wir!</span><div class="map">' + MAPSVG +
  '<div class="mpin"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s-7.5-6.6-7.5-12.2a7.5 7.5 0 0 1 15 0C19.5 15.4 12 22 12 22z" fill="#B05A3A"/><circle cx="12" cy="9.8" r="2.8" fill="#fff"/></svg><span>VS Teesdorf</span></div>' +
  '<a class="route" href="https://www.openstreetmap.org/search?query=Alfred-Schedewy-Stra%C3%9Fe%2010%2C%202524%20Teesdorf" target="_blank" rel="noopener"><svg class="ic"><use href="#i-pin"/></svg>Route planen</a></div></div>' +
  '<div class="ways">' +
  f'<div class="way"><b><svg class="ic"><use href="#i-pin"/></svg>Mit dem Auto</b><p>Parkmöglichkeiten {TBD}. Bitte zum Bringen und Abholen nicht direkt vor dem Schultor halten.</p></div>' +
  f'<div class="way"><b><svg class="ic"><use href="#i-clock"/></svg>Öffentlich</b><p>Bus- und Bahnverbindung {TBD}</p></div>' +
  f'<div class="way"><b><svg class="ic"><use href="#i-heart"/></svg>Zu Fuß und mit dem Rad</b><p>Sicherer Schulweg, Radabstellplatz {TBD}</p></div>' +
  '</div></div><p style="font-size:.9rem;color:var(--muted);margin-top:14px">Skizze, nicht maßstabsgetreu. Die gezeichnete Karte wird für die fertige Seite noch angepasst.</p></section>', wide=True)
page("impressum", "Impressum", "Impressum", "Angaben gemäß § 5 ECG und § 25 MedienG.", NOTE.format("Rohfassung: wird mit der Schule und dem Schulerhalter abgestimmt.") +
  "<h2>Medieninhaberin</h2>" + P("Volksschule Teesdorf<br>Alfred-Schedewy-Straße 10, 2524 Teesdorf<br>Telefon 02253 / 81660 · vs.teesdorf@noeschule.at") +
  "<h2>Verantwortlich für den Inhalt</h2>" + P(f"Schulleitung {TBD}") +
  "<h2>Schulerhalter</h2>" + P(f"Gemeinde / Schulgemeindeverband {TBD}") +
  "<h2>Fotos</h2>" + P("Platzhalterfotos im Entwurf: Unsplash. Maskottchen: eigene Gestaltung."))
page("datenschutz", "Datenschutz", "Datenschutz", "Wie diese Website mit Daten umgeht.", NOTE.format("Rohfassung: Die endgültige Erklärung hängt von Hosting (Cloudflare), CMS und Formular ab und wird vor dem Start neu geschrieben.") +
  "<h2>Grundsatz</h2>" + P("Diese Website setzt keine Werbe- oder Analyse-Cookies ein und bindet keine Inhalte Dritter ohne Ihre Zustimmung ein.") +
  "<h2>Hosting</h2>" + P(f"Anbieter, Serverstandort, Protokolldaten {TBD}") +
  "<h2>Kontakt per E-Mail oder Formular</h2>" + P(f"Zweck, Speicherdauer, Rechtsgrundlage {TBD}") +
  "<h2>Ihre Rechte</h2>" + P(f"Auskunft, Berichtigung, Löschung, Beschwerde bei der Datenschutzbehörde {TBD}") +
  "<h2>Bildungsdirektion</h2>" + P(f"Verweis auf die Datenschutzinformationen der Bildungsdirektion NÖ {TBD}"))
page("404", "Seite nicht gefunden", "Hoppla!", "Diese Seite gibt es leider nicht (mehr).",
  '<div class="err"><img src="assets/m-lupe.png" alt="">' + P('Vielleicht hilft die Suche oben in der Leiste, oder Sie starten <a class="tlink" href="index.html">auf der Startseite</a>.') + "</div>")

# ---------------------------------------------------------------- Bauen
def build(slug, d):
    h = NAV_RE.sub(lambda m: nav(slug, False), head, count=1)
    h = h.replace('<a class="brand" href="#top">', '<a class="brand" href="index.html">')
    h = h.replace("</style>", CSS + "</style>", 1)
    h = re.sub(r"<title>.*?</title>", f"<title>{d['title']} – Volksschule Teesdorf (Entwurf)</title>", h)
    if d["group"] == "schule":
        crumbs = '<a href="index.html">Start</a> · Unsere Schule · ' + d["menu"]; group = SCHULE; label = "Mehr über unsere Schule"
    elif d["group"] == "eltern":
        crumbs = '<a href="index.html">Start</a> · Für Eltern · ' + d["menu"]; group = ELTERN; label = "Mehr für Eltern"
    else:
        crumbs = '<a href="index.html">Start</a>' + (f' · <a href="{d["crumb"][0]}">{d["crumb"][1]}</a>' if d["crumb"] else "") + " · " + d["menu"]; group = None
    nexts = f'<div class="next"><span>{label}</span>' + "".join(f'<a href="{s}.html">{t}</a>' for s, t, *_ in group if s != slug) + "</div>" if group else ""
    main = f'''<main>
  <div class="hero page{' photo' if d['photo'] else ''}" data-dark>
    {svg}
    <div class="wrap">
      <div class="text">
        <div class="crumbs">{crumbs}</div>
        <h1>{d['title']}</h1>
        <p class="sub">{d['lede']}</p>
      </div>
      {f'<figure class="polar"><img src="{d["photo"][0]}" alt="{d["photo"][1]}"><figcaption>Unser Team 2026/27</figcaption></figure>' if d['photo'] else ''}
    </div>
  </div>
  <section class="pagebody{' wide' if d['wide'] else ''}">
    <div class="wrap">
      {d['body']}
      {nexts}
    </div>
  </section>
</main>'''
    (root / f"{slug}.html").write_text(h + main + foot)

for slug, d in PAGES.items():
    build(slug, d)
print("gebaut:", len(PAGES), "Seiten")

# Suchindex für die seitenübergreifende Suche
import json
def text(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
index = [{"u": "index.html", "t": "Startseite", "x": text(rest.split("</main>")[0])[:4000]}]
for slug, d in PAGES.items():
    if slug == "404": continue
    index.append({"u": f"{slug}.html", "t": d["title"], "x": text(d["lede"] + " " + d["body"])[:4000]})
(root / "suchindex.js").write_text("window.SUCHINDEX=" + json.dumps(index, ensure_ascii=False) + ";\n")
print("Suchindex:", len(index), "Einträge")
