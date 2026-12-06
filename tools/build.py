import os
OUT = "/Users/thosel/Documents/privat/Feuerwehr/kfnew"

NAV = [("index.html","Start","start"),("termine.html","Termine","termine"),("ueber-uns.html","Über uns","uns"),
       ("lehrgaenge.html","Lehrgänge","lehr"),("neuigkeiten.html","Neuigkeiten","news")]

def head(title, on):
    items = "\n".join(f'<li><a href="{h}" class="{"on" if on==k else ""}">{t}</a></li>' for h,t,k in NAV)
    return f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} – KFV Neustadt a.d. Waldnaab</title>
<link rel="stylesheet" href="css/style.css"></head><body>
<div class="strip"><div class="wrap"><span>Notruf <b>112</b></span><span>Prototyp · Redesign-Entwurf</span></div></div>
<header class="site"><div class="wrap">
<a class="brand" href="index.html" aria-label="KFV Neustadt/WN – Startseite"><img src="img/logo.png" alt="KFV Neustadt/WN"></a>
<button class="burger" aria-label="Menü" aria-expanded="false"><span></span><span></span><span></span></button>
<nav class="main"><ul>
{items}
<li><a href="kontakt.html" class="cta">Kontakt</a></li>
</ul></nav></div><div class="hose" aria-hidden="true"><i></i><b><svg viewBox="0 0 60 30" width="40" height="20" aria-hidden="true"><line x1="6" y1="4" x2="38" y2="4" stroke="#16120f" stroke-width="2"/><line x1="12" y1="4" x2="12" y2="8" stroke="#16120f"/><line x1="22" y1="4" x2="22" y2="8" stroke="#16120f"/><line x1="32" y1="4" x2="32" y2="8" stroke="#16120f"/><rect x="4" y="8" width="36" height="14" fill="#d3260f"/><rect x="4" y="14.5" width="36" height="2.2" fill="#f2b705"/><path d="M40 12h8l7 6.5V22H40z" fill="#d3260f"/><path d="M44 13.6h3.6l4.2 4.4H44z" fill="#cfe3ff"/><rect x="43" y="9.2" width="5" height="2.6" fill="#2a6cff"/><rect x="3" y="21.5" width="53" height="2.5" fill="#16120f"/><g class="w"><circle cx="15" cy="24.5" r="4.8" fill="#16120f"/><circle cx="15" cy="24.5" r="1.7" fill="#f4efe8"/><line x1="15" y1="21" x2="15" y2="28" stroke="#f4efe8" stroke-width="1"/></g><g class="w"><circle cx="46" cy="24.5" r="4.8" fill="#16120f"/><circle cx="46" cy="24.5" r="1.7" fill="#f4efe8"/><line x1="46" y1="21" x2="46" y2="28" stroke="#f4efe8" stroke-width="1"/></g></svg></b></div></header>
<main>
'''

FOOT = '''</main>
<footer class="site"><div class="wrap">
<div><span class="plate"><img src="img/logo.png" alt="KFV Neustadt/WN"></span><p style="margin-top:16px">Kreisfeuerwehrverband Neustadt an der Waldnaab e.V.<br>Hauptstraße 7 · 92706 Luhe-Wildenau</p></div>
<ul><li><a href="impressum.html">Impressum</a></li><li><a href="datenschutz.html">Datenschutz</a></li><li><a href="kontakt.html">Kontakt</a></li></ul>
</div></footer>
<button class="sos" type="button" aria-label="Notruf-Hilfe: So meldest du einen Notfall"><span>112</span></button>
<dialog id="notruf" aria-labelledby="nr-t"><button class="x" type="button" aria-label="Schließen">×</button>
<div class="eyebrow">Im Ernstfall</div><h2 id="nr-t" style="margin:14px 0 10px">Notruf 112</h2>
<p style="margin-bottom:18px">Ruhig bleiben und die fünf W-Fragen beantworten:</p>
<ol class="w5"><li><span><b>Wo</b> ist es passiert? Ort, Straße, Hausnummer</span></li><li><span><b>Was</b> ist passiert?</span></li><li><span><b>Wie viele</b> Betroffene gibt es?</span></li><li><span><b>Welche</b> Art von Verletzungen oder Gefahren?</span></li><li><span><b>Warten</b> auf Rückfragen der Leitstelle – nicht selbst auflegen.</span></li></ol></dialog>
<div class="alarm" aria-hidden="true"></div><div class="toast" role="status"></div>
<script src="js/main.js"></script></body></html>'''

def pagehead(title_html, crumbs, lead=""):
    c = " &nbsp;/&nbsp; ".join(crumbs)
    l = f'<p class="lead">{lead}</p>' if lead else ""
    return f'<section class="pagehead"><div class="wrap"><div class="crumbs">{c}</div><h1>{title_html}</h1>{l}</div></section>\n'

def statbar():
    items=[("113","Freiwillige Feuerwehren",""),("2","Werk&shy;feuer&shy;wehren",""),("4655","Aktive",""),("883","Jugendliche",""),("3170","Einsätze","e"),("1","Gemeinsames Ziel","")]
    cells="".join(f'<div class="sb {c}"><b data-count="{n}">0</b><span>{l}</span></div>' for n,l,c in items)
    return f'<section class="statbar" aria-label="Die Feuerwehren im Landkreis in Zahlen"><div class="wrap"><div class="sbg">{cells}</div><p class="sb-note">Stand 31.12.2023 · Die Feuerwehren im Landkreis in Zahlen</p></div></section>'

def stats(extra_id=""):
    return '''<section class="pad dark"><div class="wrap">
