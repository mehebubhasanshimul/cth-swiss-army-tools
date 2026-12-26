import pathlib, base64, re, json, collections
root = pathlib.Path.home() / "workspace/cth-swiss-army-tools"
def b64(name): return "data:image/jpeg;base64," + base64.b64encode((root/name).read_bytes()).decode()
icon, bg, sprite, neon = b64("cyber-tool-x-icon.jpg"), b64("cyber-tool-x-bg.jpg"), b64("category-icons.jpg"), b64("neon-icons.jpg")
# launcher icon as text so snapshot push carries it; gradle decodes at build
(root/"android/app/icon.jpg.b64").write_text(base64.b64encode((root/"cyber-tool-x-icon.jpg").read_bytes()).decode())

s = (root/"index.html").read_text()
# strip any previous embedded images if rerun
s = re.sub(r"data:image/jpeg;base64,[A-Za-z0-9+/=]+", "IMG", s)

css = """<style>:root{--bg:#050B16;--card:#0B1930;--cyan:#00E5FF;--blue:#1677FF;--purple:#A78BFA;--red:#FF304F}
*{box-sizing:border-box}body{margin:0;font-family:system-ui;background:var(--bg);color:#eef6ff;min-height:100dvh}
body::before{content:"";position:fixed;inset:0;background:url(__BG__) center/cover;opacity:.28;z-index:-1}
header{position:sticky;top:0;z-index:5;padding:12px 16px;display:flex;gap:12px;align-items:center;background:linear-gradient(135deg,#050B16ee,#0B1930ee);border-bottom:1px solid var(--cyan);box-shadow:0 0 24px #00E5FF33}
header img{width:54px;height:54px;border-radius:14px;border:1px solid var(--cyan);box-shadow:0 0 16px #00E5FF66}
h1{margin:0;font-size:25px;letter-spacing:.5px}h1 .x{color:var(--red);text-shadow:0 0 14px var(--red)}h1 .cy{color:var(--cyan)}
.sub{opacity:.85;font-size:12px}main{padding:14px 14px 92px}
.hero{height:300px;border-radius:24px;background:linear-gradient(180deg,transparent 45%,#050B16e6),url(__BG__) center 22%/cover;border:1px solid var(--cyan);box-shadow:0 0 28px #1677FF55;display:flex;align-items:end;padding:18px;margin-bottom:14px}
.hero b{font-size:23px}.hero small{color:var(--cyan)}
.cats{display:grid;grid-template-columns:repeat(4,1fr);gap:9px;margin:12px 0}
.catCard{background:#0B1930d9;border:1px solid #00E5FF55;border-radius:18px;padding:10px 4px;text-align:center;font-size:12px;box-shadow:0 0 12px #1677FF33}
.catIcon{width:52px;height:52px;margin:0 auto 6px;border-radius:14px;background-image:url(__SPRITE__);background-size:400% 400%;border:1px solid #00E5FF88}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}
.card{background:#0B1930d9;border:1px solid #00E5FF44;border-radius:18px;padding:14px;min-height:112px;box-shadow:0 0 14px #1677FF2b}
.card .catIcon{width:46px;height:46px;margin:0 0 8px}.card b{display:block}.card small{color:var(--purple)}
.tabs{position:fixed;bottom:0;left:0;right:0;display:flex;overflow:auto;background:#050B16f2;padding:8px;gap:6px;border-top:1px solid #00E5FF55;z-index:6}
.tabs button,.btn{background:#0B1930;color:white;border:1px solid var(--cyan);border-radius:999px;padding:10px 14px;white-space:nowrap}
.tabs .on{background:linear-gradient(90deg,var(--blue),var(--cyan));color:#02101f;font-weight:700}
input,select,textarea{width:100%;padding:13px;border-radius:12px;border:1px solid #00E5FF66;background:#0B1930;color:white;margin:6px 0}
canvas{width:100%;height:260px;background:#050B16;border:1px solid #00E5FF44;border-radius:16px}
.big{font-size:34px;font-weight:800;text-align:center;padding:24px;color:var(--cyan)}
.note{opacity:.88;line-height:1.6}.screen{display:none}.screen.on{display:block}.row{display:flex;gap:8px;flex-wrap:wrap}
.neon{width:100%;border-radius:18px;border:1px solid var(--purple);margin:10px 0}
</style>"""
s = re.sub(r"<style>.*?</style>", css, s, count=1, flags=re.S)
s = s.replace("<title>CTH Swiss Army Tools</title>", "<title>CYBER TOOL X</title>")
s = re.sub(r"<header>.*?</header>",
  f'<header><img src="{icon}" alt="CYBER TOOL X"><div><h1><span class="cy">CYBER TOOL</span> <span class="x">X</span></h1>'
  '<div class="sub">v1.2.0 • ONE APP. 100+ POWERFUL TOOLS. • CYBER TEAM HELP</div></div></header>', s, count=1, flags=re.S)
