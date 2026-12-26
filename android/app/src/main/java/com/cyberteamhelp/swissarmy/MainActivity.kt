package com.cyberteamhelp.swissarmy
import android.app.Activity
import android.content.Context
import android.hardware.*
import android.hardware.camera2.CameraManager
import android.net.wifi.WifiManager
import android.os.*
import android.webkit.*
import androidx.core.app.ActivityCompat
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
