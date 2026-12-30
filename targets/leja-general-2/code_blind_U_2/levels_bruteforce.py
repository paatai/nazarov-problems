# Curated by Paata Ivanisvili
# brute-force check of Lemma 5(a),(b) on small configurations (all states, all clusters, incl. two outer clusters)
import numpy as np, itertools as it, sys
def run(p,X,M,G,eps0,g,alpha):
    b=np.cos(alpha/2); th=np.pi*(np.arange(p)+.5)/p; t=2*np.arccos(b*np.cos(th)); Lam=np.exp(1j*t); dr=np.sin(th)/(p*np.sin(t/2))
    r=float(X)**(np.arange(M)-M); taus=[sum(8.0**-(i+1)*e for i,e in enumerate(et)) for et in it.product((0,1),repeat=G)]
    C=[];Sg=[];lay=[];site=[]
    for la in range(M):
        for k in range(p):
            c=r[la]*Lam[k]; d=r[la]*dr[k]
            for tau in taus: C.append(c+d*tau/10);Sg.append(eps0*8.0**-G*d/10);lay.append(la);site.append((la,k) if tau==0 else None)
    C+= [0,2.5,-2.2+.4j]; Sg+=[eps0*r[0],1/(100*p),1/(100*p)]; lay+=[-1,M,M]; site+=[None]*3
    C=np.array(C,complex);Sg=np.array(Sg);lay=np.array(lay);nI=len(C)
    main=np.array([s is not None for s in site])
    LS=[np.log(np.abs(1-C[:,None]/(r[la]*Lam)[None,:])+0) for la in range(M)]  # [cluster,site]; -inf on own site
    P=np.array([L.sum(1) for L in LS])  # M x nI
    U=[]
    for la in range(M):
        ss=np.log(np.abs(1-(r[la]*Lam)[:,None]/(r[la]*Lam)[None,:]))
        for q in range(p):
            for sub in it.combinations(range(p),q):
                sub=list(sub); rest=[k for k in range(p) if k not in sub]
                lu=ss[np.ix_(rest,sub)].sum(1) if sub else np.zeros(len(rest))
                U.append((la,sub,rest,lu,-2*la-lu.max()))
    beta=np.full(nI,-np.inf)
    for I in range(nI):
        if main[I]: beta[I]=-2*lay[I]+P[:lay[I],I].sum()
    non=np.where(~main)[0]
    for la,sub,rest,lu,y in U:
        Pi=P[:la][:,non].sum(0)+(LS[la][non][:,sub].sum(1) if sub else 0)
        beta[non]=np.maximum(beta[non],y+Pi+np.abs(la-lay[non]))
    beta[non]+=g
    worst=np.inf; wmain={}; eqbad=0; ratio=[]
    for la,sub,rest,lu,y in U:
        with np.errstate(invalid='ignore'):
            for I in range(nI):
                k=lay[I]-la; s=site[I]
                if s is not None and s[0]==la and s[1] in rest:
                    ups=beta[I]-P[:la,I].sum()-(LS[la][I,sub].sum() if sub else 0)-y
                    eqbad=max(eqbad,abs(ups-(lu.max()-lu[rest.index(s[1])]))); continue
                inV = s is not None and (s[0]<la or (s[0]==la and s[1] in sub))
                if inV:
                    tot=0
                    for mu in range(la):
                        a=LS[mu][I]; tot+= a[np.arange(p)!=s[1]].sum() if mu==s[0] else a.sum()
                    if sub: tot+= sum(LS[la][I,q] for q in sub if not (s[0]==la and q==s[1]))
                    ups=beta[I]+np.log(abs(C[I])/(3*Sg[I]))-tot-y
                else: ups=beta[I]-P[:la,I].sum()-(LS[la][I,sub].sum() if sub else 0)-y
                key=('inV' if inV else ('main' if s is not None else 'other'),k)
                wmain[key]=min(wmain.get(key,np.inf),ups-abs(k))
    print('p',p,'X',X,'M',M,'G',G,'g',g,'| max error in the formula for c in Lambda_l\\S:',eqbad)
    print('  min of Upsilon-|k| by type and k:',{k:round(v,2) for k,v in sorted(wmain.items())})
run(6,20,3,1,0.05,6,0.6)
run(6,7,4,2,0.01,6,0.6)
run(8,12,3,3,0.01,8,0.7)
