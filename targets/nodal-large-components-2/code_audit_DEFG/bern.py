# Curated by Paata Ivanisvili
# Uniform Bernstein inequality behind Lemma B.1 (plane): for unit vectors of span{p(w)e^{iw.y_j}: deg p<=2} on the unit circle,
# with points y_j in a fixed disc that may be very close to each other, the Fourier coefficients decay uniformly.
# The largest |alpha_k| over unit vectors is the norm of the projection of e^{ikt} onto the span.
import mpmath as mp, random
mp.mp.dps=120
random.seed(1)
def rows(y,K):
    r=mp.hypot(*y); a=mp.atan2(y[1],y[0])
    c={k:(mp.mpc(0,1)**k)*mp.besselj(k,r)*mp.expj(-k*a) for k in range(-K-2,K+3)}
    return [[c[k-s] for k in range(-K,K+1)] for s in (-2,-1,0,1,2)]
def tail(ys,K=34):
    R=[]
    for y in ys: R+=rows(y,K)
    Q=[]
    for v in R:
        for _ in range(2):
            for q in Q:
                s=sum(mp.conj(q[i])*v[i] for i in range(len(v))); v=[v[i]-s*q[i] for i in range(len(v))]
        n=mp.sqrt(sum(abs(x)**2 for x in v)); Q.append([x/n for x in v])
    return [mp.sqrt(sum(abs(q[K+k])**2 for q in Q)) for k in range(0,K+1)]
for eps in ('1','1e-3','1e-8','1e-15'):
    worst=None
    for t in range(6):
        e=mp.mpf(eps); c=(random.uniform(-2,2),random.uniform(-2,2))
        ys=[(c[0]+e*random.uniform(-1,1),c[1]+e*random.uniform(-1,1)) for _ in range(3)]
        T=tail(ys); worst=T if worst is None else [max(a,b) for a,b in zip(worst,T)]
    print('3 points, mutual distance ~',eps,': max |alpha_k| for k=10,15,20,25,30:',[mp.nstr(worst[k],3) for k in (10,15,20,25,30)])
