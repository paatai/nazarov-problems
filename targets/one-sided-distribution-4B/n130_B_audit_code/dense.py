# Curated by Paata Ivanisvili
# finite model: (1) corner step with intervals on the far left; (2) dense step (Prop. 8a): J=(al,be) is contained in E, only the first half at (al,S) is given
import numpy as np, sys
exec(open('corner.py').read().split("def run")[0].replace("import numpy as np, sys","import numpy as np"))
X=N**.5/2; R=X/2
def sup(rows,obj,eps):
    K=np.vstack([np.vstack(rows)/eps,I]); r=np.linalg.qr(K,mode='r')
    return [np.log10(np.linalg.norm(np.linalg.solve(r.conj().T,b.conj().T),2)) for b in obj]
def base(e,s): return [I[((x<0)&~e)|(x>R)],U[((x<0)&~s)|(x>R)]]
first=lambda T,S: U[x<S]*(x<T)[None,:]
second=lambda T,S:(V[x<T][:,x<S]) @ U[x<S]
iv=lambda lo,hi:(x>=lo-1e-9)&(x<hi-1e-9)
EPS=(1e-2,1e-3,1e-4,1e-5,1e-6)
def show(t,rows,obj): print(t,[np.round(sup(rows,obj,e),2).tolist() for e in EPS],flush=True)
# (1)
T=S=-.18*X; Tp=Sp=-.5*X; w=.25*X
e=iv(-.8*X,-.8*X+w); s=iv(-.8*X,-.8*X+w); k=np.argmin(abs(x+.34*X)); e[k]=True; s[k]=True
print("N=%d, |E||Sigma|=%.2f"%(N,e.sum()*s.sum()/N))
show("(1) intervals, no corner data ",base(e,s),[first(T,S),second(T,S)])
show("(1) intervals, corner data    ",base(e,s)+[first(Tp,S),second(T,Sp)],[first(T,S),second(T,S)])
show("(1) only first half at (T',S) ",base(e,s)+[first(Tp,S)],[first(T,S),second(T,S)])
# (2)
for l in (2,4,8,16):
    be=-.3*X; al=be-l*h; e=iv(al,be)|iv(-.9*X,-.7*X); s=iv(-.9*X,-.9*X+.12*X)
    print("J of %d points, b|J| = %.2f"%(l,s.sum()*l/N)); 
    show("(2) no data at al             ",base(e,s),[first(be,S)])
    show("(2) first half at (al,S)      ",base(e,s)+[first(al,S)],[first(be,S),second(be,S)])
