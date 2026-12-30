# Curated by Paata Ivanisvili
# Audit check 8: the trial functions of Proposition 11.2, Step 1: (-<J_x u,u>-2||u||^2)/||u||^2 against delta/3,
# u_n=(-1)^n g_n(1+tau U_n), tau=1/(4 mu^2), g = tent on l=ceil(C1/(eta mu)) sites; and the scaling N_b, H_A of Step 2.
import numpy as np
for mu in [0.2,0.1,0.05]:
    for eta in [0.1,mu**2]:
        th=1-np.cos(mu); de=eta**2*th**2/(8*mu**2); tau=1/(4*mu**2); row=[]
        for C1 in [20,60,200]:
            l=int(np.ceil(C1/(eta*mu))); L=l+10; j=np.arange(2*L); x=eta*np.cos(mu*j+0.7*0); p=1+0.5*x[0::2]; q=x[1::2]
            n=np.arange(L-1); U=np.append(0.5*(x[2*n]-2*x[2*n+1]+x[2*n+2]),0)
            g=np.zeros(L); g[2:2+l]=1-abs(2*(np.arange(l)+0.5)/l-1); v=g*(1+tau*U); u=v*(-1.0)**np.arange(L)
            Q=-(np.sum(q*u*u)+2*np.sum(p[1:]*u[1:]*u[:-1]))-2*np.sum(u*u); row.append(Q/np.sum(u*u)/de)
        print(f"mu={mu} eta={eta:.4f}: quotient/delta for C1=20,60,200: "+', '.join(f"{r:.4f}" for r in row)+"  (needed: >= 1/3)")
