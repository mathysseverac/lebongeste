import random, math
random.seed(7)
M='/assets/img/marque/'

# ---------- pieces générées ----------
def haie_messy():
    # dessus bosselé de 40 à 760, entre y 140 et 215
    pts=[(40,260)]
    x=40
    while x<760:
        w=random.uniform(28,52); h=random.uniform(150,215)
        pts.append((x+w/2,h)); x+=w
    d=f"M40 480 L40 250 "
    prev=(40,250)
    for (cx,cy) in pts[1:]:
        d+=f"Q{cx:.0f} {cy-30:.0f} {cx+18:.0f} {cy+12:.0f} "
    d+="L760 250 L760 480 Z"
    sprigs=""
    for i in range(26):
        sx=random.uniform(60,740); sy=random.uniform(150,200)
        sprigs+=f'<path d="M{sx:.0f} {sy+30:.0f}q{random.uniform(-14,14):.0f} -22 {random.uniform(-6,6):.0f} -{random.uniform(36,52):.0f}" stroke="#2f8a7f" stroke-width="5" stroke-linecap="round" fill="none"/><ellipse cx="{sx+random.uniform(-6,6):.0f}" cy="{sy-14:.0f}" rx="9" ry="5" fill="#3d9c8f" transform="rotate({random.uniform(-50,50):.0f} {sx:.0f} {sy-14:.0f})"/>'
    return d,sprigs

def dots(x0,x1,y0,y1,n,col,r=(6,11)):
    s=""
    for i in range(n):
        s+=f'<circle cx="{random.uniform(x0,x1):.0f}" cy="{random.uniform(y0,y1):.0f}" r="{random.uniform(*r):.0f}" fill="{col}"/>'
    return s

def herbe(y,hmin,hmax,col,n=140,x0=-20,x1=820):
    s=""
    for i in range(n):
        x=x0+(x1-x0)*i/n+random.uniform(-3,3); h=random.uniform(hmin,hmax); b=random.uniform(-16,16)
        s+=f'<path d="M{x:.0f} {y}q{b/2:.0f} -{h/2:.0f} {b:.0f} -{h:.0f}" />'
    return f'<g stroke="{col}" stroke-width="5" stroke-linecap="round" fill="none">{s}</g>'

messy_d,sprigs=haie_messy()
tall=herbe(480,70,130,"#2f8a7f")+herbe(480,50,100,"#3d9c8f",90)
short=herbe(480,8,16,"#3d9c8f",160)
mousses=""
for i in range(16):
    mx=random.uniform(60,740); my=random.uniform(410,468)
    mousses+=f'<ellipse class="mousse" data-mx="{mx:.0f}" cx="{mx:.0f}" cy="{my:.0f}" rx="{random.uniform(14,26):.0f}" ry="{random.uniform(6,10):.0f}" fill="#6f8f4e" opacity=".9"/>'
dalles=""
for r,y in enumerate([400,440]):
    off=0 if r==0 else 50
    for c in range(-1,9):
        dalles+=f'<rect x="{c*100+off+4}" y="{y}" width="92" height="36" rx="6" fill="#fff" stroke="#cfe3df" stroke-width="3"/>'
etoiles="".join(f'<circle class="etoile" cx="{random.uniform(2,98):.1f}%" cy="{random.uniform(3,45):.1f}%" r="{random.uniform(1,2.2):.1f}" fill="#fff"/>' for i in range(60))

SYL_W=170; SYL_H=219
def sylvain(fichier,x=-85):
    return f'<image href="{M}{fichier}" x="{x}" y="-{SYL_H-6}" width="{SYL_W}" height="{SYL_H}"/>'

feuilles_vol="".join(f'<ellipse class="vole v{i}" cx="0" cy="0" rx="8" ry="4" fill="#3d9c8f"/>' for i in range(5))

def chap(id,cls,txt,svg,extra=""):
    return f'''
<section class="chap {cls}" id="{id}" data-chap>
  <div class="scene">
    <div class="txt">{txt}</div>
    <div class="vue">{svg}</div>
    {extra}
  </div>
</section>'''

def T(h2,p,lien,url,heure):
    return f'<p class="heure">{heure}</p><h2>{h2}</h2><p>{p}</p><a class="lien" href="{url}">{lien}</a>'

