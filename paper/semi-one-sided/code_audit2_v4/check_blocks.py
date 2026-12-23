# Test for the optional version of Remark 12.1(c) (optional_12_1c.diff). Evidence only; the proof does not use it.
# P_0 = p, P_{j+1} = P_j + P_j(1-P_j)cos(2 pi M_j x) with [M_j-2d_j, M_j+2d_j] inside a block B_{i_j}, M_j > 2d_j, d_j = deg P_j.
# Then 0 <= P_j <= 1, the mean is p, spec P_j lies in {0} and +-blocks, and P_j -> chi_E in L^2 with |E| = p.
# The function h_n = z^{N_n}(chi_E - tail) then has h_n^(N_n) = p, a head in the first n blocks, and int_F |h_n|^2 = |tail|^2 -> 0
# on F = T \ E.  The printed 'tail' is computed from P_J - P_n for the last J (an L^2 lower bound of the true tail norm).
import numpy as np

def run(p, eta, steps, G):
    x = (np.arange(G)+0.5)/G; P = np.full(G, p); d = 0; blocks = []; states = [P.copy()]; pos = 1
    for j in range(steps):
        lo = max(pos, 2*d+1); M = lo+2*d; hi = M+2*d
        if 2*hi >= G//4: break
        blocks.append((lo, hi)); pos = int(np.ceil(hi/eta))+1
        P = P+P*(1-P)*np.cos(2*np.pi*M*x); d = hi; states.append(P.copy())
    return blocks, states

G = 2**22
for p in (0.05, 0.2):
    for eta in (0.5, 0.9):
        blocks, st = run(p, eta, 12, G)
        ok = all(blocks[i][1] <= eta*blocks[i+1][0] for i in range(len(blocks)-1))
        idx = np.minimum(np.arange(G), G-np.arange(G)); inside = np.zeros(G, bool); inside[0] = True
        for lo, hi in blocks: inside |= (idx >= lo) & (idx <= hi)
        F = np.fft.fft(st[-1])/G
        out = np.abs(F[~inside]).max(); J = st[-1]
        print(f"p={p} eta={eta}: {len(blocks)} blocks, lacunary: {ok}, block lengths {[hi-lo+1 for lo, hi in blocks]}")
        print(f"   largest Fourier coefficient outside {{0}} and the blocks: {out:.1e}; mean {J.mean():.6f}; min {J.min():.4f}, max {J.max():.4f}")
        for n in range(0, len(blocks)+1):
            f = st[n]; tail2 = float(((J-f)**2).mean()); neg = 0.5*float(((J-f)**2).mean())
            print(f"   n = {n}: int P_n^2(1-P_n)^2 = {float((f**2*(1-f)**2).mean()):.5f}, |P_J - P_n|^2 = {tail2:.5f} (negative frequencies: {neg:.5f}), "
                  f"measure of [P_n > 1/2] = {float((f > .5).mean()):.4f}")
