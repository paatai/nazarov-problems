# Curated by Paata Ivanisvili
# Rigorous enclosures of the numbers of the first phase (formulas (2.4)-(2.6) of the paper) for given thresholds.
#   usage: python3 phase1.py d thresholds_file output_file
# Fixed point arithmetic with BITS binary digits; every operation is rounded outwards. Only integers are used.
# The output contains lower and upper bounds as double numbers (hexadecimal), rounded outwards.
import sys
from math import comb, nextafter, inf
BITS=700; ONE=1<<BITS
class I:
    __slots__=("a","b")
    def __init__(s,a,b): s.a=a; s.b=b
    def __add__(s,o): return I(s.a+o.a,s.b+o.b)
    def __sub__(s,o): return I(s.a-o.b,s.b-o.a)
    def __mul__(s,o):                       # factors are nonnegative
        assert s.a>=0 and o.a>=0
        return I((s.a*o.a)>>BITS,-((-s.b*o.b)>>BITS))
    def __truediv__(s,o):
        assert s.a>=0 and o.a>0
        return I((s.a<<BITS)//o.b,-((-s.b<<BITS)//o.a))
def rat(p,q): return I((p<<BITS)//q,-((-p<<BITS)//q))
def num(n): return I(n*ONE,n*ONE)
def powr(x,n):
    r=num(1)
    for _ in range(n): r=r*x
    return r
def low(x):
    f=x/ONE                                  # correctly rounded quotient of integers
    return max(0.0,nextafter(f,-inf)) if x>0 else 0.0
def upp(x): return nextafter(x/ONE,inf) if x>0 else 0.0
def total(L):
    s=num(0)
    for z in L: s=s+z
    return s
def run(d,th):
    w=[num(0)]*(d+1); w[d]=num(1); P=num(1); rows=[]
    for c in th:
        z=[min(1000,max(0,c-1000*i)) for i in range(d+1)]
        pi=[rat(x,1000) for x in z]; co=[rat(1000-x,1000) for x in z]
        l=[x/P for x in w]; R=range(1,d+1)
        al=total(l[i]*pi[i] for i in R); na=total(l[i]*co[i] for i in R)
        ga=total(l[i]*pi[i]*powr(na,i-1) for i in R if z[i]>0)
        be=total(l[i]*pi[i]*(num(1)-powr(na,i-1)) for i in R if z[i]>0)
        ng=num(1)-ga
        a=total(l[i]*co[i]*powr(ng,i-1) for i in R if z[i]<1000)
        dl=total(l[i]*co[i]*(num(1)-powr(ng,i-1)) for i in R if z[i]<1000)
        e=be+dl; P=P*a
        w=[num(0)]+[total(w[i]*co[i]*num(comb(i-1,k-1))*powr(a,k-1)*powr(e,i-k) for i in range(k,d+1) if z[i]<1000) for k in R]
        rows.append([al,ga,be,dl,a,P]+w[1:])
    return rows
if __name__=="__main__":
    d=int(sys.argv[1]); L=[int(x) for line in open(sys.argv[2]) if line[0]!="#" for x in line.split()]; J=L[0]; th=L[1:]; assert len(th)==J
    rows=run(d,th)
    width=max((x.b-x.a)/max(x.a,1) for r in rows for x in r if x.b>0)
    with open(sys.argv[3],"w") as f:
        f.write("# Curated by Paata Ivanisvili\n")
        for r in rows: f.write(" ".join(low(x.a).hex()+" "+upp(x.b).hex() for x in r)+"\n")
    print("phase1.py: d=%d J=%d, largest relative width %.2e, P_J=%.8f"%(d,J,width,rows[-1][5].a/ONE))
