# Curated by Paata Ivanisvili
import json,glob,os
from fractions import Fraction as Fr
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','code_fixed_d','')      # the 17 coefficient files
def load(f):
    j=json.load(open(f)); m=int(Fr(j['s'])); d=int(j['d']); assert Fr(j['s'])==m
    B=[(int(k),Fr(u),Fr(v),Fr(b)) for k,u,v,b in j['beta']]; return m,d,int(j['K']),B
FILES=sorted(glob.glob(D+'*.json'))
if __name__=="__main__":
    for f in FILES:
        m,d,K,B=load(f); H=Fr(m+1,2); ks=sorted(set(k for k,_,_,_ in B)); par={(int(2*u)%2,int(2*v)%2) for _,u,v,_ in B}
        c1=all(u+v<=H+k for k,u,v,_ in B); vmin=min(v for _,_,v,_ in B); uv=all(u>v for _,u,v,_ in B); c2=[sum(b for k,u,v,b in B if k==kk and v==0)-sum(b for k,u,v,b in B if k==kk and u==0) for kk in ks]
        dup=len(set((k,u,v) for k,u,v,_ in B))==len(B)
        print(os.path.basename(f),'m=%d d=%d H=%s K=%d terms %d ks=%s parities(2u,2v mod 2)=%s u>v:%s vmin=%s max(u+v-k)=%s C1:%s C2 sums=%s distinct:%s max|b|=%.2g umax=%s u+v=1 terms:%d min(u+v)=%s'%(m,d,H,K,len(B),ks,sorted(par),uv,vmin,max(u+v-k for k,u,v,_ in B),c1,[str(x) for x in c2],dup,max(abs(float(b)) for *_,b in B),max(u for _,u,_,_ in B),sum(1 for _,u,v,_ in B if u+v==1),min(u+v for _,u,v,_ in B)))
