"""Make the engraving with standard Python. No raster data or font dependencies."""
from math import cos, sin, pi
from pathlib import Path
import random
random.seed(7)
parts=[]
out=parts.append
out("""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="2400" height="3000" viewBox="0 0 960 1200">
<title>The Blue Hour</title><desc>A blue peacock with an emerald fan, framed by lotus blossoms, elephants and stars.</desc>
<defs>
<linearGradient id="leaf" x2="0" y2="1"><stop stop-color="#20b592"/><stop offset="1" stop-color="#053e3d"/></linearGradient>
<linearGradient id="brass" x2=".7" y2=".8"><stop stop-color="#ab6a29"/><stop offset=".42" stop-color="#ffec9b"/><stop offset="1" stop-color="#cd8739"/></linearGradient>
<radialGradient id="night" cy=".53" r=".61"><stop stop-color="#085854"/><stop offset="1" stop-color="#031521"/></radialGradient>
<radialGradient id="azure" cx=".2" cy=".34" r="1"><stop stop-color="#01d3d0"/><stop offset=".5" stop-color="#1367c4"/><stop offset="1" stop-color="#05194c"/></radialGradient>
<g id="star" fill="#ffe095"><path d="M0 -8Q1 -1 6 0Q1 1 0 8Q-1 1 -6 0Q-1 -1 0 -8"/></g>
<g id="plume">
<path d="M0 42 C-68 -8 -32 -57 0 -59 C32 -57 68 -8 0 42" fill="#043833" stroke="#acb557" stroke-width="1.2"/>
<path d="M0 31C-53 -6 -28 -53 0 -49 C28 -53 53 -6 0 31" fill="url(#brass)"/>
<path d="M0 25C-43 -7 -25 -42 0 -39C25 -42 43 -7 0 25" fill="#814720"/>
<path d="M0 22C-36 1 -24 -33 0 -32C24 -33 36 1 0 22" fill="#08cfba"/>
<path d="M0 19C-26 2 -19 -24 0 -23C19 -24 26 2 0 19" fill="#0080c0"/>
<path d="M0 5 C-14 25 -22 -16 0 -17 C22 -16 14 25 0 5" fill="#071837"/>""")
for h in (-1,1):
    out(f'<g transform="scale({h} 1)" fill="none" stroke-linecap="round">')
    for i in range(18):
        t=i/17
        out(f'<path d="M0 {156-112*t:.1f} Q{51-27*t:.1f} {122-72*t:.1f} {50-14*t:.1f} {42-67*t:.1f}" stroke="{["#4a9667","#09977e","#76ac66","#c9ab51"][i%4]}" stroke-width="{1.85-i*.057:.2f}"/>')
    for i in range(13):
        a=i*.202
        x=30*cos(a);y=-12+39*sin(a)
        out(f'<path d="M{x:.1f} {y:.1f} l{5*cos(a):.1f} {7*sin(a):.1f}" stroke="#f0c873" stroke-width=".8"/>')
    out('</g>')
out("""<path d="M0 160L0 27" stroke="url(#brass)" stroke-width="2.3"/></g>
<g id="petal"><path d="M0 0 Q-30 -32 0 -72 Q30 -32 0 0" fill="#b6314b" stroke="#f4c278" stroke-width="1.6"/>
<path d="M0 -5 Q-18 -33 0 -62 Q18 -33 0 -5" fill="#ed7863"/><path d="M0 -5L0 -54" stroke="#ffdb8c" stroke-width="1.6"/></g>
<g id="lotus">""")
for a in [78,-78,52,-52,26,-26,0]:
    out(f'<use xlink:href="#petal" transform="rotate({a})"/>')
