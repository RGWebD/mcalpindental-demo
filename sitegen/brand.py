"""Builds McAlpin Dental logo SVGs + favicons. Wordmark text converted to paths."""
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import cairosvg, io
from PIL import Image
from pathlib import Path
G=Path(__file__).parent; B=G/'brand'; B.mkdir(exist_ok=True)
NAVY='#0C1E3C'; BLUE='#2354A4'; SAGE='#529280'; MINT='#BFE0D3'; PORC='#F6F3EC'
def font(fn,axes):
    f=TTFont(G/'fonts'/fn); return instantiateVariableFont(f,axes)
FR=font('fraunces-normal-300_900.woff2',{'wght':680,'SOFT':100,'opsz':96})
MA=font('manrope-normal-400_800.woff2',{'wght':700})
def text_path(f,s,size,x=0,y=0,track=0):
    gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm; sc=size/upm
    hm=f['hmtx']; d=[]; cx=x
    for ch in s:
        g=cmap.get(ord(ch));
        if g is None: cx+=size*.3; continue
        pen=SVGPathPen(gs); tp=TransformPen(pen,(sc,0,0,-sc,cx,y)); gs[g].draw(tp)
        d.append(pen.getCommands()); cx+=hm[g][0]*sc+track
    return ' '.join(d), cx-track
TOOTH='M30 16C19 16 13 26 14.5 39C16 52 22 59 24 72C26 84 29.5 90 34.5 90C40.5 90 41.5 79 43.5 69.5C44.7 64 46.8 61.5 50 61.5C53.2 61.5 55.3 64 56.5 69.5C58.5 79 59.5 90 65.5 90C70.5 90 74 84 76 72C78 59 84 52 85.5 39C87 26 81 16 70 16C62 16 57 21 50 21C43 21 38 16 30 16Z'
def emblem(bg=NAVY,tooth=PORC,arc=SAGE,size=100,ring=True,bold=False):
    sw=8.5 if bold else 6.5
    return f'''<rect width="100" height="100" rx="28" fill="{bg}"/>
<g transform="translate(50 46) scale(.66) translate(-50 -52)"><path d="{TOOTH}" fill="none" stroke="{tooth}" stroke-width="{sw}" stroke-linejoin="round"/>
<path d="M27 30C29 25 33 23.5 37.5 24" fill="none" stroke="{arc}" stroke-width="{sw*.8:.1f}" stroke-linecap="round"/></g>
<path d="M22 80C38 89 62 89 78 80" fill="none" stroke="{arc}" stroke-width="{4.6 if bold else 3.6}" stroke-linecap="round"/>'''
def svg(w,h,body,vb=None): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb or f"0 0 {w} {h}"}" width="{w}" height="{h}">{body}</svg>'
# horizontal lockup
mc,wx=text_path(FR,'McAlpin',58,118,62)
dg,wx2=text_path(MA,'DENTAL GROUP',15.5,121,90,track=4.2)
W=int(max(wx,wx2))+6
def lockup(word=NAVY,sub=SAGE,emb=dict()):
    return svg(W,100,f'<g>{emblem(**emb)}</g><path d="{mc}" fill="{word}"/><path d="{dg}" fill="{sub}"/>')
(B/'logo-h-dark-on-light.svg').write_text(lockup())
(B/'logo-h-light-on-dark.svg').write_text(lockup(word=PORC,sub=MINT,emb=dict(bg=BLUE)))
(B/'logo-h-1color.svg').write_text(lockup(word=NAVY,sub=NAVY,emb=dict(bg=NAVY,arc=PORC)))
# stacked
mc2,w3=text_path(FR,'McAlpin',58,0,178); dg2,w4=text_path(MA,'DENTAL GROUP',15.5,0,206,track=4.2)
SW=int(max(w3,w4))+4
off3=(SW-w3)/2; off4=(SW-w4)/2
(B/'logo-stacked.svg').write_text(svg(SW,214,f'<g transform="translate({(SW-110)/2} 0) scale(1.1)">{emblem()}</g><path transform="translate({off3} 0)" d="{mc2}" fill="{NAVY}"/><path transform="translate({off4} 0)" d="{dg2}" fill="{SAGE}"/>'))
(B/'emblem.svg').write_text(svg(100,100,emblem()))
(B/'emblem-light.svg').write_text(svg(100,100,emblem(bg=PORC,tooth=NAVY,arc=SAGE)))
fav=svg(100,100,emblem(bold=True))
(B/'favicon.svg').write_text(fav)
for s in (16,32,180,512):
    cairosvg.svg2png(bytestring=fav.encode(),write_to=str(B/f'fav-{s}.png'),output_width=s,output_height=s)
Image.open(B/'fav-512.png').save(B/'favicon.ico',sizes=[(16,16),(32,32),(48,48)])
# presentation sheet
sheet=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="900" viewBox="0 0 1400 900"><rect width="1400" height="900" fill="{PORC}"/>
<g transform="translate(80 80) scale(1.6)">{open(B/"logo-h-dark-on-light.svg").read().split(">",1)[1].rsplit("<",1)[0]}</g>
<rect x="760" y="40" width="600" height="300" rx="24" fill="{NAVY}"/><g transform="translate(800 130) scale(1.3)">{open(B/"logo-h-light-on-dark.svg").read().split(">",1)[1].rsplit("<",1)[0]}</g>
<g transform="translate(80 400)">{open(B/"logo-stacked.svg").read().split(">",1)[1].rsplit("<",1)[0]}</g>
<g transform="translate(520 420) scale(1.6)">{emblem()}</g><g transform="translate(720 420) scale(1.6)">{emblem(bg=PORC,tooth=NAVY)}</g>
<g transform="translate(920 420) scale(.32)">{emblem(bold=True)}</g><g transform="translate(980 420) scale(.16)">{emblem(bold=True)}</g>
{''.join(f'<rect x="{80+i*250}" y="700" width="220" height="120" rx="16" fill="{c}"/><text x="{95+i*250}" y="845" font-family="monospace" font-size="20" fill="#222">{n} {c}</text>' for i,(n,c) in enumerate([("Harbor navy",NAVY),("McAlpin blue",BLUE),("Sage",SAGE),("Mint",MINT),("Porcelain",PORC)]))}
</svg>'''
(B/'sheet.svg').write_text(sheet); cairosvg.svg2png(bytestring=sheet.encode(),write_to=str(G.parent/'logo_sheet_v2.png'))
print('W',W,'SW',SW)
