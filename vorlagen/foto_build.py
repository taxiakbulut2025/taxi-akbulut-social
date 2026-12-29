"""Foto-Stil (seit 29.12.2026): Fotomotiv + gesetzter Text -> Feed (1080x1350) und Story (1080x1920).

Aufruf: python3 vorlagen/foto_build.py [slug ...]     (ohne Angabe: alle Motive in M)
Voraussetzung: (cd generator && npm install), Python-Paket playwright.
Hintergruende liegen als 9:16-JPEG in vorlagen/foto/. Text steht NIE im KI-Bild, sondern hier.
"""
import base64, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright

D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(D)
FS = os.path.join(R, 'generator/node_modules/@fontsource')
Y, K, E = '#F2C230', '#121212', '#F4EFE3'      # Taxi: Gelb, Schwarz, Elfenbein
G = '#C9A227'                                  # Chauffeur: Gold

def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
def font(fam, w): return (f"@font-face{{font-family:'{fam.title()}';font-weight:{w};src:url(data:font/woff2;base64,"
                          f"{b64(f'{FS}/{fam}/files/{fam}-latin-{w}-normal.woff2')}) format('woff2')}}")

# bg: Datei, dy: Beginn des Feed-Ausschnitts im 1920er-Bild. Statt dy: zoom (<1) + oben=(Feed, Story) fuer
# Motive auf einfarbigem Grund (Raender laufen weich aus). thema: dunkel | hell | gelb | chauffeur
# h: Ueberschrift, *...* = hervorgehoben. sub/klein stehen unten, liste optional statt sub.
M = {
 '2026-12-30-f06-60-minuten': dict(bg='01', dy=330, thema='dunkel', label='Abholung Flughafen Stuttgart',
    h='Gepäckband hängt?|*Wir warten.*', s=104, sub='60 Minuten Wartezeit sind im Festpreis enthalten.<br>Ihren Flug verfolgen wir live.'),
 '2027-01-03-c20-t-modell-gepaeck': dict(bg='02', dy=370, thema='chauffeur', label='Mercedes E-Klasse T-Modell',
    h='Mehr Gepäck.|Gleiche Klasse*.*', s=108, sub='4 Personen, 4 Koffer, 2 Handgepäckstücke.'),
 '2027-01-04-gut-zu-wissen-tuebingen': dict(bg='03', dy=400, thema='dunkel', label='Ihr Taxi in Tübingen',
    h='Gut zu *wissen.*', s=124, liste=['Kartenzahlung, auch auf der Kurzstrecke', 'Kindersitz auf Wunsch, gegen Aufpreis', 'Ohne Taxischild: als Mietwagen auf Vorbestellung']),
 '2027-01-05-k07-ehrlich-was-wir-koennen': dict(bg='04', dy=270, thema='hell', label='Krankenfahrten Tübingen',
    h='An Ihrer Seite.|*Bis in die Praxis.*', s=108, sub='Ihr faltbarer Rollstuhl fährt im Kofferraum mit.',
    klein='Für Fahrten im Sitzen. Kein Liegendtransport, keine Treppenhilfe.'),
 '2027-01-06-privatjet-gat': dict(bg='05', dy=295, thema='dunkel', label='General Aviation Terminal Stuttgart',
    h='Privatjet?|*Wir fahren bis vors GAT.*', s=88, sub='Gleicher Festpreis wie zum Terminal am Flughafen Stuttgart.',
    klein='GAT-Transfers fahren wir als Mietwagen auf Vorbestellung. Endpreise inkl. MwSt.'),
 '2027-01-07-t08-erstes-ferntaxi-15': dict(bg='06', dy=250, thema='dunkel', label='Ferntaxi für Neukunden',
    h='Ihr erstes Ferntaxi:|*15 % Nachlass.*', s=100, sub='Auf taxi-akbulut.de registrieren. Der Nachlass steht automatisch in Ihrem Kundenkonto.',
    klein='Gilt für die erste online gebuchte Fahrt nach Registrierung, nicht im Tarifgebiet Tübingen.'),
 '2027-01-07-c19-kein-schild': dict(bg='07', zoom=.74, oben=(-50, 220), thema='chauffeur', label='Auf Vorbestellung',
    h='Kein Schild|auf dem Dach*.*', s=112, sub='Wir fahren auch als Mietwagen. Den Preis vereinbaren wir vorab mit Ihnen.'),
 '2027-01-08-e02-hochzeit': dict(bg='08', dy=390, thema='hell', label='Hochzeits-Shuttle',
    h='Sie sagen Ja.|*Wir fahren.*', s=106, sub='Shuttle für Ihre Hochzeitsgäste.',
    klein='Event-Shuttle auf Vorbestellung. Preis wird vorab vereinbart.', unten='dunkel'),
 '2027-01-10-c22-landen-melden-einsteigen': dict(bg='09', dy=440, thema='chauffeur', label='Abholung Flughafen Stuttgart',
    h='Landen. Melden.|Einsteigen*.*', s=108, sub='Ihr Fahrer fährt am Abholpunkt vor. Kostenlos, und Sie sparen Parkgebühren.',
    klein='Auf Wunsch mit Namensschild in der Ankunftshalle, gegen Aufpreis.'),
 '2027-01-11-puenktlichkeitsgarantie-tuebingen': dict(bg='10', dy=370, thema='gelb', label='Pünktlichkeitsgarantie',
    h='Pünktlich.|*Sonst Gutschrift.*', s=116, sub='Kommen wir zu spät, erhalten Sie eine Gutschrift.', klein='Bedingungen auf taxi-akbulut.de'),
 '2027-01-12-s3-krankenfahrt-bg': dict(bg='11', dy=232, thema='hell', label='Krankenfahrt nach Arbeitsunfall',
    h='Sie schonen sich.|*Wir rechnen ab.*', s=106, sub='Direkt mit Berufsgenossenschaft oder Unfallkasse.', unten='hellkarte'),
 '2027-01-13-f07-urlaub-zu-siebt': dict(bg='12', dy=440, thema='gelb', label='Familienurlaub',
    h='Urlaub zu siebt?|*Ein Auto.*', s=104, sub='7 Personen, 7 Koffer. Mit der Mercedes V-Klasse von Tübingen zum Flughafen Stuttgart für <b>95 €</b>.',
    klein='Festpreis, Endpreis inkl. MwSt. Stand: Oktober 2026.'),
 '2027-01-14-t10-erfahrung': dict(bg='13', dy=280, thema='dunkel', label='Ferntaxi ab Tübingen',
    h='Lange Strecke?|*Fahren Sie mit Erfahrung.*', s=84, sub='Familienbetrieb seit 1986. Über 700 Bewertungen, Gesamtnote 4,9 von 5 auf ProvenExpert.',
    klein='Gesamtnote aller Bewertungen auf ProvenExpert. Stand: Oktober 2026.'),
 '2027-01-14-c21-events-gemeinsam': dict(bg='14', dy=375, thema='chauffeur', label='Event-Shuttle',
    h='Großer Anlass?|Wir fahren gemeinsam*.*', s=88, sub='Mit befreundeten Fahrservices aus der Region. Bis 7 Gäste pro V-Klasse und Fahrt.',
    klein='Auf Vorbestellung. Preis wird vorab vereinbart.'),
 '2027-01-15-m05-was-wir-fahren': dict(bg='15', zoom=.72, oben=(-105, 190), thema='hell', label='Für Praxen, Labore, Kliniken',
    h='Was wir|*für Sie fahren.*', s=120, sub='Blutproben, Laborproben und Medikamente, gekühlt transportiert.', klein='Medizinischer Kurierdienst. Konditionen auf Anfrage.'),
}

