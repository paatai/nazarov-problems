# Curated by Paata Ivanisvili
# Illustration only (not used in the proof): spectrum of the linearization at e = sin(a x) sin(y) in the class with the period 4 pi in y.
import numpy as np, sys
# Linearization of SQG at e=sin(a x) sin(y), psi_e = e, Theta_e = -? sign irrelevant (time reversal).
# w_t = -J(e, (1-lam/|k|) w), lam = sqrt(a^2+1), J(p,q)=p_x q_y - p_y q_x.
# class: odd in y, period 4pi in y, f(-x,2pi-y)=f(x,y): modes cos(j a x) sin(k y/2), k odd, j>=0 ; sin(j a x) sin(k y/2), k even, j>=1
def spectrum(a,J,K):
    lam=np.sqrt(a*a+1)
    idx={}
    for j in range(0,J+1):
        for k in range(1,K+1):
            if k%2==1: idx[('c',j,k)]=len(idx)
            elif j>=1: idx[('s',j,k)]=len(idx)
    n=len(idx); A=np.zeros((n,n))
    # use complex exponentials: represent basis function as dict {(m,l):coef}, m in Z (a x), l in Z (y/2)
    def expo(t,j,k):
        d={}
        sy={k:1/(2*j_),-k:-1/(2*j_)}
        fx={j:.5,-j:.5} if (t=='c' and j>0) else ({0:1.} if t=='c' else {j:1/(2*j_),-j:-1/(2*j_)})
        for m,c in fx.items():
            for l,s in sy.items(): d[(m,l)]=d.get((m,l),0)+c*s
        return d
    e=expo('s',1,2)
    for (t,j,k),col in idx.items():
        f=expo(t,j,k); kk=np.sqrt((a*j)**2+(k/2)**2); fac=1-lam/kk
        out={}
        for (m,l),c in e.items():
            for (m2,l2),c2 in f.items():
                # J = p_x q_y - p_y q_x = (i a m)(i l2/2) - (i l/2)(i a m2)
                v=-(a*m*l2/2-l/2*a*m2)*c*c2
                key=(m+m2,l+l2); out[key]=out.get(key,0)+v
        # project
        for (m,l),v in out.items():
            if l<=0 or m<0: continue
            if l>K or m>J or abs(v)<1e-15: continue
            # coefficient of basis: for cos: coef c -> exp coefficient (m>0): c*.5/(2i); m=0: c/(2i); for sin sin: c/(2i)^2
            if l%2==1:
                key=('c',m,l); b=(v*(2*j_)*(2 if m>0 else 1))
            else:
                if m==0: 
                    continue
                key=('s',m,l); b=v*(2*j_)**2
            A[idx[key],col]+= -np.real(b)*fac
            assert abs(np.imag(b))<1e-12
    return A,idx
j_=1j
for a in (0.55,0.7,0.75,0.8,0.9,1.0,1.1):
    r=[]
    for (J,K) in ((8,16),(12,24),(16,32),(20,40)):
        A,idx=spectrum(a,J,K); r.append(max(0.0,np.linalg.eigvals(A).real.max())/a)
    print('a = %.2f: largest growth rate / strain for the truncations 8x16, 12x24, 16x32, 20x40: '%a+', '.join('%.4f'%v for v in r),flush=True)
