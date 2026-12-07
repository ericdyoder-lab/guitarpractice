"""Second set of drum samples: cajon and brushes from Freesound (CC0), shaker and tambourine from VSCO (CC0, by Sam Gossner,
also on Freesound). Each entry: voice, layer (1 = softest), source file, start s, max length s. Writes <voice><layer><take>.mp3
and prints each layer's RMS for SAMPLE_SPEC gains."""
import subprocess,numpy as np,json,sys,os,collections
FS,VS,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
SR=44100
B=os.path.join(FS,'brush_set_843460.mp3')
E=[]
for i in range(1,5):E.append(('q',1,os.path.join(FS,[None,'cajon_bass_1_158920.mp3','cajon_bass_2_158919.mp3','cajon_bass_3_158918.mp3','cajon_bass_4_158917.mp3'][i]),0,0.5))
E+= [('w',1,os.path.join(FS,'cajon_snare_197314.mp3'),0,0.45),('w',1,os.path.join(FS,'cajon_slap_517522.mp3'),0,0.45),('w',2,os.path.join(FS,'cajon_rimshot_197315.mp3'),0,0.45)]
for i in range(1,9):E.append(('z',1,os.path.join(VS,"VSCO 1 Percussion/varWood/Camo's Shaker/shake%d.wav"%i),0,0.3))
for v in (1,2):
    for rr in (1,2):E.append(('t',v,os.path.join(VS,'Percussion/Tamb1-Hit_v%d_rr%d_Sum.wav'%(v,rr)),0,0.9))
for lay,ts in ((1,[26.38,27.75,38.45,38.99]),(2,[44.73,45.43,48.47,49.73]),(3,[42.20,42.94,33.89,50.42])):
    for t in ts:E.append(('b',lay,B,t-0.03,0.6))
def load(p,ss,d):
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d+0.1),'-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,dtype=np.float32).copy()
groups=collections.defaultdict(list)
for v,lay,p,ss,d in E:
    x=load(p,ss,d);pk=np.abs(x).max();on=int(np.argmax(np.abs(x)>pk*0.05));on=max(0,on-int(0.002*SR))
    x=x[on:on+int(d*SR)];fl=int(len(x)*0.35);x[-fl:]*=np.linspace(1,0,fl)**2
    groups[v].append((lay,x))
man={}
for v,items in groups.items():
    top=max(np.abs(x).max() for _,x in items);g=0.89/top;layers=collections.defaultdict(list)
    for lay,x in items:
        take=len(layers[lay])+1;name=f'{v}{lay}{take}.mp3';y=(x*g).astype(np.float32)
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-q:a','3',os.path.join(OUT,name)],input=y.tobytes(),check=True)
        layers[lay].append((name,float(np.sqrt(np.mean(y[:int(.05*SR)]**2)))))
    man[v]=[{'files':[n for n,_ in L],'rms':round(sum(r for _,r in L)/len(L),4)} for _,L in sorted(layers.items())]
json.dump(man,open(os.path.join(OUT,'kit_extra.json'),'w'))
for v,L in man.items():print(v,[(l['files'],l['rms']) for l in L])