<div class="eyebrow" style="color:var(--signal)">Daten · Fakten · Hintergründe</div>
<h2 style="margin-top:20px">Die Feuerwehren im Landkreis<br>in Zahlen</h2>
<div class="stats">
<div class="stat a"><span class="ghost">AKTIV</span><div><b data-count="4655">0</b></div><div><span class="l">Aktive</span><small>Frauen und Männer im Feuerwehrdienst – ehrenamtlich, rund um die Uhr.</small></div></div>
<div class="stat e"><div><b data-count="3170">0</b></div><div><span class="l">Einsätze</span><small>Im Schnitt rund 9 pro Tag.</small></div></div>
<div class="stat s"><div><b data-count="113">0</b></div><div><span class="l">Freiwillige Feuerwehren</span></div></div>
<div class="stat s"><div><b data-count="2">0</b></div><div><span class="l">Werkfeuerwehren</span></div></div>
<div class="stat s"><div><b data-count="883">0</b></div><div><span class="l">Jugendliche</span><div class="bar" style="margin-top:14px"><i style="--w:100%"></i></div></div></div>
<div class="stat s z"><div><b data-count="1">0</b></div><div><span class="l">Gemeinsames Ziel</span><small>Menschen helfen.</small></div></div>
</div>
<p class="note">Stand 31.12.2023 · Quelle: kfv-neustadt.de</p>
</div></section>
'''

def write(name, html):
    open(os.path.join(OUT, name), "w").write(html)

# ---------- Daten ----------
fb = [
 ("Fahrzeuge, Geräte, Ausrüstung","Dienstkleidung, Atemschutz","KBI Martin List"),
 ("Sozialwesen","Vereinswesen, Rechtsschutz, Versicherungsschutz, Steuern","Anton Schwägerl · FF Vohenstrauß"),
 ("Ausbildung","Lehrmaterial, Weiterbildung","KBM Michael Roith"),
 ("Vorbeugender Brandschutz","Vorbeugender Brand- und Gefahrenschutz, vorbeugender Umweltschutz","KBR Marco Saller"),
 ("Einsatz","Katastrophenschutz, Zivilschutz","KBM Manuel Bock"),
 ("Öffentlichkeitsarbeit","Archivwesen, Homepage, Landkreisbroschüre","KBM Alexander Kleber"),
 ("IuK-a · Datenverarbeitung","Datenverarbeitung, ILS","KBM Matthias Höning"),
 ("IuK-b · Kommunikation","Kommunikationstechnik, Funkwesen","KBI Wolfgang Schwarz"),
 ("Ärztlicher Dienst","Gesundheitswesen","Fachberater Arzt Rüdiger Hettler · FF Altenhammer"),
 ("Brandschutzerziehung","Brandschutzaufklärung","Thomas Mathes · FF Wurz"),
 ("Frauenarbeit","Frauen im Feuerwehrdienst","Martina Zielbauer · FF Böhmischbruck"),
 ("Wettbewerbe","Schiedsrichter","KBM Christian Demleitner"),
 ("Musik","Feuerwehrmusik",None),
 ("PSNV","Feuerwehr und Seelsorge, psychosoziale Notfallversorgung","Gerhard Kühner · FF Floß"),
 ("CBRN / Gefahrgut","Chemische, biologische, radiologische und nukleare Gefahren","KBM Alexander Kleber"),
]
# 15 Einträge (7a+7b) -> Nummerierung 1..14 mit 7a/7b
nums = ["01","02","03","04","05","06","07a","07b","08","09","10","11","12","13","14"]

# (Rolle, Name, Einheit, Gruppe)
ausschuss = [
 ("Verbandsvorsitzender · Kreisbrandrat","Marco Saller","Kreisbrandinspektion","Führung"),
 ("1. stellv. Verbandsvorsitzender","Alexander Richter","FF Grafenwöhr","Führung"),
 ("2. stellv. Verbandsvorsitzender","Wolfgang Schraml","FF Hammerles","Führung"),
 ("3. stellv. Verbandsvorsitzender · Kreisbrandinspektor","Martin Weig","KBI Neustadt/WN","Führung"),
 ("Kreisbrandinspektor","Martin List","KBI Neustadt/WN","KBI"),
 ("Kreisbrandinspektor","Wolfgang Schwarz","KBI Neustadt/WN","KBI"),
 ("Kreisbrandmeister","Christian Demleitner","KBI Neustadt/WN","KBI"),
 ("Kreisbrandmeister","Reiner Kopp","KBI Neustadt/WN","KBI"),
 ("Kreisbrandmeister","Alexander Klettner","KBI Neustadt/WN","KBI"),
 ("Kreisfeuerwehrarzt","Rüdiger Hettler","KBI Neustadt/WN","KBI"),
 ("Kreisjugendfeuerwehrwartin · Kreisbrandmeisterin","Mirjam Schuller","KBI Neustadt/WN","KBI"),
 ("Schriftführerin","Vera Stahl","FF Waidhaus","Verband"),
 ("Schatzmeister","Andreas Hochwart","FF Schirmitz","Verband"),
 ("Kreisfrauenbeauftragte","Martina Zielbauer","FF Böhmischbruck","Verband"),
 ("Vertreter Vorsitzende · KBI Mitte","Markus Ludwig","FF Lanz","Vertreter"),
 ("Vertreter Vorsitzende · KBI West","Thomas Gmeiner","FF Kaltenbrunn","Vertreter"),
 ("Vertreter Vorsitzende · KBI Ost","Michael Schwenke","FF Waldau","Vertreter"),
 ("Vertreter Kommandanten · KBI Mitte","Thomas Kellner","FF Püchersreuth","Vertreter"),
 ("Vertreter Kommandanten · KBI West","Markus Eichermüller","FF Zessau","Vertreter"),
 ("Vertreter Kommandanten · KBI Ost","Andreas Sax","FF Böhmischbruck","Vertreter"),
 ("Vertreter des Landratsamtes · Landrat","Andreas Meier","Landratsamt Neustadt/WN","Gäste"),
 ("Vertreter der Bürgermeister","Karlheinz Budnik","Stadt Windischeschenbach","Gäste"),
]
import unicodedata
def slug(n):
    t=n.lower().replace('ä','ae').replace('ö','oe').replace('ü','ue').replace('ß','ss')
    return '-'.join(t.split())
def mono(n):
    return f'<span class="mono">{ini(n)}<img src="img/personen/{slug(n)}.jpg" alt="{n}" loading="lazy" onerror="this.remove()"></span>'
def photo(cap):
    return f'<figure class="photo rv"><img src="img/verbandsausschuss.jpg" alt="Gruppenfoto des Verbandsausschusses 2026 vor einem Feuerwehrfahrzeug" loading="lazy"><figcaption>{cap}</figcaption></figure>'
ICON={0:"FB1",1:"FB2",2:"FB3",3:"FB4",4:"FB5",5:"FB6",6:"FB7",7:"FB7",8:"FB8",9:"FB9",10:"FB10",11:"FB11",12:"FB12",13:"FB13",14:"FB14_CBRN"}
def ini(n):
    p = n.split(); return p[0][0]+p[-1][0]

jugend = [
 ("Mirjam Schuller","Kreisjugendwartin"),("Dominik Zintl","stv. KJW Ost"),("Umberto Vicenzotto","stv. KJW Mitte"),
 ("Pia Schecklmann","stv. KJW West"),("Hanna Häring","Kreisjugendgruppensprecherin"),("Julia Wolfram","Kinderfeuerwehr"),
 ("Andreas Holfelner","Kassier"),("Eva Balk","Schriftführerin"),("Christian Gleißner","Gerätewart"),
 ("Verena Lindner","Social Media"),("Alexander Klettner","Wettbewerbe"),("Wolfgang Gollwitzer","KJR-Delegierter"),
]

news = [
 ("27. November 2026","Erfolgreiche MTA-Zwischenprüfung in Mantel",""),
 ("25. November 2026","Feuerwehr unterstützt Grundschule beim Brandschutz","Die Freiwillige Feuerwehr Floß unterstützte die Lehrkräfte der Grundschule Floß mit einer Brandschutzschulung."),
 ("24. November 2026","2. Grundseminar BE/BA des BFV Oberpfalz in Amberg",""),
 ("17. November 2026","Lehrgang „Qualifizierte Erste Hilfe im Feuerwehrdienst“","Vierzehn Teilnehmende, Leitung: Kreisfeuerwehrarzt Rüdiger Hettler."),
 ("9. November 2026","Erfolgreiche MTA-Zwischenprüfung in Bernstein","15 Nachwuchskräfte aus dem KBM-Bereich NEW 3/2 stellten sich der Modularen Truppausbildung im Gerätehaus der FF Bernstein."),
]

# ---------- Startseite ----------
nl = "".join(f'<a class="rv" href="neuigkeiten.html"><time>{d}</time><h3>{t}</h3></a>' for d,t,_ in news[:3])
write("index.html", head("Start","start") + f'''
<div class="home"><section class="wrap home-hero"><div class="l">
<div class="eyebrow">Landkreis Neustadt a. d. Waldnaab</div>
<h1 style="font-size:clamp(42px,5.1vw,80px)">Immer zur Stelle.<br><span style="color:var(--red)">Gemeinsam.</span></h1>
<p class="lead">Der Kreisfeuerwehrverband verbindet 113 Feuerwehren im Landkreis – mit Ausbildung, Austausch und Zusammenhalt.</p>
<div style="display:flex;gap:14px;flex-wrap:wrap"><a class="btn" href="ueber-uns.html">Über uns <span class="arrow"></span></a><a class="btn ghost" href="lehrgaenge.html">Lehrgänge buchen</a></div>
</div><div class="r"><div><b>Notruf</b>Wähle 112.<br>Jederzeit.</div></div></section>
{statbar()}
<section class="pad"><div class="wrap">
<div class="sec-head"><div><div class="eyebrow">Neuigkeiten</div><h2 style="margin-top:20px">Aus den<br>Fachbereichen</h2></div><p><a class="btn ghost" href="neuigkeiten.html">Alle Artikel <span class="arrow"></span></a></p></div>
<div class="news">{nl}</div></div></section>
<section class="youth"><div class="wrap"><div><div class="eyebrow" style="color:var(--ink)">Nachwuchs</div><h2 style="margin-top:18px">883 junge Köpfe.</h2>
<p>Die Jugendfeuerwehren im Landkreis machen Kinder und Jugendliche fit – mit Teamgeist, Technik und Zeltlager.</p><a class="btn" href="jugend.html">Zur Kreisjugend <span class="arrow"></span></a></div><figure class="youth-ph rv"><img src="img/news/447/img004_800px.jpg" alt="Nachwuchs aus den Feuerwehren des Landkreises mit ihren Zeugnissen vor dem Löschfahrzeug" loading="lazy"></figure></div></section>
</div>''' + FOOT)

# ---------- Über uns ----------
fbl = "\n".join(f'<li class="rv"><a href="fachbereiche.html"><span class="no">{nums[i]}</span><span class="nm">{n}</span><span class="go"><span class="arrow"></span></span></a></li>' for i,(n,_,_) in enumerate(fb))
write("ueber-uns.html", head("Über uns","uns") + f'''
<section class="hero"><div class="hero-flame"></div><div class="wrap">
<div class="crumbs"><a href="index.html">Start</a> &nbsp;/&nbsp; Über uns</div>
<div class="hero-grid">
<h1><span>Wir sind</span><span class="o">die Feuer&shy;wehr</span><span>im Landkreis.</span></h1>
<div><p class="lead">Freiwillige, Werkfeuerwehren, Jugend und Fachleute – gemeinsam für Neustadt an der Waldnaab.</p>
<a class="btn" href="#fachbereiche">Fachbereiche ansehen <span class="arrow"></span></a></div>
</div></div></section>
<div class="pillars">
<a class="pillar rv" href="kreisbrandinspektion.html"><span class="tag">Führung im Einsatz</span><span class="n">01</span><h3>Kreisbrandinspektion</h3>
<p>Die Kreisbrandinspektion führt und koordiniert die Feuerwehren im Landkreis – in drei Bereichen: Mitte, West und Ost.</p>
<span class="more">Mehr erfahren <span class="arrow"></span></span></a>
<a class="pillar rv" href="verband.html"><span class="tag">Verein</span><span class="n">02</span><h3>Kreisfeuerwehrverband</h3>
<p>Der KFV vertritt die Feuerwehrleute im Landkreis, fördert Kameradschaft und organisiert Lehrgänge und Wettbewerbe.</p>
<span class="more">Mehr erfahren <span class="arrow"></span></span></a>
</div>
{photo('Der Verbandsausschuss 2026')}
{stats()}
<section class="pad" id="fachbereiche"><div class="wrap">
<div class="sec-head"><div><div class="eyebrow">Kreisfeuerwehrverband</div><h2 style="margin-top:20px">14 Fach&shy;bereiche</h2></div>
<p>Hinter jedem Fachbereich stehen Ehrenamtliche mit viel Know-how.</p></div>
<ul class="fb">{fbl}</ul>
<p style="margin-top:32px"><a class="btn ghost" href="fachbereiche.html">Alle mit Ansprechpartnern <span class="arrow"></span></a></p></div></section>
<section class="youth"><div class="wrap"><div><div class="eyebrow" style="color:var(--ink)">Nachwuchs</div><h2 style="margin-top:18px">Kreis&shy;jugend&shy;feuer&shy;wehr</h2>
<p>Löschen, Teamgeist, Zeltlager: Die Jugendfeuerwehren machen Kinder und Jugendliche fit.</p><a class="btn" href="jugend.html">Zur Jugend <span class="arrow"></span></a></div><figure class="youth-ph rv"><img src="img/news/451/img007_800px.jpg" alt="Junge Feuerwehrleute nach bestandener MTA-Zwischenprüfung in Mantel" loading="lazy"></figure></div></section>
''' + FOOT)

# ---------- Verband ----------
big = "".join(f'<div class="person rv">{mono(n)}<span class="role">{r}</span><h3>{n}</h3><span class="unit">{u}</span></div>' for r,n,u,g in ausschuss[:4])
rows = "".join(f'<li data-g="{g}"><span class="r">{r}</span><span class="n">{n}</span><span class="u">{u}</span></li>' for r,n,u,g in ausschuss[4:])
write("verband.html", head("Kreisfeuerwehrverband","uns") + pagehead("Kreis&shy;feuerwehr&shy;verband",['<a href="index.html">Start</a>','<a href="ueber-uns.html">Über uns</a>',"Kreisfeuerwehrverband"],"Das Netzwerk der Feuerwehren im Landkreis – getragen vom Ehrenamt.") + f'''
{photo('Verbandsausschuss 2026')}
<section class="pad"><div class="wrap">
<div class="sec-head"><div><div class="eyebrow">Vorstandschaft</div><h2 style="margin-top:20px">Die Spitze<br>des Verbands</h2></div><p>Vorsitzender und seine drei Stellvertreter führen den KFV.</p></div>
<div class="big4">{big}</div></div></section>
<section class="pad" style="padding-top:0"><div class="wrap">
<div class="sec-head"><div><div class="eyebrow">Verbandsausschuss</div><h2 style="margin-top:20px">Wer mit&shy;entscheidet</h2></div><p>Der Ausschuss vereint Kreisbrandinspektion, Feuerwehren, Landkreis und Gemeinden.</p></div>
<div class="chips" data-filter=".roster li"><button class="chip on" data-k="all">Alle</button><button class="chip" data-k="KBI">Kreisbrandinspektion</button><button class="chip" data-k="Verband">Verband</button><button class="chip" data-k="Vertreter">Vertreter</button><button class="chip" data-k="Gäste">Landkreis &amp; Gemeinden</button></div>
<ul class="roster">{rows}</ul></div></section>
<section class="pad dark"><div class="wrap"><div class="eyebrow" style="color:var(--signal)">Mehr zum Verband</div>
<div class="split" style="border-color:rgba(255,255,255,.25);margin-top:36px">
<a href="fachbereiche.html" style="border-color:rgba(255,255,255,.25)"><h3>Fachbereiche</h3><p style="color:#b8afa4">14 Bereiche von Ausbildung bis PSNV.</p></a>
<a href="jugend.html" style="border-color:rgba(255,255,255,.25)"><h3>Kreisjugend&shy;feuerwehr</h3><p style="color:#b8afa4">Das Team hinter dem Nachwuchs.</p></a>
<a href="#" style="border-color:rgba(255,255,255,.25)"><h3>Verbandssatzung</h3><p style="color:#b8afa4">Ziele, Aufgaben, Regeln.</p></a>
<a href="#" style="border-color:rgba(255,255,255,.25)"><h3>Geschäftsordnung</h3><p style="color:#b8afa4">Wie Sitzungen und Wahlen ablaufen.</p></a>
</div></div></section>
''' + FOOT)

# ---------- Fachbereiche ----------
fbx = "".join(f'<li class="rv{" open" if l is None else ""}"><span class="no">{nums[i]}</span><img class="ic" src="img/fb/{ICON[i]}.png" alt="" width="64" height="64" loading="lazy"><h3>{n}</h3><p>{d}</p><span class="lead-p">Leitung<b>{l if l else "Aktuell nicht besetzt"}</b></span></li>' for i,(n,d,l) in enumerate(fb))
write("fachbereiche.html", head("Fachbereiche","uns") + pagehead("Fach&shy;bereiche",['<a href="index.html">Start</a>','<a href="ueber-uns.html">Über uns</a>','<a href="verband.html">Kreisfeuerwehrverband</a>',"Fachbereiche"],"Vierzehn Themenfelder, vierzehn Teams – und für jedes ein Gesicht.") + f'''
<section class="pad"><div class="wrap"><ul class="fbx">{fbx}</ul></div></section>
''' + FOOT)

# ---------- Jugend ----------
jp = "".join(f'<div class="person rv">{mono(n)}<span class="role">{r}</span><h3>{n}</h3></div>' for n,r in jugend)
write("jugend.html", head("Kreisjugendfeuerwehr","uns") + pagehead("Kreis&shy;jugend&shy;feuer&shy;wehr",['<a href="index.html">Start</a>','<a href="ueber-uns.html">Über uns</a>',"Kreisjugendfeuerwehr"],"Wir machen den Nachwuchs fit – 883 Jugendliche sind im Landkreis dabei.") + f'''
<section class="youth"><div class="wrap"><div><div class="eyebrow" style="color:var(--ink)">Mitmachen</div><h2 style="margin-top:18px">Du willst dabei sein?</h2>
<p>Frag bei deiner Feuerwehr vor Ort oder melde dich direkt bei uns.</p><a class="btn" href="kontakt.html">Kontakt aufnehmen <span class="arrow"></span></a></div><figure class="youth-ph rv"><img src="img/news/447/img004_800px.jpg" alt="Nachwuchs aus den Feuerwehren des Landkreises mit ihren Zeugnissen vor dem Löschfahrzeug" loading="lazy"></figure></div></section>
<section class="pad"><div class="wrap">
<div class="sec-head"><div><div class="eyebrow">Das Team</div><h2 style="margin-top:20px">Die Kreis&shy;jugend&shy;leitung</h2></div><p>Ehrenamtliche aus allen drei Bereichen des Landkreises.</p></div>
<div class="big4">{jp}</div></div></section>
''' + FOOT)

# ---------- KBI ----------
kbi_people = [("Kreisbrandrat","Marco Saller"),("Kreisbrandinspektor","Martin Weig"),("Kreisbrandinspektor","Martin List"),("Kreisbrandinspektor","Wolfgang Schwarz"),
 ("Kreisbrandmeister","Christian Demleitner"),("Kreisbrandmeister","Reiner Kopp"),("Kreisbrandmeister","Alexander Klettner"),("Kreisbrandmeisterin","Mirjam Schuller"),("Kreisfeuerwehrarzt","Rüdiger Hettler")]
kp = "".join(f'<div class="person rv">{mono(n)}<span class="role">{r}</span><h3>{n}</h3></div>' for r,n in kbi_people)
write("kreisbrandinspektion.html", head("Kreisbrandinspektion","uns") + pagehead("Kreis&shy;brand&shy;inspektion",['<a href="index.html">Start</a>','<a href="ueber-uns.html">Über uns</a>',"Kreisbrandinspektion"],"Die Führung der Feuerwehren im Landkreis – aufgeteilt auf drei Bereiche.") + f'''
<section class="pad"><div class="wrap">
<div class="sec-head"><div><div class="eyebrow">Führungskräfte</div><h2 style="margin-top:20px">Das Team der KBI</h2></div><p>Kreisbrandrat, Kreisbrandinspektoren und Kreisbrandmeister tragen die Verantwortung im Einsatz und in der Ausbildung.</p></div>
<div class="big4">{kp}</div></div></section>
<section class="pad dark"><div class="wrap"><div class="eyebrow" style="color:var(--signal)">Gliederung</div><h2 style="margin-top:20px">Drei Bereiche</h2>
<div class="nums"><div class="num"><b>Ost</b><span>KBI Ost</span></div><div class="num"><b>Mitte</b><span>KBI Mitte</span></div><div class="num"><b>West</b><span>KBI West</span></div><div class="num"><b>3</b><span>Inspektions&shy;bereiche</span></div></div>
<p class="note">Das offizielle Organigramm der KBI liegt auf der Originalseite als Bild vor und kann hier als Grafik nachgebaut werden.</p></div></section>
''' + FOOT)

# ---------- Lehrgänge ----------
cats = ["Maschinisten","Atemschutz / CSA","Erste Hilfe","Führung / KatS","EDV","THL / Absturzsicherung","Schaumtrainer","Funk","Ausbilden"]
cl = "".join(f'<li class="rv"><a href="#"><span class="no">{i+1:02d}</span><span class="nm">{c}</span><span class="go"><span class="arrow"></span></span></a></li>' for i,c in enumerate(cats))
write("lehrgaenge.html", head("Lehrgänge","lehr") + pagehead("Lehr&shy;gänge",['<a href="index.html">Start</a>',"Lehrgänge"],"Vom Maschinisten bis zum Schaumtrainer – so kommst du zu deinem Lehrgang.") + f'''
<section class="pad"><div class="wrap">
<div class="sec-head"><div><div class="eyebrow">Drei Wege</div><h2 style="margin-top:20px">Wo findet<br>dein Lehrgang statt?</h2></div><p>Je nach Lehrgang meldest du dich über die Feuerwehrschule, die Kreisausbildungsstelle oder die MTA an.</p></div>
<div class="routes">
<div class="route"><span class="tag">Staatlich</span><h3>Feuerwehr&shy;schulen</h3><p>Lehrgänge in Geretsried, Regensburg und Würzburg – aus dem Landkreis-Kontingent.</p><ul><li>Geretsried</li><li>Regensburg</li><li>Würzburg</li></ul></div>
<div class="route"><span class="tag">Vor Ort</span><h3>Kreis&shy;ausbildungs&shy;stelle</h3><p>Lehrgänge direkt im Landkreis – meist im eigenen Inspektionsbereich.</p><ul><li>Anmeldung beim Bereichs-KBM</li><li>Für alle offen: 6 Wochen vor Beginn</li></ul></div>
<div class="route"><span class="tag">Grundausbildung</span><h3>MTA</h3><p>Modulare Truppausbildung mit Zwischenprüfung im Gerätehaus.</p><ul><li>Übersicht aller MTA-Termine</li></ul></div>
</div></div></section>
<section class="pad" style="padding-top:0"><div class="wrap">
<div class="eyebrow">So funktioniert’s</div><h2 style="margin:20px 0 40px">Anmeldung in 4 Schritten</h2>
<div class="steps">
<div class="step"><h3>Lehrgang wählen</h3><p>Passenden Lehrgang in der Übersicht aussuchen.</p></div>
<div class="step"><h3>Formular ausfüllen</h3><p>Der Kommandant füllt die Anmeldung aus und unterschreibt.</p></div>
<div class="step"><h3>Kosten bestätigen</h3><p>Gemeinde oder Firma unterschreibt für die Kostenübernahme.</p></div>
<div class="step"><h3>Beim KBM abgeben</h3><p>Die Anmeldung geht an den zuständigen Bereichs-KBM.</p></div>
</div></div></section>
<section class="pad dark"><div class="wrap"><div class="sec-head"><div><div class="eyebrow" style="color:var(--signal)">Kreisausbildungsstelle</div><h2 style="margin-top:20px">Lehrgangs&shy;übersicht</h2></div><p style="color:#b8afa4">Alle Kategorien auf einen Blick.</p></div>
<ul class="fb" style="border-color:rgba(255,255,255,.3)">{cl}</ul></div></section>
''' + FOOT.replace("</main>","</main>"))

# ---------- Termine (Beispiele!) ----------
ev = [("12","Jan","Verbandsausschuss-Sitzung","Beispieltermin · Luhe-Wildenau","Sitzung"),
      ("24","Jan","MTA-Zwischenprüfung","Beispieltermin · KBM-Bereich NEW 3","Prüfung"),
      ("07","Feb","Lehrgang Atemschutz / CSA","Beispieltermin · Kreisausbildungsstelle","Lehrgang"),
      ("21","Feb","Kreisjugendleiter-Treffen","Beispieltermin · Landkreis","Jugend")]
ag = "".join(f'<li class="rv"><div class="date"><b>{d}</b><span>{m}</span></div><div><h3>{t}</h3><p>{p}</p></div><span class="badge{" r" if b=="Lehrgang" else ""}">{b}</span></li>' for d,m,t,p,b in ev)
write("termine.html", head("Termine","termine") + pagehead("Termine",['<a href="index.html">Start</a>',"Termine"],"Was ansteht im Landkreis. Die Einträge unten sind Beispiele für die Gestaltung.") + f'''
<section class="pad"><div class="wrap"><ul class="agenda">{ag}</ul></div></section>
''' + FOOT)

# ---------- News ----------
nw = "".join(f'<li class="rv"><div class="date"><b>{d.split()[0].rstrip(".")}</b><span>{d.split()[1][:3]}</span></div><div><h3>{t}</h3>{f"<p>{p}</p>" if p else ""}</div><span class="badge">Lesen</span></li>' for d,t,p in news)
write("neuigkeiten.html", head("Neuigkeiten","news") + pagehead("Neuig&shy;keiten",['<a href="index.html">Start</a>',"Neuigkeiten"],"Aus den Fachbereichen und den Feuerwehren im Landkreis.") + f'''
<section class="pad"><div class="wrap"><ul class="agenda">{nw}</ul></div></section>
''' + FOOT)

# ---------- Kontakt ----------
write("kontakt.html", head("Kontakt","kontakt") + pagehead("Kontakt",['<a href="index.html">Start</a>',"Kontakt"],"Schreib uns oder ruf an – wir melden uns.") + '''
<section class="pad"><div class="wrap contact">
<form class="f">
<div class="two"><label>Name<input required></label><label>E-Mail<input type="email" required></label></div>
<label>Anliegen<select><option>Allgemeine Frage</option><option>Lehrgang</option><option>Jugendfeuerwehr</option><option>Presse</option></select></label>
<label>Nachricht<textarea required></textarea></label>
<div><button class="btn" type="submit" style="border:0;cursor:pointer">Absenden <span class="arrow"></span></button></div>
</form>
<div><dl class="mail"><dt>Verbandsvorsitzender</dt><dd>Kreisbrandrat Marco Saller</dd>
<dt>Adresse</dt><dd>Hauptstraße 7<br>92706 Luhe-Wildenau</dd>
<dt>Telefon</dt><dd><a href="tel:096079223511">09607 / 9223511</a></dd>
<dt>Fax</dt><dd>09607 / 9226991</dd>
<dt>E-Mail</dt><dd><a href="mailto:info@kfv-neustadt.de">info@kfv-neustadt.de</a></dd></dl></div>
</div></section>
''' + FOOT)
print("ok")

# =================== v3: Musterberichte + Formulare ===================
def article(fn, cat, title, date, fb_name, ort, lead, facts, body, quote, prev_next):
    fx = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k,v in facts)
    ph = "".join('<div class="ph"><span>Foto</span></div>' for _ in range(3))
    html = head(title.split(":")[0], "news") + f'''
