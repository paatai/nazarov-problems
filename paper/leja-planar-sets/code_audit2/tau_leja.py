# Curated by Paata Ivanisvili
# tau-Leja sequences with bad choices: (A) random admissible point, (B) admissible point closest to the centre / inside the square (Theorem 3), (C) smallest admissible value
import numpy as np
from leja_num import poly,cantor,lebesgue
rng=np.random.default_rng(3)
def seq(Z,n,tau,rule,start):
    x=[start];L=np.log(np.abs(Z-start)+1e-300)
    for j in range(1,n):
        ad=np.where(L>=L.max()+np.log(tau))[0]
        if rule=='random': i=ad[rng.integers(len(ad))]
        elif rule=='inner': i=ad[np.argmin(np.abs(Z[ad]-Z.mean()))]
        else: i=ad[np.argmin(L[ad])]
        x.append(Z[i]);L=L+np.log(np.abs(Z-Z[i])+1e-300)
    return np.array(x)
sq=np.array([0,1,1+1j,1j])/np.sqrt(2);m=6001
B=poly(sq,m); g=(1-np.cos(np.pi*np.linspace(0,1,301)))/2/np.sqrt(2); full=np.concatenate([B,(g[1:-1][:,None]+1j*g[1:-1][None]).ravel()])
tr=poly(np.array([0,1,.5+np.sqrt(3)/2*1j]),m); be=poly(np.array([np.exp(1j*np.pi/3),0,1]),m,False); ca=np.concatenate([poly(sq[[1,2,3,0]],m,False),cantor(12)*(sq[1]-sq[0])+sq[0]])
for nm,Z in (('closed square',full),('square boundary',B),('triangle',tr),('bent 60',be),('square, one side Cantor',ca)):
    for tau in (0.5,0.1):
        for rule in ('random','inner','smallest'):
            x=seq(Z,240,tau,rule,Z[len(Z)//3]); r=[]
            for n in (30,60,120,240):
                L,_,h=lebesgue(Z,x[:n]); r.append('%.3g'%L)
            ins=np.mean((x.real>1e-9)&(x.imag>1e-9)&(x.real<1/np.sqrt(2)-1e-9)&(x.imag<1/np.sqrt(2)-1e-9)) if 'closed' in nm else 0
            print('%-24s tau %.1f %-9s Lambda_30,60,120,240: %s  log L/log n = %.2f  inner nodes %.2f'%(nm,tau,rule,' '.join(r),np.log(L)/np.log(240),ins),flush=True)
