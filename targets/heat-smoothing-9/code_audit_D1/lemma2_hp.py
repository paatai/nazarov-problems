# Curated by Paata Ivanisvili
# Lemma 2 with 80 digits: ratio kappa^2 Var|X|^q / |E|X|^{q-1}X|^2 for random X (R^1..R^3, atoms at 0, nearly constant modulus)
from mpmath import mp, mpf, sqrt, exp, matrix
import random
mp.dps=220; random.seed(3)
def ratio(X,p,q):
    s=sum(p); p=[x/s for x in p]; d=len(X[0])
    m=[sum(p[i]*X[i][j] for i in range(len(p))) for j in range(d)]; X=[[x[j]-m[j] for j in range(d)] for x in X]
    a=[sqrt(sum(t*t for t in x)) for x in X]
    e=[sum(p[i]*(a[i]**(q-1) if a[i]>0 else mpf(0))*X[i][j] for i in range(len(p))) for j in range(d)]
    e2=sum(t*t for t in e); v=sum(p[i]*a[i]**(2*q) for i in range(len(p)))-sum(p[i]*a[i]**q for i in range(len(p)))**2
    k=1-1/q
    return k*k*v, e2
mn=mpf(10); arg=None; viol=0
for t in range(2500):
    q=mpf(random.choice(["1.0000001","1.01","1.25","1.5","2","3","7.3","40","400"])); d=random.choice([1,1,2,3]); m=random.randint(2,6)
    mode=random.choice(["gen","near","zero"])
    if mode=="near":      # modulus nearly constant, almost centred
        eps=mpf(10)**(-random.randint(1,25)); X=[]; p=[]
        for i in range(random.randint(1,3)):
            u=[mpf(random.gauss(0,1)) for _ in range(d)]; n=sqrt(sum(x*x for x in u)); u=[x/n for x in u]; w=mpf(random.random())+mpf(1)/10
            X.append([x*(1+eps*mpf(random.gauss(0,1))) for x in u]); X.append([-x*(1+eps*mpf(random.gauss(0,1))) for x in u]); p+= [w,w*(1+eps*mpf(random.gauss(0,1)))]
    else:
        X=[[mpf(random.gauss(0,1))*exp(mpf(random.gauss(0,2))) for _ in range(d)] for _ in range(m)]; p=[exp(mpf(random.gauss(0,2))) for _ in range(m)]
        if mode=="zero":
            s=sum(p); c=[sum(p[i]*X[i][j] for i in range(m))/s for j in range(d)]; X=[[x[j]-c[j] for j in range(d)] for x in X]; X.append([mpf(0)]*d); p.append(s*exp(mpf(random.gauss(0,3))))
    a,b=ratio(X,p,q)
    if a-b< -mpf(10)**(-60)*(abs(a)+abs(b))-mpf(10)**(-75): viol+=1
    if b>mpf(10)**(-60):
        r=a/b
        if r<mn: mn=r; arg=(mode,mp.nstr(q,8),d,len(p))
print("violations:",viol," min ratio:",mp.nstr(mn,30),arg)
for w in ("0.1","0.001","0.00001"):    # two-point law with |values| e^w, e^-w
    w=mpf(w); q=mpf(3); a,b=exp(w),exp(-w); r=ratio([[a],[-b]],[b,a],q); print("two points, w=",w,"ratio-1 =",mp.nstr(r[0]/r[1]-1,8))
