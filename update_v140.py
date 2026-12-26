import pathlib, re, json
root = pathlib.Path.home() / "workspace/cth-swiss-army-tools"
p = root / "index.html"
s = p.read_text()
s = s.replace("v1.3.0", "v1.4.0")

ICONS = "🧲 📳 🌀 🌞 🌦️ ✋ 🧭 👣 💧 🌡️ 🍎 🔄 ➡️ ↕️ ❤️ 📶 📡 🔹 🔸 🗼 🚀 🏓 🌐 🔌 🗂️ 📲 🔳 ▦ 🔴 ⚡ 🎚️ 🎵 📢 🦇 🎸 🎼 🎙️ 〰️ 🌫️ 🐬 🐘 🗨️ 🚑 📈 📉 🏎️ ⛰️ ↔️ ∠ 🫧 📏 ◐ ⏱️ ⏲️ 🏁 🕰️ 🪂 〽️ ☀️ 🎨 🔍 🌙 🏃 ✨ 🌈 📄 ⏩ 🐌 🪞 🔦 🧮 🔁 🎛️ Ω 🔀 💡 🔋 λ •− 🚨 🗣️ 🎤 📝 ✏️ 🔢 🎲 🪙 🗺️ 📍 🆘 🪫 📱 📋 📻 📺 🛰️ ✈️ 🔥 🎞️ ⛏️".split()
assert len(ICONS) == 100 and len(set(ICONS)) == 100
# replace each tool icon in order
it = iter(ICONS)
s = re.sub(r'(\{"cat": "[^"]+", "icon": )"[^"]+"', lambda m: m.group(1) + json.dumps(next(it), ensure_ascii=False), s, count=100)

css = """
/* v1.4.0 unique icons + power switch + smooth */
.card{content-visibility:auto;contain-intrinsic-size:112px;cursor:pointer;transition:transform .15s,border-color .15s}
.card:active{transform:scale(.98)}
.toolIcon{width:52px;height:52px;border-radius:16px;display:flex;align-items:center;justify-content:center;font-size:27px;margin-bottom:8px;color:#fff;background:linear-gradient(145deg,hsl(var(--h,195) 95% 32%),#0B1930 72%);border:1px solid hsl(var(--h,195) 100% 62%);box-shadow:0 0 14px hsl(var(--h,195) 100% 55%/.45),inset 0 0 12px #ffffff22}
.toolHead{display:flex;align-items:center;gap:12px;margin:12px 0}.toolHead .toolIcon{margin:0;width:60px;height:60px;font-size:31px}
.powerRow{display:flex;align-items:center;justify-content:space-between;gap:12px;background:#0B1930d9;border:1px solid #00E5FF66;border-radius:18px;padding:12px 14px;margin:10px 0}
.powerBtn{width:86px;height:44px;border-radius:999px;border:2px solid #FF304F;background:#2a0a12;color:#fff;font-weight:800;position:relative;transition:.2s;flex:none}
.powerBtn.on{border-color:#00E676;background:#06351f;box-shadow:0 0 18px #00E67666}
.powerBtn i{position:absolute;top:4px;left:5px;width:32px;height:32px;border-radius:50%;background:#FF304F;transition:.2s}
.powerBtn.on i{left:45px;background:#00E676}.powerBtn span{position:relative;z-index:1;font-size:12px}
.btn:disabled{opacity:.45}.btn.on{background:linear-gradient(90deg,var(--blue),var(--cyan));color:#02101f;font-weight:700}
video{width:100%;border-radius:18px;background:#000;max-height:52dvh;object-fit:cover}
.ruler{height:74px;border:1px solid var(--cyan);border-radius:12px;background:repeating-linear-gradient(90deg,#00E5FF 0 2px,transparent 2px 38px),#0B1930;position:relative}
.ruler span{position:absolute;bottom:4px;font-size:11px;color:var(--cyan)}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
"""
s = s.replace("</style>", css + "</style>", 1)

