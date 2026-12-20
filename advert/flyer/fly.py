import sys
sys.path.insert(0,'/tmp/icons'); from icons import ICONS
W,H=1240,1754
PH='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
WA='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'
PIN='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
base=f"""@font-face{{font-family:P;src:url(poppins-400.ttf);font-weight:400}}
@font-face{{font-family:P;src:url(poppins-700.ttf);font-weight:700}}
*{{margin:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;font-family:P,sans-serif;color:#0d3568}}
svg{{display:block}}"""
front=f"""<!doctype html><html><head><meta charset=utf-8><style>{base}
.bg{{position:absolute;inset:0;background:url(p1.jpg) center 30%/cover}}
.fade{{position:absolute;left:0;right:0;bottom:0;height:820px;background:linear-gradient(180deg,rgba(11,31,63,0) 0%,rgba(11,31,63,.75) 30%,#0b1f3f 62%)}}
.logo{{position:absolute;top:60px;left:50%;transform:translateX(-50%);background:#fff;border-radius:44px;padding:30px 46px;box-shadow:0 20px 50px rgba(11,31,63,.25)}}
.logo img{{height:250px;display:block}}
.txt{{position:absolute;left:80px;right:80px;bottom:90px;color:#fff;text-align:center}}
h1{{font-size:96px;line-height:1.05;font-weight:700}}
h1 b{{color:#3fd6cf}}
.tl{{font-size:40px;margin-top:18px;color:#d7eef0}}
.ph{{margin:44px auto 0;display:inline-flex;align-items:center;gap:22px;background:#14b3ae;border-radius:90px;padding:24px 50px;font-size:54px;font-weight:700;color:#fff;box-shadow:0 14px 40px rgba(0,0,0,.35)}}
.ph svg{{width:54px;height:54px}}
.loc{{margin-top:34px;font-size:32px;color:#d7eef0;display:flex;justify-content:center;align-items:center;gap:12px}}
.loc svg{{width:36px;height:36px;color:#3fd6cf}}
</style></head><body><div class=bg></div><div class=fade></div>
<div class=logo><img src=logo-final-full.png></div>
<div class=txt><h1>Dhoolla-caddeyn<br><b>qurux badan</b></h1><div class=tl>Adeeg tayo leh oo qoyska oo dhan ah</div>
<div class=ph>{WA}618113788 &nbsp;/&nbsp; 613110784</div>
<div class=loc>{PIN}Suuqa Xoolaha, ka soo horjeedka Maqaayada Rugsan</div></div></body></html>"""
cards=''.join(f'<div class=c><div class=i><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{v}</svg></div><span>{k}</span></div>' for k,v in ICONS.items())
back=f"""<!doctype html><html><head><meta charset=utf-8><style>{base}
body{{background:#f3f9fa}}
.top{{position:absolute;left:0;right:0;top:0;height:560px;background:url(p2.jpg) center/cover;border-radius:0 0 90px 90px;overflow:hidden}}
.top:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,31,63,0) 55%,rgba(11,31,63,.55))}}
.badge{{position:absolute;top:500px;left:50%;transform:translateX(-50%);background:#fff;border-radius:34px;padding:16px 34px;box-shadow:0 14px 40px rgba(11,31,63,.18);z-index:2}}
.badge img{{height:120px;display:block}}
.h{{position:absolute;top:670px;left:0;right:0;text-align:center}}
.h small{{display:block;font-size:28px;letter-spacing:12px;color:#14b3ae;font-weight:700}}
.h b{{font-size:58px}}
.g{{position:absolute;top:800px;left:70px;right:70px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}}
.c{{background:#fff;border-radius:28px;padding:20px 12px 18px;min-height:190px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;box-shadow:0 8px 24px rgba(13,53,104,.08);border:2px solid #e3f1f2}}
.i{{width:78px;height:78px;border-radius:26px;background:linear-gradient(135deg,#14b3ae,#0d8f96);margin:0 auto 12px;display:flex;align-items:center;justify-content:center}}
.i svg{{width:50px;height:50px}}
.c span{{font-size:29px;font-weight:700;line-height:1.15;display:block}}
.f{{position:absolute;left:0;right:0;bottom:0;height:260px;background:linear-gradient(150deg,#0d3568,#0b2a52 60%,#0e6f86);color:#fff;border-radius:90px 90px 0 0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px}}
.f .ph{{display:flex;align-items:center;gap:20px;font-size:56px;font-weight:700}}
.f .ph svg{{width:56px;height:56px;color:#3fd6cf}}
.f .l{{font-size:30px;color:#cfe9ee;display:flex;align-items:center;gap:12px}}
.f .l svg{{width:34px;height:34px;color:#3fd6cf}}
.f .t{{font-size:28px;color:#3fd6cf;font-weight:700}}
</style></head><body><div class=top></div><div class=badge><img src=logo-final-full.png></div>
<div class=h><small>ADEEGYADEENA</small><b>Adeeg tayo leh</b></div><div class=g>{cards}</div>
<div class=f><div class=t>Wac ama WhatsApp</div><div class=ph>{PH}618113788 &nbsp;/&nbsp; 613110784</div><div class=l>{PIN}Suuqa Xoolaha, ka soo horjeedka Maqaayada Rugsan</div></div></body></html>"""
open('front.html','w').write(front);open('back.html','w').write(back)
