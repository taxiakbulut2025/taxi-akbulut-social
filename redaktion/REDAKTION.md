# Redaktionsregeln für den Social-Autopilot

## Rhythmus
- Themen-Tage, jeweils 18:00 Uhr (Europe/Berlin), jeweils mit Story:
  - Montag: Taxi Tübingen (`category: taxi-tuebingen`) – Stadtfahrten, Bahnhof, Kartenzahlung, Online-Konto, Familienbetrieb
  - Dienstag: Krankenfahrten (`krankenfahrten`)
  - Mittwoch: Flughafentransfer Stuttgart (`flughafen`)
  - Donnerstag: Ferntaxi (`ferntaxi`)
  - Freitag: im Wechsel Event-Shuttle (`event-shuttle`) und Medizinkurier – Blut-/Medikamententransport (`medizinkurier`)
- 1 Reel pro Woche: Samstag 11:00 Uhr (`category: reel`).
- Sonntag 18:00: Chauffeurservice (`category: chauffeurservice`) – Zielgruppe Geschäftsleute, eigener Markenstil „AKBULUT. Fahrservice“ (siehe unten).
- Keine Werbe-Posts an Feiertagen mit Familienbezug: 24.–26.12., 31.12., 1.1., Ostersonntag/-montag. Diese Termine überspringen (der Themen-Tag fällt dann aus).
- Puffer: Für JEDE Kategorie muss die Warteschlange mindestens 3 Termine im Voraus gefüllt sein. Fehlt etwas, zuerst die Kategorie mit dem kleinsten Vorrat auffüllen (neue Motive im festgelegten Stil).
- Innerhalb einer Kategorie ähnliche Motive (z. B. zwei Rollstuhl-Motive, zwei Festpreis-Motive) mit mindestens 3 Wochen Abstand.
- Kein Motiv wiederholen, das in `queue/` oder `published/` schon vorkommt (Feld `motiv`, Überschrift).
- Übersicht aller Termine: `redaktion/plan.txt` – nach jeder Änderung aktualisieren.

## Krankenfahrten-Serie g01–g05 (Vorgabe Yasin, 13.11.2026)
- Inhalte aus Yasins eigenen Motiven, umgesetzt im festgelegten Hausstil (Archivo, Elfenbein/Schwarz/Gelb, 4:5). Vorlage: `vorlagen/g_build.py`. Stil bleibt immer der Hausstil, auch wenn Yasin Entwürfe in anderem Stil liefert.
- Eingeplant 16.–20.11.2026: Di als Haupt-Post, Mo/Mi/Do/Fr zusätzlich um 12:30 in der Spur `extra`. Das ältere Chemo-Motiv `s3-krankenfahrt-chemo-strahlentherapie` ist auf 10.12.2026 12:30 (extra) verschoben.

