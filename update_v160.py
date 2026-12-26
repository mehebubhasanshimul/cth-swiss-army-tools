#!/usr/bin/env python3
"""CYBER TOOL X v1.6.0 — real sensor values: magnet xyz, accel/gyro magnitude,
light lux, barometer+altitude, mic dominant Hz (interpolated, note+cents),
GPS speed/location (computed-speed fallback) + WebView geolocation grant."""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).parent
html_p = ROOT / "index.html"
kt_p = ROOT / "android/app/src/main/java/com/cyberteamhelp/swissarmy/MainActivity.kt"
gradle_p = ROOT / "android/app/build.gradle"
html = html_p.read_text(encoding="utf-8")
kt = kt_p.read_text(encoding="utf-8")

def rep(s, old, new, label, count=1):
    n = s.count(old)
    assert n >= count, f"NOT FOUND ({n}): {label}"
    return s.replace(old, new, count)

# ---------- Kotlin: geolocation grant (GPS was blocked in WebView) ----------
kt = rep(kt,
 'web.webChromeClient=object:WebChromeClient(){override fun onPermissionRequest(r:PermissionRequest){r.grant(r.resources)}}',
 'web.webChromeClient=object:WebChromeClient(){override fun onPermissionRequest(r:PermissionRequest){r.grant(r.resources)}'
 'override fun onGeolocationPermissionsShowPrompt(origin:String?,cb:GeolocationPermissions.Callback?){cb?.invoke(origin,true,false)}}',
 "geolocation grant")
kt = kt.replace('?:\"1.5.1\"', '?:\"1.6.0\"').replace('catch(e:Exception){\"1.5.1\"}', 'catch(e:Exception){\"1.6.0\"}')

# ---------- Kotlin: richer real sensor values + honest absent detection ----------
old_data_head = '''  @JavascriptInterface fun data(name:String):String{
   fun s(type:Int,unit:String):String=vals[type]?.joinToString(", "){String.format("%.2f",it)}?.plus(" $unit")?:"Sensor unavailable on this phone"
   return when{
    name.contains("Magnet")||name.contains("Metal")||name.contains("EMF") -> {val v=vals[Sensor.TYPE_MAGNETIC_FIELD]; if(v==null)"Magnetometer unavailable" else String.format("%.1f µT",Math.sqrt((v[0]*v[0]+v[1]*v[1]+v[2]*v[2]).toDouble()))}
    name.contains("Accel")||name.contains("Vibration")||name.contains("Free") -> s(Sensor.TYPE_ACCELEROMETER,"m/s²")
    name.contains("Gyro") -> s(Sensor.TYPE_GYROSCOPE,"rad/s")
    name.contains("Light")||name.contains("Lux") -> s(Sensor.TYPE_LIGHT,"lux")
    name.contains("Baro")||name.contains("Altimeter") -> s(Sensor.TYPE_PRESSURE,"hPa")'''