# hero + category strip
cats_html = """<div class="hero"><div><b>এক অ্যাপে ১০০ টুল</b><br><small>Sensor • Signal • Audio • Camera • SDR</small></div></div>
<div class="cats" id="catStrip"></div>"""
s = re.sub(r'<div class="hero">.*?</div>', cats_html, s, count=1, flags=re.S)
# settings neon image + palette themes
s = s.replace('<section id="settings" class="screen"><h2>⚙️ Settings</h2>',
  f'<section id="settings" class="screen"><h2>⚙️ Settings</h2><img class="neon" src="{neon}" alt="CYBER TOOL X neon icons">')
s = s.replace('value="#07101f">Midnight', 'value="#050B16">CYBER TOOL X')
s = s.replace('value="#052e16">Hacker Green', 'value="#0B1930">Deep Card')
s = s.replace('value="#2e1065">Royal Purple', 'value="#1b1035">Neon Purple')
# update popup palette
s = s.replace("background:linear-gradient(160deg,#0b2a4a,#14532d);border:1px solid #22c55e88",
              "background:linear-gradient(160deg,#0B1930,#050B16);border:1px solid #00E5FF")
s = s.replace("box-shadow:0 0 40px #22c55e55", "box-shadow:0 0 40px #00E5FF55")
s = s.replace("background:linear-gradient(90deg,#22c55e,#38bdf8)", "background:linear-gradient(90deg,#1677FF,#00E5FF)")
# canvas/draw colours
s = s.replace("'#22c55e'", "'#00E5FF'").replace("'#020617'", "'#050B16'")
s = s.replace("CTH Swiss Army Tools", "CYBER TOOL X")
s = s.replace("v1.1.0", "v1.2.0")
# category icon positions + strip + card icon
pos_js = """
const CATPOS={'সেন্সর':'0% 0%','সিগন্যাল':'33.333% 0%','আওয়াজ':'66.666% 0%','মাপজোক':'100% 0%','ক্যামেরা':'0% 33.333%','হিসাব':'33.333% 33.333%','অন্যান্য':'100% 66.666%','অ্যাডভান্সড':'66.666% 100%'};
catStrip.innerHTML=Object.keys(CATPOS).map(c=>`<div class="catCard" onclick="setCat('${c}')"><div class="catIcon" style="background-position:${CATPOS[c]}"></div>${c}</div>`).join('');
"""
s = s.replace("tabs.innerHTML=", pos_js + "tabs.innerHTML=", 1)
s = s.replace("""<span style="font-size:28px">${t.icon}</span>""",
              """<div class="catIcon" style="background-position:${CATPOS[t.cat]||'0% 0%'}"></div>""")
# active tab highlight
s = s.replace("function setCat(c){cat=c;",
  "function setCat(c){cat=c;document.querySelectorAll('.tabs button').forEach(b=>b.classList.toggle('on',b.textContent==c));")
s = s.replace("__BG__", bg).replace("__SPRITE__", sprite)
(root/"index.html").write_text(s)
(root/"android/app/src/main/assets/index.html").write_text(s)

