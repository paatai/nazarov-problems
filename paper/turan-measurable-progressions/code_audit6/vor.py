# Curated by Paata Ivanisvili
# (i) Voorhoeve, Corollary 2, for n consecutive elements of Z u (Z+eps), strip of width 2 pi: (n-1)(1-theta)+spread, compared with (3/2-theta)(n-1)
# (ii) the classical case: real A, B: number of zeros of A(u)+u^s B(u) in the slit plane, s = a/b, via polynomials in v = u^(1/b), |arg v| < pi/b
import random, math
from flint import acb_poly, acb, arb, ctx
ctx.dps=50; random.seed(8)
w=0
for n in range(2,60):
    for e in [k/40 for k in range(1,40)]:
        for st in (0,1):
            L=sorted([j for j in range(-1,n+2)]+[j+e for j in range(-1,n+2)]); i=min(range(len(L)),key=lambda k:abs(L[k]-(0 if st==0 else e))); L=L[i:i+n]
            th=min(e,1-e); V=(n-1)*(1-th)+L[-1]-L[0]; assert V>=n-1-1e-9; w=max(w,abs(V-(1.5-th)*(n-1)))
print('(i) largest difference to (3/2-theta)(n-1):',w)
bad=0; mx={}
for _ in range(3000):
    b=random.choice([3,4,5,7]); a=random.randint(1,b-1); n=random.randint(2,8); N1=(n+1)//2; N2=n//2
    c=[0]*(b*(max(N1,N2))+a+1)
    for j in range(N1): c[b*j]+=random.gauss(0,1)*10**random.uniform(-1,1)
    for j in range(N2): c[b*j+a]+=random.gauss(0,1)*10**random.uniform(-1,1)
    while c[-1]==0: c.pop()
    try: r=acb_poly(c).roots(tol=arb('1e-15'),maxprec=3000)
    except ValueError: continue
    k=0
    for z in r:
        z=complex(z)
        if abs(z)>1e-25 and abs(math.atan2(z.imag,z.real))<math.pi/b-1e-9: k+=1
    mx[n]=max(mx.get(n,0),k); bad+= k>n-1
print('(ii) violations',bad,'largest number of zeros by n (bound n-1):',mx)