new_data_head = '''  @JavascriptInterface fun data(name:String):String{
   fun s(type:Int,unit:String):String=vals[type]?.joinToString(", "){String.format("%.2f",it)}?.plus(" $unit")?:"Sensor unavailable on this phone"
   fun absent(type:Int,label:String):String?=if(sm.getDefaultSensor(type)==null)"❌ এই ফোনে $label সেন্সর নেই" else if(vals[type]==null)"⏳ $label সেন্সর আছে, মান আসছে…" else null
   fun mag(v:FloatArray)=Math.sqrt((v[0]*v[0]+v[1]*v[1]+v[2]*v[2]).toDouble())
   return when{
    name.contains("Magnet")||name.contains("Metal")||name.contains("EMF") -> absent(Sensor.TYPE_MAGNETIC_FIELD,"Magnetometer")?:run{val v=vals[Sensor.TYPE_MAGNETIC_FIELD]!!;String.format("%.1f µT • X %.1f Y %.1f Z %.1f",mag(v),v[0],v[1],v[2])}
    name.contains("Accel")||name.contains("Vibration")||name.contains("Free") -> absent(Sensor.TYPE_ACCELEROMETER,"Accelerometer")?:run{val v=vals[Sensor.TYPE_ACCELEROMETER]!!;String.format("%.2f m/s² • X %.2f Y %.2f Z %.2f",mag(v),v[0],v[1],v[2])}
    name.contains("Gyro") -> absent(Sensor.TYPE_GYROSCOPE,"Gyroscope")?:run{val v=vals[Sensor.TYPE_GYROSCOPE]!!;val m=mag(v);String.format("%.2f rad/s (%.0f°/s) • X %.2f Y %.2f Z %.2f",m,Math.toDegrees(m),v[0],v[1],v[2])}
    name.contains("Light")||name.contains("Lux") -> absent(Sensor.TYPE_LIGHT,"Light")?:run{val v=vals[Sensor.TYPE_LIGHT]!!;String.format("%.0f lux",v[0])}
    name.contains("Altimeter") -> absent(Sensor.TYPE_PRESSURE,"Barometer")?:run{val p=vals[Sensor.TYPE_PRESSURE]!![0];String.format("%.0f m • চাপ %.1f hPa",SensorManager.getAltitude(SensorManager.PRESSURE_STANDARD_ATMOSPHERE,p),p)}
    name.contains("Baro") -> absent(Sensor.TYPE_PRESSURE,"Barometer")?:run{val p=vals[Sensor.TYPE_PRESSURE]!![0];String.format("%.1f hPa • আনুমানিক উচ্চতা %.0f m",p,SensorManager.getAltitude(SensorManager.PRESSURE_STANDARD_ATMOSPHERE,p))}'''
kt = rep(kt, old_data_head, new_data_head, "native sensor values")

# ---------- JS: Altimeter no longer fights GPS output ----------
html = rep(html,
 "if(/GPS Speed|Location Share|Compass Map|RF Heatmap|Distance Measure|Altimeter/.test(name)){startGPS(name);if(/Altimeter/.test(name))pollNative(name);return}",
 "if(/Altimeter/.test(name)){startGPS(name,true);pollNative(name);return}\n if(/GPS Speed|Location Share|Compass Map|RF Heatmap|Distance Measure/.test(name)){startGPS(name);return}",
 "altimeter routing")
# pollNative: append GPS altitude for Altimeter
html = rep(html,
 "if(window.AndroidTools){try{const txt=AndroidTools.data(name);out(txt);if(/Metal|EMF/.test(name))metalCheck(txt);return}catch(e){}}",
 "if(window.AndroidTools){try{let txt=AndroidTools.data(name);if(/Altimeter/.test(name)&&gpsPos&&gpsPos.altitude!=null)txt+=' • GPS উচ্চতা '+Math.round(gpsPos.altitude)+' m';out(txt);if(/Metal|EMF/.test(name))metalCheck(txt);return}catch(e){}}",
 "altimeter gps append")