<article>
<section class="pagehead art-head"><div class="wrap">
<div class="crumbs"><a href="index.html">Start</a> &nbsp;/&nbsp; <a href="neuigkeiten.html">Neuigkeiten</a> &nbsp;/&nbsp; {cat}</div>
<div class="art-tags"><span class="badge r">Musterbericht</span><span class="badge">{cat}</span></div>
<h1>{title}</h1>
<div class="meta"><span>{date}</span><span>{fb_name}</span><span>{ort}</span></div>
</div></section>
<div class="wrap art">
<aside class="facts rv"><h3>Auf einen Blick</h3><dl>{fx}</dl></aside>
<div class="prose">
<p class="intro">{lead}</p>
<div class="ph hero-ph rv"><span>Titelfoto · 16:9</span></div>
{body}
<blockquote class="rv"><p>{quote[0]}</p><cite>{quote[1]}</cite></blockquote>
<div class="gallery">{ph}</div>
<p class="note-muster">Dieser Bericht ist ein Muster zur Gestaltung. Orte, Personen und Zahlen sind frei erfunden.</p>
</div></div>
<section class="pad" style="padding-top:0"><div class="wrap"><div class="split">{prev_next}</div></div></section>
</article>
''' + FOOT
    write(fn, html)

article("bericht-lehrgang.html","Lehrgang","Atemschutz-Lehrgang: Neun Tage, ein Ziel","12. Januar 2027","Fachbereich Ausbildung","Musterhausen",
 "Zwölf Feuerwehrfrauen und -männer aus dem ganzen Landkreis haben in der vergangenen Woche den Lehrgang „Atemschutzgeräteträger“ erfolgreich abgeschlossen. Die Abschlussübung zeigte, was in den Tagen davor geübt wurde.",
 [("Teilnehmende","12"),("Dauer","9 Tage"),("Ort","Musterhausen"),("Leitung","Max Mustermann")],
 '''<h2>Vom Anlegen bis zum Ernstfall</h2>
