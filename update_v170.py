#!/usr/bin/env python3
"""CYBER TOOL X v1.7.0 — separate detailed screens: XYZ graph (magnet/accel/gyro),
mic spectrum Hz, lux gauge, barometer hPa+altitude unavailable-safe, GPS km/h
map-pin + permissions, monitor resume after background, every tool detailed."""
import pathlib
ROOT = pathlib.Path(__file__).parent
html_p = ROOT / "index.html"
kt_p = ROOT / "android/app/src/main/java/com/cyberteamhelp/swissarmy/MainActivity.kt"
gradle_p = ROOT / "android/app/build.gradle"
html = html_p.read_text(encoding="utf-8")
kt = kt_p.read_text(encoding="utf-8")
assert "v1.7.0 detailed" not in html

# resume-after-background: remember ON state, restart engine on return
old = "document.addEventListener('visibilitychange',()=>{if(document.hidden&&powerOn)togglePower(false)});"
new = ("document.addEventListener('visibilitychange',()=>{"
       "if(document.hidden){if(powerOn){window._resumeAfterHide=true;togglePower(false)}}"
       "else if(window._resumeAfterHide){window._resumeAfterHide=false;"
       "if(curTool&&tool.classList.contains('on'))setTimeout(()=>{if(!powerOn)togglePower(true)},350)}});"
       "window.addEventListener('pageshow',()=>{if(window._resumeAfterHide&&curTool&&tool.classList.contains('on')){window._resumeAfterHide=false;setTimeout(()=>{if(!powerOn)togglePower(true)},350)}});")
assert html.count(old) == 1
html = html.replace(old, new)

