import subprocess,numpy as np,collections,json,sys,os
SRC,OUT=sys.argv[1],sys.argv[2]
SR=44100
DUR={'kick1':.8,'snare1':1.0,'hihat_closed':.4,'hihat_semiopen5':1.2,'hihat_foot':.5,'ride1':3.0,'crash1':3.5,'tom1':1.5,'tom2':1.6,'snare1_sidestick':.5}
VOICE={('kick1','hit'):'k',('snare1','hit'):'s',('snare1','sidestick'):'r',('hihat','closed'):'h',('hihat','semiopen5'):'o',('hihat','foot'):'n',('ride1','hit'):'y',('crash1','hit'):'c',('tom1','hit'):'m',('tom2','hit'):'l'}
def load(p):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,dtype=np.float32).copy()
groups=collections.defaultdict(list)
for f in sorted(os.listdir(SRC)):
    n=f[:-5].split('_');key=(n[1],n[2]);groups[VOICE[key]].append((f,n,int(n[4][2:]),int(n[5][2:])))
man={}
for v,items in groups.items():
    data=[]
    for f,n,vl,rr in items:
        x=load(os.path.join(SRC,f));pk=np.abs(x).max()
        on=int(np.argmax(np.abs(x)>pk*0.05));on=max(0,on-int(0.002*SR))
        key=n[1] if n[2]=='hit' else n[1]+'_'+n[2]
        L=int(DUR.get(key,DUR.get(n[1],1.0))*SR);x=x[on:on+L]
        fl=min(len(x),int(len(x)*0.35));x[-fl:]*=np.linspace(1,0,fl)**2
        data.append((f,vl,rr,x))
    top=max(np.abs(x).max() for *_,x in data);g=0.89/top
    layers=collections.defaultdict(list)
    for f,vl,rr,x in data:
        y=(x*g).astype(np.float32);name=f'{v}{vl}{rr}.mp3'
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-q:a','3',os.path.join(OUT,name)],input=y.tobytes(),check=True)
        rms=float(np.sqrt(np.mean(y[:int(.05*SR)]**2)))
        layers[vl].append((name,rms))
    man[v]=[{'files':[n for n,_ in L],'rms':round(sum(r for _,r in L)/len(L),4)} for vl,L in sorted(layers.items())]
json.dump(man,open(os.path.join(OUT,'kit.json'),'w'),indent=0)
for v,L in man.items():print(v,[(len(l['files']),l['rms']) for l in L])
