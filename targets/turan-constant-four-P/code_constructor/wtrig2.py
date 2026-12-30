# Curated by Paata Ivanisvili
import sys,random,math
import numpy as np
from flint import acb,arb,acb_mat,acb_poly,ctx
ctx.prec=1500
def run(alphas,ns,h,tz,ab,T=1.0):
    # p = sum_j e^{i alpha_j h x} P_j(e^{ihx}), deg P_j < n_j, zeros tz (n-1)
    n=sum(ns); I=acb(0,1)
    freqs=[(j,m,arb(al)+m) for j,(al,nn) in enumerate(zip(alphas,ns)) for m in range(nn)]
    row=lambda x:[(I*f*arb(h)*arb(x)).exp() for _,_,f in freqs]
    A=acb_mat(n,n,[z for t in tz for z in row(t)]+row(-.2371)); b=acb_mat(n,1,[acb(0)]*(n-1)+[acb(1)])
    c=A.solve(b)
    # Wronskian in theta = d/d(i h x): f_j = w^alpha_j P_j ; matrix entries coefficients (alpha_j+m)^i c
    k=len(alphas); polys=[[acb_poly([c[q,0]*((acb(f))**i) for q,(jj,m,f) in enumerate(freqs) if jj==j]) for j in range(k)] for i in range(k)]
    def det(M):
        if len(M)==1: return M[0][0]
        s=acb_poly([0])
        for cc in range(len(M)):
            t=M[0][cc]*det([r[:cc]+r[cc+1:] for r in M[1:]]); s=s+t if cc%2==0 else s-t
        return s
    W=det(polys); rts=W.roots() if True else None
    taus=[complex(z) for z in rts]
    p=lambda x: float(abs(sum((c[q,0]*z for q,z in enumerate(row(x))),acb(0))).log().mid())
    out=[]
    for a,bb in ab:
        wa,wb=np.exp(1j*h*a),np.exp(1j*h*bb)
        s=sum(math.log(max(1.0,abs(wb-t)/abs(wa-t))) for t in taus)
        out.append((s-(p(bb)-p(a)))/n)
    return out,taus
if __name__=="__main__":
    random.seed(int(sys.argv[1]))
    for it in range(int(sys.argv[2])):
        k=random.choice([2,2,3]); ns=[random.choice([8,12,16]) for _ in range(k)]; n=sum(ns)
        off=random.choice(["int","real","real"]); al=[0.0]
        for j in range(1,k): al.append(al[-1]+ns[j-1]+(random.randint(0,20) if off=="int" else random.uniform(-ns[j-1],20)))
        P=random.choice([.5,1.0,1.5,3]); h=2*math.pi/P    # period P, interval [0,1]
        r=random.choice([1,2]); cs=[random.random() for _ in range(r)]; wd=random.choice([.02,.1,.3])
        tz=sorted(min(max(random.choice(cs)+wd*(random.random()-.5),0),1) for _ in range(n-1)); tz=[t+1e-7*i for i,t in enumerate(tz)]
        ab=[(random.random(),random.random()) for _ in range(150)]
        try: out,ta=run(al,ns,h,tz,ab)
        except Exception as e: print("err",str(e)[:60]); continue
        i=int(np.argmin(out)); 
        same=[o for o,(a,b) in zip(out,ab) if abs(a-b)<P]; 
        print("%-4s k=%d ns=%s period %.1f zeros %d (n-k=%d) min defect %.3f at a,b=%.3f,%.3f ; min for |a-b|<P/2: %.3f ; <P: %.3f"%(off,k,ns,P,len(ta),n-k,min(out),*ab[i],min([o for o,(a,b) in zip(out,ab) if abs(a-b)<P/2]),min(same)),flush=True)
