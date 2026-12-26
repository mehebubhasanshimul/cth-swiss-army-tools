import pathlib, re
root = pathlib.Path.home() / "workspace/cth-swiss-army-tools"
s = (root/"index.html").read_text()
s = s.replace("v1.2.0", "v1.3.0")

# monitor CSS
s = s.replace(".neon{", """.monitor{background:#050B16d9;border:1px solid var(--cyan);border-radius:20px;padding:10px;margin:10px 0;box-shadow:0 0 22px #00E5FF33}
.monitor canvas{height:210px;border:0}
.monRow{display:flex;justify-content:space-between;gap:8px;font-size:12px;color:var(--cyan);padding:6px 2px 0}
.monRow b{color:#fff;font-size:16px}.liveDot{color:var(--red)}
.neon{""", 1)

viz = r"""
/* ===== CYBER TOOL X live monitor graphics (v1.3.0) ===== */
let vizTimer=null,vizHist=[],vizName='',vizKind='wave',vizVal=null,vizStatus='',vizT=0;
function vizType(n,c){
 if(/RTL-SDR|ADS-B/.test(n))return'waterfall';
 if(/RF Heatmap|Color Analyzer|Color Picker|Motion|Document|Light Flicker/.test(n))return'heat';
 if(/Compass|GPS|Location|NFC|Cell Tower|Bluetooth|BLE|Port Scanner|DNS|IP Info|Ping/.test(n))return'radar';
 if(/Spectrum|Spectrogram|SSTV|APRS|Tuner|Frequency|WiFi|Network Speed|IR Detector/.test(n))return'bars';
 if(/Magnet|EMF|Metal|Light|Lux|Barometer|Humidity|Temperature|Heart|Decibel|Sound Level|Battery|Vibration|Altimeter|Proximity|Step|Sonar/.test(n))return'gauge';
 if(/Calculator|Converter|Resistor|Ohm|Voltage|LED|Wavelength|Random|Dice|Coin|Morse|Notepad|Drawing|Speech|Text|Stopwatch|Timer|Lap|Metronome|Emergency|Flashlight|Device|Sensor List|QR|Barcode/.test(n))return'digital';
 return'wave';
}
function monitorHTML(n,c){return `<div class="monitor"><canvas id="mon" width="800" height="420"></canvas><div class="monRow"><span><span class="liveDot">●</span> <span id="monStatus">MONITOR</span></span><b id="monVal">—</b><span id="monStats">min — · avg — · max —</span></div></div>`}
function feedVal(v,status){if(v==null||isNaN(v))return;vizVal=v;vizStatus=status;vizHist.push(v);if(vizHist.length>90)vizHist.shift()}
function sampleVideo(){try{let v=document.getElementById('v');if(!v||v.readyState<2)return null;let c=document.createElement('canvas');c.width=32;c.height=24;let x=c.getContext('2d');x.drawImage(v,0,0,32,24);let d=x.getImageData(0,0,32,24).data,sum=0;for(let i=0;i<d.length;i+=4)sum+=(d[i]+d[i+1]+d[i+2])/3;return sum/(d.length/4)}catch(e){return null}}
function vizFeed(){
 let n=vizName;
 if(window._an){let d=new Uint8Array(window._an.frequencyBinCount);window._an.getByteFrequencyData(d);window._freq=d;feedVal(d.reduce((a,b)=>a+b,0)/d.length,'LIVE MIC');return}
 let bv=sampleVideo();if(bv!=null){feedVal(bv,'LIVE CAMERA');return}
 if(/RTL-SDR|ADS-B/.test(n)){feedVal(40+Math.random()*55,'DEMO — SDR dongle লাগবে');return}
 let native=false;
 try{if(window.AndroidTools&&!/Calculator|Converter|Random|Dice|Coin|Notepad|Drawing|Morse|Speech|Text|Stopwatch|Timer|Metronome/.test(n)){let txt=AndroidTools.data(n);let m=String(txt).match(/-?\d+(\.\d+)?/);if(m&&!/unavailable/i.test(txt)){feedVal(parseFloat(m[0]),'LIVE SENSOR');native=true;let o=document.getElementById('out');if(o)o.textContent=txt}}}catch(e){}
 if(native)return;
 let o=document.getElementById('out');
 if(o){let m=String(o.textContent).match(/-?\d+(\.\d+)?/);if(m){feedVal(parseFloat(m[0]),'INPUT / RESULT');return}}
 if(!window.AndroidTools&&vizKind!=='digital'){feedVal(50+Math.sin(vizT/6)*28+Math.random()*8,'DEMO PREVIEW — অ্যাপে live')}
}
function drawMon(){
 let c=document.getElementById('mon');if(!c)return;let x=c.getContext('2d'),W=800,H=420;x.fillStyle='#050B16';x.fillRect(0,0,W,H);
 x.strokeStyle='#00E5FF22';for(let i=0;i<W;i+=40){x.beginPath();x.moveTo(i,0);x.lineTo(i,H);x.stroke()}for(let i=0;i<H;i+=40){x.beginPath();x.moveTo(0,i);x.lineTo(W,i);x.stroke()}
 let h=vizHist.length?vizHist:[0],mn=Math.min(...h),mx=Math.max(...h),avg=h.reduce((a,b)=>a+b,0)/h.length;
 let lo=mn-(mx-mn)*.2-1,hi=mx+(mx-mn)*.2+1,norm=v=>(v-lo)/(hi-lo);
 x.fillStyle='#00E5FF';x.font='bold 26px system-ui';x.fillText(vizName.toUpperCase(),24,40);
 x.fillStyle='#A78BFA';x.font='20px system-ui';x.fillText(vizKind.toUpperCase()+' MONITOR',24,68);
 if(vizKind==='gauge'){
  let cx=400,cy=330,r=240,a=Math.PI*(1-norm(vizVal??avg));
  x.lineWidth=34;x.strokeStyle='#0B1930';x.beginPath();x.arc(cx,cy,r,Math.PI,0);x.stroke();
  let g=x.createLinearGradient(120,0,680,0);g.addColorStop(0,'#1677FF');g.addColorStop(.6,'#00E5FF');g.addColorStop(1,'#FF304F');
  x.strokeStyle=g;x.beginPath();x.arc(cx,cy,r,Math.PI,Math.PI+Math.PI*norm(vizVal??avg));x.stroke();
  x.strokeStyle='#fff';x.lineWidth=6;x.beginPath();x.moveTo(cx,cy);x.lineTo(cx+Math.cos(a)*(r-45),cy-Math.sin(a)*(r-45));x.stroke();
  x.fillStyle='#fff';x.beginPath();x.arc(cx,cy,16,0,7);x.fill();
  x.font='bold 54px system-ui';x.textAlign='center';x.fillText((vizVal??0).toFixed(1),cx,cy-55);x.textAlign='left';
 }else if(vizKind==='bars'||vizKind==='waterfall'){
  let d=window._freq;
  for(let i=0;i<56;i++){let v=d?d[Math.floor(i*d.length/56)]/255:norm(h[Math.floor(i*h.length/56)]??avg)*(0.55+0.45*Math.sin(vizT/3+i));
   v=Math.max(.03,Math.min(1,v));let bh=v*300;x.fillStyle=`hsl(${195-v*160},100%,${45+v*20}%)`;x.fillRect(24+i*13.4,H-45-bh,9,bh)}
  if(vizKind==='waterfall'){x.fillStyle='#FF304F';x.font='bold 22px system-ui';x.fillText('DEMO WATERFALL — OTG RTL-SDR ছাড়া live নয়',24,105)}
 }else if(vizKind==='radar'){
  let cx=400,cy=235,r=165;x.strokeStyle='#00E5FF88';[r,r*.66,r*.33].forEach(rr=>{x.beginPath();x.arc(cx,cy,rr,0,7);x.stroke()});
  x.beginPath();x.moveTo(cx-r,cy);x.lineTo(cx+r,cy);x.moveTo(cx,cy-r);x.lineTo(cx,cy+r);x.stroke();
  let a=vizT/14;x.strokeStyle='#00E5FF';x.lineWidth=4;x.beginPath();x.moveTo(cx,cy);x.lineTo(cx+Math.cos(a)*r,cy+Math.sin(a)*r);x.stroke();
  h.slice(-14).forEach((v,i)=>{let aa=i*2.4,rr=norm(v)*r*.92;x.fillStyle=i>11?'#FF304F':'#00E5FF';x.beginPath();x.arc(cx+Math.cos(aa)*rr,cy+Math.sin(aa)*rr,6,0,7);x.fill()});
 }else if(vizKind==='heat'){
  for(let i=0;i<16;i++)for(let j=0;j<8;j++){let v=norm(h[(i*8+j)%h.length]??avg)*(.6+.4*Math.sin(vizT/5+i+j));x.fillStyle=`hsl(${220-v*220},100%,${18+v*38}%)`;x.fillRect(70+i*42,95+j*38,38,34)}
 }else if(vizKind==='digital'){
  x.font='bold 92px monospace';x.fillStyle='#00E5FF';x.textAlign='center';x.fillText(vizVal==null?'—':vizVal.toFixed(2),400,225);x.textAlign='left';
  h.forEach((v,i)=>{let bh=norm(v)*110;x.fillStyle=i===h.length-1?'#FF304F':'#1677FF';x.fillRect(30+i*8.2,H-40-bh,6,bh)});
 }else{ /* waveform */
  x.strokeStyle='#00E5FF';x.lineWidth=5;x.shadowColor='#00E5FF';x.shadowBlur=14;x.beginPath();
  h.forEach((v,i)=>{let px=24+i*(752/Math.max(1,h.length-1)),py=H-60-norm(v)*285;i?x.lineTo(px,py):x.moveTo(px,py)});x.stroke();x.shadowBlur=0;
  x.strokeStyle='#FF304F';x.lineWidth=2;x.beginPath();x.moveTo(24,H-60-norm(avg)*285);x.lineTo(W-24,H-60-norm(avg)*285);x.stroke();
 }
 let mv=document.getElementById('monVal'),ms=document.getElementById('monStats'),mt=document.getElementById('monStatus');
 if(mv)mv.textContent=vizVal==null?'—':vizVal.toFixed(2);
 if(ms)ms.textContent=`min ${mn.toFixed(1)} · avg ${avg.toFixed(1)} · max ${mx.toFixed(1)}`;
 if(mt)mt.textContent=vizStatus||'MONITOR — Live চালু করো';
}
function startViz(n,c){vizName=n;vizKind=vizType(n,c);vizHist=[];vizVal=null;vizStatus='';vizT=0;clearInterval(vizTimer);
 vizTimer=setInterval(()=>{vizT++;vizFeed();drawMon()},140);drawMon()}
"""
s = s.replace("render();\n</script>", viz + "\nrender();\nlet _qt=new URLSearchParams(location.search).get('tool');if(_qt)openTool(_qt);\n</script>", 1)
# inject monitor into every tool + start viz
s = s.replace("tname.textContent=t.icon+' '+t.name;let b=tbody;",
              "tname.textContent=t.name;let b=tbody;b.innerHTML=monitorHTML(t.name,t.cat);let _mon=b.innerHTML;")
