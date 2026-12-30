# Curated by Paata Ivanisvili
# Compare A(S,Sigma), Sigma = two intervals (|Sigma| = 1, shorter one q, gap k), with |Sigma| m(S) (S finite union, |S| = 1).
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from expo import delta
src = open(os.path.join(os.path.dirname(__file__), 'u1.py')).read().split("def rhs")[0]; exec(src)
def mS(iv):
    u = solve(iv, 40); return max(u(k)[1].max() for k in range(len(iv)))
def A(S, Sig, t1=5, t2=8):
    d1, d2 = delta(S, Sig, t1), delta(S, Sig, t2)
    return (np.log(d1)-np.log(d2))/(2*np.pi*(t2-t1)) + np.log(t2/t1)/(4*np.pi*(t2-t1))
def sig(q, k): return [(0.0, 1-q), (1-q+k, 1+k)]
def union(lens, gaps):
    x = 0.0; iv = []
    for i, l in enumerate(lens): iv.append((x, x+l)); x += l+(gaps[i] if i < len(gaps) else 0)
    return iv
if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    print(' q     k     N   m(S)   A      |Sigma|m(S)-A   sigma1*m+A/2-A')
    for tr in range(int(sys.argv[2]) if len(sys.argv) > 2 else 12):
        q = rng.choice([0.5, 0.3, 0.15, 0.08]); k = 10**rng.uniform(-1.5, 0.3)
        N = rng.integers(2, 4); lens = rng.dirichlet(np.ones(N)*3); per = 1/(k+0.5)
        gaps = [max(0.01, per*rng.integers(1, 3)*rng.uniform(0.2, 1)-0.5*(lens[i]+lens[i+1])) for i in range(N-1)]
        S = union(lens, gaps); a = A(S, sig(q, k)); m = mS(S)
        print('%.2f %.3f %d %.4f %.4f %.4f %.4f' % (q, k, N, m, a, m-a, (1-q)*m-a/2), flush=True)
