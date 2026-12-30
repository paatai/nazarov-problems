# Curated by Paata Ivanisvili
# Sanity check of Corollary D / Theorem A: cost_mu(K) = sqrt((Gram^{-1})_{00}) for the vectors 1, p_k (k in K),
# p_k = sum_{i<=k} conj(delta^(i)) z^{k-i}.  Greedy choice of K for several measures mu.
import mpmath as mp, sys, math
mp.mp.dps = 60
def delta_coeffs(muhat, Nmax):
    # delta = exp(-2 sum_{q>=1} muhat(q) z^q);  k d_k = -2 sum_{q=1}^k q muhat(q) d_{k-q}
    a = [mp.mpf(0)] + [-2*q*muhat(q) for q in range(1, Nmax+1)]
    d = [mp.mpf(1)]
    for k in range(1, Nmax+1):
        d.append(sum(a[q]*d[k-q] for q in range(1, k+1))/k)
    return d
def gram_entry(d, k, l):
    # <p_k,p_l> = sum_t conj(d_{k-t}) d_{l-t} (real measures symmetric -> real d)
    m = min(k, l)
    return sum(d[k-t]*d[l-t] for t in range(0, m+1))
def greedy(d, Nmax, n, cand=None):
    cand = list(cand or range(1, Nmax+1))
    K = []; idx = [0]
    cache = {}
    def ge(k,l):
        key=(min(k,l),max(k,l))
        if key not in cache: cache[key]=gram_entry(d,k,l)
        return cache[key]
    out=[]
    # orthogonalize incrementally: keep w = 1 - proj, and residual inner products
    basis=[]  # list of orthonormal vectors given by coefficients on idx vectors
    # vectors as explicit coefficient lists (p_k has k+1 coefficients)
    P={k:[d[k-t] if t<=k else mp.mpf(0) for t in range(0,Nmax+1)] for k in cand}
    one=[mp.mpf(1)]+[mp.mpf(0)]*Nmax
    res={k:P[k][:] for k in cand}
    w=one[:]
    for step in range(n):
        best=None
        for k in cand:
            if k in K: continue
            r=res[k]; nr=sum(x*x for x in r)
            if nr<mp.mpf(10)**(-40): continue
            ip=sum(x*y for x,y in zip(w,r))
            gain=ip*ip/nr
            if best is None or gain>best[0]: best=(gain,k,nr,ip)
        gain,k,nr,ip=best
        r=res[k]
        w=[x-ip/nr*y for x,y in zip(w,r)]
        for l in cand:
            if l in K or l==k: continue
            c=sum(x*y for x,y in zip(res[l],r))/nr
            res[l]=[x-c*y for x,y in zip(res[l],r)]
        K.append(k)
        out.append((k, -mp.log(sum(x*x for x in w))/2))
    return out
if __name__=='__main__':
    Nmax=int(sys.argv[1]); n=int(sys.argv[2])
    for name,S,mh in [('point S at 1, S=1',1,lambda q:mp.mpf(1)),('S=3',3,lambda q:mp.mpf(3)),('S=6',6,lambda q:mp.mpf(6)),
                      ('S=3 on 5th roots',3,lambda q:mp.mpf(3) if q%5==0 else mp.mpf(0)),
                      ('S=3 on 5th roots + 3 on 2nd',6,lambda q:(mp.mpf(3) if q%5==0 else 0)+(mp.mpf(3) if q%2==0 else mp.mpf(0)))]:
        d=delta_coeffs(mh,Nmax)
        o=greedy(d,Nmax,n)
        print(name, 'mu(T)=',S)
        print('  K (greedy order):',[k for k,_ in o])
        print('  log cost:',[float(mp.nstr(v,5)) for _,v in o])
        print('  log cost/(n+mu(T)+1):',[round(float(v)/(i+1+S+1),3) for i,(_,v) in enumerate(o)])
        sys.stdout.flush()
