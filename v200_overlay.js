/* CYBER TOOL X v2.0.0 — 130 tools, unique SVG icons, one-tool-one-app super panel, daily-life tools */
(function(){
"use strict";
const DAILY=[
["QR Generator","🔳","লেখা/লিংক থেকে QR কোড বানাও (ইন্টারনেট লাগবে, ছবি ডাউনলোড করা যাবে)","QR স্ক্যানারে পড়লে লেখা/লিংক খুলবে। পেমেন্ট/ওয়াইফাই শেয়ারে কাজে লাগে।"],
["Currency Converter","💱","টাকা ↔ ডলার/ইউরো/রুপি হিসাব, রেট নিজে বদলানো যায়","অফলাইন আনুমানিক রেট — আসল রেট বদলায়, বড় লেনদেনে ব্যাংকের রেট দেখো।"],
["World Clock","🌍","ঢাকা, লন্ডন, নিউইয়র্ক, দুবাই, টোকিওর এখনকার সময়","বিদেশে কল/মিটিংয়ের আগে সময় মিলিয়ে নাও।"],
["Prayer Time","🕌","অবস্থান অনুযায়ী নামাজের আনুমানিক সময় (ঢাকা প্রিসেট)","সূর্যের অবস্থান থেকে হিসাব; মসজিদের সময়ের সঙ্গে ২-৩ মিনিট ফারাক হতে পারে।"],
["Bangla Date","📅","আজকের বাংলা তারিখ, মাস ও ঋতু","বাংলাদেশের সংশোধিত বাংলা পঞ্জিকা অনুযায়ী।"],
["Age Calculator","🎂","জন্মতারিখ থেকে বয়স বছর-মাস-দিনে","ফর্ম/আবেদনে বয়স লিখতে কাজে লাগে।"],
["Date Difference","🗓️","দুই তারিখের মধ্যে কত দিন/সপ্তাহ","ছুটি, ডেডলাইন, মেয়াদ হিসাব।"],
["BMI Calculator","⚖️","ওজন-উচ্চতা থেকে BMI ও অবস্থা","18.5-24.9 স্বাভাবিক ধরা হয়; এটি ডাক্তারি পরামর্শ নয়।"],
["Expense Tracker","🧾","প্রতিদিনের খরচ লিখে রাখো, মোট দেখো (ফোনেই সেভ)","কোথায় টাকা যাচ্ছে বোঝা যায়।"],
["Checklist","✅","কাজের তালিকা, টিক দিলে সেভ থাকে","বাজার/কাজ ভুলবে না।"],
["Password Generator","🔐","শক্তিশালী পাসওয়ার্ড বানাও, শক্তি মাপো","লম্বা + সংখ্যা + চিহ্ন = শক্তিশালী। কারো সঙ্গে শেয়ার কোরো না।"],
["Text Counter","🔤","শব্দ, অক্ষর, লাইন, পড়ার সময় গোনো","পোস্ট/রচনার শব্দসীমা মেলাতে।"],
["Case Converter","Aa","UPPER, lower, Title, Sentence কেস বদলাও","লেখা সাজাতে দ্রুত।"],
["Image Compressor","🖼️","ছবির সাইজ কমাও, ডাউনলোড করো (অফলাইন)","আপলোড/শেয়ারে ডেটা বাঁচে।"],
["Image Resizer","📐","ছবির প্রস্থ বদলে ডাউনলোড করো (অফলাইন)","প্রোফাইল/ফর্মের মাপে আনতে।"],
["Color Palette","🎨","এক রঙ থেকে মিলিয়ে রঙের সেট বানাও","ডিজাইন/পোস্টারে রঙ মেলাতে।"],
["Percentage Calculator","％","শতকরা, ছাড়, বাড়তি হিসাব","দোকানের ছাড় যাচাই।"],
["EMI Calculator","🏦","ঋণের মাসিক কিস্তি ও মোট সুদ","ঋণ নেওয়ার আগে মোট খরচ বোঝো।"],
["Tip & Bill Split","🍽️","বিল + টিপস, জনপ্রতি ভাগ","বন্ধুদের সঙ্গে খাওয়ার হিসাব।"],
["Unit Price Compare","🛒","কোন প্যাকেট সস্তা — প্রতি একক দাম তুলনা","বাজারে ঠকবে না।"],
["Countdown Days","⏳","বিশেষ দিন পর্যন্ত কত দিন বাকি","পরীক্ষা/অনুষ্ঠানের প্রস্তুতি।"],
["Habit Tracker","🌱","প্রতিদিনের অভ্যাস টিক দাও, ধারাবাহিক দিন গোনো","ছোট অভ্যাসই বড় বদল আনে।"],
["Water Tracker","💧","আজ কয় গ্লাস পানি খেলে গোনো","সাধারণত দিনে ৬-৮ গ্লাস ভালো (শরীর অনুযায়ী)।"],
["Random Picker","🎯","তালিকা থেকে এলোমেলো একজন/একটি বাছো","লটারি/পালা ঠিক করতে নিরপেক্ষ।"],
["Typing Speed","⌨️","বাংলা/ইংরেজি টাইপিং গতি মাপো (WPM)","অনুশীলনে গতি বাড়ে।"],
["Reaction Test","⚡","সবুজ হলেই চাপ দাও, প্রতিক্রিয়ার সময় মাপো","কম মিলিসেকেন্ড = দ্রুত প্রতিক্রিয়া।"],
["Pomodoro Focus","🍅","২৫ মিনিট মনোযোগ + ৫ মিনিট বিরতি টাইমার","পড়া/কাজে মনোযোগ বাড়ায়।"],
["Sleep Calculator","😴","কখন ঘুমালে/উঠলে ভালো — ঘুমের চক্র হিসাব","৯০ মিনিটের চক্র শেষে উঠলে সতেজ লাগে।"],
["Fuel Cost","⛽","দূরত্ব ও মাইলেজ থেকে জ্বালানি খরচ","যাত্রার বাজেট আগে জানো।"],
["Storage Info","💾","ফোনের ওয়েব স্টোরেজ কতটা ব্যবহৃত/ফাঁকা","জায়গা কমলে অপ্রয়োজনীয় ফাইল মুছো।"]];
DAILY.forEach(d=>{if(!TOOLS.some(t=>t.name===d[0])){TOOLS.push({cat:"দৈনন্দিন",icon:d[1],name:d[0]});GUIDE_EXTRA[d[0]]=[d[2],d[3]];}});
/* ---------- unique SVG icons ---------- */
const M={
magnet:'<path d="M14 8v14a8 8 0 0 0 16 0V8"/><path d="M14 8h8v8h-8zM22 8h8v8h-8z" fill="currentColor" stroke="none" opacity=".85"/>',
wave:'<path d="M4 22c5-12 9 12 14 0s9 12 14 0 5-8 8-4"/>',
gyro:'<circle cx="22" cy="22" r="14"/><ellipse cx="22" cy="22" rx="14" ry="6"/><ellipse cx="22" cy="22" rx="6" ry="14"/><circle cx="22" cy="22" r="3" fill="currentColor"/>',
sun:'<circle cx="22" cy="22" r="8"/><path d="M22 4v5M22 35v5M4 22h5M35 22h5M9 9l4 4M31 31l4 4M35 9l-4 4M13 31l-4 4"/>',
cloud:'<path d="M13 34h20a7 7 0 0 0 1-14 11 11 0 0 0-21 2 7 7 0 0 0 0 12z"/><path d="M16 38l-2 4M24 38l-2 4M32 38l-2 4"/>',
hand:'<path d="M15 38V18a3 3 0 0 1 6 0V12a3 3 0 0 1 6 0v6V14a3 3 0 0 1 6 0v12c0 8-5 13-11 13S13 34 13 27v-4a3 3 0 0 1 2-3z"/>',
compass:'<circle cx="22" cy="22" r="16"/><path d="M29 15l-4 10-10 4 4-10z" fill="currentColor" opacity=".8"/><circle cx="22" cy="22" r="2" fill="#fff"/>',
steps:'<ellipse cx="16" cy="14" rx="5" ry="8"/><ellipse cx="29" cy="30" rx="5" ry="8"/><circle cx="11" cy="26" r="2"/><circle cx="34" cy="18" r="2"/>',
drop:'<path d="M22 5c7 10 12 16 12 23a12 12 0 1 1-24 0c0-7 5-13 12-23z"/><path d="M16 29a6 6 0 0 0 5 6"/>',
thermo:'<path d="M19 6a3 3 0 0 1 6 0v20a8 8 0 1 1-6 0z"/><circle cx="22" cy="34" r="4" fill="currentColor"/><path d="M22 34V16"/>',
apple:'<path d="M22 15c-8-6-18 1-15 11 2 8 8 14 11 12 2-1 6-1 8 0 3 2 9-4 11-12 3-10-7-17-15-11z"/><path d="M22 15c0-5 3-8 8-9-1 5-4 8-8 9z"/>',
rotate:'<path d="M36 22a14 14 0 1 1-4-10"/><path d="M36 5v8h-8"/>',
arrow:'<path d="M6 22h26M24 12l10 10-10 10"/><path d="M6 12v20"/>',
phone:'<rect x="14" y="5" width="16" height="34" rx="3"/><path d="M20 34h4M18 12l8 8M26 12l-8 8"/>',
heart:'<path d="M22 38S7 28 7 17a8 8 0 0 1 15-4 8 8 0 0 1 15 4c0 11-15 21-15 21z"/><path d="M11 22h7l3-6 4 10 3-4h5"/>',
wifi:'<path d="M6 18a24 24 0 0 1 32 0M11 25a16 16 0 0 1 22 0M16 32a8 8 0 0 1 12 0"/><circle cx="22" cy="37" r="3" fill="currentColor"/>',
scan:'<path d="M8 16V8h8M28 8h8v8M36 28v8h-8M16 36H8v-8"/><path d="M8 22h28"/>',
bt:'<path d="M17 8l12 11-12 11V8zM17 19l12-11M17 25l12 11"/>',
tower:'<path d="M22 14v26M14 40l8-26 8 26M16 30h12M18 22h8"/><path d="M12 12a14 14 0 0 1 20 0M16 7a20 20 0 0 1 12 0"/>',
gauge:'<path d="M7 34a17 17 0 1 1 30 0"/><path d="M22 30L31 16"/><circle cx="22" cy="30" r="3" fill="currentColor"/><path d="M10 28h4M34 28h-4M22 12v4"/>',
pulse:'<path d="M4 22h10l4-12 7 24 4-12h11"/>',
globe:'<circle cx="22" cy="22" r="16"/><path d="M6 22h32M22 6c6 6 6 26 0 32M22 6c-6 6-6 26 0 32"/>',
plug:'<path d="M16 6v10M28 6v10M12 16h20v6a10 10 0 0 1-20 0zM22 32v7"/>',
book:'<path d="M10 7h22a4 4 0 0 1 4 4v26H14a4 4 0 0 1-4-4z"/><path d="M10 33a4 4 0 0 1 4-4h22M17 15h12M17 21h8"/>',
nfc:'<path d="M14 14a12 12 0 0 1 0 16M20 10a18 18 0 0 1 0 24M27 6a24 24 0 0 1 0 32"/><circle cx="10" cy="22" r="3" fill="currentColor"/>',
qr:'<rect x="7" y="7" width="12" height="12"/><rect x="25" y="7" width="12" height="12"/><rect x="7" y="25" width="12" height="12"/><path d="M25 25h5v5h-5zM32 32h5v5h-5zM11 11h4v4h-4zM29 11h4v4h-4zM11 29h4v4h-4z" fill="currentColor" stroke="none"/>',
barcode:'<path d="M8 10v24M13 10v24M17 10v24M23 10v24M27 10v24M33 10v24M37 10v24"/>',
eye:'<path d="M4 22s7-11 18-11 18 11 18 11-7 11-18 11S4 22 4 22z"/><circle cx="22" cy="22" r="6"/><circle cx="22" cy="22" r="2" fill="currentColor"/>',
bolt:'<path d="M25 4L10 25h10l-3 15 17-22H23z" fill="currentColor" opacity=".85"/>',
sliders:'<path d="M10 12h24M10 22h24M10 32h24"/><circle cx="17" cy="12" r="4" fill="#0B1930"/><circle cx="29" cy="22" r="4" fill="#0B1930"/><circle cx="14" cy="32" r="4" fill="#0B1930"/>',
music:'<path d="M17 34V10l18-4v22"/><circle cx="12" cy="34" r="5"/><circle cx="30" cy="28" r="5"/>',
speaker:'<path d="M8 18h7l12-10v28L15 26H8z"/><path d="M32 16a10 10 0 0 1 0 12M36 12a16 16 0 0 1 0 20"/>',
sonar:'<circle cx="22" cy="22" r="4" fill="currentColor"/><circle cx="22" cy="22" r="10"/><circle cx="22" cy="22" r="16"/><path d="M22 22L34 10"/>',
guitar:'<circle cx="17" cy="29" r="10"/><circle cx="17" cy="29" r="4"/><path d="M24 22L38 8M32 6l6 6"/>',
metro:'<path d="M15 40L22 6l7 34z"/><path d="M22 30L33 14"/><circle cx="31" cy="17" r="3" fill="currentColor"/>',
mic:'<rect x="17" y="5" width="10" height="22" rx="5"/><path d="M11 20a11 11 0 0 0 22 0M22 31v7M15 40h14"/>',
noise:'<circle cx="10" cy="12" r="2" fill="currentColor"/><circle cx="22" cy="9" r="2" fill="currentColor"/><circle cx="34" cy="14" r="2" fill="currentColor"/><circle cx="14" cy="24" r="2" fill="currentColor"/><circle cx="28" cy="26" r="2" fill="currentColor"/><circle cx="10" cy="36" r="2" fill="currentColor"/><circle cx="24" cy="37" r="2" fill="currentColor"/><circle cx="36" cy="34" r="2" fill="currentColor"/>',
chat:'<path d="M7 9h30v20H20l-9 8v-8H7z"/><path d="M13 16h18M13 22h12"/>',
graph:'<path d="M7 6v31h31"/><path d="M10 30l8-10 6 5 10-14"/><circle cx="34" cy="11" r="3" fill="currentColor"/>',
pin:'<path d="M22 40S10 29 10 18a12 12 0 1 1 24 0c0 11-12 22-12 22z"/><circle cx="22" cy="18" r="5"/>',
mountain:'<path d="M4 38L17 14l7 10 5-6 11 20z"/><circle cx="33" cy="10" r="4"/>',
ruler:'<rect x="5" y="17" width="34" height="11" rx="2" transform="rotate(-18 22 22)"/><path d="M13 19l2 5M20 16l2 5M27 13l2 5"/>',
angle:'<path d="M10 38L34 10M10 38h28"/><path d="M20 38a10 10 0 0 0-3-8"/>',
level:'<rect x="5" y="17" width="34" height="11" rx="5"/><circle cx="22" cy="22" r="4"/><path d="M16 17v11M28 17v11"/>',
protractor:'<path d="M6 34a16 16 0 0 1 32 0z"/><path d="M22 34L32 20M12 26l3 3M22 20v5M32 26l-3 3"/>',
stopwatch:'<circle cx="22" cy="26" r="14"/><path d="M22 26V16M17 6h10M22 6v6"/>',
hourglass:'<path d="M13 6h18M13 38h18M15 6c0 10 14 10 14 16S15 32 15 38M29 6c0 10-14 10-14 16s14 10 14 16"/>',
flag:'<path d="M11 40V6"/><path d="M11 8h22l-5 7 5 7H11z" fill="currentColor" opacity=".8"/>',
pendulum:'<path d="M22 5v22"/><circle cx="22" cy="32" r="7"/><path d="M8 8a18 18 0 0 1 28 0" stroke-dasharray="3 4"/>',
parachute:'<path d="M6 20a16 16 0 0 1 32 0z"/><path d="M6 20l12 12M38 20L26 32M22 12v20"/><rect x="17" y="32" width="10" height="7"/>',
vibrate:'<rect x="16" y="9" width="12" height="26" rx="3"/><path d="M9 16v12M35 16v12M5 19v6M39 19v6"/>',
palette:'<path d="M22 6a16 16 0 1 0 0 32c3 0 3-4 6-4h4a8 8 0 0 0 6-13C35 11 29 6 22 6z"/><circle cx="15" cy="16" r="3" fill="currentColor"/><circle cx="25" cy="13" r="3" fill="currentColor"/><circle cx="14" cy="27" r="3" fill="currentColor"/>',
search:'<circle cx="19" cy="19" r="12"/><path d="M28 28l10 10M19 13v12M13 19h12"/>',
moon:'<path d="M34 30A16 16 0 1 1 14 8a13 13 0 0 0 20 22z"/><path d="M33 8l1 4 4 1-4 1-1 4-1-4-4-1 4-1z" fill="currentColor"/>',
run:'<circle cx="29" cy="8" r="4"/><path d="M25 15l-7 8 6 5-2 11M18 23l-9 4M24 28l8 4 2 8M25 15l8 4 6-2"/>',
wheel:'<circle cx="22" cy="22" r="16"/><circle cx="22" cy="22" r="4"/><path d="M22 6v12M22 26v12M6 22h12M26 22h12M11 11l8 8M33 11l-8 8M11 33l8-8M33 33l-8-8"/>',
doc:'<path d="M12 5h14l8 8v26H12z"/><path d="M26 5v8h8M17 20h11M17 26h11M17 32h7"/>',
ff:'<path d="M8 12l12 10L8 32zM24 12l12 10-12 10z" fill="currentColor" opacity=".85"/>',
snail:'<circle cx="18" cy="26" r="11"/><circle cx="18" cy="26" r="5"/><path d="M7 37h28c3 0 4-6 1-9M33 28V15M33 15l5-4M33 15l-5-5"/>',
mirror:'<ellipse cx="22" cy="18" rx="12" ry="14"/><path d="M22 32v8M15 40h14M17 12l6 8M22 9l7 10"/>',
flash:'<path d="M17 18h10l3 20H14z"/><path d="M17 18l2-9h6l2 9M22 2v4M10 6l3 3M34 6l-3 3"/>',
calc:'<rect x="11" y="5" width="22" height="34" rx="3"/><path d="M16 12h12"/><circle cx="17" cy="21" r="1.6" fill="currentColor"/><circle cx="22" cy="21" r="1.6" fill="currentColor"/><circle cx="27" cy="21" r="1.6" fill="currentColor"/><circle cx="17" cy="28" r="1.6" fill="currentColor"/><circle cx="22" cy="28" r="1.6" fill="currentColor"/><circle cx="27" cy="28" r="1.6" fill="currentColor"/>',
convert:'<path d="M8 15h24M26 8l7 7-7 7M36 30H12M18 23l-7 7 7 7"/>',
resistor:'<path d="M4 22h6l3-9 6 18 6-18 6 18 3-9h6"/>',
omega:'<path d="M13 34a13 13 0 1 1 18 0l4 5H27l-5-6-5 6H9z"/>',
divider:'<path d="M22 5v8M14 13h16l-8 12zM22 25v6M14 38h16M22 31v7"/><circle cx="34" cy="25" r="3"/>',
bulb:'<path d="M15 30a11 11 0 1 1 14 0c-2 2-2 4-2 6H17c0-2 0-4-2-6z"/><path d="M18 40h8M20 24l2-6 2 6"/>',
battery:'<rect x="5" y="15" width="30" height="15" rx="3"/><path d="M39 20v5"/><rect x="9" y="19" width="17" height="7" fill="currentColor" stroke="none"/>',
lambda:'<path d="M13 8l9 14L13 36M22 22l9 14"/>',
morse:'<circle cx="9" cy="22" r="3" fill="currentColor"/><path d="M16 22h10"/><circle cx="33" cy="22" r="3" fill="currentColor"/><path d="M9 12h8M27 32h10"/>',
sos:'<circle cx="22" cy="22" r="16"/><path d="M22 13v18M13 22h18"/>',
note:'<path d="M11 6h22v32H11z"/><path d="M16 14h12M16 20h12M16 26h8"/>',
pen:'<path d="M30 6l8 8L16 36l-10 3 3-10z"/><path d="M26 10l8 8"/>',
dice:'<rect x="8" y="8" width="28" height="28" rx="6"/><circle cx="16" cy="16" r="3" fill="currentColor"/><circle cx="28" cy="16" r="3" fill="currentColor"/><circle cx="22" cy="22" r="3" fill="currentColor"/><circle cx="16" cy="28" r="3" fill="currentColor"/><circle cx="28" cy="28" r="3" fill="currentColor"/>',
coin:'<circle cx="22" cy="22" r="16"/><path d="M22 12v20M28 16c-2-3-10-3-10 2 0 6 12 3 12 8 0 5-9 5-12 1"/>',
map:'<path d="M6 10l10-4 12 4 10-4v28l-10 4-12-4-10 4z"/><path d="M16 6v28M28 10v28"/>',
list:'<path d="M16 12h22M16 22h22M16 32h22"/><circle cx="9" cy="12" r="2" fill="currentColor"/><circle cx="9" cy="22" r="2" fill="currentColor"/><circle cx="9" cy="32" r="2" fill="currentColor"/>',
radio:'<rect x="7" y="18" width="30" height="20" rx="3"/><path d="M12 18L34 5"/><circle cx="16" cy="28" r="5"/><path d="M27 24h6M27 30h6"/>',
tv:'<rect x="6" y="13" width="32" height="23" rx="3"/><path d="M14 5l8 8 8-8M17 40h10"/>',
sat:'<rect x="18" y="18" width="9" height="9" transform="rotate(45 22 22)"/><path d="M14 14L5 5M30 30l9 9M8 18l6-6-4-4-6 6zM36 26l-6 6 4 4 6-6z"/>',
plane:'<path d="M40 22L10 34l6-12-6-12z"/><path d="M16 22h24"/>',
flame:'<path d="M22 4c3 8 12 12 12 22a12 12 0 1 1-24 0c0-6 4-9 6-14 2 3 4 4 6 4-1-4-1-8 0-12z"/>',
film:'<rect x="7" y="8" width="30" height="28" rx="3"/><path d="M15 8v28M29 8v28M7 16h8M7 28h8M29 16h8M29 28h8"/>',
pick:'<path d="M8 14a20 20 0 0 1 28 0M22 12v26"/><path d="M8 14l6 2M36 14l-6 2"/>',
money:'<rect x="5" y="12" width="34" height="20" rx="3"/><circle cx="22" cy="22" r="6"/><path d="M10 17h.1M34 27h.1"/>',
calendar:'<rect x="7" y="9" width="30" height="29" rx="3"/><path d="M7 18h30M15 5v8M29 5v8"/><circle cx="16" cy="26" r="2" fill="currentColor"/><circle cx="24" cy="26" r="2" fill="currentColor"/><circle cx="16" cy="33" r="2" fill="currentColor"/>',
cake:'<path d="M8 38h28v-12H8zM8 32c4 3 7-3 11 0s7-3 11 0 4 2 6 0"/><path d="M15 26v-6M22 26v-6M29 26v-6"/><circle cx="15" cy="17" r="2" fill="currentColor"/><circle cx="22" cy="17" r="2" fill="currentColor"/><circle cx="29" cy="17" r="2" fill="currentColor"/>',
check:'<rect x="8" y="7" width="28" height="32" rx="3"/><path d="M14 17l4 4 8-8M14 30l4 4 8-8"/>',
lock:'<rect x="11" y="19" width="22" height="19" rx="3"/><path d="M16 19v-5a6 6 0 0 1 12 0v5"/><circle cx="22" cy="28" r="3" fill="currentColor"/>',
text:'<path d="M10 10h24M22 10v26M15 36h14"/>',
image:'<rect x="6" y="8" width="32" height="28" rx="3"/><circle cx="16" cy="17" r="3"/><path d="M6 32l10-9 7 6 6-5 9 8"/>',
percent:'<path d="M34 8L10 36"/><circle cx="14" cy="14" r="6"/><circle cx="30" cy="30" r="6"/>',
bank:'<path d="M6 17L22 7l16 10zM9 17v16M17 17v16M27 17v16M35 17v16M5 37h34"/>',
cart:'<path d="M5 8h5l4 24h22l4-17H12"/><circle cx="16" cy="38" r="3"/><circle cx="33" cy="38" r="3"/>',
sprout:'<path d="M22 40V24M22 24c0-8-6-12-14-12 0 9 5 13 14 12zM22 20c0-8 6-12 14-12 0 9-5 13-14 12z"/>',
target:'<circle cx="22" cy="22" r="16"/><circle cx="22" cy="22" r="10"/><circle cx="22" cy="22" r="4" fill="currentColor"/>',
keyboard:'<rect x="5" y="13" width="34" height="19" rx="3"/><path d="M10 19h.1M16 19h.1M22 19h.1M28 19h.1M34 19h.1M13 27h18"/>',
tomato:'<circle cx="22" cy="27" r="13"/><path d="M22 14c-2-5-7-6-11-4 3 3 7 4 11 4zM22 14c2-5 7-6 11-4-3 3-7 4-11 4zM22 14V8"/>',
fuel:'<path d="M10 40V10a3 3 0 0 1 3-3h12a3 3 0 0 1 3 3v30M7 40h26M14 13h10v9H14zM28 18l6 6v10a3 3 0 0 0 6 0V22l-6-7"/>'};
const MOTIF={"Magnetometer":"magnet","Accelerometer":"wave","Gyroscope":"gyro","Light":"sun","Barometer":"cloud","Proximity":"hand","Compass":"compass","Step Counter":"steps","Humidity":"drop","Temperature":"thermo","Gravity":"apple","Rotation":"rotate","Linear Acceleration":"arrow","Orientation":"phone","Heart Rate":"heart","WiFi Analyzer":"wifi","WiFi Scanner":"scan","Bluetooth Scanner":"bt","BLE Scanner":"bt","Cell Tower Info":"tower","Network Speed":"gauge","Ping":"pulse","IP Info":"globe","Port Scanner":"plug","DNS Lookup":"book","NFC Reader":"nfc","QR Scanner":"qr","Barcode Scanner":"barcode","IR Detector":"eye","EMF Detector":"bolt","Audio Spectrum":"sliders","Tone Generator":"music","Decibel Meter":"speaker","Sonar":"sonar","Tuner":"guitar","Metronome":"metro","Voice Recorder":"mic","Frequency Counter":"wave","White Noise":"noise","Ultrasonic Generator":"sonar","Infrasound Generator":"wave","Echo Test":"chat","Doppler":"convert","Audio Oscilloscope":"pulse","Sound Level Graph":"graph","GPS Speed":"pin","Altimeter":"mountain","Distance Measure":"ruler","Angle Measure":"angle","Level Tool":"level","Ruler":"ruler","Protractor":"protractor","Stopwatch":"stopwatch","Timer":"hourglass","Lap Counter":"flag","Pendulum":"pendulum","Free Fall":"parachute","Vibration Meter":"vibrate","Lux Meter":"sun","Color Picker":"palette","Magnifier":"search","Night Vision Filter":"moon","Motion Detector":"run","Light Flicker Detector":"bolt","Color Analyzer":"wheel","Document Scanner":"doc","Timelapse":"ff","Slow Motion":"snail","Mirror":"mirror","Flashlight SOS":"flash","Scientific Calculator":"calc","Unit Converter":"convert","Resistor Color Code":"resistor","Ohm's Law":"omega","Voltage Divider":"divider","LED Resistor":"bulb","Battery Calculator":"battery","Frequency to Wavelength":"lambda","Morse Code":"morse","Morse Flashlight":"flash","Text to Speech":"speaker","Speech to Text":"mic","Notepad":"note","Drawing Pad":"pen","Random Number":"dice","Dice":"dice","Coin Flip":"coin","Compass Map":"map","Location Share":"pin","Emergency SOS":"sos","Battery Info":"battery","Device Info":"phone","Sensor List":"list","RTL-SDR Waterfall":"radio","SSTV Decoder":"tv","APRS Decoder":"sat","ADS-B Aircraft Tracker":"plane","RF Heatmap":"flame","Spectrogram Recorder":"film","Metal Detector Pro":"pick","QR Generator":"qr","Currency Converter":"money","World Clock":"globe","Prayer Time":"moon","Bangla Date":"calendar","Age Calculator":"cake","Date Difference":"calendar","BMI Calculator":"heart","Expense Tracker":"note","Checklist":"check","Password Generator":"lock","Text Counter":"text","Case Converter":"text","Image Compressor":"image","Image Resizer":"image","Color Palette":"palette","Percentage Calculator":"percent","EMI Calculator":"bank","Tip & Bill Split":"money","Unit Price Compare":"cart","Countdown Days":"hourglass","Habit Tracker":"sprout","Water Tracker":"drop","Random Picker":"target","Typing Speed":"keyboard","Reaction Test":"bolt","Pomodoro Focus":"tomato","Sleep Calculator":"moon","Fuel Cost":"fuel","Storage Info":"list"};
const CATCOL={"সেন্সর":"#00E5FF","সিগন্যাল":"#38F27A","আওয়াজ":"#B388FF","মাপজোক":"#FFD740","ক্যামেরা":"#FF6EC7","হিসাব":"#69F0AE","অন্যান্য":"#FFAB40","অ্যাডভান্সড":"#FF5252","দৈনন্দিন":"#4DD0E1"};
function iconSVG(t,size){const i=TOOLS.indexOf(t),h=(hueOf(t.name)+i*7)%360,col=CATCOL[t.cat]||"#00E5FF";
 const dots=[0,1,2,3].map(k=>{const on=(i>>k)&1;return `<circle cx="${9+k*4}" cy="40" r="1.4" fill="${on?col:'#ffffff33'}"/>`}).join("");
 const dash=(i%5)*3+2;
 return `<svg class="svgIco" width="${size||46}" height="${size||46}" viewBox="0 0 44 44" role="img" aria-label="${esc(t.name)}" style="color:hsl(${h},95%,72%);filter:drop-shadow(0 0 6px ${col}88)"><defs><linearGradient id="g${i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${col}" stop-opacity=".28"/><stop offset="1" stop-color="hsl(${h},95%,60%)" stop-opacity=".08"/></linearGradient></defs><rect x="2" y="2" width="40" height="40" rx="12" fill="url(#g${i})" stroke="${col}" stroke-width="1.4" stroke-dasharray="${dash} 3"/><g fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" transform="translate(4.4,3.4) scale(.8)">${M[MOTIF[t.name]||"target"]}</g>${dots}</svg>`}
iconHTML=function(t){return `<div class="toolIcon svgWrap" aria-hidden="true">${iconSVG(t,52)}</div>`};
window.__ctxIcons=()=>TOOLS.map(t=>iconSVG(t,46));
/* ---------- super panel for every tool ---------- */
let superTimer=null,dailyTimer=null,dailyOn=false,alertArmed=false,alertFired=false;
const _stop20=stopAll;stopAll=function(k){clearInterval(superTimer);clearInterval(dailyTimer);superTimer=dailyTimer=null;dailyOn=false;alertArmed=false;_stop20(k)};
function histKey(n){return "ctx_hist_"+n}
function getHist(n){try{return JSON.parse(localStorage.getItem(histKey(n))||"[]")}catch(e){return[]}}
function snapshot(auto){if(!curTool)return;const o=$("out");const txt=o?o.textContent.trim():"";if(!txt||txt==="—")return;
 const h=getHist(curTool.name);const last=h[h.length-1];if(auto&&last&&last.t===txt)return;
 h.push({d:new Date().toLocaleString("bn-BD"),t:txt});while(h.length>50)h.shift();
 localStorage.setItem(histKey(curTool.name),JSON.stringify(h));renderHist()}
function renderHist(){const el=$("superHist");if(!el||!curTool)return;const h=getHist(curTool.name);
 el.innerHTML=h.length?h.slice(-8).reverse().map(x=>`<div class="histRow"><small>${esc(x.d)}</small><br>${esc(x.t)}</div>`).join(""):'<p class="note">এখনো ইতিহাস নেই — 📌 স্ন্যাপশট চাপো বা টুল ON রাখো, নিজে লগ হবে।</p>'}
function superPanel(t){return `<div class="guideCard superCard"><h3>🚀 সুপার পাওয়ার — ${esc(t.name)}</h3>
 <div class="row"><button class="btn" onclick="ctxSnapshot()">📌 স্ন্যাপশট</button>
 <button class="btn" onclick="ctxCopy()">📋 কপি</button><button class="btn" onclick="ctxShare()">🔗 শেয়ার</button>
 <button class="btn" onclick="ctxExport()">⬇️ এক্সপোর্ট</button><button class="btn" onclick="ctxFull()">⛶ ফুলস্ক্রিন</button></div>
 <div class="row"><label>⚠️ অ্যালার্ট মান<input id="alertVal" type="number" placeholder="যেমন 80"></label>
 <button class="btn" onclick="ctxAlert()">অ্যালার্ট চালু/বন্ধ</button>
 <label>🎯 ক্যালিব্রেশন অফসেট<input id="calOff" type="number" value="0" step="any"></label></div>
 <div class="row"><span>সংশোধিত মান: <b id="calVal">—</b></span><span>অ্যালার্ট: <b id="alertState">বন্ধ</b></span>
 <button class="btn" onclick="ctxResetStats()">↺ স্ট্যাট রিসেট</button>
 <button class="btn" onclick="ctxClearHist()">🗑️ ইতিহাস মুছো</button></div>
 <h4>🕘 ইতিহাস / লগ</h4><div id="superHist"></div></div>`}
function startSuper(){clearInterval(superTimer);renderHist();let tick=0;
 superTimer=setInterval(()=>{tick++;const cv=$("calVal");
  if(cv)cv.textContent=(typeof vizVal==="number"&&vizVal!=null)?(vizVal+(parseFloat(($("calOff")||{}).value)||0)).toFixed(2):"—";
  if(alertArmed&&typeof vizVal==="number"&&vizVal!=null){const th=parseFloat(($("alertVal")||{}).value);
   if(!isNaN(th)&&vizVal>=th&&!alertFired){alertFired=true;try{beep(990,.25)}catch(e){}try{navigator.vibrate&&navigator.vibrate([200,100,200])}catch(e){}
    const o=$("out");if(o)o.textContent="⚠️ অ্যালার্ট! মান "+vizVal.toFixed(2)+" ≥ "+th}
   if(!isNaN(th)&&vizVal<th)alertFired=false}
  if(tick%10===0&&(powerOn||dailyOn))snapshot(true)},700)}
window.ctxSnapshot=()=>snapshot(false);
window.ctxCopy=()=>{const o=$("out");const t=(curTool?curTool.name+": ":"")+(o?o.textContent:"");
 if(navigator.clipboard)navigator.clipboard.writeText(t);const el=$("alertState");if(el)el.textContent="কপি হয়েছে ✅"};
window.ctxShare=()=>{const o=$("out");const t=(curTool?curTool.name+": ":"")+(o?o.textContent:"")+" — CYBER TOOL X";
 if(navigator.share)navigator.share({title:"CYBER TOOL X",text:t}).catch(()=>{});else window.ctxCopy()};
window.ctxExport=()=>{if(!curTool)return;const h=getHist(curTool.name);const o=$("out");
 const csv="time,result\n"+h.map(x=>'"'+x.d.replace(/"/g,'""')+'","'+x.t.replace(/"/g,'""')+'"').join("\n")+"\nnow,\""+(o?o.textContent.replace(/"/g,'""'):"")+"\"";
 const a=document.createElement("a");a.download=curTool.name.replace(/\W+/g,"-")+"-log.csv";
 a.href=URL.createObjectURL(new Blob(["\ufeff"+csv],{type:"text/csv"}));a.click()};
window.ctxFull=()=>{const el=$("tool");if(document.fullscreenElement)document.exitFullscreen();
 else if(el&&el.requestFullscreen)el.requestFullscreen().catch(()=>{})};
window.ctxAlert=()=>{alertArmed=!alertArmed;alertFired=false;const el=$("alertState");
 if(el)el.textContent=alertArmed?"চালু — মান পৌঁছালে শব্দ+ভাইব্রেশন":"বন্ধ"};
window.ctxResetStats=()=>{try{vizHist.length=0}catch(e){}const el=$("alertState");if(el)el.textContent="স্ট্যাট রিসেট ✅"};
window.ctxClearHist=()=>{if(curTool)localStorage.removeItem(histKey(curTool.name));renderHist()};
/* ---------- daily tool screens ---------- */
const F=(id,label,val,type)=>`<label>${label}<input id="${id}" type="${type||"number"}" value="${val==null?"":val}"></label>`;
const DAILY_UI={
"QR Generator":()=>F("d1","লেখা / লিংক","https://example.com","text")+'<div id="qrBox" style="text-align:center"></div><p class="note">ইন্টারনেট লাগবে (QR ছবি অনলাইনে তৈরি হয়)। অফলাইনে QR Scanner টুল ব্যবহার করো।</p>',
"Currency Converter":()=>`<label>মুদ্রা<select id="d0"><option value="122">USD ডলার</option><option value="132">EUR ইউরো</option><option value="1.45">INR রুপি</option><option value="32.5">SAR রিয়াল</option><option value="33.2">AED দিরহাম</option><option value="0.81">JPY ইয়েন</option></select></label>`+F("d1","পরিমাণ (বিদেশি মুদ্রা)",100)+F("d2","রেট (১ একক = কত টাকা, নিজে বদলাও)",122),
"World Clock":()=>'<p class="note">প্রতি সেকেন্ডে নিজে আপডেট হয়। OFF চাপলে থামবে।</p>',
"Prayer Time":()=>F("d1","অক্ষাংশ (ঢাকা 23.81)",23.81)+F("d2","দ্রাঘিমাংশ (ঢাকা 90.41)",90.41)+F("d3","টাইমজোন (বাংলাদেশ 6)",6),
"Bangla Date":()=>F("d1","তারিখ (খালি = আজ)","","date"),
"Age Calculator":()=>F("d1","জন্মতারিখ","2000-01-01","date"),
"Date Difference":()=>F("d1","শুরুর তারিখ","","date")+F("d2","শেষের তারিখ","","date"),
"BMI Calculator":()=>F("d1","ওজন (কেজি)",65)+F("d2","উচ্চতা (সেমি)",165),
"Expense Tracker":()=>F("d1","খরচের নাম","বাজার","text")+F("d2","টাকা",200)+'<div id="dList"></div>',
"Checklist":()=>F("d1","নতুন কাজ","বাজার করা","text")+'<div id="dList"></div>',
"Password Generator":()=>F("d1","দৈর্ঘ্য",16)+'<label>চিহ্ন (!@#) যোগ করো<input id="d2" type="checkbox" checked></label>',
"Text Counter":()=>'<label>লেখা<textarea id="d1" rows="5">আমি বাংলাদেশকে ভালোবাসি। I love my country.</textarea></label>',
"Case Converter":()=>'<label>লেখা<textarea id="d1" rows="4">cyber tool x daily tools</textarea></label>',
"Image Compressor":()=>'<label>ছবি বাছো<input id="d1" type="file" accept="image/*"></label>'+F("d2","মান (10-95, কম = ছোট ফাইল)",60)+'<div id="dPrev"></div>',
"Image Resizer":()=>'<label>ছবি বাছো<input id="d1" type="file" accept="image/*"></label>'+F("d2","নতুন প্রস্থ (px)",800)+'<div id="dPrev"></div>',
"Color Palette":()=>'<label>মূল রঙ<input id="d1" type="color" value="#00b4d8"></label><div id="dPrev" class="row"></div>',
"Percentage Calculator":()=>F("d1","মোট / আসল দাম",1000)+F("d2","শতকরা %",20),
"EMI Calculator":()=>F("d1","ঋণ (টাকা)",100000)+F("d2","বার্ষিক সুদ %",12)+F("d3","মেয়াদ (মাস)",24),
"Tip & Bill Split":()=>F("d1","বিল (টাকা)",1200)+F("d2","টিপস %",10)+F("d3","কতজন",4),
"Unit Price Compare":()=>F("d1","প্যাকেট A দাম",180)+F("d2","A পরিমাণ (গ্রাম/ml)",500)+F("d3","প্যাকেট B দাম",320)+F("d4","B পরিমাণ",1000),
"Countdown Days":()=>F("d1","বিশেষ তারিখ","","date")+F("d2","নাম","পরীক্ষা","text"),
"Habit Tracker":()=>F("d1","অভ্যাসের নাম","ব্যায়াম","text")+'<div id="dList"></div>',
"Water Tracker":()=>'<p class="note">প্রতিবার পানি খেলে ▶ চাপো। আজকের হিসাব সেভ থাকে।</p><div class="row"><button class="btn" onclick="ctxWater(-1)">− গ্লাস</button><button class="btn" onclick="ctxWater(0)">↺ আজ রিসেট</button></div>',
"Random Picker":()=>'<label>নামগুলো (কমা দিয়ে)<textarea id="d1" rows="3">রহিম, করিম, সুমন, নীলা, আরিফ</textarea></label>',
"Typing Speed":()=>'<p class="note" id="typeText">the quick brown fox jumps over the lazy dog</p><label>উপরে লেখাটা টাইপ করো<textarea id="d1" rows="3" placeholder="এখানে টাইপ শুরু করলেই সময় গোনা শুরু"></textarea></label>',
"Reaction Test":()=>'<button class="btn" id="reactBtn" style="width:100%;padding:34px;font-size:20px" onclick="ctxReact()">▶ শুরু করো — সবুজ হলে চাপ দাও</button>',
"Pomodoro Focus":()=>F("d1","মনোযোগ (মিনিট)",25)+F("d2","বিরতি (মিনিট)",5),
"Sleep Calculator":()=>F("d1","ঘুমানোর সময়","23:00","time"),
"Fuel Cost":()=>F("d1","দূরত্ব (কিমি)",100)+F("d2","মাইলেজ (কিমি/লিটার)",40)+F("d3","জ্বালানির দাম (টাকা/লিটার)",125),
"Storage Info":()=>'<p class="note">অ্যাপের ওয়েব স্টোরেজের হিসাব (পুরো ফোনের নয়)।</p>'};
function dv(id){const e=$(id);return e?e.value:""}
function dn(id){return parseFloat(dv(id))||0}
function lsGet(k,d){try{return JSON.parse(localStorage.getItem(k))||d}catch(e){return d}}
function lsSet(k,v){localStorage.setItem(k,JSON.stringify(v))}
let reactState=0,reactT0=0,reactTO=null,typeT0=0;
window.ctxReact=()=>{const b=$("reactBtn");if(!b)return;
 if(reactState===0){reactState=1;b.style.background="#c62828";b.textContent="অপেক্ষা করো… সবুজ হলেই চাপ!";
  reactTO=setTimeout(()=>{reactState=2;reactT0=performance.now();b.style.background="#2e7d32";b.textContent="এখন চাপ দাও! ⚡"},1200+Math.random()*2800)}
 else if(reactState===1){clearTimeout(reactTO);reactState=0;b.style.background="";b.textContent="আগে চেপে ফেলেছো! আবার ▶ শুরু করো";out("খুব তাড়াতাড়ি! সবুজ হওয়ার আগেই চেপেছো।")}
 else{const ms=Math.round(performance.now()-reactT0);reactState=0;b.style.background="";b.textContent="আবার ▶ শুরু করো";
  out("⚡ প্রতিক্রিয়া: "+ms+" ms"+(ms<250?" — দুর্দান্ত!":ms<400?" — ভালো":" — অনুশীলন করো"),ms)}};
window.ctxWater=(d)=>{const k="ctx_water_"+new Date().toDateString();let n=lsGet(k,0);
 n=d===0?0:Math.max(0,n+d);lsSet(k,n);out("💧 আজ "+n+" গ্লাস পানি"+(n>=8?" — লক্ষ্য পূরণ! 🎉":" — লক্ষ্য ৮ গ্লাস"),n)};
window.ctxDel=(kind,i)=>{const k="ctx_"+kind;const a=lsGet(k,[]);a.splice(i,1);lsSet(k,a);dailyRun(curTool.name)};
window.ctxToggle=(i)=>{const a=lsGet("ctx_check",[]);if(a[i])a[i].done=!a[i].done;lsSet("ctx_check",a);dailyRun(curTool.name)};
function prayerTimes(lat,lng,tz){const D=new Date();const jd=D.getTime()/86400000+2440587.5;
 const d=jd-2451545;const g=(357.529+0.98560028*d)%360;const q=(280.459+0.98564736*d)%360;
 const L=(q+1.915*Math.sin(g*Math.PI/180)+0.02*Math.sin(2*g*Math.PI/180))%360;
 const e=23.439-0.00000036*d;const RA=Math.atan2(Math.cos(e*Math.PI/180)*Math.sin(L*Math.PI/180),Math.cos(L*Math.PI/180))*180/Math.PI;
 const decl=Math.asin(Math.sin(e*Math.PI/180)*Math.sin(L*Math.PI/180))*180/Math.PI;
 let eqt=q/15-((RA%360)+360)%360/15;if(eqt>12)eqt-=24;if(eqt<-12)eqt+=24;
 const noon=12+tz-lng/15-eqt;
 const ha=(ang)=>{const c=(Math.sin(-ang*Math.PI/180)-Math.sin(lat*Math.PI/180)*Math.sin(decl*Math.PI/180))/(Math.cos(lat*Math.PI/180)*Math.cos(decl*Math.PI/180));
  return Math.acos(Math.max(-1,Math.min(1,c)))*180/Math.PI/15};
 const asrAlt=Math.atan(1/(2+Math.tan(Math.abs(lat-decl)*Math.PI/180)))*180/Math.PI;
 const haAsr=(()=>{const c=(Math.sin(asrAlt*Math.PI/180)-Math.sin(lat*Math.PI/180)*Math.sin(decl*Math.PI/180))/(Math.cos(lat*Math.PI/180)*Math.cos(decl*Math.PI/180));
  return Math.acos(Math.max(-1,Math.min(1,c)))*180/Math.PI/15})();
 const fmt=h=>{h=((h%24)+24)%24;let hh=Math.floor(h),mm=Math.round((h-hh)*60);if(mm===60){hh=(hh+1)%24;mm=0}
  const ap=hh>=12?"বিকাল/রাত":"সকাল";let h12=hh%12||12;return h12+":"+String(mm).padStart(2,"0")+" "+ap};
 return "🌅 ফজর "+fmt(noon-ha(18))+" • ☀️ যোহর "+fmt(noon+0.05)+" • 🌤️ আসর "+fmt(noon+haAsr)+" • 🌇 মাগরিব "+fmt(noon+ha(0.833))+" • 🌙 এশা "+fmt(noon+ha(17))+" (আনুমানিক)"}
function banglaDate(dt){const starts=[[1,15,"মাঘ","শীত"],[2,14,"ফাল্গুন","বসন্ত"],[3,15,"চৈত্র","বসন্ত"],[4,14,"বৈশাখ","গ্রীষ্ম"],[5,15,"জ্যৈষ্ঠ","গ্রীষ্ম"],[6,15,"আষাঢ়","বর্ষা"],[7,16,"শ্রাবণ","বর্ষা"],[8,16,"ভাদ্র","শরৎ"],[9,16,"আশ্বিন","শরৎ"],[10,17,"কার্তিক","হেমন্ত"],[11,16,"অগ্রহায়ণ","হেমন্ত"],[12,16,"পৌষ","শীত"]];
 let cur=null,curYear=dt.getFullYear();
 for(const s of starts){const st=new Date(dt.getFullYear(),s[0]-1,s[1]);if(dt>=st)cur=s}
 if(!cur){cur=starts[starts.length-1];curYear=dt.getFullYear()-1}
 const start=new Date(curYear,cur[0]-1,cur[1]);const day=Math.floor((dt-start)/86400000)+1;
 return "📅 "+day+" "+cur[2]+" "+(dt>=new Date(dt.getFullYear(),3,14)?dt.getFullYear()-593:dt.getFullYear()-594)+" বঙ্গাব্দ • ঋতু: "+cur[3]}
function dailyRun(name){try{
 if(name==="QR Generator"){const t=dv("d1")||"CYBER TOOL X";const url="https://api.qrserver.com/v1/create-qr-code/?size=320x320&data="+encodeURIComponent(t);
  $("qrBox").innerHTML='<img alt="QR" style="width:220px;height:220px;background:#fff;padding:8px;border-radius:14px" src="'+url+'" onerror="this.outerHTML=\'<p class=note>ইন্টারনেট নেই — QR তৈরি হয়নি।</p>\'"><br><a class="btn" href="'+url+'" download="qr.png" target="_blank">⬇️ QR ডাউনলোড</a>';
  out("🔳 QR তৈরি: "+t);return}
 if(name==="Currency Converter"){const amt=dn("d1"),rate=dn("d2");out("💱 "+amt+" × "+rate+" = "+(amt*rate).toLocaleString("bn-BD")+" টাকা (আনুমানিক রেট)",amt*rate);return}
 if(name==="World Clock"){const z=[["ঢাকা","Asia/Dhaka"],["কলকাতা","Asia/Kolkata"],["দুবাই","Asia/Dubai"],["লন্ডন","Europe/London"],["নিউইয়র্ক","America/New_York"],["টোকিও","Asia/Tokyo"]];
  out("🌍 "+z.map(x=>x[0]+" "+new Date().toLocaleTimeString("bn-BD",{timeZone:x[1],hour:"2-digit",minute:"2-digit"})).join(" • "));return}
 if(name==="Prayer Time"){out(prayerTimes(dn("d1")||23.81,dn("d2")||90.41,dn("d3")||6));return}
 if(name==="Bangla Date"){const v=dv("d1");out(banglaDate(v?new Date(v+"T12:00:00"):new Date()));return}
 if(name==="Age Calculator"){const b=new Date(dv("d1"));const n=new Date();let y=n.getFullYear()-b.getFullYear(),m=n.getMonth()-b.getMonth(),d=n.getDate()-b.getDate();
  if(d<0){m--;d+=new Date(n.getFullYear(),n.getMonth(),0).getDate()}if(m<0){y--;m+=12}
  out("🎂 বয়স: "+y+" বছর "+m+" মাস "+d+" দিন • মোট "+Math.floor((n-b)/86400000)+" দিন",y);return}
 if(name==="Date Difference"){const a=new Date(dv("d1")||Date.now()),b=new Date(dv("d2")||Date.now());
  const days=Math.round(Math.abs(b-a)/86400000);out("🗓️ ব্যবধান: "+days+" দিন = "+(days/7).toFixed(1)+" সপ্তাহ ≈ "+(days/30.44).toFixed(1)+" মাস",days);return}
 if(name==="BMI Calculator"){const w=dn("d1"),h=dn("d2")/100;const bmi=h?w/(h*h):0;
  out("⚖️ BMI "+bmi.toFixed(1)+" — "+(bmi<18.5?"কম ওজন":bmi<25?"স্বাভাবিক ✅":bmi<30?"বেশি ওজন":"স্থূলতা, ডাক্তারের পরামর্শ নাও"),bmi);return}
 if(name==="Expense Tracker"){const a=lsGet("ctx_expense",[]);const nm=dv("d1"),amt=dn("d2");
  if(nm&&amt&&!window.__expShown){a.push({nm,amt,d:new Date().toLocaleDateString("bn-BD")});lsSet("ctx_expense",a)}
  window.__expShown=false;const tot=a.reduce((s,x)=>s+x.amt,0);
  $("dList").innerHTML=a.slice(-10).reverse().map((x,i)=>`<div class="histRow">${esc(x.d)} • ${esc(x.nm)} — ${x.amt}৳ <button class="btn" onclick="ctxDel('expense',${a.length-1-i})">✕</button></div>`).join("");
  out("🧾 মোট খরচ: "+tot.toLocaleString("bn-BD")+" টাকা ("+a.length+"টি এন্ট্রি)",tot);return}
 if(name==="Checklist"){const a=lsGet("ctx_check",[]);const nm=dv("d1");
  if(nm&&!window.__chkShown){a.push({nm,done:false});lsSet("ctx_check",a)}window.__chkShown=false;
  $("dList").innerHTML=a.map((x,i)=>`<div class="histRow"><label><input type="checkbox" ${x.done?"checked":""} onchange="ctxToggle(${i})"> <span style="${x.done?"text-decoration:line-through":""}">${esc(x.nm)}</span></label> <button class="btn" onclick="ctxDel('check',${i})">✕</button></div>`).join("");
  out("✅ "+a.filter(x=>x.done).length+"/"+a.length+" কাজ শেষ",a.filter(x=>x.done).length);return}
 if(name==="Password Generator"){const len=Math.max(6,Math.min(64,dn("d1")||16));
  let chars="abcdefghjkmnpqrstuvwxyzABCDEFGHJKMNPQRSTUVWXYZ23456789";if($("d2")&&$("d2").checked)chars+="!@#$%^&*";
  const arr=new Uint32Array(len);crypto.getRandomValues(arr);
  const pw=[...arr].map(x=>chars[x%chars.length]).join("");
  const bits=Math.round(len*Math.log2(chars.length));
  out("🔐 "+pw+" • শক্তি ~"+bits+" bit ("+(bits>90?"খুব শক্তিশালী":bits>60?"শক্তিশালী":"আরো লম্বা করো")+")",bits);return}
 if(name==="Text Counter"){const t=dv("d1");const words=t.trim()?t.trim().split(/\s+/).length:0;
  out("🔤 শব্দ "+words+" • অক্ষর "+t.length+" • লাইন "+t.split("\n").length+" • পড়তে ~"+Math.max(1,Math.round(words/180*60))+" সেকেন্ড",words);return}
 if(name==="Case Converter"){const t=dv("d1");
  out("Aa UPPER: "+t.toUpperCase()+" | lower: "+t.toLowerCase()+" | Title: "+t.toLowerCase().replace(/\b\w/g,c=>c.toUpperCase()));return}
 if(name==="Image Compressor"||name==="Image Resizer"){const f=$("d1").files&&$("d1").files[0];
  if(!f){out("আগে ছবি বাছো, তারপর ▶ চাপো");return}
  const img=new Image();img.onload=()=>{const c=document.createElement("canvas");
   const w=name==="Image Resizer"?Math.max(50,dn("d2")||800):Math.min(img.width,1600);
   c.width=w;c.height=Math.round(img.height*w/img.width);c.getContext("2d").drawImage(img,0,0,c.width,c.height);
   const q=name==="Image Compressor"?Math.max(.1,Math.min(.95,(dn("d2")||60)/100)):.9;
   const url=c.toDataURL("image/jpeg",q);const kb=Math.round(url.length*3/4/1024);
   $("dPrev").innerHTML='<img style="max-width:100%;border-radius:14px" src="'+url+'"><br><a class="btn" href="'+url+'" download="cyber-tool-x-image.jpg">⬇️ ডাউনলোড ('+kb+' KB)</a>';
   out("🖼️ তৈরি: "+c.width+"×"+c.height+"px, ~"+kb+" KB (আসল "+Math.round(f.size/1024)+" KB)",kb)};
  img.src=URL.createObjectURL(f);return}
 if(name==="Color Palette"){const hex=dv("d1")||"#00b4d8";const n=parseInt(hex.slice(1),16);
  let r=n>>16&255,g=n>>8&255,b=n&255;const cols=[];
  for(let i=0;i<6;i++){const f=.45+i*.22;const c=v=>Math.max(0,Math.min(255,Math.round(v*f)));
   cols.push("#"+[c(r),c(g),c(b)].map(v=>v.toString(16).padStart(2,"0")).join("").toUpperCase())}
  $("dPrev").innerHTML=cols.map(c=>'<div style="flex:1;min-width:70px;height:64px;border-radius:12px;background:'+c+';color:#fff;text-shadow:0 1px 3px #000;display:flex;align-items:end;justify-content:center;font-size:12px;padding:4px">'+c+'</div>').join("");
  out("🎨 প্যালেট: "+cols.join(" "));return}
 if(name==="Percentage Calculator"){const a=dn("d1"),p=dn("d2");
  out("％ "+a+"-এর "+p+"% = "+(a*p/100).toFixed(2)+" • ছাড়ের পর দাম "+(a-a*p/100).toFixed(2)+" • বাড়লে "+(a+a*p/100).toFixed(2),a*p/100);return}
 if(name==="EMI Calculator"){const P=dn("d1"),r=dn("d2")/1200,n=Math.max(1,dn("d3"));
  const emi=r?P*r*Math.pow(1+r,n)/(Math.pow(1+r,n)-1):P/n;
  out("🏦 মাসিক কিস্তি "+Math.round(emi).toLocaleString("bn-BD")+" টাকা • মোট দিতে হবে "+Math.round(emi*n).toLocaleString("bn-BD")+" • সুদ "+Math.round(emi*n-P).toLocaleString("bn-BD"),emi);return}
 if(name==="Tip & Bill Split"){const bill=dn("d1"),tip=dn("d2"),people=Math.max(1,dn("d3"));
  const tot=bill*(1+tip/100);out("🍽️ মোট "+tot.toFixed(0)+" টাকা • জনপ্রতি "+(tot/people).toFixed(0)+" টাকা ("+people+" জন)",tot/people);return}
 if(name==="Unit Price Compare"){const a=dn("d2")?dn("d1")/dn("d2"):0,b=dn("d4")?dn("d3")/dn("d4"):0;
  out("🛒 A প্রতি একক "+a.toFixed(3)+"৳ • B প্রতি একক "+b.toFixed(3)+"৳ — "+(a<b?"A সস্তা ✅":b<a?"B সস্তা ✅":"দুইটাই সমান"),Math.min(a,b));return}
 if(name==="Countdown Days"){const v=dv("d1");if(!v){out("তারিখ বাছো");return}
  const days=Math.ceil((new Date(v+"T00:00:00")-new Date())/86400000);
  out("⏳ "+(dv("d2")||"বিশেষ দিন")+": "+(days>0?days+" দিন বাকি":days===0?"আজই! 🎉":Math.abs(days)+" দিন আগে ছিল"),days);return}
 if(name==="Habit Tracker"){const nm=dv("d1")||"অভ্যাস";const k="ctx_habit_"+nm;const a=lsGet(k,[]);
  const today=new Date().toDateString();if(!a.includes(today)&&!window.__habShown){a.push(today);lsSet(k,a)}window.__habShown=false;
  let streak=0;const s=new Set(a);for(let i=0;;i++){const d=new Date(Date.now()-i*86400000).toDateString();if(s.has(d))streak++;else break}
  $("dList").innerHTML='<p class="note">▶ চাপলে আজকের দিন টিক হবে।</p>';
  out("🌱 "+nm+": টানা "+streak+" দিন • মোট "+a.length+" দিন",streak);return}
 if(name==="Water Tracker"){window.ctxWater(1);return}
 if(name==="Random Picker"){const items=dv("d1").split(/[,\n]/).map(x=>x.trim()).filter(Boolean);
  if(!items.length){out("নাম লেখো");return}
  const pick=items[Math.floor(Math.random()*items.length)];
  out("🎯 বাছাই হলো: "+pick+" ("+items.length+"টির মধ্যে)");return}
 if(name==="Typing Speed"){const target=$("typeText").textContent.trim();const typed=dv("d1").trim();
  if(!typeT0){out("টাইপ শুরু করো, শেষ হলে ▶ চাপো");return}
  const sec=(performance.now()-typeT0)/1000;const words=typed?typed.split(/\s+/).length:0;
  const ok=target.split(" ").filter((w,i)=>typed.split(/\s+/)[i]===w).length;
  out("⌨️ গতি "+Math.round(words/(sec/60))+" WPM • ঠিক শব্দ "+ok+"/"+target.split(" ").length+" • সময় "+sec.toFixed(1)+"s",Math.round(words/(sec/60)));typeT0=0;return}
 if(name==="Reaction Test"){out("উপরে বড় বাটনটা ব্যবহার করো ⚡");return}
 if(name==="Pomodoro Focus"){let left=(dn("d1")||25)*60;const brk=(dn("d2")||5)*60;let phase="🍅 মনোযোগ";
  clearInterval(dailyTimer);out(phase+": "+Math.floor(left/60)+":"+String(left%60).padStart(2,"0"),left);
  dailyTimer=setInterval(()=>{if(!dailyOn){clearInterval(dailyTimer);return}left--;
   if(left<0){phase=phase.includes("মনোযোগ")?"☕ বিরতি":"🍅 মনোযোগ";left=phase.includes("বিরতি")?brk:(dn("d1")||25)*60;
    try{beep(880,.3)}catch(e){}try{navigator.vibrate&&navigator.vibrate(300)}catch(e){}}
   out(phase+": "+Math.floor(left/60)+":"+String(left%60).padStart(2,"0"),left)},1000);return}
 if(name==="Sleep Calculator"){const v=dv("d1")||"23:00";const[h,m]=v.split(":").map(Number);
  const base=new Date();base.setHours(h,m,0,0);
  const wakes=[4,5,6].map(c=>{const t=new Date(base.getTime()+(15+c*90)*60000);
   return c+" চক্র ("+(c*1.5)+"ঘণ্টা) → "+t.toLocaleTimeString("bn-BD",{hour:"2-digit",minute:"2-digit"})});
  out("😴 "+v+"-এ ঘুমালে ওঠার ভালো সময়: "+wakes.join(" • "));return}
 if(name==="Fuel Cost"){const d=dn("d1"),mil=dn("d2")||1,price=dn("d3");const litre=d/mil;
  out("⛽ লাগবে "+litre.toFixed(2)+" লিটার • খরচ "+Math.round(litre*price).toLocaleString("bn-BD")+" টাকা",litre*price);return}
 if(name==="Storage Info"){if(navigator.storage&&navigator.storage.estimate){
   navigator.storage.estimate().then(e=>{const used=(e.usage/1048576).toFixed(1),quota=(e.quota/1048576).toFixed(0);
    out("💾 ব্যবহৃত "+used+" MB / মোট অনুমতি ~"+quota+" MB",parseFloat(used))});
   out("💾 হিসাব চলছে…")}else out("এই ডিভাইসে স্টোরেজ তথ্য পাওয়া যায়নি");return}
}catch(e){out("সমস্যা: "+e.message)}}
function openDaily(t){stopAll();curTool=t;dailyOn=true;powerOn=false;
 home.classList.remove("on");settings.classList.remove("on");tool.classList.add("on");
 tname.innerHTML='<div class="toolHead">'+iconHTML(t)+'<div>'+esc(t.name)+'<div class=sub>দৈনন্দিন • CYBER TOOL X</div></div></div>';
 const g=guideFor(t);
 tbody.innerHTML='<div class="powerRow"><div><b id="dailyState">চালু আছে ✅</b><div class=sub>একটা টুল = একটা অ্যাপ</div></div>'
  +'<button class="btn powerBtn on" id="dailyPower" onclick="ctxDailyPower()"><span>ON</span></button></div>'
  +monitorHTML(t.name,t.cat)+(DAILY_UI[t.name]?DAILY_UI[t.name]():"")
  +'<div class="row"><button class="btn" style="flex:1;padding:16px;font-size:18px" onclick="ctxDailyRun()">▶ চালাও / হিসাব করো</button></div>'
  +'<div class="big" id="out">—</div>'
  +'<div class="guideCard"><h3>📖 গাইড — '+esc(t.name)+'</h3><ul><li><b>কী কাজ:</b> '+esc(g.what)+'</li>'
  +'<li><b>মানে:</b> '+esc(g.mean)+'</li></ul><div class="meaning" id="inlineMeaning">'+esc(g.mean)+'</div>'
  +'<div class="row"><button class="btn" onclick="openResult()">📊 রেজাল্ট স্ক্রিন</button>'
  +'<button class="btn" onclick="toggleFav(\''+t.name.replace(/'/g,"\\'")+'\')">⭐ পছন্দ</button>'
  +'<button class="btn" onclick="back()">← ব্যাক</button></div></div>'+superPanel(t);
 startViz(t.name,t.cat);drawMon();startSuper();window.scrollTo(0,0);
 window.__expShown=window.__chkShown=window.__habShown=true;
 if(t.name==="Typing Speed"){const ta=$("d1");if(ta)ta.addEventListener("input",()=>{if(!typeT0&&ta.value)typeT0=performance.now()})}
 if(t.name==="Currency Converter"){const sel=$("d0");if(sel)sel.addEventListener("change",()=>{$("d2").value=sel.value;dailyRun(t.name)})}
 if(t.name==="World Clock"){dailyRun(t.name);dailyTimer=setInterval(()=>{if(dailyOn)dailyRun(t.name)},1000)}
 else if(!/Expense|Checklist|Habit|Water|Reaction|Typing|Image/.test(t.name))dailyRun(t.name);
 else if(t.name==="Water Tracker"){const k="ctx_water_"+new Date().toDateString();out("💧 আজ "+lsGet(k,0)+" গ্লাস পানি — ▶ চাপলে +১ গ্লাস",lsGet(k,0))}
 else dailyRun(t.name);
 try{history.pushState({ctx:"tool",name:t.name},"")}catch(e){}}
window.ctxDailyRun=()=>{if(!dailyOn){out("বন্ধ আছে — আগে ON চাপো");return}
 window.__expShown=window.__chkShown=window.__habShown=false;dailyRun(curTool.name)};
window.ctxDailyPower=()=>{dailyOn=!dailyOn;const b=$("dailyPower"),s=$("dailyState");
 if(b){b.classList.toggle("on",dailyOn);b.querySelector("span").textContent=dailyOn?"ON":"OFF"}
 if(s)s.textContent=dailyOn?"চালু আছে ✅":"বন্ধ ⏹️";
 if(!dailyOn){clearInterval(dailyTimer);clearTimeout(reactTO);out("বন্ধ ⏹️")}else if(curTool&&curTool.name==="World Clock"){
  dailyRun(curTool.name);dailyTimer=setInterval(()=>{if(dailyOn)dailyRun(curTool.name)},1000)}};
/* ---------- open/render/nav overrides ---------- */
const _open20=openTool;
openTool=function(name){const t=TOOLS.find(x=>x.name===name);if(!t)return;
 if(t.cat==="দৈনন্দিন"){openDaily(t);return}
 _open20(name);
 if(!$("superHist")){tbody.insertAdjacentHTML("beforeend",superPanel(t));startSuper()}};
const _render20=render;
render=function(){const q=($("q").value||"").toLowerCase();
 const list=TOOLS.filter(t=>(cat==="সব"||t.cat===cat)&&(t.name.toLowerCase().includes(q)||t.cat.includes(q)));
 grid.innerHTML=list.map(t=>'<div class="card" onclick="openTool(\''+t.name.replace(/'/g,"\\'")+'\')">'+iconHTML(t)+'<b>'+esc(t.name)+'</b><small>'+esc(t.cat)+'</small></div>').join("")
  ||'<p class="note">কিছু পাওয়া যায়নি — অন্য নাম লেখো।</p>';
 let rec=[],favs=[];try{rec=JSON.parse(localStorage.getItem("ctx_recent")||"[]");favs=JSON.parse(localStorage.getItem("ctx_favs")||"[]")}catch(e){}
 const names=[...new Set([...favs,...rec])].filter(n=>TOOLS.some(t=>t.name===n)).slice(0,6);
 let row=$("recentRow");
 if(cat==="সব"&&!q){if(!row){row=document.createElement("div");row.id="recentRow";row.className="guideCard";grid.before(row)}
  const daily=["QR Generator","Currency Converter","Prayer Time","Expense Tracker","Checklist","Password Generator","BMI Calculator","World Clock"];
  row.innerHTML="<h3>🏠 দৈনন্দিন জনপ্রিয়</h3><div class=row>"+daily.map(n=>'<button class="btn" onclick="openTool(\''+n+'\')">'+n+'</button>').join("")+"</div>"
   +(names.length?"<h3>⭐ পছন্দ ও সাম্প্রতিক</h3><div class=row>"+names.map(n=>'<button class="btn" onclick="openTool(\''+n.replace(/'/g,"\\'")+'\')">'+esc(n)+"</button>").join("")+"</div>":"");
 }else if(row)row.remove()};
/* nav + hero + counts */
(function(){const cats20=["সব","দৈনন্দিন","সেন্সর","সিগন্যাল","আওয়াজ","মাপজোক","ক্যামেরা","হিসাব","অন্যান্য","অ্যাডভান্সড","Settings"];
 const navIco={"সব":"✦","দৈনন্দিন":"🏠","সেন্সর":"◎","সিগন্যাল":"📶","আওয়াজ":"🎧","মাপজোক":"📏","ক্যামেরা":"📷","হিসাব":"🧮","অন্যান্য":"🧩","অ্যাডভান্সড":"🚀","Settings":"⚙️"};
 tabs.innerHTML=cats20.map(c=>'<button data-cat="'+c+'" onclick="setCat(\''+c+'\')"><span class="navIco">'+navIco[c]+"</span>"+c+"</button>").join("");
 const hero=document.querySelector(".hero");if(hero)hero.innerHTML="<div><b>এক অ্যাপে "+TOOLS.length+" টুল</b><br><small>দৈনন্দিন • Sensor • Signal • Audio • Camera • SDR — প্রতিটা টুল একটা অ্যাপ</small></div>";
 const cs=$("catStrip");if(cs&&!cs.querySelector("[data-daily]")){
  const d=document.createElement("div");d.className="catCard";d.dataset.daily="1";d.textContent="🏠 দৈনন্দিন";
  d.onclick=()=>setCat("দৈনন্দিন");cs.prepend(d)}
 document.title="CYBER TOOL X v2.0.0 — "+TOOLS.length+" Tools";
 render()})();
/* audit hook: ?audit20=1 opens every tool, toggles, reports */
if(new URLSearchParams(location.search).get("audit20")==="1"){
 window.addEventListener("load",()=>setTimeout(async()=>{auditMode=true;let pass=0;const fails=[];
  const icons=new Set(window.__ctxIcons());
  for(const t of TOOLS){try{openTool(t.name);
    const guideOk=!!document.querySelector(".guideCard")&&!!$("superHist");
    if(t.cat==="দৈনন্দিন"){window.ctxDailyPower();const offOk=!dailyOn;window.ctxDailyPower();
     if(guideOk&&offOk&&dailyOn)pass++;else fails.push(t.name+"(daily)")}
    else{togglePower(true);const onOk=powerOn;togglePower(false);
     if(guideOk&&onOk&&!powerOn)pass++;else fails.push(t.name)}}
   catch(e){fails.push(t.name+":"+e.message)}}
  auditMode=false;const msg="AUDIT20 pass="+pass+"/"+TOOLS.length+" icons="+icons.size+"/"+TOOLS.length+" fails="+(fails.join(",")||"none");
  document.body.dataset.audit20=msg;const pre=document.createElement("pre");pre.id="audit20out";pre.textContent=msg;document.body.appendChild(pre)},300))}
if(new URLSearchParams(location.search).get("icons")==="1"){
 window.addEventListener("load",()=>setTimeout(()=>{document.body.innerHTML='<div style="background:#050B16;color:#fff;padding:14px;font-family:sans-serif"><h2>CYBER TOOL X v2.0.0 — '+TOOLS.length+' unique icons</h2><div style="display:grid;grid-template-columns:repeat(5,1fr);gap:10px">'
  +TOOLS.map(t=>'<div style="text-align:center;font-size:10px">'+iconSVG(t,54)+"<br>"+esc(t.name)+"</div>").join("")+"</div></div>"},200))}
const _qt20=new URLSearchParams(location.search).get("tool");if(_qt20&&TOOLS.some(t=>t.name===_qt20))setTimeout(()=>openTool(_qt20),50);
})();
