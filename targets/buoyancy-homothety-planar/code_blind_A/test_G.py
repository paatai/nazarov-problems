"""Evidence only.  For random centrally symmetric polygons K and delta = D|K| compare
   E_V[h_B/h_K]  with  E_V0[h_B/h_K]   (V = cone measure of K, V0 = cone measure of the polar body)
   and the volume products vp(B_delta(K)), vp(K)."""
import numpy as np
rng=np.random.default_rng(1)
def cr(a,b): return a[0]*b[1]-a[1]*b[0]
def hull(P):
    P=P[np.lexsort((P[:,1],P[:,0]))]
    def half(P):
        H=[]
        for p in P:
            while len(H)>1 and cr(H[-1]-H[-2],p-H[-2])<=1e-14: H.pop()
            H.append(p)
        return H
    a=half(P); b=half(P[::-1]); return np.array(a[:-1]+b[:-1])
def area(P):
    Q=np.roll(P,-1,0); return 0.5*np.sum(P[:,0]*Q[:,1]-P[:,1]*Q[:,0])
def capdata(P,e,delta):
    """returns t, chord length, moment int_C <y,e>"""
    s=P@e; v=P@np.array([-e[1],e[0]])
    lev=np.unique(np.round(s,13))[::-1]
    # width function w(t) piecewise linear with knots lev
    n=len(P)
    def width(t):
        lo,hi=[],[]
        xs=[]
        for i in range(n):
            j=(i+1)%n
            a,b=s[i],s[j]
            if abs(a-b)<1e-13:
                if abs(a-t)<1e-12: xs+= [v[i],v[j]]
                continue
            if min(a,b)-1e-13<=t<=max(a,b)+1e-13:
                xs.append(v[i]+(t-a)/(b-a)*(v[j]-v[i]))
        return (max(xs)-min(xs)) if xs else 0.0
    W=[width(t) for t in lev]
    A=0.0;M=0.0
    for k in range(len(lev)-1):
        t0,t1=lev[k],lev[k+1]; w0,w1=W[k],W[k+1]; H=t0-t1
        dA=0.5*(w0+w1)*H
        if A+dA>=delta-1e-15:
            # find x in [0,H]: w0 x + (w1-w0)/(2H) x^2 = delta-A
            c=(w1-w0)/(2*H); r=delta-A
            if abs(c)<1e-14: x=r/w0
            else:
                disc=max(w0*w0+4*c*r,0); x=2*r/(w0+np.sqrt(disc))
            wx=w0+(w1-w0)*x/H
            # moment of level strip: int_0^x (t0-u)(w0+(w1-w0)u/H)du
            M+= t0*(w0*x+(w1-w0)*x*x/(2*H)) - (w0*x*x/2+(w1-w0)*x**3/(3*H))
            return t0-x,wx,M
        M+= t0*(w0*H+(w1-w0)*H/2) - (w0*H*H/2+(w1-w0)*H*H/3)
        A+=dA
    return lev[-1],0.0,M
def run(P,D,N=720):
    K=area(P); delta=D*K
    ph=(np.arange(N)+.5)*2*np.pi/N
    hB=np.zeros(N); hK=np.zeros(N); ell=np.zeros(N)
    for i,f in enumerate(ph):
        e=np.array([np.cos(f),np.sin(f)])
        t,l,M=capdata(P,e,delta); hB[i]=M/delta; hK[i]=(P@e).max(); ell[i]=l
    dphi=2*np.pi/N
    E0=np.sum(hB*hK**-3)/np.sum(hK**-2)
    # V: over edges
    Q=np.roll(P,-1,0); E=Q-P; L=np.hypot(E[:,0],E[:,1]); nor=np.c_[E[:,1],-E[:,0]]/L[:,None]
    VKB=0.0
    for i in range(len(P)):
        t,l,M=capdata(P,nor[i],delta); VKB+=0.5*M/delta*L[i]
    EV=VKB/K
    VKB2=np.sum(hK*ell**3)*dphi/(24*delta)
    B=0.5*np.sum(hB*ell**3)*dphi/(12*delta); Bo=0.5*np.sum(hB**-2)*dphi; Ko=0.5*np.sum(hK**-2)*dphi
    return EV,VKB2/K,E0,B*Bo/np.pi**2,K*Ko/np.pi**2
if __name__=="__main__":
    bad=0
    for trial in range(12):
        m=rng.integers(2,6); X=rng.normal(size=(m,2)); X/= np.hypot(X[:,0],X[:,1])[:,None]**rng.uniform(0,1.2); P=hull(np.vstack([X,-X]))
        for D in (0.03,0.1,0.2,0.35,0.5):
            EV,EV2,E0,vB,vK=run(P,D)
            flag='' if EV>=E0-1e-6 and vB>=vK-1e-6 else ' <<<<'
            print(len(P),D,"EV %.6f (%.6f) E0 %.6f diff %.2e | vpB %.6f vpK %.6f%s"%(EV,EV2,E0,EV-E0,vB,vK,flag))
