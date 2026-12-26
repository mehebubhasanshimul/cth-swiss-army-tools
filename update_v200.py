import re,shutil
s=open('index.html').read()
css="""<style>/* v2.0.0 svg icons + super panel */
.svgWrap{background:transparent!important;border:none!important;box-shadow:none!important;display:flex;align-items:center;justify-content:center}
.card .svgIco{transition:transform .18s}.card:active .svgIco{transform:scale(1.12) rotate(-3deg)}
.superCard h4{margin:12px 0 6px;color:#4DD0E1}.histRow{background:#00E5FF10;border:1px solid #00E5FF33;border-radius:10px;padding:7px 10px;margin:5px 0;font-size:14px;word-break:break-word}
.histRow small{color:#8fd8ff}.superCard label{flex:1;min-width:130px}
#tool:fullscreen{background:#050B16;overflow:auto;padding:14px}
</style>"""
if 'v2.0.0 svg icons' not in s:
    s=s.replace('</style>',css+'</style>',1) if False else s.replace('<header>',css+'<header>',1)
overlay=open('v200_overlay.js').read()
if 'CYBER TOOL X v2.0.0 — 130 tools' not in s:
    s=s.replace('</script></html>','</script><script>\n'+overlay+'\n</script></html>')
    s+='\n<!-- CYBER TOOL X v2.0.0 130-tools unique-svg-icons daily-life super-panel -->\n'
open('index.html','w').write(s)
shutil.copy('index.html','android/app/src/main/assets/index.html')
g=open('android/app/build.gradle').read()
g=re.sub(r"versionCode \d+","versionCode 20",g);g=re.sub(r"versionName '[^']+'","versionName '2.0.0'",g)
open('android/app/build.gradle','w').write(g)
for p in ['android/app/src/main/java/com/cyberteamhelp/swissarmy/MainActivity.kt','README.md']:
    t=open(p).read();t=t.replace('1.8.2','2.0.0');open(p,'w').write(t)
r=open('README.md').read()
if 'v2.0.0:' not in r:
    r+='\nv2.0.0: 130 tools (100 + 30 daily-life), unique original SVG icon per tool, one-tool-one-app super panel (history/snapshot/copy/share/CSV export/threshold alert/calibration/fullscreen), daily home section, search/categories/favourites/recent preserved, compact glass dock preserved.\n'
    open('README.md','w').write(r)
print('done',len(s))
