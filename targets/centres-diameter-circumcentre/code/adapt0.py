# Curated by Paata Ivanisvili
"""For one dimension d and a factor eta: proves |g-o| <= eta*L_d*diam K for all convex bodies K in R^d (L_d = closed lower bound for h*_d, lower.py; L_4 = c_4/2 from below) by rigorous M0 certificates
on an adaptive grid delta_0=1/d<delta_1<...; the last part (large delta) follows from |g-o|^2 <= d/(d+2) R^2."""
import sys,time,pickle,math
from fractions import Fraction
import make0, verify0
from lower import low
def run(d,eta,L=None,cfg=(3,2,2,4,1,2,3,2),step0=1.03,threads=1,out=sys.stdout,start=None):
    if L is None: L=max(low(m,d) for m in range(1,min(d,d//2+3)))
    if d==4: L=max(L,0.34482)
    B=eta*L*(1-1e-9); end=d/(2*(d+2)*B*B)-1; a=Fraction(start) if start else Fraction(1,d); st=step0; n=0; rows=[]
    print("# d=%d L=%.6f B=%.6f, large delta (>= %.4f) by |g|^2<=d/(d+2)"%(d,L,B,end),file=out,flush=True)
    while float(a)<min(end,1):
        while True:
            b=Fraction(math.floor(2000*((1+float(a))*st-1)),2000); b=max(b,a+Fraction(1,4000)); b=min(b,Fraction(1)); t0=time.time()
            c=make0.cert(d,b,cfg=cfg,threads=threads); R,err,sh=verify0.verify(c); U=float(R.p)/float(R.q)*(1+1e-14); q=U/math.sqrt(2*(1+float(a))); n+=1
            if q<=B: break
            need=(q/B)**2; st=max(1.0008,1+(st-1)*0.5 if need>1+(st-1)*.6 else st/need/1.002)
            print("#   too long: d=%d [%s,%s] %.5f"%(d,a,b,q),file=out,flush=True)
            if st<=1.0008: print("# d=%d FAILS at %s: %.5f > %.5f"%(d,a,q,B),file=out,flush=True); return None
        rows.append((str(a),str(b),U)); pickle.dump(c,open('/tmp/cert_ad_%d_%s.pkl'%(d,str(b).replace('/','_')),'wb'))
        print("d=%d delta in [%s,%s]: |g|<=%.6f, /diam <= %.5f <= %.5f  residual %.1e %.0fs"%(d,a,b,U+1e-6,q,B,err,time.time()-t0),file=out,flush=True)
        slack=(B/q)**2; st=min(1.12,max(1.002,st*slack*0.998)); a=b
    print("# d=%d DONE cells %d solves %d"%(d,len(rows),n),file=out,flush=True); return rows
if __name__=="__main__":   # d eta [start delta] [config]
    run(int(sys.argv[1]),float(sys.argv[2]),start=sys.argv[3] if len(sys.argv)>3 else None,cfg=eval(sys.argv[4]) if len(sys.argv)>4 else (3,2,2,4,1,2,3,2))