# Android rename + version (package/applicationId unchanged -> in-place update)
mf = root/"android/app/src/main/AndroidManifest.xml"; t=mf.read_text()
mf.write_text(t.replace('android:label="CTH Swiss Army Tools"','android:label="CYBER TOOL X"'))
g = root/"android/app/build.gradle"; t=g.read_text()
t = t.replace("versionCode 2","versionCode 3").replace("versionName '1.1.0'","versionName '1.2.0'")
if "ic_launcher_img" not in t:
    t = t.replace("// Stable signing:",
      """// Launcher icon from uploaded CYBER TOOL X artwork (base64 text, decoded at build)
def iconFile = file('src/main/res/drawable-nodpi/ic_launcher_img.jpg')
iconFile.parentFile.mkdirs()
iconFile.bytes = file('icon.jpg.b64').text.replaceAll(/\\s/, '').decodeBase64()
// Stable signing:""")
g.write_text(t)
for name in ("ic_launcher.xml","ic_launcher_round.xml"):
    p = root/f"android/app/src/main/res/mipmap-anydpi-v26/{name}"; t=p.read_text()
    p.write_text(t.replace("@drawable/ic_launcher_foreground","@drawable/ic_launcher_img"))
(root/"android/app/src/main/res/values/colors.xml").write_text(
 '<resources><color name="ic_bg">#050B16</color><color name="cyan">#00E5FF</color><color name="blue">#1677FF</color><color name="purple">#A78BFA</color><color name="red">#FF304F</color></resources>\n')
(root/"android/app/src/main/res/values/themes.xml").write_text(
 '<resources><style name="Theme.CTH" parent="Theme.AppCompat.NoActionBar"><item name="android:windowBackground">#050B16</item><item name="android:statusBarColor">#050B16</item><item name="android:navigationBarColor">#050B16</item></style></resources>\n')
kt = root/"android/app/src/main/java/com/cyberteamhelp/swissarmy/MainActivity.kt"
kt.write_text(kt.read_text().replace('"1.1.0"','"1.2.0"').replace("cth-swiss-army-update.apk","cyber-tool-x-update.apk"))

# README with full 100 names
m = re.search(r"const TOOLS=(\[.*?\]);", s, re.S); tools=json.loads(m.group(1))
assert len(tools)==100, len(tools)
order = list(dict.fromkeys(t["cat"] for t in tools))
lines = ["# CYBER TOOL X","",
 "ONE APP. 100+ POWERFUL TOOLS. — powered by CYBER TEAM HELP.",
 "Developer: MEHEBUB HASAN SHIMUL - CYBER TEAM HELP","",
 "Version: 1.2.0 (in-app update popup: newer version only, in-place update, no uninstall).",
 "Package stays `com.cyberteamhelp.swissarmy` so v1.1.0 updates in place.","",
 "## Design",
 "- Background: `#050B16`","- Card: `#0B1930`","- Neon Cyan: `#00E5FF`",
 "- Electric Blue: `#1677FF`","- Purple: `#A78BFA`","- Red Accent: `#FF304F`",
 "- App icon, home background and category icons use the CYBER TOOL X artwork.","",
 f"## All 100 tools ({len(tools)})"]
n=0
for c in order:
    names=[t["name"] for t in tools if t["cat"]==c]
    lines += ["", f"### {c} ({len(names)})"]
    for name in names:
        n+=1; lines.append(f"{n}. {name}")
lines += ["","## Honest limits",
 "- RTL-SDR Waterfall / ADS-B live need an OTG RTL-SDR dongle; without it a clearly labelled demo waterfall is shown.",
 "- SSTV / APRS full decode needs clean radio audio; the app shows live audio spectrum preparation.",
 "- Sensors/hardware missing on a phone show unavailable — never fake live data.",
 "- Simulations are always labelled demo/simulation.","",
 "## Build",
 "Workflow file: `.github/workflows/build-apk.yml` in GitHub repo `cth-swiss-army-tools`.",
 "Push to `main` builds the APK and publishes it to the GitHub Release for the version in `android/app/build.gradle`.",""]
(root/"README.md").write_text("\n".join(lines))
print("tools",len(tools),collections.Counter(t["cat"] for t in tools))
print("index bytes",len(s.encode()))
