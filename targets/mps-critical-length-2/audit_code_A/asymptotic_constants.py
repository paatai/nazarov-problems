# Curated by Paata Ivanisvili
# expected asymptotics of the quotient for fixed alpha, delta (heuristic constants), compared with the Monte Carlo increments
import numpy as np, math
from scipy.integrate import quad
sinc=lambda x: 1.0 if x==0 else math.sin(math.pi*x)/(math.pi*x)
I4=2*quad(lambda x:sinc(x)**4,0,60,limit=800)[0]; I8=2*quad(lambda x:sinc(x)**8,0,40,limit=800)[0]
# cubic B-spline density of the sum of 4 uniform variables on [0,1]; W contribution per 1/n_k: E 1/(4+X)
rng=np.random.default_rng(0); X=rng.random((4,4000000)).sum(0); wlim=float(np.mean(1/(4+X)))
print('int sinc^4 =',round(I4,4),' int sinc^8 =',round(I8,4),' lim W_k n_k =',round(wlim,4))
def J(al): return math.pi*al*(quad(lambda x:sinc(x)**4*abs(al*x-0.5),-60,60,limit=2000,points=[0,min(50,0.5/al)])[0])
for al in (0.5,0.25,0.2,0.1,0.05,0.01):
    d=0.02; ends=2*(I4*d+math.log(2)/math.pi*J(al)); print(f'alpha={al}: ends/W limit without cancellation (delta=0.02): {ends/wlim:.3f};  small-alpha formula 7.9 delta+2.75 alpha = {7.9*d+2.75*al:.3f}')
print('middle: (I8 M)^(1/2)/(wlim M) =', round(math.sqrt(I8)/wlim,3),'/ sqrt(M)')
# Monte Carlo data alpha=0.5: K, M, W/M, q, ends q, sum q, ends sum
D=[(1000,1.8714,.2739,1.9807,.4426,2.9768,.5598),(10000,2.4469,.2491,2.0473,.5463,3.3484,.7114),(100000,3.0225,.2337,2.0719,.6235,3.6287,.8261)]
for a,b in zip(D,D[1:]):
    dM=b[1]-a[1]; f=lambda i:(b[i]*b[2]*b[1]-a[i]*a[2]*a[1])/dM
    print(f'K {a[0]}->{b[0]}: dW/dM {(b[2]*b[1]-a[2]*a[1])/dM:.4f} (limit {wlim:.4f}); d(sum int|g_k|/n_k)/dM {f(5):.4f} (limit about {I4:.4f}*mean|E|); ends part {f(6):.4f} (limit {2*(I4*0.02+math.log(2)/math.pi*J(0.5)):.4f}); d(int|f|)/dM {f(3):.4f}')
