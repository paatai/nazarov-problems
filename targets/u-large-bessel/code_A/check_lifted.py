"""Sanity checks for lifted.py: adjoint identity, gradient and Hessian by finite differences, KKT residual."""
import numpy as np
from lifted import Lifted, weights, test_function

rng = np.random.default_rng(0)
Np, M = 6, 64
L = Lifted(Np, M, weights('geometric', Np, 0.8))

c = 0.05 * (rng.standard_normal(L.D) + 1j * rng.standard_normal(L.D))
UA = rng.standard_normal((L.D + 1, M)) + 1j * rng.standard_normal((L.D + 1, M))
UB = rng.standard_normal((L.D + 1, M)) + 1j * rng.standard_normal((L.D + 1, M))
A, B = L.lift(c)
lhs = np.sum(L.w[:, None] * (np.conj(UA) * A + np.conj(UB) * B)) / M
rhs = np.vdot(L.adjoint(UA, UB), c)
print('adjoint check', abs(lhs - rhs))

# Gamma^* Gamma = identity (nu probability)
A, B = L.lift(c)
print('Gamma^*Gamma - I', np.linalg.norm(L.adjoint(A, B) - c))

f0 = test_function('random', 4, Np, rng)
g = L.grad(c, f0)
h = 1e-6
dc = rng.standard_normal(L.D) + 1j * rng.standard_normal(L.D)
fd = (L.energy(c + h * dc, f0) - L.energy(c - h * dc, f0)) / (2 * h)
print('grad check', fd, np.real(np.vdot(g, dc)))
Hd = L.hessvec(A, B, dc)
fdH = (L.grad(c + h * dc, f0) - L.grad(c - h * dc, f0)) / (2 * h)
print('hess check', np.linalg.norm(Hd - fdH) / np.linalg.norm(Hd))

c, A, B, gn = L.solve(f0, verbose=True)
st = L.stats(c, A, B, f0)
print({k: v for k, v in st.items() if k != 'fiber_L2'})
# duality: primal I(g) vs dual value
dual = -L.energy(c, f0)
print('primal I(g)', st['Ig'], 'dual', dual)
