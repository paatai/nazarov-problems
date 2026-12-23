# Section 6.3 in exact exponents of T_j (powers of T_1 are carried along); constants are ignored except where they grow with j.
from fractions import Fraction as Fr
import math
r=130
print("exponents of T_j:  N_j <= 1+16/6 =",Fr(1)+Fr(16,6),"(claimed < 4);  1/w_j <= 3*(11/3)+4 =",3*Fr(11,3)+4,"(claimed < 16)")
print("error, j=1: max(16+1+1-r, 16+1-r/2) =",max(18-r,Fr(17)-Fr(r,2)),"(claimed <= -48)")
print("error, j>=2: 16+4+r/12+1-r =",Fr(21)-Fr(11*r,12)," and 17-r/2-40/6 =",Fr(17)-Fr(r,2)-Fr(40,6),"; plus 1/6 for L <= C T_1 <= C T_j^{1/6}; claimed <= -40")
print("smallest even r for which both exponents (with 1/6) are < -40:",next(q for q in range(2,400,2) if max(21-Fr(11*q,12),17-Fr(q,2)-Fr(40,6),Fr(17)-Fr(q,2))+Fr(1,6)<-40))
for C in (1e3,1e20,1e200,1e1000 if False else 1e300):          # any constant C=C(r): find T_1 (as a power of 10) and run the true recursion in log10
    for e in range(2,2000):
        lt=float(e); lC=math.log10(C); lK=lC; leps=lC; lwinv=0.; ok=True; T=lt; lL=max(lK,lC+T+leps)+1; Tprev=None
        for j in range(1,9):
            lN=math.log10(3)+T+lwinv; lw=1+2*j*math.log10(4)+3*lN+4*T
            d0=0 if j==1 else r*math.log10(2)+r/2*Tprev
            le=lC+math.log10(2)+lw+max(lN+math.log10(2)+lL+d0+(1-r)*T, leps+(1-r/2)*T)+math.log10(2)
            ok&= lw<=16*T and lN<=4*T and le<=-40*T; leps=le; lwinv=lw; Tprev=T; T*=6
            ok&= (lC+T+leps<=-j-1)                      # increments T_{j+1} eps_j are summable
        if ok: print(f"C=1e{int(lC)}: all inequalities hold for 8 stages with T_1 = 1e{e}"); break
