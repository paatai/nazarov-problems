# Curated by Paata Ivanisvili
# Theorem E.1 on K = [-1,1] at z = 2: |log|w_n(2)| - n(g(2) + log(1/2))| <= 2 H M_n, H = sup d omega_2/d mu = (rho^2-1)/(rho-1)^2, rho = 2+sqrt 3; and power sums sum x_j
import numpy as np
rng=np.random.default_rng(3); G=20000; P=np.cos(np.pi*(np.arange(G)+.5)/G); rho=2+3**.5; H=(rho**2-1)/(rho-1)**2; g=np.log(rho)
for tau,mode in ((1.0,'leja'),(0.5,'rand'),(0.1,'pile'),(0.02,'pile')):
    lw=np.zeros(G); X=[]; alive=np.ones(G,bool); worst=-9; wp=0
    for n in range(1,1001):
        if n==1: j=int(rng.integers(G))
        else:
            mx=lw[alive].max(); ok=np.where(alive&(lw>=mx+np.log(tau)))[0]
            if mode=='leja': j=ok[np.argmax(lw[ok])]
            elif mode=='rand': j=int(rng.choice(ok))
            else: j=ok[np.argmin(abs(P[ok]-X[-1]))]
        X.append(P[j]); alive[j]=False
        with np.errstate(divide='ignore'): lw+=np.log(np.abs(P-P[j]))
        M=lw.max()-n*np.log(.5); dev=np.log(np.abs(2-np.array(X))).sum()-n*(g+np.log(.5))
        worst=max(worst,abs(dev)/(2*H*max(M,1e-9))); wp=max(wp,abs(sum(X)))
    print('%-5s tau=%.2f  max_n |dev|/(2 H M_n) = %.3f   max_n |sum x_j| = %.2f   M_1000=%.2f'%(mode,tau,worst,wp,M),flush=True)
