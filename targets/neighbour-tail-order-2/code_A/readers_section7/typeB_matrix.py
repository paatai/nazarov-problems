# Curated by Paata Ivanisvili
import numpy as np
from typeB_model import matrix
S2=np.sqrt(2.0)
rng=np.random.default_rng(7)
print("several exponents m_j = m + j m_1:  sigma*Q normalised by sqrt(Mdiag_j Mdiag_l); smallest eigenvalue, diagonal, largest off-diagonal")
bad=0
for tr in range(24):
    lp=rng.choice([0.0,0.0,0.02,0.3,1.0,3.0]); kappa=rng.choice([-1,1]); th=rng.uniform(0.1,np.pi/2-0.1)*rng.choice([-1,1])
    zeta=rng.uniform(1,2)*np.exp(1j*th); a,b=zeta.real,zeta.imag
    m=int(rng.choice([400,1600])); m1=int(6*np.sqrt(m)); ms=[m+j*m1 for j in range(5)]
    xc=S2/a*rng.uniform(1.05,6) if lp==0 else 10**rng.uniform(-6,0.5)
    ex=kappa*b>0
    Q,Main,Md,info=matrix(xc,lp,kappa,zeta,ms,n=300001,exit_side=ex)
    s=np.sign(b); D=np.sqrt(np.outer(Md,Md)); R=s*Q/D; ev=np.linalg.eigvalsh(R); off=np.abs(R-np.diag(np.diag(R))).max()
    if ev[0]<=0: bad+=1
    print(f"lp={lp:5.2f} xc={xc:8.1e} kappa={kappa:2d} zeta=({a:5.2f},{b:5.2f}) m={m} m1={m1} {'both' if ex else 'in  '} min eig={ev[0]:7.4f}  diag=[{np.diag(R).real.min():.3f},{np.diag(R).real.max():.3f}] off={off:.2e}  Q/Main=[{(np.diag(Q).real/Main).min():.4f},{(np.diag(Q).real/Main).max():.4f}]")
print("not positive:",bad)