# each branch sets b.innerHTML=... -> append after monitor: replace first assignment per branch pattern b.innerHTML=` with b.innerHTML=_mon+`
s = s.replace("b.innerHTML=`", "b.innerHTML=_mon+`")
s = s.replace("window.scrollTo(0,0)}", "startViz(t.name,t.cat);window.scrollTo(0,0)}", 1)
# stop viz in stopAll
s = s.replace("function stopAll(){clearInterval(timer);",
              "function stopAll(){clearInterval(timer);clearInterval(vizTimer);window._an=null;")
# mic analyser global for monitor
s = s.replace("src.connect(an);", "src.connect(an);window._an=an;")
# live(): no fake random sine; monitor feed handles native/demo labelling
s = re.sub(r"function live\(name\)\{.*?\}\nfunction calc",
"""function live(name){let o=document.getElementById('out');if(o&&!window.AndroidTools)o.textContent='Demo preview — আসল live data Android অ্যাপে sensor থেকে আসবে।';if(/GPS|Location|Compass Map|RF Heatmap/.test(name)&&navigator.geolocation)navigator.geolocation.watchPosition(p=>{if(o)o.textContent=p.coords.latitude.toFixed(5)+', '+p.coords.longitude.toFixed(5)+' ±'+Math.round(p.coords.accuracy)+'m';feedVal(p.coords.speed!=null?p.coords.speed*3.6:p.coords.accuracy,'LIVE GPS')})}
function calc""", s, count=1, flags=re.S)
(root/"index.html").write_text(s)
(root/"android/app/src/main/assets/index.html").write_text(s)

