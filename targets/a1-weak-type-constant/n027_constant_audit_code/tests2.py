# Curated by Paata Ivanisvili
# Hostile audit, N027: (A) K steps are enough: 0 <= W_0 - W^h_K <= Q(Q-1)/K on one lattice; (B) [R], Theorem 18(b): g_{Q'} <= g_Q + Q'-Q;
# (C) Corollaries 3 and 4 with the values of the lower recursion. Calls ./solve in the present directory.
import numpy as np, subprocess, sys
def run(Q,K,n,B):
    subprocess.run(['./solve',str(Q),str(K),str(n),str(B),'x.bin','y.bin'],check=True,stdout=subprocess.DEVNULL); M=n+1
    r=lambda f: np.fromfile(f,dtype='f8').reshape(K+1,M,M)[K]; return r('x.bin'),r('y.bin')
n,B=120,12.; e=B/n; dg=np.arange(n+1)
for Q in (1.3,2.,3.5):
    lo,hi=run(Q,640,n,B); print('Q',Q,'fine enclosure width',float((hi-lo).max()))
    z=lambda g: e*np.argmax(g[dg,dg]<=1e-7); C=z(lo)
    for K in (2,3,5,10,20,40,80,160):
        l,h=run(Q,K,n,B); r=2*(Q-1)/K; ub=z(l)/(1-r**.5)**2 if r<1 else float('inf')
        print('  K %3d  max(W0_low-W_K)=%.5f max(W0_up-W_K)=%.5f bound %.5f min %.1e | upper recursion: min %.1e max %.5f | C_K %.2f <= C %.2f <= %.2f'%(K,(lo-l).max(),(hi-l).max(),Q*(Q-1)/K,(hi-l).min(),(h-lo).min(),(h-lo).max(),z(l),C,ub))
G={}
for Q in (1.5,1.8,2.,2.2,2.6,3.5): G[Q]=run(Q,320,n,B)
q=sorted(G); z=lambda g: e*np.argmax(g[dg,dg]<=1e-7)
for i in range(len(q)):
    for j in range(i+1,len(q)):
        d=G[q[j]][0]-G[q[i]][1]; t=2*(q[j]-q[i])/q[j]; print('(B) Q=%.1f Q\'=%.1f max(g_Q\' - g_Q)-(Q\'-Q) = %.5f;  C: %.2f <= %.2f <= %s'%(q[i],q[j],d.max()-(q[j]-q[i]),z(G[q[i]][0]),z(G[q[j]][0]),'%.2f'%(z(G[q[i]][0])/(1-t**.5)**2) if t<1 else 'inf'))
