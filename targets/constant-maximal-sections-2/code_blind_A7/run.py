# Curated by Paata Ivanisvili
import numpy as np, subprocess, sys
def rinv_sup(F, z, w, B):
    """sup norm of R^{-1} applied to the even part (deg<=B) of F on the grid (z_i, 2 pi j/(2B+2)); also returns relative tail"""
    NL=2*B+2; Fm=np.fft.rfft(F,axis=1)/NL
    P0=np.zeros(B+1); P0[0]=1
    for l in range(2,B+1,2): P0[l]=-P0[l-2]*(l-1)/l
    G=np.zeros((B+1,B+2),complex); s=np.sqrt(1-z*z); pmm=np.ones(B+1)/np.sqrt(2.0)
    en=np.zeros(B+1)
    for m in range(0,B+1):
        if m>0: pmm=pmm*s*np.sqrt((2*m+1)/(2*m))
        P=[pmm]
        if m<B: P.append(np.sqrt(2*m+3)*z*pmm)
        for l in range(m+2,B+1):
            a=np.sqrt((4*l*l-1)/(l*l-m*m)); b=np.sqrt(((l-1)**2-m*m)/(4*(l-1)**2-1)); P.append(a*(z*P[-1]-b*P[-2]))
        P=np.array(P); ls=np.arange(m,B+1); ev=(ls%2==0)
        if not ev.any(): continue
        c=P[ev] @ (w*Fm[:,m]); en[ls[ev]]+=(1 if m==0 else 2)*np.abs(c)**2
        G[:,m]=(c/(2*np.pi*P0[ls[ev]])) @ P[ev]
    tau=np.fft.irfft(G*NL,n=NL,axis=1)
    return tau, en
def run(lam,B,NT):
    z,w=np.polynomial.legendre.leggauss(B+1); z.tofile('nodes.bin')
    subprocess.check_call(['./wave',str(lam),str(B),str(NT)])
    o=np.fromfile('out.bin').reshape(B+1,2*B+2,4)
    E,S0,Sc,M=[o[:,:,i] for i in range(4)]
    res={}
    for name,F in (('E',E),('E-S0',E-S0),('E-Scontrol',E-Sc)):
        tau,en=rinv_sup(F,z,w,B); res[name]=(np.abs(tau).max(), np.sqrt((tau**2*w[:,None]).sum()*np.pi/(B+1)/(4*np.pi)), np.sqrt(en[int(.95*B):].sum()/en.sum()))
    print(f"lam={lam:6.1f} B={B} NT={NT} sup|M|={np.abs(M).max():.4f} "+" ".join(f"[{k}: sup tau={v[0]:.4f} rms={v[1]:.5f} tail={v[2]:.1e}]" for k,v in res.items()),flush=True)
if __name__=='__main__':
    for a in sys.argv[1:]:
        lam,B,NT=a.split(','); run(float(lam),int(B),int(NT))
