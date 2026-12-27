/* CYBER TOOL X v2.1.0 — phone-runnable hard cyber tools (14: 3 upgraded + 11 new), WiFi/Bluetooth lists, Voice Recorder Pro, Ghost Scanner, hacker monitor FX. Total 142 tools. */
(function(){
"use strict";
const CYBER=[
["Advanced Port Scanner","🔌","নিজের/অনুমোদিত হোস্টের TCP পোর্ট স্ক্যান, সার্ভিস ও ব্যানার","খোলা পোর্ট মানেই সার্ভিস চলছে — অচেনা খোলা পোর্ট থাকলে যাচাই করো। শুধু নিজের/অনুমোদিত নেটওয়ার্কে ব্যবহার করো।"],
["LAN Scanner","🏠","নিজের WiFi-তে কোন ডিভাইস আছে খোঁজো","অচেনা ডিভাইস দেখলে রাউটারের পাসওয়ার্ড বদলাও। Android-এ MAC সবসময় পাওয়া যায় না।"],
["DNS Recon","🗂️","ডোমেইনের A/AAAA/MX/TXT/NS/CNAME + SPF/DMARC যাচাই","SPF/DMARC না থাকলে তোমার ডোমেইন থেকে ভুয়া ইমেইল পাঠানো সহজ হয়।"],
["SSL/TLS Checker","🔒","সার্টিফিকেটের মেয়াদ, ইস্যুয়ার ও প্রোটোকল যাচাই","মেয়াদ শেষের কাছাকাছি হলে সাইটে সতর্কতা আসবে — আগেই রিনিউ করো।"],
["HTTP Security Headers","🛡️","ওয়েবসাইটের সিকিউরিটি হেডার স্কোর","HSTS/CSP থাকলে অনেক আক্রমণ ঠেকে। স্কোর কম মানে হেডার যোগ করা দরকার।"],
["Subdomain Finder","🌿","নিজের ডোমেইনের সাবডোমেইন খোঁজো (crt.sh)","ভুলে যাওয়া পুরনো সাবডোমেইন ঝুঁকি হতে পারে — বন্ধ/আপডেট করো।"],
["URL / Phishing Checker","🎣","সন্দেহজনক লিংক বিশ্লেষণ ও রিডাইরেক্ট চেইন","স্কোর বেশি = সন্দেহ বেশি, কিন্তু গ্যারান্টি নয়। পাসওয়ার্ড দেওয়ার আগে ডোমেইন মেলাও।"],
["APK Analyzer","📦","APK-র পারমিশন, ঝুঁকি ও সার্টিফিকেট যাচাই","অপ্রয়োজনীয় বিপজ্জনক পারমিশন থাকলে ইনস্টল কোরো না।"],
["File Hash + VirusTotal","🧬","ফাইলের SHA-256/MD5/SHA-1 + নিজের key দিয়ে VirusTotal যাচাই","হ্যাশ বদলালে ফাইল বদলেছে। VirusTotal-এ অনেক ইঞ্জিন ধরলে ফাইলটা ঝুঁকিপূর্ণ।"],
["Password Breach Checker","🔑","পাসওয়ার্ড ফাঁস হয়েছে কিনা (k-anonymity, পাসওয়ার্ড বাইরে যায় না)","ফাঁসের তালিকায় থাকলে এখনই বদলাও ও সব জায়গায় আলাদা পাসওয়ার্ড দাও।"],
["JWT / Base64 / Hex / Regex Lab","🧪","JWT ডিকোড, Base64/Hex রূপান্তর, Regex টেস্ট","JWT ডিকোড মানেই বিশ্বাসযোগ্য নয় — সিগনেচার সার্ভারেই যাচাই হয়।"],
["WiFi / Bluetooth / NFC / USB Inspector","📡","WiFi লিস্ট, Bluetooth লিস্ট, NFC ও USB ডিভাইস","সিগন্যাল 0 dBm-এর যত কাছে, তত শক্তিশালী। অচেনা ডিভাইসে সতর্ক থাকো।"],
["Log Analyzer","📜","লগ ফাইলে সন্দেহজনক IP, এরর ও লগইন ব্যর্থতা খোঁজো","একই IP থেকে বারবার ব্যর্থ লগইন = আক্রমণের চেষ্টা হতে পারে।"],
["WHOIS / IP Intelligence","🌐","ডোমেইন/IP-র মালিকানা ও নেটওয়ার্ক তথ্য (RDAP)","নতুন রেজিস্টার করা ডোমেইন থেকে আসা অফার/লিংকে সতর্ক থাকো।"]];
const RENAMED={"Port Scanner":"Advanced Port Scanner","DNS Lookup":"DNS Recon","IP Info":"WHOIS / IP Intelligence"};
TOOLS.forEach(t=>{if(RENAMED[t.name]){GUIDE_EXTRA[RENAMED[t.name]]=GUIDE_EXTRA[t.name];t.name=RENAMED[t.name];t.cat="সাইবার"}});
CYBER.forEach(c=>{GUIDE_EXTRA[c[0]]=[c[2],c[3]];
 if(!TOOLS.some(t=>t.name===c[0]))TOOLS.push({cat:"সাইবার",icon:c[1],name:c[0]});
 else{const t=TOOLS.find(t=>t.name===c[0]);t.cat="সাইবার";t.icon=c[1]}});
if(!TOOLS.some(t=>t.name==="Ghost Scanner"))TOOLS.push({cat:"অ্যাডভান্সড",icon:"👻",name:"Ghost Scanner"});
GUIDE_EXTRA["Ghost Scanner"]=["EMF/চুম্বক, শব্দ, নড়াচড়া ও আলোর সেন্সর দিয়ে চারপাশের অস্বাভাবিক পরিবর্তন মাপো (বিনোদন)","⚠️ এটি আসল ভূত ধরার যন্ত্র নয় — সেন্সরের অস্বাভাবিক মান মানেই ধাতু/বৈদ্যুতিক যন্ত্র/শব্দ/নড়াচড়া হতে পারে। মজার জন্য ব্যবহার করো।"];
GUIDE_EXTRA["Voice Recorder"]=["মাইকে আওয়াজ রেকর্ড করো, পজ/রিজিউম, লিস্টে সেভ, প্লে ও শেয়ার","রেকর্ড চললে লাল ● চিহ্ন দেখা যাবে — লুকানো রেকর্ডিং নয়। অন্যের কথা রেকর্ডের আগে অনুমতি নাও।"];
/* ---------- unique designed icons for new/upgraded tools ---------- */
const CM={
"Advanced Port Scanner":'<circle cx="22" cy="22" r="15"/><path d="M22 7v6M22 31v6M7 22h6M31 22h6"/><circle cx="22" cy="22" r="4" fill="currentColor"/><path d="M22 22L32 12"/>',
"LAN Scanner":'<path d="M8 20L22 8l14 12M12 18v18h20V18"/><circle cx="22" cy="27" r="3" fill="currentColor"/><path d="M16 23a9 9 0 0 1 12 0M13 19a14 14 0 0 1 18 0"/>',
"DNS Recon":'<rect x="8" y="6" width="28" height="32" rx="3"/><path d="M14 14h16M14 21h16M14 28h9"/><circle cx="31" cy="31" r="6"/><path d="M35 35l5 5"/>',
"SSL/TLS Checker":'<rect x="11" y="19" width="22" height="18" rx="3"/><path d="M16 19v-5a6 6 0 0 1 12 0v5"/><path d="M17 28l4 4 7-8"/>',
"HTTP Security Headers":'<path d="M22 5l14 5v11c0 10-6 16-14 19C14 37 8 31 8 21V10z"/><path d="M15 22h14M15 28h9"/>',
"Subdomain Finder":'<circle cx="22" cy="10" r="5"/><circle cx="10" cy="34" r="5"/><circle cx="34" cy="34" r="5"/><path d="M22 15v7M22 22L12 30M22 22l10 8"/>',
"URL / Phishing Checker":'<path d="M28 6v16a8 8 0 1 1-8-8"/><path d="M28 6l-6 6M28 6l6 4"/><circle cx="20" cy="30" r="2" fill="currentColor"/>',
"APK Analyzer":'<path d="M12 14h20l4 8v16H8V22z"/><path d="M12 14l4-6h12l4 6M17 27l4 4 7-8"/>',
"File Hash + VirusTotal":'<path d="M17 6l-4 32M31 6l-4 32M8 16h30M6 29h30"/>',
"Password Breach Checker":'<circle cx="16" cy="28" r="9"/><path d="M22 21L38 5M32 11l5 5M27 16l4 4"/><path d="M12 28h8"/>',
"JWT / Base64 / Hex / Regex Lab":'<path d="M15 10L7 22l8 12M29 10l8 12-8 12M25 7l-6 30"/>',
"WiFi / Bluetooth / NFC / USB Inspector":'<path d="M6 17a23 23 0 0 1 20-7M11 24a15 15 0 0 1 12-4"/><circle cx="14" cy="31" r="3" fill="currentColor"/><path d="M32 12l8 8-8 8V12zM32 20l8-8M32 20l8 8"/>',
"Log Analyzer":'<path d="M11 6h22v32H11z"/><path d="M16 15l5 5-5 5M24 27h7"/>',
"WHOIS / IP Intelligence":'<circle cx="20" cy="20" r="14"/><path d="M6 20h28M20 6c5 5 5 23 0 28M20 6c-5 5-5 23 0 28"/><path d="M30 30l9 9"/>',
"Ghost Scanner":'<path d="M13 38V20a9 9 0 0 1 18 0v18l-4-4-5 4-5-4z"/><circle cx="18" cy="21" r="2" fill="currentColor"/><circle cx="27" cy="21" r="2" fill="currentColor"/><path d="M18 29a5 5 0 0 0 8 0"/>',
"Voice Recorder":'<rect x="18" y="6" width="9" height="20" rx="4"/><path d="M12 20a10 10 0 0 0 20 0M22 32v6M15 38h14"/><circle cx="33" cy="11" r="4" fill="#ff5252" stroke="none"/>'};
function cyberIcon(t,size){const i=TOOLS.indexOf(t);const col=t.name==="Ghost Scanner"?"#B388FF":"#FF5252";
 return `<svg class="svgIco" width="${size||52}" height="${size||52}" viewBox="0 0 44 44" role="img" aria-label="${esc(t.name)}" style="color:#ffd7d7;filter:drop-shadow(0 0 7px ${col}aa)"><rect x="2" y="2" width="40" height="40" rx="12" fill="${col}22" stroke="${col}" stroke-width="1.6"/><g fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" transform="translate(4.4,3.4) scale(.8)">${CM[t.name]||""}</g><circle cx="${9+(i%4)*4}" cy="40" r="1.4" fill="${col}"/></svg>`}
const _iconHTML21=iconHTML;
iconHTML=function(t){return CM[t.name]?`<div class="toolIcon svgWrap" aria-hidden="true">${cyberIcon(t,52)}</div>`:_iconHTML21(t)};
const _icons21=window.__ctxIcons;
window.__ctxIcons=()=>{const a=_icons21?_icons21():TOOLS.map(()=> "");return TOOLS.map((t,i)=>CM[t.name]?cyberIcon(t,46):a[i])};
/* ---------- native callback registry ---------- */
let cbSeq=0;const cbMap={};
window.__ctxNative=(id,json)=>{const f=cbMap[id];delete cbMap[id];if(f){try{f(JSON.parse(json))}catch(e){f({ok:false,error:"native উত্তর পড়া যায়নি"})}}};
function nativeCall(method,args){return new Promise((resolve,reject)=>{
 if(!window.AndroidTools||!window.AndroidTools[method]){reject(new Error("এই ফিচার অ্যাপের ভিতরে চলবে (ব্রাউজারে নয়)"));return}
 const id="cb"+(++cbSeq)+"_"+Date.now();cbMap[id]=resolve;
 try{window.AndroidTools[method](...args,id)}catch(e){delete cbMap[id];reject(e)}
 setTimeout(()=>{if(cbMap[id]){delete cbMap[id];resolve({ok:false,error:"সময় শেষ — আবার চেষ্টা করো"})}},180000)})}
/* ---------- pure logic (tested) ---------- */
const SERVICES={21:"FTP",22:"SSH",23:"Telnet",25:"SMTP",53:"DNS",80:"HTTP",110:"POP3",143:"IMAP",443:"HTTPS",445:"SMB",993:"IMAPS",995:"POP3S",1723:"PPTP",3306:"MySQL",3389:"RDP",5432:"PostgreSQL",5900:"VNC",6379:"Redis",8000:"HTTP-alt",8080:"HTTP-proxy",8443:"HTTPS-alt",27017:"MongoDB",554:"RTSP",139:"NetBIOS",161:"SNMP",389:"LDAP",636:"LDAPS",8888:"HTTP-alt",9000:"HTTP-alt",62078:"iPhone-sync"};
function scoreHeaders(h){const checks=[["strict-transport-security","HSTS",20],["content-security-policy","CSP",25],["x-frame-options","X-Frame-Options",15],["x-content-type-options","X-Content-Type-Options",10],["referrer-policy","Referrer-Policy",10],["permissions-policy","Permissions-Policy",10],["cross-origin-opener-policy","COOP",5],["cross-origin-resource-policy","CORP",5]];
 let score=0;const rows=checks.map(([k,label,pts])=>{const ok=!!h[k];if(ok)score+=pts;return{label,ok,pts,value:h[k]||""}});
 const leak=["server","x-powered-by"].filter(k=>h[k]);return{score,rows,leak}}
function scoreUrl(raw){let u;try{u=new URL(raw.startsWith("http")?raw:"https://"+raw)}catch(e){return{score:100,reasons:["লিংকটাই ঠিকমতো পড়া যাচ্ছে না"],url:null}}
 let score=0;const reasons=[];const host=u.hostname.toLowerCase();
 if(u.protocol!=="https:"){score+=25;reasons.push("HTTPS নয় (http)")}
 if(/^\d+\.\d+\.\d+\.\d+$/.test(host)){score+=25;reasons.push("ডোমেইনের বদলে সরাসরি IP")}
 if(host.includes("xn--")){score+=20;reasons.push("Punycode ডোমেইন (দেখতে অন্য নামের মতো হতে পারে)")}
 if((host.match(/-/g)||[]).length>=3){score+=10;reasons.push("ডোমেইনে অনেক হাইফেন")}
 if(host.split(".").length>=5){score+=10;reasons.push("অনেক সাবডোমেইন স্তর")}
 const brands=["bkash","nagad","rocket","facebook","google","paypal","amazon","bank","apple","microsoft","whatsapp"];
 const brand=brands.find(b=>host.includes(b)&&!host.endsWith(b+".com")&&!host.endsWith(b+".com.bd")&&host!==b+".com");
 if(brand){score+=30;reasons.push("পরিচিত নাম '"+brand+"' আছে কিন্তু আসল ডোমেইন নয়")}
 if(/login|verify|secure|update|free|bonus|prize|otp|password/.test(u.pathname.toLowerCase())){score+=10;reasons.push("লিংকে login/verify/free জাতীয় শব্দ")}
 if(u.username){score+=30;reasons.push("লিংকে @ দিয়ে আসল ঠিকানা লুকানো")}
 if(raw.length>120){score+=5;reasons.push("অস্বাভাবিক লম্বা লিংক")}
 if(/\.(zip|mov|top|xyz|click|loan|work)$/.test(host)){score+=10;reasons.push("সন্দেহজনক ডোমেইন এক্সটেনশন")}
 return{score:Math.min(100,score),reasons,url:u}}
function b64urlDecode(s){s=s.replace(/-/g,"+").replace(/_/g,"/");while(s.length%4)s+="=";
 return decodeURIComponent(atob(s).split("").map(c=>"%"+c.charCodeAt(0).toString(16).padStart(2,"0")).join(""))}
function jwtDecode(token){const parts=token.trim().split(".");if(parts.length!==3)throw new Error("JWT-তে ৩ অংশ থাকতে হয়");
 const header=JSON.parse(b64urlDecode(parts[0])),payload=JSON.parse(b64urlDecode(parts[1]));
 return{header,payload,expired:payload.exp?payload.exp*1000<Date.now():null}}
async function hashBytes(buf,algo){const d=await crypto.subtle.digest(algo,buf);
 return[...new Uint8Array(d)].map(b=>b.toString(16).padStart(2,"0")).join("")}
function md5hex(str){/* small public-domain style MD5 implementation */
 function rl(n,c){return(n<<c)|(n>>>(32-c))}const K=[];for(let i=0;i<64;i++)K[i]=Math.floor(Math.abs(Math.sin(i+1))*4294967296);
 const S=[7,12,17,22,7,12,17,22,7,12,17,22,7,12,17,22,5,9,14,20,5,9,14,20,5,9,14,20,5,9,14,20,4,11,16,23,4,11,16,23,4,11,16,23,4,11,16,23,6,10,15,21,6,10,15,21,6,10,15,21,6,10,15,21];
 const bytes=new TextEncoder().encode(str);const origLen=bytes.length;let len=origLen+1;while(len%64!==56)len++;
 const buf=new Uint8Array(len+8);buf.set(bytes);buf[origLen]=0x80;
 const dv=new DataView(buf.buffer);dv.setUint32(len,origLen*8,true);
 let a0=0x67452301,b0=0xefcdab89,c0=0x98badcfe,d0=0x10325476;
 for(let off=0;off<buf.length;off+=64){const M=[];for(let i=0;i<16;i++)M[i]=dv.getUint32(off+i*4,true);
  let A=a0,B=b0,C=c0,D=d0;
  for(let i=0;i<64;i++){let F,g;if(i<16){F=(B&C)|(~B&D);g=i}else if(i<32){F=(D&B)|(~D&C);g=(5*i+1)%16}
   else if(i<48){F=B^C^D;g=(3*i+5)%16}else{F=C^(B|~D);g=(7*i)%16}
   F=(F+A+K[i]+M[g])>>>0;A=D;D=C;C=B;B=(B+rl(F,S[i]))>>>0}
  a0=(a0+A)>>>0;b0=(b0+B)>>>0;c0=(c0+C)>>>0;d0=(d0+D)>>>0}
 return[a0,b0,c0,d0].map(n=>[0,8,16,24].map(sh=>((n>>sh)&255).toString(16).padStart(2,"0")).join("")).join("")}
function analyzeLog(text){const lines=text.split(/\r?\n/).filter(l=>l.trim());
 const ipCount={},errs=[],authFail={};let warn=0;
 for(const l of lines){const ips=l.match(/\b(?:\d{1,3}\.){3}\d{1,3}\b/g)||[];
  ips.forEach(ip=>ipCount[ip]=(ipCount[ip]||0)+1);
  if(/error|exception|fatal|failed|denied|timeout/i.test(l)&&errs.length<30)errs.push(l.slice(0,200));
  if(/warn/i.test(l))warn++;
  if(/failed password|authentication failure|login failed|invalid user|401|403/i.test(l))ips.forEach(ip=>authFail[ip]=(authFail[ip]||0)+1)}
 const topIps=Object.entries(ipCount).sort((a,b)=>b[1]-a[1]).slice(0,15);
 const topAuth=Object.entries(authFail).sort((a,b)=>b[1]-a[1]).slice(0,10);
 return{total:lines.length,topIps,errs,warn,topAuth}}
function pwStrength(p){let s=0;if(p.length>=8)s+=20;if(p.length>=12)s+=20;if(p.length>=16)s+=10;
 if(/[a-z]/.test(p))s+=10;if(/[A-Z]/.test(p))s+=15;if(/\d/.test(p))s+=10;if(/[^A-Za-z0-9]/.test(p))s+=15;
 return Math.min(100,s)}
window.__ctxCyberTest={scoreHeaders,scoreUrl,jwtDecode,md5hex,analyzeLog,pwStrength,hashBytes};
/* ---------- cyber tool screens ---------- */
let cyberOn=false,cyberGen=0,cyberAbort=null,cyberTimer=null,lastDetail="";
const _stop21=stopAll;
stopAll=function(k){cyberOn=false;cyberGen++;clearInterval(cyberTimer);cyberTimer=null;
 if(cyberAbort){try{cyberAbort.abort()}catch(e){}cyberAbort=null}
 stopRecorder(true);stopGhost();_stop21(k)};
const CF=(id,label,val,type)=>`<label>${label}<input id="${id}" type="${type||"text"}" value="${val==null?"":val}"></label>`;
const CYBER_UI={
"Advanced Port Scanner":()=>CF("c1","হোস্ট / IP (নিজের বা অনুমোদিত)","192.168.0.1")+
 `<label>পোর্ট প্রিসেট<select id="c2"><option value="21,22,23,25,53,80,110,143,443,445,993,995,1723,3306,3389,5432,5900,6379,8000,8080,8443,27017">সাধারণ ২২ পোর্ট</option><option value="80,443,8080,8443">ওয়েব</option><option value="custom">নিজে লিখব</option></select></label>`+
 CF("c3","নিজের পোর্ট তালিকা/রেঞ্জ (যেমন 80,443,8000-8010)","80,443")+CF("c4","টাইমআউট (ms)",900,"number"),
"LAN Scanner":()=>'<p class="note">নিজের WiFi-তে যুক্ত থাকতে হবে। স্ক্যানে ~১০-৩০ সেকেন্ড লাগতে পারে। MAC Android-এ সবসময় পাওয়া যায় না।</p>',
"DNS Recon":()=>CF("c1","ডোমেইন","example.com"),
"SSL/TLS Checker":()=>CF("c1","হোস্ট","example.com")+CF("c2","পোর্ট",443,"number"),
"HTTP Security Headers":()=>CF("c1","ওয়েবসাইট লিংক","https://example.com"),
"Subdomain Finder":()=>CF("c1","নিজের ডোমেইন","example.com"),
"URL / Phishing Checker":()=>CF("c1","সন্দেহজনক লিংক","https://example.com/login"),
"APK Analyzer":()=>'<div class="row"><button class="btn" onclick="ctxPickApk()">📦 APK ফাইল বাছো</button><button class="btn" onclick="ctxOwnApk()">📱 এই অ্যাপটা যাচাই</button></div><p class="note">পারমিশন ও সার্টিফিকেট দেখা হবে। ট্র্যাকার ডেটাবেস ছাড়া ট্র্যাকার দাবি করা হয় না।</p>',
"File Hash + VirusTotal":()=>'<label>ফাইল বাছো<input id="c1" type="file"></label>'+CF("c2","লেখা (ফাইল না থাকলে)","CYBER TOOL X")+
 '<label>VirusTotal API key (নিজের, ফোনেই সেভ থাকবে)<input id="c3" type="password" placeholder="খালি রাখলে শুধু হ্যাশ"></label>',
"Password Breach Checker":()=>'<label>পাসওয়ার্ড (ফোনের বাইরে যাবে না)<input id="c1" type="password" placeholder="যাচাই করার পাসওয়ার্ড"></label><p class="note">শুধু SHA-1 হ্যাশের প্রথম ৫ অক্ষর পাঠানো হয় (k-anonymity)।</p>',
"JWT / Base64 / Hex / Regex Lab":()=>'<label>মোড<select id="c0"><option value="jwt">JWT ডিকোড</option><option value="b64e">Base64 এনকোড</option><option value="b64d">Base64 ডিকোড</option><option value="hexe">Hex এনকোড</option><option value="hexd">Hex ডিকোড</option><option value="regex">Regex টেস্ট</option></select></label>'+
 '<label>ইনপুট<textarea id="c1" rows="4">eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkNUSCIsImlhdCI6MTUxNjIzOTAyMn0.signature</textarea></label>'+CF("c2","Regex প্যাটার্ন (Regex মোডে)","[0-9]+"),
"WiFi / Bluetooth / NFC / USB Inspector":()=>'<div class="row"><button class="btn" onclick="ctxInspectorRefresh()">🔄 রিফ্রেশ (WiFi + Bluetooth লিস্ট)</button></div>'+
 '<label>খুঁজো (SSID / ডিভাইস নাম)<input id="cFilter" type="text" placeholder="ফিল্টার লেখো"></label>'+
 '<label>সাজাও<select id="cSort"><option value="signal">সিগন্যাল শক্তি অনুযায়ী</option><option value="name">নাম অনুযায়ী</option></select></label>'+
 '<div id="wifiList"></div><div id="btList"></div><div id="nfcUsb"></div>'+
 '<p class="note">অনুমতি: WiFi লিস্টে Location অনুমতি + ফোনের Location ON লাগতে পারে; Bluetooth লিস্টে Nearby devices অনুমতি লাগবে। কিছু ফোনে MAC লুকানো থাকে।</p>',
"Log Analyzer":()=>'<label>লগ ফাইল<input id="c1" type="file"></label><label>অথবা লগ পেস্ট করো<textarea id="c2" rows="6">2026-12-27 Failed password for root from 203.0.113.7 port 22\n2026-12-27 Failed password for admin from 203.0.113.7 port 22\n2026-12-27 ERROR database timeout 10.0.0.5</textarea></label>',
"WHOIS / IP Intelligence":()=>CF("c1","ডোমেইন বা IP","example.com")};
function cv(id){const e=$(id);return e?e.value.trim():""}
function setDetail(txt,val){lastDetail=txt;const d=$("cyberDetail");if(d)d.textContent=txt;
 const first=txt.split("\n")[0];out(first,val==null?undefined:val)}
function superPanel21(t){return `<div class="guideCard superCard"><h3>🚀 সুপার পাওয়ার — ${esc(t.name)}</h3>
 <div class="row"><button class="btn" onclick="ctxSnapshot()">📌 স্ন্যাপশট</button>
 <button class="btn" onclick="ctxCopyDetail()">📋 বিস্তারিত কপি</button><button class="btn" onclick="ctxShare()">🔗 শেয়ার</button>
 <button class="btn" onclick="ctxExport()">⬇️ CSV এক্সপোর্ট</button><button class="btn" onclick="ctxFull()">⛶ ফুলস্ক্রিন</button></div>
 <div class="row"><label>⚠️ অ্যালার্ট মান<input id="alertVal" type="number" placeholder="যেমন 80"></label>
 <button class="btn" onclick="ctxAlert()">অ্যালার্ট চালু/বন্ধ</button>
 <label>🎯 ক্যালিব্রেশন অফসেট<input id="calOff" type="number" value="0" step="any"></label></div>
 <div class="row"><span>সংশোধিত মান: <b id="calVal">—</b></span><span>অ্যালার্ট: <b id="alertState">বন্ধ</b></span>
 <button class="btn" onclick="ctxResetStats()">↺ স্ট্যাট রিসেট</button>
 <button class="btn" onclick="ctxClearHist()">🗑️ ইতিহাস মুছো</button></div>
 <h4>🕘 ইতিহাস / লগ</h4><div id="superHist"></div></div>`}
window.ctxCopyDetail=()=>{if(navigator.clipboard)navigator.clipboard.writeText((curTool?curTool.name+"\n":"")+lastDetail);
 const el=$("alertState");if(el)el.textContent="বিস্তারিত কপি হয়েছে ✅"};
function startCyberSuper(){clearInterval(cyberTimer);let tick=0;
 cyberTimer=setInterval(()=>{tick++;const c=$("calVal");
  if(c)c.textContent=(typeof vizVal==="number"&&vizVal!=null)?(vizVal+(parseFloat(($("calOff")||{}).value)||0)).toFixed(2):"—";
  if(tick%14===0&&cyberOn&&window.ctxSnapshot)window.ctxSnapshot()},700)}
function openCyber(t){stopAll();curTool=t;cyberOn=true;powerOn=false;
 home.classList.remove("on");settings.classList.remove("on");tool.classList.add("on");
 tname.innerHTML='<div class="toolHead">'+iconHTML(t)+'<div>'+esc(t.name)+'<div class=sub>সাইবার সিকিউরিটি • CYBER TOOL X</div></div></div>';
 const g=guideFor(t);
 tbody.innerHTML='<div class="powerRow"><div><b id="cyberState">চালু আছে ✅</b><div class=sub>একটা টুল = একটা অ্যাপ</div></div>'
  +'<button class="btn powerBtn on" id="cyberPower" onclick="ctxCyberPower()"><span>ON</span></button></div>'
  +monitorHTML(t.name,t.cat)
  +'<div class="guideCard" style="border-color:#ff525266"><b>⚠️ শুধু নিজের / অনুমোদিত নেটওয়ার্ক, ওয়েবসাইট ও ফাইলে ব্যবহার করো।</b> অন্যের সিস্টেমে অনুমতি ছাড়া স্ক্যান আইনত অপরাধ হতে পারে।</div>'
  +(CYBER_UI[t.name]?CYBER_UI[t.name]():"")
  +'<div class="row"><button class="btn" style="flex:1;padding:16px;font-size:18px" onclick="ctxCyberRun()">▶ চালাও</button></div>'
  +'<div class="big" id="out">—</div><pre id="cyberDetail" style="white-space:pre-wrap;word-break:break-word;background:#00e5ff0d;border:1px solid #00e5ff33;border-radius:14px;padding:12px;font-size:14px;max-height:46vh;overflow:auto"></pre>'
  +'<div class="guideCard"><h3>📖 গাইড — '+esc(t.name)+'</h3><ul><li><b>কী কাজ:</b> '+esc(g.what)+'</li>'
  +'<li><b>মানে:</b> '+esc(g.mean)+'</li></ul><div class="meaning" id="inlineMeaning">'+esc(g.mean)+'</div>'
  +'<div class="row"><button class="btn" onclick="openResult()">📊 রেজাল্ট স্ক্রিন</button>'
  +'<button class="btn" onclick="toggleFav(\''+t.name.replace(/'/g,"\\'")+'\')">⭐ পছন্দ</button>'
  +'<button class="btn" onclick="back()">← ব্যাক</button></div></div>'+superPanel21(t);
 startViz(t.name,t.cat);drawMon();startCyberSuper();window.scrollTo(0,0);
 const ms=$("monStatus");if(ms)ms.textContent="LIVE";
 if(t.name==="File Hash + VirusTotal"){try{$("c3").value=localStorage.getItem("ctx_vt_key")||""}catch(e){}}
 if(t.name==="WiFi / Bluetooth / NFC / USB Inspector"){
  $("cFilter").addEventListener("input",renderInspectorLists);
  $("cSort").addEventListener("change",renderInspectorLists);
  ctxInspectorRefresh()}
 try{history.pushState({ctx:"tool",name:t.name},"")}catch(e){}}
window.ctxCyberPower=()=>{cyberOn=!cyberOn;cyberGen++;
 const b=$("cyberPower"),s=$("cyberState");
 if(b){b.classList.toggle("on",cyberOn);b.querySelector("span").textContent=cyberOn?"ON":"OFF"}
 if(s)s.textContent=cyberOn?"চালু আছে ✅":"বন্ধ ⏹️";
 if(!cyberOn){if(cyberAbort){try{cyberAbort.abort()}catch(e){}}setDetail("বন্ধ ⏹️ — চলমান কাজ থামানো হয়েছে (native স্ক্যানের উত্তর এলে উপেক্ষা করা হবে)")}
 else setDetail("চালু ✅ — ▶ চালাও চাপো")};
window.ctxCyberRun=()=>{if(!cyberOn){setDetail("বন্ধ আছে — আগে ON চাপো");return}cyberRun(curTool.name)};
function parsePorts(s){const out=[];for(const part of s.split(",")){const p=part.trim();if(!p)continue;
 if(p.includes("-")){const[a,b]=p.split("-").map(x=>parseInt(x));if(a&&b&&b>=a&&b-a<=500)for(let i=a;i<=b;i++)out.push(i)}
 else{const n=parseInt(p);if(n)out.push(n)}}return[...new Set(out)].filter(p=>p>=1&&p<=65535).slice(0,200)}
async function fetchJson(url,opts){cyberAbort=new AbortController();
 const r=await fetch(url,{...(opts||{}),signal:cyberAbort.signal});
 const txt=await r.text();let j=null;try{j=JSON.parse(txt)}catch(e){}
 return{status:r.status,json:j,text:txt}}
async function cyberRun(name){const gen=++cyberGen;const alive=()=>cyberOn&&gen===cyberGen;
 setDetail("⏳ চলছে… "+name);
 try{
 if(name==="Advanced Port Scanner"){const host=cv("c1");const preset=cv("c2");
  const ports=preset==="custom"?parsePorts(cv("c3")):parsePorts(preset);
  if(!host||!ports.length){setDetail("হোস্ট আর পোর্ট ঠিকমতো দাও");return}
  const r=await nativeCall("cyberPortScan",[host,ports.join(","),parseInt(cv("c4"))||900]);
  if(!alive())return;if(!r.ok){setDetail("❌ "+r.error);return}
  const open=r.results.filter(x=>x.open);
  setDetail(`🔌 ${host}: ${open.length} খোলা / ${ports.length} পোর্ট\n`+
   (open.length?open.map(x=>`✅ ${x.port} ${SERVICES[x.port]||""} (${x.ms}ms)${x.banner?" — "+x.banner:""}`).join("\n"):"কোনো খোলা পোর্ট পাওয়া যায়নি")+
   `\nবন্ধ: ${r.results.filter(x=>!x.open).map(x=>x.port).join(", ")||"—"}`,open.length);return}
 if(name==="LAN Scanner"){const r=await nativeCall("cyberLanScan",[]);
  if(!alive())return;if(!r.ok){setDetail("❌ "+r.error);return}
  setDetail(`🏠 নিজের IP ${r.myIp} • ${r.subnet} • ${r.devices.length} ডিভাইস\n`+
   r.devices.map(d=>`${d.self?"📱":"•"} ${d.ip}${d.host?" ("+d.host+")":""}${d.mac?" MAC "+d.mac:" MAC পাওয়া যায়নি"}${d.ports&&d.ports.length?" পোর্ট "+d.ports.join(","):""}`).join("\n"),r.devices.length);return}
 if(name==="DNS Recon"){const dom=cv("c1").replace(/^https?:\/\//,"").split("/")[0];
  const types=[1,28,15,16,2,5];const names={1:"A",28:"AAAA",15:"MX",16:"TXT",2:"NS",5:"CNAME"};
  let lines=[];let spf=false,dmarc=false;
  for(const ty of types){const r=await fetchJson(`https://cloudflare-dns.com/dns-query?name=${encodeURIComponent(dom)}&type=${ty}`,
    {headers:{accept:"application/dns-json"}});
   if(!alive())return;const ans=(r.json&&r.json.Answer)||[];
   lines.push(names[ty]+": "+(ans.length?ans.map(a=>a.data).join(" | "):"—"));
   if(ty===16&&ans.some(a=>/v=spf1/i.test(a.data)))spf=true}
  const rd=await fetchJson(`https://cloudflare-dns.com/dns-query?name=_dmarc.${encodeURIComponent(dom)}&type=16`,{headers:{accept:"application/dns-json"}});
  dmarc=!!(rd.json&&rd.json.Answer&&rd.json.Answer.some(a=>/v=DMARC1/i.test(a.data)));
  setDetail(`🗂️ ${dom} DNS রেকর্ড (Cloudflare DoH)\n`+lines.join("\n")+
   `\nSPF: ${spf?"✅ আছে":"❌ নেই"} • DMARC: ${dmarc?"✅ আছে":"❌ নেই"}`,(spf?50:0)+(dmarc?50:0));return}
 if(name==="SSL/TLS Checker"){const r=await nativeCall("cyberTls",[cv("c1"),parseInt(cv("c2"))||443]);
  if(!alive())return;if(!r.ok){setDetail("❌ "+r.error);return}
  setDetail(`🔒 ${r.host} • ${r.protocol} • মেয়াদ বাকি ${r.daysLeft} দিন\nসাইফার: ${r.cipher}\nবিষয়: ${r.subject}\nইস্যুয়ার: ${r.issuer}\nশুরু: ${r.notBefore}\nশেষ: ${r.notAfter}\nডোমেইন (SAN): ${(r.sans||[]).join(", ")||"—"}`,r.daysLeft);return}
 if(name==="HTTP Security Headers"){const r=await nativeCall("cyberHeaders",[cv("c1")]);
  if(!alive())return;if(!r.ok){setDetail("❌ "+r.error);return}
  const sc=scoreHeaders(r.headers||{});
  setDetail(`🛡️ সিকিউরিটি হেডার স্কোর ${sc.score}/100 • HTTP ${r.status}\nশেষ ঠিকানা: ${r.finalUrl}\n`+
   sc.rows.map(x=>`${x.ok?"✅":"❌"} ${x.label} (${x.pts})${x.value?" — "+String(x.value).slice(0,90):""}`).join("\n")+
   (sc.leak.length?`\n⚠️ তথ্য ফাঁস: ${sc.leak.join(", ")} হেডার আছে`:"")+
   `\nরিডাইরেক্ট: ${(r.chain||[]).map(c=>c.status).join(" → ")}`,sc.score);return}
 if(name==="Subdomain Finder"){const dom=cv("c1").replace(/^https?:\/\//,"").split("/")[0];
  const r=await fetchJson(`https://crt.sh/?q=${encodeURIComponent("%."+dom)}&output=json`);
  if(!alive())return;if(!Array.isArray(r.json)){setDetail("❌ crt.sh থেকে উত্তর আসেনি (HTTP "+r.status+") — পরে আবার চেষ্টা করো");return}
  const subs=[...new Set(r.json.flatMap(x=>String(x.name_value||"").split("\n")).map(s=>s.trim().toLowerCase())
   .filter(s=>s.endsWith(dom)&&!s.includes("*")))].sort();
  setDetail(`🌿 ${dom}: ${subs.length} সাবডোমেইন (crt.sh সার্টিফিকেট লগ)\n`+subs.slice(0,200).join("\n")+
   (subs.length>200?"\n…আরো "+(subs.length-200)+"টি (CSV এক্সপোর্টে ইতিহাস রাখো)":""),subs.length);return}
 if(name==="URL / Phishing Checker"){const raw=cv("c1");const sc=scoreUrl(raw);
  let chain="";try{const r=await nativeCall("cyberHeaders",[raw]);
   if(alive()&&r.ok)chain="\nরিডাইরেক্ট চেইন: "+(r.chain||[]).map(c=>c.status+" "+c.url).join("\n→ ")+"\nশেষ ঠিকানা: "+r.finalUrl}catch(e){}
  if(!alive())return;
  const level=sc.score>=60?"🔴 বেশি সন্দেহজনক":sc.score>=30?"🟠 সন্দেহজনক":sc.score>0?"🟡 কিছু সতর্কতা":"🟢 আপাতত ঠিক মনে হচ্ছে";
  setDetail(`🎣 ঝুঁকি স্কোর ${sc.score}/100 — ${level}\n`+
   (sc.reasons.length?sc.reasons.map(x=>"• "+x).join("\n"):"• সন্দেহজনক প্যাটার্ন পাওয়া যায়নি")+
   chain+"\n⚠️ এটি প্যাটার্ন-ভিত্তিক ধারণা, গ্যারান্টি নয়।",sc.score);return}
 if(name==="APK Analyzer"){setDetail("📦 উপরের বাটনে APK ফাইল বাছো, অথবা এই অ্যাপটা যাচাই করো");return}
 if(name==="File Hash + VirusTotal"){const f=$("c1").files&&$("c1").files[0];
  const buf=f?await f.arrayBuffer():new TextEncoder().encode(cv("c2")).buffer;
  const sha256=await hashBytes(buf,"SHA-256"),sha1=await hashBytes(buf,"SHA-1");
  const md5=f?"(ফাইলের MD5 এখানে হিসাব হয় না)":md5hex(cv("c2"));
  let vt="";const key=cv("c3");try{localStorage.setItem("ctx_vt_key",key)}catch(e){}
  if(key){const r=await nativeCall("cyberHttpGet",["https://www.virustotal.com/api/v3/files/"+sha256,"x-apikey",key]);
   if(!alive())return;
   if(r.ok){try{const j=JSON.parse(r.body);const st=j.data.attributes.last_analysis_stats;
     vt=`\nVirusTotal: 🔴 malicious ${st.malicious} • 🟠 suspicious ${st.suspicious} • 🟢 harmless ${st.harmless} • undetected ${st.undetected}`}
    catch(e){vt="\nVirusTotal উত্তর পড়া যায়নি"}}
   else vt="\nVirusTotal: HTTP "+r.status+" — ফাইলটা আগে আপলোড না থাকলে তথ্য থাকবে না, key ঠিক আছে কিনা দেখো"}
  if(!alive())return;
  setDetail(`🧬 ${f?f.name+" ("+Math.round(f.size/1024)+" KB)":"লেখা"}\nSHA-256: ${sha256}\nSHA-1: ${sha1}\nMD5: ${md5}${vt}`,buf.byteLength);return}
 if(name==="Password Breach Checker"){const pw=$("c1").value;if(!pw){setDetail("পাসওয়ার্ড লেখো");return}
  const hash=(await hashBytes(new TextEncoder().encode(pw),"SHA-1")).toUpperCase();
  const prefix=hash.slice(0,5),suffix=hash.slice(5);
  const r=await fetchJson("https://api.pwnedpasswords.com/range/"+prefix);
  if(!alive())return;let count=0;
  for(const line of r.text.split("\n")){const[h,c]=line.trim().split(":");if(h===suffix)count=parseInt(c)||0}
  const str=pwStrength(pw);
  setDetail(count>0?`🔴 এই পাসওয়ার্ড ফাঁসের তালিকায় ${count.toLocaleString("bn-BD")} বার আছে — এখনই বদলাও!\nশক্তি স্কোর ${str}/100`
   :`🟢 ফাঁসের তালিকায় পাওয়া যায়নি\nশক্তি স্কোর ${str}/100${str<60?" — আরো লম্বা ও চিহ্নসহ করো":""}\n(শুধু হ্যাশের প্রথম ৫ অক্ষর পাঠানো হয়েছে)`,count||str);return}
 if(name==="JWT / Base64 / Hex / Regex Lab"){const mode=cv("c0"),input=$("c1").value;
  if(mode==="jwt"){const j=jwtDecode(input);
   setDetail(`🧪 JWT হেডার: ${JSON.stringify(j.header)}\nপেলোড: ${JSON.stringify(j.payload,null,1)}\nমেয়াদ: ${j.payload.exp?new Date(j.payload.exp*1000).toLocaleString("bn-BD")+(j.expired?" 🔴 শেষ":" 🟢 আছে"):"exp নেই"}\n⚠️ সিগনেচার যাচাই হয়নি — ডিকোড মানেই বিশ্বাস নয়`)}
  else if(mode==="b64e")setDetail("Base64: "+btoa(unescape(encodeURIComponent(input))));
  else if(mode==="b64d")setDetail("ডিকোড: "+decodeURIComponent(escape(atob(input.trim()))));
  else if(mode==="hexe")setDetail("Hex: "+[...new TextEncoder().encode(input)].map(b=>b.toString(16).padStart(2,"0")).join(" "));
  else if(mode==="hexd"){const hex=input.replace(/[^0-9a-fA-F]/g,"");const bytes=new Uint8Array(hex.length/2);
   for(let i=0;i<bytes.length;i++)bytes[i]=parseInt(hex.substr(i*2,2),16);
   setDetail("ডিকোড: "+new TextDecoder().decode(bytes))}
  else{const re=new RegExp(cv("c2"),"g");const m=input.match(re)||[];
   setDetail(`Regex মিলেছে ${m.length} বার\n`+m.slice(0,50).join("\n"),m.length)}
  return}
 if(name==="WiFi / Bluetooth / NFC / USB Inspector"){await ctxInspectorRefresh();return}
 if(name==="Log Analyzer"){const f=$("c1").files&&$("c1").files[0];
  const text=f?await f.text():$("c2").value;const a=analyzeLog(text);
  setDetail(`📜 মোট লাইন ${a.total} • সতর্কতা ${a.warn} • এরর নমুনা ${a.errs.length}\n`+
   "বেশি আসা IP:\n"+(a.topIps.map(([ip,c])=>`• ${ip} — ${c} বার`).join("\n")||"—")+
   "\nব্যর্থ লগইন IP:\n"+(a.topAuth.map(([ip,c])=>`🔴 ${ip} — ${c} বার`).join("\n")||"পাওয়া যায়নি")+
   "\nএরর নমুনা:\n"+a.errs.slice(0,10).join("\n"),a.total);return}
 if(name==="WHOIS / IP Intelligence"){const q=cv("c1");const isIp=/^\d+\.\d+\.\d+\.\d+$/.test(q);
  if(isIp){const r=await fetchJson("https://ipwho.is/"+encodeURIComponent(q));
   if(!alive())return;const j=r.json||{};
   setDetail(`🌐 IP ${q}\nদেশ: ${j.country||"—"} • শহর: ${j.city||"—"}\nISP: ${(j.connection&&j.connection.isp)||"—"}\nসংস্থা: ${(j.connection&&j.connection.org)||"—"}\nASN: ${(j.connection&&j.connection.asn)||"—"}\n(সূত্র: ipwho.is)`)}
  else{const r=await fetchJson("https://rdap.org/domain/"+encodeURIComponent(q));
   if(!alive())return;const j=r.json||{};
   const ev=(j.events||[]).map(e=>e.eventAction+": "+String(e.eventDate||"").slice(0,10)).join("\n");
   const ns=(j.nameservers||[]).map(n=>n.ldhName).join(", ");
   setDetail(`🌐 ডোমেইন ${j.ldhName||q}\nঅবস্থা: ${(j.status||[]).join(", ")||"—"}\n${ev}\nনেমসার্ভার: ${ns||"—"}\n(সূত্র: RDAP)`)}
  return}
 }catch(e){if(alive())setDetail("❌ "+(e.message||e)+"\nইন্টারনেট/অনুমতি যাচাই করে আবার চেষ্টা করো")}}
function apkReport(r){if(!r.ok){setDetail("❌ "+r.error);return}
 const danger=r.dangerous||[],perms=r.permissions||[];
 const score=Math.min(100,danger.length*12+(perms.length>25?15:0));
 setDetail(`📦 ${r.label||r.package} v${r.version} (${Math.round((r.size||0)/1048576*10)/10} MB)\nপ্যাকেজ: ${r.package}\nAndroid: min SDK ${r.minSdk} • target SDK ${r.targetSdk}\nঝুঁকি স্কোর ${score}/100 • মোট পারমিশন ${perms.length} • বিপজ্জনক ${danger.length}\n`+
  (danger.length?"🔴 বিপজ্জনক পারমিশন:\n"+danger.map(p=>"• "+p.replace("android.permission.","")).join("\n")+"\n":"🟢 বিপজ্জনক পারমিশন নেই\n")+
  `সার্টিফিকেট SHA-256: ${r.certSha256||"পাওয়া যায়নি"}\nসব পারমিশন:\n`+perms.map(p=>p.replace("android.permission.","")).join(", "),score)}
window.ctxPickApk=async()=>{setDetail("📦 APK ফাইল বাছো…");try{apkReport(await nativeCall("cyberPickApk",[]))}catch(e){setDetail("❌ "+e.message)}};
window.ctxOwnApk=async()=>{try{apkReport(await nativeCall("cyberOwnApk",[]))}catch(e){setDetail("❌ "+e.message)}};
/* ---------- WiFi / Bluetooth lists ---------- */
let inspectorData=null;
const BT_TYPE={0:"অজানা",256:"কম্পিউটার",512:"ফোন",768:"নেটওয়ার্ক",1024:"অডিও/হেডফোন",1280:"পেরিফেরাল",1536:"ইমেজিং",1792:"পরিধানযোগ্য",2048:"খেলনা",2304:"স্বাস্থ্য"};
function wifiSecurity(cap){cap=cap||"";if(/WPA3/i.test(cap))return"WPA3";if(/WPA2/i.test(cap))return"WPA2";
 if(/WPA/i.test(cap))return"WPA";if(/WEP/i.test(cap))return"WEP ⚠️ দুর্বল";return"খোলা ⚠️"}
function renderInspectorLists(){const d=inspectorData;if(!d)return;
 const q=($("cFilter")?$("cFilter").value:"").toLowerCase();const sort=$("cSort")?$("cSort").value:"signal";
 let wifi=(d.wifi||[]).filter(w=>!q||(w.ssid+" "+w.bssid).toLowerCase().includes(q));
 wifi.sort((a,b)=>sort==="name"?String(a.ssid).localeCompare(String(b.ssid)):(b.level-a.level));
 const wl=$("wifiList");if(wl)wl.innerHTML="<h3>📶 WiFi লিস্ট ("+wifi.length+")"+(d.connectedSsid?" • যুক্ত: "+esc(d.connectedSsid):"")+"</h3>"+
  (d.wifiError?'<p class="note">❌ '+esc(d.wifiError)+"</p>":"")+
  (wifi.length?wifi.map(w=>`<div class="histRow">${w.connected?"✅ যুক্ত • ":""}<b>${esc(w.ssid)}</b> ${w.level} dBm (${w.percent}%)<br><small>চ্যানেল ${w.channel||"—"} • ${w.freq} MHz (${w.freq>4000?"5GHz":"2.4GHz"}) • ${wifiSecurity(w.cap)} • BSSID ${esc(w.bssid||"—")}</small></div>`).join("")
   :'<p class="note">WiFi পাওয়া যায়নি — Location অনুমতি + ফোনের Location ON করে রিফ্রেশ দাও।</p>');
 let bt=(d.bluetooth||[]).filter(b=>!q||((b.name||"")+" "+(b.addr||"")).toLowerCase().includes(q));
 bt.sort((a,b)=>sort==="name"?String(a.name).localeCompare(String(b.name)):((b.rssi==null?-999:b.rssi)-(a.rssi==null?-999:a.rssi)));
 const bl=$("btList");if(bl)bl.innerHTML="<h3>🔵 Bluetooth লিস্ট ("+bt.length+")</h3>"+
  (d.btError?'<p class="note">❌ '+esc(d.btError)+"</p>":"")+(d.btScanError?'<p class="note">⚠️ '+esc(d.btScanError)+"</p>":"")+
  (bt.length?bt.map(b=>`<div class="histRow">${b.connected?"✅ যুক্ত • ":b.bonded?"🔗 Pair করা • ":"📡 কাছের • "}<b>${esc(b.name||"(নাম নেই)")}</b>${b.rssi!=null?" "+b.rssi+" dBm":""}<br><small>${esc(b.addr||"MAC লুকানো")} • ${BT_TYPE[b.type]||"ডিভাইস"}</small></div>`).join("")
   :'<p class="note">Bluetooth ডিভাইস পাওয়া যায়নি — Bluetooth ON + Nearby devices অনুমতি দিয়ে রিফ্রেশ দাও।</p>');
 const nu=$("nfcUsb");if(nu)nu.innerHTML="<h3>📲 NFC / USB</h3><div class='histRow'>NFC: "+esc(d.nfc||"—")+"</div>"+
  ((d.usb||[]).length?d.usb.map(u=>`<div class="histRow">🔌 <b>${esc(u.product||u.name)}</b><br><small>Vendor ${u.vendor} • Product ${u.productId}</small></div>`).join("")
   :'<p class="note">USB ডিভাইস যুক্ত নেই (OTG লাগালে এখানে দেখাবে)।</p>')}
window.ctxInspectorRefresh=async()=>{const gen=cyberGen;setDetail("⏳ WiFi + Bluetooth স্ক্যান চলছে… (Bluetooth-এ ~৮ সেকেন্ড)");
 try{const r=await nativeCall("cyberInspector",[]);if(gen!==cyberGen&&!cyberOn)return;
  if(!r.ok){setDetail("❌ "+r.error);return}
  inspectorData=r;renderInspectorLists();
  setDetail(`📡 WiFi ${(r.wifi||[]).length}টি • Bluetooth ${(r.bluetooth||[]).length}টি • NFC: ${r.nfc||"—"} • USB ${(r.usb||[]).length}টি\n`+
   (r.wifiNote||"")+"\n"+(r.btNote||""),(r.wifi||[]).length+(r.bluetooth||[]).length)}
 catch(e){setDetail("❌ "+e.message+"\nঅ্যাপের ভিতরে WiFi/Bluetooth লিস্ট আসবে।")}};
window.__ctxInspectorMock=(data)=>{inspectorData=data;renderInspectorLists()};
/* ---------- Voice Recorder Pro (upgrade of existing tool) ---------- */
let recStream=null,mediaRec=null,recChunks21=[],recStart=0,recPausedMs=0,recPauseAt=0,recTimer21=null,recAnalyser=null,recRaf=null,recOn=true;
function recDb(){return new Promise((res,rej)=>{const rq=indexedDB.open("ctxRecorder",1);
 rq.onupgradeneeded=()=>rq.result.createObjectStore("recs",{keyPath:"id"});
 rq.onsuccess=()=>res(rq.result);rq.onerror=()=>rej(rq.error)})}
async function recSave(rec){const db=await recDb();return new Promise((res,rej)=>{
 const tx=db.transaction("recs","readwrite");tx.objectStore("recs").put(rec);tx.oncomplete=res;tx.onerror=()=>rej(tx.error)})}
async function recAll(){const db=await recDb();return new Promise((res,rej)=>{
 const rq=db.transaction("recs").objectStore("recs").getAll();
 rq.onsuccess=()=>res((rq.result||[]).sort((a,b)=>b.id-a.id));rq.onerror=()=>rej(rq.error)})}
async function recDelete(id){const db=await recDb();return new Promise(res=>{
 const tx=db.transaction("recs","readwrite");tx.objectStore("recs").delete(id);tx.oncomplete=res})}
function fmtDur(s){s=Math.max(0,Math.round(s));return Math.floor(s/60)+":"+String(s%60).padStart(2,"0")}
async function renderRecList(){const el=$("recList");if(!el)return;
 try{const recs=await recAll();
  el.innerHTML="<h3>🎙️ আমার রেকর্ডিং ("+recs.length+")</h3>"+(recs.length?recs.map(r=>
   `<div class="histRow"><b>${esc(r.name)}</b> • ${fmtDur(r.dur)} • ${Math.round(r.blob.size/1024)} KB<br><small>${esc(r.date)} • ${esc(r.mime)}</small>
    <audio controls style="width:100%;margin-top:6px" src="${URL.createObjectURL(r.blob)}"></audio>
    <div class="row"><button class="btn" onclick="ctxRecRename(${r.id})">✏️ নাম বদলাও</button>
    <button class="btn" onclick="ctxRecShare(${r.id})">🔗 শেয়ার/এক্সপোর্ট</button>
    <button class="btn" onclick="ctxRecDelete(${r.id})">🗑️ মুছো</button></div></div>`).join("")
   :'<p class="note">এখনো রেকর্ডিং নেই — ● রেকর্ড চাপো।</p>')}
 catch(e){el.innerHTML='<p class="note">রেকর্ডিং লিস্ট পড়া যায়নি: '+esc(e.message)+"</p>"}}
window.ctxRecDelete=async(id)=>{await recDelete(id);renderRecList()};
window.ctxRecRename=async(id)=>{const recs=await recAll();const r=recs.find(x=>x.id===id);if(!r)return;
 const name=prompt("নতুন নাম",r.name);if(name){r.name=name;await recSave(r);renderRecList()}};
window.ctxRecShare=async(id)=>{const recs=await recAll();const r=recs.find(x=>x.id===id);if(!r)return;
 const ext=r.mime.includes("mp4")?"m4a":r.mime.includes("ogg")?"ogg":"webm";
 const file=new File([r.blob],r.name.replace(/[^\w\- ]/g,"")+"."+ext,{type:r.mime});
 if(navigator.canShare&&navigator.canShare({files:[file]}))navigator.share({files:[file],title:r.name}).catch(()=>{});
 else{const a=document.createElement("a");a.href=URL.createObjectURL(r.blob);a.download=file.name;a.click()}};
function recElapsed(){if(!recStart)return 0;
 return((recPauseAt||performance.now())-recStart-recPausedMs)/1000}
function drawWave(){const cv=$("recWave");if(!cv||!recAnalyser)return;
 const ctx=cv.getContext("2d");const data=new Uint8Array(recAnalyser.frequencyBinCount);
 const loop=()=>{if(!mediaRec||mediaRec.state==="inactive")return;
  recAnalyser.getByteTimeDomainData(data);ctx.fillStyle="#050B16";ctx.fillRect(0,0,cv.width,cv.height);
  ctx.strokeStyle="#ff5252";ctx.lineWidth=3;ctx.beginPath();
  data.forEach((v,i)=>{const x=i/data.length*cv.width,y=v/255*cv.height;i?ctx.lineTo(x,y):ctx.moveTo(x,y)});
  ctx.stroke();recRaf=requestAnimationFrame(loop)};loop()}
window.ctxRecStart=async()=>{if(mediaRec&&mediaRec.state!=="inactive")return;
 try{recStream=await navigator.mediaDevices.getUserMedia({audio:true});
  const mime=["audio/mp4","audio/webm;codecs=opus","audio/webm","audio/ogg"].find(m=>window.MediaRecorder&&MediaRecorder.isTypeSupported(m))||"";
  const bitrate=parseInt(($("recQuality")||{}).value)||128000;
  mediaRec=new MediaRecorder(recStream,{mimeType:mime||undefined,audioBitsPerSecond:bitrate});
  recChunks21=[];recStart=performance.now();recPausedMs=0;recPauseAt=0;
  mediaRec.ondataavailable=e=>{if(e.data.size)recChunks21.push(e.data)};
  mediaRec.onstop=async()=>{const blob=new Blob(recChunks21,{type:mediaRec.mimeType||mime||"audio/webm"});
   const dur=recElapsed();stopRecorder(false);
   const rec={id:Date.now(),name:"রেকর্ডিং "+new Date().toLocaleString("bn-BD"),date:new Date().toLocaleString("bn-BD"),dur,mime:blob.type,blob};
   try{await recSave(rec);setDetail("✅ সেভ হয়েছে: "+rec.name+" • "+fmtDur(dur),dur)}catch(e){setDetail("❌ সেভ হয়নি: "+e.message)}
   renderRecList()};
  const ac=new(window.AudioContext||window.webkitAudioContext)();
  recAnalyser=ac.createAnalyser();ac.createMediaStreamSource(recStream).connect(recAnalyser);
  mediaRec.start(250);drawWave();
  $("recState").innerHTML='<span style="color:#ff5252;font-size:22px">● রেকর্ড হচ্ছে</span>';
  clearInterval(recTimer21);recTimer21=setInterval(()=>{const e=$("recTime");if(e)e.textContent=fmtDur(recElapsed())},250);
 }catch(e){setDetail("❌ মাইক অনুমতি পাওয়া যায়নি — Settings → Apps → CYBER TOOL X → Permissions → Microphone চালু করো")}};
window.ctxRecPause=()=>{if(!mediaRec)return;
 if(mediaRec.state==="recording"){mediaRec.pause();recPauseAt=performance.now();
  $("recState").innerHTML='<span style="color:#FFD740;font-size:22px">⏸️ পজ করা আছে</span>'}
 else if(mediaRec.state==="paused"){mediaRec.resume();recPausedMs+=performance.now()-recPauseAt;recPauseAt=0;
  $("recState").innerHTML='<span style="color:#ff5252;font-size:22px">● রেকর্ড হচ্ছে</span>'}};
window.ctxRecStop=()=>{if(mediaRec&&mediaRec.state!=="inactive")mediaRec.stop()};
function stopRecorder(discard){clearInterval(recTimer21);cancelAnimationFrame(recRaf);
 if(discard&&mediaRec&&mediaRec.state!=="inactive"){mediaRec.onstop=null;try{mediaRec.stop()}catch(e){}}
 if(recStream){recStream.getTracks().forEach(t=>t.stop());recStream=null}
 mediaRec=null;recAnalyser=null;
 const s=$("recState");if(s)s.innerHTML="⏹️ বন্ধ";}
function openRecorder(t){stopAll();curTool=t;cyberOn=true;powerOn=false;recOn=true;
 home.classList.remove("on");settings.classList.remove("on");tool.classList.add("on");
 tname.innerHTML='<div class="toolHead">'+iconHTML(t)+'<div>'+esc(t.name)+'<div class=sub>আওয়াজ • CYBER TOOL X</div></div></div>';
 const g=guideFor(t);
 tbody.innerHTML='<div class="powerRow"><div><b id="recState">⏹️ বন্ধ</b><div class=sub>লুকানো রেকর্ডিং নয় — রেকর্ড চললে লাল ● দেখা যাবে</div></div>'
  +'<b id="recTime" style="font-size:28px">0:00</b></div>'
  +monitorHTML(t.name,t.cat)
  +'<canvas id="recWave" width="800" height="160" style="width:100%;border-radius:14px;background:#050B16"></canvas>'
  +'<label>মান (bitrate)<select id="recQuality"><option value="64000">সাধারণ 64kbps (ছোট ফাইল)</option><option value="128000" selected>ভালো 128kbps</option><option value="256000">সেরা 256kbps (বড় ফাইল)</option></select></label>'
  +'<div class="row"><button class="btn" style="flex:1;padding:16px;background:#c62828" onclick="ctxRecStart()">● রেকর্ড</button>'
  +'<button class="btn" style="flex:1;padding:16px" onclick="ctxRecPause()">⏸️ পজ/রিজিউম</button>'
  +'<button class="btn" style="flex:1;padding:16px" onclick="ctxRecStop()">⏹️ থামাও ও সেভ</button></div>'
  +'<div class="big" id="out">—</div><pre id="cyberDetail" style="white-space:pre-wrap;background:#00e5ff0d;border:1px solid #00e5ff33;border-radius:14px;padding:12px;font-size:14px"></pre>'
  +'<div id="recList"></div>'
  +'<div class="guideCard"><h3>📖 গাইড — Voice Recorder</h3><ul><li><b>কী কাজ:</b> '+esc(g.what)+'</li>'
  +'<li><b>মানে:</b> '+esc(g.mean)+'</li></ul><div class="meaning" id="inlineMeaning">'+esc(g.mean)+'</div>'
  +'<div class="row"><button class="btn" onclick="toggleFav(\'Voice Recorder\')">⭐ পছন্দ</button>'
  +'<button class="btn" onclick="back()">← ব্যাক</button></div></div>'+superPanel21(t);
 startViz(t.name,t.cat);drawMon();startCyberSuper();renderRecList();window.scrollTo(0,0);
 setDetail("🎙️ ● রেকর্ড চাপলেই মাইক অনুমতি চাইবে। রেকর্ডিং অ্যাপের ভিতরেই সেভ থাকবে।");
 try{history.pushState({ctx:"tool",name:t.name},"")}catch(e){}}
/* ---------- Ghost Scanner (entertainment sensor anomaly) ---------- */
let ghostTimer=null,ghostBase=null,ghostStream=null,ghostAnalyser=null,ghostMotion=0,ghostHist=[];
function stopGhost(){clearInterval(ghostTimer);ghostTimer=null;ghostBase=null;
 if(ghostStream){ghostStream.getTracks().forEach(t=>t.stop());ghostStream=null}ghostAnalyser=null}
window.addEventListener("devicemotion",e=>{const a=e.accelerationIncludingGravity;
 if(a)ghostMotion=Math.abs(Math.sqrt((a.x||0)**2+(a.y||0)**2+(a.z||0)**2)-9.8)});
function parseNum(s){const m=String(s).match(/-?\d+(\.\d+)?/);return m?parseFloat(m[0]):null}
window.ctxGhostCam=async()=>{try{ghostStream=await navigator.mediaDevices.getUserMedia({video:{facingMode:"environment"},audio:true});
 const v=$("ghostVideo");v.srcObject=ghostStream;v.style.display="block";
 const ac=new(window.AudioContext||window.webkitAudioContext)();ghostAnalyser=ac.createAnalyser();
 ac.createMediaStreamSource(ghostStream).connect(ghostAnalyser);
 setDetail("📷 ক্যামেরা + মাইক চালু — স্ক্যান চলছে")}catch(e){setDetail("❌ ক্যামেরা/মাইক অনুমতি পাওয়া যায়নি")}};
function ghostTick(){const mag=window.AndroidTools?parseNum(AndroidTools.data("Magnetometer")):null;
 const light=window.AndroidTools?parseNum(AndroidTools.data("Light")):null;
 let noise=null;if(ghostAnalyser){const d=new Uint8Array(ghostAnalyser.frequencyBinCount);
  ghostAnalyser.getByteTimeDomainData(d);noise=Math.sqrt(d.reduce((s,v)=>s+(v-128)**2,0)/d.length)}
 if(!ghostBase&&(mag!=null||light!=null)){ghostBase={mag:mag||45,light:light||100};setDetail("👻 বেসলাইন নেওয়া হয়েছে — এখন ফোন আস্তে ঘোরাও/হাঁটো")}
 const b=ghostBase||{mag:45,light:100};
 const magDev=mag==null?0:Math.min(40,Math.abs(mag-b.mag));
 const lightDev=light==null?0:Math.min(20,Math.abs(light-b.light)/10);
 const noiseDev=noise==null?0:Math.min(20,noise);
 const motionDev=Math.min(20,ghostMotion*4);
 const score=Math.round(Math.min(100,magDev+lightDev+noiseDev+motionDev));
 ghostHist.push(score);if(ghostHist.length>60)ghostHist.shift();
 const level=score>=70?"🔴 অস্বাভাবিক বেশি!":score>=45?"🟠 অস্বাভাবিক":score>=20?"🟡 হালকা পরিবর্তন":"🟢 স্বাভাবিক";
 const cv=$("ghostRadar");if(cv){const ctx=cv.getContext("2d");ctx.fillStyle="#050B16";ctx.fillRect(0,0,cv.width,cv.height);
  ctx.strokeStyle="#B388FF";[40,80,120].forEach(r=>{ctx.beginPath();ctx.arc(200,140,r,0,7);ctx.stroke()});
  const ang=Date.now()/600;const grad=ctx.createConicGradient?ctx.createConicGradient(ang,200,140):null;
  ctx.fillStyle="rgba(179,136,255,.25)";ctx.beginPath();ctx.moveTo(200,140);
  ctx.arc(200,140,130,ang,ang+0.7);ctx.closePath();ctx.fill();
  ctx.strokeStyle="#ff5252";ctx.lineWidth=2;ctx.beginPath();
  ghostHist.forEach((v,i)=>{const x=i/(59)*400,y=270-v*1.1;i?ctx.lineTo(x,y):ctx.moveTo(x,y)});ctx.stroke()}
 if(score>=70&&navigator.vibrate)navigator.vibrate(120);
 setDetail(`👻 অ্যানোমালি স্কোর ${score}/100 — ${level}\n🧲 EMF/চুম্বক: ${mag==null?"সেন্সর নেই":mag.toFixed(1)+" µT"} (বেসলাইন ${b.mag.toFixed(1)})\n💡 আলো: ${light==null?"সেন্সর নেই":light.toFixed(0)+" lux"}\n🔊 শব্দ: ${noise==null?"মাইক চালু করো (ক্যামেরা বাটন)":noise.toFixed(1)}\n📳 নড়াচড়া: ${ghostMotion.toFixed(2)}\n⚠️ বিনোদনের জন্য — আসল ভূত ধরার দাবি নয়। ধাতু/বৈদ্যুতিক যন্ত্র/শব্দেই স্কোর বাড়ে।`,score)}
function openGhost(t){stopAll();curTool=t;cyberOn=true;powerOn=false;
 home.classList.remove("on");settings.classList.remove("on");tool.classList.add("on");
 tname.innerHTML='<div class="toolHead">'+iconHTML(t)+'<div>'+esc(t.name)+'<div class=sub>অ্যাডভান্সড • বিনোদন</div></div></div>';
 const g=guideFor(t);
 tbody.innerHTML='<div class="powerRow"><div><b id="cyberState">স্ক্যান চলছে 👻</b><div class=sub>সেন্সর অ্যানোমালি — আসল ভূত ধরা নয়</div></div>'
  +'<button class="btn powerBtn on" id="cyberPower" onclick="ctxGhostPower()"><span>ON</span></button></div>'
  +monitorHTML(t.name,t.cat)
  +'<canvas id="ghostRadar" width="400" height="280" style="width:100%;border-radius:14px;background:#050B16"></canvas>'
  +'<video id="ghostVideo" autoplay playsinline muted style="width:100%;border-radius:14px;display:none;filter:brightness(1.4) hue-rotate(60deg)"></video>'
  +'<div class="row"><button class="btn" style="flex:1;padding:14px" onclick="ctxGhostCam()">📷 ক্যামেরা + মাইক চালু</button>'
  +'<button class="btn" style="flex:1;padding:14px" onclick="ctxGhostReset()">🎯 বেসলাইন রিসেট</button></div>'
  +'<div class="big" id="out">—</div><pre id="cyberDetail" style="white-space:pre-wrap;background:#b388ff14;border:1px solid #b388ff44;border-radius:14px;padding:12px;font-size:14px"></pre>'
  +'<div class="guideCard"><h3>📖 গাইড — Ghost Scanner</h3><ul><li><b>কী কাজ:</b> '+esc(g.what)+'</li>'
  +'<li><b>মানে:</b> '+esc(g.mean)+'</li></ul><div class="meaning" id="inlineMeaning">'+esc(g.mean)+'</div>'
  +'<div class="row"><button class="btn" onclick="openResult()">📊 রেজাল্ট স্ক্রিন</button>'
  +'<button class="btn" onclick="toggleFav(\'Ghost Scanner\')">⭐ পছন্দ</button>'
  +'<button class="btn" onclick="back()">← ব্যাক</button></div></div>'+superPanel21(t);
 startViz(t.name,t.cat);drawMon();startCyberSuper();window.scrollTo(0,0);
 ghostHist=[];ghostTick();ghostTimer=setInterval(()=>{if(cyberOn&&!document.hidden)ghostTick()},600);
 try{history.pushState({ctx:"tool",name:t.name},"")}catch(e){}}
window.ctxGhostPower=()=>{cyberOn=!cyberOn;const b=$("cyberPower"),s=$("cyberState");
 if(b){b.classList.toggle("on",cyberOn);b.querySelector("span").textContent=cyberOn?"ON":"OFF"}
 if(s)s.textContent=cyberOn?"স্ক্যান চলছে 👻":"বন্ধ ⏹️";
 if(!cyberOn){stopGhost();setDetail("বন্ধ ⏹️")}else{ghostTimer=setInterval(()=>{if(cyberOn&&!document.hidden)ghostTick()},600)}};
window.ctxGhostReset=()=>{ghostBase=null;setDetail("🎯 বেসলাইন আবার নেওয়া হবে…")};
/* ---------- live hacker monitor FX (all tools) ---------- */
const reducedMotion=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
const _monitor21=monitorHTML;
monitorHTML=function(n,c){return _monitor21(n,c).replace('<canvas id="mon"',
 '<canvas id="fxMon" width="800" height="420" style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none;opacity:.55"></canvas><canvas id="mon"')
 .replace('class="monitor"','class="monitor" style="position:relative;overflow:hidden"')
 .replace('</div></div>','<div id="fxTerm" style="position:absolute;left:10px;bottom:34px;font-family:monospace;font-size:11px;color:#38F27A;text-shadow:0 0 6px #38F27A;pointer-events:none;white-space:pre"></div></div></div>')};
let fxTimer=null,fxCols=null;
function fxActive(){return !reducedMotion&&!document.hidden&&
 (powerOn||cyberOn||!!document.querySelector("#dailyPower.on"))&&
 document.querySelector(".monitor")&&$("tool")&&$("tool").classList.contains("on")}
function fxTick(){if(!fxActive())return;const cv=$("fxMon");if(!cv)return;
 const ctx=cv.getContext("2d");const W=cv.width,H=cv.height;
 if(!fxCols||fxCols.length!==40)fxCols=Array.from({length:40},()=>Math.random()*H);
 ctx.fillStyle="rgba(5,11,22,.18)";ctx.fillRect(0,0,W,H);
 ctx.font="15px monospace";
 const chars="01<>/\\{}[]#$%&*+=アカサタナ";
 for(let i=0;i<40;i++){const x=i*(W/40);
  ctx.fillStyle=i%5?"rgba(56,242,122,.5)":"rgba(0,229,255,.7)";
  ctx.fillText(chars[Math.floor(Math.random()*chars.length)],x,fxCols[i]);
  fxCols[i]+=9+((typeof vizVal==="number"&&vizVal)?Math.min(14,Math.abs(vizVal)/8):0);
  if(fxCols[i]>H)fxCols[i]=Math.random()*-120}
 /* radar sweep */
 const cx=W-90,cy=78,ang=Date.now()/700;
 ctx.strokeStyle="rgba(0,229,255,.5)";[24,44,64].forEach(r=>{ctx.beginPath();ctx.arc(cx,cy,r,0,7);ctx.stroke()});
 ctx.fillStyle="rgba(56,242,122,.22)";ctx.beginPath();ctx.moveTo(cx,cy);
 ctx.arc(cx,cy,64,ang,ang+0.8);ctx.closePath();ctx.fill();
 /* scan line + glow pulse */
 const sy=(Date.now()/9)%H;ctx.fillStyle="rgba(0,229,255,.14)";ctx.fillRect(0,sy,W,3);
 const pulse=0.5+0.5*Math.sin(Date.now()/280);
 ctx.strokeStyle=`rgba(255,82,82,${0.25+pulse*0.4})`;ctx.lineWidth=2;
 ctx.strokeRect(3,3,W-6,H-6);
 const term=$("fxTerm");
 if(term){const v=(typeof vizVal==="number"&&vizVal!=null)?vizVal.toFixed(2):"—";
  const demo=curTool&&/RTL-SDR|ADS-B/.test(curTool.name);
  term.textContent="> "+(curTool?curTool.name:"TOOL")+" :: "+(demo?"DEMO SIMULATION":"LIVE")+" :: val="+v+"\n> stream "+Math.floor(Math.random()*900+100)+" pkt/s ▓▒░"}
 const st=$("monStatus");
 if(st&&curTool&&/RTL-SDR|ADS-B/.test(curTool.name)&&!/DEMO/.test(st.textContent))st.textContent="DEMO SIMULATION"}
fxTimer=setInterval(fxTick,90);
document.addEventListener("visibilitychange",()=>{if(document.hidden){const cv=$("fxMon");
 if(cv)cv.getContext("2d").clearRect(0,0,cv.width,cv.height)}});
/* ---------- open/render/nav overrides ---------- */
const _open21=openTool;
openTool=function(name){const t=TOOLS.find(x=>x.name===name);if(!t)return;
 if(t.cat==="সাইবার"){openCyber(t);return}
 if(name==="Ghost Scanner"){openGhost(t);return}
 if(name==="Voice Recorder"){openRecorder(t);return}
 _open21(name)};
const _render21=render;
render=function(){_render21();
 const q=($("q").value||"").toLowerCase();
 if(cat==="সব"&&!q){const row=$("recentRow");
  if(row&&!row.querySelector("[data-cyber]")){const d=document.createElement("div");d.dataset.cyber="1";
   d.innerHTML="<h3>🛡️ সাইবার সিকিউরিটি হার্ড টুলস</h3><div class=row>"+
    ["Advanced Port Scanner","LAN Scanner","HTTP Security Headers","APK Analyzer","Password Breach Checker","Ghost Scanner"]
    .map(n=>'<button class="btn" onclick="openTool(\''+n+'\')">'+n+"</button>").join("")+"</div>";
   row.appendChild(d)}}};
(function(){const cats21=["সব","দৈনন্দিন","সাইবার","সেন্সর","সিগন্যাল","আওয়াজ","মাপজোক","ক্যামেরা","হিসাব","অন্যান্য","অ্যাডভান্সড","Settings"];
 const navIco={"সব":"✦","দৈনন্দিন":"🏠","সাইবার":"🛡️","সেন্সর":"◎","সিগন্যাল":"📶","আওয়াজ":"🎧","মাপজোক":"📏","ক্যামেরা":"📷","হিসাব":"🧮","অন্যান্য":"🧩","অ্যাডভান্সড":"🚀","Settings":"⚙️"};
 tabs.innerHTML=cats21.map(c=>'<button data-cat="'+c+'" onclick="setCat(\''+c+'\')"><span class="navIco">'+navIco[c]+"</span>"+c+"</button>").join("");
 const hero=document.querySelector(".hero");
 if(hero)hero.innerHTML="<div><b>এক অ্যাপে "+TOOLS.length+" টুল</b><br><small>দৈনন্দিন • সাইবার সিকিউরিটি • Sensor • Signal • Audio • Camera — প্রতিটা টুল একটা অ্যাপ</small></div>";
 const cs=$("catStrip");
 if(cs&&!cs.querySelector("[data-cyber]")){const d=document.createElement("div");d.className="catCard";d.dataset.cyber="1";
  d.textContent="🛡️ সাইবার";d.onclick=()=>setCat("সাইবার");cs.prepend(d)}
 document.title="CYBER TOOL X v2.1.0 — "+TOOLS.length+" Tools";
 document.querySelectorAll("header *").forEach(e=>{if(e.children.length===0&&/v2\.0\.0|130 POWERFUL/.test(e.textContent))e.textContent=e.textContent.replace("v2.0.0","v2.1.0").replace("130 POWERFUL TOOLS",TOOLS.length+" POWERFUL TOOLS")});
 render()})();
/* ---------- audit hook ?audit21=1 ---------- */
if(new URLSearchParams(location.search).get("audit21")==="1"){
 window.addEventListener("load",()=>setTimeout(async()=>{auditMode=true;let pass=0;const fails=[];
  const icons=new Set(window.__ctxIcons());
  const targets=TOOLS.filter(t=>t.cat==="সাইবার"||t.name==="Ghost Scanner"||t.name==="Voice Recorder");
  for(const t of targets){try{openTool(t.name);
    const guideOk=!!document.querySelector(".guideCard")&&!!$("superHist")&&!!$("out");
    if(t.name==="Voice Recorder"){const ok=!!$("recList")&&!!$("recWave");if(guideOk&&ok)pass++;else fails.push(t.name)}
    else if(t.name==="Ghost Scanner"){window.ctxGhostPower();const offOk=!cyberOn;window.ctxGhostPower();
     if(guideOk&&offOk&&cyberOn)pass++;else fails.push(t.name)}
    else{window.ctxCyberPower();const offOk=!cyberOn;window.ctxCyberPower();
     if(guideOk&&offOk&&cyberOn)pass++;else fails.push(t.name)}}
   catch(e){fails.push(t.name+":"+e.message)}}
  /* inspector mock list render */
  let mockOk=false;try{openTool("WiFi / Bluetooth / NFC / USB Inspector");
   window.__ctxInspectorMock({ok:true,connectedSsid:"HomeWiFi",
    wifi:[{ssid:"HomeWiFi",bssid:"AA:BB:CC:DD:EE:FF",level:-45,percent:90,freq:5180,channel:36,cap:"[WPA2-PSK]",connected:true},
          {ssid:"Neighbor",bssid:"11:22:33:44:55:66",level:-78,percent:40,freq:2437,channel:6,cap:"[WPA3-SAE]",connected:false}],
    bluetooth:[{name:"Headphones",addr:"AA:11:BB:22:CC:33",bonded:true,connected:true,rssi:-52,type:1024},
               {name:"Smart Watch",addr:"DD:44:EE:55:FF:66",bonded:false,connected:false,rssi:-71,type:1792}],
    nfc:"NFC চালু আছে ✅",usb:[]});
   mockOk=$("wifiList").textContent.includes("HomeWiFi")&&$("wifiList").textContent.includes("চ্যানেল 36")&&
    $("btList").textContent.includes("Headphones")&&$("btList").textContent.includes("-52 dBm");
   $("cFilter").value="Neighbor";renderInspectorLists();
   mockOk=mockOk&&$("wifiList").textContent.includes("Neighbor")&&!$("wifiList").textContent.includes("AA:BB:CC");
   $("cFilter").value="";renderInspectorLists()}catch(e){fails.push("inspector-mock:"+e.message)}
  /* logic tests */
  const T=window.__ctxCyberTest;let logic=[];
  try{logic.push("md5:"+(T.md5hex("abc")==="900150983cd24fb0d6963f7d28e17f72"));
   logic.push("sha256:"+((await T.hashBytes(new TextEncoder().encode("abc"),"SHA-256"))===
    "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"));
   const j=T.jwtDecode("eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkNUSCIsImlhdCI6MTUxNjIzOTAyMn0.sig");
   logic.push("jwt:"+(j.payload.name==="CTH"&&j.header.alg==="HS256"));
   logic.push("headers:"+(T.scoreHeaders({"strict-transport-security":"max-age=1","content-security-policy":"default-src 'self'"}).score===45));
   logic.push("url:"+(T.scoreUrl("http://bkash-login-free.xyz/verify").score>=60&&T.scoreUrl("https://example.com").score===0));
   const a=T.analyzeLog("Failed password from 203.0.113.7\nFailed password from 203.0.113.7\nERROR timeout 10.0.0.5");
   logic.push("log:"+(a.topAuth[0][0]==="203.0.113.7"&&a.topAuth[0][1]===2));
   logic.push("pw:"+(T.pwStrength("Abcdef1!xyz9")>=80))}catch(e){logic.push("logic-error:"+e.message)}
  auditMode=false;
  const msg="AUDIT21 pass="+pass+"/"+targets.length+" total="+TOOLS.length+" icons="+icons.size+"/"+TOOLS.length+
   " mock="+(mockOk?"ok":"FAIL")+" logic="+logic.join(",")+" fails="+(fails.join(",")||"none");
  document.body.dataset.audit21=msg;const pre=document.createElement("pre");pre.id="audit21out";pre.textContent=msg;
  document.body.appendChild(pre)},400))}
if(new URLSearchParams(location.search).get("icons21")==="1"){
 window.addEventListener("load",()=>setTimeout(()=>{document.body.innerHTML=
  '<div style="background:#050B16;color:#fff;padding:14px;font-family:sans-serif"><h2>CYBER TOOL X v2.1.0 — '+TOOLS.length+' tools, সাইবার + Ghost + Recorder icons</h2><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px">'
  +TOOLS.filter(t=>CM[t.name]).map(t=>'<div style="text-align:center;font-size:10px">'+cyberIcon(t,64)+"<br>"+esc(t.name)+"</div>").join("")
  +"</div></div>"},250))}
})();
