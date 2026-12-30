# Curated by Paata Ivanisvili
# Virial identity at the node: V := sum_i s_i p_i/(e_i-x*) = |f_xx(x*)| + o_z, p_i = dA/dout_i = lam|psi(e_i)|^2/(2(1-lam)), f_xx = (log|psi|)''(x*).
# N=1: o_z should vanish (relative error O(1/area)). Same on the frequency side. Prints o_z/V, o_xi/V and the product test (V-o)(V^-o^)/(4 pi^2).
import os
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
def nodes(I,H,extra=16):
    x=[];w=[]
    for a,b in I:
        n=int(extra+2.2*H*(b-a)); t,v=leggauss(n); x+=list((a+b)/2+(b-a)/2*t); w+=list((b-a)/2*v)
    return np.array(x),np.array(w)
def ker(z,Sig):
    o=np.zeros(z.shape,complex)
    for a,b in Sig: o+=np.exp(1j*np.pi*(a+b)*z)*(b-a)*np.sinc((b-a)*z)
    return o
def side(S,Sig):
    # top eigenfunction psi on S of P_S P_Sig P_S; returns A, V, |f_xx|, x*
    H=Sig[-1][1]-Sig[0][0]; x,w=nodes(S,H); q=np.sqrt(w); K=q[:,None]*ker(x[:,None]-x[None,:],Sig)*q[None,:]
    lam,U=np.linalg.eigh((K+K.conj().T)/2); l=lam[-1]; g=U[:,-1]*q
    psi=lambda t:(ker(np.atleast_1d(t)[:,None]-x[None,:],Sig) @ g)/l
    # 1-lam accurately: energy outside S = (1-lam)/lam ... use eigenvalue of 1-K
    d=np.linalg.eigvalsh(np.eye(len(x))-(K+K.conj().T)/2)[0]
    T=np.concatenate([np.linspace(a,b,1200)[1:-1] for a,b in S]); v=np.abs(psi(T))
    # smooth maximum: fit log|psi| by a parabola over the points with |psi| > .6 max around the maximum (removes oscillation of the maximum location)
    j=int(np.argmax(v)); sel=(v>.6*v[j])&(np.abs(T-T[j])<.25*sum(b-a for a,b in S)); c=np.polyfit(T[sel]-T[j],np.log(v[sel]),2,w=v[sel]); xs=T[j]-c[1]/(2*c[0]); fxx=-2*c[0]
    V=0
    for a,b in S: V+=l*abs(psi(b)[0])**2/(2*d)/(b-xs)+l*abs(psi(a)[0])**2/(2*d)/(xs-a)
    return -.5*np.log(d),V,fxx,xs
def build(l,g):
    o=[];x=0.
    for k in range(len(l)): o.append((x,x+l[k])); x+=l[k]+(g[k] if k<len(g) else 0)
    return o
if __name__=="__main__":
    C=[("1|1",[2.],[],[1.],[]),("2|1",[1.4,.6],[.2],[1.],[]),("3|1",[.5,1.,.5],[.2,.3],[1.],[]),("2|2",[1.4,.6],[.2],[.7,.3],[.1]),("2|2",[1.4,.6],[.2],[.7,.3],[.4]),("2|2",[1.7,.3],[.1],[.85,.15],[.05]),("3|2",[.5,1.,.5],[.2,.3],[.6,.4],[.2]),("2|2",[1.,1.],[.3],[.5,.5],[.2]),("2|3",[1.4,.6],[.2],[.2,.6,.2],[.1,.1])]
    for name,sl,sg,c,gg in C:
        for r in [2.2,2.6]:
            S=build([a*r for a in sl],[a*r for a in sg]); Sig=build([a*r for a in c],[a*r for a in gg]); s=sum(sl)*r; t=sum(c)*r
            A,V,f,x=side(S,Sig); A2,V2,f2,x2=side(Sig,S)
            print(name,sl,sg,c,gg,"area %.1f A/(pi/2 area)=%.3f | x-side: V=%.2f |f_xx|=%.2f o/V=%+.3f, V|S|^2/4A=%.3f | xi-side: V=%.2f |f_xx|=%.2f o/V=%+.3f, V|Sig|^2/4A=%.3f | f_xx f^_xx/4pi^2=%.3f"%(s*t,A/(np.pi/2*s*t),V,f,(V-f)/V,V*s*s/(4*A),V2,f2,(V2-f2)/V2,V2*t*t/(4*A),f*f2/(4*np.pi**2)),flush=True)
