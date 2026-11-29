src=open('akten11.py').read().split("render(doc(")[0]
exec(src)

LINK='425.co/e'; SHORT='425.co/e'; QR=qrsvg(LINK)
def hc(n,t): return f'<div class=cover><span class=tabz>Aktenzeichen 4b.E.{n}</span><div class=stamp>Streng<b>GEHEIM</b>Energie</div><div class=lbl>Kommissariat 4b · Energie · Akte 0{n}</div><h1>{t}</h1><div class=nm>Name:</div></div>'
# Geschichte und Beweisstück: gleiche Texte wie in landing/energie.html (Akte 01, Eiswürfel-Versuch)
KAP[1]={'t':'Der Fall der verschwundenen Wärme','i':['Tim Thermo kommt aus dem Gang ins Kommissariat und reibt sich die Hände. «Chefin! Im Gang habe ich gefroren. Im Zimmer ist es warm. Aber die Heizung läuft doch überall!»','Klara Klima lächelt. «Gute Frage, Tim. <b>Wohin geht die Wärme?</b> Wärme kann man nicht sehen. Aber Eis zeigt sie uns: Wo Wärme hinkommt, schmilzt es.» Sie legt zwei Eiswürfel auf den Tisch. Einer ist in <b>Alufolie</b> eingepackt, der andere in <b>Wolle</b>. «Welcher schmilzt schneller? Zuerst vermuten wir.»'],'a':['Klara Klima legt ihre Notizen auf den Tisch. «Ich weiss, wohin die Wärme geht. Sie geht immer dorthin, wo es <b>kälter</b> ist. Das Zimmer ist wärmer als das Eis. Darum wandert Wärme aus der Luft ins Eis. Das Eis schmilzt.»','«Alufolie leitet Wärme gut. Sie bringt die Wärme schnell zum Eis. Wolle leitet Wärme schlecht. Sie hält die Wärme zurück. Das heisst <b>isolieren</b>. Darum schmilzt das Eis in der Wolle meistens langsamer. Und darum tragen wir im Winter Wolle: Die Wärme bleibt beim Körper.»','«Und das Fenster?», fragt Tim. «Die Heizung macht die Luft im Zimmer warm. Aber die Wärme bleibt nicht dort. Sie wandert durch Fenster, Wände und Türen dorthin, wo es kälter ist. Ein <b>gekipptes Fenster</b> lässt den ganzen Tag Wärme hinaus. Die Wände kühlen dabei aus.»','«Was können wir tun?» «Zum Lüften das Fenster <b>ganz öffnen, kurz und kräftig</b>. Nach der Lektion einmal, dann wieder schliessen. Das heisst <b>Stosslüften</b>. Und bei Kälte: Türen zu.»','Tim schreibt in sein Heft: <b>Fall gelöst!</b>']}
BW[1]={'t':'Wohin geht die Wärme?','m':['Wärme geht immer dorthin, wo es kälter ist. Darum schmilzt Eis in einem warmen Zimmer.','Alufolie leitet Wärme gut. Wolle leitet Wärme schlecht: Sie isoliert.','Durch offene Türen und gekippte Fenster geht viel Wärme verloren.','Stosslüften: ganz öffnen, kurz und kräftig.'],'src':['Wolle','Aluminium','Energie']}
rest=lambda:'<span style="display:inline-block;white-space:nowrap;font-size:9.5pt">'+' '.join(cb(t) for t in ['weg','¼','½','¾','ganz'])+'</span>'
mess=('<table class=mt><tr><th style="text-align:left;width:44mm"></th><th style="text-align:left">Wie viel Eis ist noch da? (Kreuze an)</th></tr>'
 +''.join(f'<tr><td class=lab style="width:auto;font-family:AtkH;text-align:left;height:11mm">{o}</td><td class=v2 style="height:11mm;text-align:left;padding-left:4mm">{rest()}</td></tr>' for o in ['Eis in Alufolie','Eis in Wolle'])+'</table>')
p1=pg(hc(1,'Warm und kalt'),kap(1),
 sec(1,'Vermuten'),
 f"<p class=ro><b>Welcher Eiswürfel schmilzt schneller?</b> Kreuze an.<br>{cb('Der Würfel in der Alufolie')} &nbsp; {cb('Der Würfel in der Wolle')} &nbsp; {cb('Beide gleich schnell')}</p><p class=ro>Ich vermute das, weil</p>{ln(3,9)}",
 sec(2,'Spuren sichern'),
 app(1,'Hake die Vermutung ab. Die <b>Anleitung</b> steht in der App. Ihr arbeitet zu dritt.'),
 f"<p class=ro style='margin-top:1.5mm'>Startzeit: {bl(22)} Uhr &nbsp;&nbsp; Ausgepackt um: {bl(22)} Uhr</p>{mess}",
 f"<p class=ro>{cb('Ich habe beide Würfel ausgepackt.')}</p>")
q=lambda t,k:f"<p class=ro style='margin-top:2mm'><b>{t}</b></p>{ln(k,9.5)}"
p2=pg(bar(1,'Warm und kalt'),
 sec(3,'Die Lösung'),
 f"<p class=ro>In der App: <b>Lösung zeigen</b>. Schau auf deine zwei Zahlen.<br>Schneller geschmolzen ist das Eis in {bl(52)}.</p>",
 f"<p class=ro><b>Hat meine Vermutung gestimmt?</b> &nbsp; {cb('Ja')} {cb('Fast')} {cb('Nein')}</p>",
 sec(4,'Beweisstück lesen'),
 bw(1,1),
 sec(5,'Verstehen'),
 f"<p class=ro>Beantworte die Fragen in der App. Schreib dann mit eigenen Worten:</p>",
 q('Wohin geht die Wärme, wenn Eis schmilzt?',3),
 q('Wie können wir im Schulhaus Wärme sparen?',4))
css=open('akten11.py').read().split("css='''")[1].split("'''")[0].replace("FILE:","fonts/node_modules/@fontsource/")
render(doc(p1+p2,css),'out/Energie_Akte01_Warm_und_kalt_A4.pdf')
