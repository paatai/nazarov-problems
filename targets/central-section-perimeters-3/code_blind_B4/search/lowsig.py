# exploration: lower bound with the support line at V0 (slope sigma): two regions Y<=h+-sigma X
from lowlag import *
def arcs(r0,h,sg,n=90,M=M0):
    """arrays g,e of all arcs P0 -> (circle al_i .. al_j) -> V0 with circle points in Y<=h+sg X"""
    al=np.linspace(.02,np.pi/2,n); X,Y=M*np.cos(al),M*np.sin(al); s=h/r0
    ok1=(Y<=h+sg*X+1e-12)&(Y>=h*(X/r0-1)-1e-12)
    if ok1.sum()==0: return np.array([]),np.array([])
    # add the exact corner
    A=1+sg*sg; Xv=(-h*sg+np.sqrt(h*h*sg*sg-A*(h*h-M*M)))/A; av=np.arctan2(h+sg*Xv,Xv); al=np.sort(np.r_[al[ok1&(al<av)],av]); X,Y=M*np.cos(al),M*np.sin(al); n=len(al)
    c0=np.hypot(r0,h); A1=r0*np.log(Y/(2*r0)); A3=(X*h)*Lam(Y,h); L1=np.hypot(X-r0,Y); L3=np.hypot(X,Y-h)
    I,J=np.triu_indices(n); A2=(X[I]*Y[J]-X[J]*Y[I])*Lam(Y[I],Y[J]); L2=M*(al[J]-al[I])
    return A1[I]+A2+A3[J]-r0*np.log(h/(2*r0)),L1[I]+L2+L3[J]-c0
def B2(r0,h,sg,lams=np.linspace(0,4,161)):
    E=np.pi-2*np.hypot(r0,h); g1,e1=arcs(r0,h,sg); g2,e2=arcs(r0,h,-sg)
    p1=np.minimum(0,(g1[:,None]-lams*e1[:,None]).min(0)) if len(g1) else 0; p2=np.minimum(0,(g2[:,None]-lams*e2[:,None]).min(0)) if len(g2) else 0
    v=2*r0*np.log(h/(2*r0))+lams*E+p1+p2; k=np.argmax(v); return v[k],lams[k],(e1.max() if len(e1) else 0)+(e2.max() if len(e2) else 0),E
def bound2(r0,nh=36,ns=17):
    h1=min(np.sqrt(np.pi**2/4-r0**2),M0-1e-6); h0=max(.57,m_of(r0)); best=(9,)
    for h in np.linspace(h0,h1,nh):
        for sg in np.linspace(0,h/r0,ns):
            v,l,em,E=B2(r0,h,sg)
            if v<best[0]: best=(v,h,sg*r0/h,l,em,E)
    return best
if __name__=='__main__':
    for r0 in (.57,.65,.75,.85,.95,1.,1.05,1.1,1.15,1.2):
        b=bound2(r0); rh=2*r0*np.log(np.sqrt(np.pi**2/4-r0**2)/(2*r0))
        print(f'{r0:.2f} rhombus {rh:.4f} bound {b[0]:.4f} diff {b[0]-rh:+.3f} at h={b[1]:.3f} sigma/smax={b[2]:.2f} lam={b[3]:.3f} emax={b[4]:.3f} E={b[5]:.3f}',flush=True)
