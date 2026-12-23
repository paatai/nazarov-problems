# Curated by Paata Ivanisvili
# Audit, written from the statement of Theorem 1 only. Sums of n exponentials (n large) with prescribed n-1 zeros: coefficients by linear algebra in high precision,
# all other zeros in |z| <= R as roots of the Taylor polynomial (certified ball arithmetic of FLINT). Printed: the largest value of (N(z0,r)-(n-1))/r over all discs
# D(z0,r) inside |z| <= R with centre 0 or at one of the zeros, r = distance to a zero, r >= 0.05. Theorem 1 says that it is bounded by an absolute constant (Delta = 1).
import sys, math, random, time
from flint import acb, arb, acb_mat, acb_poly, ctx
def disc(m,rng): return [cis(rng.random())*math.sqrt(rng.random()) for _ in range(m)]
def cis(t): return complex(math.cos(2*math.pi*t),math.sin(2*math.pi*t))
def hexa(m):                                    # m points of a hexagonal grid filling the unit disc
    L=sorted(((abs(a+b*cis(1/6)),a+b*cis(1/6)) for a in range(-30,31) for b in range(-30,31)),key=lambda t:(round(t[0],9),round(math.atan2(t[1].imag,t[1].real),9)))[:m]
    R=max(t[0] for t in L) or 1; return [t[1]/R for t in L]
def setof(kind,m,rng):
    if m==0: return []
    if kind=='circle': return [cis(k/m) for k in range(m)]
    if kind=='random': return disc(m,rng)
    if kind=='rcircle': return [cis(rng.random()) for _ in range(m)]
    if kind=='grid': return hexa(m)
    if kind=='segment': return [complex(0,-1+2*(k+.5)/m) for k in range(m)]
    if kind=='two': return [(1 if k%2 else -1)*(1-1e-3*rng.random())*cis(1e-3*rng.random()) for k in range(m)]
    if kind=='three': return [cis((k%3)/3)*(1-1e-3*rng.random())*cis(1e-3*rng.random()) for k in range(m)]
    if kind=='point': return [1e-3*cis(k/m)*(1+.3*(k%2)) for k in range(m)]
def run(n,fk,zk,a,Rfac,rng):
    R=max(Rfac*n,1.5*a,6); M=int(max(3.2*R*1.6+60,2*n+40)); ctx.prec=int(200+8*n+6*R+(0 if fk in('circle','random','rcircle','grid','segment') else 22*n)+(22*n if zk in('two','three','point') else 0)+6*n*max(0,math.log2(n/max(a,.02))))
    pert=lambda w: acb(w.real+1e-9*rng.random(),w.imag+1e-9*rng.random())
    lam=[pert(w*(1-1e-8)) for w in setof(fk,n,rng)]; zs=[pert(a*w) for w in setof(zk,n-1,rng)]
    if n>1:
        A=acb_mat([[ (lam[k]*z).exp() for k in range(n-1)] for z in zs]); b=acb_mat([[-(lam[n-1]*z).exp()] for z in zs]); s=A.solve(b); c=[s[i,0] for i in range(n-1)]+[acb(1)]
    else: c=[acb(1)]
    co=[]; pw=c[:]; f=acb(1); RR=acb(R)
    for m in range(M+1):
        t=acb(0)
        for x in pw: t+=x
        co.append(t*f); pw=[x*l for x,l in zip(pw,lam)]; f=f*RR/(m+1)
    P=acb_poly(co); rt=[complex(x) *R for x in P.roots(maxprec=4*ctx.prec)]
    Z=[z for z in rt if abs(z)<=R]; best=(-9,0,0,0); t0=len([1 for z in zs if min(abs(complex(z)-w) for w in Z)<1e-6]) if n>1 else 0
    for c0 in [0j]+Z:
        d=sorted(abs(z-c0) for z in Z); lim=R-abs(c0)
        for i,x in enumerate(d):
            if x>lim: break
            r=max(x,.05); v=(i+1-(n-1))/r
            if v>best[0] and (i+1==len(d) or d[i+1]>x+1e-9): best=(v,i+1,r,abs(c0))
    d0=sorted(abs(z) for z in Z); return best,t0,len(Z),R
if __name__=='__main__':
    n=int(sys.argv[1]); T=float(sys.argv[2]); rng=random.Random(int(sys.argv[3])); Rfac=float(sys.argv[4]) if len(sys.argv)>4 else 2.0; t=time.time(); top=[]; cnt=0; bad=0
    combos=[(f,z,a*n) for f in('circle','random','grid','rcircle','segment','three','two') for z in('point','two','circle','random','grid','three') for a in(.12,.3,.6,1.0)]; rng.shuffle(combos)
    for f,z,a in combos:
        if time.time()-t>T: break
        try: b,t0,tot,R=run(n,f,z,a,Rfac,rng)
        except Exception as e: bad+=1; continue
        if t0!=n-1: bad+=1; continue
        cnt+=1; top.append((b[0],b[1],b[2],b[3],f,z,a,tot,R))
    top.sort(reverse=True); print('n=%d: %d configurations (%d skipped: precision), largest excess/r = %.4f'%(n,cnt,bad,top[0][0]))
    for x in top[:4]: print('     excess/r=%.4f: %d zeros in a disc of radius %.3f (|centre|=%.2f); frequencies %s, prescribed zeros %s of radius %.2f; %d zeros in |z|<=%.0f'%x)
    sys.stdout.flush()