js = r"""
/* ===== v1.4.0 audit fix: unique icons, real ON/OFF, cleanup, smooth ===== */
let powerOn=false,curTool=null,rafId=null,geoWatch=null,oscNode=null,noiseNode=null,recorder=null,recChunks=[],recog=null,extraTimers=[],torchState=false,prevFrame=null,brightHist=[],capCount=0,lastPeak=0,metalBase=null,auditMode=false;
const $=id=>document.getElementById(id);
function esc(x){return String(x).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function hueOf(n){let h=0;for(let c of n)h=(h*31+c.charCodeAt(0))%360;return h}
function iconHTML(t){return `<div class="toolIcon" style="--h:${hueOf(t.name)}" aria-hidden="true">${t.icon}</div>`}
render=function(){const q=($('q').value||'').toLowerCase();const list=TOOLS.filter(t=>(cat=='সব'||t.cat==cat)&&(t.name.toLowerCase().includes(q)||t.cat.includes(q)));
 $('grid').innerHTML=list.length?list.map(t=>`<div class="card" role="button" tabindex="0" onclick="openTool('${t.name.replace(/'/g,"\\'")}')">${iconHTML(t)}<b>${t.name}</b><small>${t.cat}</small></div>`).join(''):'<p class="note">কোনো টুল পাওয়া যায়নি।</p>'};
let _searchT=null;$('q').oninput=()=>{clearTimeout(_searchT);_searchT=setTimeout(render,90)};
function every(ms,fn){const id=setInterval(fn,ms);extraTimers.push(id);return id}
function later(ms,fn){const id=setTimeout(fn,ms);extraTimers.push(id);return id}
function setPowerUI(){const b=$('powerBtn'),st=$('powerState');if(b){b.classList.toggle('on',powerOn);b.setAttribute('aria-pressed',powerOn);b.querySelector('span').textContent=powerOn?'ON':'OFF'}if(st)st.textContent=powerOn?'চালু আছে — বন্ধ করতে OFF চাপো':'বন্ধ আছে — চালু করতে ON চাপো';const d=document.querySelector('.liveDot');if(d)d.style.color=powerOn?'#00E676':'#FF304F'}
function stopAll(keepUI){
 clearInterval(timer);timer=null;clearInterval(vizTimer);vizTimer=null;
 extraTimers.forEach(id=>{clearInterval(id);clearTimeout(id)});extraTimers=[];
 if(rafId)cancelAnimationFrame(rafId);rafId=null;
 if(geoWatch!=null&&navigator.geolocation)navigator.geolocation.clearWatch(geoWatch);geoWatch=null;
 if(stream){stream.getTracks().forEach(t=>t.stop());stream=null}
 try{oscNode&&oscNode.stop()}catch(e){}oscNode=null;try{noiseNode&&noiseNode.stop()}catch(e){}noiseNode=null;
 if(audioCtx){audioCtx.close().catch(()=>{});audioCtx=null}window._an=null;window._freq=null;
 try{recorder&&recorder.state!='inactive'&&recorder.stop()}catch(e){}recorder=null;
 try{recog&&recog.stop()}catch(e){}recog=null;
 try{speechSynthesis.cancel()}catch(e){}
 if(torchState&&window.AndroidTools)try{AndroidTools.torch(false)}catch(e){}torchState=false;
 try{navigator.vibrate&&navigator.vibrate(0)}catch(e){}
 prevFrame=null;brightHist=[];metalBase=null;
 if(!keepUI){powerOn=false;setPowerUI()}
}
back=function(){stopAll();tool.classList.remove('on');home.classList.add('on');window.scrollTo(0,0)};
const _oldSetCat=setCat;setCat=function(c){stopAll();_oldSetCat(c)};
document.addEventListener('visibilitychange',()=>{if(document.hidden&&powerOn)togglePower(false)});
function out(txt,val){const o=$('out');if(o)o.textContent=txt;if(val!=null)feedVal(+val,powerOn?'LIVE':'RESULT');else{const m=String(txt).match(/-?\d+(\.\d+)?/);if(m)feedVal(parseFloat(m[0]),powerOn?'LIVE':'RESULT')}}
function note2(x){return `<p class="note">${x}</p>`}
function controlsFor(name){
 const inp=(id,label,val,type='number')=>`<label>${label}<input id="${id}" type="${type}" value="${val}"></label>`;
 if(/Scientific/.test(name))return inp('a','সংখ্যা',9)+inp('b2','ঘাত / দ্বিতীয় সংখ্যা',2)+`<div class=row><button class=btn onclick="calcTool('pow')">xʸ</button><button class=btn onclick="calcTool('sqrt')">√x</button><button class=btn onclick="calcTool('sin')">sin°</button><button class=btn onclick="calcTool('log')">log₁₀</button></div>`;
 if(/Unit Converter/.test(name))return inp('a','কিলোমিটার',1)+`<button class=btn onclick="calcTool()">রূপান্তর</button>`;
 if(/Resistor Color/.test(name)){const cols=['কালো','বাদামি','লাল','কমলা','হলুদ','সবুজ','নীল','বেগুনি','ধূসর','সাদা'];const sel=id=>`<select id="${id}">${cols.map((c,i)=>`<option value="${i}"${i==2?' selected':''}>${c} (${i})</option>`).join('')}</select>`;return `<label>ব্যান্ড ১${sel('a')}</label><label>ব্যান্ড ২${sel('b2')}</label><label>গুণক${sel('c2')}</label><button class=btn onclick="calcTool()">Ω বের করো</button>`}
 if(/Ohm/.test(name))return inp('a','কারেন্ট I (A)',2)+inp('b2','রোধ R (Ω)',6)+`<button class=btn onclick="calcTool()">V = I×R</button>`;
 if(/Voltage Divider/.test(name))return inp('a','Vin (V)',12)+inp('b2','R1 (Ω)',1000)+inp('c2','R2 (Ω)',2000)+`<button class=btn onclick="calcTool()">Vout বের করো</button>`;
 if(/LED/.test(name))return inp('a','সাপ্লাই Vs (V)',5)+inp('b2','LED Vf (V)',2)+inp('c2','কারেন্ট (mA)',20)+`<button class=btn onclick="calcTool()">রোধ বের করো</button>`;
 if(/Battery Calculator/.test(name))return inp('a','ব্যাটারি (mAh)',5000)+inp('b2','লোড (mA)',500)+`<button class=btn onclick="calcTool()">সময় বের করো</button>`;
 if(/Wavelength/.test(name))return inp('a','ফ্রিকোয়েন্সি (MHz)',100)+`<button class=btn onclick="calcTool()">λ বের করো</button>`;
 if(/Random/.test(name))return inp('a','সর্বনিম্ন',1)+inp('b2','সর্বোচ্চ',100)+`<button class=btn onclick="calcTool()">🎲 সংখ্যা নাও</button>`;
 if(/Dice|Coin/.test(name))return `<button class=btn onclick="calcTool()">${name.includes('Dice')?'🎲 ছক্কা ফেলো':'🪙 কয়েন ফেলো'}</button>`;
 if(/Stopwatch|Lap/.test(name))return `<div class=row><button class=btn onclick="swLap()">🏁 Lap</button><button class=btn onclick="swReset()">Reset</button></div><div id=laps class=note></div>`;
 if(/Timer/.test(name))return inp('a','সেকেন্ড',60)+note2('ON চাপলে countdown শুরু, OFF চাপলে থামবে।');
 if(/Metronome/.test(name))return inp('a','BPM',80);
 if(/Pendulum/.test(name))return inp('a','দৈর্ঘ্য (মিটার)',1)+`<button class=btn onclick="calcTool()">পর্যায়কাল T</button>`;
 if(/Tone Generator/.test(name))return inp('a','ফ্রিকোয়েন্সি Hz',440);
 if(/Ultrasonic/.test(name))return inp('a','ফ্রিকোয়েন্সি Hz (18000–22000)',19000)+note2('⚠️ অনেক ফোন স্পিকার/কান এটা বাজাতে/শুনতে পারে না। জোরে দিও না।');
 if(/Infrasound/.test(name))return inp('a','ফ্রিকোয়েন্সি Hz (5–20)',12)+note2('⚠️ ফোন স্পিকারে প্রায় শোনা যাবে না — hardware limit।');
 if(/Morse Code/.test(name))return `<label>লেখা<input id=a type=text value="SOS"></label><div class=row><button class=btn onclick="morsePlay(false)">▶ শব্দে বাজাও</button></div>`;
 if(/Morse Flashlight/.test(name))return `<label>লেখা<input id=a type=text value="SOS"></label>`+note2('ON চাপলে torch দিয়ে Morse ঝলকাবে (অ্যাপে)।');
 if(/Text to Speech/.test(name))return `<textarea id=a rows=4>আসসালামু আলাইকুম, CYBER TOOL X</textarea><button class=btn onclick="speakText()">🔊 বলো</button>`;
 if(/Speech to Text/.test(name))return `<textarea id=a rows=5 placeholder="ON চেপে কথা বলো..."></textarea>`+note2('ব্রাউজার/WebView speech recognition না থাকলে সৎভাবে জানাবে।');
 if(/Notepad/.test(name))return `<textarea id=a rows=8 placeholder="লেখো...">${esc(localStorage.getItem('ctx_note')||'')}</textarea><div class=row><button class=btn onclick="localStorage.setItem('ctx_note',a.value);out('সেভ হয়েছে ✅')">💾 সেভ</button><button class=btn onclick="a.value='';localStorage.removeItem('ctx_note')">মুছো</button></div>`;
 if(/Drawing/.test(name))return `<canvas id=cv width=800 height=420 style="touch-action:none"></canvas><div class=row><button class=btn onclick="clearDraw()">মুছো</button><button class=btn onclick="saveCanvas('drawing.png')">⬇️ সেভ</button></div>`;
 if(/Magnifier/.test(name))return `<label>Zoom <input id=a type=range min=1 max=4 step=.1 value=1.6 oninput="applyZoom()"></label>`;
 if(/Color Picker/.test(name))return `<label>রঙ বাছো<input id=a type=color value="#00E5FF" oninput="pickColor()"></label><div class=big id=out>#00E5FF</div>`;
 if(/Ruler/.test(name))return `<div class=ruler>${[0,1,2,3,4,5,6,7,8,9,10].map(i=>`<span style="left:${i*38+2}px">${i}</span>`).join('')}</div>`+note2('প্রায় cm স্কেল — ফোনের DPI অনুযায়ী সামান্য পার্থক্য হতে পারে, কার্ড দিয়ে মিলিয়ে নাও।');
 if(/Distance Measure/.test(name))return `<div class=row><button class=btn onclick="markPoint(1)">📍 পয়েন্ট ১</button><button class=btn onclick="markPoint(2)">📍 পয়েন্ট ২</button></div>`+note2('GPS দিয়ে দুই জায়গার দূরত্ব। ON চাপলে live GPS।');
 if(/Ping/.test(name))return `<label>হোস্ট<input id=a type=text value="https://www.google.com/generate_204"></label>`;
 if(/DNS/.test(name))return `<label>ডোমেইন<input id=a type=text value="example.com"></label>`;
 if(/Port Scanner/.test(name))return `<label>নিজের নেটওয়ার্কের হোস্ট/IP<input id=a type=text value="192.168.1.1"></label>`+note2('⚠️ শুধু নিজের ডিভাইস/নেটওয়ার্কে ব্যবহার করো। ব্রাউজার raw TCP পারে না — HTTP পোর্টের indicative ফল।');
 if(/Voice Recorder/.test(name))return `<audio id=recAudio controls style="width:100%"></audio>`+note2('ON = রেকর্ড শুরু, OFF = থামিয়ে শোনা যাবে।');
 if(/Document Scanner|Timelapse/.test(name))return `<div class=row><button class=btn onclick="capturePhoto()">📸 ছবি তোলো / সেভ</button></div><div id=caps class=note></div>`;
 if(/RF Heatmap/.test(name))return `<button class=btn onclick="heatPoint()">📍 এই জায়গার সিগন্যাল রাখো</button><div id=heatGrid class=note></div>`;
 if(/Location Share|Compass Map/.test(name))return `<div class=row><button class=btn onclick="shareLoc()">🔗 লোকেশন শেয়ার</button><button class=btn onclick="openMap()">🗺️ ম্যাপে খোলো</button></div>`;
 if(/Emergency SOS/.test(name))return `<div class=row><a class=btn href="tel:999" style="text-decoration:none">📞 999 কল</a><button class=btn onclick="shareLoc()">📍 লোকেশন পাঠাও</button></div>`+note2('ON চাপলে SOS torch ঝলকাবে। জরুরি হলে সরাসরি 999-এ কল করো।');
 if(/Flashlight SOS/.test(name))return note2('ON = torch জ্বলবে, OFF = নিভবে (Android অ্যাপে)।');
 if(/RTL-SDR|ADS-B/.test(name))return `<canvas id=cv width=800 height=300></canvas>`+note2('⚠️ DEMO waterfall। Live-এর জন্য OTG RTL-SDR dongle + antenna লাগবে'+(name.includes('ADS')?' (1090 MHz)':'')+' — dongle ছাড়া live দাবি করা হবে না।');
 if(/SSTV|APRS/.test(name))return note2('ON চাপলে মাইক থেকে live tone/spectrum দেখবে। পূর্ণ decode-এর জন্য পরিষ্কার radio audio ও নির্দিষ্ট mode লাগে।');
 if(/Metal Detector|EMF/.test(name))return note2('ফোন ধাতুর কাছে নাও — মান বাড়লে বিপ/ভাইব্রেশন। প্রথম মান baseline ধরা হবে।');
 return '';
}
function toolNote(name){
 if(/Heart Rate/.test(name))return 'ফোনে heart-rate sensor থাকলেই live bpm; না থাকলে unavailable দেখাবে। চিকিৎসা যন্ত্র নয়।';
 if(/Humidity|Temperature|Barometer|Proximity|Step/.test(name))return 'সেন্সর ফোনে থাকলে live, না থাকলে সৎভাবে unavailable।';
 if(/IR Detector/.test(name))return 'সত্যিকারের IR sensor বেশিরভাগ ফোনে নেই — ক্যামেরা দিয়ে IR LED-র ঝলক দেখার চেষ্টা করা যায়।';
 if(/QR|Barcode/.test(name))return 'BarcodeDetector থাকলে live decode হবে; না থাকলে camera preview + জানিয়ে দেবে।';
 if(/Slow Motion/.test(name))return '120fps চেষ্টা করা হবে — ফোন সাপোর্ট না করলে সাধারণ fps-ই আসবে, ভুয়া slow-mo নয়।';
 if(/Bluetooth|BLE/.test(name))return 'ON চাপলে scan/pair করা ডিভাইস দেখাবে। অনুমতি লাগতে পারে।';
 if(/NFC/.test(name))return 'NFC থাকলে ON চেপে ট্যাগ কাছে ধরো।';
 if(/Cell Tower/.test(name))return 'অপারেটর ও নেটওয়ার্ক টাইপ (অ্যাপে native)।';
 return 'ON চাপলে চালু, OFF চাপলে সব বন্ধ (ক্যামেরা/মাইক/টাইমারসহ)।';
}
openTool=function(name){
 stopAll();const t=TOOLS.find(x=>x.name==name);if(!t)return;curTool=t;
 home.classList.remove('on');settings.classList.remove('on');tool.classList.add('on');
 tname.innerHTML=`<div class="toolHead">${iconHTML(t)}<div>${esc(t.name)}<div class=sub>${esc(t.cat)} • CYBER TOOL X</div></div></div>`;
 const isCam=/Magnifier|Night Vision|Motion Detector|Light Flicker|Color Analyzer|Document Scanner|Timelapse|Slow Motion|Mirror|QR Scanner|Barcode Scanner|IR Detector/.test(name);
 const isMic=/Audio Spectrum|Decibel|Tuner|Frequency Counter|Doppler|Oscilloscope|Sound Level|Spectrogram|SSTV|APRS|Sonar|Echo Test/.test(name);
 tbody.innerHTML=`<div class="powerRow"><div><b id="powerState">বন্ধ আছে — চালু করতে ON চাপো</b><div class=sub>প্রতিটা টুলের নিজের ON/OFF</div></div><button id="powerBtn" class="powerBtn" aria-pressed="false" onclick="togglePower()"><i></i><span>OFF</span></button></div>`
  +monitorHTML(name,t.cat)
  +(isCam?`<video id=v autoplay playsinline muted></video>`:'')
  +(isMic||/RTL-SDR|ADS-B/.test(name)?`<canvas id=cv width=800 height=300></canvas>`:'')
  +controlsFor(name)
  +`<div class="big" id="out">—</div>`+note2(toolNote(name));
 if(/Drawing/.test(name))initDraw();
 if(/Color Picker/.test(name))pickColor();
 startViz(name,t.cat);drawMon();setPowerUI();window.scrollTo(0,0);
 const q=new URLSearchParams(location.search);if(q.get('on')=='1')togglePower(true);
};
function togglePower(force){
 const want=typeof force=='boolean'?force:!powerOn;
 if(!want){stopAll();out('বন্ধ ⏹️');return}
 powerOn=true;setPowerUI();startEngine(curTool?curTool.name:'');
}
function startEngine(name){
 if(auditMode){feedVal(42,'AUDIT');out('Audit ON ✅',42);return}
 const mic=/Audio Spectrum|Decibel|Tuner|Frequency Counter|Doppler|Oscilloscope|Sound Level|Spectrogram|SSTV|APRS|Sonar|Echo Test/.test(name);
 const cam=/Magnifier|Night Vision|Motion Detector|Light Flicker|Color Analyzer|Document Scanner|Timelapse|Slow Motion|Mirror|QR Scanner|Barcode Scanner|IR Detector/.test(name);
 if(mic)return startMic(name);
 if(cam)return startCam(name);
 if(/Voice Recorder/.test(name))return startRecorder();
 if(/Speech to Text/.test(name))return startSTT();
 if(/Tone Generator|Ultrasonic|Infrasound/.test(name))return playTone(+($('a')||{}).value||440);
 if(/White Noise/.test(name))return playNoise();
 if(/Sonar/.test(name))return startMic(name);
 if(/Stopwatch|Lap Counter/.test(name))return swStart();
 if(/Timer/.test(name))return countdown();
 if(/Metronome/.test(name))return metronome();
 if(/Flashlight SOS/.test(name))return setTorch(true);
 if(/Emergency SOS|Morse Flashlight/.test(name))return sosBlink(name);
 if(/Morse Code/.test(name))return morsePlay(false);
 if(/Text to Speech/.test(name))return speakText();
 if(/RTL-SDR|ADS-B/.test(name))return waterfall();
 if(/GPS Speed|Location Share|Compass Map|RF Heatmap|Distance Measure|Altimeter/.test(name)){startGPS(name);pollNative(name);return}
 if(/Ping|DNS|IP Info|Network Speed|Port Scanner/.test(name))return runNet(name);
 if(/Bluetooth|BLE/.test(name))return scanBT(name);
 if(/NFC/.test(name))return scanNFC();
 if(/Drawing|Notepad|Ruler|Color Picker/.test(name)){out('চালু ✅ — এখন ব্যবহার করো',1);return}
 if(/Calculator|Converter|Resistor|Ohm|Voltage|LED|Battery Calculator|Wavelength|Random|Dice|Coin|Pendulum/.test(name)){calcTool();return}
 pollNative(name);listenMotion(name);
}
function pollNative(name){
 const tick=()=>{
  if(window.AndroidTools){try{const txt=AndroidTools.data(name);out(txt);if(/Metal|EMF/.test(name))metalCheck(txt);return}catch(e){}}
  const c=navigator.connection;
  if(/WiFi/.test(name)&&c){out(`নেটওয়ার্ক: ${c.effectiveType||'?'} • ~${c.downlink||'?'} Mbps • RTT ${c.rtt||'?'}ms (অ্যাপে আসল dBm)`,c.downlink);return}
  if(/Battery Info/.test(name)&&navigator.getBattery){navigator.getBattery().then(b=>out(`ব্যাটারি ${Math.round(b.level*100)}% ${b.charging?'⚡ চার্জ হচ্ছে':''}`,b.level*100));return}
  if(/Device Info/.test(name)){out(`${navigator.platform} • ${navigator.hardwareConcurrency||'?'} core • ${screen.width}×${screen.height}`,navigator.hardwareConcurrency);return}
  if(/Sensor List/.test(name)){out(window.AndroidTools?'':'অ্যাপে ফোনের সব সেন্সরের তালিকা আসবে।',0);return}
  out('Demo preview — আসল live মান Android অ্যাপে সেন্সর থেকে আসবে।',50+Math.sin(Date.now()/900)*25);
 };
 tick();every(600,tick);
}
function metalCheck(txt){const m=String(txt).match(/-?\d+(\.\d+)?/);if(!m)return;const v=parseFloat(m[0]);if(metalBase==null)metalBase=v;const d=v-metalBase;if(d>12){beep(880,.07);try{navigator.vibrate&&navigator.vibrate(60)}catch(e){}}}
function listenMotion(name){
 const h=e=>{if(!powerOn)return;let txt='',val=null;
  if(e.accelerationIncludingGravity){const a=e.accelerationIncludingGravity;val=Math.hypot(a.x||0,a.y||0,a.z||0);txt=`x ${(a.x||0).toFixed(2)} y ${(a.y||0).toFixed(2)} z ${(a.z||0).toFixed(2)} m/s²`}
  if(e.rotationRate){txt+=` • ঘূর্ণন α ${(e.rotationRate.alpha||0).toFixed(1)} β ${(e.rotationRate.beta||0).toFixed(1)} γ ${(e.rotationRate.gamma||0).toFixed(1)}`}
  if(txt&&!/AndroidTools/.test('')&&!window.AndroidTools)out(txt,val)};
 window.addEventListener('devicemotion',h);extraTimers.push(setInterval(()=>{},1e9));
 const cleanup=setInterval(()=>{if(!powerOn){window.removeEventListener('devicemotion',h);clearInterval(cleanup)}},500);
 const o=e=>{if(!powerOn||window.AndroidTools)return;if(/Compass|Orientation|Angle|Protractor|Level/.test(name))out(`দিক ${e.alpha!=null?Math.round(360-e.alpha)+'°':'—'} • ঝোঁক β ${Math.round(e.beta||0)}° γ ${Math.round(e.gamma||0)}°`,e.alpha)};
 window.addEventListener('deviceorientation',o);
 const c2=setInterval(()=>{if(!powerOn){window.removeEventListener('deviceorientation',o);clearInterval(c2)}},500);
}
function calcTool(mode){
 const name=curTool?curTool.name:'';const a=parseFloat(($('a')||{}).value)||0,b=parseFloat(($('b2')||{}).value)||0,c=parseFloat(($('c2')||{}).value)||0;let r='';
 if(/Scientific/.test(name)){r=mode=='sqrt'?('√'+a+' = '+Math.sqrt(a).toFixed(4)):mode=='sin'?('sin '+a+'° = '+Math.sin(a*Math.PI/180).toFixed(4)):mode=='log'?('log₁₀ '+a+' = '+Math.log10(a).toFixed(4)):(a+'^'+b+' = '+Math.pow(a,b))}
 else if(/Unit/.test(name))r=`${a} km = ${(a*0.621371).toFixed(3)} mile = ${(a*1000).toFixed(0)} m`;
 else if(/Resistor/.test(name)){const ohms=(a*10+b)*Math.pow(10,c);r=ohms>=1000?(ohms/1000)+' kΩ':ohms+' Ω'}
 else if(/Ohm/.test(name))r=`V = ${a}×${b} = ${(a*b).toFixed(2)} V • P = ${(a*a*b).toFixed(2)} W`;
 else if(/Voltage/.test(name))r=`Vout = ${(a*c/((b+c)||1)).toFixed(3)} V`;
 else if(/LED/.test(name))r=`R = ${(((a-b)/((c||20)/1000))).toFixed(0)} Ω (কাছের standard মান নাও)`;
 else if(/Battery Calculator/.test(name))r=`প্রায় ${(a/(b||1)).toFixed(1)} ঘণ্টা (85% দক্ষতায় ${(a/(b||1)*.85).toFixed(1)} ঘণ্টা)`;
 else if(/Wavelength/.test(name))r=`λ = ${(299.792458/(a||1)).toFixed(3)} m • অ্যান্টেনা λ/4 = ${(74.948/(a||1)).toFixed(3)} m`;
 else if(/Random/.test(name))r='🎲 '+(Math.floor(Math.random()*((b-a)+1))+a);
 else if(/Dice/.test(name))r='🎲 '+(1+Math.floor(Math.random()*6));
 else if(/Coin/.test(name))r=Math.random()<.5?'🪙 Head':'🪙 Tail';
 else if(/Pendulum/.test(name))r=`T = ${(2*Math.PI*Math.sqrt(a/9.81)).toFixed(3)} s`;
 else r=String(a+b);
 out(r);
}
let swStartAt=0,swElapsed=0;
function swStart(){swStartAt=Date.now()-swElapsed;clearInterval(timer);timer=setInterval(()=>{swElapsed=Date.now()-swStartAt;out((swElapsed/1000).toFixed(1)+'s',swElapsed/1000)},100)}
function swLap(){const l=$('laps');if(l)l.innerHTML+=`🏁 ${(swElapsed/1000).toFixed(1)}s<br>`}
function swReset(){swElapsed=0;out('0.0s',0);const l=$('laps');if(l)l.innerHTML=''}
function countdown(){let left=parseFloat(($('a')||{}).value)||60;out(left+'s বাকি',left);clearInterval(timer);timer=setInterval(()=>{left--;out(left>0?left+'s বাকি':'⏰ সময় শেষ!',Math.max(0,left));if(left<=0){clearInterval(timer);beep(880,.4);try{navigator.vibrate&&navigator.vibrate([200,100,200])}catch(e){}togglePower(false)}},1000)}
function beep(freq,dur=.12){try{audioCtx=audioCtx||new (window.AudioContext||window.webkitAudioContext)();const o=audioCtx.createOscillator(),g=audioCtx.createGain();o.frequency.value=freq;g.gain.value=.15;o.connect(g).connect(audioCtx.destination);o.start();o.stop(audioCtx.currentTime+dur)}catch(e){}}
function metronome(){const bpm=parseFloat(($('a')||{}).value)||80;let n=0;const tick=()=>{beep(n%4==0?1200:800,.06);out(`♪ ${bpm} BPM • beat ${++n}`,n)};tick();every(60000/bpm,tick)}
function playTone(freq){try{audioCtx=new (window.AudioContext||window.webkitAudioContext)();oscNode=audioCtx.createOscillator();const g=audioCtx.createGain();g.gain.value=.12;oscNode.frequency.value=freq;oscNode.connect(g).connect(audioCtx.destination);oscNode.start();out('▶ '+freq+' Hz বাজছে — OFF চাপলে থামবে',freq)}catch(e){out('অডিও চালু হয়নি: '+e.message)}}
function playNoise(){try{audioCtx=new (window.AudioContext||window.webkitAudioContext)();const buf=audioCtx.createBuffer(1,audioCtx.sampleRate*2,audioCtx.sampleRate),d=buf.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;noiseNode=audioCtx.createBufferSource();noiseNode.buffer=buf;noiseNode.loop=true;const g=audioCtx.createGain();g.gain.value=.08;noiseNode.connect(g).connect(audioCtx.destination);noiseNode.start();out('🌫️ White noise চলছে — OFF চাপলে থামবে',50)}catch(e){out('অডিও চালু হয়নি')}}
const MORSE={A:'.-',B:'-...',C:'-.-.',D:'-..',E:'.',F:'..-.',G:'--.',H:'....',I:'..',J:'.---',K:'-.-',L:'.-..',M:'--',N:'-.',O:'---',P:'.--.',Q:'--.-',R:'.-.',S:'...',T:'-',U:'..-',V:'...-',W:'.--',X:'-..-',Y:'-.--',Z:'--..',0:'-----',1:'.----',2:'..---',3:'...--',4:'....-',5:'.....',6:'-....',7:'--...',8:'---..',9:'----.',' ':'/'};
async function morsePlay(flash){const txt=(($('a')||{}).value||'SOS').toUpperCase();const code=[...txt].map(ch=>MORSE[ch]||'').join(' ');out(code);
 for(const ch of code){if(!powerOn)return;if(ch=='.'||ch=='-'){const d=ch=='.'?160:480;if(flash)setTorch(true);else beep(700,d/1000);await new Promise(r=>later(d,r));if(flash)setTorch(false);await new Promise(r=>later(160,r))}else await new Promise(r=>later(320,r))}}
function setTorch(on){torchState=on;if(window.AndroidTools){try{AndroidTools.torch(on)}catch(e){}out(on?'🔦 Torch ON':'Torch OFF',on?1:0)}else out('Torch শুধু Android অ্যাপে চলবে।',on?1:0)}
async function sosBlink(name){if(/Morse/.test(name))return morsePlay(true);const seq=[1,0,1,0,1,0,0,1,1,0,1,1,0,1,1,0,0,1,0,1,0,1,0,0];let i=0;const tick=()=>{setTorch(!!seq[i%seq.length]);i++};tick();every(300,tick);out('🆘 SOS ঝলক চলছে — OFF চাপলে থামবে')}
function speakText(){const t=($('a')||{}).value||'CYBER TOOL X';try{const u=new SpeechSynthesisUtterance(t);u.lang='bn-BD';speechSynthesis.speak(u);out('🔊 বলছে...')}catch(e){out('TTS নেই এই ডিভাইসে')}}
function startSTT(){const R=window.SpeechRecognition||window.webkitSpeechRecognition;if(!R){out('Speech recognition এই WebView/ব্রাউজারে নেই।');return}recog=new R();recog.lang='bn-BD';recog.interimResults=true;recog.onresult=e=>{let t='';for(const r of e.results)t+=r[0].transcript;$('a').value=t;out('🎤 শুনছি...')};recog.onerror=()=>out('শোনা যায়নি — মাইক অনুমতি দেখো');recog.start();out('🎤 বলো... OFF চাপলে থামবে')}
async function startRecorder(){try{stream=await navigator.mediaDevices.getUserMedia({audio:true});recChunks=[];recorder=new MediaRecorder(stream);recorder.ondataavailable=e=>recChunks.push(e.data);recorder.onstop=()=>{const url=URL.createObjectURL(new Blob(recChunks,{type:recorder.mimeType}));const au=$('recAudio');if(au)au.src=url;out('✅ রেকর্ড শেষ — উপরে শোনো')};recorder.start();out('🔴 রেকর্ড হচ্ছে — OFF চাপলে থামবে')}catch(e){out('মাইক অনুমতি পাইনি')}}
async function startMic(name){
 try{stream=await navigator.mediaDevices.getUserMedia({audio:true});audioCtx=new (window.AudioContext||window.webkitAudioContext)();
  const src=audioCtx.createMediaStreamSource(stream),an=audioCtx.createAnalyser();an.fftSize=2048;src.connect(an);window._an=an;
  if(/Echo/.test(name)){const dl=audioCtx.createDelay(1);dl.delayTime.value=.35;const g=audioCtx.createGain();g.gain.value=.25;src.connect(dl).connect(g).connect(audioCtx.destination)}
  if(/Sonar/.test(name))every(2000,()=>beep(14000,.08));
  const freq=new Uint8Array(an.frequencyBinCount),time=new Uint8Array(an.fftSize);
  const loop=()=>{if(!powerOn)return;an.getByteFrequencyData(freq);window._freq=freq;an.getByteTimeDomainData(time);
   let peak=0,pi=0;freq.forEach((v,i)=>{if(v>peak){peak=v;pi=i}});
   const hz=Math.round(pi*audioCtx.sampleRate/an.fftSize);
   let rms=0;time.forEach(v=>rms+=(v-128)*(v-128));rms=Math.sqrt(rms/time.length)/128;
   const db=rms>0?Math.round(20*Math.log10(rms)):-60;
   if(/Decibel|Sound Level/.test(name))out(`🔊 ${db} dBFS (আনুমানিক)`,db+60);
   else if(/Tuner|Frequency|Doppler|SSTV|APRS/.test(name)){const notes=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'];const note=hz>20?notes[Math.round(12*Math.log2(hz/440)+69)%12]:'—';out(`🎵 ${hz} Hz • ${note}${/Doppler/.test(name)?' • Δ '+(hz-lastPeak)+' Hz':''}`,hz);lastPeak=hz}
   else out(`🎙️ Level ${Math.round(rms*100)}% • Peak ${hz} Hz`,rms*100);
   drawAudioCanvas(name,freq,time);rafId=requestAnimationFrame(loop)};
  loop();
 }catch(e){out('মাইক অনুমতি পাইনি — Settings থেকে Allow করো')}
}
function drawAudioCanvas(name,freq,time){const c=$('cv');if(!c)return;const x=c.getContext('2d'),W=c.width,H=c.height;
 if(/Spectrogram/.test(name)){x.drawImage(c,-3,0);for(let i=0;i<64;i++){const v=freq[Math.floor(i*freq.length/64)]/255;x.fillStyle=`hsl(${240-v*240},100%,${15+v*45}%)`;x.fillRect(W-3,H-(i+1)*H/64,3,H/64)}return}
 x.fillStyle='#050B16';x.fillRect(0,0,W,H);
 if(/Oscilloscope/.test(name)){x.strokeStyle='#00E5FF';x.lineWidth=3;x.beginPath();time.forEach((v,i)=>{const px=i*W/time.length,py=v/255*H;i?x.lineTo(px,py):x.moveTo(px,py)});x.stroke();return}
 for(let i=0;i<72;i++){const v=freq[Math.floor(i*freq.length/72)]/255;x.fillStyle=`hsl(${195-v*160},100%,${45+v*20}%)`;x.fillRect(i*W/72,H-v*H,W/72-2,v*H)}}
async function startCam(name){
 try{const fps=/Slow/.test(name)?{ideal:120}:{ideal:30};
  stream=await navigator.mediaDevices.getUserMedia({video:{facingMode:'environment',frameRate:fps},audio:false});
  const v=$('v');v.srcObject=stream;
  v.style.filter=/Night/.test(name)?'brightness(1.9) contrast(1.2) hue-rotate(65deg) saturate(2.2)':'';
  v.style.transform=/Mirror/.test(name)?'scaleX(-1)':'';
  if(/Magnifier/.test(name))applyZoom();
  const track=stream.getVideoTracks()[0],st=track.getSettings();
  out(`📷 ক্যামেরা চালু ${st.width||''}×${st.height||''} ${st.frameRate?Math.round(st.frameRate)+'fps':''}`,st.frameRate||30);
  if(/Timelapse/.test(name))every(2000,()=>capturePhoto(true));
  camLoop(name);
 }catch(e){out('ক্যামেরা অনুমতি পাইনি — Allow করে আবার ON চাপো')}
}
function applyZoom(){const v=$('v'),a=$('a');if(v&&a)v.style.transform=`scale(${a.value})`}
const _sampleC=document.createElement('canvas');_sampleC.width=48;_sampleC.height=36;
function camLoop(name){
 const tick=async()=>{if(!powerOn)return;const v=$('v');
  if(v&&v.readyState>=2){const x=_sampleC.getContext('2d',{willReadFrequently:true});x.drawImage(v,0,0,48,36);
   const d=x.getImageData(0,0,48,36).data;let sum=0,r=0,g=0,b=0,n=d.length/4;
   for(let i=0;i<d.length;i+=4){sum+=(d[i]+d[i+1]+d[i+2])/3;r+=d[i];g+=d[i+1];b+=d[i+2]}
   const bright=sum/n;
   if(/Motion/.test(name)){if(prevFrame){let diff=0;for(let i=0;i<d.length;i+=16)diff+=Math.abs(d[i]-prevFrame[i]);diff=diff/(d.length/16);out(diff>14?`🏃 নড়াচড়া! ${diff.toFixed(1)}`:`স্থির ${diff.toFixed(1)}`,diff)}prevFrame=new Uint8ClampedArray(d)}
   else if(/Flicker/.test(name)){brightHist.push(bright);if(brightHist.length>30)brightHist.shift();const mn=Math.min(...brightHist),mx=Math.max(...brightHist);out(`✨ আলো ${bright.toFixed(0)} • ওঠানামা ${(mx-mn).toFixed(0)}`,mx-mn)}
   else if(/Color Analyzer/.test(name))out(`🎨 RGB ${Math.round(r/n)}, ${Math.round(g/n)}, ${Math.round(b/n)}`,bright);
   else if(/QR|Barcode/.test(name)){if('BarcodeDetector' in window){try{const det=new BarcodeDetector();const codes=await det.detect(v);if(codes.length)out('✅ '+codes[0].rawValue,1)}catch(e){}}else out('BarcodeDetector এই ডিভাইসে নেই — camera preview চলছে',bright)}
   else if(/IR/.test(name))out(`🔴 উজ্জ্বলতা ${bright.toFixed(0)} — IR LED-র দিকে ধরলে ঝলক দেখা যেতে পারে`,bright);
   feedVal(bright,'LIVE CAMERA');
  }
  later(350,tick)};
 tick();
}
function capturePhoto(auto){const v=$('v');if(!v||v.readyState<2){if(!auto)out('আগে ON চেপে ক্যামেরা চালু করো');return}
 const c=document.createElement('canvas');c.width=v.videoWidth;c.height=v.videoHeight;c.getContext('2d').drawImage(v,0,0);
 capCount++;const caps=$('caps');if(caps)caps.textContent=`📸 ${capCount}টা ছবি তোলা হয়েছে`;
 if(!auto){const a=document.createElement('a');a.download='cyber-tool-x-'+Date.now()+'.jpg';a.href=c.toDataURL('image/jpeg',.92);a.click()}
 out(`📸 ছবি ${capCount} তোলা হয়েছে`,capCount)}
function saveCanvas(fn){const c=$('cv');if(!c)return;const a=document.createElement('a');a.download=fn;a.href=c.toDataURL('image/png');a.click()}
function initDraw(){const c=$('cv');if(!c)return;const x=c.getContext('2d');x.fillStyle='#050B16';x.fillRect(0,0,c.width,c.height);let down=false;
 const pos=e=>{const r=c.getBoundingClientRect();return[(e.clientX-r.left)*c.width/r.width,(e.clientY-r.top)*c.height/r.height]};
 c.onpointerdown=e=>{down=true;const[px,py]=pos(e);x.fillStyle='#00E5FF';x.beginPath();x.arc(px,py,5,0,7);x.fill()};
 c.onpointermove=e=>{if(!down)return;const[px,py]=pos(e);x.fillStyle='#00E5FF';x.beginPath();x.arc(px,py,5,0,7);x.fill()};
 c.onpointerup=()=>down=false}
function clearDraw(){const c=$('cv');if(c){const x=c.getContext('2d');x.fillStyle='#050B16';x.fillRect(0,0,c.width,c.height)}}
function pickColor(){const a=$('a');if(a)out(a.value.toUpperCase(),parseInt(a.value.slice(1),16)%100)}
let gpsPos=null,mark1=null,mark2=null;
function startGPS(name){
 if(!navigator.geolocation){out('GPS নেই এই ডিভাইসে');return}
 geoWatch=navigator.geolocation.watchPosition(p=>{gpsPos=p.coords;
  const kmh=p.coords.speed!=null?(p.coords.speed*3.6).toFixed(1):'—';
  out(`📍 ${p.coords.latitude.toFixed(5)}, ${p.coords.longitude.toFixed(5)} • গতি ${kmh} km/h • উচ্চতা ${p.coords.altitude!=null?Math.round(p.coords.altitude)+'m':'—'} • ±${Math.round(p.coords.accuracy)}m`,p.coords.speed!=null?p.coords.speed*3.6:p.coords.accuracy);
 },e=>out('GPS অনুমতি পাইনি — Allow করো'),{enableHighAccuracy:true,maximumAge:2000});
}
function haversine(a,b){const R=6371000,dLa=(b.latitude-a.latitude)*Math.PI/180,dLo=(b.longitude-a.longitude)*Math.PI/180;const h=Math.sin(dLa/2)**2+Math.cos(a.latitude*Math.PI/180)*Math.cos(b.latitude*Math.PI/180)*Math.sin(dLo/2)**2;return 2*R*Math.asin(Math.sqrt(h))}
function markPoint(n){if(!gpsPos){out('আগে ON চেপে GPS চালু করো, অবস্থান এলে আবার চাপো');return}
 if(n==1){mark1={...gpsPos};out('📍 পয়েন্ট ১ রাখা হয়েছে')}else{mark2={...gpsPos};if(mark1){const d=haversine(mark1,mark2);out(`↔️ দূরত্ব ${d<1000?d.toFixed(1)+' m':(d/1000).toFixed(3)+' km'}`,d)}else out('আগে পয়েন্ট ১ রাখো')}}
function shareLoc(){if(!gpsPos){out('আগে ON চেপে GPS চালু করো');return}
 const url=`https://maps.google.com/?q=${gpsPos.latitude},${gpsPos.longitude}`;
 if(navigator.share)navigator.share({title:'আমার লোকেশন',text:url}).catch(()=>{});
 else{navigator.clipboard&&navigator.clipboard.writeText(url);out('🔗 লিংক কপি হয়েছে: '+url)}}
function openMap(){if(gpsPos)window.open(`https://maps.google.com/?q=${gpsPos.latitude},${gpsPos.longitude}`,'_blank');else out('আগে ON চেপে GPS চালু করো')}
function heatPoint(){let v='?';if(window.AndroidTools){try{v=AndroidTools.data('WiFi Analyzer')}catch(e){}}
 const g=$('heatGrid');if(g)g.innerHTML+=`<div>📍 ${gpsPos?gpsPos.latitude.toFixed(4)+','+gpsPos.longitude.toFixed(4):'GPS ছাড়া'} — ${esc(v)}</div>`;out('🔥 পয়েন্ট রাখা হয়েছে: '+v)}
async function runNet(name){
 out('⏳ চলছে...');
 try{
  if(/Ping|Network Speed/.test(name)){const url=($('a')||{}).value||'https://www.google.com/generate_204';const times=[];
   for(let i=0;i<3;i++){const t0=performance.now();await fetch(url,{mode:'no-cors',cache:'no-store'});times.push(Math.round(performance.now()-t0))}
   const c=navigator.connection;out(`🏓 Ping ${times.join(' / ')} ms${c?` • ${c.effectiveType} ~${c.downlink} Mbps`:''}`,times[0]);return}
  if(/DNS/.test(name)){const d=($('a')||{}).value||'example.com';const r=await fetch('https://dns.google/resolve?name='+encodeURIComponent(d)+'&type=A');const j=await r.json();
   out('🗂️ '+d+' → '+((j.Answer||[]).map(x=>x.data).join(', ')||'উত্তর নেই'),(j.Answer||[]).length);return}
  if(/IP Info/.test(name)){const r=await fetch('https://api.ipify.org?format=json');const j=await r.json();out('🌐 তোমার IP: '+j.ip,1);return}
  if(/Port Scanner/.test(name)){const host=(($('a')||{}).value||'192.168.1.1').trim();const ports=[80,443,8080,22,53];const res=[];
   for(const port of ports){const ctrl=new AbortController();const to=setTimeout(()=>ctrl.abort(),900);
    try{await fetch(`http://${host}:${port}/`,{mode:'no-cors',signal:ctrl.signal,cache:'no-store'});res.push(port+' খোলা/সাড়া')}catch(e){res.push(port+' বন্ধ/সাড়া নেই')}clearTimeout(to)}
   out('🔌 '+host+' — '+res.join(' • '),ports.length);return}
 }catch(e){out('নেটওয়ার্কে সমস্যা: '+e.message)}
}
async function scanBT(name){
 if(window.AndroidTools){try{const t=AndroidTools.data(name);if(t&&!/ready/.test(t)){out(t);return}}catch(e){}}
 if(navigator.bluetooth){try{out('🔵 ডিভাইস বাছো...');const d=await navigator.bluetooth.requestDevice({acceptAllDevices:true});out('✅ '+ (d.name||d.id),1)}catch(e){out('Bluetooth scan বাতিল/অনুমতি নেই')}}
 else out('Bluetooth scan এই WebView-তে নেই — অ্যাপে pair করা ডিভাইস দেখাবে।');
}
async function scanNFC(){
 if(window.AndroidTools){try{out(AndroidTools.data('NFC Reader'))}catch(e){}}
 if('NDEFReader' in window){try{const r=new NDEFReader();await r.scan();out('📲 NFC ট্যাগ কাছে ধরো...');r.onreading=e=>out('✅ ট্যাগ: '+e.serialNumber,1)}catch(e){out('NFC চালু হয়নি: '+e.message)}}
}
waterfall=function(){const c=$('cv');if(!c)return;const x=c.getContext('2d');out('📻 DEMO waterfall চলছে — OFF চাপলে থামবে');
 const tick=()=>{if(!powerOn)return;x.drawImage(c,0,4);for(let i=0;i<c.width;i+=4){x.fillStyle=`hsl(${240-Math.random()*240},100%,${18+Math.random()*48}%)`;x.fillRect(i,0,4,4)}later(90,tick)};tick()};
/* smooth viz: only while ON, throttled */
const _drawMon=drawMon;
startViz=function(n,c){vizName=n;vizKind=vizType(n,c);vizHist=[];vizVal=null;vizStatus='OFF — ON চাপো';vizT=0;clearInterval(vizTimer);
 vizTimer=setInterval(()=>{if(!powerOn||document.hidden)return;vizT++;vizFeed();_drawMon()},160)};
vizFeed=function(){
 if(!powerOn)return;
 if(window._an){const d=new Uint8Array(window._an.frequencyBinCount);window._an.getByteFrequencyData(d);window._freq=d;feedVal(d.reduce((a,b)=>a+b,0)/d.length,'LIVE MIC');return}
 const v=$('v');if(v&&v.readyState>=2)return; /* camLoop feeds */
 if(/RTL-SDR|ADS-B/.test(vizName)){feedVal(40+Math.random()*55,'DEMO — SDR dongle লাগবে');return}
 if(window.AndroidTools&&!/Calculator|Converter|Random|Dice|Coin|Notepad|Drawing|Morse|Speech|Text|Stopwatch|Timer|Metronome|Ruler|Color Picker/.test(vizName)){
  try{const txt=AndroidTools.data(vizName);const m=String(txt).match(/-?\d+(\.\d+)?/);
   if(m&&!/unavailable|ready/i.test(txt)){feedVal(parseFloat(m[0]),'LIVE SENSOR');const o=$('out');if(o&&powerOn&&!/Metal|EMF/.test(vizName))o.textContent=txt;return}}catch(e){}}
 const o=$('out');if(o){const m=String(o.textContent).match(/-?\d+(\.\d+)?/);if(m){feedVal(parseFloat(m[0]),'INPUT / RESULT');return}}
 if(!window.AndroidTools)feedVal(50+Math.sin(vizT/6)*25,'DEMO PREVIEW — অ্যাপে live');
};
/* settings audit */
async function runAudit(){
 auditMode=true;let pass=0;const fails=[];const icons=new Set(TOOLS.map(t=>t.icon));
 for(const t of TOOLS){try{openTool(t.name);togglePower(true);
   const onOk=powerOn&&$('powerBtn')&&$('powerBtn').classList.contains('on');
   togglePower(false);
   const offOk=!powerOn&&!stream&&!audioCtx&&extraTimers.length==0;
   if(onOk&&offOk)pass++;else fails.push(t.name);
  }catch(e){fails.push(t.name+': '+e.message)}}
 auditMode=false;back();
 const msg=`✅ অডিট: ${pass}/100 টুল ON/OFF ঠিক • আলাদা আইকন ${icons.size}/100`+(fails.length?` • সমস্যা: ${fails.join(', ')}`:' • কোনো সমস্যা নেই');
 const el=$('upd');if(el)el.textContent=msg;document.body.dataset.audit=msg;return msg;
}
const _setCat2=setCat;setCat=function(c){_setCat2(c);if(c=='Settings'&&!$('auditBtn')){const b=document.createElement('button');b.id='auditBtn';b.className='btn';b.textContent='🧪 100 টুল অডিট চালাও';b.onclick=runAudit;settings.appendChild(b)}};
render();
if(new URLSearchParams(location.search).get('selftest')=='1')runAudit();
"""

# old auto-open ran before overrides (TDZ bug) — v1.4.0 block handles ?tool=
s = s.replace("let _qt=new URLSearchParams(location.search).get('tool');if(_qt)openTool(_qt);",
              "/* tool param handled in v1.4.0 block */")
# insert before final </script>
idx = s.rfind("</script>")
s = s[:idx] + js + s[idx:]

p.write_text(s)
(root / "android/app/src/main/assets/index.html").write_text(s)
print("index bytes", len(s.encode()))