SVG=lambda inner,cls="": f'<svg class="art {cls}" viewBox="0 0 800 560" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{inner}</svg>'
sol='<rect x="-400" y="474" width="1600" height="200" fill="#9fd3cd"/><rect x="-400" y="474" width="1600" height="10" fill="#8cc7c0"/>'

# ---------- 1. haie ----------
haie=SVG(f'''{sol}
<g><rect x="40" y="250" width="720" height="230" rx="34" fill="#2f8a7f"/>{dots(70,730,280,460,60,"#297d73")}<rect x="40" y="250" width="720" height="26" rx="13" fill="#3d9c8f"/></g>
<defs><clipPath id="cpHaie"><rect id="cutHaie" x="0" y="0" width="1200" height="600"/></clipPath></defs>
<g clip-path="url(#cpHaie)"><path d="{messy_d}" fill="#2f8a7f"/>{dots(60,740,190,300,70,"#297d73")}{sprigs}</g>
<g class="marche" data-move="haie" data-from="-60" data-to="880" data-cut="cutHaie" data-off="118" transform="translate(-60 480)">
  <g class="pas">{sylvain("sylvain-travail.svg")}</g>
  <path d="M44 -112 L118 -292" stroke="#9aa3a6" stroke-width="7" stroke-linecap="round"/>
  <g transform="translate(118 -292) rotate(-68)"><rect x="-6" y="-8" width="58" height="16" rx="5" fill="#f4b740"/><path d="M52 -6h20M52 0h24M52 6h20" stroke="#5c6669" stroke-width="3"/></g>
  <g transform="translate(130 -300)">{feuilles_vol}</g>
</g>''')

# ---------- 2. pelouse ----------
pelouse=SVG(f'''{sol}{short}
<defs><clipPath id="cpPel"><rect id="cutPel" x="0" y="0" width="1200" height="600"/></clipPath></defs>
<g clip-path="url(#cpPel)">{tall}</g>
<g data-move="pelouse" data-from="-120" data-to="900" data-cut="cutPel" data-off="110" transform="translate(-120 480)">
  <g class="pas">{sylvain("sylvain-travail.svg",-150)}</g>
  <path d="M4 -52 L-48 -128" stroke="#032a28" stroke-width="8" stroke-linecap="round"/><path d="M-62 -132 L-34 -122" stroke="#032a28" stroke-width="10" stroke-linecap="round"/>
  <rect x="0" y="-58" width="112" height="46" rx="16" fill="#007271"/><rect x="14" y="-70" width="70" height="18" rx="9" fill="#005554"/>
  <circle cx="22" cy="-10" r="14" fill="#032a28"/><circle cx="92" cy="-10" r="14" fill="#032a28"/><circle cx="22" cy="-10" r="5" fill="#9aa3a6"/><circle cx="92" cy="-10" r="5" fill="#9aa3a6"/>
  <g class="brins"><path d="M118 -20 l10 -14 M122 -10 l14 -6 M116 -30 l4 -16" stroke="#3d9c8f" stroke-width="4" stroke-linecap="round"/></g>
</g>''')

# ---------- 3. terrasse ----------
terrasse=SVG(f'''{sol}<rect x="-400" y="394" width="1600" height="90" fill="#e7f1ef"/>{dalles}{mousses}
<g data-move="terrasse" data-from="-80" data-to="900" data-mousse="1" data-off="150" transform="translate(-80 480)">
  <rect x="-170" y="-62" width="64" height="52" rx="12" fill="#f4b740"/><rect x="-160" y="-74" width="40" height="14" rx="7" fill="#e3a52c"/><circle cx="-156" cy="-8" r="10" fill="#032a28"/><circle cx="-118" cy="-8" r="10" fill="#032a28"/>
  <path d="M-106 -40 C-60 -10 -20 -90 20 -100" stroke="#032a28" stroke-width="5" fill="none"/>
  <g class="pas">{sylvain("sylvain-travail.svg")}</g>
  <path d="M40 -110 L140 -40" stroke="#032a28" stroke-width="7" stroke-linecap="round"/>
  <g class="jet"><path d="M144 -36 l26 30 M148 -40 l34 22 M140 -32 l14 34" stroke="#9fd3cd" stroke-width="4" stroke-linecap="round"/></g>
</g>''')

