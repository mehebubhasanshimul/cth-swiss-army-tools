import pathlib, re
root=pathlib.Path(__file__).parent

# --- Manifest: INTERNET already there; add ACCESS_NETWORK_STATE + cleartext (port scanner http://) ---
mf=root/'android/app/src/main/AndroidManifest.xml'
s=mf.read_text()
if 'ACCESS_NETWORK_STATE' not in s:
    s=s.replace('<uses-permission android:name="android.permission.INTERNET"/>',
      '<uses-permission android:name="android.permission.INTERNET"/><uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>')
if 'usesCleartextTraffic' not in s:
    s=s.replace('<application ', '<application android:usesCleartextTraffic="true" android:networkSecurityConfig="@xml/network_security_config" ')
mf.write_text(s)
(root/'android/app/src/main/res/xml/network_security_config.xml').write_text(
'''<?xml version="1.0" encoding="utf-8"?>
<!-- CYBER TOOL X: HTTPS everywhere for update/GitHub; cleartext only so the
     Port Scanner / Ping tools can probe plain http:// hosts the user types. -->
<network-security-config>
    <base-config cleartextTrafficPermitted="true">
        <trust-anchors><certificates src="system"/></trust-anchors>
    </base-config>
</network-security-config>
''')

# --- MainActivity: WebView internet settings + robust update check ---
kt=root/'android/app/src/main/java/com/cyberteamhelp/swissarmy/MainActivity.kt'
s=kt.read_text()
s=s.replace('import android.net.wifi.WifiManager',
 'import android.net.wifi.WifiManager\nimport android.net.ConnectivityManager\nimport android.net.NetworkCapabilities')
old_web='web=WebView(this);web.settings.javaScriptEnabled=true;web.settings.mediaPlaybackRequiresUserGesture=false;'
new_web=('web=WebView(this);web.settings.javaScriptEnabled=true;web.settings.domStorageEnabled=true;web.settings.databaseEnabled=true;'
 'web.settings.mediaPlaybackRequiresUserGesture=false;web.settings.cacheMode=WebSettings.LOAD_DEFAULT;'
 'web.settings.mixedContentMode=WebSettings.MIXED_CONTENT_ALWAYS_ALLOW;web.settings.allowFileAccess=true;'
 'web.settings.allowContentAccess=true;web.settings.loadsImagesAutomatically=true;web.setNetworkAvailable(true);'
 'web.settings.userAgentString=web.settings.userAgentString+" CYBER-TOOL-X/"+appVersionSafe()+";')
s=s.replace(old_web,new_web) if old_web in s else s
# helper for UA before web exists (appVersion uses packageManager, fine) - add alias
s=s.replace('inner class Bridge{','fun appVersionSafe():String=try{packageManager.getPackageInfo(packageName,0).versionName?:"1.5.1"}catch(e:Exception){"1.5.1"}\n inner class Bridge{')
s=s.replace('?:"1.5.0"}catch(e:Exception){"1.5.0"}','?:"1.5.1"}catch(e:Exception){"1.5.1"}')