import motive_2027 as m27
TH = {'d': 'dunkel', 'h': 'hell', 'g': 'gelb', 'c': 'chauffeur', 's': 'hell'}
for w in m27.W:
    k, slug, lay, th, lab, h, sub, klein = w[:8]
    datei = f"2027-{k[:2]}-{k[2:4]}-{'ch-' if k.endswith('c') else ''}{slug}"
    m = dict(bg='2027/' + k, thema=TH[th], label=lab, h=h, s=112, sub=sub, klein=klein)
    if th == 's': m['unten'] = 'dunkel'; m['himmel'] = True
    if lay == 'S' or k in m27.KARTE: m['karte'] = m27.KARTE.get(k, 540)
    else: m['dy'] = m27.X.get(k, 440)
    M[datei] = m

def teile(m, ch, dark, hi):
    zeilen = []
    for l in m['h'].split('|'):
        p = l.split('*'); zeilen.append(''.join(hi(x) if i % 2 else x for i, x in enumerate(p)))
    return ''.join(f'<div style="white-space:nowrap;position:relative;z-index:{9 - i}">{l}</div>' for i, l in enumerate(zeilen))

def logo_html(ch, dark):
    if ch:
        return (f'<div style="display:flex;align-items:center;gap:16px"><div style="width:50px;height:50px;border-radius:4px;background:linear-gradient(135deg,#D4AC2E,#A88520);position:relative">'
                f'<span style="position:absolute;left:8px;top:4px;font-weight:900;font-size:36px;color:#0B0B0B;line-height:1">A</span><span style="position:absolute;left:33px;top:30px;width:8px;height:8px;border-radius:50%;background:#fff"></span></div>'
                f'<div style="font-weight:900;font-size:36px">AKBULUT<span style="color:{G}">.</span></div></div>', 'Chauffeurservice')
    b, t = (K, Y) if not dark else (Y, K)
    return (f'<div style="display:flex;align-items:center;gap:16px"><div style="width:72px;height:44px;border-radius:6px;background:{b};color:{t};display:flex;align-items:center;justify-content:center;font-weight:900;font-size:19px;letter-spacing:1px">TAXI</div>'
            f'<div style="font-weight:900;font-size:36px;letter-spacing:.5px">AKBULUT</div></div>', 'Tübingen, seit 1986')

