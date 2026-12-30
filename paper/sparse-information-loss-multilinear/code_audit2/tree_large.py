# Curated by Paata Ivanisvili
# n=1, example of Section 8.3 (core for w, peaks for sigma): recursion with level-independent ring integrals, J up to 2^20
from math import log2, ceil
def run(J,p,m,C5=4.0,N=40):
    r=m*p; rp=r/(r-1); pp=p/(p-1); L=max(4,ceil(C5*log2(J))); JL=J*L
    s=max(2,pp); chi=J**(1/s); t_=chi**(-rp); i0=5
    while 2.0**(4-i0)>t_: i0+=1
    d=2.0**(4-i0); lam=2.0**(-L)
    def ringpow(a,t0,t1):      # int t^{-a} dt * JL^{-a}
        return JL**(-a)*((t1**(1-a)-t0**(1-a))/(1-a) if abs(a-1)>1e-12 else __import__('math').log(t1/t0))
    aw,as_=1.0,-1/(r-1)
    # normalized masses of the part of D_I that is not in D_{I+},D_{I-}, |I|<=J-2, cumulative over nodes
    def part(a,g,s_):
        nodes=[]; tot=0
        for i in range(L,2,-1):
            t0=lam/2 if i==L else 2.0**(-i-1); tot+=2*ringpow(a,t0,2.0**(-i)); nodes.append(tot)
        rest=2*ringpow(a,1/8,1/4)+2*ringpow(a,1/8,3/16)
        # peak
        pk=[];q=0
        for i in range(i0,3,-1):
            A,B=(0,2.0**(-i)) if i==i0 else (2.0**(-i-1),2.0**(-i)); M=1 if i==i0 else 20
            for j in range(M):
                x=A+(B-A)*(j+.5)/M; q+=2*(B-A)/M*(JL*(.25-x))**(-a)*max(16*x,d)**(-2*g)
            pk.append(q)
        return nodes,rest,pk
    nw,rw,pw=part(aw,-(r-1),0); ns,rs,ps=part(as_,1.0,0)
    fw=(1/(2*lam))**aw*lam; fs=(1/(2*lam))**as_*lam
    W=4.0; S=4.0**as_
    # level J-1 treated like the others (changes only constants)
    sup=0
    for k in range(J-1,-1,-1):
        w=W*fw; g=S*fs
        if k in (0,1,2,J-1,J-2,J//2):
            for i in range(L,2,-1):
                R=2.0**(-i); a=(w+nw[L-i])/(2*R)*((g+ns[L-i])/(2*R))**(r-1); sup=max(sup,a)
        W=2*(w+nw[-1])+rw+pw[-1]; S=2*(g+ns[-1])+rs+ps[-1]
        sup=max(sup,W*S**(r-1))
    return L,sup/(JL*chi**r),W,S**(r-1)/(JL*chi**r), ps[-1]**(r-1)/(JL*chi**r)
for m,p in ((3,2.0),(2,3.0),(2,2.0),(3,1.5)):
    for e in (8,10,12,14,16,18,20):
        o=run(2**e,p,m); print(m,p,"J=2^%d"%e,"L=%d"%o[0],"sup alpha/pred %.3e  w(D0) %.3g  sigma(D0)^{r-1}/pred %.3e  sigma(B0)^{r-1}/pred %.3e"%o[1:])
