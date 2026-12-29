"""Foto-Serie (seit KW 1/2027): Werbebilder mit Vollbild-Foto statt Farbflaeche.
Ein Layout fuer beide Formate: Story 1080x1920, Feed 1080x1350 = Ausschnitt ab y=285.
Alternative zu foto_build.py, genutzt fuer c23-auftreten.
Aufruf: python3 foto_vollbild_build.py <foto-ordner> <ausgabe-ordner> <fontsource-ordner>
Braucht Playwright. Fotos heissen <slug>.jpg im Format 9:16; Motiv zwischen 45 und 77 % der Hoehe."""
import base64, io, os, sys
from PIL import Image
from playwright.sync_api import sync_playwright

Y, K, E, GOLD = '#F2C230', '#121212', '#F4EFE3', '#C9A227'
OK = '<span style="display:inline-flex;width:30px;height:30px;border-radius:50%;background:#F2C230;align-items:center;justify-content:center;margin-right:14px"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#121212" stroke-width="4"><path d="M4 12l6 6L20 6"/></svg></span>'
NO = '<span style="display:inline-flex;width:30px;height:30px;border-radius:50%;background:#D5CDBC;align-items:center;justify-content:center;margin-right:14px"><i style="width:13px;height:4px;background:#4A4740"></i></span>'
def row(ic, t, c=K): return f'<div style="display:flex;align-items:center;color:{c}">{ic}{t}</div>'
K07 = ('<div style="display:grid;grid-template-columns:1.12fr 1fr;gap:15px 24px;font-size:27px;font-weight:700;margin-top:10px">'
       + row(OK, 'Rollstuhl im Kofferraum') + row(NO, 'Liegendtransport', '#5A564D')
       + row(OK, 'Begleitung bis in die Praxis') + row(NO, 'Treppenhilfe, Tragestuhl', '#5A564D')
       + row(OK, 'Serienfahrten, feste Uhrzeit') + '</div>')

# slug: Stil (taxi/chauffeur), dunkler Text?, Label, Ueberschrift, h1-Groesse, Unterzeile, Kleingedrucktes, Verlauf oben
M = {
 'c20-t-modell-gepaeck': dict(b='c', l='MERCEDES E-KLASSE T-MODELL', h='Mehr Gepäck.<br>Gleiche Klasse', s=106,
    t=f'<b style="color:{GOLD}">4</b> Personen &nbsp;·&nbsp; <b style="color:{GOLD}">4</b> Koffer &nbsp;·&nbsp; <b style="color:{GOLD}">2</b> Handgepäck', f='Für bis zu 7 Fahrgäste: Mercedes V-Klasse.', dy=-70, tief=1),
 'gut-zu-wissen-tuebingen': dict(b='t', hell=1, l='GUT ZU WISSEN · TAXI TÜBINGEN', h='Karte? Ja.<br>Kindersitz? Ja.', s=116,
    t='Mit Karte zahlen Sie auch auf der Kurzstrecke. Den Kindersitz bringen wir auf Wunsch mit, gegen Aufpreis.', f='Ohne Taxischild? Als Mietwagen auf Vorbestellung, Preis vorab vereinbart.', bar=K),
 'k07-ehrlich-was-wir-koennen': dict(b='t', hell=1, l='KRANKENFAHRTEN · KLARTEXT', h='Was wir können.<br>Und was nicht.', s=100, t=K07, f='Für Liegendtransporte: Krankentransportwagen.'),
 'privatjet-gat': dict(b='t', l='GENERAL AVIATION TERMINAL · STUTTGART', h=f'Privatjet?<br><span style="color:{Y}">Wir fahren bis<br>vors GAT.</span>', s=104,
    t='Gleicher Festpreis wie zum Terminal am Flughafen Stuttgart.', f='Als Mietwagen ohne Taxischild, auf Vorbestellung. Endpreise inkl. MwSt.', dy=34),
 't08-erstes-ferntaxi-15': dict(b='t', l='FERNTAXI · NEUKUNDEN', h=f'Ihr erstes Ferntaxi:<br><span style="color:{Y};font-size:290px;letter-spacing:-14px;line-height:.95">−15 %</span>', s=80,
    t='Einmal registrieren, online buchen. Der Nachlass steht automatisch in Ihrem Kundenkonto.', f='Gilt für die erste online gebuchte Fahrt nach Registrierung, nicht im Tarifgebiet Tübingen.'),
 'c19-kein-schild': dict(b='c', l='AUF VORBESTELLUNG', h='Kein Schild<br>auf dem Dach', s=120, dy=50,
    t='Mietwagen mit Fahrer. Den Preis vereinbaren wir vorab.', f='Auch für Fahrten innerhalb Tübingens. Mercedes E- und V-Klasse.'),
 'e02-hochzeit': dict(b='t', hell=1, l='HOCHZEITS-SHUTTLE', h='Sie sagen Ja.<br>Wir fahren.', s=132,
    t='Vom Hotel zur Trauung, weiter zur Feier und am Ende zurück.', f='Event-Shuttle auf Vorbestellung. Preis wird vorab vereinbart.', schatten=1, dy=72),
 'c22-landen-melden-einsteigen': dict(b='c', l='ABHOLUNG FLUGHAFEN STUTTGART', h='Landen. Melden.<br>Einsteigen', s=112,
    t='Kurz melden, Ihr Fahrer fährt vor. Kostenlos.', f='Auf Wunsch mit Namensschild in der Ankunftshalle, gegen Aufpreis.', top=.9),
}

