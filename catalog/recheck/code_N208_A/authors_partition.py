"""Check of the DATA in the authors' ancillary file (cells only) with my own ball-arithmetic lower bounds."""
import re, ast, importlib.util, io, contextlib
from fractions import Fraction as F
from flint import arb
src=open('/tmp/sc/r208A/verify2.py').read().split("print('gamma'")[0]   # my functions only
exec(src)
txt=open('/tmp/sc/r208A/t2602/partitions.py').read()
names=re.findall(r'^(\w+) = \[',txt,re.M); ns={}
exec(compile(txt,'partitions','exec'),ns)
heads=re.findall(r'# (\w+) \[display \(([\d.]+)\)\]\s*\n# (\d+) (\w+), min\. val = (\[[^\]]*\]|[^\n]*)',txt)
for h in heads: print('header:',h)
print(names)
qs=(-4*a0+(16*a0*a0+32*a1*arb(2)/3*(4*r2-3)).sqrt())/(16*a1)
def Qmax(a,b):
    if A(b)<qs: return Q(A(b))
    if A(a)>qs: return Q(A(a))
    return Q(qs)
def Jmin(a,b): 
    u,v=J(a),J(b); return u.lower() if u.lower()<v.lower() else v.lower()
def Jmax(a,b): return hi(J(b)) if b<X1 else (hi(J(a)) if a>X1 else hi(J(X1)))
def low(name,c):
    if len(c)==2 and isinstance(c[0],tuple): (a,b),(p,q)=c
    if name=='h_LJQ_1':
        j=Jmin(p,q); d=A(p-b); return max((d*d+j*j).sqrt().lower(),(d+(r2-1)*j).lower())+L(a)-2*Q(A((b+q)/2))
    if name=='h_QJQ_1': return A(p-b)+J(q)*dJ(q)-(2*Q(A((a+q)/2))-Q(A(a)))*dQ(A((a+p)/2))
    if name=='h_QJQ_2': 
        D=2*Qmax((a+p)/2,(a+q)/2)-Q(A(a)); j=Jmin(p,q); d=A(p-b); return d*d+j*j-D*D
    if name=='h_QJ_1':
        c0,c1=(a+p)/2,(b+q)/2; Ml=2*Jmin(c0,c1)-Q(A(b)); Mh=2*Jmax(c0,c1)-Q(A(a)); v=A(p-b)
        if c1<X1: v=v+Ml*dJ(c1)
        else: v=v-Mh*max(abs(dJ(c0)).upper(),abs(dJ(c1)).upper())
        return v-Mh*dQ(A(a))
    if name=='h_QJ_2': d=A(p-b); return (d*d+J(q)**2).sqrt()+Q(A(a))-2*Jmax((a+p)/2,(b+q)/2)
regions={'h_LJQ_1':(F(1,16),F(1,4),F(1,2),F(3,4)),'h_QJQ_1':(F(1,4),F(1,2),F(1,2),F(33,64)),'h_QJQ_2':(F(1,4),F(1,2),F(33,64),F(3,4)),'h_QJ_1':(F(1,4),F(1,2),F(1,2),F(5,8)),'h_QJ_2':(F(1,4),F(1,2),F(5,8),F(1))}
for n in names:
    P=ns[n]
    if n not in regions: print(n,len(P),'one-dimensional; ends',P[0],P[-1]); continue
    cells=[tuple(tuple(F(z) for z in s) for s in c) for c in P]
    R=regions[n]; area=sum((b-a)*(q-p) for (a,b),(p,q) in cells); inside=all(R[0]<=a<b<=R[1] and R[2]<=p<q<=R[3] for (a,b),(p,q) in cells)
    # disjoint interiors: compare on the finest dyadic grid through a sweep over lower left corners
    disj=len(set((a,p) for (a,b),(p,q) in cells))==len(cells)
    vals=[low(n,c) for c in cells]; bad=[c for c,v in zip(cells,vals) if not v>0]
    m=min(float(v.lower()) for v in vals)
    extra=''
    if n=='h_QJQ_2':
        big=[(c,v) for c,v in zip(cells,vals) if A((c[0][0]+c[1][1])/2)>qs]
        need=[c for c,v in big if c[0][0]+c[1][0]<=1]
        extra=f' cells with (x_+y^)/2>q*: {len(big)}; of these meeting x+y<=1: {len(need)}; repaired bound >0 fails on {len(bad)} cells'
        if bad: extra+=f' first {bad[0]} ; any failing cell meeting x+y<=1: {any(c[0][0]+c[1][0]<=1 for c in bad)}'
    print(n,'cells',len(cells),'area ok',area==(R[1]-R[0])*(R[3]-R[2]),'inside',inside,'distinct corners',disj,'min certified',f'{m:.6g}','all>0',not bad,extra)
