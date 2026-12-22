# Curated by Paata Ivanisvili
# Covering check in exact arithmetic: every admissible (c,v0,w0) lies in the box of a certificate, or in the corner near the ball, or is excluded by r>=1.
#   admissible: 1<=c<=cmax, v0>=1, v0>=q* c/g_n, v0<=c^n, v0^3<=w0<=wmax
import sys, json
from fractions import Fraction as Fr
from bisect import bisect_left
import verify as V
def ranges(n,cmax,wmax,N=3000):
    """c<cmax and w0<wmax for every solution.  c: r<=1, r^2>=(q* c)^2/((n+2) q^2 T_max(q)), and q^2 T_max(q)=J2/(4 J0^3) increases with q<=g_n.
       w0<=R^3 (E rho^(n-1)=1), R<=R/r<=(T_max/T_min)^(1/2), maximum over 1/2<=q<=g_n on a grid (both functions decrease)"""
    g=V.gmax(n); lo,hi=Fr(1,10**6),Fr(1)
    for _ in range(40):
        m=(lo+hi)/2; m=Fr(round(m*2**48),2**48)
        if m/(2*V.J(n,m,0))>=g: hi=m
        else: lo=m
    a=(V.qstar(n)[0]*Fr(cmax))**2>(n+2)*V.J(n,hi,2)/(4*V.J(n,hi,0)**3)
    q=[Fr(1,2)+(g-Fr(1,2))*k/N for k in range(N+1)]; rat=max(V.Tmax_up(n,q[k])/V.Tmin_lo(n,q[k+1]) for k in range(N)); return a and rat**3<Fr(wmax)**2, float(rat)**.5
def cover(n,boxes,corner,strips,cmax,wmax,tol=Fr(1,10**9),verbose=True):
    q0,g=V.qstar(n)[0],V.gmax(n); B=[tuple(Fr(z) for z in b) for b in boxes]
    for a,b,w in ([(1,corner[0],corner[1])] if corner else [])+list(strips): B.append((Fr(a),Fr(b),Fr(0),Fr(10),Fr(1),Fr(w)))
    C=sorted({b[0] for b in B}|{b[1] for b in B}|{Fr(1),Fr(cmax)}); W=sorted({b[4] for b in B}|{b[5] for b in B}|{Fr(1),Fr(wmax)}); C=[z for z in C if 1<=z<=Fr(cmax)]; W=[z for z in W if 1<=z<=Fr(wmax)]
    bad=[]; cells=0
    def cbrt(x):          # upper bound for the cube root
        r=Fr(float(x)**(1/3)*(1+1e-12)); assert r**3>=x; return r
    def excluded(ca,cb,va,vb,wa,wb,dep=0):
        """no solution with these parameters: v0^3>w0, v0>c^n, v0<q*c/g or r>=1"""
        va=max(va,Fr(1)); vb=min(vb,cbrt(wb))
        if va**3>wb or va>cb**n or vb<q0*ca/g: return True
        if 2*V.qstar(n)[1]*cb<va: return True           # q=q* c/v0>=1/2 always
        if V.rlo(n,ca,min(vb,cb**n),wa)>=1: return True
        if dep>=12: return False
        d=dep%3
        if d==0: m=(va+vb)/2; return excluded(ca,cb,va,m,wa,wb,dep+1) and excluded(ca,cb,m,vb,wa,wb,dep+1)
        if d==1: m=(wa+wb)/2; return excluded(ca,cb,va,vb,wa,m,dep+1) and excluded(ca,cb,va,vb,m,wb,dep+1)
        m=(ca+cb)/2; return excluded(ca,m,va,vb,wa,wb,dep+1) and excluded(m,cb,va,vb,wa,wb,dep+1)
    for ca,cb in zip(C,C[1:]):
        Bc=[b for b in B if b[0]<=ca and b[1]>=cb]
        for wa,wb in zip(W,W[1:]):
            cells+=1; lo=max(Fr(1),q0*ca/g); top=min(cb**n,wb)      # v0>=lo, so w0>=lo^3; v0<=w0^(1/3)<=w0
            if lo**3>wb or lo>cb**n: continue
            w_=max(wa,lo**3); J=sorted((b[2]-tol,b[3]+tol) for b in Bc if b[4]-tol<=w_ and b[5]+tol>=wb)       # the boxes were verified with an additional margin tol
            gaps=[]; x=lo
            for a,b in J:
                if a>x: gaps.append((x,a))
                x=max(x,b)
            if x**3<wb and x<cb**n: gaps.append((x,min(top,cb**n)))
            for a,b in gaps:
                if a**3>wb or a>cb**n: continue
                if not excluded(ca,cb,a,b,wa,wb): bad.append(tuple(float(z) for z in (ca,cb,a,b,wa,wb)))
    if verbose: print('n =',n,'boxes',len(boxes),'elementary (c,w0)-cells',cells,'uncovered',len(bad),bad[:6])
    return not bad
if __name__=='__main__':
    # python3 cover.py n boxes.json corner.json strips.json cmax wmax
    n=int(sys.argv[1]); L=[json.loads(z)['box'] for z in open(sys.argv[2])]; cor=json.loads(open(sys.argv[3]).read()); S=[json.loads(z) for z in open(sys.argv[4])]
    print('ranges c<%s, w0<%s:'%(sys.argv[5],sys.argv[6]),ranges(n,sys.argv[5],sys.argv[6])); print(cover(n,L,(cor['c0'],cor['wm']),[(x['c1'],x['c0'],x['wm']) for x in S],sys.argv[5],sys.argv[6]))
