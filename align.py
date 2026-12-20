# usage: python align.py vocals.wav [start_sec end_sec]   (needs your own lyrics.py, see lyrics.example.py)
import json,sys,torch,torchaudio,librosa
from lyrics import L
y,_=librosa.load(sys.argv[1],sr=16000)
T0,T1=(float(sys.argv[2]),float(sys.argv[3])) if len(sys.argv)>3 else (0.0,len(y)/16000)
w=torch.tensor(y[int(T0*16000):int(T1*16000)])[None]
B=torchaudio.pipelines.MMS_FA; m=B.get_model(); tk=B.get_tokenizer(); al=B.get_aligner()
words=[x for d,r in L for x in r.lower().split()]
with torch.inference_mode(): e,_=m(w)
sp=al(e[0],tk(words)); k=w.shape[1]/e.shape[1]/16000
out=[];i=0
for n,(d,r) in enumerate(L):
    W=[]
    for a in d.split():
        s=sp[i]; W.append(dict(w=a,s=round(T0+s[0].start*k,2),e=round(T0+s[-1].end*k,2),p=round(sum(x.score*(x.end-x.start) for x in s)/sum(x.end-x.start for x in s),2))); i+=1
    out.append(dict(line=d,words=W)); ps=[x['p'] for x in W]
    print(n+1,W[0]['s'],W[-1]['e'],'conf %.2f'%(sum(ps)/len(ps)),r_ if (r_:=r) else '')
json.dump(out,open('align.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)

open('web/data.js','w',encoding='utf-8').write('const LY='+json.dumps(out,ensure_ascii=False))
