#!/usr/bin/env python3
"""Original synthesized SFX (no samples). Usage: make_sfx.py OUTDIR"""
import sys,os,wave,numpy as np
R=48000; rng=np.random.default_rng(1); out=sys.argv[1] if len(sys.argv)>1 else 'sfx'; os.makedirs(out,exist_ok=True)
def t(d): return np.arange(int(R*d))/R
def sweep(f): return np.sin(2*np.pi*np.cumsum(f)/R)
def noise(n,k=1): return np.convolve(rng.uniform(-1,1,n),np.ones(k)/k,'same')
def env(x,a=.005,p=2):
    n=len(x); e=(1-np.arange(n)/n)**p; m=max(1,int(a*R)); e[:m]*=np.linspace(0,1,m); return x*e
def save(name,x,peak=.7):
    if name not in('whoosh','pop','buzz','crickets'):  # short room echo
        x=np.concatenate([x,np.zeros(int(.25*R))]); d=x.copy()
        for ms,g in((29,.22),(53,.15),(97,.09)):
            m=int(R*ms/1000); x[m:]+=g*d[:-m]
    x=np.tanh(1.6*x/np.abs(x).max()); x=x/np.abs(x).max()*peak
    with wave.open(f'{out}/{name}.wav','wb') as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes())
x=t(.22); save('whoosh',noise(len(x),12)*np.sin(np.pi*x/.22)**2,.4)
x=t(.9); save('boom',env(sweep(90*np.exp(-3*x)+30)+.4*noise(len(x),200),p=3),.9)
x=t(.55); save('boing',env(sweep(220+180*x+90*np.sin(2*np.pi*14*x)*np.exp(-3*x))))
x=t(.09); save('pop',env(sweep(400+6000*x),p=2))
x=t(.8); save('ding',env(np.sin(2*np.pi*1320*x)+.5*np.sin(2*np.pi*2640*x),p=4))
x=t(.3); k=t(.25); save('knock',np.concatenate([env(np.sin(2*np.pi*170*k)+noise(len(k),30),.001,8)]*3),.8)
x=t(.18); save('slap',env(noise(len(x),2),.001,5),.8)
x=t(.35); save('bonk',env(sweep(520-600*x)+.3*np.sin(2*np.pi*1100*x),.002,4),.8)
x=t(.7); save('buzz',env(np.sign(np.sin(2*np.pi*150*x))*(np.sin(2*np.pi*4*x)>0),.01,.3),.45)
x=t(.6); save('scratch',env(noise(len(x),6)*sweep(500+400*np.sin(2*np.pi*5*x)),p=1),.6)
x=t(1.5); save('crickets',np.sin(2*np.pi*4200*x)*(np.sin(2*np.pi*28*x)>0)*(np.sin(2*np.pi*2*x)>.2),.25)
x=t(1.5); save('riser',(sweep(150+600*x**2)*.5+noise(len(x),8))*(x/1.5)**2,.6)
save('sad',np.concatenate([env(sweep(f+4*np.sin(2*np.pi*6*t(d)))+.4*sweep(2*np.full(len(t(d)),f)),.03,.6) for f,d in((311,.35),(293,.35),(277,.35),(262,.9))]),.6)
x=t(.14); save('step',env(sweep(130-300*x)+.5*noise(len(x),20),.002,5),.35)
x=t(.4); save('impact',env(sweep(160*np.exp(-9*x)+45),.001,3)+env(noise(len(x),3),.001,14),.9)
x=t(.5); save('sparkle',sum(env(np.sin(2*np.pi*f*x),p=5)*(x>i*.07) for i,f in enumerate((1568,2093,2637,3136))),.45)
x=t(.25); save('jump',env(sweep(250+1600*x),.01,2),.5)
