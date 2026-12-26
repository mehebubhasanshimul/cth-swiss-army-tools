#!/usr/bin/env python3
"""CYBER TOOL X v1.8.0 — developer settings banner + bigger bottom nav text."""
import base64, math, pathlib, random, re
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = pathlib.Path(__file__).parent
W,H=1200,760
img=Image.new('RGB',(W,H),(5,11,22))
d=ImageDraw.Draw(img,'RGBA')
# gradient + grid + circuit nodes
for y in range(H):
    t=y/H
    d.line([(0,y),(W,y)],fill=(int(5+8*t),int(11+14*t),int(22+34*t)))
for x in range(0,W,48): d.line([(x,0),(x,H)],fill=(0,229,255,18),width=1)
for y in range(0,H,48): d.line([(0,y),(W,y)],fill=(0,229,255,14),width=1)
random.seed(26)
for _ in range(70):
    x,y=random.randrange(W),random.randrange(H); r=random.choice([2,3,4])
    d.ellipse([x-r,y-r,x+r,y+r],fill=(0,229,255,90))
for _ in range(18):
    x,y=random.randrange(W),random.randrange(H); ln=random.randrange(60,220)
    d.line([(x,y),(x+ln,y),(x+ln,y+random.choice([-42,42]))],fill=(22,119,255,55),width=2)
# glow circles
for cx,cy,r,col in [(1030,110,250,(167,139,250,42)),(120,690,280,(0,229,255,34)),(620,380,360,(22,119,255,24))]:
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=col)
img=img.filter(ImageFilter.GaussianBlur(.4)); d=ImageDraw.Draw(img,'RGBA')
# frame
d.rounded_rectangle([18,18,W-18,H-18],radius=42,outline=(0,229,255,210),width=4)
d.rounded_rectangle([30,30,W-30,H-30],radius=34,outline=(167,139,250,110),width=2)
# icon left rounded
icon=Image.open(ROOT/'cyber-tool-x-icon.jpg').convert('RGB').resize((390,390))
mask=Image.new('L',(390,390),0); md=ImageDraw.Draw(mask); md.rounded_rectangle([0,0,390,390],radius=58,fill=255)
# glow behind icon
glow=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
gd.rounded_rectangle([58,105,478,525],radius=68,fill=(0,229,255,95))
glow=glow.filter(ImageFilter.GaussianBlur(28)); img=Image.alpha_composite(img.convert('RGBA'),glow); d=ImageDraw.Draw(img,'RGBA')
img.paste(icon,(73,120),mask)
d.rounded_rectangle([73,120,463,510],radius=58,outline=(0,229,255,230),width=4)

def font(sz,bold=True):
    paths=['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
           '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf']
    for p in paths:
        if pathlib.Path(p).exists(): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
def text(xy,s,sz,fill,bold=True,anchor=None,stroke=0):
    d.text(xy,s,font=font(sz,bold),fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill=(0,0,0,160))

text((510,92),'DEVELOPER',30,(167,139,255),True)
# Name fits two lines big
text((508,132),'MEHEBUB',76,(255,255,255),True,stroke=1)
text((508,214),'HASAN SHIMUL',62,(0,229,255),True,stroke=1)
d.rounded_rectangle([510,300,1015,306],radius=3,fill=(255,48,79,235))
text((510,330),'CYBER TOOL X',54,(255,255,255),True)
text((512,398),'ONE APP. 100+ POWERFUL TOOLS.',30,(190,230,255),True)
# badges
badges=[('CYBER TEAM HELP',(0,229,255)),('ANDROID DEVELOPER',(167,139,250))]
x=510
for label,col in badges:
    tw=d.textlength(label,font=font(24,True))+42
    d.rounded_rectangle([x,462,x+tw,516],radius=27,fill=(11,25,48,225),outline=col+(230,),width=3)
    text((x+tw/2,489),label,24,(255,255,255),True,anchor='mm')
    x+=tw+18
text((512,552),'GitHub: mehebubhasanshimul',30,(220,240,255),False)
text((512,600),'Sensor • Signal • Audio • Camera • SDR',27,(150,210,240),False)
text((600,690),'POWERED BY CYBER TEAM HELP',28,(0,229,255),True,anchor='mm')
out=ROOT/'developer-banner.jpg'
img.convert('RGB').save(out,quality=88,optimize=True)
print(out, out.stat().st_size)

