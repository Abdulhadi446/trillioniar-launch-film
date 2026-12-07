import os, numpy as np, subprocess, glob, wave
from scipy.signal import butter, lfilter, sawtooth
sr=44100;DUR=31;N=int(sr*DUR);t=np.arange(N)/sr
def lp(x,f,o=2):b,a=butter(o,f/(sr/2));return lfilter(b,a,x)
def hp(x,f,o=2):b,a=butter(o,f/(sr/2),'high');return lfilter(b,a,x)
rng=np.random.default_rng(3)
def put(bus,s,at):
    i=int(at*sr)
    if 0<=i<N:bus[i:i+len(s)]+=s[:N-i]
f=os.environ.get('VO','audio_in/voiceover.mp3')
raw=subprocess.run(['ffmpeg','-v','quiet','-i',f,'-af','loudnorm=I=-16:TP=-1.5:LRA=7','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
vo=np.zeros(N);put(vo,np.frombuffer(raw,np.float32),.35)
mus=np.zeros(N);sfx=np.zeros(N)
r_=sum(sawtooth(2*np.pi*q*t) for q in (55,55.3,82.4,110.2,164.9))*.04
sw=np.clip(t/22,0,1);mus+=(lp(r_,260)*(1-sw)+lp(r_,1300)*sw)*np.minimum(1,t/3)*np.minimum(1,(DUR-t)/2.5)
for k,at in enumerate(np.arange(2.9,27.6,.2725)):
    q=[220,261.6,329.6,392,329.6,261.6][k%6]*(2 if (k//12)%2 else 1);tt=np.arange(int(.4*sr))/sr
    put(mus,lp(np.sin(2*np.pi*q*tt)+.3*np.sin(4*np.pi*q*tt),2500)*np.exp(-tt*9)*.05,at)
for at in np.arange(2.9,27.6,.545):
    tt=np.arange(int(.35*sr))/sr;put(mus,np.sin(2*np.pi*(48*tt+55*(1-np.exp(-tt*45))/45))*np.exp(-tt*13)*.3,at)
def hit(at,v=.7):
    tt=np.arange(int(1.8*sr))/sr;put(sfx,(np.sin(2*np.pi*(38*tt+60*(1-np.exp(-tt*25))/25))*np.exp(-tt*2.6)+lp(rng.standard_normal(len(tt)),300)*np.exp(-tt*4)*.6)*v,at)
def riser(at,ln=.8,v=.2):
    tt=np.arange(int(ln*sr))/sr;put(sfx,hp(lp(rng.standard_normal(len(tt)),7000),800)*(tt/ln)**2*v,at)
def tick(at,q,v=.12):
    tt=np.arange(int(.2*sr))/sr;put(sfx,np.sin(2*np.pi*q*tt)*np.exp(-tt*28)*v,at)
def bell(at,v=.16):
    tt=np.arange(int(1.2*sr))/sr;put(sfx,(np.sin(2*np.pi*1318*tt)+.5*np.sin(2*np.pi*1975*tt))*np.exp(-tt*5)*v,at)
hit(.3,.6)
for b in (2.9,6.2,11.6,17.1,24.8):riser(b-.8);hit(b,.8 if b!=24.8 else 1)
for a,q in zip((.35,.95,1.4,2.0),(700,800,880,980)):tick(a,q)
for a,q in zip((6.45,6.95,7.5,8.4),(500,650,800,950)):tick(a,q,.16)
tick(9.2,1300,.15)
for a,q in zip((12.75,13.1,13.75,14.6),(700,820,940,1060)):tick(a,q,.16)
for a in (16.15,16.9,17.4,18.8,21.1,22.85):tick(a,900,.12)
tick(25.2,500,.14);bell(25.3);bell(25.95,.2)
mus+=sum(np.sin(2*np.pi*q*t) for q in (220,277.2,329.6,440))*.04*np.clip((t-17.1)/1.5,0,1)*np.clip((DUR-t)/2.5,0,1)
env=lp(np.abs(vo),6,1);dk=np.clip(env/.05,0,1)
mus*=1-.8*dk;sfx*=1-.65*dk
bed=mus*.9+sfx*.8;bed*=.30/np.abs(bed).max()
mix=np.tanh((vo*.95+bed)*1.05)/1.05
st=np.stack([mix,np.concatenate([np.zeros(int(.01*sr)),mix[:-int(.01*sr)]])*.97],1)
w=wave.open(os.environ.get('WAV','out/audio.wav'),'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(st,-1,1)*32767).astype('<i2').tobytes());w.close()
print('peak',np.abs(st).max())
