# Curated by Paata Ivanisvili
# Covering check in exact arithmetic: every admissible (c,v0,w0) lies in the box of a certificate, or in the corner near the ball, or is excluded by r>=1.
#   admissible: 1<=c<=cmax, v0>=1, v0>=q* c/g_n, v0<=c^n, v0^3<=w0<=wmax
import sys, json
from fractions import Fraction as Fr
from bisect import bisect_left
import verify as V
def cover(n,boxes,corner,cmax,wmax,tol=Fr(1,10**9),verbose=True):
    q0,g=V.qstar(n)[0],V.gmax(n); B=[tuple(Fr(z) for z in b) for b in boxes]
    if corner: B.append((Fr(1),Fr(corner[0]),Fr(0),Fr(10),Fr(1),Fr(corner[1])))
    C=sorted({b[0] for b in B}|{b[1] for b in B}|{Fr(1),Fr(cmax)}); W=sorted({b[4] for b in B}|{b[5] for b in B}|{Fr(1),Fr(wmax)}); C=[z for z in C if 1<=z<=Fr(cmax)]; W=[z for z in W if 1<=z<=Fr(wmax)]
    bad=[]; cells=0
    def excluded(ca,cb,va,vb,wa,wb,dep=0):
        """no solution with these parameters: v0^3>w0, v0>c^n, v0<q*c/g or r>=1"""
        va=max(va,Fr(1))
        if va**3>wb or va>cb**n or vb<q0*ca/g: return True
        if 2*V.qstar(n)[1]*cb<va: return True           # q=q* c/v0>=1/2 always
        if V.rlo(n,ca,min(vb,cb**n),wa)>=1: return True
        if dep>=9: return False
        d=dep%3
        if d==0: m=(va+vb)/2; return excluded(ca,cb,va,m,wa,wb,dep+1) and excluded(ca,cb,m,vb,wa,wb,dep+1)
        if d==1: m=(wa+wb)/2; return excluded(ca,cb,va,vb,wa,m,dep+1) and excluded(ca,cb,va,vb,m,wb,dep+1)
        m=(ca+cb)/2; return excluded(ca,m,va,vb,wa,wb,dep+1) and excluded(m,cb,va,vb,wa,wb,dep+1)
    for ca,cb in zip(C,C[1:]):
        Bc=[b for b in B if b[0]<=ca and b[1]>=cb]
        for wa,wb in zip(W,W[1:]):
            cells+=1; J=sorted((b[2]-tol,b[3]+tol) for b in Bc if b[4]<=wa and b[5]>=wb); lo=max(Fr(1),q0*ca/g); top=min(cb**n,wb)      # v0<=w0^(1/3)<=w0 is used below through v0^3<=wb
            if lo**3>wb or lo>cb**n: continue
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
    n=int(sys.argv[1]); L=[json.loads(z)['box'] for z in open(sys.argv[2])]; cor=json.loads(open(sys.argv[3]).read()) if len(sys.argv)>3 else None
    print(cover(n,L,(cor['c0'],cor['wm']) if cor else None,sys.argv[4] if len(sys.argv)>4 else '1.36',sys.argv[5] if len(sys.argv)>5 else '3.9'))
