import pathlib, re
root=pathlib.Path(__file__).parent
html_p=root/'index.html'; asset_p=root/'android/app/src/main/assets/index.html'
gradle_p=root/'android/app/build.gradle'
kt_p=root/'android/app/src/main/java/com/cyberteamhelp/swissarmy/MainActivity.kt'
readme_p=root/'README.md'
html=html_p.read_text(encoding='utf-8')
assert 'v1.8.1' in html and 'compact-glass-nav' not in html

# Small colourful icon above each short label.
old="""tabs.innerHTML=cats.map(c=>`<button data-cat="${c}" onclick="setCat('${c}')">${({'মাপজোক':'মাপ','অ্যাডভান্সড':'অ্যাডভা.','Settings':'সেটিংস'}[c]||c)}</button>`).join('');"""
new="""tabs.innerHTML=cats.map(c=>`<button data-cat="${c}" onclick="setCat('${c}')"><span class="navIco">${({'সব':'✦','সেন্সর':'◎','সিগন্যাল':'📶','আওয়াজ':'🎧','মাপজোক':'📏','ক্যামেরা':'📷','হিসাব':'🧮','অন্যান্য':'🧩','অ্যাডভান্সড':'🚀','Settings':'⚙️'}[c]||'•')}</span><span class="navLbl">${({'মাপজোক':'মাপ','অ্যাডভান্সড':'অ্যাডভা.','Settings':'সেটিংস'}[c]||c)}</span></button>`).join('');"""
assert old in html
html=html.replace(old,new,1)

