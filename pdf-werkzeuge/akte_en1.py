src=open('akten11.py').read().split("render(doc(")[0]
exec(src)

LINK='425.co/e'; SHORT='425.co/e'; QR=qrsvg(LINK)
def hc(n,t): return f'<div class=cover><span class=tabz>Aktenzeichen 4b.E.{n}</span><div class=stamp>Streng<b>GEHEIM</b>Energie</div><div class=lbl>Kommissariat 4b · Energie · Akte 0{n}</div><h1>{t}</h1><div class=nm>Name:</div></div>'
# Geschichte und Beweisstück: gleiche Texte wie in landing/energie.html (Akte 01, Fühl-Test)
KAP[1]={'t':'Der Fall der verschwundenen Wärme','i':['Tim Thermo kommt aus dem Gang ins Kommissariat und reibt sich die Hände. «Chefin! Im Gang habe ich gefroren. Im Zimmer ist es warm. Aber die Heizung läuft doch überall!»','Klara Klima lächelt. «Gute Frage, Tim. <b>Wohin geht die Wärme?</b> Wärme kann man nicht sehen. Aber wir können sie <b>fühlen</b>.» Sie legt vier Dinge auf den Tisch: einen <b>Metalllöffel</b>, einen <b>Holzlöffel</b>, einen <b>Plastikbecher</b> und eine <b>Wollsocke</b>. «Sie liegen seit Stunden im gleichen Zimmer. Was fühlt sich am kältesten an? Zuerst vermuten wir.»'],'a':['Klara Klima legt ihre Notizen auf den Tisch. «Alle vier Dinge sind gleich warm. Aber sie fühlen sich verschieden an. Warum? Die Wärme geht immer dorthin, wo es <b>kälter</b> ist. Deine Hand ist warm. Darum geht Wärme aus deiner Hand in den Löffel.»','«Metall leitet Wärme gut. Die Wärme aus deiner Hand geht schnell weg. Das fühlt sich kalt an. Wolle leitet Wärme schlecht. Sie hält die Wärme zurück. Das heisst <b>isolieren</b>. Darum tragen wir im Winter Wolle: Die Wärme bleibt beim Körper.»','«Und das Fenster?», fragt Tim. «Die Heizung macht die Luft im Zimmer warm. Aber die Wärme bleibt nicht dort. Sie wandert durch Fenster, Wände und Türen dorthin, wo es kälter ist. Ein <b>gekipptes Fenster</b> lässt den ganzen Tag Wärme hinaus. Die Wände kühlen dabei aus.»','«Was können wir tun?» «Zum Lüften das Fenster <b>ganz öffnen, kurz und kräftig</b>. Nach der Lektion einmal, dann wieder schliessen. Das heisst <b>Stosslüften</b>. Und bei Kälte: Türen zu.»','Tim schreibt in sein Heft: <b>Fall gelöst!</b>']}
BW[1]={'t':'Wohin geht die Wärme?','m':['Wärme geht immer dorthin, wo es kälter ist. Darum fühlt sich ein Metalllöffel kalt an: Die Wärme geht aus deiner Hand in den Löffel.','Metall leitet Wärme gut. Wolle leitet Wärme schlecht: Sie isoliert. Darum tragen wir im Winter Wolle.','Eine Fensterscheibe lässt Wärme nach draussen. Durch offene Türen und gekippte Fenster geht viel Wärme verloren.','Stosslüften: ganz öffnen, kurz und kräftig, dann wieder schliessen.'],'src':['Wolle','Aluminium','Energie']}
GEG=['Metalllöffel','Holzlöffel','Plastikbecher','Wollsocke']
ORTE=['Fensterscheibe','Aussenwand','Innenwand','Heizkörper']
H='height:6.5mm'
tA=('<table class=mt><tr><th style="text-align:left;width:34mm"></th>'+''.join(f'<th>{g}</th>' for g in GEG)+'</tr>'
 +''.join(f'<tr><td class=lab style="width:auto;font-family:AtkH;text-align:left;{H}">{r}</td>'+''.join(f'<td class=v2 style="{H}">{cb("")}</td>' for _ in GEG)+'</tr>' for r in ['am kältesten','am wärmsten'])+'</table>')
tB=('<table class=mt><tr><th style="text-align:left;width:44mm"></th><th>kalt</th><th>kühl</th><th>warm</th></tr>'
 +''.join(f'<tr><td class=lab style="width:auto;font-family:AtkH;text-align:left;{H}">{o}</td>'+''.join(f'<td class=v2 style="{H}">{cb("")}</td>' for _ in range(3))+'</tr>' for o in ORTE)+'</table>')
p1=pg(hc(1,'Warm und kalt'),kap(1),
 sec(1,'Vermuten'),
 f"<p class=ro><b>Was fühlt sich am kältesten an?</b> Kreuze an.<br>{cb('Metalllöffel')} &nbsp; {cb('Holzlöffel')} &nbsp; {cb('Plastikbecher')} &nbsp; {cb('Wollsocke')}</p><p class=ro>Ich vermute das, weil</p>{ln(2,7)}",
 sec(2,'Spuren sichern'),
 app(1,'Hake die Vermutung ab. Die <b>Anleitung</b> steht in der App. Ihr arbeitet zu dritt.'),
 "<p class=ro style='margin-top:1.5mm'><b>Teil A · Fühl-Test.</b> Hand etwa 10 Sekunden auf jeden Gegenstand. Kreuze an.</p>"+tA,
 "<p class=ro style='margin-top:2mm'><b>Teil B · Fühl-Rundgang.</b> Handrücken etwa 5 Sekunden. Heizkörper nur kurz!</p>"+tB)
q=lambda t,k:f"<p class=ro style='margin-top:2mm'><b>{t}</b></p>{ln(k,9.5)}"
p2=pg(bar(1,'Warm und kalt'),
 sec(3,'Die Lösung'),
 f"<p class=ro>In der App: <b>Lösung zeigen</b>. Schau auf deine Kreuze.<br>Am kältesten fühlte sich an: {bl(40)}.</p>",
 f"<p class=ro><b>Hat meine Vermutung gestimmt?</b> &nbsp; {cb('Ja')} {cb('Fast')} {cb('Nein')}</p>",
 sec(4,'Beweisstück lesen'),
 bw(1,1),
 sec(5,'Verstehen'),
 f"<p class=ro>Beantworte die Fragen in der App. Schreib dann mit eigenen Worten:</p>",
 q('Alle vier Gegenstände sind gleich warm. Warum fühlt sich der Metalllöffel trotzdem kalt an?',2),
 q('Wie können wir im Schulhaus Wärme sparen?',3))
css=open('akten11.py').read().split("css='''")[1].split("'''")[0].replace("FILE:","fonts/node_modules/@fontsource/")
render(doc(p1+p2,css),'out/Energie_Akte01_Warm_und_kalt_A4.pdf')
