# Curated by Paata Ivanisvili
# b'' >= -2 c_T (-b') along rays (Proposition 4 (ii)) and sum q_{j+1} E R_j >= 0 for lambda = lambda_0; random tail functions, p = 6 and p = 10
import sys; sys.argv=['x','9']; exec(open('props12.py').read().split('if __name__')[0])
w1=1e9; w2=1e9; w3=1e9; cnt=0
for (n,m,p,N,lam,reps) in ((1,1,6,50,5.25,60),(1,2,10,36,6.75,25),(2,1,6,16,5.25,12)):
    q=p/2; r=q**(1/(m+1))
    for tr in range(reps):
        d=int(rng.integers(1,4)); D=d+(4 if n==1 else 2); L=float(rng.choice([1.,2.,4.])); T1=float(rng.choice([.03,.1,.4])); s=float(rng.choice([0.0,.01,.05,.2]))
        rho=[(1+L)*lam**j for j in range(m+1)]
        c={k:rng.normal(size=2)*rng.choice([.3,1,2])**(sum(k)-d)/sqrt(np.prod([factorial(i) for i in k])) for k in itertools.product(range(D+1),repeat=n) if d<=sum(k)<=D}
        o=run(Poly(c,n),n,D,m,r,rho,L,.02,T1,s,N); cT=1/(exp(2*(T1+L*s))-1)
        w1=min(w1,(o['second']-2*cT*o['first'])/(abs(o['second'])+2*cT*abs(o['first']))); w2=min(w2,o['SR']/abs(o['second'])); w3=min(w3,-o['first']/(p*d)); cnt+=1
print(cnt,"cases; min of (b''+2c_T(-b'))/scale:",w1," min of sum q R_j/|b''|:",w2," min of -b'/(p d):",w3)