<p>Am ersten Tag standen Gerätekunde und Sicherheitsregeln auf dem Plan. Danach wurde Schritt für Schritt geübt: Anlegen des Geräts, Orientieren unter Sicht-Einschränkung, Arbeiten in der Übungsstrecke. Jede Einheit begann mit einer kurzen Wiederholung und endete mit einer gemeinsamen Auswertung.</p>
<h2>Die Abschlussübung</h2>
<p>Zum Abschluss musste die Gruppe ein Szenario im verrauchten Gebäude bewältigen: Personensuche, Wasserversorgung, Rückzug. Die Ausbilder beobachteten Absprachen und Handgriffe und gaben im Anschluss Rückmeldung.</p>
<p>Alle Teilnehmenden bestanden. Die Zeugnisse wurden im Gerätehaus überreicht.</p>''',
 ("Gute Ausbildung merkt man erst, wenn es darauf ankommt. Genau dafür üben wir.","Erika Musterfrau, Lehrgangsteilnehmerin (fiktiv)"),
 '<a href="bericht-uebung.html"><span class="badge">Nächster Bericht</span><h3>Gemeinsame Übung: Wasser marsch am Dorfweiher</h3><p>Drei Feuerwehren, eine Wasserversorgung über lange Wegstrecke.</p></a><a href="neuigkeiten.html"><span class="badge">Übersicht</span><h3>Alle Neuigkeiten</h3><p>Zurück zu allen Berichten aus den Fachbereichen.</p></a>')

article("bericht-uebung.html","Übung","Gemeinsame Übung: Wasser marsch am Dorfweiher","28. Januar 2027","Fachbereich Einsatz","Beispieldorf",
 "Drei Feuerwehren haben am Samstag gemeinsam eine Wasserversorgung über lange Wegstrecke aufgebaut. Ziel der Übung war, Abläufe zu festigen und die Zusammenarbeit zwischen den Ortswehren zu stärken.",
 [("Beteiligt","3 Feuerwehren"),("Einsatzkräfte","ca. 45"),("Dauer","3 Stunden"),("Schlauchstrecke","ca. 800 m")],
 '''<h2>Ausgangslage</h2>