g = root/"android/app/build.gradle"; t=g.read_text()
g.write_text(t.replace("versionCode 3","versionCode 4").replace("versionName '1.2.0'","versionName '1.3.0'"))
kt = root/"android/app/src/main/java/com/cyberteamhelp/swissarmy/MainActivity.kt"
kt.write_text(kt.read_text().replace('"1.2.0"','"1.3.0"'))
r = root/"README.md"; t=r.read_text().replace("Version: 1.2.0","Version: 1.3.0")
t = t.replace("## Design", "## Live monitor graphics (v1.3.0)\nEvery tool screen has its own real-time monitor: gauge (magnetometer/EMF/metal/light/heart/decibel/WiFi/battery…), waveform (accelerometer/gyro/audio/pendulum…), spectrum bars (audio spectrum/tuner/WiFi/SSTV/APRS…), radar sweep (compass/GPS/Bluetooth/cell/NFC…), heatmap (RF heatmap/color/motion…), digital readout + history (calculators/timers/other), and a clearly labelled demo waterfall for RTL-SDR/ADS-B until an OTG SDR dongle is connected. Values come from native sensors, microphone analyser, camera frame brightness, GPS, or the tool's own input/result — min/avg/max and LIVE/DEMO status are shown on the monitor.\n\n## Design")
r.write_text(t)
print("index", len(s.encode()))
