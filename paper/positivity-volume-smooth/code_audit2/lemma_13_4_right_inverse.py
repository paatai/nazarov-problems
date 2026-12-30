# Curated by Paata Ivanisvili
# Lemma 13.4: right inverse R_0 of L_0 = Delta + 2(beta - s Z)(d1 + i d2), and degree bound 3d+2; Lemma 13.5 quadratic form
import sympy as sp, random
random.seed(3)
def test(n,d):
    X=sp.symbols('X1:%d'%(n+1));be,s=sp.symbols('beta s')
    Z=X[0]+sp.I*X[1]
    L0=lambda a: sp.expand(sum(sp.diff(a,x,2) for x in X)+2*(be-s*Z)*(sp.diff(a,X[0])+sp.I*sp.diff(a,X[1])))
    N=lambda a: sp.expand(L0(a)-sp.diff(a,X[2],2))
    I=lambda a: sp.integrate(sp.expand(a),(X[2],0,X[2]))
    a=0
    for _ in range(4):
        m=1;deg=random.randint(0,d)
        for __ in range(deg): m*=random.choice(X)
        a+=random.randint(-3,3)*m
    a=sp.expand(a)
    tot=0;h=0;b=a
    while True:
        c=b
        for _ in range(2*h+2): c=I(c)
        for _ in range(h): c=N(c)
        if c==0 and h>0: break
        tot+=(-1)**h*c;h+=1
        if h>3*d+3: break
    tot=sp.expand(tot)
    dd=sp.Poly(tot,*X).total_degree() if tot!=0 else 0
    da=sp.Poly(a,*X).total_degree() if a!=0 else 0
    print(n,'deg a',da,'terms',h,'residual',sp.simplify(sp.expand(L0(tot)-a)),'deg R0a',dd,'<=',3*da+2)
for n,d in ((3,1),(3,2),(3,3),(4,2),(4,3)): test(n,d)
X=sp.symbols('X1:4');be,s=sp.symbols('beta s');Z=X[0]+sp.I*X[1]
f=be*Z-s*Z**2/2
print('grad f.grad f',sp.simplify(sum(sp.diff(f,x)**2 for x in X)),' Lap f',sp.simplify(sum(sp.diff(f,x,2) for x in X)))
