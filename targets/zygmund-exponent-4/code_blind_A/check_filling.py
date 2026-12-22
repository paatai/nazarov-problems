# Statement C, Lemma 1 and (F1) for concrete Lambda and E (unions of cells of a grid with S cells);
# (F3') for arcs; the random model of Statement B(b).
import random
import numpy as np
from math import pi, e, log, floor
C0 = 64*e/pi
random.seed(3)
np.random.seed(3)


def R_of(L):
    c = {}
    for a in L:
        for b in L:
            if a != b:
                c[a-b] = c.get(a-b, 0)+1
    return max(c.values())


def gram(mask, L):
    """matrix of the form f -> int_{mask}|f|^2 on L^2_Lambda (exact integrals over the grid cells)"""
    S = len(mask)
    left = np.arange(S)/S
    G = np.zeros((len(L), len(L)), complex)
    for i, a in enumerate(L):
        for j, b in enumerate(L):
            r = b-a
            if r == 0:
                G[i, j] = mask.sum()/S
            else:
                G[i, j] = (mask*np.exp(2j*pi*r*left)).sum()*(np.exp(2j*pi*r/S)-1)/(2j*pi*r)
    return (G+G.conj().T)/2


print("STATEMENT C: Lambda, R, mu, n, N, w, |F|/|T\\E|, log10 best factor, log10 bound; Lemma 1: max ratio lhs/rhs; F1: dim V, 4R/|E'|")
S = 2520
MC = [1, 2, 4, 8, 13, 21, 31, 45, 66, 81, 97, 123, 148, 182, 204, 252, 290, 361, 401, 475, 565, 593, 662, 775]   # Mian-Chowla: R = 1
PAIRS = [k*k*7+r for k in range(1, 16) for r in (0, 1)]
cases = [(MC, 1, 0.5), (MC, 1, 0.35), (MC, 2, 0.6), (PAIRS, 1, 0.7), (list(range(12)), 1, 0.9),
         ([0, 1, 4, 9, 15, 22, 32, 34], 1, 1.0), ([1, 2, 4, 8, 16, 32, 64, 128], 2, 0.8)]
for L, step, arc in cases:
    R = R_of(L)
    for trial in range(2):
        mask = np.zeros(S, bool)                               # an arc of length "arc" with one hole in each of 6 cells,
        m0 = int(arc*S)//6                                     # sometimes touching pairs
        mask[:6*m0] = True
        for c in range(6):
            h = 6*step
            p = random.choice([0, m0-h, random.randrange(m0-h+1)])
            mask[c*m0+p:c*m0+p+h] = False
        mu = mask.mean()
        n = floor(8*R/mu)
        inter = np.logical_and.reduce([np.roll(mask, -k*step) for k in range(n+1)])
        if inter.mean() < mu/2:
            print("  hypothesis on t fails for", L, "n =", n)
            continue
        best_N = 0
        F = np.zeros(S, bool)
        w = 0
        for x in np.flatnonzero(~mask):
            G, st = {0}, [0]                                   # clusters with 60 or more elements are not filled
            while st and len(G) < 60:
                l = st.pop()
                for m in range(l-n, l+n+1):
                    if m not in G and not mask[(x+m*step) % S]:
                        G.add(m)
                        st.append(m)
            if len(G) < 60:
                F[x] = True
                best_N = max(best_N, len(G))
                w = max(w, max(abs(l) for l in G), 1)
        A, B = gram(mask, L), gram(F, L)
        lam, V = np.linalg.eigh(A)
        W = V/np.sqrt(lam)
        fac = np.linalg.eigvalsh(W.conj().T@B@W)[-1]
        bound = (2*best_N-1)*log(C0*(n+1))/log(10)+log((2*w+2*n+1)*(4*(n+1)/mu+n+1))/log(10)
        rat = 0
        for v in list(V.T)+[np.random.randn(len(L))+1j*np.random.randn(len(L)) for _ in range(20)]:
            v = v/np.linalg.norm(v)
            U = np.array([v*np.exp(2j*pi*np.array(L)*k*step/S) for k in range(n+1)])
            low = np.linalg.eigvalsh(U@U.conj().T)[0]
            rat = max(rat, low/((4*(n+1)/mu)*(v.conj()@A@v).real))
        E1 = inter.mean()
        dimV = int((np.linalg.eigvalsh(gram(inter, L)) < E1/2).sum())
        print("  %-38s R=%d mu=%.3f n=%d N=%d w=%d %.2f  %.2f <= %.1f;  %.3f <= 1;  %d <= %.1f" %
              (str(L)[:26]+".. #%d" % len(L), R, mu, n, best_N, w, F.sum()/(~mask).sum(), log(fac)/log(10), bound, rat, dimV, 4*R/E1))

print("(F3') arcs: Lambda, |J|, log C(J,Lambda), and its quotient by (R/|J|) log(2R/|J|)")
S2 = 4096
for L in ([0, 1, 2, 3, 4, 5, 6, 7], [0, 1, 4, 9, 15, 22, 32, 34], [0, 1, 10, 11, 20, 21, 30, 31]):
    for J in (0.5, 0.25, 0.125):
        m = np.zeros(S2, bool)
        m[:int(J*S2)] = True
        lam = np.linalg.eigvalsh(gram(m, L))[0]
        if lam > 1e-13:
            print("  %-36s %.3f  %.2f  %.4f" % (L, J, -log(lam), -log(lam)/((R_of(L)/J)*log(2*R_of(L)/J))))

print("RANDOM MODEL (B(b)): n, L, Q, M, mean of mu/|I| (>= 1/3), frequency of mu < |I|/6, bound 9/M")
for n, Lv, Q, M in ((6, 6, 6, 24), (12, 4, 12, 24), (8, 5, 8, 48)):
    vals = []
    for _ in range(12):
        cells = M*Q**(Lv-1)
        d = Q**(Lv-1)*1.0
        ev = []
        for j in range(Lv):
            num = M*Q**j
            dj = d/Q**j
            r = dj/(n+1)
            a = np.arange(num)*dj+np.random.rand(num)*(dj-r)
            ev.append(np.stack([a, a+r], 1))
        iv = np.concatenate(ev)
        iv = iv[np.argsort(iv[:, 0])]
        top = np.maximum.accumulate(iv[:, 1])
        prev = np.concatenate([[0.0], top[:-1]])
        cov = np.maximum(0, iv[:, 1]-np.maximum(iv[:, 0], prev)).sum()
        vals.append(1-cov/(M*d))
    vals = np.array(vals)
    print("  n=%d L=%d Q=%d M=%d: mean %.4f, min %.4f, frequency %.2f, bound %.3f" % (n, Lv, Q, M, vals.mean(), vals.min(), (vals < 1/6).mean(), 9/M))
for n in (6, 63, 1000):
    print("  (1-1/n)^n for n=%d: %.4f >= 1/3" % (n, (1-1/n)**n))
