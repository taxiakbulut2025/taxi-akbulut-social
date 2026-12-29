"""Baut Chauffeur-Reels (1080x1920) aus echten/KI-Videoclips im Markenstil AKBULUT.
Aufruf: python3 vorlagen/video_reel.py <video-ordner> <fontsource-ordner> [slug ...]   ->  reels/<datei>.mp4
Clips: (Datei-Praefix, Start, Ende, Ausschnitt-x). Text erscheint zeitversetzt; Musik aus generator/music.py."""
import base64, glob, os, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
G = '#C9A227'
def row(y, a, b): return f'<div style="position:absolute;left:92px;right:92px;top:{y}px;display:flex;justify-content:space-between;align-items:baseline;border-bottom:1px solid rgba(255,255,255,.22);padding-bottom:12px"><span style="font-weight:500;font-size:40px">{a}</span><span style="font-weight:900;font-size:54px;color:{G}">{b}</span></div>'
def line(y, t, s=38): return f'<div style="position:absolute;left:92px;right:92px;top:{y}px;font-weight:500;font-size:{s}px;line-height:1.35">{t}</div>'
def city(y, n, t): return f'<div style="position:absolute;left:92px;top:{y}px;display:flex;align-items:center;gap:26px"><span style="width:54px;height:4px;background:{G}"></span><span style="font-weight:700;font-size:48px">{t}</span></div>'
R = {
 '2027-01-02-ch-drei-staedte': dict(voll=1, clips=[('3220152a', 0, 8, 0)], h='Drei Städte.<br>Ein Anspruch', seed=41, bpm=100,
    el=[(1.3, city(590, 1, 'Tübingen')), (1.9, city(664, 2, 'Reutlingen')), (2.5, city(738, 3, 'Stuttgart')), (3.6, line(1372, 'Mercedes mit Fahrer, auf Vorbestellung.'))], cta=4.4),
 '2027-01-09-ch-vor-sechs-uhr': dict(clips=[('46649c1b', 0, 5, .06), ('c23189e5', 10, 15.5, .16)], h='Früher Flug<br>ab Stuttgart', seed=52, bpm=96,
    el=[(1.3, line(556, f'<span style="color:{G}">Ab Tübingen zum Flughafen Stuttgart:</span>', 36)), (2.0, row(1262, 'Vor 6 Uhr', 'ca. 20 Min.')), (3.0, row(1352, 'Werktags ab 6 Uhr', 'ca. 30 Min.'))], cta=5.0),
 '2027-01-19-ch-vom-jet-in-die-v-klasse': dict(hoch=608, clips=[('3b0368ee', 0, 2.7, 0), ('3b0368ee', 5.5, 7.0, 0), ('3b0368ee', 8.8, 10.4, 0), ('3b0368ee', 12.6, 15.1, 0), ('3b0368ee', 15.4, 17.6, 0)], h='Vom Jet in<br>die V-Klasse', seed=63, bpm=108,
    el=[(1.2, line(560, f'<span style="color:{G}">General Aviation Terminal Stuttgart</span>', 38)), (3.0, line(1306, 'Festpreis wie zum Flughafen Stuttgart.<br>Ohne Taxischild, auf Vorbestellung.'))], cta=5.0),
 '2027-01-16-ch-weite-strecke': dict(clips=[('a06df329', 0, 4.5, .17), ('a06df329', 12, 17, .19)], h='Weite Strecke?<br>Hinten einsteigen', seed=74, bpm=104,
    el=[(1.3, line(556, f'<span style="color:{G}">Mercedes V-Klasse mit Fahrer</span>')), (2.4, line(1302, 'Vier Sitze. Espresso an Bord.<br>Den Preis vereinbaren wir vorab.'))], cta=4.6),
 '2027-01-23-ch-yasin-akbulut': dict(voll=1, unten=1, langsam=1.1, clips=[('446cca5d', 0, 5.6, 0)], h='Yasin Akbulut', seed=85, bpm=92,
    # Schriftzug eines fremden Gebaeudes im Hintergrund weichzeichnen
    blur="split[a][b];[b]crop=560:290:520:225,gblur=sigma=40:steps=3,format=yuva420p,geq=lum='p(X,Y)':cb='p(X,Y)':cr='p(X,Y)':a='255*clip((X-14)/16,0,1)*clip(Y/45,0,1)*clip((290-Y)/45,0,1)'[w2];[a][w2]overlay=520:225",
    el=[(.9, line(1214, 'Seit 2006 in der Taxibranche.', 44)), (1.7, line(1282, f'<span style="color:{G}">Inhaber. Zweite Generation, Familienbetrieb seit 1986.</span>', 34))], cta=3.0),
}
def main():
    vids, fonts, want = sys.argv[1], sys.argv[2], sys.argv[3:]
    face = ''.join(f"@font-face{{font-family:Roboto;font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f'{fonts}/roboto/files/roboto-latin-{w}-normal.woff2','rb').read()).decode()})}}" for w in (500, 700, 900))
    k = f'position:absolute;width:100px;height:100px;border:0 solid {G};'
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={'width': 1080, 'height': 1920})
        for slug, r in R.items():
            if want and slug not in want: continue
            tmp = tempfile.mkdtemp(); H = r.get('hoch', 810); top = 640 if H == 810 else 690
            if r.get('voll'):
                grund = 'linear-gradient(180deg,rgba(5,5,10,.86) 0,rgba(5,5,10,.72) 38%,rgba(5,5,10,0) 50%),linear-gradient(0deg,rgba(5,5,10,.92) 0,rgba(5,5,10,.8) 26%,rgba(5,5,10,0) 38%)'
            else:
                a, b = top / 19.2, (top + H) / 19.2
                grund = f'linear-gradient(180deg,#07070C 0,#07070C {a:.2f}%,rgba(7,7,12,0) {a+7:.2f}%,rgba(7,7,12,0) {b-13:.2f}%,#07070C {b:.2f}%,#07070C 100%)'
            kopf = (f'<div style="position:absolute;left:92px;right:92px;top:232px;display:flex;justify-content:space-between;align-items:center"><div style="display:flex;align-items:center;gap:16px"><div style="width:58px;height:58px;border-radius:5px;background:linear-gradient(135deg,#D4AC2E,#A88520);position:relative"><span style="position:absolute;left:10px;top:4px;font-weight:900;font-size:42px;color:#0B0B0B;line-height:1">A</span><span style="position:absolute;left:39px;top:35px;width:10px;height:10px;border-radius:50%;background:#fff"></span></div><b style="font-weight:900;font-size:40px">AKBULUT<span style="color:{G}">.</span></b></div><span style="font-weight:500;font-size:20px;letter-spacing:6px;color:{G}">CHAUFFEURSERVICE</span></div>'
                    f'<div style="{k}left:44px;top:176px;border-width:4px 0 0 4px"></div><div style="{k}right:44px;bottom:290px;border-width:0 4px 4px 0"></div>')
            if r.get('unten'): grund = 'linear-gradient(180deg,rgba(5,5,10,.6) 0,rgba(5,5,10,.45) 14%,rgba(5,5,10,0) 20%),linear-gradient(0deg,rgba(5,5,10,.97) 0,rgba(5,5,10,.9) 32%,rgba(5,5,10,0) 52%)'
            kopf_oben = 1084 if r.get('unten') else 326
            h = f'<h1 style="position:absolute;left:92px;top:{kopf_oben}px;margin:0;font-weight:900;font-size:108px;line-height:1;letter-spacing:-3px;white-space:nowrap">{r["h"]}{"" if r["h"].endswith("?") else f"<span style=color:{G}>.</span>"}</h1>'
            cta = f'<div style="position:absolute;left:92px;right:92px;top:1462px;height:94px;border-radius:14px;background:{G};color:#0B0B0B;display:flex;justify-content:space-between;align-items:center;padding:0 34px;font-size:37px"><b style="font-weight:900">Online buchen</b><b style="font-weight:700">taxi-akbulut.de</b></div>'
            kopf += '<div style="position:absolute;left:92px;top:1574px;font-weight:500;font-size:20px;color:#B9BCC4">Mit KI inszeniert</div>'
            lay = [(0, f'<div style="position:absolute;inset:0;background:{grund}"></div>{kopf}'), (.15, h)] + r['el'] + [(r['cta'], cta)]
            for i, (_, x) in enumerate(lay):
                pg.set_content(f'<style>{face}body{{margin:0;font-family:Roboto;color:#fff}}</style>{x}'); pg.evaluate('document.fonts.ready')
                assert pg.evaluate('document.documentElement.scrollWidth') <= 1080, f'Text zu breit: {slug} {i}'
                pg.screenshot(path=f'{tmp}/{i}.png', omit_background=True)
            inp, fc, dur = [], [], 0
            for i, (f, s, e, x) in enumerate(r['clips']):
                inp += ['-ss', str(s), '-t', str(e - s), '-i', glob.glob(f'{vids}/{f}*.mp4')[0]]; dur += (e - s) * r.get('langsam', 1)
                crop = ('scale=1080:1920:flags=lanczos,fps=30' + (',' + r['blur'] if r.get('blur') else '')) if r.get('voll') else f'crop=ih*1080/{H}:ih:iw*{x}:0,scale=1080:{H}:flags=lanczos,pad=1080:1920:0:{top}:0x07070C'
                fc.append(f'[{i}:v]setpts={r.get("langsam", 1)}*PTS,{crop},fps=30,setsar=1,format=yuv420p[c{i}]')
            n = len(r['clips']); fc.append(''.join(f'[c{i}]' for i in range(n)) + f'concat=n={n}:v=1[v0]')
            for j, (t, _) in enumerate(lay):
                inp += ['-loop', '1', '-framerate', '30', '-t', str(dur), '-i', f'{tmp}/{j}.png']
                fd = '' if t == 0 else f',fade=in:st={t}:d=0.45:alpha=1'
                yy = '0' if t == 0 else f"'max(0,36*(1-(t-{t})/0.45))'"
                fc += [f'[{n+j}:v]format=rgba{fd}[l{j}]', f'[v{j}][l{j}]overlay=0:{yy}:shortest=1[v{j+1}]']
            subprocess.run([sys.executable, 'generator/music.py', f'{tmp}/m.wav', '--dur', str(dur), '--bpm', str(r['bpm']), '--seed', str(r['seed']), '--pops', '', '--chime', str(r['cta'])], check=True)
            out = f'reels/{slug}.mp4'
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inp, '-i', f'{tmp}/m.wav', '-filter_complex', ';'.join(fc), '-map', f'[v{len(lay)}]', '-map', f'{n+len(lay)}:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-t', str(dur), '-movflags', '+faststart', out], check=True)
            print(out, round(dur, 2), 's', os.path.getsize(out) // 1024, 'KB')
        br.close()
main()
