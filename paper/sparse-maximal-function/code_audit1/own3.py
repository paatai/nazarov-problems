# Curated by Paata Ivanisvili
# N028M paper audit 1. (A) identity (2.6) and inequality (2.10)/(2.11) at x=0 for explicit F = sum c_j (i/pi)/(w+i s_j-a_j).
# (B) homogeneous pairs f = A_{+-}|u|^{-a}, g = B_{+-}|x|^{-(1-a)}: D[f,g] = C_{+-}/|z|; Theorem 1 would be false if C_+ = C_- = 0 for some A,B >= 0.
import numpy as np
rng=np.random.default_rng(11); tr=lambda y,h:y.sum(-1)*h
for test in range(4):
    m=rng.integers(1,4); a=rng.normal(size=m)*2; s=np.exp(rng.normal(size=m)*.7); c=np.exp(rng.normal(size=m))
    F=lambda w:sum(cj*(1j/np.pi)/(w+1j*sj-aj) for cj,sj,aj in zip(c,s,a)); dF=lambda w:-sum(cj*(1j/np.pi)/(w+1j*sj-aj)**2 for cj,sj,aj in zip(c,s,a))
    f=lambda u:F(u+0j).real; th=lambda t:np.angle(F(t+0j)); h=.02; p=np.arange(-16,16,h); u=np.exp(p); U=u[:,None]; T_=u[None,:]; R3=(U*U+T_*T_)**1.5
    fe,fo=(f(u)+f(-u))/2,(f(u)-f(-u))/2; te,to=(th(u)+th(-u))/2,(th(u)-th(-u))/2
    Pi=(4/(2*np.pi))*((fe[:,None]*to[None,:]*T_-fo[:,None]*te[None,:]*U)/R3*U*T_).sum()*h*h
    A=np.arange(-16,16,.01)      # tau = sqrt2 sin(phi): omega cos(phi) dphi = dtau/(pi sqrt(1-tau^2))
    J=200; phm=np.arcsin(np.cos((np.arange(J)+.5)*np.pi/(2*J))/np.sqrt(2)); S=0; low=9      # midpoint rule in the angle of tau, tau in (0,1); even in phi
    for q in phm:
        wp,wm=1j*np.exp(A+1j*q),1j*np.exp(A-1j*q); Fp,Fm=F(wp),F(wm); Lp,Lm=dF(wp)/Fp*wp,dF(wm)/Fm*wm
        TT=((Fp-Fm)*(Lp-Lm)).real.sum()*.01; VV=-(np.conj(Fp)*Lp-np.conj(Fm)*Lm).imag.sum()*.01; e=.5*TT+.5*np.tan(q)*VV; low=min(low,e/f(np.zeros(1))[0]); S+=e
    S/=J                                                                      # mean with the weight dtau/(pi sqrt(1-tau^2)) over (-1,1)
    f0=float(f(np.zeros(1))[0]); H0=float(F(0j).imag); t0=float(np.angle(F(0j))); print("(A) Pi(0) = %.6f ; f+theta Hf + mean of the area part = %.6f ; |F(0)| = %.6f ; smallest area part/f(0) = %.2e"%(Pi,f0+t0*H0+S,abs(F(0j)),low))
src=open(__file__.replace('own3.py','own1.py')).read().split("f1=lambda")[0]; import sys; sys.argv=['x','240','6144','0','0']; ns={}; exec(src,ns); x,D,po,ys,w=ns['x'],ns['D'],ns['po'],ns['ys'],ns['w']
worst=0; iz=[int(np.argmin(np.abs(x-z))) for z in (-3.,-2.,2.,3.)]; g=np.linspace(0,1,41)
for al in (.1,.2,.3,.4,.5,.6,.7,.8,.9):
    P=lambda e,sg:po(np.where((sg*x>0)&(np.abs(x)<60),np.maximum(np.abs(x),1e-9)**(-e),0)*(np.abs(x)>1e-6),.12)
    fs=[P(al,1),P(al,-1)]; gs=[P(1-al,1),P(1-al,-1)]; dd=np.array([[D(fi,gj)[iz]*np.abs(x[iz]) for gj in gs] for fi in fs]); Y=(1.,2.,3.,5.); fy=np.array([[po(fi,y)[iz] for y in Y] for fi in fs]); gy=np.array([[po(gj,y)[iz] for y in Y] for gj in gs]); b=(0,None)
    for t in g:
        for r in g:
            AA,BB=np.array([t,1-t]),np.array([r,1-r]); C=np.abs(np.einsum('i,j,ijk',AA,BB,dd)); M=(np.einsum('i,iyk',AA,fy)*np.einsum('j,jyk',BB,gy)).max(0)*np.abs(x[iz]); q=M.sum()/C.sum()
            if q>b[0]: b=(q,(round(t,3),round(r,3)),C.round(3).tolist())
    worst=max(worst,b[0]); print("(B) a=%.1f: largest M/|D| = %.3f at (A_+,B_+)=%s, |D||z| at z=-3,-2,2,3: %s"%(al,*b))
print("largest over the family %.3f"%worst)