# Portraet von Yasin (Text unten). Foto liegt lokal, daher nur gerendert, wenn die Datei vorhanden ist.
M['c23-auftreten'] = dict(b='c', unten=1, l='AUFTRETEN', h='Der Anzug sitzt.<br>Der Wagen steht bereit', s=78, dy=190, top=.5,
    t='Yasin Akbulut, Inhaber, zweite Generation.', f='Exklusiver Chauffeurservice mit Mercedes E- und V-Klasse, auf Vorbestellung.')

def html(m, foto, fonts):
    c, hell = m['b'] == 'c', m.get('hell')
    fam, ink = ('Roboto' if c else 'Archivo'), (K if hell else '#FFFFFF')
    acc = GOLD if c else ('#3A372F' if hell else Y)
    r, g = ('244,239,227' if hell else '5,6,10'), m.get('top', 0 if hell else .55)
    shade = f'linear-gradient(180deg,rgba({r},{g}) 0,rgba({r},{g}) 34%,rgba({r},0) 50%)' if g else 'none'
    kurz = m.get('tief'); low = ('linear-gradient(0deg,rgba(5,6,10,.9) 0,rgba(5,6,10,.7) 24%,rgba(5,6,10,0) 30%)' if kurz else 'linear-gradient(0deg,rgba(5,6,10,.88) 0,rgba(5,6,10,.8) 24%,rgba(5,6,10,0) 38%)') if (not hell or m.get('schatten')) else 'none'
    if m.get('unten'): shade, low = 'linear-gradient(180deg,#050609 0,#050609 268px,rgba(5,6,9,.35) 330px,rgba(5,6,9,.35) 440px,rgba(5,6,9,0) 560px)', 'linear-gradient(0deg,#050609 0,#050609 26%,rgba(5,6,9,.82) 40%,rgba(5,6,9,0) 58%)'
    fink = '#D9D6CE' if (not hell or m.get('schatten')) else '#3A372F'
    if c:
        head = (f'<div style="display:flex;align-items:center;gap:16px"><div style="width:54px;height:54px;border-radius:4px;background:linear-gradient(135deg,#D4AC2E,#A88520);position:relative"><span style="position:absolute;left:9px;top:4px;font-weight:900;font-size:39px;color:#0B0B0B;line-height:1">A</span><span style="position:absolute;left:36px;top:32px;width:9px;height:9px;border-radius:50%;background:#fff"></span></div>'
                f'<b style="font-weight:900;font-size:36px">AKBULUT<span style="color:{GOLD}">.</span></b></div><span style="font-weight:500;font-size:19px;letter-spacing:6px;color:{GOLD}">CHAUFFEURSERVICE</span>')
        foot = (f'<div style="height:2px;background:linear-gradient(90deg,{GOLD},rgba(201,162,39,.15));margin:20px 0 24px"></div><div style="display:flex;justify-content:space-between;align-items:center"><span style="font-weight:500;font-size:19px;letter-spacing:3px;color:#C5C8CE">TÜBINGEN · REUTLINGEN · STUTTGART</span>'
                f'<span style="background:{GOLD};color:#0B0B0B;font-weight:700;font-size:27px;border-radius:999px;padding:14px 28px">taxi-akbulut.de</span></div>')
        k = f'position:absolute;width:80px;height:80px;border:0 solid {GOLD};'
        br = f'<div style="{k}left:40px;top:325px;border-width:4px 0 0 4px"></div><div style="{k}right:40px;bottom:325px;border-width:0 4px 4px 0"></div>'
    else:
        bar = m.get('bar', Y); bt = '#FFFFFF' if bar == K else K
        head = (f'<div style="display:flex;align-items:center;gap:16px"><span style="background:{K if hell else Y};color:{Y if hell else K};font-weight:900;font-size:21px;letter-spacing:1px;padding:11px 14px;border-radius:7px">TAXI</span><b style="font-weight:900;font-size:38px;letter-spacing:.5px">AKBULUT</b></div>'
                f'<span style="font-weight:500;font-size:25px">Tübingen · seit 1986</span>')
        foot = f'<div style="margin-top:18px;background:{bar};color:{bt};border-radius:20px;display:flex;justify-content:space-between;align-items:center;padding:0 36px;height:92px;font-size:37px"><b style="font-weight:900">Online buchen</b><b style="font-weight:700">taxi-akbulut.de</b></div>'
        br = ''
    dot = f'<span style="color:{GOLD}">.</span>' if c else ''
    face = ''.join(f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f'{fonts}/{fam.lower()}/files/{fam.lower()}-latin-{w}-normal.woff2','rb').read()).decode()})}}" for w in (500, 700, 900))
    im, dy = Image.open(foto).convert('RGB').resize((1080, 1920), Image.LANCZOS), m.get('dy', 0)
    if dy:  # Motiv verschieben, freien Rand mit der Randzeile des Fotos fuellen
        neu = Image.new('RGB', im.size); neu.paste(im, (0, dy)); h = abs(dy)
        neu.paste(im.crop((0, 0, 1080, 3) if dy > 0 else (0, 1917, 1080, 1920)).resize((1080, h)), (0, 0 if dy > 0 else 1920 - h)); im = neu
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=95)
    img = base64.b64encode(buf.getvalue()).decode()
    px = 92 if c else 72
    return f'''<!doctype html><meta charset="utf-8"><style>{face}*{{box-sizing:border-box}}body{{margin:0}}</style>
<div style="position:relative;width:1080px;height:1920px;overflow:hidden;font-family:{fam};color:{ink};background:url(data:image/jpeg;base64,{img}) 0 0/1080px 1920px no-repeat">
<div style="position:absolute;inset:0;background:{shade}"></div><div style="position:absolute;inset:0;background:{low}"></div>{br}
<div style="position:absolute;right:16px;top:930px;writing-mode:vertical-rl;font-weight:500;font-size:18px;letter-spacing:1px;{'color:#fff;' if m.get('schatten') else ''}{'' if hell and not m.get('schatten') else 'text-shadow:0 0 5px #000,0 0 3px #000;'}">Mit KI inszeniert</div>
<div id="kopf" style="position:absolute;left:{px}px;right:{px}px;top:{377 if c else 349}px">
<div style="display:flex;justify-content:space-between;align-items:center">{head}</div>
<div style="font-weight:700;font-size:23px;letter-spacing:{5 if c else 2.5}px;color:{acc};margin-top:{620 if m.get('unten') else 40 if c else 50}px">{m['l']}</div>
<h1 style="margin:14px 0 0;font-weight:900;font-size:{m['s']}px;line-height:1;letter-spacing:-3px">{m['h']}{dot}</h1>
<div style="font-weight:500;font-size:33px;line-height:1.35;margin-top:20px;max-width:900px">{m['t']}</div></div>
<div style="position:absolute;left:{px}px;right:{px}px;bottom:{375 if c else 345}px"><div style="font-weight:500;font-size:22px;color:{fink}">{m['f']}</div>{foot}</div></div>'''

if __name__ == '__main__':
    src, out, fonts = sys.argv[1:4]
    for d in ('images', 'stories'): os.makedirs(f'{out}/{d}', exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=os.environ.get('CHROME') or None); pg = br.new_page(viewport={'width': 1080, 'height': 1920})
        for slug, m in M.items():
            if not os.path.exists(f'{src}/{slug}.jpg'): print('kein Foto:', slug); continue
            pg.set_content(html(m, f'{src}/{slug}.jpg', fonts)); pg.evaluate('document.fonts.ready')
            fam = 'Roboto' if m['b'] == 'c' else 'Archivo'
            assert pg.evaluate(f"document.fonts.check('900 40px {fam}')"), 'Schrift fehlt'
            print(slug, 'Textblock endet bei', round(pg.evaluate("document.getElementById('kopf').getBoundingClientRect().bottom")) - 285)
            pg.screenshot(path=f'{out}/stories/{slug}.jpg', type='jpeg', quality=90)
            pg.screenshot(path=f'{out}/images/{slug}.jpg', type='jpeg', quality=92, clip=dict(x=0, y=285, width=1080, height=1350))
        br.close()