<p>Angenommen wurde ein Brand in einem abgelegenen Anwesen ohne ausreichende Hydranten. Die nächste Wasserentnahmestelle lag am Dorfweiher, rund 800 Meter entfernt.</p>
<h2>Ablauf</h2>
<p>Die erste Feuerwehr richtete die Entnahmestelle ein, die zweite verlegte die Förderstrecke, die dritte sicherte die Einsatzstelle und übernahm die Verteilung. Über Funk wurden die Schritte abgestimmt.</p>
<h2>Fazit</h2>
<p>Nach rund 40 Minuten stand das Wasser an der Einsatzstelle. In der Nachbesprechung wurden Verbesserungen bei der Kennzeichnung der Leitungen und der Funkdisziplin festgehalten.</p>''',
 ("Wenn drei Wehren Hand in Hand arbeiten, geht es schneller, als jede für sich es könnte.","Hans Beispiel, Einsatzleiter der Übung (fiktiv)"),
 '<a href="bericht-lehrgang.html"><span class="badge">Vorheriger Bericht</span><h3>Atemschutz-Lehrgang: Neun Tage, ein Ziel</h3><p>Zwölf Teilnehmende schließen ab.</p></a><a href="neuigkeiten.html"><span class="badge">Übersicht</span><h3>Alle Neuigkeiten</h3><p>Zurück zu allen Berichten aus den Fachbereichen.</p></a>')

# Neuigkeiten: Muster oben
def li(d, t, p, href=None, muster=False):
    day, mon = d.split()[0].rstrip("."), d.split()[1][:3]
    h = f'<a href="{href}">{t}</a>' if href else t
    b = '<span class="badge r">Muster</span>' if muster else '<span class="badge">Lesen</span>'
    return f'<li class="rv"><div class="date"><b>{day}</b><span>{mon}</span></div><div><h3>{h}</h3>{f"<p>{p}</p>" if p else ""}</div>{b}</li>'
items = li("28. Januar 2027","Gemeinsame Übung: Wasser marsch am Dorfweiher","Drei Feuerwehren, eine Wasserversorgung über lange Wegstrecke.","bericht-uebung.html",True) \
      + li("12. Januar 2027","Atemschutz-Lehrgang: Neun Tage, ein Ziel","Zwölf Teilnehmende schließen den Lehrgang erfolgreich ab.","bericht-lehrgang.html",True) \
      + "".join(li(d,t,p) for d,t,p in news)
write("neuigkeiten.html", head("Neuigkeiten","news") + pagehead("Neuig&shy;keiten",['<a href="index.html">Start</a>',"Neuigkeiten"],"Aus den Fachbereichen und den Feuerwehren im Landkreis.") + f'<section class="pad"><div class="wrap"><ul class="agenda">{items}</ul></div></section>' + FOOT)

# Kontakt mit Varianten
CONSENT = '<label class="chk"><input type="checkbox" name="consent" required><span>Ich habe die <a href="datenschutz.html" target="_blank" rel="noopener">Datenschutzhinweise</a> gelesen und bin mit der Verarbeitung meiner Angaben einverstanden.</span></label><input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'
def fld(label, inner, hint=""):
    return f'<label>{label}{inner}<em class="err"></em>{f"<small>{hint}</small>" if hint else ""}</label>'
IN = lambda n,t="text",r=True,ph="": f'<input name="{n}" type="{t}"{" required" if r else ""} placeholder="{ph}">'
SEL = lambda n,opts: f'<select name="{n}">' + "".join(f"<option>{o}</option>" for o in opts) + "</select>"
SUBMIT = lambda txt: f'<div><button class="btn" type="submit" style="border:0;cursor:pointer">{txt} <span class="arrow"></span></button></div>'

forms = {
 "allgemein": ("Allgemeine Anfrage", f'''<div class="two">{fld("Name",IN("name"))}{fld("E-Mail",IN("mail","email"))}</div>
{fld("Betreff",SEL("subject",["Allgemeine Frage","Verband &amp; Mitgliedschaft","Termine","Technik / Webseite"]))}
{fld("Nachricht",'<textarea name="msg" required></textarea>')}{CONSENT}{SUBMIT("Nachricht senden")}'''),
 "lehrgang": ("Lehrgang anmelden", f'''<div class="two">{fld("Name",IN("name"))}{fld("Geburtsdatum",IN("dob","date"))}</div>
<div class="two">{fld("Feuerwehr",IN("ff",ph="z. B. FF Musterhausen"))}{fld("E-Mail",IN("mail","email"))}</div>
{fld("Lehrgang",SEL("kurs",["Maschinist","Atemschutz / CSA","Erste Hilfe","Führung / KatS","EDV","THL / Absturzsicherung","Schaumtrainer","Funk","Ausbilden","MTA"]))}
{fld("Durchführungsort",SEL("ort",["Kreisausbildungsstelle (Landkreis)","Feuerwehrschule Geretsried","Feuerwehrschule Regensburg","Feuerwehrschule Würzburg"]),"Das Formular ersetzt nicht die Unterschrift von Kommandant und Kostenträger.")}
{fld("Bemerkung",'<textarea name="msg" style="min-height:100px"></textarea>')}{CONSENT}{SUBMIT("Anmeldung absenden")}'''),
 "jugend": ("Jugendfeuerwehr", f'''<div class="two">{fld("Name Erziehungsberechtigte/r",IN("name"))}{fld("E-Mail",IN("mail","email"))}</div>
<div class="two">{fld("Alter des Kindes",IN("age","number",ph="z. B. 11"))}{fld("Wohnort",IN("ort"))}</div>
{fld("Interesse",SEL("kind",["Kinderfeuerwehr","Jugendfeuerwehr","Weiß ich noch nicht"]))}
{fld("Nachricht",'<textarea name="msg" style="min-height:100px"></textarea>')}{CONSENT}{SUBMIT("Anfrage senden")}'''),
 "presse": ("Presse", f'''<div class="two">{fld("Name",IN("name"))}{fld("Redaktion",IN("red"))}</div>