# ---------- JS: GPS computed speed / heading / distance / error meaning ----------
old_gps = """function startGPS(name){
 if(!navigator.geolocation){out('GPS নেই এই ডিভাইসে');return}
 geoWatch=navigator.geolocation.watchPosition(p=>{gpsPos=p.coords;
  const kmh=p.coords.speed!=null?(p.coords.speed*3.6).toFixed(1):'—';
  out(`📍 ${p.coords.latitude.toFixed(5)}, ${p.coords.longitude.toFixed(5)} • গতি ${kmh} km/h • উচ্চতা ${p.coords.altitude!=null?Math.round(p.coords.altitude)+'m':'—'} • ±${Math.round(p.coords.accuracy)}m`,p.coords.speed!=null?p.coords.speed*3.6:p.coords.accuracy);
 },e=>out('GPS অনুমতি পাইনি — Allow করো'),{enableHighAccuracy:true,maximumAge:2000});
}"""
new_gps = """let gpsPrev=null,gpsDist=0,gpsMax=0;
function startGPS(name,silent){
 if(!navigator.geolocation){if(!silent)out('GPS নেই এই ডিভাইসে');return}
 gpsPrev=null;gpsDist=0;gpsMax=0;
 geoWatch=navigator.geolocation.watchPosition(p=>{const c=p.coords;gpsPos=c;
  let kmh=c.speed!=null?c.speed*3.6:null;
  if(gpsPrev){const d=haversine(gpsPrev,c),dt=(p.timestamp-gpsPrev.t)/1000;
   if(dt>0.5&&d<500){gpsDist+=d;if(kmh==null&&d>2)kmh=d/dt*3.6}}
  gpsPrev={latitude:c.latitude,longitude:c.longitude,t:p.timestamp};
  if(kmh!=null)gpsMax=Math.max(gpsMax,kmh);
  if(silent)return;
  const dirs=['উত্তর','উত্তর-পূর্ব','পূর্ব','দক্ষিণ-পূর্ব','দক্ষিণ','দক্ষিণ-পশ্চিম','পশ্চিম','উত্তর-পশ্চিম'];
  const head=c.heading!=null&&!isNaN(c.heading)?Math.round(c.heading)+'° '+dirs[Math.round(c.heading/45)%8]:'—';
  out(`📍 ${c.latitude.toFixed(5)}, ${c.longitude.toFixed(5)} • গতি ${kmh!=null?kmh.toFixed(1):'0.0'} km/h (সর্বোচ্চ ${gpsMax.toFixed(1)}) • দিক ${head} • উচ্চতা ${c.altitude!=null?Math.round(c.altitude)+' m':'—'} • দূরত্ব ${(gpsDist/1000).toFixed(2)} km • নির্ভুলতা ±${Math.round(c.accuracy)} m`,kmh||0);
 },e=>{if(!silent)out(e.code==1?'GPS অনুমতি পাইনি — Settings থেকে Location Allow করো':e.code==2?'অবস্থান পাওয়া যাচ্ছে না — খোলা আকাশের নিচে যাও, Location ON আছে কিনা দেখো':'GPS সময় শেষ — আবার ON চাপো')},{enableHighAccuracy:true,maximumAge:1000,timeout:20000});
}"""
html = rep(html, old_gps, new_gps, "gps enhance")

# ---------- JS: mic dominant frequency, parabolic interpolation + note/octave/cents ----------
old_mic = """   let peak=0,pi=0;freq.forEach((v,i)=>{if(v>peak){peak=v;pi=i}});
   const hz=Math.round(pi*audioCtx.sampleRate/an.fftSize);"""
new_mic = """   let peak=0,pi=0;freq.forEach((v,i)=>{if(v>peak){peak=v;pi=i}});
   let pf=pi;if(pi>0&&pi<freq.length-1){const a=freq[pi-1],b=freq[pi],c2=freq[pi+1],dn=(a-2*b+c2);if(dn!=0)pf=pi+0.5*(a-c2)/dn}
   const hz=peak<25?0:Math.round(pf*audioCtx.sampleRate/an.fftSize);"""
html = rep(html, old_mic, new_mic, "mic interpolation")
old_note = """else if(/Tuner|Frequency|Doppler|SSTV|APRS/.test(name)){const notes=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'];const note=hz>20?notes[Math.round(12*Math.log2(hz/440)+69)%12]:'—';out(`🎵 ${hz} Hz • ${note}${/Doppler/.test(name)?' • Δ '+(hz-lastPeak)+' Hz':''}`,hz);lastPeak=hz}"""
new_note = """else if(/Tuner|Frequency|Doppler|SSTV|APRS/.test(name)){const notes=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'];let note='— (শব্দ নেই/খুব আস্তে)';if(hz>20){const midi=69+12*Math.log2(hz/440),rm=Math.round(midi),cents=Math.round((midi-rm)*100);note=notes[((rm%12)+12)%12]+(Math.floor(rm/12)-1)+' '+(cents==0?'✓ ঠিক সুর':(cents>0?'+':'')+cents+' cents')}out(`🎵 ${hz} Hz • ${note}${/Doppler/.test(name)?' • Δ '+(hz-lastPeak)+' Hz':''}`,hz);lastPeak=hz}"""
html = rep(html, old_note, new_note, "mic note cents")

