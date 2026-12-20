import sys
W,H,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
tall=H>W*1.2
ic={
'tooth':'<path d="M7 4c2 0 3 1 5 1s3-1 5-1c3 0 4 3 3.5 6-.4 2.5-1.5 5-2.5 8-.5 1.4-1.8 1.4-2.3 0L14 14c-.6-1.4-1.4-1.4-2 0l-1.7 4c-.5 1.4-1.8 1.4-2.3 0-1-3-2.1-5.5-2.5-8C5 7 4 4 7 4z"/>',
'check':'<path d="M11 4a7 7 0 1 0 4.9 12L21 21" /><circle cx="11" cy="11" r="7"/>',
'clean':'<path d="M12 3l1.8 4.2L18 9l-4.2 1.8L12 15l-1.8-4.2L6 9l4.2-1.8z"/><path d="M19 15l.9 2.1 2.1.9-2.1.9L19 21l-.9-2.1L16 18l2.1-.9z"/>',
'fill':'<path d="M7 4c2 0 3 1 5 1s3-1 5-1c3 0 4 3 3.5 6-.4 2.5-1.5 5-2.5 8-.5 1.4-1.8 1.4-2.3 0L14 14c-.6-1.4-1.4-1.4-2 0l-1.7 4c-.5 1.4-1.8 1.4-2.3 0-1-3-2.1-5.5-2.5-8C5 7 4 4 7 4z"/><circle cx="12" cy="9" r="1.6"/>',
'ext':'<path d="M8 3h8M12 3v5"/><path d="M7 10c2 0 3 .8 5 .8s3-.8 5-.8c2.5 0 3 2.5 2.6 5-.3 2-1.2 4-2 6-.4 1-1.4 1-1.8 0L14 18c-.5-1-1.5-1-2 0l-.8 3c-.4 1-1.4 1-1.8 0-.8-2-1.7-4-2-6C7 12.5 4.5 10 7 10z"/>',
'white':'<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
'kids':'<circle cx="12" cy="12" r="9"/><path d="M8 14c1 1.5 2.4 2.2 4 2.2s3-.7 4-2.2"/><circle cx="9" cy="10" r=".8"/><circle cx="15" cy="10" r=".8"/>',
}
import sys as _s; _s.path.insert(0,'/tmp/icons'); from icons import ICONS; ic.update(ICONS); svcs=[(x,x) for x in ICONS]
def icon(k): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ic[k]}</svg>'
items=''.join(f'<div class="s"><div class="i">{icon(k)}</div><span>{t}</span></div>' for k,t in svcs)
u=W/1080
css=f"""
@font-face{{font-family:P;src:url(poppins-400.ttf);font-weight:400}}
@font-face{{font-family:P;src:url(poppins-700.ttf);font-weight:700}}
*{{margin:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{font-family:P,sans-serif;background:#f4fbfb;position:relative;color:#0d3568}}
.top{{position:absolute;left:0;right:0;top:0;height:{(H*0.40 if tall else H*0.45):.0f}px;background:#fff;
 display:flex;flex-direction:column;align-items:center;justify-content:center;padding-top:{24*u:.0f}px}}
.top img{{height:{(310 if tall else 280)*u:.0f}px}}
.tag{{margin-top:{(26 if tall else 14)*u:.0f}px;font-size:{(46 if tall else 40)*u:.0f}px;font-weight:700;letter-spacing:.5px;text-align:center;line-height:1.2}}
.tag b{{color:#14b3ae}}
.sub{{font-size:{(26 if tall else 22)*u:.0f}px;color:#5b6f8a;margin-top:{6*u:.0f}px}}
.panel{{position:absolute;left:0;right:0;bottom:0;top:{(H*0.40 if tall else H*0.45):.0f}px;
 background:linear-gradient(150deg,#0d3568 0%,#0b2a52 55%,#0e6f86 100%);color:#fff;
 border-radius:{70*u:.0f}px {70*u:.0f}px 0 0;padding:{(60 if tall else 44)*u:.0f}px {70*u:.0f}px 0;overflow:hidden}}
.panel:before{{content:"";position:absolute;right:{-160*u:.0f}px;top:{-160*u:.0f}px;width:{460*u:.0f}px;height:{460*u:.0f}px;border-radius:50%;border:{40*u:.0f}px solid rgba(20,179,174,.18)}}
.h{{font-size:{(30 if tall else 24)*u:.0f}px;letter-spacing:{6*u:.0f}px;color:#5fe0da;font-weight:700;margin-bottom:{(30 if tall else 20)*u:.0f}px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:{(24 if tall else 12)*u:.0f}px {30*u:.0f}px;position:relative}}
.s{{display:flex;align-items:center;gap:{18*u:.0f}px;font-size:{(31 if tall else 25)*u:.0f}px;font-weight:700;line-height:1.15}}
.i{{flex:none;width:{(68 if tall else 50)*u:.0f}px;height:{(68 if tall else 50)*u:.0f}px;border-radius:{20*u:.0f}px;background:#14b3ae;color:#fff;display:flex;align-items:center;justify-content:center}}
.i svg{{width:68%;height:68%}}
.cta{{position:absolute;left:{70*u:.0f}px;right:{70*u:.0f}px;bottom:{(150 if tall else 34)*u:.0f}px;background:#fff;border-radius:{(34 if tall else 28)*u:.0f}px;
 display:flex;align-items:center;justify-content:space-between;padding:{(30 if tall else 14)*u:.0f}px {38*u:.0f}px;color:#0d3568;box-shadow:0 {12*u:.0f}px {40*u:.0f}px rgba(0,0,0,.25)}}
.cta .l{{font-size:{(26 if tall else 22)*u:.0f}px;color:#5b6f8a}}
.cta .l b{{display:block;font-size:{(40 if tall else 36)*u:.0f}px;color:#0d3568;line-height:1.15}}
.cta .ph{{background:#14b3ae;color:#fff;border-radius:{60*u:.0f}px;padding:{(20 if tall else 10)*u:.0f}px {34*u:.0f}px;font-size:{(32 if tall else 27)*u:.0f}px;font-weight:700;display:flex;align-items:center;gap:{12*u:.0f}px;white-space:nowrap}}
.nums{{line-height:1.2}}
.cta .ph svg{{width:{(36 if tall else 30)*u:.0f}px;height:{(36 if tall else 30)*u:.0f}px}}
.foot{{position:absolute;left:{70*u:.0f}px;right:{70*u:.0f}px;bottom:{(50 if tall else 0)*u:.0f}px;display:{'flex' if tall else 'none'};justify-content:center;font-size:{28*u:.0f}px;color:#cfe9ee}}
.foot span{{display:flex;align-items:center;gap:{10*u:.0f}px}}
.foot svg{{width:{30*u:.0f}px;height:{30*u:.0f}px;color:#5fe0da}}
.promo{{display:{'block' if tall else 'none'};margin-top:{50*u:.0f}px;position:relative;text-align:center;font-size:{30*u:.0f}px;color:#cfe9ee}}
.promo b{{display:block;color:#fff;font-size:{52*u:.0f}px;line-height:1.2;margin-bottom:{8*u:.0f}px}}
.promo b em{{font-style:normal;color:#5fe0da}}
"""
phone='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
pin='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
clock='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
html=f"""<!doctype html><html><head><meta charset=utf-8><style>{css}</style></head><body>
<div class="top"><img src="logo-final-full.png"><div class="tag">Dhoolla-caddeyn <b>qurux badan</b></div>
<div class="sub">{"Adeeg tayo leh oo qoyska oo dhan ah" if tall else "📍 Suuqa Xoolaha, ka soo horjeedka Maqaayada Rugsan"}</div></div>
<div class="panel"><div class="h">ADEEGYADEENA</div><div class="grid">{items}</div>
<div class="promo"><b>Ballanso <em>maanta!</em></b>Rug nadiif ah &bull; Adeeg tayo leh &bull; Qiimo macquul ah</div>
<div class="cta"><div class="l">Ballanso hadda<b>Wac ama WhatsApp</b></div><div class="ph">{phone}<div class="nums">618113788<br>613110784</div></div></div>
<div class="foot"><span>{pin}Suuqa Xoolaha, ka soo horjeedka Maqaayada Rugsan</span></div>
</div></body></html>"""
open(out,'w').write(html)
