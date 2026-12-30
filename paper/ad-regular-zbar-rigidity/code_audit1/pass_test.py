# Curated by Paata Ivanisvili
"""Paper audit 1, note (d): test of Sections 5 and 6 of the paper on random atomic measures.

C(z) = sum m_k/(z-a_k) with 6 atoms, a vertical line that separates them, b = a circle around the atoms on the right,
t = r e^{i phi}, D_b(t) = int_b e^{tC} dz.  For every critical point of C the two ascending lines are followed to their ends.
M_0 = height of the highest critical point whose two lines end on different sides of the line ("separating pass").
Lemma 6.2 gives n^1 = -1 for the end e^1 on the right and n^2 = +1, so by Lemma 6.3
    D_b(re^{i phi}) = (1+o(1)) (-i) sqrt(2 pi e^{-i phi}/(C''(zeta) r)) e^{t C(zeta)},  root in the direction of e^1.
Output: the ratio of D_b (trapezoidal rule, high precision) and this main term.  One to three minutes."""
import numpy as np, mpmath as mp
mp.mp.dps=60; rng=np.random.default_rng(5); done=0; tr=0
while done<12 and tr<200:
    tr+=1; n=6; a=rng.uniform(-1,1,n)+1j*rng.uniform(-1,1,n); m=rng.uniform(.5,1.5,n); a=a[np.argsort(a.real)]
    g=np.diff(a.real)[1:n-2]; k=1+int(np.argmax(g)); 
    if g.max()<.35: continue
    c=(a[k].real+a[k+1].real)/2; H=lambda z:z.real>c; phi=rng.uniform(0,2*np.pi); e=np.exp(1j*phi)
    C=lambda z:(m/(z-a)).sum(); C1=lambda z:-(m/(z-a)**2).sum(); C2=lambda z:2*(m/(z-a)**3).sum()
    P=np.zeros(1,complex)
    for i in range(n): P=np.polyadd(P,m[i]*np.poly(np.repeat(np.delete(a,i),2)))
    best=None; ok=True; sep=[]; oth=[]
    for z in np.roots(P):
        for _ in range(5): z=z-C1(z)/C2(z)
        d=np.sqrt(np.conj(e)/C2(z)); d/=abs(d); ends=[]
        for s in(1,-1):
            y=z+s*d*1e-3; q=0
            while abs(y-a).min()>1e-3 and abs(y)<30 and q<20000:
                h=.02*abs(y-a).min(); f=lambda v:(lambda w:w/abs(w))(np.conj(e)/C1(v)); k1=f(y); k2=f(y+h/2*k1); y=y+h*k2; q+=1
            ends.append(a[np.argmin(abs(y-a))] if abs(y)<30 and q<20000 else None)
        p=(e*C(z)).real
        if None in ends: 
            if p>0: ok=False
            continue
        (sep if H(ends[0])!=H(ends[1]) else oth).append(float(p))
        if H(ends[0])!=H(ends[1]) and (best is None or p>best[0]): best=(p,z,d if H(ends[0]) else -d)
    if not ok or best is None or best[0]<=.2: continue
    p,z,d=best; R=4.0; y0=a.imag.mean(); cen=c+R+1j*y0; ins=abs(a-cen)<R-.03
    if (ins!=(a.real>c)).any() or abs(abs(a-cen)-R).min()<.12: continue
    out=[]
    for r in(15,45):
        uu=cen+R*np.exp(2j*np.pi*np.arange(4000)/4000); pm=max((e*C(q)).real for q in uu); mp.mp.dps=int(30+r*(pm-p)/2.3); N=int(4000+r*pm*45); t=mp.mpc(e)*r; S=mp.mpc(0)
        for j in range(N):
            u=mp.expjpi(mp.mpf(2*j)/N); w=mp.mpc(cen)+R*u; S+=mp.exp(t*mp.fsum(m[i]/(w-mp.mpc(a[i])) for i in range(n)))*u
        S*=2j*mp.pi*R/N; pr=-1j*d*mp.sqrt(2*mp.pi/(abs(C2(z))*r))*mp.exp(t*mp.mpc(C(z))); out.append(complex(S/pr))
    done+=1; sep.sort(reverse=True); oth.sort(reverse=True)
    print("M0=%.3f  next separating pass %s  highest other pass %s  ratio at r=15: %.3f%+.3fi  at r=45: %.3f%+.3fi"%(p,"%.3f"%sep[1] if len(sep)>1 else "-","%.3f"%oth[0] if oth else "-",out[0].real,out[0].imag,out[1].real,out[1].imag),flush=True)
print("configurations",done,"tried",tr)
