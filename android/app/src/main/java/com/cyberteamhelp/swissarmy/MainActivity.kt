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
object UpdateState{var stage="idle";var percent=0;var message="";fun json()=JSONObject().put("stage",stage).put("percent",percent).put("message",message).toString()}
class MainActivity:Activity(),SensorEventListener{
 lateinit var web:WebView; val vals=mutableMapOf<Int,FloatArray>(); lateinit var sm:SensorManager
 override fun onCreate(b:Bundle?){super.onCreate(b);ActivityCompat.requestPermissions(this,arrayOf(android.Manifest.permission.CAMERA,android.Manifest.permission.RECORD_AUDIO,android.Manifest.permission.ACCESS_FINE_LOCATION,android.Manifest.permission.BLUETOOTH_CONNECT,android.Manifest.permission.BODY_SENSORS,android.Manifest.permission.ACTIVITY_RECOGNITION),1)
  sm=getSystemService(SENSOR_SERVICE) as SensorManager
  web=WebView(this);web.settings.javaScriptEnabled=true;web.settings.domStorageEnabled=true;web.settings.databaseEnabled=true;web.settings.mediaPlaybackRequiresUserGesture=false;web.settings.cacheMode=WebSettings.LOAD_DEFAULT;web.settings.mixedContentMode=WebSettings.MIXED_CONTENT_ALWAYS_ALLOW;web.settings.allowFileAccess=true;web.settings.allowContentAccess=true;web.settings.loadsImagesAutomatically=true;web.setNetworkAvailable(true);web.settings.userAgentString=web.settings.userAgentString+" CYBER-TOOL-X/"+appVersionSafe();web.webChromeClient=object:WebChromeClient(){override fun onPermissionRequest(r:PermissionRequest){r.grant(r.resources)}override fun onGeolocationPermissionsShowPrompt(origin:String?,cb:GeolocationPermissions.Callback?){cb?.invoke(origin,true,false)}}
  web.addJavascriptInterface(Bridge(),"AndroidTools");web.loadUrl("file:///android_asset/index.html");setContentView(web)}
 override fun onBackPressed(){web.evaluateJavascript("(window.handleBack&&handleBack())?'1':'0'"){r->if(r!="\"1\"")super.onBackPressed()}}
 override fun onResume(){super.onResume();sm.getSensorList(Sensor.TYPE_ALL).forEach{sm.registerListener(this,it,SensorManager.SENSOR_DELAY_UI)};web.onResume()}
 override fun onPause(){sm.unregisterListener(this);web.onPause();super.onPause()}
 override fun onSensorChanged(e:SensorEvent){vals[e.sensor.type]=e.values.clone()}
 override fun onAccuracyChanged(s:Sensor?,a:Int){}
 fun appVersionSafe():String=try{packageManager.getPackageInfo(packageName,0).versionName?:"1.8.2"}catch(e:Exception){"1.8.2"}
 inner class Bridge{
  @JavascriptInterface fun torch(on:Boolean){try{val cm=getSystemService(CAMERA_SERVICE) as CameraManager;cm.setTorchMode(cm.cameraIdList[0],on)}catch(e:Exception){}}

  @JavascriptInterface fun appVersion():String=try{packageManager.getPackageInfo(packageName,0).versionName?:"1.8.2"}catch(e:Exception){"1.8.2"}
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
 }
}
