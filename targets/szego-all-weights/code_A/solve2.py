# Curated by Paata Ivanisvili
# solve for rho_s in root coordinates: rho = r*prod|x-l_i|^2, Im l_i>0; no masses (generic case A(+-2)!=0)
from line_lib import *
def rho_of(r,lam):
    p=np.array([1.0+0j])
    for l in lam: p=Po.polymul(p,[-l,1.0])
    return r*np.real(Po.polymul(p,np.conj(p))),p
def moms(Wt,rho,n):
    R=Po.polyval(Wt.x,rho); return np.array([(Wt.x**j*Wt.nu/R).sum() for j in range(n+1)]),R
def newton(Wt,c,r,lam,itmax=80,tol=1e-12):
    d=Wt.d;k=Wt.k; lam=np.array(lam,dtype=complex)
    def res(r,lam):
        rho,_=rho_of(r,lam); m,R=moms(Wt,rho,d); return m-c
    f=res(r,lam); nf=np.abs(f).max()
    for it in range(itmax):
        if nf<tol: return r,lam,nf
        rho,p=rho_of(r,lam); R=Po.polyval(Wt.x,rho)
        # derivative of rho wrt r, Re l_i, Im l_i
        cols=[rho/r]
        for i in range(k):
            q=np.array([1.0+0j])
            for j in range(k):
                if j!=i: q=Po.polymul(q,[-lam[j],1.0])
            pr=r*np.real(Po.polymul(q,np.conj(q)))
            a,b=lam[i].real,lam[i].imag
            cols.append(Po.polymul(pr,[2*a,-2.0])); cols.append(Po.polymul(pr,[2*b]))
        J=np.zeros((d+1,d+1))
        for n,co in enumerate(cols):
            v=Po.polyval(Wt.x,co)*Wt.nu/R**2
            for j in range(d+1): J[j,n]=-(Wt.x**j*v).sum()
        st=np.linalg.lstsq(J,-f,rcond=None)[0]; t=1.0
        while t>1e-10:
            r2=r+t*st[0]; l2=lam+t*(st[1::2]+1j*st[2::2])
            if r2>0 and np.all(l2.imag>0):
                f2=res(r2,l2)
                if np.abs(f2).max()<nf*(1-1e-3*t): break
            t/=2
        else: return r,lam,nf
        r,lam,f=r2,l2,f2; nf=np.abs(f).max()
    return r,lam,nf
def Vof(Wt,rho): return (np.log(Po.polyval(Wt.x,rho)/Wt.Ax)*Wt.nu).sum()
def Ppoly(Wt,rho,c):   # P=-Phi'-2 rho^[1]
    d=Wt.d; r1=np.zeros(max(d,1))
    for n in range(1,d+1):
        for i in range(n): r1[i]+=rho[n]*c[n-1-i]
    P=-Wt.Phi.copy(); P[:len(r1)]-=2*r1; return P
def tail_rho(Wt,rho,P,p1):  # eta/p1^2, 4 rho eta=P^2-A^2(l^2-4)
    D=Po.polysub(Po.polymul(P,P),Po.polymul(Po.polymul(Wt.A,Wt.A),[-4,0,1]))
    q,rem=Po.polydiv(D[:2*Wt.d+1],4*rho); return q*p1**2,np.abs(rem).max()
if __name__=="__main__":
    rng=np.random.default_rng(3)
    for name,z in (("x^2",[0,0]),("x^4",[0]*4),("(x-1)^4",[1]*4),("x^2(x-1)^2",[0,0,1,1]),("x^6",[0]*6),("x^2(x-1)^4",[0,0,1,1,1,1])):
        Wt=Weight(z); k=Wt.k; out=[]
        for eps in (0.2,0.05,0.0125):
            q=[]; rm=0; bad=0
            for _ in range(10):
                zz=sorted(z)[::2]; lam=np.array([a+eps*(rng.normal()+1j*abs(rng.normal())+0.1j) for a in zz])
                rho,_p=rho_of(1.0,lam); c,R=moms(Wt,rho,Wt.d+2); rho=rho*c[0]; c=c/c[0]
                w0=data_from_moments(c); s=w0[:2*k]; y=w0[2*k:]; V=Vof(Wt,rho)
                P=Ppoly(Wt,rho,c); r1,rem=tail_rho(Wt,rho,P,s[1]); rm=max(rm,rem)
                w=w0.copy(); dy=max(1e-5,eps**(1+max(map(zz.count,zz))))*0.3*rng.normal(size=2); w[2*k:]+=dy
                ro=Po.polyroots(r1); lam1=ro[ro.imag>0]
                if len(lam1)!=k: bad+=1; continue
                r2,l2,nf=newton(Wt,moments(w[2:]),r1[-1],lam1)
                if nf>1e-10: bad+=1; continue
                e=tlocal(Wt,w)+Vof(Wt,rho_of(r2,l2)[0])-V
                e0=tlocal(Wt,w0)+Vof(Wt,r1)-V
                q.append((e/np.sum(dy**2),e0))
            q=np.array(q); out.append((eps,len(q),bad,"ratio %.3f..%.3f"%(q[:,0].min(),q[:,0].max()),"e(w0) %.1e rem %.1e"%(np.abs(q[:,1]).max(),rm)))
        print(name); [print("   ",o) for o in out]
