# Curated by Paata Ivanisvili
"""Geometry of the covering in Part 4, Section 6 (ball arithmetic).  usage: python3 cover_check.py verified_cells.txt
Input: the lines "OK cell a0 a1 e0 e1 ... Q <6 hexadecimal floats>" printed by verify3.py.  Checks
(1) every q_k lies in conv{p1,p2,p3} for all (A,eta) in pi/24576*[a0,a1]x[e0,e1];  (2) the cells cover {0<=eta<=3A-pi, A<=pi/2, A+eta<=pi-0.04}."""
import sys
from flint import arb,ctx
ctx.prec=80; DEN=24576; PI=arb.pi()
def cell_ok(a0,a1,e0,e1,Q,k=16):
    A0=PI*a0/DEN;E0=PI*e0/DEN;hA=PI*(a1-a0)/DEN/(2*k);hE=PI*(e1-e0)/DEN/(2*k); q=[(arb(Q[2*i]),arb(Q[2*i+1])) for i in range(3)]
    for i in range(k):
        for j in range(k):
            A=A0+hA*(2*i+1);E=E0+hE*(2*j+1); IA=A+hA*arb(0,1);IE=E+hE*arb(0,1); s,d=(E+A)/2,(E-A)/2; S,D=(IE+IA)/2,(IE-IA)/2
            ss,cs,sd,cd=s.sin(),s.cos(),d.sin(),d.cos(); SS,CS,SD,CD=S.sin(),S.cos(),D.sin(),D.cos(); cA=A.cos(); sA=IA.sin()
            for x,y in q:
                if not (x+cA-hA*abs(sA)>=0): return "h1",i,j
                h2=ss+x*sd-y*cd; g2=hA*abs((CS-x*CD-y*SD)/2)+hE*abs((CS+x*CD+y*SD)/2)
                h3=-sd-x*ss+y*cs; g3=hA*abs((CD-x*CS-y*SS)/2)+hE*abs((CD+x*CS+y*SS)/2)
                if not (h2-g2>=0): return "h2",i,j
                if not (h3-g3>=0): return "h3",i,j
    return True
cells=[]; bad=0
for ln in open(sys.argv[1]):
    w=ln.split()
    if len(w)<6 or w[1]!='cell': continue
    if w[0]!='OK': print("not verified:",ln[:60]); bad+=1; continue
    a=list(map(int,w[2:6])); Q=[float.fromhex(t) for t in w[w.index('Q')+1:w.index('Q')+7]]; r=cell_ok(*a,Q)
    if r is not True: print("inclusion not proved",a,r); bad+=1; continue
    cells.append(a)
X=sorted({8192,12288}|{t for c in cells for t in c[:2]}); Y=sorted({0,12288}|{t for c in cells for t in c[2:]}); miss=0
lim=DEN-0.04*DEN/3.14159266   # A+eta<=pi-0.04 (rounded up)
for x0,x1 in zip(X,X[1:]):
    if x1<=8192 or x0>=12288: continue
    for y0,y1 in zip(Y,Y[1:]):
        if y0>=3*x1-DEN or x0+y0>=lim: continue          # the open rectangle does not meet the domain
        if not any(c[0]<=x0 and x1<=c[1] and c[2]<=y0 and y1<=c[3] for c in cells): miss+=1; first=(x0,x1,y0,y1) if miss==1 else first
print("cells",len(cells),"bad",bad,"uncovered elementary rectangles",miss,first if miss else "", ": COVERING VERIFIED" if not miss and not bad else ": NOT COMPLETE")