<div class="two">{fld("E-Mail",IN("mail","email"))}{fld("Telefon",IN("tel","tel",False))}</div>
{fld("Frist",IN("frist","date",False),"Optional – bis wann brauchen Sie eine Antwort?")}
{fld("Anfrage",'<textarea name="msg" required></textarea>')}{CONSENT}{SUBMIT("Anfrage senden")}'''),
}
tabs = "".join(f'<button type="button" role="tab" class="tab{" on" if i==0 else ""}" data-t="{k}" aria-selected="{"true" if i==0 else "false"}">{v[0]}</button>' for i,(k,v) in enumerate(forms.items()))
panels = "".join(f'<form class="f" id="p-{k}" role="tabpanel" novalidate{" hidden" if i else ""}>{v[1]}</form>' for i,(k,v) in enumerate(forms.items()))
write("kontakt.html", head("Kontakt","kontakt") + pagehead("Kontakt",['<a href="index.html">Start</a>',"Kontakt"],"Wähle dein Anliegen – wir leiten es direkt an die richtige Stelle.") + f'''
<section class="pad"><div class="wrap contact">
<div><div class="tabs" role="tablist">{tabs}</div>{panels}</div>
<div><dl class="mail"><dt>Verbandsvorsitzender</dt><dd>Kreisbrandrat Marco Saller</dd>
<dt>Adresse</dt><dd>Hauptstraße 7<br>92706 Luhe-Wildenau</dd>
<dt>Telefon</dt><dd><a href="tel:096079223511">09607 / 9223511</a></dd>
<dt>Fax</dt><dd>09607 / 9226991</dd>
<dt>E-Mail</dt><dd><a href="mailto:info@kfv-neustadt.de">info@kfv-neustadt.de</a></dd></dl>
<p class="note-muster" style="margin-top:20px">Prototyp: Formulare werden nicht versendet.</p></div>
</div></section>
''' + FOOT)
print("v3 ok")

# =================== v4: Porträts, KBI-Organigramm, Wissen ===================
def pcard(name, role, fk="", s=None):
    sl = s or slug(name)
    fkh = f'<span class="fk">{fk}</span>' if fk else ""
    img = f'<img src="img/personen/{sl}.jpg" alt="{name}" loading="lazy" onerror="this.remove()">' if name != "Nicht besetzt" else ""
    return f'<div class="pcard rv"><div class="pic"><span class="ini">{ini(name) if name!="Nicht besetzt" else "?"}</span>{img}</div><div class="tx"><span class="role">{role}</span><h3>{name}</h3>{fkh}</div></div>'

# --- Verband: Vorstand mit Foto ---
vor = [("Marco Saller","Verbandsvorsitzender · Kreisbrandrat"),("Alexander Richter","1. stellv. Vorsitzender · FF Grafenwöhr"),
       ("Wolfgang Schraml","2. stellv. Vorsitzender · FF Hammerles"),("Martin Weig","3. stellv. Vorsitzender · Kreisbrandinspektor"),
       ("Vera Stahl","Schriftführerin · FF Waidhaus"),("Andreas Hochwart","Schatzmeister · FF Schirmitz")]
vg = "".join(pcard(n,r) for n,r in vor)
skip = {"Marco Saller","Alexander Richter","Wolfgang Schraml","Martin Weig","Vera Stahl","Andreas Hochwart"}
rows2 = "".join(f'<li data-g="{g}"><span class="r">{r}</span><span class="n">{n}</span><span class="u">{u}</span></li>' for r,n,u,g in ausschuss if n not in skip)
write("verband.html", head("Kreisfeuerwehrverband","uns") + pagehead("Kreis&shy;feuerwehr&shy;verband",['<a href="index.html">Start</a>','<a href="ueber-uns.html">Über uns</a>',"Kreisfeuerwehrverband"],"Das Netzwerk der Feuerwehren im Landkreis – getragen vom Ehrenamt.") + f'''
{photo('Verbandsausschuss 2026')}
<section class="pad"><div class="wrap">
<div class="sec-head"><div><div class="eyebrow">Vorstandschaft</div><h2 style="margin-top:20px">Die Spitze<br>des Verbands</h2></div><p>Vorsitzender, drei Stellvertreter, Schriftführerin und Schatzmeister führen den KFV.</p></div>
<div class="pgrid lg" style="--c:3">{vg}</div></div></section>
<section class="pad" style="padding-top:0"><div class="wrap">
<div class="sec-head"><div><div class="eyebrow">Verbandsausschuss</div><h2 style="margin-top:20px">Wer mit&shy;entscheidet</h2></div><p>Der Ausschuss vereint Kreisbrandinspektion, Feuerwehren, Landkreis und Gemeinden.</p></div>
<div class="chips" data-filter=".roster li"><button class="chip on" data-k="all">Alle</button><button class="chip" data-k="KBI">Kreisbrandinspektion</button><button class="chip" data-k="Verband">Verband</button><button class="chip" data-k="Vertreter">Vertreter</button><button class="chip" data-k="Gäste">Landkreis &amp; Gemeinden</button></div>
<ul class="roster">{rows2}</ul></div></section>
<section class="pad dark"><div class="wrap"><div class="eyebrow" style="color:var(--signal)">Mehr zum Verband</div>
<div class="split" style="border-color:rgba(255,255,255,.25);margin-top:36px">
<a href="fachbereiche.html" style="border-color:rgba(255,255,255,.25)"><h3>Fachbereiche</h3><p style="color:#b8afa4">14 Bereiche von Ausbildung bis PSNV.</p></a>
<a href="jugend.html" style="border-color:rgba(255,255,255,.25)"><h3>Kreisjugend&shy;feuerwehr</h3><p style="color:#b8afa4">Das Team hinter dem Nachwuchs.</p></a>
<a href="#" style="border-color:rgba(255,255,255,.25)"><h3>Verbandssatzung</h3><p style="color:#b8afa4">Ziele, Aufgaben, Regeln.</p></a>
<a href="#" style="border-color:rgba(255,255,255,.25)"><h3>Geschäftsordnung</h3><p style="color:#b8afa4">Wie Sitzungen und Wahlen ablaufen.</p></a>
</div></div></section>
''' + FOOT)

# --- KBI: Organigramm mit Funkrufnamen ---
fk = "Florian Neustadt Land"
kopf = [pcard("Marco Saller","Kreisbrandrat",f"{fk} 1"),
 pcard("Matthias Höning","KBM EDV &amp; Ausbildung I",f"{fk} 1/1"),pcard("Mirjam Schuller","KBM'in Jugend",f"{fk} 1/2"),
 pcard("Michael Roith","KBM Ausbildung II",f"{fk} 1/3"),pcard("Alexander Kleber","KBM Gefahrgut &amp; ÖA",f"{fk} 1/4"),
 pcard("Rüdiger Hettler","Fachberater Feuerwehrarzt",f"{fk} 1/5"),pcard("Manuel Bock","KBM Katastrophenschutz",f"{fk} 1/6"),
 pcard("Timo Krauß","KBM Sonderaufgaben",f"{fk} 1/7")]
bereiche = [("Ost",[pcard("Martin Weig","Kreisbrandinspektor Bereich Ost",f"{fk} 2",s="martin-weig"),pcard("Thomas Kleber","KBM Bereich Ost 1",f"{fk} 2/1"),pcard("Matthias Schmidt","KBM Bereich Ost 2",f"{fk} 2/2"),pcard("Christian Demleitner","KBM Bereich Ost 3",f"{fk} 2/3")]),
 ("Mitte",[pcard("Martin List","Kreisbrandinspektor Bereich Mitte",f"{fk} 3"),pcard("Carola Adam","KBM'in Bereich Mitte 1",f"{fk} 3/1"),pcard("Dominik Lang","KBM Bereich Mitte 2",f"{fk} 3/2"),pcard("Alexander Klettner","KBM Bereich Mitte 3",f"{fk} 3/3")]),
 ("West",[pcard("Wolfgang Schwarz","Kreisbrandinspektor Bereich West",f"{fk} 4"),pcard("Nicht besetzt","KBM Bereich West 1",f"{fk} 4/1"),pcard("Jürgen Haider","KBM Bereich West 2",f"{fk} 4/2"),pcard("Reiner Kopp","KBM Bereich West 3",f"{fk} 4/3")])]
bsec = "".join(f'<section class="pad" style="padding-top:0"><div class="wrap"><div class="bereich"><h2><span class="o">Bereich</span> {n}</h2></div><div class="pgrid" style="--c:4">{"".join(c)}</div></div></section>' for n,c in bereiche)
write("kreisbrandinspektion.html", head("Kreisbrandinspektion","uns") + pagehead("Kreis&shy;brand&shy;inspektion",['<a href="index.html">Start</a>','<a href="ueber-uns.html">Über uns</a>',"Kreisbrandinspektion"],"Die Führung der Feuerwehren im Landkreis – ein Kreisbrandrat, drei Inspektoren, viele Kreisbrandmeister.") + f'''
<section class="pad"><div class="wrap">
<div class="sec-head"><div><div class="eyebrow">Führungsebene</div><h2 style="margin-top:20px">Kreisbrandrat<br>&amp; Fachbereiche</h2></div></div>
<div class="pgrid" style="--c:4">{"".join(kopf)}</div></div></section>
{bsec}
<section class="pad dark"><div class="wrap"><div class="eyebrow" style="color:var(--signal)">Gliederung</div><h2 style="margin-top:20px">Drei Inspektions&shy;bereiche</h2>
<p class="note" style="margin-top:20px"><a href="img/kbi-orga.jpg" style="border-bottom:2px solid var(--signal);color:#fff">Original-Organigramm ansehen</a></p></div></section>
''' + FOOT)

print("v4 ok")

# =================== v5: KBI-Führung auf „Über uns“ ===================
_f = os.path.join(OUT, "ueber-uns.html")
_h = open(_f).read()
_blk = f'''<section class="pad"><div class="wrap">
<div class="sec-head"><div><div class="eyebrow">Kreisbrandinspektion</div><h2 style="margin-top:20px">Die Führung<br>im Landkreis</h2></div>
<p>Der Kreisbrandrat und die drei Kreisbrandinspektoren führen die Feuerwehren in den Bereichen Ost, Mitte und West.</p></div>
<div class="pgrid" style="--c:4">
{pcard("Marco Saller","Kreisbrandrat","Florian Neustadt Land 1")}
{pcard("Martin Weig","Kreisbrandinspektor Bereich Ost","Florian Neustadt Land 2")}
{pcard("Martin List","Kreisbrandinspektor Bereich Mitte","Florian Neustadt Land 3")}
{pcard("Wolfgang Schwarz","Kreisbrandinspektor Bereich West","Florian Neustadt Land 4")}
</div>
<p style="margin-top:28px"><a class="btn ghost" href="kreisbrandinspektion.html">Alle Führungskräfte der KBI <span class="arrow"></span></a></p>
</div></section>
'''
_m = '<section class="pad dark">'
assert _h.count(_m) == 1
open(_f, "w").write(_h.replace(_m, _blk + _m, 1))
print("v5 ok")

# =================== v6: Echte Berichte + Terminkalender ===================
import json, re, html as _html
HERE = os.path.dirname(os.path.abspath(__file__))
NEWS = json.load(open(os.path.join(OUT, "tools", "news.json"), encoding="utf-8"))
esc = _html.escape
SLUG = {"451":"mta-mantel","450":"grundschule-floss","449":"grundseminar-amberg","448":"erste-hilfe-grafenwoehr","447":"mta-bernstein"}
SLUG.update({"446":"zuendfunke-lehrgangsjahr","445":"lehrgangskatalog-2027","444":"staerkemeldung-2026","443":"atemschutz-ausbildung",
"442":"neue-koffer-fachbereich","441":"mta-abschluss-mantel","440":"ehrenzeichen-georgenberg","439":"ehrenzeichen-hammerles",
"438":"schauuebung-altenhammer","437":"kommandantenwahl-letzau","436":"maschinistenlehrgang-ost","435":"schaumtrainer-waldthurn",
"434":"mta-abschluss-friedersreuth","433":"mta-abschluss-vohenstrauss","432":"mta-zwischenpruefung-mantel-2"})
for _old in ("bericht-lehrgang.html","bericht-uebung.html"):
    _p = os.path.join(OUT,_old)
    if os.path.exists(_p): os.remove(_p)

def teaser(a, n=170):
    t = next((b[1] for b in a["blocks"] if b[0]=="p"), "")
    if len(t) <= n: return t
    t = t[:n].rsplit(" ",1)[0]
    return t.rstrip(",.;:") + " …"

def hero_of(a):
    if a["hero_local"]: return a["hero_local"]
    return next((b[1] for b in a["blocks"] if b[0]=="img"), None)

def real_article(i, a):
    fn = f"bericht-{SLUG[a['id']]}.html"
    hero = hero_of(a)
    imgs = [b[1] for b in a["blocks"] if b[0]=="img" and b[1]!=hero]
    paras, credits, first = [], [], True
    for k, t in a["blocks"]:
        if k == "img": continue
        if re.match(r"^(Text|Bilder)( und (Bilder|Text))?\s*:", t):
            credits.append(t); continue
        if k in ("h2","h3","h4"):
            paras.append(f"<h2>{esc(t)}</h2>"); continue
        if "•" in t:
            parts = [x.strip() for x in t.split("•")]
            if parts[0]: paras.append(f"<p>{esc(parts[0])}</p>")
            paras.append("<ul class='plist'>" + "".join(f"<li>{esc(x)}</li>" for x in parts[1:] if x) + "</ul>")
            continue
        if first:
            paras.append(f"<p class='intro'>{esc(t)}</p>"); first = False
        else:
            paras.append(f"<p>{esc(t)}</p>")
    facts = [("Datum", a["date"]), ("Rubrik", a["cat"])]
    for c in credits:
        l, r = c.split(":", 1); facts.append((l.strip(), r.strip()))
    fx = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in facts)
    gal = ""
    if imgs:
        gal = '<div class="gallery real">' + "".join(f'<button type="button" class="gi" data-full="{u}"><img src="{u}" alt="Bild {n+1} zum Bericht: {esc(a["title"])}" loading="lazy"></button>' for n, u in enumerate(imgs)) + "</div>"
    hero_html = f'<figure class="art-hero rv"><img src="{hero}" alt="{esc(a["title"])}"></figure>' if hero else ""
    prev = NEWS[i+1] if i+1 < len(NEWS) else None
    nxt = NEWS[i-1] if i > 0 else None
    def pn(x, lab):
        if not x: return ""
        return f'<a href="bericht-{SLUG[x["id"]]}.html"><span class="badge">{lab}</span><h3>{esc(x["title"])}</h3><p>{esc(x["date"])}</p></a>'
    pn_html = pn(nxt, "Neuerer Bericht") + pn(prev, "Älterer Bericht")
    if not (nxt and prev): pn_html += '<a href="neuigkeiten.html"><span class="badge">Übersicht</span><h3>Alle Neuigkeiten</h3><p>Zurück zur Übersicht.</p></a>'
    page = head(a["title"].split(":")[0], "news") + f'''
