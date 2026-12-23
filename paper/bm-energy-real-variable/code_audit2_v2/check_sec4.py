# Curated by Paata Ivanisvili
"""Section 4: the iteration of Lemma 4.1 and the transfer Lemma 4.2, checked with an exact Galerkin scheme.

Odd functions are piecewise constant on a graded mesh of (0,Rmax].  The operator P_eps* is replaced by its L^2-projection
A_eps on such functions; all double integrals of the kernels are evaluated in closed form, so that the algebra of
Step 1 holds exactly for the discrete problem and any sign error would show up at once.
Output: for every example
  dJ      max over the steps of (J_eps(F_{m+1})-J_eps(F_m)) + (1/eps) int(phi^2+phi P_eps phi)   (must be 0)
  incr    max over the steps of  J_eps(F_{m+1})-J_eps(F_m)                                       (must be <= 0)
  mass    int g dx/x  divided by the bound (4.4)                                                 (must be <= 1)
  mono    max of F^{2 eps}-F^{eps}                                                               (must be <= 0 up to the mesh)
  C       max over x and over delta=2^i>=eps_min of (P_delta*u-u)/(delta (eta+b)), u = x g                         (Lemma 4.2: bounded)
"""
import numpy as np
np.seterr(all='ignore')
def G(s,e):
    """second antiderivative of P_e: G''=P_e"""
    return (s*np.arctan(s/e)-0.5*e*np.log(s*s+e*e))/np.pi
def Gl(s,e):
    return np.arctan(s/e)/np.pi
class Mesh:
    def __init__(self,edges):
        self.e=np.asarray(edges,float); self.a=self.e[:-1]; self.b=self.e[1:]; self.h=self.b-self.a
        self.c=np.log(self.b/self.a)/self.h if self.a[0]>0 else np.r_[np.inf,np.log(self.b[1:]/self.a[1:])/self.h[1:]]
    def A(self,eps):
        a,b=self.a,self.b
        def I(p,q,r,s): # int_{p}^{q} int_{r}^{s} P_eps(x-y) dy dx
            return G(q[:,None]-r[None,:],eps)-G(p[:,None]-r[None,:],eps)-G(q[:,None]-s[None,:],eps)+G(p[:,None]-s[None,:],eps)
        W=I(a,b,a,b)-I(a,b,-b,-a)
        return W/self.h[:,None]
    def point(self,x,eps,F,weightx=False):
        """P_eps * (odd extension of F)(x)  or, if weightx, of the even function u=|x|F(|x|)"""
        x=np.asarray(x)[:,None]; a=self.a[None,:]; b=self.b[None,:]
        if not weightx:
            K=(Gl(b-x,eps)-Gl(a-x,eps))-(Gl(b+x,eps)-Gl(a+x,eps))
            return K@F
        def M(x): # int_a^b t P_eps(x-t) dt
            return (eps/(2*np.pi))*np.log(((b-x)**2+eps**2)/((a-x)**2+eps**2))+x*(Gl(b-x,eps)-Gl(a-x,eps))
        return (M(x)+M(-x))@F
def run(name,mesh,k,eta,epss,nit=4000):
    h=mesh.h; c=mesh.c; cost=lambda g: float(np.sum(g*h*c))
    prev=None; out=[]
    worst_dJ=0; worst_inc=-9; mono=-9
    Ek=None
    for eps in epss:
        A=mesh.A(eps)
        E=lambda g: float((np.sum(h*g*g)-np.sum(h*g*(A@g)))/eps)   # (1/(2 eps)) int_R = (1/eps) int_X
        J=lambda g: E(g)+2*eta*cost(g)
        if Ek is None: Jk=J(k)
        F=k.copy(); JF=J(F)
        for it in range(nit):
            AF=A@F; phi=np.maximum(AF-F-eps*eta*c,0)
            if phi.max()<=1e-9*max(1,F.max()): break
            Fn=F+phi; Jn=J(Fn)
            pred=-(np.sum(h*phi*phi)+np.sum(h*phi*(A@phi)))/eps
            worst_dJ=max(worst_dJ,abs(Jn-JF-pred)/max(1,abs(JF))); worst_inc=max(worst_inc,(Jn-JF)/max(1,abs(JF)))
            F=Fn; JF=Jn
        if prev is not None: mono=max(mono,float(np.max((prev-F))/F.max()))
        prev=F; Jk=J(k)
        out.append((eps,it,cost(F),cost(k)+E(k)/(2*eta)))
    g=prev
    b=cost(g); ratio=max(o[2]/o[3] for o in out)
    # Lemma 4.2: u = x g; test P_delta*u-u <= C delta (eta+b) at the cell centres, delta >= local mesh
    xm=0.5*(mesh.a+mesh.b); u=xm*g; C=-9; Cmin=None
    for d in [2.0**(-i) for i in range(-6,8) if 2.0**(-i)>=epss[-1]]:   # g=F^{eps} is only controlled for multiples of eps
        ok=(h<0.5*d)
        if ok.sum()==0: continue
        val=(mesh.point(xm[ok],d,g,True)-u[ok])/(d*(eta+b))
        i=int(np.argmax(val)); 
        if val[i]>C: C=float(val[i]); Cmin=(float(xm[ok][i]),d)
    print('%-34s eta=%5.2f its=%s  dJ=%.1e incr=%+.1e mass=%.3f mono=%+.1e  b=%.3f  C=%.3f at x=%.2f delta=%g'%(name,eta,[o[1] for o in out],worst_dJ,worst_inc,ratio,mono,b,C,Cmin[0],Cmin[1]),flush=True)
def main():
    e=np.r_[np.linspace(1e-3,8,560),8*np.exp(np.linspace(0,np.log(60),160))[1:]]
    m=Mesh(e); x=0.5*(m.a+m.b)
    epss=[1.0,0.5,0.25,0.125,0.0625]
    rng=np.random.default_rng(12)
    lp=lambda z: np.maximum(np.log(np.maximum(z,1e-300)),0)
    ex=[]
    ex.append(('box on [2,3]',1.0*((x>2)&(x<3))*x))
    ex.append(('narrow box height 3',3.0*((x>4)&(x<4.2))))
    ex.append(('log spike at 3',2*np.minimum(3,lp(1/np.abs(x-3)))))
    ex.append(('two log spikes',np.minimum(4,lp(1/np.abs(x-2)))+3*np.minimum(3,lp(.5/np.abs(x-5)))))
    s=np.zeros_like(x)
    for j in range(40):
        t=rng.uniform(1,7.5); r=2.0**(-rng.integers(1,6)); s+=rng.uniform(0,1.2)*np.minimum(2,lp(r/np.abs(x-t)))
    ex.append(('40 random log spikes',s))
    ex.append(('mass near 0: x on (0,.5)',x*(x<.5)*2))
    ex.append(('lacunary bumps',sum(2.0**i*.3*np.maximum(1-np.abs(x-1.5*2.0**i)/(.1*2.0**i),0) for i in range(-3,6))))
    for name,Om in ex:
        k=Om/x
        for eta in (0.5,): run(name,m,k,eta,epss)
main()
