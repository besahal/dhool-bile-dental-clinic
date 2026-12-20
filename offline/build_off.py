import base64,os,shutil
src='/mnt/project-files/dhool-bile/index.html';s=open(src).read()
out='/tmp/off/DHOOL BILE Offline';shutil.rmtree('/tmp/off',ignore_errors=True);os.makedirs(out+'/files/fonts')
def r(a,b):
    global s
    assert s.count(a)==1,a[:60];s=s.replace(a,b)
r('<link rel="preconnect" href="https://fonts.googleapis.com">\n','')
r('<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">','<link rel="icon" href="files/icon.png"><link href="files/fonts/poppins.css" rel="stylesheet">\n<script src="files/offline-db.js"></script>\n<script src="files/pdf-fonts.js"></script>')
r("a.src='https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js'","a.src='files/jspdf.umd.min.js'")
r("b.src='https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js'","b.src='files/jspdf.plugin.autotable.min.js'")
r("function loadFonts(){if(!fontsP)fontsP=","function loadFonts(){if(!fontsP&&window.__PDF_FONTS)fontsP=Promise.resolve(window.__PDF_FONTS);if(!fontsP)fontsP=")
# offline badge in sidebar brand
r("<div><b>DHOOL BILE</b><small>${esc(c.name)}</small></div></div>","<div><b>DHOOL BILE</b><small>${esc(c.name)}</small><small class=\"offb\">● Offline</small></div></div>")
r("</style>",".offb{display:inline-block!important;margin-top:4px;padding:1px 8px;border-radius:99px;background:rgba(20,179,174,.18);color:#5fe3dd!important;font-size:11px!important;font-weight:600}\n</style>")
s=s.replace('<meta name="claude:search"','<meta name="x-offline" content="1"><meta name="x-search"',1)
open(out+'/DHOOL BILE.html','w').write(s)
shutil.copy('/tmp/p/shim.js',out+'/files/offline-db.js');shutil.copy('/tmp/inst/icon-512.png',out+'/files/icon.png')
shutil.copy('/tmp/npmdl/a/package/dist/jspdf.umd.min.js',out+'/files/')
shutil.copy('/tmp/npmdl/at/package/dist/jspdf.plugin.autotable.min.js',out+'/files/')
css=''
for w in ['400','500','600','700','800']:
    shutil.copy(f'/tmp/npmdl/fp/package/files/poppins-latin-{w}-normal.woff2',out+f'/files/fonts/poppins-{w}.woff2')
    css+="@font-face{font-family:Poppins;font-style:normal;font-weight:%s;font-display:swap;src:url(poppins-%s.woff2) format('woff2')}\n"%(w,w)
open(out+'/files/fonts/poppins.css','w').write(css)
b=[base64.b64encode(open(f'/mnt/project-files/dhool-bile/fonts/poppins-{w}.ttf','rb').read()).decode() for w in ['400','700']]
open(out+'/files/pdf-fonts.js','w').write("window.__PDF_FONTS=['%s','%s'];"%tuple(b))
open(out+'/HOW TO USE.txt','w').write("""DHOOL BILE Dental Clinic - Offline version
==========================================

START
1. Unzip (extract) this folder to the laptop, for example to Documents.
2. Open the folder and double-click "DHOOL BILE.html".
   Use Google Chrome or Microsoft Edge. No internet is needed.
3. The first time, create the Admin account (name and a 6-digit PIN).

MOVE YOUR DATA FROM THE ONLINE VERSION
1. In the online DHOOL BILE, go to Settings > Backup > Download backup.
2. In the offline version, go to Settings > Backup > Restore and choose that file.

IMPORTANT
- Your data is saved inside the browser on THIS laptop only.
- Always use the same browser on the same laptop.
- Do not clear the browser's history/data for files, or the data will be lost.
- Every day: Settings > Download backup, and keep the file on a flash or phone.
- To use on another laptop: copy this folder there, open it, and Restore your latest backup.

------------------------------------------
DHOOL BILE - Nooca aan internetka u baahnayn

1. Fur (extract) faylka, kadib laba-guji "DHOOL BILE.html" (Chrome ama Edge).
2. Markii ugu horreysay, samee akoonka Maamulaha (magac iyo PIN 6 lambar ah).
3. Xogta online-ka: Dejinta > Kayd nuqul > Soo deji nuqulka, kadib halkan Soo celi.
4. Xogtu waxay ku kaydsan tahay laptop-kan oo keliya. Maalin kasta samee nuqul kayd ah.
""")
print('built')