def karte(m, story):
    """Layout Karte: Foto oben, Textfeld darunter."""
    from PIL import Image
    H = 1920 if story else 1350
    ch = m['thema'] == 'chauffeur'; hell = m['thema'] == 'hell'
    pf = os.path.join(D, 'foto', m['bg'] + '.jpg'); im = Image.open(pf).convert('L'); hoch = im.height
    # Hoehe des Fotofelds: Feed ca. 900, Story 1080
    fh = 1575 - 190 - m.get('_ps', 480) if story else 1350 - m.get('_ph', 450); ob = 190 if story else 0
    y0 = min(max(m['karte'] - fh / 2, 0), hoch - fh)
    if hoch < fh: y0 = 0
    bg, ink = ('#000', '#fff') if ch else (E, K) if hell else (K, '#fff')
    hi = (lambda t: f'<span style="color:{G}">{t}</span>') if ch else (lambda t: f'<span style="background:{Y};color:{K};padding:0 16px 7px;margin-left:-3px">{t}</span>') if hell else (lambda t: f'<span style="color:{Y}">{t}</span>')
    logo, rechts = logo_html(ch, True)
    akz = G if ch else ('#5a5038' if hell else Y)
    fb, ft = (G, '#0B0B0B') if ch else (Y, K)
    klein = f'<div style="font-weight:500;font-size:22px;line-height:1.3;margin-top:8px;opacity:.82">{m["klein"]}</div>' if m.get('klein') else ''
    fuss = (f'<div style="display:flex;justify-content:space-between;align-items:center;background:{fb};color:{ft};font-weight:900;font-size:{36 if story else 34}px;'
            + ('border-radius:16px;padding:24px 34px;margin-top:26px">' if story else 'margin:24px -80px 0;padding:25px 80px 27px">') + '<span>Online buchen</span><span>taxi-akbulut.de</span></div>')
    fam = 'Roboto' if ch else 'Archivo'
    return f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><style>{"".join(font(fam.lower(), x) for x in (500, 700, 900))}
