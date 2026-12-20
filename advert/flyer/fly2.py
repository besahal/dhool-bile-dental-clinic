import sys
sys.path.insert(0,'/tmp/icons'); from icons import ICONS
W=1240; H=int(sys.argv[1]); tag=sys.argv[2]
PH='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
WA='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'
PIN='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
ff=''.join(f"@font-face{{font-family:{n};src:url(f/{fn}.woff2);font-weight:{w};font-style:{st}}}" for n,fn,w,st in [
 ('M','montserrat-latin-600-normal',600,'normal'),('M','montserrat-latin-700-normal',700,'normal'),('M','montserrat-latin-800-normal',800,'normal'),
 ('I','inter-latin-400-normal',400,'normal'),('I','inter-latin-500-normal',500,'normal'),('I','inter-latin-600-normal',600,'normal'),
 ('PF','playfair-display-latin-600-italic',600,'italic'),('PF','playfair-display-latin-700-italic',700,'italic')])
base=f"""{ff}*{{margin:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;font-family:I,sans-serif;color:#0d3568;-webkit-font-smoothing:antialiased}}svg{{display:block}}
.M{{font-family:M}}"""
front=f"""<!doctype html><html><head><meta charset=utf-8><style>{base}
.bg{{position:absolute;inset:0;background:url(p1.jpg) center 22%/cover}}
.fade{{position:absolute;left:0;right:0;bottom:0;height:{int(H*.47)}px;background:linear-gradient(180deg,rgba(11,31,63,0) 0%,rgba(11,31,63,.78) 32%,#0b1f3f 64%)}}
.logo{{position:absolute;top:56px;left:50%;transform:translateX(-50%);background:#fff;border-radius:40px;padding:28px 44px;box-shadow:0 20px 50px rgba(11,31,63,.25)}}
.logo img{{height:{230 if H<1700 else 250}px;display:block}}
.txt{{position:absolute;left:80px;right:80px;bottom:80px;color:#fff;text-align:center}}
.kick{{font-family:M;font-weight:700;font-size:24px;letter-spacing:9px;color:#3fd6cf;margin-bottom:18px}}
h1{{font-family:M;font-weight:800;font-size:{84 if H<1700 else 92}px;line-height:1;letter-spacing:-1.5px}}
h1 em{{display:block;font-family:PF;font-style:italic;font-weight:700;color:#3fd6cf;letter-spacing:0;font-size:1.12em;line-height:1.05;margin-top:6px}}
.rule{{width:120px;height:4px;border-radius:4px;background:#3fd6cf;margin:28px auto 22px}}
.tl{{font-size:34px;font-weight:500;color:#e3f3f4;letter-spacing:.2px}}
.ph{{margin:40px auto 0;display:inline-flex;align-items:center;gap:22px;background:#14b3ae;border-radius:90px;padding:22px 50px;font-family:M;font-size:50px;font-weight:700;letter-spacing:.5px;color:#fff;box-shadow:0 14px 40px rgba(0,0,0,.35)}}
.ph svg{{width:50px;height:50px}}
.loc{{margin-top:30px;font-size:29px;font-weight:500;color:#d7eef0;display:flex;justify-content:center;align-items:center;gap:12px}}
.loc svg{{width:34px;height:34px;color:#3fd6cf}}
</style></head><body><div class=bg></div><div class=fade></div>
<div class=logo><img src=logo-final-full.png></div>
<div class=txt><h1>Dhoolla-caddeyn<em>qurux badan</em></h1><div class=rule></div><div class=tl>Adeeg tayo leh oo qoyska oo dhan ah</div>
<div class=ph>{WA}618113788 &nbsp;/&nbsp; 613110784</div>
<div class=loc>{PIN}Suuqa Xoolaha, ka soo horjeedka Maqaayada Rugsan</div></div></body></html>"""
cards=''.join(f'<div class=c><div class=i><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{v}</svg></div><span>{k}</span></div>' for k,v in ICONS.items())
ph=int(H*.31)
back=f"""<!doctype html><html><head><meta charset=utf-8><style>{base}
body{{background:#f3f9fa;display:flex;flex-direction:column}}
.top{{flex:none;height:{ph}px;background:url(p2.jpg) center 30%/cover;border-radius:0 0 80px 80px;position:relative}}
.badge{{flex:none;align-self:center;margin-top:-62px;background:#fff;border-radius:30px;padding:14px 32px;box-shadow:0 14px 40px rgba(11,31,63,.18);position:relative}}
.badge img{{height:{100 if H<1700 else 112}px;display:block}}
.h{{text-align:center;margin-top:{22 if H<1700 else 34}px}}
.h small{{display:block;font-family:M;font-size:24px;letter-spacing:10px;color:#14b3ae;font-weight:700}}
.h b{{display:block;font-family:M;font-weight:800;font-size:52px;letter-spacing:-.8px;margin-top:6px}}
.h b em{{font-family:PF;font-style:italic;font-weight:700;color:#14b3ae;letter-spacing:0;font-size:1.08em}}
.mid{{flex:1;display:flex;align-items:center;padding:0 70px}}
.g{{width:100%;display:grid;grid-template-columns:repeat(3,1fr);gap:{16 if H<1700 else 20}px}}
.c{{background:#fff;border-radius:26px;padding:18px 10px;min-height:{170 if H<1700 else 190}px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;box-shadow:0 8px 24px rgba(13,53,104,.07);border:1.5px solid #e1eff1}}
.i{{width:84px;height:84px;border-radius:22px;background:linear-gradient(135deg,#14b3ae,#0d8f96);margin-bottom:12px;display:flex;align-items:center;justify-content:center}}
.i svg{{width:52px;height:52px}}
.c span{{font-family:M;font-size:29px;font-weight:700;line-height:1.2;letter-spacing:-.2px}}
.f{{flex:none;height:{230 if H<1700 else 260}px;background:linear-gradient(150deg,#0d3568,#0b2a52 60%,#0e6f86);color:#fff;border-radius:80px 80px 0 0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px}}
.f .t{{font-family:M;font-size:22px;letter-spacing:6px;color:#3fd6cf;font-weight:700}}
.f .ph{{display:flex;align-items:center;gap:20px;font-family:M;font-size:52px;font-weight:800;letter-spacing:.5px}}
.f .ph svg{{width:50px;height:50px;color:#3fd6cf}}
.f .l{{font-size:28px;font-weight:500;color:#cfe9ee;display:flex;align-items:center;gap:12px}}
.f .l svg{{width:32px;height:32px;color:#3fd6cf}}
</style></head><body><div class=top></div><div class=badge><img src=logo-final-full.png></div>
<div class=h><small>ADEEGYADEENA</small><b>Adeeg <em>tayo leh</em></b></div><div class=mid><div class=g>{cards}</div></div>
<div class=f><div class=t>WAC AMA WHATSAPP</div><div class=ph>{PH}618113788 &nbsp;/&nbsp; 613110784</div><div class=l>{PIN}Suuqa Xoolaha, ka soo horjeedka Maqaayada Rugsan</div></div></body></html>"""
open(f'front-{tag}.html','w').write(front);open(f'back-{tag}.html','w').write(back)
