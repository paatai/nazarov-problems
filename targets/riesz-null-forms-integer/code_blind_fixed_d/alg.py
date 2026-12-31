# Curated by Paata Ivanisvili
# Exact algebra for the forms: expansion of (D/(PQ))^k, B = VL as a Laurent polynomial in P^(1/2),Q^(1/2),R^(1/2), check of (A1), (C1), (C2).
from fractions import Fraction as Fr
from forms import load,FILES
import os,sys,time
def expand(B):
    """coefficients b(u,v), u>v, of L = sum b(u,v)([u,v]-[v,u]), [u,v] = P^(u-H)Q^(v-H)R^(1-u-v); keys = (2u,2v)"""
    tot={}
    K=max(k for k,*_ in B)
    cur={}
    for k in range(K,-1,-1):          # Horner scheme in D/(PQ)
        new={}
        for (a,b),c in cur.items():   # multiplication by D/(PQ); shifts by integers = 2 in the doubled exponents
            for da,db,f in ((2,-2,1),(-2,2,1),(-2,-2,1),(0,0,-2),(-2,0,-2),(0,-2,-2)):
                new[a+da,b+db]=new.get((a+da,b+db),0)+f*c
        for kk,u,v,c in B:
            if kk==k:
                a,b=int(2*u),int(2*v); new[a,b]=new.get((a,b),0)+c; new[b,a]=new.get((b,a),0)-c
        cur=new
    out={}
    for (a,b),c in cur.items():
        assert cur.get((b,a),0)==-c
        if a>b and c!=0: out[a,b]=c
    return out
def VL(b2,m):
    """B = V L: dict (2a,2b,2c) -> coefficient of P^a Q^b R^c; 2H = m+1"""
    B={}
    def add(key,c):
        B[key]=B.get(key,0)+c
    for (u,v),c in b2.items():
        for (x,y,sg) in ((u,v,1),(v,u,-1)):
            a,b,g=x-(m+1),y-(m+1),2-x-y; co=sg*c     # doubled exponents
            add((a,b,g),co*Fr(a-b,2)); add((a+2,b,g-2),co*Fr(g,2)); add((a,b+2,g-2),-co*Fr(g,2))
    return {k:c for k,c in B.items() if c!=0}
def check_A1(B,m):
    S={}
    for (a,b,c),co in B.items():
        assert B.get((b,a,c),0)==co                  # symmetry in P,Q
        for key in ((a,b,c),(a,c,b),(c,a,b)):        # B(P,Q,R), B(P,R,Q), B(Q,R,P)
            S[key]=S.get(key,0)+co
    S={k:c for k,c in S.items() if c!=0}
    h=m+1; ps={}
    def addp(key,c): ps[key]=ps.get(key,0)+c
    # (1/2)[(P+Q-R)(PQ)^-H+(P+R-Q)(PR)^-H+(Q+R-P)(QR)^-H]
    addp((2-h,-h,0),Fr(1,2)); addp((-h,2-h,0),Fr(1,2)); addp((-h,-h,2),-Fr(1,2))
    addp((2-h,0,-h),Fr(1,2)); addp((-h,0,2-h),Fr(1,2)); addp((-h,2,-h),-Fr(1,2))
    addp((0,2-h,-h),Fr(1,2)); addp((0,-h,2-h),Fr(1,2)); addp((2,-h,-h),-Fr(1,2))
    if set(S)!=set(ps): return None
    r={S[k]/ps[k] for k in ps}; return r.pop() if len(r)==1 else None
if __name__=="__main__":
    for f in FILES:
        t=time.time(); m,d,K,B=load(f); H=Fr(m+1,2); b2=expand(B); BB=VL(b2,m); c=check_A1(BB,m)
        C1=all(u+v<=H+k for k,u,v,_ in B) and all(u>v>=0 for _,u,v,_ in B); C2=all(sum(x for k,u,v,x in B if k==kk and v==0)==0 for kk in range(K+1))
        print(os.path.basename(f),'(A1): c_B =',c,'= 2(s-1):',c==2*(m-1),'| (C1)',C1,'(C2)',C2,'| pairs (u,v) after expansion:',len(b2),' 2v from',min(v for _,v in b2),' 2u to',max(u for u,_ in b2),' max 2(u+v)',max(u+v for u,v in b2),'monomials of B',len(BB),'%.1fs'%(time.time()-t))
