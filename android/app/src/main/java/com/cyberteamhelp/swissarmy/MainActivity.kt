package com.cyberteamhelp.swissarmy
import android.app.Activity
import android.content.Context
import android.hardware.*
import android.hardware.camera2.CameraManager
import android.net.wifi.WifiManager
import android.net.ConnectivityManager
import android.net.NetworkCapabilities
import android.os.*
import android.webkit.*
import android.content.Intent
import androidx.core.content.FileProvider
import org.json.JSONObject
import java.io.File
import java.io.FileOutputStream
import java.net.HttpURLConnection
import java.net.URL
import kotlin.concurrent.thread
import androidx.core.app.ActivityCompat
import android.bluetooth.BluetoothManager
import android.telephony.TelephonyManager
import android.nfc.NfcAdapter
import android.content.IntentFilter
import android.content.pm.PackageManager
import androidx.core.content.ContextCompat
import android.net.Uri
object UpdateState{var stage="idle";var percent=0;var message="";fun json()=JSONObject().put("stage",stage).put("percent",percent).put("message",message).toString()}
class MainActivity:Activity(),SensorEventListener{
 lateinit var web:WebView; val vals=mutableMapOf<Int,FloatArray>(); lateinit var sm:SensorManager
 var fileCb:ValueCallback<Array<Uri>>?=null; var apkCb:String=""
 fun cyberCb(id:String,json:String){runOnUiThread{try{web.evaluateJavascript("window.__ctxNative&&__ctxNative("+JSONObject.quote(id)+","+JSONObject.quote(json)+")",null)}catch(e:Exception){}}}
 fun apkInfoJson(pi:android.content.pm.PackageInfo,size:Long):JSONObject{
  val dangerous=setOf("android.permission.CAMERA","android.permission.RECORD_AUDIO","android.permission.ACCESS_FINE_LOCATION","android.permission.ACCESS_COARSE_LOCATION","android.permission.READ_CONTACTS","android.permission.READ_SMS","android.permission.SEND_SMS","android.permission.READ_CALL_LOG","android.permission.CALL_PHONE","android.permission.READ_EXTERNAL_STORAGE","android.permission.WRITE_EXTERNAL_STORAGE","android.permission.BODY_SENSORS","android.permission.ACCESS_BACKGROUND_LOCATION","android.permission.SYSTEM_ALERT_WINDOW","android.permission.REQUEST_INSTALL_PACKAGES","android.permission.BIND_ACCESSIBILITY_SERVICE","android.permission.READ_PHONE_STATE","android.permission.GET_ACCOUNTS")
  val perms=pi.requestedPermissions?.toList()?:emptyList()
  var cert="";try{val sigs=if(Build.VERSION.SDK_INT>=28)pi.signingInfo?.apkContentsSigners else null;if(!sigs.isNullOrEmpty()){
   val md=java.security.MessageDigest.getInstance("SHA-256");cert=md.digest(sigs[0].toByteArray()).joinToString(""){"%02x".format(it)}}}catch(e:Exception){}
  val ai=pi.applicationInfo
  return JSONObject().put("ok",true).put("label",try{ai?.loadLabel(packageManager)?.toString()?:""}catch(e:Exception){""})
   .put("package",pi.packageName).put("version",pi.versionName?:"").put("versionCode",if(Build.VERSION.SDK_INT>=28)pi.longVersionCode else pi.versionCode.toLong())
   .put("minSdk",ai?.minSdkVersion?:0).put("targetSdk",ai?.targetSdkVersion?:0).put("size",size)
   .put("permissions",org.json.JSONArray(perms)).put("dangerous",org.json.JSONArray(perms.filter{it in dangerous}))
   .put("certSha256",cert)}
 override fun onActivityResult(req:Int,res:Int,data:Intent?){super.onActivityResult(req,res,data)
  if(req==7001){val uris=if(res==RESULT_OK&&data?.data!=null)arrayOf(data.data!!) else null;fileCb?.onReceiveValue(uris);fileCb=null;return}
  if(req==7002){val cb=apkCb;apkCb="";if(res!=RESULT_OK||data?.data==null){cyberCb(cb,JSONObject().put("ok",false).put("error","কোনো APK বাছা হয়নি").toString());return}
   val uri=data.data!!;thread{try{val f=java.io.File(cacheDir,"picked.apk")
     contentResolver.openInputStream(uri)?.use{input->java.io.FileOutputStream(f).use{input.copyTo(it)}}?:throw IllegalStateException("ফাইল পড়া যায়নি")
     val pi=packageManager.getPackageArchiveInfo(f.absolutePath,PackageManager.GET_PERMISSIONS or PackageManager.GET_SIGNING_CERTIFICATES)
      ?:throw IllegalStateException("এটি বৈধ APK নয়")
     pi.applicationInfo?.sourceDir=f.absolutePath;pi.applicationInfo?.publicSourceDir=f.absolutePath
     cyberCb(cb,apkInfoJson(pi,f.length()).toString())
    }catch(e:Exception){cyberCb(cb,JSONObject().put("ok",false).put("error",e.message?:"APK বিশ্লেষণ ব্যর্থ").toString())}}}}
 override fun onCreate(b:Bundle?){super.onCreate(b);ActivityCompat.requestPermissions(this,arrayOf(android.Manifest.permission.CAMERA,android.Manifest.permission.RECORD_AUDIO,android.Manifest.permission.ACCESS_FINE_LOCATION,android.Manifest.permission.BLUETOOTH_CONNECT,android.Manifest.permission.BLUETOOTH_SCAN,android.Manifest.permission.NEARBY_WIFI_DEVICES,android.Manifest.permission.BLUETOOTH_CONNECT,android.Manifest.permission.BODY_SENSORS,android.Manifest.permission.ACTIVITY_RECOGNITION),1)
  sm=getSystemService(SENSOR_SERVICE) as SensorManager
  web=WebView(this);web.settings.javaScriptEnabled=true;web.settings.domStorageEnabled=true;web.settings.databaseEnabled=true;web.settings.mediaPlaybackRequiresUserGesture=false;web.settings.cacheMode=WebSettings.LOAD_DEFAULT;web.settings.mixedContentMode=WebSettings.MIXED_CONTENT_ALWAYS_ALLOW;web.settings.allowFileAccess=true;web.settings.allowContentAccess=true;web.settings.loadsImagesAutomatically=true;web.setNetworkAvailable(true);web.settings.userAgentString=web.settings.userAgentString+" CYBER-TOOL-X/"+appVersionSafe();web.webChromeClient=object:WebChromeClient(){override fun onPermissionRequest(r:PermissionRequest){r.grant(r.resources)}override fun onGeolocationPermissionsShowPrompt(origin:String?,cb:GeolocationPermissions.Callback?){cb?.invoke(origin,true,false)}}
  web.webChromeClient=object:WebChromeClient(){
     override fun onPermissionRequest(r:PermissionRequest){r.grant(r.resources)}
     override fun onGeolocationPermissionsShowPrompt(origin:String?,cb:GeolocationPermissions.Callback?){cb?.invoke(origin,true,false)}
     override fun onShowFileChooser(v:WebView,cb:ValueCallback<Array<Uri>>,params:FileChooserParams):Boolean{
     fileCb?.onReceiveValue(null);fileCb=cb;return try{startActivityForResult(Intent(Intent.ACTION_OPEN_DOCUMENT).apply{addCategory(Intent.CATEGORY_OPENABLE);type="*/*"},7001);true}
      catch(e:Exception){fileCb=null;false}}}
   web.addJavascriptInterface(Bridge(),"AndroidTools");web.loadUrl("file:///android_asset/index.html");setContentView(web)}
 override fun onBackPressed(){web.evaluateJavascript("(window.handleBack&&handleBack())?'1':'0'"){r->if(r!="\"1\"")super.onBackPressed()}}
 override fun onResume(){super.onResume();sm.getSensorList(Sensor.TYPE_ALL).forEach{sm.registerListener(this,it,SensorManager.SENSOR_DELAY_UI)};web.onResume()}
 override fun onPause(){sm.unregisterListener(this);web.onPause();super.onPause()}
 override fun onSensorChanged(e:SensorEvent){vals[e.sensor.type]=e.values.clone()}
 override fun onAccuracyChanged(s:Sensor?,a:Int){}
 fun appVersionSafe():String=try{packageManager.getPackageInfo(packageName,0).versionName?:"2.1.0"}catch(e:Exception){"2.1.0"}
 inner class Bridge{
  @JavascriptInterface fun torch(on:Boolean){try{val cm=getSystemService(CAMERA_SERVICE) as CameraManager;cm.setTorchMode(cm.cameraIdList[0],on)}catch(e:Exception){}}

  @JavascriptInterface fun appVersion():String=try{packageManager.getPackageInfo(packageName,0).versionName?:"2.1.0"}catch(e:Exception){"2.1.0"}
  @JavascriptInterface fun checkUpdate():String{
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
   return JSONObject().put("error",lastErr).put("current",appVersion()).toString()}
  @JavascriptInterface fun updateStatus():String=UpdateState.json()
  @JavascriptInterface fun downloadUpdate(url:String):String{
   val prefix="https://github.com/mehebubhasanshimul/cth-swiss-army-tools/releases/download/"
   if(!url.startsWith(prefix)||!url.endsWith(".apk"))return "অফিসিয়াল APK লিংক নয়"
   if(UpdateState.stage=="downloading")return "আপডেট ডাউনলোড চলছে"
   UpdateState.stage="downloading";UpdateState.percent=0;UpdateState.message="নতুন APK নামছে…"
   thread{try{val dir=File(getExternalFilesDir(null),"updates").apply{mkdirs()};val out=File(dir,"cyber-tool-x-update.apk")
    val conn=(URL(url).openConnection() as HttpURLConnection).apply{connectTimeout=30000;readTimeout=60000;instanceFollowRedirects=true;setRequestProperty("User-Agent","CYBER-TOOL-X/"+appVersion()+" (Android; CYBER TEAM HELP)")}
    if(conn.responseCode !in 200..299)throw IllegalStateException("ডাউনলোড HTTP "+conn.responseCode)
    val total=conn.contentLengthLong;conn.inputStream.use{input->FileOutputStream(out).use{fos->val buf=ByteArray(128*1024);var done=0L;var n:Int;while(input.read(buf).also{n=it}>0){fos.write(buf,0,n);done+=n;if(total>0)UpdateState.percent=(done*100/total).toInt()}}}
    val head=ByteArray(2);out.inputStream().use{it.read(head)};if(head[0]!='P'.code.toByte()||head[1]!='K'.code.toByte())throw IllegalStateException("APK ফাইল ঠিক নয়")
    UpdateState.stage="installing";UpdateState.percent=100;UpdateState.message="ইনস্টলার খুলছে — Update চাপো, আনইনস্টল লাগবে না"
    runOnUiThread{val uri=FileProvider.getUriForFile(this@MainActivity,"$packageName.fileprovider",out);startActivity(Intent(Intent.ACTION_VIEW).apply{setDataAndType(uri,"application/vnd.android.package-archive");addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_ACTIVITY_NEW_TASK)})}
   }catch(e:Exception){UpdateState.stage="error";UpdateState.message="আপডেট ব্যর্থ: ${e.message}"}}
   return "নতুন APK ডাউনলোড শুরু"}
  @JavascriptInterface fun data(name:String):String{
   fun s(type:Int,unit:String):String=vals[type]?.joinToString(", "){String.format("%.2f",it)}?.plus(" $unit")?:"Sensor unavailable on this phone"
   fun absent(type:Int,label:String):String?=if(sm.getDefaultSensor(type)==null)"❌ এই ফোনে $label সেন্সর নেই" else if(vals[type]==null)"⏳ $label সেন্সর আছে, মান আসছে…" else null
   fun mag(v:FloatArray)=Math.sqrt((v[0]*v[0]+v[1]*v[1]+v[2]*v[2]).toDouble())
   return when{
    name.contains("Magnet")||name.contains("Metal")||name.contains("EMF") -> absent(Sensor.TYPE_MAGNETIC_FIELD,"Magnetometer")?:run{val v=vals[Sensor.TYPE_MAGNETIC_FIELD]!!;String.format("%.1f µT • X %.1f Y %.1f Z %.1f",mag(v),v[0],v[1],v[2])}
    name.contains("Accel")||name.contains("Vibration")||name.contains("Free") -> absent(Sensor.TYPE_ACCELEROMETER,"Accelerometer")?:run{val v=vals[Sensor.TYPE_ACCELEROMETER]!!;String.format("%.2f m/s² • X %.2f Y %.2f Z %.2f",mag(v),v[0],v[1],v[2])}
    name.contains("Gyro") -> absent(Sensor.TYPE_GYROSCOPE,"Gyroscope")?:run{val v=vals[Sensor.TYPE_GYROSCOPE]!!;val m=mag(v);String.format("%.2f rad/s (%.0f°/s) • X %.2f Y %.2f Z %.2f",m,Math.toDegrees(m),v[0],v[1],v[2])}
    name.contains("Light")||name.contains("Lux") -> absent(Sensor.TYPE_LIGHT,"Light")?:run{val v=vals[Sensor.TYPE_LIGHT]!!;String.format("%.0f lux",v[0])}
    name.contains("Altimeter") -> absent(Sensor.TYPE_PRESSURE,"Barometer")?:run{val p=vals[Sensor.TYPE_PRESSURE]!![0];String.format("%.0f m • চাপ %.1f hPa",SensorManager.getAltitude(SensorManager.PRESSURE_STANDARD_ATMOSPHERE,p),p)}
    name.contains("Baro") -> absent(Sensor.TYPE_PRESSURE,"Barometer")?:run{val p=vals[Sensor.TYPE_PRESSURE]!![0];String.format("%.1f hPa • আনুমানিক উচ্চতা %.0f m",p,SensorManager.getAltitude(SensorManager.PRESSURE_STANDARD_ATMOSPHERE,p))}
    name.contains("Proximity") -> s(Sensor.TYPE_PROXIMITY,"cm")
    name.contains("Step") -> s(Sensor.TYPE_STEP_COUNTER,"steps")
    name.contains("Humidity") -> s(Sensor.TYPE_RELATIVE_HUMIDITY,"%")
    name.contains("Temperature") -> s(Sensor.TYPE_AMBIENT_TEMPERATURE,"°C")
    name.contains("Gravity") -> s(Sensor.TYPE_GRAVITY,"m/s²")
    name.contains("Heart") -> s(Sensor.TYPE_HEART_RATE,"bpm")
    name.contains("WiFi Analyzer")||name.contains("RF Heatmap") -> {val w=applicationContext.getSystemService(WIFI_SERVICE) as WifiManager;val i=w.connectionInfo;"${i.ssid} ${i.rssi} dBm ${i.linkSpeed} Mbps"}
    name.contains("Battery") -> {val bm=getSystemService(BATTERY_SERVICE) as BatteryManager;val i=registerReceiver(null,IntentFilter(Intent.ACTION_BATTERY_CHANGED))
      val temp=(i?.getIntExtra(BatteryManager.EXTRA_TEMPERATURE,0)?:0)/10.0;val volt=(i?.getIntExtra(BatteryManager.EXTRA_VOLTAGE,0)?:0)/1000.0
      "${bm.getIntProperty(BatteryManager.BATTERY_PROPERTY_CAPACITY)}% • ${temp}°C • ${volt}V"}
    name.contains("Device") -> "${Build.MANUFACTURER} ${Build.MODEL} • Android ${Build.VERSION.RELEASE} • ${Build.SUPPORTED_ABIS.firstOrNull()?:""}"
    name.contains("Sensor List") -> {val l=sm.getSensorList(Sensor.TYPE_ALL);l.size.toString()+" sensors: "+l.joinToString(", "){it.name}}
    name.contains("Compass") -> {val g=vals[Sensor.TYPE_GRAVITY]?:vals[Sensor.TYPE_ACCELEROMETER];val m=vals[Sensor.TYPE_MAGNETIC_FIELD]
      if(g==null||m==null)"Compass sensor unavailable" else {val r=FloatArray(9);val o=FloatArray(3)
       if(SensorManager.getRotationMatrix(r,null,g,m)){SensorManager.getOrientation(r,o);var deg=Math.toDegrees(o[0].toDouble());if(deg<0)deg+=360
        val dirs=arrayOf("উত্তর N","উত্তর-পূর্ব NE","পূর্ব E","দক্ষিণ-পূর্ব SE","দক্ষিণ S","দক্ষিণ-পশ্চিম SW","পশ্চিম W","উত্তর-পশ্চিম NW")
        String.format("%.0f° %s",deg,dirs[((deg+22.5)/45).toInt()%8])} else "Compass হিসাব হয়নি"}}
    name.contains("Linear") -> s(Sensor.TYPE_LINEAR_ACCELERATION,"m/s²")
    name.contains("Rotation") -> s(Sensor.TYPE_ROTATION_VECTOR,"")
    name.contains("Orientation")||name.contains("Angle")||name.contains("Protractor")||name.contains("Level") -> {val g=vals[Sensor.TYPE_GRAVITY];if(g==null)"Gravity sensor unavailable" else String.format("ঝোঁক X %.1f° Y %.1f°",Math.toDegrees(Math.atan2(g[0].toDouble(),g[2].toDouble())),Math.toDegrees(Math.atan2(g[1].toDouble(),g[2].toDouble())))}
    name.contains("Bluetooth")||name.contains("BLE") -> {try{val bm=getSystemService(BLUETOOTH_SERVICE) as BluetoothManager;val ad=bm.adapter
      if(ad==null)"Bluetooth নেই এই ফোনে" else if(!ad.isEnabled)"Bluetooth বন্ধ — Settings থেকে চালু করো"
      else if(ContextCompat.checkSelfPermission(this@MainActivity,android.Manifest.permission.BLUETOOTH_CONNECT)!=PackageManager.PERMISSION_GRANTED)"Bluetooth অনুমতি দাও"
      else {val bonded=ad.bondedDevices;if(bonded.isEmpty())"Pair করা ডিভাইস নেই" else bonded.size.toString()+" pair করা: "+bonded.joinToString(", "){it.name?:"(নাম নেই)"}}}catch(e:Exception){"Bluetooth: ${e.message}"}}
    name.contains("Cell Tower") -> {try{val tm=getSystemService(TELEPHONY_SERVICE) as TelephonyManager
      val type=when(tm.dataNetworkType){TelephonyManager.NETWORK_TYPE_LTE->"4G LTE";TelephonyManager.NETWORK_TYPE_NR->"5G NR";TelephonyManager.NETWORK_TYPE_HSPAP,TelephonyManager.NETWORK_TYPE_HSPA->"3G HSPA";TelephonyManager.NETWORK_TYPE_EDGE->"2G EDGE";else->"টাইপ "+tm.dataNetworkType}
      "অপারেটর ${tm.networkOperatorName} • $type • ${tm.networkCountryIso.uppercase()}"}catch(e:Exception){"Cell info: ${e.message}"}}
    name.contains("NFC") -> {val ad=NfcAdapter.getDefaultAdapter(this@MainActivity);when{ad==null->"NFC নেই এই ফোনে";!ad.isEnabled->"NFC বন্ধ — Settings থেকে চালু করো";else->"NFC চালু আছে — ট্যাগ পেছনে ধরো"}}
    name.contains("WiFi Scanner") -> {try{val w=applicationContext.getSystemService(WIFI_SERVICE) as WifiManager;val res=w.scanResults
      if(res.isNullOrEmpty())"Scan ফল নেই — Location ON করে আবার চেষ্টা করো" else res.size.toString()+" নেটওয়ার্ক: "+res.sortedByDescending{it.level}.take(8).joinToString(", "){(it.SSID.ifEmpty{"(লুকানো)"})+" "+it.level+"dBm"}}catch(e:Exception){"WiFi scan: ${e.message}"}}
    else -> "Live bridge ready — hardware/permission অনুযায়ী data আসবে"
   }

  }
   /* ---- v2.1.0 phone-runnable cyber tools native bridge ---- */
   @JavascriptInterface fun cyberPortScan(host:String,portsCsv:String,timeoutMs:Int,cb:String){
    thread{val out=org.json.JSONArray();try{
     val h=host.trim();require(h.matches(Regex("[A-Za-z0-9._-]{1,253}"))){"host ঠিক নয়"}
     val ports=portsCsv.split(",").mapNotNull{it.trim().toIntOrNull()}.filter{it in 1..65535}.distinct().take(200)
     val to=timeoutMs.coerceIn(200,5000);val pool=java.util.concurrent.Executors.newFixedThreadPool(32)
     val latch=java.util.concurrent.CountDownLatch(ports.size);val results=java.util.Collections.synchronizedList(mutableListOf<JSONObject>())
     for(p in ports)pool.execute{try{val s=java.net.Socket();val t0=System.currentTimeMillis()
       s.connect(java.net.InetSocketAddress(h,p),to);val ms=System.currentTimeMillis()-t0;var banner=""
       try{s.soTimeout=450;if(p==80||p==8080||p==8000)s.getOutputStream().write("HEAD / HTTP/1.0\r\n\r\n".toByteArray())
        val buf=ByteArray(256);val n=s.getInputStream().read(buf);if(n>0)banner=String(buf,0,n).replace(Regex("[\\r\\n\\u0000-\\u001F]")," ").trim().take(160)}catch(e:Exception){}
       s.close();results.add(JSONObject().put("port",p).put("open",true).put("ms",ms).put("banner",banner))
      }catch(e:Exception){results.add(JSONObject().put("port",p).put("open",false))}finally{latch.countDown()}}
     latch.await(120,java.util.concurrent.TimeUnit.SECONDS);pool.shutdownNow()
     results.sortedBy{it.optInt("port")}.forEach{out.put(it)}
     cyberCb(cb,JSONObject().put("ok",true).put("host",h).put("results",out).toString())
    }catch(e:Exception){cyberCb(cb,JSONObject().put("ok",false).put("error",e.message?:"scan ব্যর্থ").toString())}}}
   @JavascriptInterface fun cyberLanScan(cb:String){
    thread{try{val wm=applicationContext.getSystemService(WIFI_SERVICE) as WifiManager
     val ipInt=wm.connectionInfo?.ipAddress?:0;require(ipInt!=0){"WiFi-তে যুক্ত নেই — আগে নিজের WiFi-তে যুক্ত হও"}
     val myIp="${ipInt and 255}.${ipInt shr 8 and 255}.${ipInt shr 16 and 255}.${ipInt shr 24 and 255}"
     val base=myIp.substringBeforeLast(".")+"."
     val arp=mutableMapOf<String,String>();try{java.io.File("/proc/net/arp").readLines().drop(1).forEach{val f=it.split(Regex("\\s+"));if(f.size>=4&&f[3]!="00:00:00:00:00:00")arp[f[0]]=f[3].uppercase()}}catch(e:Exception){}
     val pool=java.util.concurrent.Executors.newFixedThreadPool(48);val found=java.util.Collections.synchronizedList(mutableListOf<JSONObject>())
     val latch=java.util.concurrent.CountDownLatch(254);val probePorts=listOf(80,443,22,53,8080,554,445,139,3389,62078)
     for(i in 1..254)pool.execute{val ip=base+i;try{var alive=false;val openPorts=mutableListOf<Int>()
       try{alive=java.net.InetAddress.getByName(ip).isReachable(300)}catch(e:Exception){}
       for(p in probePorts){try{val s=java.net.Socket();s.connect(java.net.InetSocketAddress(ip,p),220);openPorts.add(p);alive=true;s.close()}catch(e:Exception){}}
       if(alive){val host=try{java.net.InetAddress.getByName(ip).canonicalHostName}catch(e:Exception){ip}
        found.add(JSONObject().put("ip",ip).put("host",if(host==ip)"" else host).put("mac",arp[ip]?:"").put("ports",org.json.JSONArray(openPorts)).put("self",ip==myIp))}
      }catch(e:Exception){}finally{latch.countDown()}}
     latch.await(90,java.util.concurrent.TimeUnit.SECONDS);pool.shutdownNow()
     val arr=org.json.JSONArray();found.sortedBy{it.optString("ip").substringAfterLast(".").toIntOrNull()?:0}.forEach{arr.put(it)}
     cyberCb(cb,JSONObject().put("ok",true).put("myIp",myIp).put("subnet",base+"0/24").put("devices",arr).toString())
    }catch(e:Exception){cyberCb(cb,JSONObject().put("ok",false).put("error",e.message?:"LAN scan ব্যর্থ").toString())}}}
   @JavascriptInterface fun cyberTls(host:String,port:Int,cb:String){
    thread{try{val h=host.trim();require(h.matches(Regex("[A-Za-z0-9._-]{1,253}"))){"host ঠিক নয়"}
     val f=javax.net.ssl.SSLSocketFactory.getDefault() as javax.net.ssl.SSLSocketFactory
     val s=f.createSocket() as javax.net.ssl.SSLSocket;s.connect(java.net.InetSocketAddress(h,port.coerceIn(1,65535)),8000)
     s.soTimeout=8000;s.startHandshake();val sess=s.session
     val cert=sess.peerCertificates.firstOrNull() as? java.security.cert.X509Certificate
     val o=JSONObject().put("ok",true).put("host",h).put("protocol",sess.protocol).put("cipher",sess.cipherSuite)
     if(cert!=null){val days=((cert.notAfter.time-System.currentTimeMillis())/86400000).toInt()
      o.put("subject",cert.subjectX500Principal.name).put("issuer",cert.issuerX500Principal.name)
       .put("notBefore",cert.notBefore.toString()).put("notAfter",cert.notAfter.toString()).put("daysLeft",days)
      val sans=org.json.JSONArray();try{cert.subjectAlternativeNames?.forEach{if(it.size>=2)sans.put(it[1].toString())}}catch(e:Exception){}
      o.put("sans",sans)}
     s.close();cyberCb(cb,o.toString())
    }catch(e:Exception){cyberCb(cb,JSONObject().put("ok",false).put("error",(e.javaClass.simpleName)+": "+(e.message?:"TLS ব্যর্থ")).toString())}}}
   @JavascriptInterface fun cyberHeaders(url:String,cb:String){
    thread{try{var u=url.trim();if(!u.startsWith("http"))u="https://"+u
     val chain=org.json.JSONArray();var finalHeaders=JSONObject();var status=0;var finalUrl=u
     for(hop in 0..8){val c=(URL(u).openConnection() as HttpURLConnection).apply{connectTimeout=10000;readTimeout=10000;instanceFollowRedirects=false
       setRequestProperty("User-Agent","CYBER-TOOL-X/"+appVersion()+" (Android; CYBER TEAM HELP)")}
      status=c.responseCode;finalUrl=u;val loc=c.getHeaderField("Location")?:""
      chain.put(JSONObject().put("url",u).put("status",status).put("location",loc))
      finalHeaders=JSONObject();for((k,v) in c.headerFields){if(k!=null)finalHeaders.put(k.lowercase(),v.joinToString(", "))}
      try{c.inputStream?.close()}catch(e:Exception){try{c.errorStream?.close()}catch(e2:Exception){}}
      if(status in 300..399&&loc.isNotEmpty()){u=URL(URL(u),loc).toString()}else break}
     cyberCb(cb,JSONObject().put("ok",true).put("status",status).put("finalUrl",finalUrl).put("chain",chain).put("headers",finalHeaders).toString())
    }catch(e:Exception){cyberCb(cb,JSONObject().put("ok",false).put("error",(e.javaClass.simpleName)+": "+(e.message?:"request ব্যর্থ")).toString())}}}
   @JavascriptInterface fun cyberHttpGet(url:String,headerName:String,headerValue:String,cb:String){
    thread{try{require(url.startsWith("https://")){"শুধু https লিংক"}
     val c=(URL(url).openConnection() as HttpURLConnection).apply{connectTimeout=12000;readTimeout=12000
      setRequestProperty("User-Agent","CYBER-TOOL-X/"+appVersion()+" (Android; CYBER TEAM HELP)")
      if(headerName.isNotEmpty())setRequestProperty(headerName,headerValue)}
     val code=c.responseCode;val body=(if(code in 200..299)c.inputStream else c.errorStream)?.bufferedReader()?.readText()?.take(200000)?:""
     cyberCb(cb,JSONObject().put("ok",code in 200..299).put("status",code).put("body",body).toString())
    }catch(e:Exception){cyberCb(cb,JSONObject().put("ok",false).put("error",(e.javaClass.simpleName)+": "+(e.message?:"request ব্যর্থ")).toString())}}}
   @JavascriptInterface fun cyberInspector(cb:String){
    thread{try{val o=JSONObject().put("ok",true)
     try{val w=applicationContext.getSystemService(WIFI_SERVICE) as WifiManager;try{w.startScan()}catch(e:Exception){}
      Thread.sleep(1200)
      val ci=w.connectionInfo;val connSsid=(ci?.ssid?:"").trim('"');val connBssid=ci?.bssid?:""
      val arr=org.json.JSONArray();(w.scanResults?:emptyList()).sortedByDescending{it.level}.take(50).forEach{
       val ch=when{it.frequency in 2412..2472->(it.frequency-2407)/5;it.frequency==2484->14;it.frequency in 5000..5900->(it.frequency-5000)/5;it.frequency in 5955..7115->(it.frequency-5950)/5;else->0}
       arr.put(JSONObject().put("ssid",it.SSID?.ifEmpty{"(লুকানো নেটওয়ার্ক)"}?:"(লুকানো নেটওয়ার্ক)").put("bssid",it.BSSID?:"")
        .put("level",it.level).put("percent",WifiManager.calculateSignalLevel(it.level,100)).put("freq",it.frequency).put("channel",ch)
        .put("cap",it.capabilities?:"").put("connected",it.BSSID!=null&&it.BSSID.equals(connBssid,true)))}
      o.put("wifi",arr);o.put("wifiOn",w.isWifiEnabled);o.put("connectedSsid",connSsid);o.put("connectedBssid",connBssid)
      o.put("wifiNote","WiFi লিস্টের জন্য Location অনুমতি + ফোনের Location ON লাগতে পারে (Android নিয়ম)।")
     }catch(e:Exception){o.put("wifiError",e.message?:"WiFi তথ্য নেই — Location অনুমতি/ON যাচাই করো")}
     try{val bm=getSystemService(BLUETOOTH_SERVICE) as BluetoothManager;val ad=bm.adapter
      if(ad==null)o.put("btError","Bluetooth নেই এই ফোনে") else{o.put("btOn",ad.isEnabled)
       val byAddr=linkedMapOf<String,JSONObject>()
       val canConnect=ContextCompat.checkSelfPermission(this@MainActivity,android.Manifest.permission.BLUETOOTH_CONNECT)==PackageManager.PERMISSION_GRANTED
       val canScan=ContextCompat.checkSelfPermission(this@MainActivity,android.Manifest.permission.BLUETOOTH_SCAN)==PackageManager.PERMISSION_GRANTED
       if(canConnect){try{ad.bondedDevices.forEach{byAddr[it.address]=JSONObject().put("name",try{it.name}catch(e:Exception){null}?:"(নাম নেই)")
         .put("addr",it.address).put("bonded",true).put("rssi",JSONObject.NULL)
         .put("type",try{it.bluetoothClass?.majorDeviceClass?:0}catch(e:Exception){0}).put("connected",false)}}catch(e:Exception){}}
       else o.put("btError","Bluetooth অনুমতি দাও (Settings → Apps → CYBER TOOL X → Permissions → Nearby devices)")
       try{val conn=bm.getConnectedDevices(android.bluetooth.BluetoothProfile.GATT)
        conn.forEach{val e=byAddr[it.address]?:JSONObject().put("name",try{it.name}catch(ex:Exception){null}?:"(নাম নেই)").put("addr",it.address).put("bonded",true).put("rssi",JSONObject.NULL).put("type",0)
         e.put("connected",true);byAddr[it.address]=e}}catch(e:Exception){}
       if(ad.isEnabled&&canScan){try{val latch=java.util.concurrent.CountDownLatch(1)
         val recv=object:android.content.BroadcastReceiver(){override fun onReceive(c:Context?,i:Intent?){
          if(i?.action==android.bluetooth.BluetoothDevice.ACTION_FOUND){
           val d:android.bluetooth.BluetoothDevice?=if(Build.VERSION.SDK_INT>=33)i.getParcelableExtra(android.bluetooth.BluetoothDevice.EXTRA_DEVICE,android.bluetooth.BluetoothDevice::class.java)
            else i.getParcelableExtra(android.bluetooth.BluetoothDevice.EXTRA_DEVICE)
           val rssi=i.getShortExtra(android.bluetooth.BluetoothDevice.EXTRA_RSSI,Short.MIN_VALUE).toInt()
           if(d!=null){val e=byAddr[d.address]?:JSONObject().put("addr",d.address).put("bonded",d.bondState==android.bluetooth.BluetoothDevice.BOND_BONDED).put("connected",false)
            val nm=try{d.name}catch(e2:Exception){null};if(!nm.isNullOrEmpty())e.put("name",nm) else if(!e.has("name"))e.put("name","(নাম নেই)")
            if(rssi!=Short.MIN_VALUE.toInt())e.put("rssi",rssi)
            e.put("type",try{d.bluetoothClass?.majorDeviceClass?:0}catch(e2:Exception){0});byAddr[d.address]=e}}}}}
         registerReceiver(recv,IntentFilter(android.bluetooth.BluetoothDevice.ACTION_FOUND))
         try{ad.startDiscovery();latch.await(8,java.util.concurrent.TimeUnit.SECONDS)}catch(e:Exception){}
         try{ad.cancelDiscovery()}catch(e:Exception){};try{unregisterReceiver(recv)}catch(e:Exception){}
        }catch(e:Exception){o.put("btScanError",e.message?:"Bluetooth discovery হয়নি")}}
       else if(ad.isEnabled&&!canScan)o.put("btScanError","কাছের Bluetooth খুঁজতে Nearby devices অনুমতি লাগবে")
       val arr=org.json.JSONArray();byAddr.values.forEach{arr.put(it)};o.put("bluetooth",arr)
       o.put("btNote","Pair করা + কাছের (discovery) ডিভাইস। কিছু ফোনে MAC লুকানো থাকতে পারে (Android privacy)।")}
     }catch(e:Exception){o.put("btError",e.message?:"Bluetooth তথ্য নেই")}
     try{val ad=NfcAdapter.getDefaultAdapter(this@MainActivity)
      o.put("nfc",when{ad==null->"NFC নেই এই ফোনে";!ad.isEnabled->"NFC বন্ধ — Settings থেকে চালু করো";else->"NFC চালু আছে ✅"})}catch(e:Exception){o.put("nfc","NFC তথ্য নেই")}
     try{val um=getSystemService(USB_SERVICE) as android.hardware.usb.UsbManager;val arr=org.json.JSONArray()
      um.deviceList.values.forEach{arr.put(JSONObject().put("name",it.deviceName).put("product",it.productName?:"").put("vendor",it.vendorId).put("productId",it.productId))}
      o.put("usb",arr)}catch(e:Exception){o.put("usbError",e.message?:"USB তথ্য নেই")}
     cyberCb(cb,o.toString())
    }catch(e:Exception){cyberCb(cb,JSONObject().put("ok",false).put("error",e.message?:"inspector ব্যর্থ").toString())}}}
   @JavascriptInterface fun cyberPickApk(cb:String){apkCb=cb;runOnUiThread{try{
     startActivityForResult(Intent(Intent.ACTION_OPEN_DOCUMENT).apply{addCategory(Intent.CATEGORY_OPENABLE);type="*/*"},7002)
    }catch(e:Exception){cyberCb(cb,JSONObject().put("ok",false).put("error","ফাইল বাছাই খুলল না: "+e.message).toString())}}}}
   @JavascriptInterface fun cyberOwnApk(cb:String){thread{try{
     cyberCb(cb,apkInfoJson(packageManager.getPackageInfo(packageName,PackageManager.GET_PERMISSIONS or PackageManager.GET_SIGNING_CERTIFICATES),java.io.File(applicationInfo.sourceDir).length()).toString())
    }catch(e:Exception){cyberCb(cb,JSONObject().put("ok",false).put("error",e.message?:"APK তথ্য নেই").toString())}}}}

 }
}
