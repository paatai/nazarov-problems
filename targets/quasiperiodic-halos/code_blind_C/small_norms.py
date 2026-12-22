"""Curated by Paata Ivanisvili
Evidence only: ||Z^2 n (NW+b)|| / (ln N)^2 by FFT for some plane sets with many thin or detached parts, worst of a few translations b;
and the lower bound C_0^{-2} L(S) = sum over rows and columns of 1/(rank rank) that the iterated MPS inequality gives."""
import numpy as np
rng = np.random.default_rng(5)

def cusp(x, y): return (np.abs(y) < np.clip(x, 0, None)**2*.5) & (x < 1)
def disc(x, y): return x*x+y*y < 1
def dust(x, y):                    # union of discs of radius .06 around 60 points, so (C) with alpha = 1
    P = np.random.default_rng(1).uniform(-1, 1, (60, 2)); return ((x[..., None]-P[:, 0])**2+(y[..., None]-P[:, 1])**2 < .0036).any(-1)
def balls(x, y):                   # corkscrew set: discs of radius 4^-j at distance ~ 3*4^-j from a limit point, below a big disc
    r = (x)**2+(y-.5)**2 < .16
    for j in range(1, 7): r |= (x-(-1)**j*2*4.**-j)**2+(y+1-3*4.**-j)**2 < 16.**-j
    return r
def spiral(x, y):                  # thin curved cusp |y-x^{1.5}| < x^6: fails (C), semialgebraic
    x1 = np.clip(x, 0, None); return (np.abs(y-x1**1.5) < x1**6) & (x < 1)
sets = dict(disc=disc, cusp=cusp, sixty_discs=dust, corkscrew=balls, curved_cusp=spiral)
for name, W in sets.items():
    out = []
    for N in (32, 64, 128, 256, 512):
        worst = 9e9; lw = 9e9
        for _ in range(4):
            b = rng.uniform(0, 1, 2); k = np.arange(-N-2, N+3); x, y = np.meshgrid((k-b[0])/N, (k-b[1])/N, indexing='ij'); S = W(x, y)
            M = 8*N; f = np.zeros((M, M)); f[:S.shape[0], :S.shape[1]] = S; worst = min(worst, np.abs(np.fft.rfft2(f)).__pow__(1)[:, 1:-1].sum()*2/M**2+np.abs(np.fft.rfft2(f))[:, [0, -1]].sum()/M**2)
            r = S.sum(0); r = r[r > 0]; H = np.cumsum(1/np.arange(1, r.max()+1)); lw = min(lw, (H[r-1]/np.arange(1, len(r)+1)).sum())
        out.append('%.3f/%.3f' % (worst/np.log(N)**2, lw/np.log(N)**2))
    print(f'{name:12s} N=32..512:  norm/(ln N)^2 | L(S)/(ln N)^2 :  ', '  '.join(out), flush=True)
