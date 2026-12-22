"""(e) growth of H_A for truncations of the test matrices of Section 7; (f) A = x^4, phases 0 and pi/4."""
import numpy as np
from jacobi_lib import *


def matrix(f, L):
    """p_1.., q_1.. for x_{2n} = 2(p_n-1), x_{2n+1} = q_n, x_j = f(j)"""
    n = np.arange(1, L + 1)
    return 1 + f(2.0 * n) / 2, f(2.0 * n + 1)


def show(name, A, f, L=60000, cut=(1000, 4000, 15000, 60000)):
    p, q = matrix(f, L)
    out = [H_two_sided(A, p[:m], q[:m]) for m in cut]
    print(f'{name:58s}', ' '.join(f'{x:12.5f}' for x in out))
    return out


A = weight([(0, 4), (2, 2), (-2, 2)])
print('A = x^4 (4-x^2)^2, x_j = 0.5 j^-s cos(pi l j/2); truncations at n = 1000, 4000, 15000, 60000')
for l in (0, 1, 2):
    for s in (1 / 6, 0.21, 0.25, 0.30):
        show(f'l={l} s={s:.4f}', A, lambda j: 0.5 * j ** (-s) * np.cos(np.pi * l * j / 2))
print('expected: l=0,2 finite iff s>1/4;  l=1 finite iff s>1/6 (gap 2h centred at 0, h^6)')
print()
A = weight([(0, 4)])
print('A = x^4, waves x_j = 0.5 j^-s cos(pi j/2 + phase)')
for ph, nm in ((0, '0'), (np.pi / 4, 'pi/4'), (np.pi / 2, 'pi/2')):
    for s in (1 / 6, 0.2, 0.25, 0.3):
        show(f'phase {nm} s={s:.4f}', A, lambda j: 0.5 * j ** (-s) * np.cos(np.pi * j / 2 + ph))
print('expected: phase 0: E_+- = +-2 exactly, h^6, finite iff s>1/6; phases pi/4 and pi/2: E_+ = sqrt(4+h^2/2), sqrt(4+h^2), h^4, finite iff s>1/4')
