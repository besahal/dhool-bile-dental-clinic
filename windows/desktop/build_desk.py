# Builds the DHOOL BILE Windows program (Electron) from the app's index.html, then the NSIS Setup.exe.
import base64,os,shutil,subprocess,sys
B=os.path.dirname(os.path.abspath(__file__));SRC=sys.argv[1];VER=sys.argv[2]
s=open(SRC).read()
def r(a,b):
    global s
    assert s.count(a)==1,a[:60];s=s.replace(a,b)
r('<link rel="preconnect" href="https://fonts.googleapis.com">\n','')
r('<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">','<link href="files/fonts/poppins.css" rel="stylesheet">\n<script src="files/pdf-fonts.js"></script>')
r("a.src='https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js'","a.src='files/jspdf.umd.min.js'")
r("b.src='https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js'","b.src='files/jspdf.plugin.autotable.min.js'")
r("function loadFonts(){if(!fontsP)fontsP=","function loadFonts(){if(!fontsP&&window.__PDF_FONTS)fontsP=Promise.resolve(window.__PDF_FONTS);if(!fontsP)fontsP=")
out=B+'/stage';shutil.rmtree(out,ignore_errors=True)
shutil.copytree(B+'/win',out)
os.rename(out+'/electron.exe',out+'/DHOOL BILE.exe')
shutil.rmtree(out+'/resources/default_app.asar',ignore_errors=True)
if os.path.exists(out+'/resources/default_app.asar'):os.remove(out+'/resources/default_app.asar')
A=out+'/resources/app';os.makedirs(A+'/app/files/fonts')
for f in ['package.json','main.js','preload.js','icon.png']:shutil.copy(B+'/src/'+f,A)
open(A+'/app/index.html','w').write(s)
shutil.copy('/tmp/npmdl/a/package/dist/jspdf.umd.min.js',A+'/app/files/')
shutil.copy('/tmp/npmdl/at/package/dist/jspdf.plugin.autotable.min.js',A+'/app/files/')
css=''
for w in ['400','500','600','700','800']:
    shutil.copy(f'/tmp/npmdl/fp/package/files/poppins-latin-{w}-normal.woff2',A+f'/app/files/fonts/poppins-{w}.woff2')
    css+="@font-face{font-family:Poppins;font-style:normal;font-weight:%s;font-display:swap;src:url(poppins-%s.woff2) format('woff2')}\n"%(w,w)
open(A+'/app/files/fonts/poppins.css','w').write(css)
b=[base64.b64encode(open(f'/mnt/project-files/dhool-bile/fonts/poppins-{w}.ttf','rb').read()).decode() for w in ['400','700']]
open(A+'/app/files/pdf-fonts.js','w').write("window.__PDF_FONTS=['%s','%s'];"%tuple(b))
shutil.copy(B+'/src/dhoolbile.ico',out)
nsi=open(B+'/src/setup.nsi').read().replace('@VER@',VER)
open(B+'/setup.nsi','w').write(nsi)
subprocess.check_call(['makensis','-V2',B+'/setup.nsi'])
print('built')
