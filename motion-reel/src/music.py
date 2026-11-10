import numpy as np, wave
SR=44100; D=45.0; N=int(SR*D); t=np.arange(N)/SR
out=np.zeros((N,2))
rng=np.random.default_rng(7)
def add(sig,start,gain=1.0,pan=0.0):
    i=int(start*SR); n=min(len(sig),N-i)
    if n<=0: return
    l=np.cos((pan+1)*np.pi/4); r=np.sin((pan+1)*np.pi/4)
    out[i:i+n,0]+=sig[:n]*gain*l*1.41; out[i:i+n,1]+=sig[:n]*gain*r*1.41
def env(n,a,d):
    e=np.ones(n); na=int(a*SR); e[:na]=np.linspace(0,1,na) if na>0 else 1
    e*=np.exp(-np.arange(n)/SR/d); return e
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR); y=np.zeros_like(x); s=0.0
    # vectorized-ish one pole via scipy-free loop in chunks
    from itertools import accumulate
    y=np.array(list(accumulate(x*(1-a),lambda p,v:p*a+v)))
    return y
def hp(x,fc): return x-lp(x,fc)
mtof=lambda m:440*2**((m-69)/12)
# chords (bar = 2s, grid starts at t=1): Dmaj9, Bm9, Gmaj7, A6/9
chords=[[50,57,61,64,66],[47,54,57,61,62],[43,50,54,57,62],[45,52,57,59,66]]
roots=[38,35,31,33]
# pad: whole track
pad=np.zeros(N)
for bar in range(-1,23):
    st=1+bar*2; c=chords[bar%4]
    n=int(2.6*SR); tt=np.arange(n)/SR
    sig=np.zeros(n)
    for m in c:
        f=mtof(m+12)
        for det in (-0.12,0.12):
            ph=2*np.pi*f*(1+det/100)*tt
            sig+=np.sin(ph)+0.3*np.sin(2*ph)+0.12*np.sin(3*ph)
    e=np.minimum(1,tt/0.35)*np.minimum(1,np.maximum(0,(2.6-tt)/0.6))
    i=int(max(st,0)*SR); s0=int(max(0,-st)*SR)
    seg=(sig*e)[s0:]; k=min(len(seg),N-i); pad[i:i+k]+=seg[:k]
pad=lp(pad,2200)*0.035
# sidechain from kicks
beats=np.arange(3,42.01,0.5)
sc=np.ones(N)
for b in beats:
    i=int(b*SR); n=int(0.4*SR); k=min(n,N-i); sc[i:i+k]=np.minimum(sc[i:i+k],1-0.55*np.exp(-np.arange(k)/SR/0.12))
add(pad*sc,0,1.0)
# kick
def kick():
    n=int(0.45*SR); tt=np.arange(n)/SR
    f=48+110*np.exp(-tt/0.035); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-tt/0.16)+0.15*rng.standard_normal(n)*np.exp(-tt/0.004)
K=kick()
for b in beats: add(K,b,0.75)
# clap on 2&4 (every 1s offset .5 from bar start -> beats at 3.5,4.5..)
def clap():
    n=int(0.35*SR); tt=np.arange(n)/SR; nz=hp(rng.standard_normal(n),900)
    e=sum(np.exp(-np.maximum(0,tt-d)/0.012)*(tt>=d) for d in (0,0.012,0.024))+0.6*np.exp(-tt/0.12)
    return nz*e*0.3
CL=clap()
for b in np.arange(3.5,42,1.0): add(CL,b,0.32,0.1)
# hats offbeat 8ths + 16th ghost
def hat(d=0.04):
    n=int(0.2*SR); tt=np.arange(n)/SR; return hp(rng.standard_normal(n),7000)*np.exp(-tt/d)