# ---------- Guides: user-listed tests + missing entries ----------
html = rep(html,
 "'Magnetometer':['চারপাশের চৌম্বক ক্ষেত্র µT এককে মাপে।','সাধারণ পৃথিবীর ক্ষেত্র প্রায় 25–65 µT। হঠাৎ বেশি মানে কাছে ধাতু/চুম্বক/স্পিকার আছে।'],",
 "'Magnetometer':['চারপাশের চৌম্বক ক্ষেত্র µT এককে মাপে (X/Y/Z অক্ষসহ)। টেস্ট: কারেন্টের তার, LED বোর্ড, স্পিকার বা চুম্বকের কাছে নিলে মান বদলাবে।','সাধারণ পৃথিবীর ক্ষেত্র প্রায় 25–65 µT। হঠাৎ বেশি মানে কাছে ধাতু/চুম্বক/স্পিকার আছে। মান না বদলালে সেন্সর নেই বা দূরে আছো।'],",
 "guide magnet")
html = rep(html,
 "'Accelerometer':['ফোনের নড়াচড়া/ঝাঁকুনি m/s²-এ।','স্থির থাকলে মোট প্রায় 9.8 (মাধ্যাকর্ষণ)। বেশি মানে ঝাঁকুনি/পড়ে যাওয়া।'],",
 "'Accelerometer':['ফোনের নড়াচড়া/কাঁপুনি m/s²-এ (মোট + X/Y/Z)। টেস্ট: ফোন ঝাঁকাও বা টেবিলে ঠোকা দাও — মান লাফ দেবে।','স্থির থাকলে মোট প্রায় 9.8 (মাধ্যাকর্ষণ)। 15+ মানে জোরে ঝাঁকুনি, হঠাৎ 0-এর কাছে মানে ফোন পড়ছে (free fall)।'],",
 "guide accel")
html = rep(html,
 "'Gyroscope':['ফোন কত দ্রুত ঘুরছে rad/s-এ।','0-এর কাছে মানে স্থির, মান বাড়লে দ্রুত ঘূর্ণন।'],",
 "'Gyroscope':['ফোন কত দ্রুত ঘুরছে rad/s ও °/s-এ। টেস্ট: ফোন ডানে-বামে ঘোরাও/কাত করো।','0-এর কাছে মানে স্থির, 1 rad/s ≈ 57°/s। মান বাড়লে দ্রুত ঘূর্ণন।'],",
 "guide gyro")
html = rep(html,
 "'Light':['আলোর পরিমাণ lux-এ মাপে।','0–10 lux অন্ধকার, 100–300 ঘরের আলো, 1000+ উজ্জ্বল, রোদে 10000+।'],",
 "'Light':['আলোর তীব্রতা lux-এ মাপে। টেস্ট: সেন্সর (সাধারণত স্ক্রিনের উপরে) আঙুলে ঢাকলে মান কমবে, টর্চের দিকে ধরলে বাড়বে।','0–10 lux অন্ধকার, 100–300 ঘরের আলো, 1000+ উজ্জ্বল, রোদে 10000+।'],",
 "guide light")