css=r'''
/* CYBER TOOL X v1.8.2 compact-glass-nav: smaller, colourful glow, live sheen */
main{padding-bottom:calc(126px + env(safe-area-inset-bottom))!important}
.tabs{left:8px!important;right:8px!important;bottom:calc(7px + env(safe-area-inset-bottom))!important;width:auto!important;max-width:760px;margin:0 auto;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:5px;overflow:hidden;padding:7px!important;border:1px solid rgba(0,229,255,.38);border-radius:22px;background:linear-gradient(145deg,rgba(20,42,82,.58),rgba(5,11,22,.68) 55%,rgba(55,18,86,.52));backdrop-filter:blur(18px) saturate(1.55);-webkit-backdrop-filter:blur(18px) saturate(1.55);box-shadow:0 10px 30px rgba(0,0,0,.48),0 0 22px rgba(0,229,255,.16),inset 0 1px 0 rgba(255,255,255,.22);isolation:isolate}
.tabs::before{content:"";position:absolute;inset:0;z-index:0;pointer-events:none;background:linear-gradient(115deg,transparent 18%,rgba(255,255,255,.13) 42%,transparent 62%);transform:translateX(-120%);animation:navSheen 4.8s ease-in-out infinite}
.tabs::after{content:"";position:absolute;left:12%;right:12%;top:0;height:1px;z-index:0;background:linear-gradient(90deg,transparent,#00E5FF,#A78BFA,#FF4FD8,transparent);opacity:.85;animation:navGlowLine 2.6s ease-in-out infinite alternate}
@keyframes navSheen{0%,58%{transform:translateX(-120%)}88%,100%{transform:translateX(120%)}}
@keyframes navGlowLine{from{opacity:.35;filter:blur(.2px)}to{opacity:1;filter:blur(.7px)}}
.tabs button{position:relative;z-index:1;width:100%;min-width:0;min-height:42px!important;height:42px;padding:3px 1px!important;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0;border-radius:15px;border:1px solid color-mix(in srgb,var(--nc,#00E5FF) 48%,transparent);background:linear-gradient(160deg,rgba(255,255,255,.13),rgba(255,255,255,.035) 48%,rgba(0,0,0,.16));color:#EAF7FF;font-size:12.5px!important;line-height:1.05;font-weight:750;letter-spacing:0;white-space:nowrap;overflow:hidden;text-overflow:clip;box-shadow:inset 0 1px 0 rgba(255,255,255,.18),0 3px 10px rgba(0,0,0,.22);transition:transform .16s ease,box-shadow .16s ease,background .16s ease}
.tabs button:nth-child(1){--nc:#00E5FF}.tabs button:nth-child(2){--nc:#34F5A5}.tabs button:nth-child(3){--nc:#38BDF8}.tabs button:nth-child(4){--nc:#C084FC}.tabs button:nth-child(5){--nc:#FBBF24}.tabs button:nth-child(6){--nc:#FF4FD8}.tabs button:nth-child(7){--nc:#60A5FA}.tabs button:nth-child(8){--nc:#2DD4BF}.tabs button:nth-child(9){--nc:#FB7185}.tabs button:nth-child(10){--nc:#A78BFA}
.tabs .navIco{display:block;height:16px;font-size:13px;line-height:16px;color:var(--nc);text-shadow:0 0 8px var(--nc);filter:drop-shadow(0 0 4px color-mix(in srgb,var(--nc) 70%,transparent))}
.tabs .navLbl{display:block;max-width:100%;overflow:hidden;text-overflow:clip}
.tabs button:hover,.tabs button:focus-visible{font-size:12.5px!important;transform:translateY(-2px);outline:none;box-shadow:inset 0 1px 0 rgba(255,255,255,.28),0 0 15px color-mix(in srgb,var(--nc) 62%,transparent)}
.tabs button:active{transform:scale(.96)}
.tabs .on{font-size:12.5px!important;color:#03111F;background:linear-gradient(145deg,color-mix(in srgb,var(--nc) 72%,white),var(--nc) 58%,color-mix(in srgb,var(--nc) 72%,#1677FF));border-color:rgba(255,255,255,.65);box-shadow:0 0 17px color-mix(in srgb,var(--nc) 72%,transparent),inset 0 1px 0 rgba(255,255,255,.65)}
.tabs .on .navIco{color:#03111F;text-shadow:none;animation:navBob 1.15s ease-in-out infinite alternate}
.tabs .on::after{content:"";position:absolute;bottom:2px;width:4px;height:4px;border-radius:50%;background:#fff;box-shadow:0 0 7px #fff;animation:navPulse .9s ease-in-out infinite alternate}
@keyframes navBob{from{transform:translateY(0) scale(1)}to{transform:translateY(-1.5px) scale(1.1)}}
@keyframes navPulse{from{opacity:.45;transform:scale(.75)}to{opacity:1;transform:scale(1.25)}}
@media (min-width:700px){.tabs{grid-template-columns:repeat(10,minmax(0,1fr));max-width:980px;border-radius:22px}main{padding-bottom:calc(82px + env(safe-area-inset-bottom))!important}}
@media (prefers-reduced-motion:reduce){.tabs::before,.tabs::after,.tabs .on .navIco,.tabs .on::after{animation:none!important}}
'''
html=html.replace('</style>',css+'</style>',1)
html=html.replace('1.8.1','1.8.2')
html += '\n<!-- CYBER TOOL X v1.8.2 compact-glass-nav -->\n'
html_p.write_text(html,encoding='utf-8'); asset_p.write_text(html,encoding='utf-8')

g=gradle_p.read_text(); assert 'versionCode 11' in g and "versionName '1.8.1'" in g
gradle_p.write_text(g.replace('versionCode 11','versionCode 12').replace("versionName '1.8.1'","versionName '1.8.2'"))
kt=kt_p.read_text(); assert '1.8.1' in kt; kt_p.write_text(kt.replace('1.8.1','1.8.2'))
r=readme_p.read_text(encoding='utf-8'); r=re.sub(r'Version: [0-9.]+','Version: 1.8.2',r,count=1)
if 'compact glass bottom navigation' not in r:
    r+='\nv1.8.2: compact glass bottom navigation — smaller two-row colourful glow buttons with tiny icons, live sheen/pulse animation, no oversized bar.\n'
readme_p.write_text(r,encoding='utf-8')
print('v1.8.2',len(html))
