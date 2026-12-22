# exploration: as lowlag / lowsig, but with |W| <= M(h') : if W in the section and |W|=d then the section contains a point at distance >= m(d) in the direction orthogonal to W,
# hence rho(pi/2)=h' >= (1/d^2+1/m(d)^2)^(-1/2)
from lowsig import *
dd=np.linspace(.6,M0-1e-9,4000); mm=np.array([m_of(d) for d in dd]); DD=1/np.sqrt(1/dd**2+1/np.maximum(mm,1e-9)**2)
def Mcap(h): 
    k=np.searchsorted(DD,h); return dd[min(k,len(dd)-1)]
def B2M(r0,h,sg,M,lams=np.linspace(0,4,121)):
    E=np.pi-2*np.hypot(r0,h); g1,e1=arcs(r0,h,sg,M=M,n=60); g2,e2=arcs(r0,h,-sg,M=M,n=60)
    p1=np.minimum(0,(g1[:,None]-lams*e1[:,None]).min(0)) if len(g1) else 0; p2=np.minimum(0,(g2[:,None]-lams*e2[:,None]).min(0)) if len(g2) else 0
    v=2*r0*np.log(h/(2*r0))+lams*E+p1+p2; k=np.argmax(v); return v[k],lams[k],(e1.max() if len(e1) else 0)+(e2.max() if len(e2) else 0),E
def bound3(r0,nh=36,ns=13,sig=True,H=.57):
    h1=np.sqrt(np.pi**2/4-r0**2); h0=max(H,m_of(r0)); best=(9,)
    for h in np.linspace(h0,min(h1,M0-1e-6),nh):
        M=max(min(M0,Mcap(h)),1.0001*max(r0,h))
        if Mcap(h)<r0-1e-3: continue
        if sig:
            for sg in np.linspace(0,h/r0,ns):
                v,l,em,E=B2M(r0,h,sg,M)
                if v<best[0]: best=(v,h,sg*r0/h,l,em,E,M)
        else:
            l,a,b,e,l1=lam(r0,h,M=M); E=np.pi-2*np.hypot(r0,h); v=2*r0*np.log(h/(2*r0))+l*E
            if v<best[0]: best=(v,h,1,l,e,E,M)
    return best
if __name__=='__main__':
    print('M cap at h=.57,.6,.7,.8,.9:',[round(Mcap(h),4) for h in (.57,.6,.7,.8,.9)])
    for r0 in (.57,.65,.75,.85,.95,1.,1.05,1.1,1.15,1.2):
        rh=2*r0*np.log(np.sqrt(np.pi**2/4-r0**2)/(2*r0)); out=[]
        for sig in (False,True):
            b=bound3(r0,sig=sig); out.append(f'{"sigma" if sig else "lagr"} {b[0]:.4f} diff {b[0]-rh:+.3f} h={b[1]:.3f} s={b[2]:.2f} lam={b[3]:.2f} emax={b[4]:.2f} E={b[5]:.2f} M={b[6]:.3f}')
        print(f'{r0:.2f} rh {rh:.4f} | '+' | '.join(out),flush=True)
