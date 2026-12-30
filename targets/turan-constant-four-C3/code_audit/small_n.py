# Curated by Paata Ivanisvili
# Attempt to refute Theorem 5 for small n: maximise Psi_m/m = [h(b) - avg_E h - m log(|J|/|E|)]/m over p (frequencies, coefficients) and E (sublevel sets are optimal), J=[0,1], b=0.
# log 9 = 2.1972, log(2e) = 1.6931. Random search with local improvement, no proof.
import numpy as np, sys
rng=np.random.default_rng(5); N=1500; x=(np.arange(N)+.5)/N; t=np.arange(1,N+1)/N;
def fine(par,m,M=1_500_000):             # independent evaluation on a fine, randomly shifted grid, plain log|p|, |E| >= 0.006
    la=np.concatenate([[0.],np.cumsum(np.exp(par[:m]))]); c=par[m:2*m+1]+1j*par[2*m+1:3*m+2]; X=(np.arange(M)+rng.random(M))/M; p=np.zeros(M,complex)
    for j in range(m+1): p+=c[j]*np.exp(1j*la[j]*X)
    h=np.sort(np.log(np.abs(p)+1e-300)); g=(np.log(abs(c.sum()))-np.cumsum(h)/np.arange(1,M+1)+m*np.log(np.arange(1,M+1)/M))/m; k=int(.006*M); i=g[k:].argmax()+k; return g[i],(i+1)/M
L2e=np.log(2*np.e)
def psi(par,m):
    la=np.concatenate([[0.],np.cumsum(np.exp(par[:m]))]); c=par[m:2*m+1]+1j*par[2*m+1:3*m+2]
    e=np.exp(1j*np.outer(x,la)); p=np.abs(e @ c); dp=np.abs(e @ (c*la))   # mean of log|p| over a grid cell with a zero in it: log(|p'| D/2)-1
    h=np.sort(.5*np.log(p*p+(dp/N/(2*np.e))**2+1e-300)); h0=np.log(abs(c.sum())+1e-300)
    g=(h0-np.cumsum(h)/np.arange(1,N+1)+m*np.log(t))/m
    return g[9:].max()                      # at least 10 grid cells in E
for m in (1,2,3,4):
    best=-9
    for st in range(40):
        par=np.concatenate([rng.uniform(-3,3.5,m),rng.normal(size=2*m+2)]); 
        if st%3==0:                         # near a polynomial with an m-fold zero
            la=np.concatenate([[0.],np.cumsum(np.exp(par[:m]))]); z=np.exp(1j*rng.uniform(.3,1)*la)
            from math import comb
            q=np.array([comb(m,j)*(-1)**j for j in range(m+1)],float); par[:m]=rng.uniform(-3,0); la=np.arange(m+1)*np.exp(par[0]); tz=rng.uniform(.5,1); c=q*np.exp(-1j*la*tz); par[m:2*m+1]=c.real; par[2*m+1:]=c.imag
        f=psi(par,m); sg=.5
        for it in range(1500):
            y=par+sg*rng.normal(size=len(par))*(rng.random(len(par))<.5); g=psi(y,m)
            if g>f: par,f=y,g; sg=min(1.,sg*1.3)
            else: sg=max(1e-7,sg*.97)
        F=fine(par,m)
        if F[0]>best: best,Eb,bp=F[0],F[1],par.copy()
    print("m=%d best Psi_m/m = %.4f at |E| = %.4f, frequencies %s (log 2e = %.4f, log 9 = %.4f)"%(m,best,Eb,np.round(np.cumsum(np.exp(bp[:m])),3),L2e,np.log(9)),flush=True)
