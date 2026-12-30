# Curated by Paata Ivanisvili
# Proposition 8.3 (normalized L^q norms, constant independent of q). Every step of the proof is tested on random sums:
#  (a) mean of log(S/|P|) over G <= (n-1)(1+log(A'/|G|)), where A' is the smallest constant that (1.3) allows for this P (level sets G_s): |G_s| <= A' e^{-s/(n-1)}
#  (b) int_I |P|^q <= N_q^q (1+x((S/N_q)^q-1));  (c) q=0: int_I log|P| - log N_0 <= |E| (log S - log N_0)
#  (d) the final quotient log(||P||_q / N_q) / (psi(x)(n-1)) stays bounded, also for q -> 0 and q -> infinity
import numpy as np, math
rng=np.random.default_rng(8); M=4001; t=(np.arange(M)+.5)/M
psi=lambda x: math.log(math.log(1/x))**2/math.log(1/x)
viol=dict(a=0,b=0,c=0,jensen=0); worst={}; cnt=0
for it in range(2500):
    n=int(rng.integers(2,13)); W=float(rng.choice([.3,3,20,100,400])); om=rng.uniform(0,W,n); kind=rng.integers(0,3)
    if kind==0: c=rng.normal(size=n)+1j*rng.normal(size=n)
    elif kind==1: om=np.arange(n)*W/n; c=np.array([(-1)**k*math.comb(n-1,k) for k in range(n)],float)
    else: c=np.ones(n)
    P=np.abs(np.exp(1j*np.outer(t,om)) @ c)
    if P.max()<=1e-9*np.abs(c).sum(): continue
    x=float(rng.choice([.1,.05,.02,.005])); m=int(x*M)
    if rng.random()<.5: E=np.zeros(M,bool); E[np.argsort(-P)[:m]]=True           # top level set
    else: s=rng.integers(0,M-m); E=np.zeros(M,bool); E[s:s+m]=True               # an interval
    G=~E; g=G.mean(); e=E.mean(); S=P.max(); PG=np.maximum(P[G],1e-300); L=np.log(S/PG)
    Ls=np.sort(L)[::-1]; meas=(np.arange(1,len(Ls)+1))/M                          # |{L>=Ls_i}| = meas_i
    logA=np.max(np.log(meas)+Ls/(n-1)); lhs=L.mean()
    viol['a']+= lhs>(n-1)*(1+max(0,logA-math.log(g)))*(1+1e-9)+1e-9
    N0=math.exp(np.log(PG).mean()); I0=np.log(np.maximum(P,1e-300)).mean(); viol['c']+= I0-math.log(N0)>e*(math.log(S)-math.log(N0))+1e-9
    for q in [1e-4,1e-2,.1,.5,1,2,3,8,40]:
        Nq=S*np.mean((PG/S)**q)**(1/q); Iq=S*np.mean((P/S)**q)**(1/q)
        viol['jensen']+= N0>Nq*(1+1e-9)
        viol['b']+= Iq**q>Nq**q*(1+x*((S/Nq)**q-1))*(1+1e-9) if (S/Nq)**q<1e200 else 0
        r=math.log(Iq/Nq)/(psi(x)*(n-1)); worst[q]=max(worst.get(q,-9),r); cnt+=1
    r=(I0-math.log(N0))/(e*(n-1)); worst[0]=max(worst.get(0,-9),r)
print('cases',cnt,'violations',viol)
print('largest log(||P||_q/N_q)/(psi(x)(n-1)) by q (q=0: divided by |E|(n-1)):',{k:round(float(v),3) for k,v in sorted(worst.items())})