body{{margin:0;-webkit-font-smoothing:antialiased}}*{{box-sizing:border-box}}</style></head><body>
<div id="r" style="position:relative;width:1080px;height:{H}px;overflow:hidden;background:{bg};font-family:'{fam}';color:{ink}">
<div style="position:absolute;left:0;top:{ob}px;width:1080px;height:{fh}px;overflow:hidden"><img src="data:image/jpeg;base64,{b64(pf)}" style="position:absolute;left:0;top:{-y0}px;width:1080px">
<div style="position:absolute;left:0;top:{40 if story else 48}px;padding:16px 30px 16px 80px;background:{'#000' if ch else K};color:#fff;border-radius:0 14px 14px 0">{logo}</div></div>
<div id="u" style="position:absolute;left:0;right:0;top:{ob + fh}px;padding:26px 80px 0"><div style="display:flex;justify-content:space-between;font-weight:700;font-size:26px;color:{akz}"><span>{m['label']}</span><span style="color:{ink};font-size:23px;font-weight:500">{rechts}</span></div>
<div id="h" style="display:inline-block;margin-top:6px;font-weight:900;font-size:86px;line-height:1.1;letter-spacing:-.025em">{teile(m, ch, not hell, hi)}</div>
<div style="font-weight:{500 if ch else 700};font-size:33px;line-height:1.28;margin-top:14px;text-wrap:balance">{m['sub']}</div>{klein}{fuss}</div>
</div></body></html>'''

def html(m, story):
    if 'karte' in m: return karte(m, story)
    H = 1920 if story else 1350
    ch = m['thema'] == 'chauffeur'
    dark = m['thema'] in ('dunkel', 'chauffeur')
    fam = 'Roboto' if ch else 'Archivo'
    ink = '#fff' if dark else K
    unten = m.get('unten') or ('dunkel' if dark else m['thema'])
    uink = '#fff' if unten == 'dunkel' else K
    pad = 80
    z = m.get('zoom', 1); w = 1080 * z; top = m['oben'][story] if 'oben' in m else -(m['dy'] - (228 if story else 0))
    maske = ('-webkit-mask-image:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent),linear-gradient(180deg,transparent,#000 14%,#000 86%,transparent);-webkit-mask-composite:source-in;mask-composite:intersect' if z < 1 else '')
    himmel = m.get('himmel')
    base = {'chauffeur': '#000', 'dunkel': '#05070b', 'gelb': Y, 'hell': E}[m['thema']]
    # Verlaeufe: nur so stark wie fuer die Lesbarkeit noetig
    oben = {'chauffeur': 'rgba(0,0,0,.82),rgba(0,0,0,.55) 55%,rgba(0,0,0,0)', 'dunkel': 'rgba(4,8,14,.78),rgba(4,8,14,.46) 58%,rgba(4,8,14,0)',
            'gelb': 'rgba(242,194,48,.55),rgba(242,194,48,0)', 'hell': 'rgba(247,242,231,.86),rgba(247,242,231,.62) 60%,rgba(247,242,231,0)'}[m['thema']]
    if himmel: oben = 'rgba(255,255,255,.62),rgba(255,255,255,.4) 60%,rgba(255,255,255,0)'
    ugrad = {'dunkel': 'rgba(4,6,10,0),rgba(4,6,10,.80) 46%,rgba(4,6,10,.94)', 'hell': 'rgba(244,239,227,0),rgba(244,239,227,.92) 42%,#F4EFE3',
             'gelb': 'rgba(242,194,48,0),rgba(242,194,48,.55) 45%,rgba(242,194,48,.75)', 'hellkarte': 'rgba(244,239,227,0),rgba(244,239,227,.92) 42%,#F4EFE3'}[unten]
    if ch:
        hi = lambda t: f'<span style="color:{G}">{t}</span>'
    elif dark:
        hi = lambda t: f'<span style="color:{Y}">{t}</span>'
    elif m['thema'] == 'gelb':
        hi = lambda t: f'<span style="background:{K};color:{Y};padding:0 18px 8px;margin-left:-4px;-webkit-box-decoration-break:clone">{t}</span>'
    else:
        hi = lambda t: f'<span style="background:{Y};color:{K};padding:0 18px 8px;margin-left:-4px;-webkit-box-decoration-break:clone">{t}</span>'
    lines = []
    for l in m['h'].split('|'):
        p = l.split('*'); lines.append(''.join(hi(x) if i % 2 else x for i, x in enumerate(p)))
    h1 = ''.join(f'<div style="white-space:nowrap;position:relative;z-index:{9 - i}">{l}</div>' for i, l in enumerate(lines))
    if ch:
        logo = (f'<div style="display:flex;align-items:center;gap:16px"><div style="width:50px;height:50px;border-radius:4px;background:linear-gradient(135deg,#D4AC2E,#A88520);position:relative">'
                f'<span style="position:absolute;left:8px;top:4px;font-weight:900;font-size:36px;color:#0B0B0B;line-height:1">A</span><span style="position:absolute;left:33px;top:30px;width:8px;height:8px;border-radius:50%;background:#fff"></span></div>'
                f'<div style="font-weight:900;font-size:36px">AKBULUT<span style="color:{G}">.</span></div></div>')
        right = f'<div style="font-weight:500;font-size:22px;letter-spacing:.5px;color:#E5E1D6">Chauffeurservice</div>'
    else:
        b, t = (K, Y) if not dark else (Y, K)
        logo = (f'<div style="display:flex;align-items:center;gap:16px"><div style="width:72px;height:44px;border-radius:6px;background:{b};color:{t};display:flex;align-items:center;justify-content:center;font-weight:900;font-size:19px;letter-spacing:1px">TAXI</div>'
                f'<div style="font-weight:900;font-size:36px;letter-spacing:.5px">AKBULUT</div></div>')
        right = '<div style="font-weight:700;font-size:24px">Tübingen, seit 1986</div>'
    akz = G if ch else (Y if dark else K)
    if m.get('liste'):
        info = ''.join(f'<div style="display:flex;align-items:center;gap:18px;font-weight:700;font-size:35px;line-height:1.25;padding:9px 0"><svg width="34" height="34" viewBox="0 0 34 34" style="flex:none"><circle cx="17" cy="17" r="17" fill="{Y}"/><path d="M10 17.5l5 5 9.5-10.5" fill="none" stroke="{K}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>{x}</div>' for x in m['liste'])
    else:
        info = f'<div style="font-weight:{500 if ch else 700};font-size:38px;line-height:1.3;text-wrap:balance">{m["sub"]}</div>'
    klein = f'<div style="font-weight:500;font-size:23px;line-height:1.35;margin-top:14px;opacity:.86">{m["klein"]}</div>' if m.get('klein') else ''
    # Fussleiste: Feed als volle Leiste, Story als Pille im sicheren Bereich
    fb, ft = ((G, '#0B0B0B') if ch else (Y, K) if (dark or m['thema'] == 'hell') else (K, Y))
    fuss = (f'<div style="display:flex;justify-content:space-between;align-items:center;background:{fb};color:{ft};font-weight:900;font-size:36px;'
            + ('border-radius:16px;padding:26px 36px;margin-top:30px">' if story else f'margin:30px -{pad}px 0;padding:32px {pad}px 34px">')
            + '<span>Online buchen</span><span>taxi-akbulut.de</span></div>')
    kopf_top, unten_bottom = (230, 350) if story else (62, 0)
    return f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><style>{"".join(font(fam.lower(), x) for x in (500, 700, 900))}
body{{margin:0;-webkit-font-smoothing:antialiased}}*{{box-sizing:border-box}}</style></head><body>
<div id="r" style="position:relative;width:1080px;height:{H}px;overflow:hidden;background:{base};font-family:'{fam}';color:{ink}">
<img src="data:image/jpeg;base64,{b64(os.path.join(D, 'foto', m['bg'] + '.jpg'))}" style="position:absolute;left:{(1080 - w) / 2}px;top:{top}px;width:{w}px;{maske}">
<div style="position:absolute;left:0;top:0;width:1080px;height:{kopf_top + 560}px;background:linear-gradient(180deg,{oben})"></div>
<div style="position:absolute;left:0;right:0;top:{kopf_top}px;padding:0 {pad}px">
<div style="display:flex;justify-content:space-between;align-items:center">{logo}{right}</div>
<div style="margin-top:56px;font-weight:700;font-size:30px;color:{akz}">{m['label']}</div>
<div id="h" style="display:inline-block;margin-top:14px;font-weight:900;font-size:{m['s']}px;line-height:1.08;letter-spacing:-.025em">{h1}</div></div>
<div id="u" style="position:absolute;left:0;right:0;bottom:{unten_bottom}px;padding:110px {pad}px 0;color:{uink};background:linear-gradient(180deg,{ugrad})">{info}{klein}{fuss}</div>
{f'<div style="position:absolute;left:0;right:0;bottom:0;height:{unten_bottom}px;background:{dict(dunkel="#05070b",hell=E,gelb=Y,hellkarte=E)[unten]}"></div>' if story else ''}
</div></body></html>'''

