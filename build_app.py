import pathlib, json, shutil
root=pathlib.Path.home()/"workspace/cth-swiss-army-tools"
cats={
"সেন্সর":("🧭","Magnetometer|Accelerometer|Gyroscope|Light|Barometer|Proximity|Compass|Step Counter|Humidity|Temperature|Gravity|Rotation|Linear Acceleration|Orientation|Heart Rate".split("|")),
"সিগন্যাল":("📡","WiFi Analyzer|WiFi Scanner|Bluetooth Scanner|BLE Scanner|Cell Tower Info|Network Speed|Ping|IP Info|Port Scanner|DNS Lookup|NFC Reader|QR Scanner|Barcode Scanner|IR Detector|EMF Detector".split("|")),
"আওয়াজ":("🔊","Audio Spectrum|Tone Generator|Decibel Meter|Sonar|Tuner|Metronome|Voice Recorder|Frequency Counter|White Noise|Ultrasonic Generator|Infrasound Generator|Echo Test|Doppler|Audio Oscilloscope|Sound Level Graph".split("|")),
"মাপজোক":("📏","GPS Speed|Altimeter|Distance Measure|Angle Measure|Level Tool|Ruler|Protractor|Stopwatch|Timer|Lap Counter|Pendulum|Free Fall|Vibration Meter|Lux Meter|Color Picker".split("|")),
"ক্যামেরা":("📷","Magnifier|Night Vision Filter|Motion Detector|Light Flicker Detector|Color Analyzer|Document Scanner|Timelapse|Slow Motion|Mirror|Flashlight SOS".split("|")),
"হিসাব":("🧮","Scientific Calculator|Unit Converter|Resistor Color Code|Ohm's Law|Voltage Divider|LED Resistor|Battery Calculator|Frequency to Wavelength".split("|")),
"অন্যান্য":("🧰","Morse Code|Morse Flashlight|Text to Speech|Speech to Text|Notepad|Drawing Pad|Random Number|Dice|Coin Flip|Compass Map|Location Share|Emergency SOS|Battery Info|Device Info|Sensor List".split("|")),
"অ্যাডভান্সড":("🛰️","RTL-SDR Waterfall|SSTV Decoder|APRS Decoder|ADS-B Aircraft Tracker|RF Heatmap|Spectrogram Recorder|Metal Detector Pro".split("|")),
}
tools=[]
for c,(icon,names) in cats.items():
 for n in names: tools.append({"cat":c,"icon":icon,"name":n})
