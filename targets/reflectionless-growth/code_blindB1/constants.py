import math
def consts(s):
    Cs = 2**((s+1)/2) * (1-2**(-(2-s)/2))**-0.5 * (1-2**(-(2-s)/4))**-1
    As = max(0.5, 4*Cs**2)
    eta0 = 2**(-s-1)/(18*As+1)
    c1 = 2**(-2*s-5)/s
    Cstar = 2*(s+1)/c1
    q = 1+eta0
    K = 1 + 8**(s+1) + q/c1
    a1 = math.log(q)/math.log(K)
    C2 = (s+1)*q/(q-1)
    lam = C2*K
    return dict(s=s, C_s=Cs, A_s=As, eta0=eta0, c1=c1, Cstar=Cstar, K=K, a1=a1, lam=lam)
for s in [1.01, 1.25, 1.5, 1.75, 1.9, 1.99]:
    d = consts(s)
    print("  ".join(f"{k}={v:.4g}" for k,v in d.items()))