<article>
<section class="pagehead art-head"><div class="wrap">
<div class="crumbs"><a href="index.html">Start</a> &nbsp;/&nbsp; <a href="neuigkeiten.html">Neuigkeiten</a> &nbsp;/&nbsp; {esc(a["cat"])}</div>
<div class="art-tags"><span class="badge">{esc(a["cat"])}</span><span class="badge">{esc(a["date"])}</span></div>
<h1>{esc(a["title"])}</h1>
</div></section>
<div class="wrap">{hero_html}</div>
<div class="wrap art">
<aside class="facts rv"><h3>Auf einen Blick</h3><dl>{fx}</dl></aside>
<div class="prose">{"".join(paras)}</div>
</div>
{f'<div class="wrap">{gal}</div>' if gal else ''}
<section class="pad"><div class="wrap"><div class="split">{pn_html}</div></div></section>
</article>
''' + FOOT
    write(fn, page)
    return fn

FILES = [real_article(i, a) for i, a in enumerate(NEWS)]

# Neuigkeiten-Übersicht
rows = ""
for a, fn in zip(NEWS, FILES):
    h = hero_of(a)
    th = f'<span class="th"><img src="{h}" alt="" loading="lazy"></span>' if h else f'<span class="th ph"><b>{esc(a["cat"])}</b></span>'
    rows += f'<li class="rv"><a href="{fn}">{th}<span class="tx"><time>{esc(a["date"])}</time><span class="badge">{esc(a["cat"])}</span><h3>{esc(a["title"])}</h3><p>{esc(teaser(a))}</p></span><span class="go"><span class="arrow"></span></span></a></li>'
write("neuigkeiten.html", head("Neuigkeiten","news") + pagehead("Neuig&shy;keiten",['<a href="index.html">Start</a>',"Neuigkeiten"],"Aus den Fachbereichen und den Feuerwehren im Landkreis.") + f'<section class="pad"><div class="wrap"><ul class="newslist">{rows}</ul></div></section>' + FOOT)

# Startseite: 3 neueste mit Bild
_f = os.path.join(OUT, "index.html"); _h = open(_f).read()
cards = "".join(f'<a class="rv" href="{fn}"><span class="th"><img src="{hero_of(a)}" alt="" loading="lazy"></span><time>{esc(a["date"])}</time><h3>{esc(a["title"])}</h3></a>' for a, fn in list(zip(NEWS, FILES))[:3])
_h2, _n = re.subn(r'<div class="news">.*?</div>(?=</div></section>)', f'<div class="news">{cards}</div>', _h, count=1, flags=re.S)
assert _n == 1
open(_f, "w").write(_h2)

# Termine mit Kalender
write("termine.html", head("Termine","termine") + pagehead("Termine",['<a href="index.html">Start</a>',"Termine"],"Ausbildung, Versammlungen, Feste und Verbandstermine – aus dem Kalender des KFV.") + '''
<section class="pad"><div class="wrap">
<div class="cal" id="cal"><noscript>Bitte JavaScript aktivieren, um den Kalender zu sehen.</noscript></div>
<p class="note-muster" style="margin-top:28px">Die Termine stammen aus dem öffentlichen Kalender auf kfv-neustadt.de (Stand: Dezember 2026). Einträge mit „Beispiel:“ sind Platzhalter für den Prototyp.</p>
</div></section>
<script src="js/events.js"></script>
''' + FOOT)
print("v6 ok")

# =================== v7: Impressum & Datenschutz ===================
def legal(fn, title, crumb, lead, sections, stand):
    toc = "".join(f'<a href="#s{i}">{t}</a>' for i,(t,_) in enumerate(sections))
    body = "".join(f'<section id="s{i}"><h2>{t}</h2>{b}</section>' for i,(t,b) in enumerate(sections))
    write(fn, head(title, "legal") + pagehead(title, ['<a href="index.html">Start</a>', crumb], lead) + f'''
