# Curated by Paata Ivanisvili
# own test for the audit of R3, Lemma 2.1: phases th_l of [Ref, 3.3] for the exponents s-b, s (kappa=b) and S_l of [R2, 2.1]
import numpy as np
from scipy.special import loggamma
eta=np.concatenate([np.logspace(-7,-1,120),np.linspace(.1,60,2400)[1:],np.logspace(np.log10(60),5,120)[1:]])
A=lambda x: loggamma(x+1j*eta).imag
def th(l,s,b,d):
    a=(l-1+b/2)/2; M=(s-b+1)/2; N=(d+1-s)/2; Aa=A(a) if a>0 else A(a+1)-np.angle(a+1j*eta); return A(a+M)+A(a+N)-Aa-A(a+M+N)
def S(l,s,d):
    a=l/2; M=(s-1)/2; N=(d+1-s)/2; Aa=A(a) if a>0 else A(1.)-np.pi/2; return A(a+M)+A(a+N)-Aa-A(a+M+N)
def bound(s,d):                                                  # right side of [R2, (2.1)], a=0, with the J of the proof
    M=(s-1)/2; N=(d+1-s)/2; m1,m2=min(M,N),max(M,N); J=2 if m1<=2 else (3 if m1<=3 else 4); return sum(np.arctan(m2*eta/(eta**2+n*(n+m2))) for n in range(J)).max()
C=lambda s,d: s<=5 or s>=d-3 or d<=15
L=range(0,61)
def test(s,d,bs):
    out=[]
    for b in bs:
        T=[th(l,s,b,d) for l in L]; lo=min((t*(l+1)/np.minimum(eta/(l+1),(l+1)/eta)).min() for l,t in zip(L,T)); hi=min(((np.pi-t)/np.minimum(1,eta)).min() for t in T); arg=int(np.argmin([((np.pi-t)/np.minimum(1,eta)).min() for t in T])); out.append((b,lo,hi,arg))
    return out
if __name__=='__main__':
    bs=(1.6,1.9,1.99,1.999)
    print('integers s with (C): delta0 := pi - max of the bound of [R2,(2.1)]; pi - max S_l; then for each b: smallest (pi-th_l)/min(1,eta) (l where it is attained)')
    cases=[(s,d) for d in range(7,16) for s in range(5,d-1)]+[(5,d) for d in (16,20,30,60,120,250)]+[(d-3,d) for d in (16,20,30,60)]+[(d-2,d) for d in (16,20,30,60)]
    bad=0; rows=[]
    for s,d in cases:
        assert C(s,d); r=test(s,d,bs); smax=max(S(l,s,d).max() for l in L); pos=[x[0] for x in r if x[1]>0 and x[2]>0]; ok=len(pos)>0 and pos[-1]==bs[-1]; bad+=not ok
        rows.append((s,d,np.pi-bound(s,d),np.pi-smax,r)); 
    rows.sort(key=lambda x:x[3])
    for s,d,b0,sm,r in rows[:16]: print('  s=%d d=%d: %.4f, %.4f; '%(s,d,b0,sm)+'; '.join('b=%.3f: %.4f (l=%d)'%(x[0],x[2],x[3]) for x in r))
    print('  number of pairs tested',len(cases),'; pairs for which b=1.999 fails:',bad,'; smallest lower margin of th_l:',min(min(x[1] for x in r) for *_,r in rows))
    print('real s with (C), step 0.1, 7<=d<=15 and s<=5, d=16,40,100: failures at b=1.999:',[(round(s,1),d) for d in list(range(5,16))+[16,40,100] for s in np.arange(3.1,d-1.05,.1) if C(s,d) and not (lambda x:x[1]>0 and x[2]>0)(test(s,d,(1.999,))[0])])
    print('outside (C): '+'; '.join('s=%d d=%d: pi-max S_l %.3f, b=1.999: %.3f'%(s,d,np.pi-max(S(l,s,d).max() for l in L),test(s,d,(1.999,))[0][2]) for s,d in ((8,16),(9,19),(10,20),(11,22),(12,30),(6,60),(7,60),(6,16))))
