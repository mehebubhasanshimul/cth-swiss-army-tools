import pathlib
p=pathlib.Path(__file__).parent
f=p/'index.html'; s=f.read_text()
s=s.replace("1.4.0","1.5.0")
# bug fixes
s=s.replace("togglePower(false)}},1000)}","powerOn=false;setPowerUI()}},1000)}")
s=s.replace("const o=$('out');if(o&&powerOn&&!/Metal|EMF/.test(vizName))o.textContent=txt;","")
s=s.replace("out('Demo preview — আসল live মান Android অ্যাপে সেন্সর থেকে আসবে।',50+Math.sin(Date.now()/900)*25);","out('⏳ সেন্সরের মান আসছে… না এলে এই ফোনে ওই সেন্সর নেই / অনুমতি লাগবে।');")
s=s.replace("extraTimers.push(setInterval(()=>{},1e9));","")
css="""
<style>
@keyframes ctxGlow{0%,100%{box-shadow:0 0 14px #00E5FF33}50%{box-shadow:0 0 30px #00E5FF88}}
@keyframes ctxSlide{from{opacity:0;transform:translateX(26px)}to{opacity:1;transform:none}}
@keyframes ctxScan{0%{top:-10%}100%{top:110%}}
@keyframes ctxPulse{0%,100%{transform:scale(1)}50%{transform:scale(1.06)}}
.screen.on{animation:ctxSlide .28s ease}
.card{transition:transform .18s,box-shadow .18s;cursor:pointer}
.card:active{transform:scale(.96)}
.monitor{position:relative;overflow:hidden;animation:ctxGlow 2.6s infinite}
.monitor::after{content:"";position:absolute;left:0;right:0;height:44px;background:linear-gradient(180deg,transparent,#00E5FF22,transparent);animation:ctxScan 3.2s linear infinite;pointer-events:none}
.guideCard,.resultCard{background:linear-gradient(160deg,#0B1930ee,#050B16ee);border:1px solid #00E5FF77;border-radius:20px;padding:14px;margin:12px 0;box-shadow:0 0 20px #1677FF33}
.guideCard h3,.resultCard h3{margin:0 0 8px;color:#00E5FF}
.guideCard li{margin:5px 0;line-height:1.55}
.meaning{font-size:17px;line-height:1.6;background:#00E5FF14;border-left:4px solid #00E5FF;border-radius:12px;padding:10px 12px;margin:8px 0}
#resultScreen{position:fixed;inset:0;z-index:80;background:linear-gradient(180deg,#050B16f5,#0B1930f8);overflow:auto;padding:16px 16px 90px;display:none}
#resultScreen.on{display:block;animation:ctxSlide .28s ease}
.resultBig{font-size:34px;font-weight:900;text-align:center;color:#00E5FF;text-shadow:0 0 24px #00E5FF88;margin:18px 0;word-break:break-word;animation:ctxPulse 2s infinite}
.statGrid{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;text-align:center}
.statGrid div{background:#0B1930;border:1px solid #00E5FF55;border-radius:14px;padding:10px}
.backBar{display:flex;gap:8px;align-items:center;margin:8px 0}
.favBtn{font-size:20px}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style>
"""
s=s.replace("</style>",css+"</style>",1) if False else s.replace("<header>",css+"<header>",1)
result_html='''
<section id="resultScreen" aria-label="Result">
 <div class="backBar"><button class="btn" onclick="closeResult()">← ব্যাক</button><b>📊 রেজাল্ট স্ক্রিন</b></div>
 <div class="resultCard"><h3 id="resTitle">—</h3><div class="resultBig" id="resBig">—</div>
 <div class="meaning" id="resMeaning">টুল ON করলে এখানে মানের মানে দেখাবে।</div>
 <div class="statGrid"><div>সর্বনিম্ন<br><b id="resMin">—</b></div><div>গড়<br><b id="resAvg">—</b></div><div>সর্বোচ্চ<br><b id="resMax">—</b></div></div>
 <p class="note" id="resGuide"></p>
 <div class="row"><button class="btn" onclick="copyResult()">📋 কপি</button><button class="btn" onclick="shareResult()">🔗 শেয়ার</button><button class="btn" onclick="closeResult()">← টুলে ফিরো</button></div></div>
</section>
'''
s=s.replace('<nav class="tabs"',result_html+'<nav class="tabs"',1)
js=r'''
/* ===== v1.5.0 guide + meaning + result + back + pro ===== */
const GUIDE_EXTRA={
'Magnetometer':['চারপাশের চৌম্বক ক্ষেত্র µT এককে মাপে।','সাধারণ পৃথিবীর ক্ষেত্র প্রায় 25–65 µT। হঠাৎ বেশি মানে কাছে ধাতু/চুম্বক/স্পিকার আছে।'],
'Metal Detector Pro':['ধাতু কাছে এলে চৌম্বক মান বদলায়।','baseline থেকে +12 µT-এর বেশি বাড়লে বিপ/ভাইব্রেশন = ধাতু খুব কাছে। দেয়ালের ভিতরের তার/পাইপেও বাড়তে পারে।'],
'EMF Detector':['তড়িৎচৌম্বক ক্ষেত্রের ইঙ্গিত দেয়।','মান বেশি = কাছে চার্জার, মোটর, স্পিকার বা তার। এটা পেশাদার EMF মিটার নয়।'],
'WiFi Analyzer':['কানেক্ট করা WiFi-এর শক্তি dBm-এ দেখায়।','-30 থেকে -50 dBm চমৎকার, -60 ভালো, -70 দুর্বল, -80-এর নিচে খুব দুর্বল — রাউটারের কাছে যাও।'],
'WiFi Scanner':['আশপাশের WiFi নেটওয়ার্ক ও শক্তি দেখায়।','dBm যত 0-এর কাছে (যেমন -45), সিগন্যাল তত শক্তিশালী। -80 মানে দূরে/দুর্বল।'],
'Decibel Meter':['শব্দের জোর মাপে।','dBFS 0-এর কাছে মানে খুব জোরে শব্দ (ক্লিপিং হতে পারে), -40 মানে মাঝারি, -60-এর নিচে শান্ত। আসল dB SPL নয়, আনুমানিক।'],
'Sound Level Graph':['শব্দের জোর সময়ের সাথে গ্রাফে দেখায়।','বার যত উঁচু, শব্দ তত জোরে। হঠাৎ লাফ মানে হঠাৎ জোরে শব্দ।'],
'Compass':['কোন দিকে মুখ করে আছো দেখায়।','0° = উত্তর, 90° = পূর্ব, 180° = দক্ষিণ, 270° = পশ্চিম। ধাতু/চুম্বক থেকে দূরে ধরে মাপো।'],
'Light':['আলোর পরিমাণ lux-এ মাপে।','0–10 lux অন্ধকার, 100–300 ঘরের আলো, 1000+ উজ্জ্বল, রোদে 10000+।'],
'Lux Meter':['আলোর পরিমাণ lux-এ মাপে।','0–10 অন্ধকার, 100–300 ঘর, 1000+ উজ্জ্বল দিনের আলো।'],
'Barometer':['বাতাসের চাপ hPa-তে মাপে।','সমুদ্রপৃষ্ঠে স্বাভাবিক প্রায় 1013 hPa। কমতে থাকলে বৃষ্টি/ঝড়ের সম্ভাবনা বাড়ে।'],
'Battery Info':['ব্যাটারির চার্জ, তাপমাত্রা ও ভোল্টেজ।','তাপমাত্রা 45°C-এর বেশি হলে ফোন ঠান্ডা হতে দাও, চার্জিং বন্ধ রাখো।'],
'Ping':['সার্ভারে যেতে-আসতে কত সময় লাগে (ms)।','50ms-এর নিচে দ্রুত, 100–200 মাঝারি, 300+ ধীর — নেটওয়ার্ক দুর্বল।'],
'GPS Speed':['GPS দিয়ে গতি ও অবস্থান।','±m যত কম, অবস্থান তত নির্ভুল। খোলা আকাশের নিচে সবচেয়ে ভালো কাজ করে।'],
'Heart Rate':['হৃদস্পন্দন bpm-এ (সেন্সর থাকলে)।','বিশ্রামে সাধারণত 60–100 bpm। এটা চিকিৎসা যন্ত্র নয়।'],
'Proximity':['ফোনের সামনে কিছু কত কাছে (cm)।','0 cm মানে কিছু একদম কাছে (কানে ধরলে স্ক্রিন বন্ধ হয় এজন্যই)।'],
'Step Counter':['ফোন চালু হওয়ার পর মোট পদক্ষেপ।','হাঁটলে সংখ্যা বাড়বে। পকেটে রাখলে সবচেয়ে ঠিক গোনে।'],
'Humidity':['বাতাসে আর্দ্রতা %।','40–60% আরামদায়ক, 80%+ ভ্যাপসা গরম লাগে।'],
'Temperature':['চারপাশের তাপমাত্রা °C (সেন্সর থাকলে)।','বেশিরভাগ ফোনে এই সেন্সর থাকে না — তখন unavailable দেখাবে।'],
'Accelerometer':['ফোনের নড়াচড়া/ঝাঁকুনি m/s²-এ।','স্থির থাকলে মোট প্রায় 9.8 (মাধ্যাকর্ষণ)। বেশি মানে ঝাঁকুনি/পড়ে যাওয়া।'],
'Gyroscope':['ফোন কত দ্রুত ঘুরছে rad/s-এ।','0-এর কাছে মানে স্থির, মান বাড়লে দ্রুত ঘূর্ণন।'],
'Gravity':['মাধ্যাকর্ষণের দিক ও জোর।','স্থির ফোনে মোট প্রায় 9.8 m/s²। কোন অক্ষে বেশি, ফোন সেদিকে হেলানো।'],
'Level Tool':['পৃষ্ঠ সমান আছে কিনা ঝোঁকের ডিগ্রিতে।','0°-এর কাছে মানে সমান/লেভেল।'],
'Audio Spectrum':['শব্দের কোন ফ্রিকোয়েন্সি কত জোরে — বার গ্রাফ।','বামে বেস (গভীর শব্দ), ডানে ট্রেবল (চিকন শব্দ)। উঁচু বার = ওই সুর জোরে।'],
'Tuner':['শব্দের সুর (Hz) ও নোটের নাম।','গিটারের A তার = 440 Hz। নোট মিললে টিউন ঠিক।'],
'Motion Detector':['ক্যামেরায় নড়াচড়া ধরে।','মান 14-এর বেশি হলে নড়াচড়া আছে বলে ধরা হয়।'],
'RTL-SDR Waterfall':['রেডিও স্পেকট্রামের ছবি (waterfall)।','এখন DEMO — আসল লাইভের জন্য OTG RTL-SDR dongle লাগবে। উজ্জ্বল রঙ = শক্তিশালী সিগন্যাল।'],
'ADS-B Aircraft Tracker':['বিমানের সিগন্যাল ম্যাপে দেখানোর টুল।','এখন DEMO — লাইভের জন্য 1090MHz SDR dongle + antenna লাগবে।'],
'SSTV Decoder':['রেডিও শব্দ থেকে ছবি বানানোর প্রস্তুতি।','ON করলে মাইকের tone/spectrum দেখবে; পূর্ণ decode-এ পরিষ্কার radio audio লাগে।'],
'APRS Decoder':['অ্যামেচার রেডিও অবস্থান-সিগন্যালের প্রস্তুতি।','ON করলে মাইকের tone দেখবে; পূর্ণ decode-এ পরিষ্কার radio audio লাগে।'],
'RF Heatmap':['জায়গায় জায়গায় সিগন্যাল শক্তির ম্যাপ।','হেঁটে হেঁটে পয়েন্ট রাখো — dBm 0-এর কাছে হলে ওই জায়গায় সিগন্যাল শক্তিশালী।'],
};
function guideFor(t){
 const g=GUIDE_EXTRA[t.name];
 const what=g?g[0]:('এই টুল: '+t.name+' ('+t.cat+')। ON চাপলে চালু হবে, OFF চাপলে ক্যামেরা/মাইক/টাইমারসহ সব বন্ধ।');
 const mean=g?g[1]:'মনিটরে বড় মানটা হলো এখনকার রেজাল্ট; min/avg/max দিয়ে বুঝবে মান কতটা ওঠানামা করছে। LIVE লেখা থাকলে আসল ডেটা, DEMO থাকলে নমুনা।';
 return {what,mean};
}
function meaningFor(name,text,val){
 const t=TOOLS.find(x=>x.name==name);const base=t?guideFor(t).mean:'';
 if(val==null||isNaN(val))return base;
 let extra='';
 if(/WiFi/.test(name)&&/dBm/.test(text))extra=val>=-50?'✅ এখন সিগন্যাল চমৎকার।':val>=-65?'✅ এখন সিগন্যাল ভালো।':val>=-75?'⚠️ এখন সিগন্যাল দুর্বল — রাউটারের কাছে যাও।':'❌ এখন সিগন্যাল খুব দুর্বল।';
 else if(/Magnet|Metal|EMF/.test(name))extra=val>90?'⚠️ মান অনেক বেশি — কাছে ধাতু/চুম্বক আছে।':val>65?'কাছে কিছু ধাতব জিনিস থাকতে পারে।':'✅ স্বাভাবিক পৃথিবীর ক্ষেত্রের মধ্যে।';
 else if(/Light|Lux/.test(name))extra=val<10?'🌑 অন্ধকার।':val<300?'💡 ঘরের আলো।':val<1000?'☀️ উজ্জ্বল আলো।':'🌞 খুব উজ্জ্বল / রোদ।';
 else if(/Decibel|Sound/.test(name))extra=val>-15?'🔊 খুব জোরে শব্দ!':val>-40?'শব্দ মাঝারি।':'🔇 শান্ত পরিবেশ।';
 else if(/Battery Info/.test(name))extra=val<=20?'🪫 চার্জ কম — চার্জে দাও।':val>=80?'🔋 চার্জ ভালো আছে।':'চার্জ মাঝারি।';
 else if(/Ping/.test(name))extra=val<60?'✅ নেটওয়ার্ক দ্রুত।':val<200?'নেটওয়ার্ক মাঝারি।':'⚠️ নেটওয়ার্ক ধীর।';
 else if(/Compass/.test(name)){const d=['উত্তর','উত্তর-পূর্ব','পূর্ব','দক্ষিণ-পূর্ব','দক্ষিণ','দক্ষিণ-পশ্চিম','পশ্চিম','উত্তর-পশ্চিম'];extra='🧭 তুমি এখন '+d[Math.round(((val%360)+360)%360/45)%8]+' দিকে মুখ করে আছো।'}
 return (extra?extra+' ':'')+base;
}
let lastResult={title:'',text:'—',val:null};
function refreshResult(){
 const name=curTool?curTool.name:'';const o=$('out');const txt=o?o.textContent:'—';
 const m=String(txt).match(/-?\d+(\.\d+)?/);const val=m?parseFloat(m[0]):vizVal;
 lastResult={title:name,text:txt,val};
 const rm=$('resMeaning');if(rm)rm.textContent=meaningFor(name,txt,val);
 const im=$('inlineMeaning');if(im)im.textContent=meaningFor(name,txt,val);
 const rt=$('resTitle');if(rt)rt.textContent=(curTool?curTool.icon+' ':'')+name+' — রেজাল্ট';
 const rb=$('resBig');if(rb)rb.textContent=txt;
 if(vizHist.length){const mn=Math.min(...vizHist),mx=Math.max(...vizHist),av=vizHist.reduce((a,b)=>a+b,0)/vizHist.length;
  $('resMin').textContent=mn.toFixed(1);$('resAvg').textContent=av.toFixed(1);$('resMax').textContent=mx.toFixed(1);}
 const rg=$('resGuide');if(rg&&curTool)rg.textContent='ℹ️ '+guideFor(curTool).what;
}
const _out15=out;out=function(txt,val){_out15(txt,val);refreshResult()};
function openResult(){refreshResult();$('resultScreen').classList.add('on');try{history.pushState({ctx:'result'},'')}catch(e){}}
function closeResult(){$('resultScreen').classList.remove('on')}
function copyResult(){const t=lastResult.title+': '+lastResult.text+'\n'+meaningFor(lastResult.title,lastResult.text,lastResult.val);
 if(navigator.clipboard)navigator.clipboard.writeText(t);const rb=$('resBig');if(rb)rb.textContent='📋 কপি হয়েছে';setTimeout(refreshResult,900)}
function shareResult(){const t=lastResult.title+': '+lastResult.text+' — CYBER TOOL X';
 if(navigator.share)navigator.share({title:'CYBER TOOL X রেজাল্ট',text:t}).catch(()=>{});else copyResult()}
/* back navigation: result -> tool -> home/category -> exit */
let navStack=[];
function handleBack(){
 if($('resultScreen').classList.contains('on')){closeResult();return true}
 if(tool.classList.contains('on')){back();return true}
 if(settings.classList.contains('on')){setCat('সব');return true}
 if(cat!='সব'){setCat('সব');return true}
 return false;
}
window.addEventListener('popstate',()=>{handleBack()});
const _open15=openTool;
openTool=function(name){_open15(name);const t=curTool;if(!t)return;
 try{history.pushState({ctx:'tool',name},'')}catch(e){}
 let favs=[];try{favs=JSON.parse(localStorage.getItem('ctx_favs')||'[]')}catch(e){}
 let rec=[];try{rec=JSON.parse(localStorage.getItem('ctx_recent')||'[]')}catch(e){}
 rec=[name,...rec.filter(x=>x!=name)].slice(0,6);localStorage.setItem('ctx_recent',JSON.stringify(rec));
 const g=guideFor(t);
 tbody.insertAdjacentHTML('beforeend',
  `<div class="guideCard"><h3>📖 গাইড — ${esc(t.name)}</h3><ul>
   <li><b>কী কাজ:</b> ${esc(g.what)}</li>
   <li><b>কীভাবে:</b> উপরে ON চাপো → মনিটরে লাইভ মান দেখো → কাজ শেষে OFF চাপো (সব বন্ধ হয়ে যাবে)।</li>
   <li><b>সিগন্যালের মানে:</b> ${esc(g.mean)}</li></ul>
   <div class="meaning" id="inlineMeaning">${esc(g.mean)}</div>
   <div class="row"><button class="btn" onclick="openResult()">📊 রেজাল্ট স্ক্রিন</button>
   <button class="btn favBtn" onclick="toggleFav('${name.replace(/'/g,"\\'")}')">${favs.includes(name)?'⭐ পছন্দ':'☆ পছন্দ'}</button>
   <button class="btn" onclick="back()">← ব্যাক</button></div></div>`);
 refreshResult();
};
function toggleFav(name){let f=[];try{f=JSON.parse(localStorage.getItem('ctx_favs')||'[]')}catch(e){}
 f=f.includes(name)?f.filter(x=>x!=name):[name,...f];localStorage.setItem('ctx_favs',JSON.stringify(f));openTool(name)}
/* recent + favorites row on home */
const _render15=render;
render=function(){_render15();
 let rec=[],favs=[];try{rec=JSON.parse(localStorage.getItem('ctx_recent')||'[]');favs=JSON.parse(localStorage.getItem('ctx_favs')||'[]')}catch(e){}
 const names=[...new Set([...favs,...rec])].filter(n=>TOOLS.some(t=>t.name==n)).slice(0,6);
 let row=$('recentRow');
 if(names.length&&cat=='সব'&&!($('q').value||'')){
  if(!row){row=document.createElement('div');row.id='recentRow';row.className='guideCard';$('grid').before(row)}
  row.innerHTML='<h3>⭐ পছন্দ ও সাম্প্রতিক</h3><div class="row">'+names.map(n=>`<button class="btn" onclick="openTool('${n.replace(/'/g,"\\'")}')">${esc(n)}</button>`).join('')+'</div>';
 }else if(row)row.remove();
};
/* audit v1.5: guide+meaning+result+back for every tool */
const _audit15=runAudit;
runAudit=async function(){
 auditMode=true;let pass=0;const fails=[];
 for(const t of TOOLS){try{openTool(t.name);
   const guideOk=!!document.querySelector('.guideCard')&&!!$('inlineMeaning')&&$('inlineMeaning').textContent.length>10;
   togglePower(true);const onOk=powerOn;
   openResult();const resOk=$('resultScreen').classList.contains('on')&&$('resMeaning').textContent.length>10;
   const backOk=handleBack()===true&&!$('resultScreen').classList.contains('on');
   togglePower(false);const offOk=!powerOn&&!stream&&!audioCtx;
   if(guideOk&&onOk&&resOk&&backOk&&offOk)pass++;else fails.push(t.name);
  }catch(e){fails.push(t.name+': '+e.message)}}
 auditMode=false;back();
 const msg=`✅ অডিট v1.5: ${pass}/100 টুল ON/OFF+গাইড+মানে+রেজাল্ট+ব্যাক ঠিক`+(fails.length?` • সমস্যা: ${fails.join(', ')}`:' • কোনো সমস্যা নেই');
 const el=$('upd');if(el)el.textContent=msg;document.body.dataset.audit=msg;return msg;
};
render();
if(new URLSearchParams(location.search).get('selftest')=='1')runAudit();
'''
s=s.replace("</script></html>",js+"</script></html>")
f.write_text(s)
# sync assets + version
(p/'android/app/src/main/assets/index.html').write_text(s)
g=p/'android/app/build.gradle';t=g.read_text();t=t.replace("versionCode 5","versionCode 6").replace("versionName '1.4.0'","versionName '1.5.0'");g.write_text(t)
k=p/'android/app/src/main/java/com/cyberteamhelp/swissarmy/MainActivity.kt';kt=k.read_text()
kt=kt.replace('"1.4.0"','"1.5.0"')
if 'onBackPressed' not in kt:
 kt=kt.replace(" override fun onResume()",""" override fun onBackPressed(){web.evaluateJavascript("(window.handleBack&&handleBack())?'1':'0'"){r->if(r!="\\"1\\"")super.onBackPressed()}}
 override fun onResume()""")
k.write_text(kt)
print("patched",len(s))