# ---------- 4. porte ----------
porte=SVG(f'''

<g class="facade" style="transform-origin:400px 380px">
  <rect x="-400" y="474" width="1600" height="200" fill="#9fd3cd"/>
  <rect x="150" y="190" width="500" height="290" fill="#fff"/>
  <path d="M120 200 L400 40 L680 200" stroke="#032a28" stroke-width="30" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
  <rect x="560" y="70" width="34" height="80" rx="6" fill="#005554"/>
  <rect x="190" y="250" width="110" height="90" rx="14" fill="#9fd3cd"/><rect x="500" y="250" width="110" height="90" rx="14" fill="#9fd3cd"/>
  <path d="M245 250v90M190 295h110M555 250v90M500 295h110" stroke="#fff" stroke-width="6"/>
  <rect x="345" y="300" width="110" height="180" rx="55" ry="55" fill="#fff7e8"/>
  <rect x="345" y="390" width="110" height="90" fill="#fff7e8"/>
  <g class="battant" style="transform-origin:345px 390px"><path d="M345 355a55 55 0 0 1 110 0V480H345z" fill="#007271"/><circle cx="440" cy="415" r="6" fill="#f4b740"/></g>
  <rect x="330" y="476" width="140" height="10" rx="5" fill="#cfe3df"/>
  <g transform="translate(560 480)">{sylvain("sylvain-travail-coucou.svg")}</g>
</g>''')

# ---------- 5. bricolage ----------
bricolage=SVG(f'''
<rect x="-400" y="0" width="1600" height="474" fill="#fff7e8"/><rect x="-400" y="474" width="1600" height="200" fill="#e9d6b8"/><rect x="-400" y="468" width="1600" height="10" fill="#d8c09b"/>
<rect x="-400" y="0" width="1600" height="10" fill="#f1e6d2"/>
<g class="etape" data-a=".05" data-b=".35" data-tx="-500"><rect x="160" y="260" width="380" height="20" rx="8" fill="#032a28"/></g>
<g class="etape" data-a=".3" data-b=".45" data-ty="-300"><rect x="200" y="280" width="16" height="44" rx="5" fill="#9aa3a6"/></g>
<g class="etape" data-a=".38" data-b=".52" data-ty="-300"><rect x="484" y="280" width="16" height="44" rx="5" fill="#9aa3a6"/></g>
<g class="etape" data-a=".5" data-b=".62" data-ty="-420"><rect x="190" y="180" width="26" height="80" rx="6" fill="#007271"/></g>
<g class="etape" data-a=".56" data-b=".68" data-ty="-420"><rect x="222" y="196" width="22" height="64" rx="6" fill="#f4b740"/></g>
<g class="etape" data-a=".62" data-b=".74" data-ty="-420"><rect x="250" y="188" width="24" height="72" rx="6" fill="#005554"/></g>
<g class="etape" data-a=".7" data-b=".86" data-s="1"><g style="transform-origin:470px 260px"><path d="M450 260h40l-6 -40h-28z" fill="#f4b740"/><path d="M470 222c-4 -20 -22 -26 -30 -22 8 10 18 18 30 22zM470 222c6 -22 24 -28 32 -22 -8 12 -20 18 -32 22z" fill="#2f8a7f"/></g></g>
<g class="etape" data-a=".1" data-b=".3" data-o="1"><g transform="translate(610 480)">{sylvain("sylvain-montre.svg",-150)}</g></g>
<rect x="560" y="430" width="80" height="44" rx="10" fill="#007271"/><rect x="588" y="420" width="24" height="14" rx="4" fill="none" stroke="#032a28" stroke-width="5"/>''')

