# Curated by Paata Ivanisvili
"""d = 4: covering of delta in [2/5,1] with f = 1.05*0.34482 (statement 3) and of [1/4,2/5] with f = 0.34482 (statement 4, strict)."""
import sys, json
from fractions import Fraction as Fr
from multiprocessing import Pool
from cover import chain
if __name__=='__main__':
    nw=int(sys.argv[1]); fn=sys.argv[2]
    c=Fr(34482,100000); f3=Fr(105,100)*c
    lev=[(2,2,Fr(1,100)),(3,1,Fr(1,100)),(3,2,Fr(3,1000))]
    pts3=['1','9/10','8/10','75/100','70/100','66/100','62/100','58/100','54/100','50/100','46/100','43/100','2/5']
    pts4=['2/5','38/100','36/100','33/100','3/10','1/4']
    jobs=[(4,Fr(a),Fr(b),f3,lev,False) for a,b in zip(pts3,pts3[1:])]+[(4,Fr(a),Fr(b),c,lev,True) for a,b in zip(pts4,pts4[1:])]
    res={}
    with Pool(nw) as p:
        for i,(d,out,st,t) in enumerate(p.imap(chain,jobs)):
            a=jobs[i]
            print('d=4 segment [%s,%s]'%(float(a[2]),float(a[1])),'statement 4' if a[5] else 'statement 3',st,'number',len(out),[(float(Fr(o[0])),float(Fr(o[1])),o[2],o[3],float(Fr(o[4]))) for o in out],'time %.0fs'%t,flush=True)
            res['%s:%s:%s'%(a[1],a[2],'D4' if a[5] else 'D3')]=dict(status=st,chain=out)
            json.dump(res,open(fn,'w'),indent=0)