# Replace checkUpdate whole line with robust version
start=s.index('  @JavascriptInterface fun checkUpdate()')
end=s.index('\n',start)
new_check=r'''  @JavascriptInterface fun checkUpdate():String{
   // v1.5.1: explicit User-Agent (GitHub API 403s without one), status-code +
   // errorStream reading (real reason, not a swallowed exception), retry, and
   // a github.com redirect fallback if api.github.com is unreachable.
   fun online():Boolean{return try{val cm=getSystemService(CONNECTIVITY_SERVICE) as ConnectivityManager;val n=cm.activeNetwork?:return false;val c=cm.getNetworkCapabilities(n)?:return false;c.hasCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET)}catch(e:Exception){true}}
   if(!online())return JSONObject().put("error","ফোনে ইন্টারনেট সংযোগ নেই — WiFi/মোবাইল ডেটা চালু করে আবার চেষ্টা করো").put("current",appVersion()).toString()
   var lastErr="অজানা সমস্যা"
   for(attempt in 1..3){
    try{
     val c=(URL("https://api.github.com/repos/mehebubhasanshimul/cth-swiss-army-tools/releases/latest").openConnection() as HttpURLConnection).apply{
      connectTimeout=10000;readTimeout=10000;instanceFollowRedirects=true
      setRequestProperty("Accept","application/vnd.github+json")
      setRequestProperty("User-Agent","CYBER-TOOL-X/"+appVersion()+" (Android; CYBER TEAM HELP)")
      setRequestProperty("X-GitHub-Api-Version","2022-11-28")}
     val code=c.responseCode
     val body=(if(code in 200..299)c.inputStream else c.errorStream)?.bufferedReader()?.readText()?:""
     if(code==200){
      val j=JSONObject(body);var apk="";val a=j.optJSONArray("assets")
      if(a!=null)for(i in 0 until a.length()){val x=a.getJSONObject(i);if(x.optString("name").endsWith(".apk"))apk=x.optString("browser_download_url")}
      if(j.optString("tag_name").isNotEmpty()&&apk.isNotEmpty())
       return JSONObject().put("tag",j.optString("tag_name")).put("notes",j.optString("body").take(600)).put("apk",apk).put("current",appVersion()).put("source","api").toString()
      lastErr="GitHub release-এ APK পাওয়া যায়নি"
     }else{
      val msg=try{JSONObject(body).optString("message")}catch(e:Exception){""}
      lastErr="GitHub API HTTP $code"+(if(msg.isNotEmpty())" — $msg" else "")
      if(code==403||code==429)lastErr+=" (rate limit হতে পারে, কিছুক্ষণ পরে আবার চেষ্টা করো)"
     }
    }catch(e:Exception){lastErr=(e.javaClass.simpleName)+": "+(e.message?:"নেটওয়ার্ক সমস্যা")}
    if(attempt<3)try{Thread.sleep(1200)}catch(e:Exception){}
   }
   // Fallback: github.com latest-release redirect -> tag -> known APK asset name
   try{
    val c=(URL("https://github.com/mehebubhasanshimul/cth-swiss-army-tools/releases/latest").openConnection() as HttpURLConnection).apply{
     connectTimeout=10000;readTimeout=10000;instanceFollowRedirects=false
     setRequestProperty("User-Agent","CYBER-TOOL-X/"+appVersion()+" (Android; CYBER TEAM HELP)")}
    val loc=c.getHeaderField("Location")?:""
    val tag=loc.substringAfterLast("/tag/","").substringBefore("?").trim()
    if(tag.startsWith("v"))
     return JSONObject().put("tag",tag).put("notes","CYBER TOOL X $tag").put("apk","https://github.com/mehebubhasanshimul/cth-swiss-army-tools/releases/download/$tag/app-debug.apk").put("current",appVersion()).put("source","redirect").toString()
    lastErr+="; fallback redirect-এ tag পাওয়া যায়নি (HTTP "+c.responseCode+")"
   }catch(e:Exception){lastErr+="; fallback: "+(e.message?:"ব্যর্থ")}
   return JSONObject().put("error",lastErr).put("current",appVersion()).toString()}'''
s=s[:start]+new_check+s[end:]
# downloadUpdate: UA + status check
s=s.replace('val conn=(URL(url).openConnection() as HttpURLConnection).apply{connectTimeout=30000;readTimeout=60000;instanceFollowRedirects=true}',
 'val conn=(URL(url).openConnection() as HttpURLConnection).apply{connectTimeout=30000;readTimeout=60000;instanceFollowRedirects=true;setRequestProperty("User-Agent","CYBER-TOOL-X/"+appVersion()+" (Android; CYBER TEAM HELP)")}\n    if(conn.responseCode !in 200..299)throw IllegalStateException("ডাউনলোড HTTP "+conn.responseCode)')
kt.write_text(s)