# ---------- 6. informatique ----------
info=SVG(f'''
<rect x="-400" y="0" width="1600" height="474" fill="#fff7e8"/><rect x="-400" y="474" width="1600" height="200" fill="#e9d6b8"/><rect x="-400" y="468" width="1600" height="10" fill="#d8c09b"/>
<rect x="260" y="340" width="420" height="18" rx="8" fill="#032a28"/><rect x="290" y="356" width="14" height="120" rx="6" fill="#032a28"/><rect x="636" y="356" width="14" height="120" rx="6" fill="#032a28"/>
<rect x="360" y="200" width="220" height="140" rx="14" fill="#032a28"/>
<rect class="ecran" x="374" y="214" width="192" height="112" rx="8" fill="#0d3b38"/>
<g class="etape" data-a=".2" data-b=".4" data-o="1"><rect x="374" y="214" width="192" height="112" rx="8" fill="#e3f2f0"/><path d="M450 300c-14 -2 -22 -14 -18 -26s18 -16 28 -8c8 8 4 24 -6 30M470 250c8 -10 20 -14 30 -12-4 10-14 16-26 14" stroke="#007271" stroke-width="6" fill="none" stroke-linecap="round"/></g>
<rect x="340" y="336" width="260" height="10" rx="5" fill="#005554"/>
<rect x="610" y="306" width="50" height="34" rx="8" fill="#fff" stroke="#032a28" stroke-width="4"/>
<g fill="none" stroke="#007271" stroke-width="7" stroke-linecap="round">
<path class="etape" data-a=".4" data-b=".5" data-o="1" d="M624 290a14 14 0 0 1 22 0"/>
<path class="etape" data-a=".48" data-b=".58" data-o="1" d="M614 278a30 30 0 0 1 42 0"/>
<path class="etape" data-a=".56" data-b=".66" data-o="1" d="M604 266a46 46 0 0 1 62 0"/></g>
<g class="etape" data-a=".62" data-b=".8" data-tx="-700"><g transform="translate(300 300) rotate(-8)"><rect x="-34" y="-22" width="68" height="44" rx="6" fill="#fff" stroke="#032a28" stroke-width="4"/><path d="M-34 -18 L0 6 L34 -18" stroke="#032a28" stroke-width="4" fill="none"/></g></g>
<g transform="translate(225 480)">{sylvain("sylvain-pouce.svg")}</g>''')

# ---------- 7. soir ----------
soir=SVG(f'''<rect x="-400" y="474" width="1600" height="200" fill="#0e3d3a"/>
<rect x="190" y="230" width="420" height="250" fill="#06302d"/><path d="M160 240 L400 100 L640 240" stroke="#021f1d" stroke-width="28" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<rect x="230" y="290" width="96" height="80" rx="12" fill="#f4b740" class="fenetre"/><rect x="474" y="290" width="96" height="80" rx="12" fill="#f4b740" class="fenetre"/>
<rect x="355" y="350" width="90" height="130" rx="45" fill="#021f1d"/>''')

photos='''<div class="ba" data-ba-scroll>
  <picture><source type="image/avif" srcset="/assets/realisations/haie-1-apres-l.avif"><img src="/assets/realisations/haie-1-apres-l.webp" alt="La même haie après la taille" width="1092" height="819" loading="lazy"></picture>
  <div class="ba-avant"><picture><source type="image/avif" srcset="/assets/realisations/haie-1-avant-l.avif"><img src="/assets/realisations/haie-1-avant-l.webp" alt="Une haie qui avait doublé de volume, avant la taille" width="1092" height="819" loading="lazy"></picture></div>
  <span class="ba-trait"></span><span class="ba-tag t1">Avant</span><span class="ba-tag t2">Après</span>
</div>'''

html=f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Le bon geste, jardinier et homme toutes mains à Mazamet</title>
<meta name="description" content="Sylvain, jardinier et homme toutes mains à Mazamet et Aiguefonde : taille de haies, tonte, débroussaillage, terrasses, petit bricolage et assistance informatique. 50 % déduits de la facture.">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#007271">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/journee.css?v=1">
</head>
<body>
<a class="evite" href="#contact">Aller au contact</a>
<div class="ciel" aria-hidden="true"><svg class="etoiles" width="100%" height="100%">{etoiles}</svg><div class="soleil"></div></div>
<header class="tete">
  <a href="/" class="logo"><img src="/assets/img/logo.svg" alt="Le bon geste" width="150" height="48" onerror="this.replaceWith(document.createTextNode('Le bon geste'))"></a>
  <nav aria-label="Principal"><a href="/catalogue">Prestations</a><a href="/realisations">Réalisations</a><a href="/avantage-sap">−50 %</a></nav>
  <a class="appel" href="tel:+33610669435">Appeler</a>