<div class="wrap art legal">
<aside class="facts toc"><h3>Inhalt</h3><nav>{toc}</nav></aside>
<div class="prose">
<p class="draft"><b>Entwurf.</b> Dieser Text ist für den Prototyp aus den Angaben der bisherigen Webseite zusammengestellt. Vor der Veröffentlichung bitte rechtlich prüfen lassen.</p>
{body}
<p class="note-muster">{stand}</p>
</div></div>
''' + FOOT)

legal("impressum.html", "Impressum", "Impressum", "Angaben zum Betreiber dieser Webseite.", [
 ("Anbieter", "<p><b>Kreisfeuerwehrverband Neustadt a.d.Waldnaab e.V.</b><br>Hauptstraße 7<br>92706 Luhe-Wildenau</p><p>Telefon: <a href='tel:096079223511'>09607 / 9223511</a><br>E-Mail: <a href='mailto:info@kfv-neustadt.de'>info@kfv-neustadt.de</a></p>"),
 ("Vertreten durch", "<p>Verbandsvorsitzender Marco Saller</p>"),
 ("Registereintrag", "<p>Eingetragen im Vereinsregister.<br>Registergericht: Weiden i.d.OPf.<br>Registernummer: VR 509</p>"),
 ("Verantwortlich für den Inhalt", "<p>Marco Saller<br>Hauptstraße 7<br>92706 Luhe-Wildenau</p>"),
 ("Disclaimer – rechtliche Hinweise", "".join(f"<h3>{h}</h3><p>{t}</p>" for h,t in [
  ("§ 1 Warnhinweis zu Inhalten","Die kostenlosen und frei zugänglichen Inhalte dieser Webseite wurden mit größtmöglicher Sorgfalt erstellt. Der Anbieter dieser Webseite übernimmt jedoch keine Gewähr für die Richtigkeit und Aktualität der bereitgestellten kostenlosen und frei zugänglichen journalistischen Ratgeber und Nachrichten. Namentlich gekennzeichnete Beiträge geben die Meinung des jeweiligen Autors und nicht immer die Meinung des Anbieters wieder. Allein durch den Aufruf der kostenlosen und frei zugänglichen Inhalte kommt keinerlei Vertragsverhältnis zwischen dem Nutzer und dem Anbieter zustande, insoweit fehlt es am Rechtsbindungswillen des Anbieters."),
  ("§ 2 Externe Links","Diese Website enthält Verknüpfungen zu Websites Dritter („externe Links“). Diese Websites unterliegen der Haftung der jeweiligen Betreiber. Der Anbieter hat bei der erstmaligen Verknüpfung der externen Links die fremden Inhalte daraufhin überprüft, ob etwaige Rechtsverstöße bestehen. Zu dem Zeitpunkt waren keine Rechtsverstöße ersichtlich. Der Anbieter hat keinerlei Einfluss auf die aktuelle und zukünftige Gestaltung und auf die Inhalte der verknüpften Seiten. Das Setzen von externen Links bedeutet nicht, dass sich der Anbieter die hinter dem Verweis oder Link liegenden Inhalte zu Eigen macht. Eine ständige Kontrolle der externen Links ist für den Anbieter ohne konkrete Hinweise auf Rechtsverstöße nicht zumutbar. Bei Kenntnis von Rechtsverstößen werden jedoch derartige externe Links unverzüglich gelöscht."),
  ("§ 3 Urheber- und Leistungsschutzrechte","Die auf dieser Website veröffentlichten Inhalte unterliegen dem deutschen Urheber- und Leistungsschutzrecht. Jede vom deutschen Urheber- und Leistungsschutzrecht nicht zugelassene Verwertung bedarf der vorherigen schriftlichen Zustimmung des Anbieters oder jeweiligen Rechteinhabers. Dies gilt insbesondere für Vervielfältigung, Bearbeitung, Übersetzung, Einspeicherung, Verarbeitung bzw. Wiedergabe von Inhalten in Datenbanken oder anderen elektronischen Medien und Systemen. Inhalte und Rechte Dritter sind dabei als solche gekennzeichnet. Die unerlaubte Vervielfältigung oder Weitergabe einzelner Inhalte oder kompletter Seiten ist nicht gestattet und strafbar. Lediglich die Herstellung von Kopien und Downloads für den persönlichen, privaten und nicht kommerziellen Gebrauch ist erlaubt. Die Darstellung dieser Website in fremden Frames ist nur mit schriftlicher Erlaubnis zulässig."),
  ("§ 4 Besondere Nutzungsbedingungen","Soweit besondere Bedingungen für einzelne Nutzungen dieser Website von den vorgenannten Paragraphen abweichen, wird an entsprechender Stelle ausdrücklich darauf hingewiesen. In diesem Falle gelten im jeweiligen Einzelfall die besonderen Nutzungsbedingungen."),
 ])),
], "Grundlage: Impressum der bisherigen Webseite kfv-neustadt.de.")

legal("datenschutz.html", "Datenschutz", "Datenschutz", "Wie wir mit deinen Daten umgehen – kurz und verständlich.", [
 ("Verantwortlicher", "<p>Verantwortlich im Sinne von Art. 4 Nr. 7 DS-GVO ist:</p><p><b>Kreisfeuerwehrverband Neustadt a.d.Waldnaab e.V.</b><br>Hauptstraße 7, 92706 Luhe-Wildenau<br>Vertreten durch Verbandsvorsitzenden Marco Saller<br>Telefon: 09607 / 9223511<br>E-Mail: <a href='mailto:info@kfv-neustadt.de'>info@kfv-neustadt.de</a></p>"),
 ("Das Wichtigste in Kürze", "<ul class='plist'><li>Diese Webseite setzt <b>keine Cookies</b> und nutzt <b>kein Tracking</b>, keine Werbung und keine Statistik-Dienste.</li><li>Schriften, Bilder und Kalenderdaten werden von unserem eigenen Server geladen. Es werden keine Inhalte von Drittanbietern nachgeladen.</li><li>Personenbezogene Daten verarbeiten wir nur, wenn du uns schreibst oder dich zu einem Lehrgang anmeldest.</li></ul>"),
 ("Hosting und Server-Logfiles", "<p>Wenn du unsere Webseite besuchst, erhebt der Server die Daten, die dein Browser automatisch übermittelt: IP-Adresse, Datum und Uhrzeit des Zugriffs, aufgerufene Seite, übertragene Datenmenge sowie Browser- und Betriebssysteminformationen.</p><p>Diese Daten dienen der sicheren und stabilen Auslieferung der Webseite. Rechtsgrundlage ist unser berechtigtes Interesse nach Art. 6 Abs. 1 S. 1 lit. f DS-GVO. Wir speichern sie aus Sicherheitsgründen für 90 Tage. Danach werden sie automatisch gelöscht, es sei denn, ihre Aufbewahrung ist zu Beweiszwecken erforderlich.</p><p><i>Hinweis für den Betrieb: Hier ist der Hosting-Anbieter mit Auftragsverarbeitungsvertrag einzutragen.</i></p>"),
 ("Kontakt- und Anmeldeformulare", "<p>Wenn du uns über ein Formular schreibst, verarbeiten wir die Angaben, die du eingibst: je nach Formular Name, E-Mail-Adresse, Telefonnummer, deine Nachricht, bei der Lehrgangsanmeldung außerdem Geburtsdatum, Feuerwehr und gewünschter Lehrgang.</p><p>Zweck ist die Beantwortung deiner Anfrage bzw. die Organisation des Lehrgangs. Rechtsgrundlage ist Art. 6 Abs. 1 S. 1 lit. b DS-GVO (Anbahnung/Durchführung) sowie lit. f (berechtigtes Interesse an der Bearbeitung von Anfragen). Wir löschen die Daten, sobald sie für den Zweck nicht mehr erforderlich sind und keine gesetzlichen Aufbewahrungspflichten entgegenstehen.</p><p>Eine Weitergabe an Dritte erfolgt nur, wenn es zur Durchführung nötig ist, zum Beispiel an die Feuerwehrschulen bei einer Lehrgangsanmeldung.</p>"),
 ("Cookies", "<p>Diese Webseite verwendet keine Cookies und keine vergleichbaren Speichertechniken zur Nachverfolgung.</p>"),
 ("Externe Links", "<p>Wir verlinken auf Webseiten Dritter, zum Beispiel auf die Feuerwehr-Lernbar. Beim Anklicken gelten die Datenschutzhinweise der jeweiligen Betreiber.</p>"),
 ("Weitergabe und Drittstaaten", "<p>Ohne deine Einwilligung geben wir Daten grundsätzlich nicht an Dritte weiter. Eine Übermittlung in Drittstaaten findet nicht statt. Eine automatisierte Entscheidungsfindung oder ein Profiling setzen wir nicht ein.</p>"),
 ("Deine Rechte", "<p>Du hast nach der DS-GVO folgende Rechte:</p><ul class='plist'><li>Auskunft über deine gespeicherten Daten (Art. 15)</li><li>Berichtigung unrichtiger Daten (Art. 16)</li><li>Löschung (Art. 17)</li><li>Einschränkung der Verarbeitung (Art. 18)</li><li>Datenübertragbarkeit (Art. 20)</li><li>Widerspruch gegen Verarbeitungen auf Grundlage berechtigter Interessen (Art. 21)</li><li>Widerruf einer erteilten Einwilligung mit Wirkung für die Zukunft (Art. 7 Abs. 3)</li></ul><p>Wende dich dafür an die oben genannte Adresse. Außerdem kannst du dich bei einer Datenschutz-Aufsichtsbehörde beschweren, zum Beispiel beim Bayerischen Landesamt für Datenschutzaufsicht, Promenade 18, 91522 Ansbach.</p>"),
 ("Datensicherheit", "<p>Wir treffen angemessene technische und organisatorische Maßnahmen, um deine Daten zu schützen. Die Übertragung zwischen deinem Browser und unserer Webseite erfolgt verschlüsselt (HTTPS).</p>"),
], "Stand: Dezember 2026 · Entwurf für den Prototyp. Die Datenschutzerklärung der bisherigen Seite (Stand 24.07.2022) enthielt Abschnitte zu Google AdSense, AdWords, reCAPTCHA und Maps, die in dieser Fassung entfallen, weil diese Dienste nicht eingesetzt werden.")
print("v7 ok")
