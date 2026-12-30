# Curated by Paata Ivanisvili
# n = 1, Gauss space: min over H of ||(r/2)H - (1/2) K phi'||^2 in L^2(|K|^(r-2) w) against (1/4) int |K|^r phi'' w
import numpy as np
rng=np.random.default_rng(1)
def H(z,D):
    out=[np.ones_like(z),z.copy()]
    for k in range(1,D): out.append(z*out[-1]-k*out[-2])
    s=1.0; res=[]
    for k in range(D+1):
        if k>0: s*=np.sqrt(k)
        res.append(out[k]/s)
    return np.array(res)
x,wx=np.polynomial.hermite_e.hermegauss(220); wx=wx/wx.sum()
for p in (2.0,2.5,3,4,8):
    r=p/(p-1); worst=-9
    for tau in (0.1,0.3,0.8):
        E=np.exp(2*tau); A=(E+1)/2; B=(E-1)/2
        Y,ET=np.meshgrid(np.sqrt(A)*x,np.sqrt(B)*x,indexing='ij'); W=np.outer(wx,wx); z=Y+1j*ET
        dphi=-E*(Y**2/A**2+ET**2/B**2)/2+0.5*(E/A+E/B)
        ddphi=Y**2*(E**2/A**3-E/A**2)+ET**2*(E**2/B**3-E/B**2)+0.5*(2*E/A-E**2/A**2+2*E/B-E**2/B**2)
        for trial in range(6):
            deg=rng.integers(1,6); c=(rng.normal(size=deg+1)+1j*rng.normal(size=deg+1))
            K=np.tensordot(c,H(z,max(deg,1))[:deg+1],1)
            g=np.abs(K)**(r-2)*W; rhs=0.25*np.sum(np.abs(K)**r*ddphi*W)
            D=deg+14; sc=np.exp(-tau*np.arange(D+1)); M=(H(z,D)*sc[:,None,None]).reshape(D+1,-1).T
            sq=np.sqrt(g).ravel(); b=0.5*(K*dphi).ravel()*sq; Mw=M*sq[:,None]
            h,*_=np.linalg.lstsq(Mw,b,rcond=1e-13); lhs=np.sum(np.abs(Mw @ h-b)**2)
            worst=max(worst,lhs/rhs)
    print("p",p,"largest quotient lhs/rhs",round(worst,6))
