package com.cyberteamhelp.swissarmy
import android.app.Activity
import android.content.Context
import android.hardware.*
import android.hardware.camera2.CameraManager
import android.net.wifi.WifiManager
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
object UpdateState{var stage="idle";var percent=0;var message="";fun json()=JSONObject().put("stage",stage).put("percent",percent).put("message",message).toString()}
class MainActivity:Activity(),SensorEventListener{
 lateinit var web:WebView; val vals=mutableMapOf<Int,FloatArray>(); lateinit var sm:SensorManager
 override fun onCreate(b:Bundle?){super.onCreate(b);ActivityCompat.requestPermissions(this,arrayOf(android.Manifest.permission.CAMERA,android.Manifest.permission.RECORD_AUDIO,android.Manifest.permission.ACCESS_FINE_LOCATION),1)
  sm=getSystemService(SENSOR_SERVICE) as SensorManager; sm.getSensorList(Sensor.TYPE_ALL).forEach{sm.registerListener(this,it,SensorManager.SENSOR_DELAY_UI)}
  web=WebView(this);web.settings.javaScriptEnabled=true;web.settings.mediaPlaybackRequiresUserGesture=false;web.webChromeClient=object:WebChromeClient(){override fun onPermissionRequest(r:PermissionRequest){r.grant(r.resources)}}
  web.addJavascriptInterface(Bridge(),"AndroidTools");web.loadUrl("file:///android_asset/index.html");setContentView(web)}
 override fun onSensorChanged(e:SensorEvent){vals[e.sensor.type]=e.values.clone()}
 override fun onAccuracyChanged(s:Sensor?,a:Int){}
 inner class Bridge{
  @JavascriptInterface fun torch(on:Boolean){try{val cm=getSystemService(CAMERA_SERVICE) as CameraManager;cm.setTorchMode(cm.cameraIdList[0],on)}catch(e:Exception){}}

  @JavascriptInterface fun appVersion():String=try{packageManager.getPackageInfo(packageName,0).versionName?:"1.1.0"}catch(e:Exception){"1.1.0"}
  @JavascriptInterface fun checkUpdate():String{return try{val c=(URL("https://api.github.com/repos/mehebubhasanshimul/cth-swiss-army-tools/releases/latest").openConnection() as HttpURLConnection).apply{connectTimeout=15000;readTimeout=15000;setRequestProperty("Accept","application/vnd.github+json")};val j=JSONObject(c.inputStream.bufferedReader().readText());var apk="";val a=j.optJSONArray("assets");if(a!=null)for(i in 0 until a.length()){val x=a.getJSONObject(i);if(x.optString("name").endsWith(".apk"))apk=x.optString("browser_download_url")};JSONObject().put("tag",j.optString("tag_name")).put("notes",j.optString("body").take(600)).put("apk",apk).put("current",appVersion()).toString()}catch(e:Exception){JSONObject().put("error",e.message?:"network").toString()}}
  @JavascriptInterface fun updateStatus():String=UpdateState.json()
  @JavascriptInterface fun downloadUpdate(url:String):String{
   val prefix="https://github.com/mehebubhasanshimul/cth-swiss-army-tools/releases/download/"
   if(!url.startsWith(prefix)||!url.endsWith(".apk"))return "অফিসিয়াল APK লিংক নয়"
   if(UpdateState.stage=="downloading")return "আপডেট ডাউনলোড চলছে"
   UpdateState.stage="downloading";UpdateState.percent=0;UpdateState.message="নতুন APK নামছে…"
   thread{try{val dir=File(getExternalFilesDir(null),"updates").apply{mkdirs()};val out=File(dir,"cth-swiss-army-update.apk")
    val conn=(URL(url).openConnection() as HttpURLConnection).apply{connectTimeout=30000;readTimeout=60000;instanceFollowRedirects=true}
    val total=conn.contentLengthLong;conn.inputStream.use{input->FileOutputStream(out).use{fos->val buf=ByteArray(128*1024);var done=0L;var n:Int;while(input.read(buf).also{n=it}>0){fos.write(buf,0,n);done+=n;if(total>0)UpdateState.percent=(done*100/total).toInt()}}}
    val head=ByteArray(2);out.inputStream().use{it.read(head)};if(head[0]!='P'.code.toByte()||head[1]!='K'.code.toByte())throw IllegalStateException("APK ফাইল ঠিক নয়")
    UpdateState.stage="installing";UpdateState.percent=100;UpdateState.message="ইনস্টলার খুলছে — Update চাপো, আনইনস্টল লাগবে না"
    runOnUiThread{val uri=FileProvider.getUriForFile(this@MainActivity,"$packageName.fileprovider",out);startActivity(Intent(Intent.ACTION_VIEW).apply{setDataAndType(uri,"application/vnd.android.package-archive");addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_ACTIVITY_NEW_TASK)})}
   }catch(e:Exception){UpdateState.stage="error";UpdateState.message="আপডেট ব্যর্থ: ${e.message}"}}
   return "নতুন APK ডাউনলোড শুরু"}
  @JavascriptInterface fun data(name:String):String{
   fun s(type:Int,unit:String):String=vals[type]?.joinToString(", "){String.format("%.2f",it)}?.plus(" $unit")?:"Sensor unavailable on this phone"
   return when{
    name.contains("Magnet")||name.contains("Metal")||name.contains("EMF") -> {val v=vals[Sensor.TYPE_MAGNETIC_FIELD]; if(v==null)"Magnetometer unavailable" else String.format("%.1f µT",Math.sqrt((v[0]*v[0]+v[1]*v[1]+v[2]*v[2]).toDouble()))}
    name.contains("Accel")||name.contains("Vibration")||name.contains("Free") -> s(Sensor.TYPE_ACCELEROMETER,"m/s²")
    name.contains("Gyro")||name.contains("Rotation") -> s(Sensor.TYPE_GYROSCOPE,"rad/s")
    name.contains("Light")||name.contains("Lux") -> s(Sensor.TYPE_LIGHT,"lux")
    name.contains("Baro")||name.contains("Altimeter") -> s(Sensor.TYPE_PRESSURE,"hPa")
    name.contains("Proximity") -> s(Sensor.TYPE_PROXIMITY,"cm")
    name.contains("Step") -> s(Sensor.TYPE_STEP_COUNTER,"steps")
    name.contains("Humidity") -> s(Sensor.TYPE_RELATIVE_HUMIDITY,"%")
    name.contains("Temperature") -> s(Sensor.TYPE_AMBIENT_TEMPERATURE,"°C")
    name.contains("Gravity")||name.contains("Level")||name.contains("Orientation")||name.contains("Angle") -> s(Sensor.TYPE_GRAVITY,"m/s²")
    name.contains("Heart") -> s(Sensor.TYPE_HEART_RATE,"bpm")
    name.contains("WiFi")||name.contains("RF Heatmap") -> {val w=applicationContext.getSystemService(WIFI_SERVICE) as WifiManager;val i=w.connectionInfo;"${i.ssid} ${i.rssi} dBm ${i.linkSpeed} Mbps"}
    name.contains("Battery") -> {val bm=getSystemService(BATTERY_SERVICE) as BatteryManager;"${bm.getIntProperty(BatteryManager.BATTERY_PROPERTY_CAPACITY)}%"}
    name.contains("Device") -> "${Build.MANUFACTURER} ${Build.MODEL} Android ${Build.VERSION.RELEASE}"
    name.contains("Sensor List") -> sm.getSensorList(Sensor.TYPE_ALL).joinToString(", "){it.name}
    else -> "Live bridge ready — hardware/permission অনুযায়ী data আসবে"
   }
  }
 }
}