# --- index.html: show real error + WebView fetch fallback + checking state ---
html=root/'index.html'; h=html.read_text()
old="function checkForUpdate(manual){const B=window.AndroidTools;if(!(B&&B.checkUpdate)){if(manual)upd.textContent='অ্যাপে খুললে আপডেট চেক হবে।';return}  setTimeout(()=>{try{const r=JSON.parse(B.checkUpdate());if(r.error||!r.tag||!r.apk){if(manual)upd.textContent='আপডেট চেক হয়নি — ইন্টারনেট দেখো।';return}"
new=("function showUpdResult(r,manual){const cur=r.current||AndroidTools.appVersion();if(verCmp(r.tag,cur)<=0){if(manual)upd.textContent='✅ তুমি latest v'+cur+' ব্যবহার করছো।';return true}"
 "const snooze=+localStorage.getItem('updSnooze_'+r.tag)||0;if(!manual&&Date.now()-snooze<24*3600*1000)return true;"
 "updInfo=r;updVer.textContent='তোমার v'+cur+' → নতুন '+r.tag;updNotes.textContent=(r.notes||'').slice(0,300);updWrap.style.display='flex';return true}"
 "async function webFallbackUpdate(manual,prevErr){try{const res=await fetch('https://api.github.com/repos/mehebubhasanshimul/cth-swiss-army-tools/releases/latest',{cache:'no-store',headers:{'Accept':'application/vnd.github+json'}});"
 "if(!res.ok)throw new Error('GitHub API HTTP '+res.status);const j=await res.json();const a=(j.assets||[]).find(x=>x.name.endsWith('.apk'));"
 "if(!j.tag_name||!a)throw new Error('release-এ APK নেই');showUpdResult({tag:j.tag_name,notes:j.body||'',apk:a.browser_download_url,current:AndroidTools.appVersion()},manual)}"
 "catch(e){if(manual)upd.textContent='❌ আপডেট চেক হয়নি। কারণ: '+(prevErr||'')+' | WebView: '+e.message+' — WiFi/ডেটা চালু আছে কিনা, অ্যাপের ডেটা পারমিশন (Settings→Apps→CYBER TOOL X→Mobile data & WiFi) দেখো।'}}"
 "function checkForUpdate(manual){const B=window.AndroidTools;if(!(B&&B.checkUpdate)){if(manual)upd.textContent='অ্যাপে খুললে আপডেট চেক হবে।';return}"
 "if(manual)upd.textContent='⏳ আপডেট চেক হচ্ছে…';"
 "setTimeout(()=>{try{const r=JSON.parse(B.checkUpdate());if(r.error||!r.tag||!r.apk){webFallbackUpdate(manual,r.error||'tag/APK পাওয়া যায়নি');return}")
assert old in h, 'update JS anchor missing'
h=h.replace(old,new)
# remove now-duplicated success tail inside checkForUpdate
old_tail="  const cur=r.current||B.appVersion();if(verCmp(r.tag,cur)<=0){if(manual)upd.textContent='✅ তুমি latest v'+cur+' ব্যবহার করছো।';return}  const snooze=+localStorage.getItem('updSnooze_'+r.tag)||0;if(!manual&&Date.now()-snooze<24*3600*1000)return;  updInfo=r;updVer.textContent='তোমার v'+cur+' → নতুন '+r.tag;updNotes.textContent=(r.notes||'').slice(0,300);updWrap.style.display='flex';  }catch(e){if(manual)upd.textContent='আপডেট চেক ব্যর্থ।'}},manual?0:1200)}"
new_tail="  showUpdResult(r,manual);  }catch(e){webFallbackUpdate(manual,e.message)}},manual?0:1200)}"
assert old_tail in h, 'update JS tail missing'
h=h.replace(old_tail,new_tail)
h=h.replace('v1.5.0','v1.5.1')
html.write_text(h)
(root/'android/app/src/main/assets/index.html').write_text(h)

# --- version bump ---
bg=root/'android/app/build.gradle'; b=bg.read_text()
b=b.replace('versionCode 6','versionCode 7').replace("versionName '1.5.0'","versionName '1.5.1'")
bg.write_text(b)
print('v1.5.1 patched')