html = rep(html,
 "'Barometer':['বাতাসের চাপ hPa-তে মাপে।','সমুদ্রপৃষ্ঠে স্বাভাবিক প্রায় 1013 hPa। কমতে থাকলে বৃষ্টি/ঝড়ের সম্ভাবনা বাড়ে।'],",
 "'Barometer':['বাতাসের চাপ hPa-তে + তা থেকে আনুমানিক উচ্চতা (m)। সব ফোনে থাকে না — না থাকলে সৎভাবে জানাবে।','সমুদ্রপৃষ্ঠে স্বাভাবিক প্রায় 1013 hPa। চাপ কমতে থাকলে বৃষ্টি/ঝড়ের সম্ভাবনা, উপরে উঠলে চাপ কমে (প্রায় 12 m-এ 1.4 hPa)।'],\n'Altimeter':['চাপ থেকে উচ্চতা (m) + GPS উচ্চতা।','Barometer-ভিত্তিক উচ্চতা আবহাওয়ায় বদলায়, GPS উচ্চতা খোলা আকাশে ভালো। দুটো মিলিয়ে দেখো।'],\n'Frequency Counter':['মাইকে সবচেয়ে জোরে শব্দের ফ্রিকোয়েন্সি Hz-এ, নোট ও cents-সহ। টেস্ট: শিস দাও, গান চালাও বা টোন বাজাও।','মানুষের গলা সাধারণত 85–255 Hz, শিস 1000–3000 Hz। 0 Hz মানে শব্দ নেই/খুব আস্তে।'],\n'Location Share':['GPS অবস্থান (lat, lon) ও Google Maps লিংক শেয়ার।','±m যত কম, অবস্থান তত নির্ভুল।'],",
 "guide baro+extra")
html = rep(html,
 "'GPS Speed':['GPS দিয়ে গতি ও অবস্থান।','±m যত কম, অবস্থান তত নির্ভুল। খোলা আকাশের নিচে সবচেয়ে ভালো কাজ করে।'],",
 "'GPS Speed':['GPS দিয়ে গতি (km/h), অবস্থান, দিক, উচ্চতা ও মোট দূরত্ব। হাঁটা/গাড়িতে চললে গতি উঠবে।','±m যত কম, অবস্থান তত নির্ভুল (5–10 m ভালো)। ঘরের ভিতরে GPS দুর্বল — খোলা আকাশের নিচে সবচেয়ে ভালো।'],",
 "guide gps")

# meaningFor extras
html = rep(html,
 " else if(/Compass/.test(name))",
 " else if(/Accelerometer|Vibration/.test(name))extra=val<1?'🪂 প্রায় free fall — ফোন পড়ছে!':val<11?'✅ স্থির/স্বাভাবিক (মাধ্যাকর্ষণসহ)।':val<20?'📳 ঝাঁকুনি হচ্ছে।':'⚠️ জোরে ঝাঁকুনি/আঘাত!';\n"
 " else if(/Gyroscope/.test(name))extra=val<0.05?'✅ ফোন স্থির।':val<1?'ফোন আস্তে ঘুরছে।':'🌀 ফোন দ্রুত ঘুরছে।';\n"
 " else if(/Barometer/.test(name))extra=val<1000?'🌧️ চাপ কম — বৃষ্টি/ঝড়ের সম্ভাবনা বা উঁচু জায়গা।':val>1020?'☀️ চাপ বেশি — সাধারণত পরিষ্কার আবহাওয়া।':'✅ চাপ স্বাভাবিক।';\n"
 " else if(/GPS Speed/.test(name))extra=val<1?'🚶 স্থির/হাঁটার গতি।':val<10?'🚶 হাঁটা/দৌড়ের গতি।':val<40?'🚲 সাইকেল/রিকশার গতি।':'🚗 গাড়ির গতি — চালানোর সময় ফোন দেখো না!';\n"
 " else if(/Frequency|Tuner/.test(name))extra=val==0?'🔇 শব্দ পাচ্ছি না — কাছে এসে শব্দ করো।':val<300?'🎤 গলার/বেস শব্দের এলাকা।':val<3000?'🎵 মাঝারি সুর।':'🔔 চিকন/উঁচু সুর।';\n"
 " else if(/Compass/.test(name))",
 "meaning extras")

html = html.replace("v1.5.1", "v1.6.0").replace("1.5.1", "1.6.0")
html_p.write_text(html, encoding="utf-8")
kt_p.write_text(kt, encoding="utf-8")
(ROOT / "android/app/src/main/assets/index.html").write_text(html, encoding="utf-8")
g = gradle_p.read_text()
g = g.replace("versionCode 7", "versionCode 8").replace("versionName '1.5.1'", "versionName '1.6.0'")
gradle_p.write_text(g)
print("v1.6.0 patched OK, html bytes", len(html.encode()))