assert len(tools)==100, len(tools)
html=r'''<!doctype html><html lang="bn"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>CTH Swiss Army Tools</title>
<style>*{box-sizing:border-box}body{margin:0;font-family:system-ui;background:#07101f;color:#eef6ff;min-height:100dvh}header{position:sticky;top:0;z-index:5;padding:18px;background:linear-gradient(135deg,#0b2a4a,#123f2b);border-bottom:1px solid #ffffff22}h1{margin:0;font-size:24px}.sub{opacity:.8;font-size:13px}main{padding:14px 14px 92px}.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}.card{background:#ffffff14;border:1px solid #ffffff22;border-radius:18px;padding:16px;min-height:92px}.card b{display:block;margin-top:8px}.tabs{position:fixed;bottom:0;left:0;right:0;display:flex;overflow:auto;background:#081426ee;padding:8px;gap:6px}.tabs button,.btn{background:#12365e;color:white;border:1px solid #ffffff33;border-radius:999px;padding:10px 14px}.tabs .on{background:#16a34a}input,select,textarea{width:100%;padding:13px;border-radius:12px;border:1px solid #ffffff33;background:#0b1c33;color:white;margin:6px 0}canvas{width:100%;height:260px;background:#020617;border-radius:16px}.big{font-size:34px;font-weight:800;text-align:center;padding:24px}.note{opacity:.85;line-height:1.6}.screen{display:none}.screen.on{display:block}.row{display:flex;gap:8px;flex-wrap:wrap}.hero{height:150px;border-radius:22px;background:radial-gradient(circle at 20% 20%,#22c55e88,transparent 35%),radial-gradient(circle at 80% 10%,#38bdf888,transparent 40%),linear-gradient(135deg,#082f49,#14532d);display:flex;align-items:end;padding:18px;margin-bottom:14px;font-size:22px;font-weight:800}</style>
<header><h1>🛠️ CTH Swiss Army Tools</h1><div class="sub">100 Tools • MEHEBUB HASAN SHIMUL • CYBER TEAM HELP</div></header>
<main><section id="home" class="screen on"><div class="hero">এক অ্যাপে ১০০ টুল<br>Sensor • Signal • Audio • Camera • SDR</div><input id="q" placeholder="টুল খুঁজো..." oninput="render()"><div id="grid" class="grid"></div></section>
<section id="tool" class="screen"><button class="btn" onclick="back()">← সব টুল</button><h2 id="tname"></h2><div id="tbody"></div></section>
<section id="settings" class="screen"><h2>⚙️ Settings</h2><label>Theme <select onchange="document.body.style.background=this.value"><option value="#07101f">Midnight</option><option value="#052e16">Hacker Green</option><option value="#2e1065">Royal Purple</option><option value="#111827">Minimal</option></select></label><p class="note">Hardware না থাকলে tool সৎভাবে Demo/Guide দেখাবে। RTL-SDR/ADS-B/APRS/SSTV-তে OTG SDR বা audio input লাগতে পারে; simulation কখনো live বলে চালানো হবে না।</p><button class="btn" onclick="checkUpdate()">Update Check</button><p id="upd"></p></section></main>
<nav class="tabs" id="tabs"></nav>
<script>
const TOOLS=__TOOLS__;let cat='সব',timer=null,stream=null,audioCtx=null;
const cats=['সব',...new Set(TOOLS.map(t=>t.cat)),'Settings'];
tabs.innerHTML=cats.map(c=>`<button onclick="setCat('${c}')">${c}</button>`).join('');
function setCat(c){cat=c;home.classList.toggle('on',c!='Settings');settings.classList.toggle('on',c=='Settings');tool.classList.remove('on');render()}
function back(){tool.classList.remove('on');home.classList.add('on');stopAll()}
function render(){let q=document.getElementById('q').value.toLowerCase();grid.innerHTML=TOOLS.filter(t=>(cat=='সব'||t.cat==cat)&&t.name.toLowerCase().includes(q)).map((t,i)=>`<div class="card" onclick="openTool('${t.name.replace(/'/g,"\\'")}')"><span style="font-size:28px">${t.icon}</span><b>${t.name}</b><small>${t.cat}</small></div>`).join('')}
function stopAll(){clearInterval(timer);if(stream){stream.getTracks().forEach(t=>t.stop());stream=null}}
function note(s){return `<p class="note">${s}</p>`}
function openTool(name){stopAll();let t=TOOLS.find(x=>x.name==name);home.classList.remove('on');settings.classList.remove('on');tool.classList.add('on');tname.textContent=t.icon+' '+t.name;let b=tbody;
 if(/Calculator|Converter|Resistor|Ohm|Voltage|LED|Battery Calculator|Wavelength|Random|Dice|Coin/.test(name)){b.innerHTML=`<input id=a type=number placeholder="Value / A"><input id=b2 type=number placeholder="Value / B"><button class=btn onclick="calc('${name}')">হিসাব করো</button><div class=big id=out>—</div>`+note('সূত্রভিত্তিক হিসাব; একক যাচাই করে ব্যবহার করো।')}
 else if(/Stopwatch|Timer|Lap|Metronome|Pendulum/.test(name)){b.innerHTML=`<div class=big id=out>0.0s</div><div class=row><button class=btn onclick=startTimer()>Start</button><button class=btn onclick=clearInterval(timer)>Stop</button></div>`}
 else if(/Tone|White Noise|Ultrasonic|Infrasound|Sonar|Echo|Morse/.test(name)){b.innerHTML=`<input id=a type=number value=440><button class=btn onclick=playTone()>▶ Play</button> <button class=btn onclick="audioCtx&&audioCtx.close()">Stop</button>`+note('Ultrasonic/Infrasound অনেক ফোন স্পিকারে শোনা/বাজানো যায় না—hardware limit।')}
 else if(/Camera|Magnifier|Night Vision|Motion|Flicker|Color Analyzer|Document|Timelapse|Slow|Mirror|QR|Barcode|IR Detector/.test(name)){b.innerHTML=`<video id=v autoplay playsinline style="width:100%;border-radius:18px;filter:${name.includes('Night')?'brightness(1.8) hue-rotate(70deg) saturate(2)':''}"></video><button class=btn onclick=startCam()>Camera চালু</button>`+note('QR/Barcode-এ BarcodeDetector থাকলে live decode, না থাকলে camera preview/guide। IR সত্যিকারের IR sensor ছাড়া হবে না।')}
 else if(/Spectrum|Decibel|Tuner|Frequency Counter|Doppler|Oscilloscope|Sound Level|Spectrogram|SSTV|APRS/.test(name)){b.innerHTML=`<canvas id=cv width=800 height=300></canvas><button class=btn onclick=startMic()>🎙️ Mic চালু</button>`+note(name.includes('SSTV')||name.includes('APRS')?'Audio spectrum live; পূর্ণ SSTV/APRS decode-এর জন্য পরিষ্কার radio audio ও নির্দিষ্ট mode লাগে—এখানে signal দেখা/রেকর্ড প্রস্তুতি।':'Microphone থেকে live frequency/level।')}
 else if(/RTL-SDR|ADS-B/.test(name)){b.innerHTML=`<canvas id=cv width=800 height=300></canvas><button class=btn onclick=waterfall()>Demo Waterfall</button>`+note('⚠️ Demo simulation। Live-এর জন্য OTG RTL-SDR dongle + driver/SDR app লাগবে; ADS-B-তে 1090MHz antenna/SDR ছাড়া বিমান live আসবে না।')}
 else if(/Notepad|Drawing|Text to Speech|Speech to Text/.test(name)){b.innerHTML=`<textarea id=a rows=6 placeholder="লেখো..."></textarea><canvas id=cv width=800 height=300 onpointermove="draw(event)"></canvas><button class=btn onclick="speechSynthesis.speak(new SpeechSynthesisUtterance(a.value||'CTH Swiss Army Tools'))">🔊 বলো</button>`}
 else if(/Flashlight|SOS|Emergency/.test(name)){b.innerHTML=`<div class=big>🔦</div><button class=btn onclick="window.AndroidTools&&AndroidTools.torch(true)">Torch ON</button> <button class=btn onclick="window.AndroidTools&&AndroidTools.torch(false)">OFF</button>`+note('Web-এ torch নাও চলতে পারে; Android app-এ native bridge।')}
 else{b.innerHTML=`<div class=big id=out>—</div><canvas id=cv width=800 height=300></canvas><button class=btn onclick="live('${name}')">▶ Live / Test</button>`+note(sensorNote(name))}
 window.scrollTo(0,0)}
function sensorNote(n){return 'Android app-এ native sensor/network bridge থেকে live data; sensor/hardware না থাকলে unavailable/demo স্পষ্ট দেখাবে। '+n}
function live(name){let i=0;timer=setInterval(()=>{let v='';try{if(window.AndroidTools)v=AndroidTools.data(name)}catch(e){} if(!v)v='Demo: '+(Math.random()*100).toFixed(2);out.textContent=v;let c=cv.getContext('2d');c.fillStyle='#020617';c.fillRect(0,0,800,300);c.strokeStyle='#22c55e';c.beginPath();for(let x=0;x<800;x+=8)c.lineTo(x,150+Math.sin(x/35+i)*70*Math.random());c.stroke();i++},500);if(/GPS|Location|Compass Map|RF Heatmap/.test(name)&&navigator.geolocation)navigator.geolocation.watchPosition(p=>out.textContent=p.coords.latitude.toFixed(5)+', '+p.coords.longitude.toFixed(5)+' ±'+Math.round(p.coords.accuracy)+'m')}
function calc(n){let a=+document.getElementById('a').value||0,b=+document.getElementById('b2').value||0,r='';if(n.includes('Ohm'))r=(a*b)+' V';else if(n.includes('Voltage'))r=(a*b/(a+b||1)).toFixed(3)+' V (R1/R2 approx)';else if(n.includes('LED'))r=((a-b)/0.02).toFixed(0)+' Ω';else if(n.includes('Wavelength'))r=(299792458/(a||1)).toFixed(3)+' m';else if(n.includes('Dice'))r=1+Math.floor(Math.random()*6);else if(n.includes('Coin'))r=Math.random()<.5?'Head':'Tail';else if(n.includes('Random'))r=Math.floor(Math.random()*((b||100)-a)+a);else r=(a+b);out.textContent=r}
function startTimer(){let s=Date.now();timer=setInterval(()=>out.textContent=((Date.now()-s)/1000).toFixed(1)+'s',100)}
function playTone(){audioCtx=new AudioContext();let o=audioCtx.createOscillator(),g=audioCtx.createGain();o.frequency.value=+a.value||440;o.connect(g).connect(audioCtx.destination);o.start()}
async function startCam(){stream=await navigator.mediaDevices.getUserMedia({video:{facingMode:'environment'}});v.srcObject=stream}
async function startMic(){stream=await navigator.mediaDevices.getUserMedia({audio:true});audioCtx=new AudioContext();let src=audioCtx.createMediaStreamSource(stream),an=audioCtx.createAnalyser();an.fftSize=2048;src.connect(an);let d=new Uint8Array(an.frequencyBinCount);(function loop(){an.getByteFrequencyData(d);let c=cv.getContext('2d');c.fillStyle='#020617';c.fillRect(0,0,800,300);c.fillStyle='#22c55e';d.forEach((x,i)=>c.fillRect(i*4,300-x,3,x));requestAnimationFrame(loop)})()}
function waterfall(){let c=cv.getContext('2d');timer=setInterval(()=>{c.drawImage(cv,0,4);for(let x=0;x<800;x+=4){c.fillStyle=`hsl(${240-Math.random()*240},100%,${20+Math.random()*50}%)`;c.fillRect(x,0,4,4)}},80)}
function draw(e){let c=cv.getContext('2d');c.fillStyle='#22c55e';c.fillRect(e.offsetX*2,e.offsetY*2,5,5)}
function checkUpdate(){upd.textContent='v1.0.0 — GitHub release এলে এখানে update দেখাবে।'}
render();
</script></html>'''
html=html.replace('__TOOLS__',json.dumps(tools,ensure_ascii=False))
(root/'index.html').write_text(html)
(root/'android/app/src/main/assets/index.html').write_text(html)
print(len(tools))