html_p=ROOT/'index.html'; asset_p=ROOT/'android/app/src/main/assets/index.html'
gradle_p=ROOT/'android/app/build.gradle'; kt_p=ROOT/'android/app/src/main/java/com/cyberteamhelp/swissarmy/MainActivity.kt'
readme_p=ROOT/'README.md'
html=html_p.read_text(encoding='utf-8')
assert 'developer-banner' not in html and 'v1.8.0' not in html
b64=base64.b64encode(out.read_bytes()).decode()
# replace only settings neon img src/alt/class
pat=re.compile(r'<img class="neon" src="data:image/jpeg;base64,[^"]+" alt="CYBER TOOL X neon icons">')
assert len(pat.findall(html))==1
html=pat.sub(f'<img class="neon developer-banner" src="data:image/jpeg;base64,{b64}" alt="Developer Mehebub Hasan Shimul — CYBER TEAM HELP">',html)
# developer info card under banner (text selectable, not only image)
old='<label>Theme '
card=('<div class="devCard"><b>👨‍💻 Developer: Mehebub Hasan Shimul</b>'
      '<span>CYBER TEAM HELP • CYBER TOOL X v1.8.0</span>'
      '<span>GitHub: mehebubhasanshimul</span></div><label>Theme ')
assert html.count(old)==1; html=html.replace(old,card)
# CSS: banner + dev card + bigger bottom nav/hover text
css="""
 /* v1.8.0 developer banner + bigger bottom nav */
 .developer-banner{display:block;aspect-ratio:1200/760;object-fit:cover;box-shadow:0 0 30px #00E5FF44}
 .devCard{display:grid;gap:4px;background:linear-gradient(135deg,#0B1930ee,#111b3fee);border:1px solid #00E5FF88;border-radius:18px;padding:14px 16px;margin:10px 0;box-shadow:0 0 22px #1677FF33}
 .devCard b{font-size:19px;color:#fff}.devCard span{color:var(--cyan);font-size:14px}
 main{padding-bottom:118px}
 .tabs{padding:10px 8px calc(10px + env(safe-area-inset-bottom));gap:8px;scrollbar-width:none}
 .tabs::-webkit-scrollbar{display:none}
 .tabs button{font-size:19px;line-height:1.25;font-weight:700;padding:14px 20px;min-height:58px;transition:transform .15s,box-shadow .15s,background .15s}
 .tabs button:hover,.tabs button:focus-visible{font-size:20px;transform:translateY(-3px) scale(1.04);box-shadow:0 0 22px #00E5FF88;outline:2px solid var(--cyan);outline-offset:2px}
 .tabs button:active{transform:scale(.97)}
 .tabs .on{font-size:20px;box-shadow:0 0 24px #00E5FF77}
 @media (max-width:420px){.tabs button{font-size:18px;padding:13px 18px}.tabs button:hover,.tabs .on{font-size:19px}.devCard b{font-size:17px}}
"""
assert '</style>' in html
html=html.replace('</style>',css+'</style>',1)
html=html.replace('v1.7.0 • ONE APP','v1.8.0 • ONE APP')
# update notes if present generic: append marker comment before </script> last? add version marker
html=html.replace('</body>','<!-- CYBER TOOL X v1.8.0 developer-banner bottom-nav-big --></body>') if '</body>' in html else html+'\n<!-- CYBER TOOL X v1.8.0 developer-banner bottom-nav-big -->'
html_p.write_text(html,encoding='utf-8'); asset_p.write_text(html,encoding='utf-8')

g=gradle_p.read_text(); assert "versionCode 9" in g and "versionName '1.7.0'" in g
gradle_p.write_text(g.replace('versionCode 9','versionCode 10').replace("versionName '1.7.0'","versionName '1.8.0'"))
kt=kt_p.read_text(); kt_p.write_text(kt.replace('"1.7.0"','"1.8.0"'))
r=readme_p.read_text(encoding='utf-8')
r=re.sub(r'Version: [0-9.]+','Version: 1.8.0',r,count=1)
if 'developer banner' not in r.lower():
    r += '\n\nv1.8.0: Settings developer banner (Mehebub Hasan Shimul / CYBER TEAM HELP) and larger bottom navigation text with hover/focus emphasis.\n'
readme_p.write_text(r,encoding='utf-8')
print('updated',len(html))
