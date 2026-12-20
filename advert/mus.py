import numpy as np,wave
sr=44100;D=20.5;t=np.arange(int(sr*D))/sr;out=np.zeros_like(t)
def f(n):return 440*2**((n-69)/12)
chords=[[60,64,67],[55,59,62,67],[57,60,64],[53,57,60,65]]
bl=2.5
for k in range(int(D/bl)+1):
  ch=chords[k%4];s=int(k*bl*sr);e=min(len(t),int((k+1)*bl*sr+sr*0.5))
  tt=t[s:e]-k*bl
  env=np.minimum(1,tt/0.4)*np.exp(-tt*0.35)
  for n in ch: out[s:e]+=0.05*env*(np.sin(2*np.pi*f(n-12)*tt)+0.3*np.sin(2*np.pi*f(n)*tt))
  out[s:e]+=0.09*env*np.sin(2*np.pi*f(ch[0]-24)*tt)
  arp=ch+[ch[1]+12,ch[2]+12,ch[1]+12]
  for j in range(10):
    n=arp[j%len(arp)]+12;st=s+int(j*0.25*sr);en=min(len(t),st+int(sr*0.6))
    if st>=len(t):break
    u=t[st:en]-t[st];out[st:en]+=0.06*np.exp(-u*7)*(np.sin(2*np.pi*f(n)*u)+0.2*np.sin(4*np.pi*f(n)*u))
  # soft kick
  for j in range(5):
    st=s+int(j*0.5*sr);en=min(len(t),st+int(sr*0.25))
    if st>=len(t) or k==0:break
    u=t[st:en]-t[st];out[st:en]+=0.12*np.exp(-u*18)*np.sin(2*np.pi*(55+90*np.exp(-u*30))*u)
fade=np.ones_like(t);n=int(sr*1.5);fade[-n:]=np.linspace(1,0,n);fade[:int(sr*.3)]=np.linspace(0,1,int(sr*.3))
out=out*fade;out=out/np.abs(out).max()*0.8
d=(out*32767).astype(np.int16);w=wave.open('m.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(np.repeat(d,1).tobytes());w.close()
