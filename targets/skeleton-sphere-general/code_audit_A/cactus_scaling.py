# Curated by Paata Ivanisvili
# angle between the two edges from the cycle at a vertex of the cycle, as a function of t: prediction ~ t^(2k/(mu-1)), k=mu+1
import cactus_own_check as c, numpy as np, subprocess, re, itertools
real=subprocess.run; out=[]
def fake(cmd,input,capture_output,text):
    r=real(['./cf4F','1e-16'],input=input,capture_output=True,text=True); out.append(r.stdout); return r
c.subprocess=type('X',(),{'run':staticmethod(fake)}); c.print=lambda *a,**k: None
for name,poly,n,mu in (('triangle',c.tri,3,2),('4-cycle',c.c4,4,3),('5-cycle',c.c5p,7,4),('6-cycle',(c.integrate([0],[5],1),[0],[5]),6,5)):
    ts=(.2,.1,.05) if mu>2 else (.3,.2,.12); res=[]
    for t in ts:
        out.clear(); c.run(name,[(.3+.2j,n)],[poly],t,[.4],''); an={}
        for m in re.finditer(r'end (\d+) angle (\S+)',out[0]): an.setdefault(int(m.group(1)),[]).append(float(m.group(2)))
        d=[min(abs(np.angle(np.exp(1j*(a-b)))) for a,b in itertools.combinations(v,2)) for v in an.values() if len(v)>1]; res.append(np.median(d))
    ex=[np.log(res[i]/res[i+1])/np.log(ts[i]/ts[i+1]) for i in range(len(ts)-1)]
    print(name,'mu=%d'%mu,'angles',' '.join('%.3e'%r for r in res),'observed exponents',' '.join('%.3f'%e for e in ex),'predicted %.3f'%(2*(mu+1)/(mu-1)))
