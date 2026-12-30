# Curated by Paata Ivanisvili
# Random test of the enclosures of own_main.cpp. Input smp.txt: lines 'S Psi1 Psi2 a1 a2 phi1 phi2 Um Up', printed by own_main.cpp
# with one additional printf after the computation of Um, Up for random cells.
import numpy as np
rng=np.random.default_rng(3); K0=2/(np.pi*np.sqrt(3)); M=1500; j=np.arange(1,M+1); N=j+.5
def leg(nm,x):
    P=np.empty(nm+1); P[0]=1; P[1]=x
    for m in range(1,nm): P[m+1]=((2*m+1)*x*P[m]-m*P[m-1])/(m+1)
    return P
def H(S,p): return np.where(S<=p,(1-p*p)*S,p*p*(1/(S+np.sqrt(max(S*S-p*p,0)))-S))
def G(z,p): return np.sign(z)*2*H(np.sin(abs(z)/2),p)
worst=[9,9]; tight=[]
data=np.loadtxt('smp.txt',usecols=range(1,9))
rng.shuffle(data)
for row in data[:700]:
    P1,P2,a1,a2,f1,f2,Um,Up=row
    for rep in range(2):
        Psi=P1+(P2-P1)*rng.choice([0,1,rng.random()]); a=a1+(a2-a1)*rng.choice([0,1,rng.random()]); ph=f1+(f2-f1)*rng.choice([0,1,rng.random()])
        p,q=np.sin(Psi/2),np.cos(Psi/2); PX=leg(M+1,np.cos(Psi)); v=PX[:M]-PX[2:]; u=np.sqrt(np.cos(a))*leg(M,np.sin(a))[1:]; w=np.sqrt(max(np.cos(ph),0))*leg(3*M+1,np.sin(ph))[3*j+1]
        s=(-1.)**(j+1)
        E=lambda eta,ww:np.sum(v*(u*ww-K0/(2*N)*(np.sin(N*(a+3*eta))+s*np.sin(N*(a-3*eta)))))
        Fm=K0*(G(a-3*ph,p)+G(a+3*ph,q))+E(-ph,s*w); Fp=-K0*(G(a+3*ph,p)+G(a-3*ph,q))-E(ph,w)
        worst[0]=min(worst[0],Um-Fm); worst[1]=min(worst[1],Up-Fp); tight.append((Um-Fm,Up-Fp))
t=np.array(tight); print('samples',len(t),'min(U-Phi): sigma<0 %.3e, sigma>0 %.3e; median gap %.3e %.3e'%(*worst,*np.median(t,axis=0)))