</header>
<main>
<section class="hero" id="haut">
  <div class="hero-txt">
    <h1>Jardinier et homme toutes mains à Mazamet.</h1>
    <p class="lead">Je m'appelle Sylvain. Le matin je taille vos haies, l'après-midi je monte vos étagères. Je vous montre&nbsp;?</p>
    <div class="actions"><a class="btn plein" href="tel:+33610669435">Appeler le 06 10 66 94 35</a><a class="btn" href="/devis">Demander un devis</a></div>
  </div>
  <div class="hero-perso"><img src="{M}sylvain-travail-coucou.svg" alt="Sylvain, en tenue de travail, fait coucou" width="280" height="360"></div>
  <p class="descendez" aria-hidden="true">Descendez, la journée commence</p>
</section>
{chap("haie","dehors",T("Taille de haies","Basses, moyennes ou hautes jusqu'à 3&nbsp;m, toujours depuis le sol.","Voir la taille de haies","/catalogue#service-haies","8 h 30"),haie)}
{chap("pelouse","dehors",T("Tonte et débroussaillage","Pelouse, herbes hautes, talus, terrain en friche. L'herbe peut rester sur place en mulching.","Voir la tonte","/catalogue#service-pelouses","10 h"),pelouse)}
<section class="chap dehors court" id="preuve" data-chap>
  <div class="scene"><div class="txt"><p class="heure">11 h</p><h2>Une vraie haie, chez un vrai client</h2><p>Faites défiler&nbsp;: la photo passe d'avant à après.</p><a class="lien" href="/realisations">Voir les chantiers</a></div><div class="vue">{photos}</div></div>
</section>
{chap("terrasse","dehors",T("Terrasses et allées","Démoussage et nettoyage des dalles, des allées et des margelles.","Voir le nettoyage","/catalogue#service-nettoyage","Midi"),terrasse)}
{chap("porte","dehors porte",'<p class="heure">14 h</p><h2>Ensuite, je passe à l\'intérieur</h2><p>Le jardin est propre. On rentre&nbsp;?</p>',porte)}
{chap("bricolage","dedans",T("Petit bricolage","Montage de meubles, étagères, tringles, cadres. Le coup de main de 2&nbsp;h maximum.","Voir le bricolage","/catalogue#service-bricolage","15 h"),bricolage)}
{chap("informatique","dedans",T("Assistance informatique","Box, Wi-Fi, ordinateur, imprimante, sans jargon. Et pendant vos absences, je relève le courrier et j'arrose les plantes.","Voir l'assistance","/catalogue#service-assistance","17 h"),info)}
<section class="chap soir" id="contact" data-chap>
  <div class="scene">
    <div class="txt fin">
      <p class="heure">19 h</p>
      <h2>Une haie, une étagère ou une box qui fait des siennes&nbsp;?</h2>
      <p class="moitie"><a href="/avantage-sap"><strong>−50 %</strong> déduits directement de la facture</a></p>
      <div class="actions"><a class="btn plein clair" href="tel:+33610669435">Appeler le 06 10 66 94 35</a><a class="btn clair" href="/devis">Demander un devis</a></div>
      <p class="petit">Réponse sous 48 h. Mazamet, Aiguefonde et 20 km autour.</p>
    </div>
    <div class="vue">{soir}</div>
  </div>
</section>
</main>
<footer class="pied">
  <nav aria-label="Pied de page"><a href="/catalogue">Prestations</a><a href="/realisations">Réalisations</a><a href="/avantage-sap">Avantage −50 %</a><a href="/guide-urssaf">Guide Unipros</a><a href="/faq">FAQ</a><a href="/contact">Contact</a><a href="/mentions-legales">Mentions légales</a></nav>
  <p>Le bon geste, Sylvain Séverac, entreprise individuelle. TVA non applicable, art. 293 B du CGI.</p>
</footer>
<script src="/assets/journee.js?v=1" defer></script>
</body>
</html>'''
open('/home/claude/lebongeste/journee.html','w').write(html)
print(len(html))