## LinkedIn-Unternehmensseite (seit 29.10.2026, Vorgabe Yasin)
- Automatisch mitgespiegelt aus dem Haupt-Plan: nur Flughafen (`flughafen`), Event-Shuttle (`event-shuttle`), Ferntaxi (`ferntaxi`).
- Nie gespiegelt: Taxi Tübingen, Krankenfahrten, Medizinkurier- und Chauffeur-Posts des Haupt-Plans, reine Stories.
- Reels nur mit `"linkedin": true`, und nur, wenn sie die Mercedes-Benz V-Klasse (Chauffeurservice) oder Flughafen/Event-Shuttle/Ferntaxi zeigen.
- **Eigene LinkedIn-Spur – nur LinkedIn, Mo/Mi/Fr:**
  - `"lane": "li-morgen"`, 08:00 – Medizinischer Kurierdienst, Taxi-Akbulut-Stil (Archivo, Elfenbein/Schwarz/Gelb rotierend), mit Linien-Icon, Fuß „Kurier anfragen | taxi-akbulut.de".
  - `"lane": "li-abend"`, 19:00 – Chauffeurservice NUR Mercedes-Benz V-Klasse (Luxus-Liner 4 Sitze / Business Liner bis 7), Markenstil „AKBULUT. Chauffeur Service" mit Wortmarke `vorlagen/brand/akbulut-chauffeur-wortmarke-dunkel.png`, Gold #C9A227/Schwarz, Roboto, goldenes Linien-Icon. Keine E-Klasse.
  - Vorlage: `vorlagen/linkedin_build.py` (Funktionen `med(...)` und `vframe(...)`, Icons in `I` und `V`), Serien `li-m11…` und `li-v01…` fortsetzen. Rendern: `python3 vorlagen/linkedin_build.py && python3 generator/render_li.py motive/<slug>.html images/<datum>-<slug>.jpg`.
  - Queue-Eintrag: `"instagram": false, "facebook": false, "linkedin": true`, keine Story; Kategorie `medizinkurier` bzw. `chauffeurservice`.
  - Text direkt für LinkedIn: 40–110 Wörter, Sie-Form, sachlich für Geschäftskunden; Schluss mit SEO-Satz und klickbarem Link `https://taxi-akbulut.de` (kein „Link im Profil"); genau 3 Hashtags.
    Medizin-Schluss: „Medizinischer Kurierdienst in Tübingen: Blutproben- und Medikamententransport für Praxen, Labore und Kliniken. Konditionen auf Anfrage: https://taxi-akbulut.de"
    V-Klasse-Schluss: „Exklusiver Chauffeurservice in Tübingen, Reutlingen und Stuttgart: Mercedes-Benz V-Klasse mit Fahrer, auf Vorbestellung. Online buchen: https://taxi-akbulut.de"
  - Ab 11.1.2027 (Vorgabe Yasin, weniger statt Wiederholung): Mo 08:00 Medizin, Mi/Fr 19:00 V-Klasse. Keine Aussage wiederholen; reichen die Fakten nicht, lieber seltener posten und Yasin nach neuen Fakten fragen.
  - Puffer: mindestens 3 Termine je Spur im Voraus.

## Zusatz-Spuren (seit 20.10.2026)
- Neben dem Haupt-Post (1 pro Tag) gibt es eigene Spuren mit je höchstens 1 Post pro Tag: `"lane": "story"` (reine Story, `"type": "story"`, nur `story_image`, kein Text, optional `"user_tags": ["benutzername"]`) und `"lane": "extra"` (Zusatz-Beitrag, z. B. Reel um 12:30).
- Einsatz: Bekanntmachung des exklusiven Chauffeurservice (Stories 12:00/13:00 im Markenstil AKBULUT.). Partner Fahrservice Legion auf Instagram: @dielegion.

## Reels (1× pro Woche, Samstag 11:00)
- Zusätzlich zu den Bild-Posts ein Reel pro Woche, samstags 11:00, aus dem stärksten Motiv der Woche.
- Format 1080 × 1920, 9 Sekunden, 30 fps. Vorlage: `vorlagen/reel-gelandet.html` (CSS-Animationen mit Verzögerung, Elemente erscheinen nacheinander).
- Sicherer Bereich: oben 200 px und unten 360 px frei lassen – dort liegen Instagram-Bedienelemente. „Online buchen | taxi-akbulut.de" als schwarze Pill IM sichtbaren Bereich, letzter Animationsschritt bei ca. 5,8 s.
- Musik: nur selbst erzeugt mit `generator/music.py` (keine fremden Songs, keine Lizenzmusik). Pro Reel anderen `--seed` und ggf. `--bpm` (100–120) wählen; `--pops` auf die Zeitpunkte erscheinender Elemente legen, `--chime` auf den Abschluss.
- Bauen: `(cd generator && npm install) && bash generator/make_reel.sh motive/<slug>-reel.html reels/<datum>-<slug>.mp4 --seed N --pops 2.0,3.5 --chime 5.8`
  Danach die erzeugte `reels/<datum>-<slug>-vorschau.jpg` mit dem Read-Tool prüfen (Endbild) und wieder löschen.
- Queue-Eintrag: `"type": "reel"`, `"video": "reels/<datum>-<slug>.mp4"` statt image/story_image.

## Foto-Stil (seit 29.12.2026, Wunsch Yasin: hochwertigere Werbebilder)
- Für neue Haupt- und Chauffeur-Motive bevorzugt verwenden: großes Fotomotiv, darüber wenig gesetzter Text. Vorlage: `vorlagen/foto_build.py` (Motive in `M`), erzeugt Feed-Bild und Story in einem Lauf.
- Hintergrund: Higgsfield, Modell `nano_banana_3`, 9:16, 2k, ca. 0,75 Credits. Im Prompt: obere 48 % ruhig und leer, Motiv zwischen 52 und 80 % der Höhe, keine Schrift, keine Logos. Als JPEG 1080 × 1920 nach `vorlagen/foto/`.
- Text nie von der KI ins Bild schreiben lassen, immer über die Vorlage setzen.
- Schwarze V-Klasse immer mit den eigenen Fahrzeugfotos als Referenz. Sie hat 4 Sitze: nie zusammen mit 7 Personen oder 7 Koffern zeigen.
- Zwei Layouts im Wechsel: Poster (Text über dem Foto) und Karte (Foto oben, Textfeld darunter, Feld `karte` = Bildmitte). Karte für hohe oder unruhige Motive.
- Bild-Posts Mo–Fr, So und Do 19:00 sind bis 02.05.2027 komplett eingeplant (`vorlagen/motive_2027.py`, Fotos in `vorlagen/foto/2027/`). Bis dahin keine weiteren Bild-Posts für diese Termine anlegen, nur Reels und LinkedIn ergänzen.
- Yasin Akbulut im Bild (Freigabe Yasin, 29.12.2026): Higgsfield-Referenzen d7961492-7b4b-4470-b5c3-4508e6423d0b und 7c8a4c3f-9f54-45df-b343-9cf5dc2c9bf7. Hinweis im Text: „Zu sehen: Yasin Akbulut.“ Höchstens etwa 1 von 12 Bildern.
- Jedes Fahrzeugbild einzeln in groß prüfen, nicht nur in der Übersicht: Offene Türen müssen vollständig zu sehen sein (Türblatt, Scharnier vorne), richtige Tür (Fahrgäste hinten), alle Räder, Spiegel und Lichter vorhanden (Rückmeldung Yasin, 29.12.2026).
- Taxis immer schwarz mit gelbem Dachschild (Vorgabe Yasin, 30.12.2026), im Prompt „black German taxi, yellow roof sign“ schreiben.
- Prüfen: Kennzeichen (TÜ A 5959 oder leer, keine Fantasiezeichen), keine fremden Automarken im Innenraum, Hände, Anzahl der Koffer.
- Im Beitragstext: „Szenen mit KI inszeniert, mit unserem eigenen Fahrzeug.“ (eigene V-Klasse als Referenz) oder „Bild mit KI inszeniert.“ (alle anderen).

## Reels aus eigenen Videoclips (seit 29.12.2026)
- Vorlage `vorlagen/video_reel.py`: Clips von Yasin, darüber Logo, Text und eigene Musik aus `generator/music.py`; Hinweis „Mit KI inszeniert“ steht im Bild und im Text.
- Yasin hat Porträts und Videos von sich für den Chauffeurservice bereitgestellt. Fremde Marken und Gebäude-Schriftzüge im Hintergrund unkenntlich machen, fremde Kennzeichen nicht zeigen.

## Bild (Stil festgelegt – siehe `vorlagen/`)
- Format 1080 × 1350 px (4:5), Schrift Archivo 500/700/900.
- Farben: Elfenbein #F4EFE3, Schwarz #121212, Gelb #F2C230; Grautöne #2B2924, #4A4740, #C9C3B6, #E6E0D2.
- Aufbau immer: Kopfzeile (TAXI-Badge + AKBULUT, rechts „Tübingen · seit 1986"), große Überschrift, ein visuelles Element, 1–2 Sätze, ggf. Kleingedrucktes, unten Leiste „Online buchen | taxi-akbulut.de".
- Hintergründe rotieren: hell → schwarz → gelb.
- Keine Telefonnummer als Handlungsaufruf. Keine Emojis im Bild. Keine Fotos fremder Marken oder Personen.
- Neue Motive als HTML-Fragment in `motive/<slug>.html` (Muster: Dateien in `vorlagen/`, Serie 4/5 = k*, f*, t*, e*, m*), dann rendern:
  `cd generator && npm install && cd .. && node generator/render.js motive/<slug>.html images/<datum>-<slug>.jpg`
  Der Renderer bricht ab, wenn Text überläuft – dann kürzen.
- Zu jedem Bild die Story-Version (9:16) erzeugen: `python3 generator/story.py images/<datum>-<slug>.jpg`

## Text (Bildunterschrift)
- Stimme: Sie-Form, Absender „wir", Hochdeutsch, ruhig und konkret. Keine Floskeln („zuverlässiger Partner", „maßgeschneidert", „egal ob").
- 40–110 Wörter, mindestens ein konkreter Fakt aus `fakten.md`. Nichts erfinden.
- Preise immer mit „Endpreis inkl. MwSt." und Stand. Bewertungen immer korrekt zugeordnet (siehe fakten.md).
- Höchstens ein Emoji, besser keins.

### SEO-Aufbau (Instagram-Suche liest Bildtext und Alt-Text)
1. Aufhänger + 1–2 Absätze Inhalt (Suchbegriff des Themas möglichst im ersten Satz).
2. Fester SEO-Satz der Kategorie:
   - taxi-tuebingen: „Taxi Akbulut ist Ihr Taxi in Tübingen, Familienbetrieb seit 1986."
   - krankenfahrten: „Krankenfahrten in Tübingen und Umgebung: Wir rechnen direkt mit Krankenkasse, Berufsgenossenschaft und Unfallkasse ab."
   - flughafen (auch Flughafen-Reels): „Flughafentransfer und Airport-Shuttle von Tübingen zum Flughafen Stuttgart (STR) und zurück, zum Festpreis."
   - ferntaxi: „Ferntaxi ab Tübingen: Langstreckenfahrten zu jedem Ziel in Deutschland."
   - event-shuttle: „Event-Shuttle in Tübingen und Umgebung für Hochzeit, Firmenfeier, Weihnachtsfeier und Messe."
   - chauffeurservice: „Chauffeurservice in Tübingen, Reutlingen und Stuttgart: Mercedes E- und V-Klasse mit Fahrer, auf Vorbestellung.“
   - medizinkurier: „Medizinischer Kurierdienst in Tübingen: Blutproben- und Medikamententransport für Praxen, Labore und Kliniken."
3. `Online buchen: taxi-akbulut.de (Link im Profil)`
4. GENAU 5 Hashtags (Instagram-Limit seit Dez. 2025): 3 Kern-Hashtags der Kategorie + 1 motivbezogener + `#TaxiAkbulut`.
   - taxi-tuebingen: #TaxiTübingen #Tübingen #Taxi + (z. B. #Kartenzahlung, #Kindersitz, #Familienbetrieb; sonst #TübingenCity)
   - krankenfahrten: #KrankenfahrtTübingen #Krankenfahrten #Krankenfahrt + (z. B. #Dialyse, #Reha, #Rollstuhl, #Arbeitsunfall; sonst #TaxiTübingen)
   - flughafen: #FlughafentransferStuttgart #AirportShuttleStuttgart #FlughafenStuttgart + (z. B. #Familienurlaub, #Geschäftsreise, #Frühflug; sonst #FlughafenshuttleStuttgart)
   - ferntaxi: #Ferntaxi #FerntaxiTübingen #Langstrecke + (z. B. #Zugausfall, #Gruppenreise; sonst #TaxiTübingen)
   - event-shuttle: #EventShuttle #ShuttleTübingen #Shuttleservice + (z. B. #Hochzeit, #Weihnachtsfeier, #MesseStuttgart; sonst #TaxiTübingen)
   - chauffeurservice: #Chauffeurservice #ChauffeurserviceStuttgart #Limousinenservice + (z. B. #Geschäftsreise, #Pünktlichkeit, #VKlasse) + **#AkbulutFahrservice** statt #TaxiAkbulut
   - medizinkurier: #Medizinkurier #MedizinkurierTübingen #Laborkurier + (z. B. #Blutproben, #Medikamententransport; sonst #Kurierdienst)
5. Feld `"alt_text"` (nur Bild-Posts): sachliche Bildbeschreibung mit Überschrift in Anführungszeichen, max. 1000 Zeichen.
6. Standort-Markierung setzt der Publisher automatisch (Facebook-Seite Taxi Akbulut Tübingen mit Adresse).

## Datei-Format eines Posts (`queue/<datum>-<slug>.json`)
```json
{
  "publish_at": "2026-12-14 18:00",
  "category": "krankenfahrten",
  "image": "images/2026-12-14-<slug>.jpg",
  "caption": "…",
  "alt_text": "Werbebild …: „Überschrift“ …",
  "instagram": true,
  "facebook": true,
  "story": true,
  "story_image": "stories/2026-12-14-<slug>.jpg",
  "motiv": "<slug>"
}
```

## Markenstil Chauffeurservice („AKBULUT. Fahrservice“)
- Nur für `category: chauffeurservice`. Vorlage: `vorlagen/chauffeur_build.py` (Funktionen frame/label/h1/body/items/cards).
- Hintergrund dunkel (radialer Verlauf #191929 → #030305), Gold #C9A227, Weiß, Grau #9CA3AF; Schrift Roboto 400/500/700/900; goldene Eckwinkel oben links/unten rechts.
- Kopf: Goldquadrat „A.“ + „AKBULUT.“ (Punkt gold), rechts „CHAUFFEURSERVICE“ gesperrt in Gold. Fuß: „TÜBINGEN · REUTLINGEN · STUTTGART“ + „ONLINE BUCHEN“ + taxi-akbulut.de.
- Überschrift endet mit goldenem Punkt. Kein Wort „Taxi“ im Bild. Gelb (#F2C230) hier nicht verwenden.
- Fotos nur echte eigene Fahrzeugfotos, abgedunkelt; keine Kundenmarken im Text.

## Zwei Instagram-Konten (Vorgabe Yasin, 03.11.2026)
- **@taxiakbulut** (+ Facebook-Seite Taxi Akbulut Tübingen): Taxi Tübingen, Krankenfahrten, Flughafen, Ferntaxi, Medizinkurier.
- **@xderchauffeurx** (nur Instagram, keine Facebook-Seite): Chauffeurservice (`chauffeurservice`) und Event-Shuttle (`event-shuttle`) – automatisch nach Kategorie.
- Reels und reine Stories haben keine dieser Kategorien: Chauffeur-/V-Klasse-Reels und Chauffeur-Stories bekommen `"ig_account": "chauffeur"`, sonst gehen sie auf @taxiakbulut.
- Chauffeur- und Event-Posts erscheinen NICHT mehr auf @taxiakbulut und nicht auf Facebook. LinkedIn und YouTube bleiben unverändert.
- Chauffeur-Reels (Vorgabe Yasin, 03.11.2026): Instagram nur @xderchauffeurx, zusätzlich immer als Short auf den YouTube-Kanal Taxi Akbulut Tübingen (`"youtube"` nicht auf false setzen). Nie auf Instagram @taxiakbulut, nicht auf Facebook.
- Solange das Secret `IG_CHAUFFEUR_TOKEN` fehlt, geht alles wie bisher auf @taxiakbulut.

## @xderchauffeurx – Wachstumsplan (Vorgabe Yasin, 03.11.2026)
- Ziel: Reichweite und neue Follower für den exklusiven Chauffeurservice. Claude betreut das Konto vollständig (automatisch + Wochenbericht).
- 4 Beiträge pro Woche (dazu Event-Shuttle jeden 2. Freitag):
  - Di 19:00 Reel – `"lane": "ch"`, `"type": "reel"`, `"category": "reel"`, `"ig_account": "chauffeur"`
  - Do 19:00 Bild-Post mit Story – `"lane": "ch"`, `"category": "chauffeurservice"`, Markenstil AKBULUT. (chauffeur_build.py)
  - Sa 11:00 Reel (Haupt-Spur, `"ig_account": "chauffeur"`)
  - So 18:00 Bild-Post Chauffeurservice (Haupt-Spur)
- Puffer: je Termin (Di, Do, Sa, So) mindestens 2 Wochen im Voraus.
- `ch`-Posts: `"linkedin": false` (LinkedIn hat eigene Spur). Feiertage wie oben überspringen.
- Inhalts-Säulen im Wechsel: Mercedes V-Klasse (Luxus-Liner 4 Sitze / Business Liner bis 7) und E-Klasse · Espresso an Bord · Abholung Flughafen Stuttgart für Geschäftsreisende · Messe/Firmenevent · Familienbetrieb seit 1986, zweite Generation · Region Tübingen/Reutlingen/Stuttgart · Bewertungen (nur exakt laut fakten.md mit Stand).
- Reels mit Hook in den ersten 1–2 Sekunden (Frage oder starke Aussage im Bild), 7–12 Sekunden, Schluss „Online buchen | taxi-akbulut.de“.
- **Higgsfield** (KI-Bilder/-Videos): höchstens **200 Credits pro Woche**; Stand und Verbrauch im Wochenbericht nennen.
  - Referenz: nur eigene Fahrzeugfotos aus den Higgsfield-Medien (oder Fotos von Yasin). Fahrzeug muss der eigenen Mercedes V-Klasse entsprechen.
  - Nichts zeigen, was fakten.md widerspricht oder dort gesperrt ist (z. B. 7 Personen im Luxus-Liner, WLAN, Getränke außer Espresso, S-Klasse, Kundenlogos, fremde Marken, erkennbare reale Personen).
  - Jeder KI-Beitrag enthält im Text: „Szenen mit KI inszeniert, mit unserem eigenen Fahrzeug.“
  - Ton: KI-generierter Ton von Higgsfield oder Musik aus `generator/music.py` – nie fremde Songs.
  - Video in den Queue-Eintrag über `"video_url"` (Higgsfield-Link) + `"video": "reels/<datum>-<slug>.mp4"`; der Publisher lädt es selbst.

## Zwei Nischen – klar getrennt (Vorgabe Yasin, 18.10.2026)
- **Klassisches Taxi:** Taxi Tübingen, Flughafentransfer, Krankenfahrten, Ferntaxi, Medizinkurier.
- **Exklusiver Chauffeurservice:** Chauffeur-Fahrten, Mercedes V-/E-Klasse mit Fahrer, Event-Shuttle.
- Nicht „VIP-Shuttle“ schreiben, sondern **„exklusiver Chauffeurservice“**.
- YouTube: Jedes Reel wird automatisch als Short hochgeladen; Kern-Hashtags/Tags je Nische setzt publisher/publish.py (YT_BASE).
  Für normale YouTube-Videos braucht es eine eigene 16:9-Fassung (Feld `yt_landscape` + `yt_landscape_title`).
