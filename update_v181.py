#!/usr/bin/env python3
"""CYBER TOOL X v1.8.1 — fullscreen two-row bottom nav, bigger buttons/text, no clipping."""
import pathlib,re
ROOT=pathlib.Path(__file__).parent
html_p=ROOT/'index.html'; asset_p=ROOT/'android/app/src/main/assets/index.html'
gradle_p=ROOT/'android/app/build.gradle'; kt_p=ROOT/'android/app/src/main/java/com/cyberteamhelp/swissarmy/MainActivity.kt'; readme_p=ROOT/'README.md'
html=html_p.read_text(encoding='utf-8')
assert 'v1.8.1 fullscreen-nav' not in html
css="""
 /* v1.8.1 fullscreen-nav: two rows, all 10 buttons visible, no clipping */
 html,body{width:100%;max-width:100%;overflow-x:hidden}
 main{width:100%;max-width:760px;margin:0 auto;padding-bottom:calc(168px + env(safe-area-inset-bottom))}
 .tabs{left:0;right:0;bottom:0;width:100%;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:7px;overflow:visible;padding:10px 8px calc(10px + env(safe-area-inset-bottom));background:linear-gradient(180deg,#0B1930f2,#050B16fc);backdrop-filter:blur(16px);border-top:1px solid #00E5FF88;border-radius:24px 24px 0 0;box-shadow:0 -10px 34px #00E5FF33}
 .tabs button{width:100%;min-width:0;min-height:58px;padding:10px 2px;border-radius:18px;font-size:clamp(16px,4.6vw,19px);line-height:1.2;font-weight:800;white-space:normal;overflow-wrap:anywhere;letter-spacing:-.2px}
 .tabs button:nth-child(9),.tabs button:nth-child(10){font-size:clamp(14px,4vw,17px)}
 .tabs button:hover,.tabs button:focus-visible{font-size:clamp(17px,4.9vw,20px);transform:translateY(-3px)}
 .tabs button:nth-child(9):hover,.tabs button:nth-child(10):hover{font-size:clamp(15px,4.2vw,18px)}
 .tabs .on{font-size:clamp(17px,4.9vw,20px)}
 .tabs .on:nth-child(9),.tabs .on:nth-child(10){font-size:clamp(15px,4.2vw,18px)}
 @media (min-width:700px){.tabs{grid-template-columns:repeat(10,minmax(0,1fr));max-width:1100px;margin:0 auto;border-radius:24px 24px 0 0}main{padding-bottom:112px}}
"""
html=html.replace('</style>',css+'</style>',1)
html=html.replace('v1.8.0 • ONE APP','v1.8.1 • ONE APP').replace('CYBER TOOL X v1.8.0','CYBER TOOL X v1.8.1')
html += '\n<!-- CYBER TOOL X v1.8.1 fullscreen-nav no-clipping -->'
html_p.write_text(html,encoding='utf-8'); asset_p.write_text(html,encoding='utf-8')
g=gradle_p.read_text(); assert 'versionCode 10' in g
gradle_p.write_text(g.replace('versionCode 10','versionCode 11').replace("versionName '1.8.0'","versionName '1.8.1'"))
kt=kt_p.read_text(); kt_p.write_text(kt.replace('"1.8.0"','"1.8.1"'))
r=readme_p.read_text(encoding='utf-8'); r=re.sub(r'Version: [0-9.]+','Version: 1.8.1',r,count=1)
if 'fullscreen two-row' not in r: r+='\nv1.8.1: fullscreen two-row bottom navigation — all 10 category buttons visible with larger text, no horizontal clipping.\n'
readme_p.write_text(r,encoding='utf-8')
print('v1.8.1',len(html))
