# CYBER TOOL X

ONE APP. 100+ POWERFUL TOOLS. — powered by CYBER TEAM HELP.
Developer: MEHEBUB HASAN SHIMUL - CYBER TEAM HELP

Version: 2.0.0 (in-app update popup: newer version only, in-place update, no uninstall).
Package stays `com.cyberteamhelp.swissarmy` so v1.1.0 updates in place.

## Live monitor graphics (v1.3.0)
Every tool screen has its own real-time monitor: gauge (magnetometer/EMF/metal/light/heart/decibel/WiFi/battery…), waveform (accelerometer/gyro/audio/pendulum…), spectrum bars (audio spectrum/tuner/WiFi/SSTV/APRS…), radar sweep (compass/GPS/Bluetooth/cell/NFC…), heatmap (RF heatmap/color/motion…), digital readout + history (calculators/timers/other), and a clearly labelled demo waterfall for RTL-SDR/ADS-B until an OTG SDR dongle is connected. Values come from native sensors, microphone analyser, camera frame brightness, GPS, or the tool's own input/result — min/avg/max and LIVE/DEMO status are shown on the monitor.

## Design
- Background: `#050B16`
- Card: `#0B1930`
- Neon Cyan: `#00E5FF`
- Electric Blue: `#1677FF`
- Purple: `#A78BFA`
- Red Accent: `#FF304F`
- App icon, home background and category icons use the CYBER TOOL X artwork.

## All 100 tools (100)

### সেন্সর (15)
1. Magnetometer
2. Accelerometer
3. Gyroscope
4. Light
5. Barometer
6. Proximity
7. Compass
8. Step Counter
9. Humidity
10. Temperature
11. Gravity
12. Rotation
13. Linear Acceleration
14. Orientation
15. Heart Rate

### সিগন্যাল (15)
16. WiFi Analyzer
17. WiFi Scanner
18. Bluetooth Scanner
19. BLE Scanner
20. Cell Tower Info
21. Network Speed
22. Ping
23. IP Info
24. Port Scanner
25. DNS Lookup
26. NFC Reader
27. QR Scanner
28. Barcode Scanner
29. IR Detector
30. EMF Detector

### আওয়াজ (15)
31. Audio Spectrum
32. Tone Generator
33. Decibel Meter
34. Sonar
35. Tuner
36. Metronome
37. Voice Recorder
38. Frequency Counter
39. White Noise
40. Ultrasonic Generator
41. Infrasound Generator
42. Echo Test
43. Doppler
44. Audio Oscilloscope
45. Sound Level Graph

### মাপজোক (15)
46. GPS Speed
47. Altimeter
48. Distance Measure
49. Angle Measure
50. Level Tool
51. Ruler
52. Protractor
53. Stopwatch
54. Timer
55. Lap Counter
56. Pendulum
57. Free Fall
58. Vibration Meter
59. Lux Meter
60. Color Picker

### ক্যামেরা (10)
61. Magnifier
62. Night Vision Filter
63. Motion Detector
64. Light Flicker Detector
65. Color Analyzer
66. Document Scanner
67. Timelapse
68. Slow Motion
69. Mirror
70. Flashlight SOS

### হিসাব (8)
71. Scientific Calculator
72. Unit Converter
73. Resistor Color Code
74. Ohm's Law
75. Voltage Divider
76. LED Resistor
77. Battery Calculator
78. Frequency to Wavelength

### অন্যান্য (15)
79. Morse Code
80. Morse Flashlight
81. Text to Speech
82. Speech to Text
83. Notepad
84. Drawing Pad
85. Random Number
86. Dice
87. Coin Flip
88. Compass Map
89. Location Share
90. Emergency SOS
91. Battery Info
92. Device Info
93. Sensor List

### অ্যাডভান্সড (7)
94. RTL-SDR Waterfall
95. SSTV Decoder
96. APRS Decoder
97. ADS-B Aircraft Tracker
98. RF Heatmap
99. Spectrogram Recorder
100. Metal Detector Pro

## Honest limits
- RTL-SDR Waterfall / ADS-B live need an OTG RTL-SDR dongle; without it a clearly labelled demo waterfall is shown.
- SSTV / APRS full decode needs clean radio audio; the app shows live audio spectrum preparation.
- Sensors/hardware missing on a phone show unavailable — never fake live data.
- Simulations are always labelled demo/simulation.

## Build
Workflow file: `.github/workflows/build-apk.yml` in GitHub repo `cth-swiss-army-tools`.
Push to `main` builds the APK and publishes it to the GitHub Release for the version in `android/app/build.gradle`.


## v1.4.0 audit fix
- 100/100 tools: unique icon per tool, own ON/OFF switch per tool; OFF stops camera/mic/timers/audio/GPS/torch.
- Settings → 100-tool audit button (ON/OFF + icon uniqueness self-test).
- Native bridge: compass heading, Bluetooth bonded list, cell operator/type, NFC status, WiFi scan list, battery temp/voltage.
- Smooth: viz only while ON, search debounce, sensor unregister on pause.

## v1.5.0
- প্রতিটা টুলে বাংলা গাইড + সিগন্যালের মানে, রেজাল্ট স্ক্রিন (min/avg/max, কপি/শেয়ার), ব্যাক নেভিগেশন (Android backসহ), পছন্দ/সাম্প্রতিক টুল, অ্যানিমেশন/সিমুলেশন ইফেক্ট।


v1.8.0: Settings developer banner (Mehebub Hasan Shimul / CYBER TEAM HELP) and larger bottom navigation text with hover/focus emphasis.

v1.8.1: fullscreen two-row bottom navigation — all 10 category buttons visible with larger text, no horizontal clipping.

v2.0.0: compact glass bottom navigation — smaller two-row colourful glow buttons with tiny icons, live sheen/pulse animation, no oversized bar.

v2.1.0: 142 tools. Phone-runnable hard cyber tools (14: Advanced Port Scanner, LAN Scanner, DNS Recon, SSL/TLS Checker, HTTP Security Headers, Subdomain Finder, URL/Phishing Checker, APK Analyzer, File Hash + VirusTotal, Password Breach Checker, JWT/Base64/Hex/Regex Lab, WiFi/Bluetooth/NFC/USB Inspector with full WiFi + Bluetooth lists, Log Analyzer, WHOIS/IP Intelligence; 3 upgraded from existing, 11 new), Voice Recorder Pro upgrade (record/pause/resume/list/play/rename/delete/share, visible indicator), Ghost Scanner (entertainment sensor-anomaly, not real ghost detection), live hacker monitor FX (matrix/radar/scanline, DEMO labelled, reduced-motion respected). Authorized/own-network use only.