block = r"""
/* ===== v1.7.0 detailed screens: XYZ graph, GPS map pin, resume, all tools ===== */
let vizXYZ={x:[],y:[],z:[]};
const _vizType17=vizType;
vizType=function(n,c){
 if(/Magnetometer|Accelerometer|Gyroscope|Gravity|Linear Acceleration|EMF Detector|Metal Detector/.test(n))return'xyz';
 if(/GPS Speed|Location Share|Compass Map/.test(n))return'map';
 return _vizType17(n,c);
};
const _startViz17=startViz;
startViz=function(n,c){vizXYZ={x:[],y:[],z:[]};_startViz17(n,c)};
function parseXYZ(txt){const m=String(txt).match(/X\s*(-?\d+(?:\.\d+)?)\s+Y\s*(-?\d+(?:\.\d+)?)\s+Z\s*(-?\d+(?:\.\d+)?)/);
 if(!m)return false;['x','y','z'].forEach((k,i)=>{vizXYZ[k].push(parseFloat(m[i+1]));if(vizXYZ[k].length>90)vizXYZ[k].shift()});return true}
vizFeed=function(){
 if(!powerOn)return;
 if(window._an){const d=new Uint8Array(window._an.frequencyBinCount);window._an.getByteFrequencyData(d);window._freq=d;
  let peak=0,pi=0;d.forEach((v,i)=>{if(v>peak){peak=v;pi=i}});
  const sr=(window.audioCtx&&audioCtx.sampleRate)||48000,fft=(window._an.fftSize)||2048;
  feedVal(peak<25?0:Math.round(pi*sr/fft),'LIVE MIC Hz');return}
 const v=$('v');if(v&&v.readyState>=2)return;
 if(/RTL-SDR|ADS-B/.test(vizName)){feedVal(40+Math.random()*55,'DEMO — SDR dongle লাগবে');return}
 if(window.AndroidTools&&!/Calculator|Converter|Random|Dice|Coin|Notepad|Drawing|Morse|Speech|Text|Stopwatch|Timer|Metronome|Ruler|Color Picker/.test(vizName)){
  try{const txt=AndroidTools.data(vizName);
   if(/❌|unavailable|নেই এই ফোনে/i.test(txt)){vizStatus='❌ সেন্সর নেই এই ফোনে';const o=$('out');if(o&&!/❌/.test(o.textContent))o.textContent=txt;return}
   parseXYZ(txt);
   const m=String(txt).match(/-?\d+(?:\.\d+)?/);
   if(m&&!/ready/i.test(txt)){feedVal(parseFloat(m[0]),'LIVE SENSOR');return}}catch(e){vizStatus='সেন্সর পড়া যায়নি — আবার ON চাপো';return}}
 const o=$('out');if(o){parseXYZ(o.textContent);const m=String(o.textContent).match(/-?\d+(?:\.\d+)?/);if(m){feedVal(parseFloat(m[0]),'INPUT / RESULT');return}}
 if(!window.AndroidTools){if(vizKind==='xyz'){const t=vizT/5;vizXYZ.x.push(Math.sin(t)*30);vizXYZ.y.push(Math.cos(t*.8)*22);vizXYZ.z.push(Math.sin(t*.5)*40);
   ['x','y','z'].forEach(k=>{if(vizXYZ[k].length>90)vizXYZ[k].shift()})}
  feedVal(50+Math.sin(vizT/6)*25,'DEMO PREVIEW — অ্যাপে live')}
};
const _drawMon17=drawMon;
drawMon=function(){
 if(vizKind!=='xyz'&&vizKind!=='map'){_drawMon17();return}
 const c=document.getElementById('mon');if(!c)return;const x=c.getContext('2d'),W=800,H=420;
 x.fillStyle='#050B16';x.fillRect(0,0,W,H);
 x.strokeStyle='#00E5FF22';for(let i=0;i<W;i+=40){x.beginPath();x.moveTo(i,0);x.lineTo(i,H);x.stroke()}
 for(let i=0;i<H;i+=40){x.beginPath();x.moveTo(0,i);x.lineTo(W,i);x.stroke()}
 x.fillStyle='#00E5FF';x.font='bold 26px system-ui';x.fillText(vizName.toUpperCase(),24,40);
 x.fillStyle='#A78BFA';x.font='20px system-ui';
 if(vizKind==='xyz'){
  const unit=/Magnet|EMF|Metal/.test(vizName)?'µT':/Gyro/.test(vizName)?'rad/s':'m/s²';
  x.fillText('XYZ GRAPH • '+unit,24,68);
  const all=[...vizXYZ.x,...vizXYZ.y,...vizXYZ.z];
  let lo=all.length?Math.min(...all):-1,hi=all.length?Math.max(...all):1;
  if(hi-lo<2){hi+=1;lo-=1}const pad=(hi-lo)*.15;hi+=pad;lo-=pad;
  const Y=v=>H-55-((v-lo)/(hi-lo))*285;
  x.strokeStyle='#ffffff33';x.beginPath();x.moveTo(24,Y(0));x.lineTo(W-24,Y(0));x.stroke();
  [['x','#FF304F'],['y','#00E676'],['z','#00E5FF']].forEach(([k,col],idx)=>{
   const h=vizXYZ[k];x.strokeStyle=col;x.lineWidth=4;x.shadowColor=col;x.shadowBlur=10;x.beginPath();
   h.forEach((v,i)=>{const px=24+i*(752/Math.max(1,h.length-1));i?x.lineTo(px,Y(v)):x.moveTo(px,Y(v))});x.stroke();x.shadowBlur=0;
   x.fillStyle=col;x.font='bold 24px system-ui';
   x.fillText(k.toUpperCase()+' '+(h.length?h[h.length-1].toFixed(1):'—'),24+idx*210,105)});
  x.fillStyle='#fff';x.font='bold 40px system-ui';x.textAlign='right';
  x.fillText((vizVal==null?'—':vizVal.toFixed(1))+' '+unit,W-24,68);x.textAlign='left';
 }else{ /* map pin */
  x.fillText('GPS MAP PIN • km/h',24,68);
  x.strokeStyle='#1677FF55';x.lineWidth=10;
  x.beginPath();x.moveTo(0,300);x.bezierCurveTo(220,240,420,340,800,250);x.stroke();
  x.beginPath();x.moveTo(180,420);x.bezierCurveTo(300,260,520,190,760,60);x.stroke();
  const cx=400,cy=225;
  x.strokeStyle='#00E5FF88';x.lineWidth=3;x.beginPath();x.arc(cx,cy,70+10*Math.sin(vizT/4),0,7);x.stroke();
  x.fillStyle='#FF304F';x.beginPath();x.arc(cx,cy-28,26,0,7);x.fill();
  x.beginPath();x.moveTo(cx-20,cy-12);x.lineTo(cx+20,cy-12);x.lineTo(cx,cy+34);x.closePath();x.fill();
  x.fillStyle='#fff';x.beginPath();x.arc(cx,cy-28,11,0,7);x.fill();
  x.font='bold 46px system-ui';x.textAlign='center';
  x.fillText((vizVal==null?'0.0':vizVal.toFixed(1))+' km/h',cx,395);x.textAlign='left';
  x.fillStyle='#A78BFA';x.font='21px system-ui';
  x.fillText(typeof gpsPos!=='undefined'&&gpsPos?gpsPos.latitude.toFixed(5)+', '+gpsPos.longitude.toFixed(5)+'  ±'+Math.round(gpsPos.accuracy)+' m':'ON চাপলে অবস্থান আসবে — Location অনুমতি দাও',24,105);
 }
 const mv=document.getElementById('monVal'),ms=document.getElementById('monStats'),mt=document.getElementById('monStatus');
 const h=vizHist.length?vizHist:[0];
 if(mv)mv.textContent=vizVal==null?'—':vizVal.toFixed(2);
 if(ms)ms.textContent='min '+Math.min(...h).toFixed(1)+' · avg '+(h.reduce((a,b)=>a+b,0)/h.length).toFixed(1)+' · max '+Math.max(...h).toFixed(1);
 if(mt)mt.textContent=vizStatus||'MONITOR';
};
/* every tool: detailed live card + GPS permission/map buttons */
const _open17=openTool;
openTool=function(name){_open17(name);const t=curTool;if(!t)return;
 let extra='';
 if(/GPS Speed|Location Share|Compass Map|Distance Measure/.test(name))
  extra='<div class="row"><button class="btn" onclick="openMap()">🗺️ ম্যাপে পিন দেখো</button>'
       +'<button class="btn" onclick="askGPSPerm()">📍 Location অনুমতি</button></div>';
 tbody.insertAdjacentHTML('beforeend',extra+
  '<div class="guideCard"><h3>📊 বিস্তারিত স্ক্রিন — '+esc(t.name)+'</h3>'
  +'<div class="row"><span>অবস্থা: <b id="detStatus">—</b></span><span>এখন: <b id="detNow">—</b></span></div>'
  +'<div class="row"><span>সর্বনিম্ন: <b id="detMin">—</b></span><span>গড়: <b id="detAvg">—</b></span><span>সর্বোচ্চ: <b id="detMax">—</b></span></div>'
  +'<p class="note">Background-এ গেলে টুল থামবে, ফিরে এলে নিজে আবার চালু হবে। OFF চাপলে পুরোপুরি বন্ধ।</p></div>');
};
function askGPSPerm(){if(!navigator.geolocation){out('GPS নেই এই ডিভাইসে');return}
 navigator.geolocation.getCurrentPosition(p=>{gpsPos=p.coords;out('✅ Location অনুমতি আছে: '+p.coords.latitude.toFixed(5)+', '+p.coords.longitude.toFixed(5))},
  e=>out('❌ Location অনুমতি নেই — ফোনের Settings → Apps → CYBER TOOL X → Permissions → Location → Allow করো'))}
setInterval(()=>{const ds=$('detStatus');if(!ds)return;
 ds.textContent=powerOn?(vizStatus||'LIVE'):'বন্ধ (OFF)';
 const dn=$('detNow');if(dn)dn.textContent=vizVal==null?'—':vizVal.toFixed(2);
 if(vizHist.length){const a=$('detMin'),b=$('detAvg'),c2=$('detMax');
  if(a)a.textContent=Math.min(...vizHist).toFixed(1);
  if(b)b.textContent=(vizHist.reduce((s,v)=>s+v,0)/vizHist.length).toFixed(1);
  if(c2)c2.textContent=Math.max(...vizHist).toFixed(1)}},700);
"""
# insert before closing script tag (last occurrence)
idx = html.rfind("</script>")
assert idx > 0
html = html[:idx] + block + html[idx:]
html = html.replace("v1.6.0", "v1.7.0").replace("1.6.0", "1.7.0")
html_p.write_text(html, encoding="utf-8")
(ROOT / "android/app/src/main/assets/index.html").write_text(html, encoding="utf-8")
kt = kt.replace('"1.6.0"', '"1.7.0"')
kt_p.write_text(kt, encoding="utf-8")
g = gradle_p.read_text().replace("versionCode 8", "versionCode 9").replace("versionName '1.6.0'", "versionName '1.7.0'")
gradle_p.write_text(g)
print("v1.7.0 patched, html bytes", len(html.encode()))
