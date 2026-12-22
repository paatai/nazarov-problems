# Curated by Paata Ivanisvili
# Sanity check (not part of the proof): the formulas of Section 3 and 4 in floating point, written independently of
# certificate.cpp, for comparison with simulate_rule.cpp.   usage: python3 formulas.py d q J c_1 ... c_J  (thousandths)
import sys
from math import comb
d,q,J=map(int,sys.argv[1:4]); c=[0]+[int(x)/1000 for x in sys.argv[4:4+J]]
pi=[[min(1,max(0,c[n]-i)) for i in range(d+1)] for n in range(J+1)]
def powd(x,y,m): return x**m-y**m if m>0 else 0.0
P=[1.0]; w=[[0.0]*(d+1)]; w[0][d]=1.0; al=[0];ga=[0];be=[0];dl=[0];a=[0]
for n in range(1,J+1):
    l=[x/P[-1] for x in w[-1]]; R=range(1,d+1)
    A=sum(l[i]*pi[n][i] for i in R); g=sum(l[i]*pi[n][i]*(1-A)**(i-1) for i in R); s=sum(l[i]*(1-pi[n][i])*(1-g)**(i-1) for i in R)
    al.append(A);ga.append(g);be.append(A-g);a.append(s);dl.append(1-A-s); e=1-g-s
    w.append([0.0]+[sum(w[-1][i]*(1-pi[n][i])*comb(i-1,k-1)*s**(k-1)*e**(i-k) for i in range(k,d+1)) for k in R]); P.append(P[-1]*s)
phi=None
def gen(y):   # y: dict class -> value; returns unnormalised generating functions and the one of the root
    h=[1.0]*(J+1)
    if phi: h=[1.0]+[1-phi[n]+phi[n]*y['d',n] for n in range(1,J+1)]
    e=[0]+[dl[n]*y['a',n]+be[n]*y['b',n] for n in range(1,J+1)]
    W=[[0.0]*(d+1) for _ in range(J+1)]; W[0][d]=1.0
    for n in range(1,J+1):
        for k in range(1,d+1): W[n][k]=sum(W[n-1][i]*(1-pi[n][i])*comb(i-1,k-1)*a[n]**(k-1)*e[n]**(i-k) for i in range(k,d+1))
    B=[None]*(J+1); B[J]=[y['L']**i for i in range(d+1)]; o={'L':sum(W[J][i]*y['L']**(i-1) for i in range(1,d+1))}
    for n in range(J,0,-1):
        o['d',n]=sum(W[n][i]*B[n][i-1] for i in range(1,d+1))
        base=a[n]*h[n]+e[n]; free=a[n]*h[n]+dl[n]*y['a',n]; ac=al[n]*y['c',n]
        o['a',n]=sum(W[n-1][i]*(1-pi[n][i])*powd(ga[n]+base,base,i-1) for i in range(1,d+1))
        o['b',n]=sum(W[n-1][i]*pi[n][i]*powd(ac+free,free,i-1) for i in range(1,d+1))
        o['c',n]=sum(W[n-1][i]*pi[n][i]*(ac+free)**(i-1) for i in range(1,d+1))
        B[n-1]=[pi[n][i]*powd(ac+free,free,i)+(1-pi[n][i])*(powd(ga[n]+base,base,i)+sum(comb(i,k)*a[n]**k*e[n]**(i-k)*B[n][k] for k in range(i+1))) for i in range(d+1)]
    return o,B[0][d]
C=[(t,n) for n in range(1,J+1) for t in 'abcd']+['L']
one,root=gen({k:1.0 for k in C}); phi=[0]+[one['d',n]/P[n] for n in range(1,J+1)]
print("density of I %.5f"%(1-root))
# frequency of a class of a directed F-edge = P(V_k)P(U_k); U_c=V_c, U_L=V_L, U_d=V_a+V_b (reversed edge)
print("frequencies of the classes (per directed edge):")
for n in range(1,J+1): print("  round %d: c %.5f d %.5f"%(n,one['c',n]**2,one['d',n]*(one['a',n]+one['b',n])))
print("  left over: %.5f"%(one['L']**2))
def G(x,t,rootonly=False):
    r=(1-t)**3; o={k:0.0 for k in C}; ro=0.0
    for j in range(2,q+1):
        y={k:r*(1-j/q*(1-x[k])) for k in C}; g,rt=gen(y); cf=(-1)**j*(j-1)*comb(q,j)
        for k in C:
            if one[k]>0: o[k]+=cf*(1-t)*g[k]/one[k]
        ro+=cf*rt*(1-t)**(-2)
    return o,ro
# vertices of degree 0 in F have the clock (1-t) instead of (1-t)^(-2)
def isolated():  # probability that the root lies in F and has degree 0 in F
    y={k:0.0 for k in C}; return gen(y)[1]
iso=isolated(); out=[]
for t in (0.0,0.01,0.03,0.06,0.1,0.2,0.4):
    x={k:1.0 for k in C}
    for it in range(4000):
        o,_=G(x,t); e=max(abs(o[k]-x[k]) for k in C); x=o
        if e<1e-10: break
    ro=G(x,t)[1]; corr=iso*((1-t)-(1-t)**(-2)); out.append("  %.2f:%.5f"%(t,ro+corr))
print("uncoloured at time t (fraction of all vertices):"+"".join(out))
