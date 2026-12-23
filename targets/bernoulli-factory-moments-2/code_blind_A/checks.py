# Curated by Paata Ivanisvili
# Small numerical sanity checks for blind_reconstruction_A.md (no proof depends on them).
import math, random
import numpy as np
random.seed(0); np.random.seed(0)

def vth(x): return math.asin(math.sqrt(x))

# 1. Lemma 3.1 (claim): |e_k^{(j)}(x)| Delta^j <= C (e_k(z1)+e_k(z2)) with z1,z2 independent of k
def logek(k, N, x):
    if x <= 0: return 0.0 if k == 0 else -math.inf
    if x >= 1: return 0.0 if k == N else -math.inf
    return k*math.log(x)+(N-k)*math.log1p(-x)

def deriv(k, N, x, j, h):
    # j-th derivative of x^k(1-x)^(N-k) by an exact polynomial expansion around x (falling factorials)
    tot = 0.0
    for i in range(j+1):
        if i > k or j-i > N-k: continue
        c = math.comb(j, i)*math.perm(k, i)*math.perm(N-k, j-i)*(-1)**(j-i)
        tot += c*(x**(k-i) if k-i > 0 or x > 0 else 1.0)*((1-x)**(N-k-(j-i)))
    return tot

res = {}
for _ in range(600):
    N = random.choice([8, 30, 100, 400, 1600]); x = random.choice([random.random()/2, random.random()*3/N, 1.5/N, 10/N])
    x = min(x, 0.5); v = x*(1-x); D = max(1/N, math.sqrt(v/N))
    if N*v >= 1:
        t = 0.5; z1, z2 = x+t*D, max(x-t*D, 0)
    else:
        z1, z2 = 0.0, 4/N
    ks = range(0, N+1) if N <= 400 else sorted(set(list(range(0, 60))+[int(N*x+u*math.sqrt(N*v+1)) for u in np.linspace(-12, 12, 80) if 0 <= int(N*x+u*math.sqrt(N*v+1)) <= N]))
    for j in range(0, 5):
        for k in ks:
            d = abs(deriv(k, N, x, j, 0))*D**j
            m = math.exp(logek(k, N, z1))+math.exp(logek(k, N, z2))
            if d > 1e-300 and m > 0: res[(N, j)] = max(res.get((N, j), 0), d/m)
print("1. max over x, k of |e_k^(j)| Delta^j / (e_k(z1)+e_k(z2)) (t = 1/2), by N and j; bounded in N as claimed:")
for N in [8, 30, 100, 400, 1600]:
    print("   N =", N, [round(res.get((N, j), 0), 1) for j in range(5)])

# 2. D(x||p) >= (theta(x)-theta(p))^2 and D <= chi^2 = (x-p)^2/v(p)
bad = 0; r = 0
for _ in range(200000):
    x, p = random.random(), random.uniform(1e-6, 1-1e-6)
    Dkl = (x*math.log(x/p) if x > 0 else 0)+((1-x)*math.log((1-x)/(1-p)) if x < 1 else 0)
    if Dkl < (vth(x)-vth(p))**2-1e-12: bad += 1
    if Dkl > (x-p)**2/(p*(1-p))+1e-12: bad += 1
    r = max(r, (vth(x)-vth(p))**2/Dkl if Dkl > 1e-9 else 0)
print("2. violations:", bad, " max (dtheta)^2/D:", round(r, 4))

# 3. s log^2 s <= C (1-s)^2 on [0,1]
s = np.linspace(1e-9, 1-1e-9, 10**6)
print("3. max s log^2 s/(1-s)^2:", round(float(np.max(s*np.log(s)**2/(1-s)**2)), 4))

# 4. log likelihood ratio bound used in 5.1: log(dP_p/dP_y) <= (p-y)(h-jy)/v(y), p>=y
bad = 0
for _ in range(200000):
    y = random.uniform(1e-4, 1-1e-4); p = random.uniform(y, 1-1e-9); j = random.randint(1, 200); h = random.randint(0, j)
    ll = h*math.log(p/y)+(j-h)*math.log((1-p)/(1-y))
    if ll > (p-y)*(h-j*y)/(y*(1-y))+1e-9*(1+abs(ll)): bad += 1
print("4. violations:", bad)