H1=hat(); H2=hat(0.015)
for b in np.arange(3.25,42,0.5): add(H1,b,0.12,0.3)
for b in np.arange(11,42,0.25): add(H2,b,0.05,-0.3)
# bass
for i,b in enumerate(np.arange(3,42,0.5)):
    bar=int((b-1)//2); m=roots[bar%4]; n=int(0.48*SR); tt=np.arange(n)/SR
    f=mtof(m); s=np.sin(2*np.pi*f*tt)+0.25*np.sin(4*np.pi*f*tt)
    if (b*2)%2==1: add(s*np.minimum(1,tt/0.01)*np.exp(-tt/0.25),b,0.22)
    else: add(s*np.minimum(1,tt/0.01)*np.exp(-tt/0.35),b+0.25,0.16)
# pluck arp 16ths during families & boutique
def pluck(m,d=0.18):
    n=int(0.4*SR); tt=np.arange(n)/SR; f=mtof(m)
    return (np.sin(2*np.pi*f*tt)+0.5*np.sin(4*np.pi*f*tt)*np.exp(-tt/0.05))*np.exp(-tt/d)
for j,b in enumerate(np.arange(11,42,0.25)):
    bar=int((b-1)//2); c=chords[bar%4]; m=c[[0,2,4,3,1,3,2,4][j%8]]+24
    add(pluck(m),b,0.06,0.4*np.sin(j))
# bell motif at logo reveals
def bell(m,d=1.6):
    n=int(2.5*SR); tt=np.arange(n)/SR; f=mtof(m)
    return (np.sin(2*np.pi*f*tt)+0.4*np.sin(2*np.pi*f*2.76*tt)*np.exp(-tt/0.4)+0.2*np.sin(2*np.pi*f*5.4*tt)*np.exp(-tt/0.15))*np.exp(-tt/d)
for k,(m,s) in enumerate([(78,0.7),(81,1.0),(85,1.3),(86,1.6)]): add(bell(m),s,0.07,-0.3+0.2*k)
for k,(m,s) in enumerate([(74,42.5),(78,42.8),(81,43.1),(86,43.4),(90,43.7)]): add(bell(m,2.0),s,0.06,-0.3+0.15*k)
# drop "plip" at 0.7
n=int(0.3*SR); tt=np.arange(n)/SR; add(np.sin(2*np.pi*np.cumsum(900-600*np.exp(-tt/0.02)+400*tt)/SR)*np.exp(-tt/0.06),0.68,0.25)
# whooshes into each cut
def whoosh(L):
    n=int(L*SR); tt=np.arange(n)/SR; nz=rng.standard_normal(n)
    x=np.zeros(n); fcs=np.linspace(300,6000,n)**1
    # crude sweep: blend lp at multiple cutoffs
    a=lp(nz,400); b=lp(nz,2500); c=hp(nz,3000)
    w=tt/L; sig=a*(1-w)+b*w+c*w**3*0.5
    return sig*(w**2)*np.exp(-(1-w)*0)*1.0
for cut in (7,11,17,21,24,27,31.5,35.5,38.5,40.6,42.1):
    add(whoosh(0.6),cut-0.6,0.22,0)
# riser into 3s
n=int(2.0*SR); tt=np.arange(n)/SR; w=tt/2.0
ris=hp(rng.standard_normal(n),1500)*w**2*0.4+np.sin(2*np.pi*np.cumsum(200+800*w**2)/SR)*w**3*0.25
add(ris,1.0,0.35)
# impacts
def impact():
    n=int(2.5*SR); tt=np.arange(n)/SR
    f=35+60*np.exp(-tt/0.08); s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt/0.7)
    return s+lp(rng.standard_normal(n),900)*np.exp(-tt/0.25)*0.6
IM=impact()
add(IM,3.0,0.55); add(IM,42.1,0.5)
for c in (11,17,21,24,27,31.5,35.5,38.5,40.6): add(IM[:int(0.8*SR)]*np.exp(-np.arange(int(0.8*SR))/SR/0.2),c,0.3)
def tick(f=2400,d=0.02):
    n=int(0.12*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.4*hp(rng.standard_normal(n),4000))*np.exp(-tt/d)
for j in range(6): add(tick(),35.5+j*0.5-0.06,0.22,0.2)
for i in range(6): add(tick(3200,0.012),24.9+i*0.26,0.10,-0.2)
add(tick(),26.92,0.22,0.3)
# simple stereo reverb via FFT convolution
def reverb(x,L=2.2,seed=1):
    r=np.random.default_rng(seed); n=int(L*SR); tt=np.arange(n)/SR
    ir=r.standard_normal(n)*np.exp(-tt/0.55); ir[:int(0.015*SR)]=0; ir/=np.sqrt((ir**2).sum())
    m=len(x)+n; F=1<<int(np.ceil(np.log2(m)))
    return np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(ir,F),F)[:len(x)]
wet=np.stack([reverb(out[:,0],seed=1),reverb(out[:,1],seed=2)],1)
mix=out+wet*0.35
# fades & master
mix[:int(0.05*SR)]*=np.linspace(0,1,int(0.05*SR))[:,None]
fo=int(1.2*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]**1.5
mix/=np.max(np.abs(mix))/0.95
mix=np.tanh(mix*1.4)/np.tanh(1.4)
mix*=0.89
d=(mix*32767).astype(np.int16)
with wave.open('music.wav','wb') as f:
    f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes(d.tobytes())
print('ok')
