import numpy as np, sys
sys.path.insert(0,'.')
from ccore import *
from dense_C import dense_param
rng = np.random.default_rng(0)
N, V = 12, 1.5
lam_of, dT = dense_param(N, V)
x = rng.normal(size=N); a = rng.normal(size=N)+1j*rng.normal(size=N)
obj = Obj(N, N+V+2); obj.eps = 1e-3
def F(x):
    return obj.val_grad(lam_of(x), a.real, a.imag)[0]
R, gx, gy, dl = obj.val_grad(lam_of(x), a.real, a.imag, need_lam=True)
g_an = dT(x, dl)
g_fd = np.array([(F(x+1e-6*np.eye(N)[k]) - F(x-1e-6*np.eye(N)[k]))/2e-6 for k in range(N)])
print("max abs diff", np.abs(g_an-g_fd).max(), "scale", np.abs(g_fd).max())
lam = lam_of(x); print("gaps>=1:", np.diff(lam).min()>=1, "total excess", lam[-1]-(N-1))
