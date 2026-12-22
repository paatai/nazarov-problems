# Hostile audit A, test 3. The true law of the modes at a critical point inside a component of diameter <= 2j+eta (sharp cut-off), by importance sampling:
# proposal = model law of diam_law.py with t = c*eta; weight = 1{exact diameter <= 2j+eta}. Output: 3b/nu = <E_phi :X^4:>/3 directly (no use of independent
# phases), the same for :X^2: (must be 0), nu(T)/nu(0)-1 from the Cameron-Martin factor, the exact diameter excess against W, and the leading-order value
# 2 o^2-Y^2 with the numbers of modes that are frozen in the mean.   Usage: python3 -u true_law.py sweeps seed
import sys, numpy as np
from diam_law import *
def run(eta, c, n1, chains, burn, sweeps, thin, rng):
    ks = np.arange(2, n1+1); S = Model(ks, c*eta, chains, rng); C = Curves(ks); [S.sweep() for _ in range(burn)]
    num = {k: [] for k in ('w', 'x2', 'x4', .5, .7, 1.)}; ratio = []; top = 0.; a02 = []; Rk = []
    for it in range(sweeps):
        S.sweep()
        if it % thin: continue
        W = S.W(); d, _ = C(S.a/S.a0[:, None]); w = (d <= 2*j+eta)*1.; on = w > 0; top = max(top, (W[on]/(c*eta)).max() if on.any() else 0); ratio.append((d[on]-2*j)/W[on])
        x2 = x4 = 0; et = {T: 0 for T in (.5, .7, 1.)}; off = rng.random(chains)*2*np.pi
        for q in range(8):
            zr = np.real(S.a*np.exp(1j*np.outer(off+2*np.pi*q/8, ks)))
            for p in 2*np.pi*(np.arange(10)+.5)/10:
                wk = np.cos(p+ks*np.pi/2); X = S.a0*np.cos(p)+2*(zr@wk); Y = np.cos(p)**2/2+np.sin(p)**2+(wk**2).sum(); x2 = x2+(X*X-2*Y)/80; x4 = x4+(X**4-12*X*X*Y+12*Y*Y)/80
                for T in et: et[T] = et[T]+np.exp(T*X-T*T*Y)/80
        for k, v in (('w', 1.), ('x2', x2), ('x4', x4/3), *((T, v-1) for T, v in et.items())): num[k].append(w*v)
        a02.append(w*S.a0**2); Rk.append(w[:, None]*np.abs(S.a)**2)
    num = {k: np.array(v).mean(0) for k, v in num.items()}; w = num['w']
    def r(v): q = v.sum()/w.sum(); return q, np.std(v-q*w, ddof=1)/np.sqrt(len(w))/w.mean()
    R = np.concatenate(ratio); b = r(num['x4']); s2 = r(num['x2']); mk = np.array(Rk).mean(0).sum(0)/w.sum()
    print(f'eta={eta:g} (t={c}*eta, modes 2..{n1}, {chains*(sweeps//thin)} samples, mean weight {w.mean():.3f}); (diam-2j)/W on the event: 1%, 50%, 99% = {np.percentile(R,1):.3f}, {np.median(R):.4f}, {np.percentile(R,99):.3f}; largest W/t on the event {top:.3f}')
    print(f'   3b/nu = {b[0]:+.2f}+-{b[1]:.2f};  coefficient of T^2: {s2[0]:+.3f}+-{s2[1]:.3f};  E a_0^2 = {r(np.array(a02).mean(0))[0]:.2f};  E|a_k|^2, k=2..: '+' '.join(f'{x:.2f}' for x in mk[:10]))
    print('   nu(T)/nu(0)-1: '+', '.join(f'T={T}: {r(num[T])[0]:+.4f}+-{r(num[T])[1]:.4f}' for T in (.5, .7, 1.)), flush=True)
if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[2])); sw = int(sys.argv[1])
    for eta, c, n1 in ((1.5, 1.7, 11), (1., 1.6, 11), (.7, 1.5, 11), (.4, 1.4, 12), (.2, 1.3, 12), (.1, 1.2, 12), (.03, 1.15, 13), (.01, 1.1, 14), (.003, 1.07, 14)): run(eta, c, n1, 400, 200, sw, 4, rng)