def main():
    want = sys.argv[1:] or list(M)
    with sync_playwright() as p:
        br = p.chromium.launch(); 
        for slug in want:
            for story in (False, True):
                H = 1920 if story else 1350
                pg = br.new_page(viewport={'width': 1080, 'height': H})
                pg.set_content(html(M[slug], story)); pg.evaluate('document.fonts.ready')
                # Überschrift bei Bedarf verkleinern, bis sie in den Satzspiegel passt
                pg.evaluate("()=>{const h=document.getElementById('h');let s=parseFloat(getComputedStyle(h).fontSize);while(h.offsetWidth>924&&s>50){s-=1;h.style.fontSize=s+'px'}}")
                if 'karte' in M[slug]:  # Fotofeld so hoch, dass das Textfeld genau passt
                    ph = pg.evaluate("Math.ceil(document.getElementById('u').getBoundingClientRect().height)")
                    f = pg.evaluate("document.getElementById('h').style.fontSize")
                    M[slug]['_ps' if story else '_ph'] = ph; pg.set_content(html(M[slug], story)); pg.evaluate('document.fonts.ready')
                    pg.evaluate("f=>{document.getElementById('h').style.fontSize=f}", f)
                if 'karte' in M[slug]:
                    ue = pg.evaluate("document.getElementById('u').getBoundingClientRect().bottom")
                    if ue > (1577 if story else 1351): print('ACHTUNG Textfeld zu tief', slug, 'Story' if story else 'Feed', round(ue))
                out = os.path.join(R, 'stories' if story else 'images', slug + '.jpg')
                pg.screenshot(path=out, type='jpeg', quality=92); pg.close()
            print('ok', slug)
        br.close()

if __name__ == '__main__': main()