out("""<path fill="#03ac86" stroke="#f9c56f" stroke-width="2" d="M-67 -12 Q0 -13 0 12 Q0 -13 67 -12 Q0 35 -67 -12"/></g>
<g id="herald">
<path d="M0 0Q2 -90 92 -91 Q131 -94 148 -79 C182 -110 224 -81 221 -31 Q220 12 238 5 Q251 -2 243 -12 C267 -3 248 27 226 19 Q206 14 205 -19 L182 -14 L175 49 H149 L144 5 Q94 26 56 3 L41 49 H12 L16 -28 L8 22 L0 29 Z" fill="#045057" stroke-width="3" stroke="url(#brass)"/>
<path d="M169 -68 Q129 -89 135 -55 Q159 14 169 -68" fill="#167568" stroke="#efba68" stroke-width="2"/>
<path d="M191 -25 Q201 -14 223 -25 Q202 -4 191 -25" fill="#ffe4a5"/>
<circle cx="194" cy="-48" r="4" fill="#ffc464"/>
<path d="M26 -68Q63 27 122 -84 Q72 -101 26 -68Z" fill="#9c3942" stroke="#ffca73" stroke-width="2"/>
<use xlink:href="#lotus" transform="translate(71 -48) scale(.4)"/></g></defs>
<rect width="960" height="1200" fill="url(#night)"/>
<g fill="none" stroke="url(#brass)">
<rect x="26" y="26" width="908" height="1148" stroke-width="3"/>
<rect x="38" y="38" width="884" height="1124"/>
<path d="M60 1060V486C60 166 341 169 480 61 C619 169 900 166 900 486V1060Z" stroke-width="3"/>
<path d="M70 1050V486 C70 171 348 181 480 74 C612 181 890 171 890 486V1050" stroke-width="1.6"/>
</g>""")
for j in range(245):
    x,y=random.randint(72,889),random.randint(69,912)
    out(f'<use xlink:href="#star" transform="translate({x} {y}) scale({random.uniform(.15,.9):.2f})"/>')
for h in (-1,1):

    for i in range(6):
        out(f'<use xlink:href="#lotus" transform="translate({480+h*(i*73+33)} 1118) scale(.43)"/>')
    out(f'<use xlink:href="#lotus" transform="translate({480+h*344} 143) scale(.83) rotate({h*36})"/>')
out('<g transform="translate(0 -127)"><g transform="translate(480 728)">')
for a in range(0,360,4):
    out(f'<path transform="rotate({a})" d="M0 -393 L0 -433" stroke="#d69d45" opacity=".6"/>')
for radius in [401,410,424]:
    out(f'<circle r="{radius}" fill="none" stroke="url(#brass)" stroke-width="2"/>')
out('<circle r="386" fill="#053835" stroke="#d99c42" stroke-width="2"/>')
for layer,(r,k) in enumerate([(368,30),(287,26),(214,23),(150,18),(94,15)]):
    for j in range(k):
        a=360*(j+.5*(layer%2))/k
        if abs(180-a)<27:continue
        out(f'<use xlink:href="#plume" transform="rotate({a:.3f}) translate(0 -{r}) scale({.835-layer*.093:.3f})"/>')
out("""</g>
<path d="M462 974 L454 1027 M492 972L500 1027 M439 1027H516" fill="none" stroke="url(#brass)" stroke-width="6"/>
<path d="M425 779 C398 702 418 633 438 559 Q434 512 478 500 Q521 491 543 530 L579 554 L534 551 Q522 570 490 572 C456 682 592 694 573 861 C549 1050 372 997 384 858 Q382 807 425 779" fill="url(#azure)" stroke="url(#brass)" stroke-width="5"/>
<path d="M436 700 Q434 611 457 578 M448 701 Q442 623 466 578 M461 703 Q452 644 473 579" fill="none" stroke="#41b6c0" stroke-width="2"/>
<path d="M532 531 L581 556 L527 548" fill="url(#brass)"/>
<path d="M475 539 Q510 510 526 537 Q502 558 475 539" fill="#fff2b7"/>
<circle cx="506" cy="536" r="11" fill="#041b37"/><circle cx="509" cy="532" r="3" fill="white"/>""")
for i in range(9):
    out(f'<g transform="translate(467 510) rotate({-70+i*9})"><path d="M0 0L0 -69" stroke="#eba547" stroke-width="2"/><use xlink:href="#plume" transform="translate(0 -77) scale(.21)"/></g>')
for h in [-1,1]:
    out(f'<g transform="translate(480 802) scale({h} 1)"><path d="M-36 -76 Q-160 -58 -84 134 Q-30 96 -36 -76" stroke="url(#brass)" stroke-width="3.5" fill="#004744"/>')
    for i in range(7):
        out(f'<use xlink:href="#plume" transform="translate({-64-16*sin(i*.6):.1f} {96-i*24}) rotate({170+4*i}) scale(.39)"/>')
    out('</g>')
for i in range(6):
    for j in range(4):
        x=480+17*(j-1.5)+4*(i%2)
        out(f'<path d="M{x-9} {762+i*23} q9 22 18 0" fill="none" stroke="#59cbce" stroke-width="1.5"/>')
out('</g>')
for h in [-1,1]:
    out(f'<g transform="translate({480-h*392} 979) scale({h*.98} .98)"><use xlink:href="#herald"/></g>')
out('<use xlink:href="#lotus" transform="translate(480 1013) scale(1.23)"/></svg>')
dest=Path(__file__).resolve().parents[1]/'docs/media/blue-hour.svg'
dest.write_text('\n'.join(parts))
