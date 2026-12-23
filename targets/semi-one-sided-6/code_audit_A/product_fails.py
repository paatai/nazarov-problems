# Curated by Paata Ivanisvili
"""Proposition N of audit_hostile_A.md: the product of the one-step factors of [SOS, (12.1)] is not bounded by C^n rho^{-tau(1-nu)}.

Part 1 tests the limit T->infinity used in the proof on a finite example: psi for F^c = combs of density beta with periods 1/(N_a T) on the arcs I_a and
1/(N_inf T) on the rest.  Compared: the largest eigenvalue of the pencil (G(B), G(B-kappa-1)) for a block B of s consecutive positions, and
   sup_y int |y|^2 W_{j} / int |y|^2 W_{j'},  W_j(t)=Gamma_g(floor(j/N_a))^2 on I_a,  y polynomial of degree < s.
Part 2 evaluates the lower bound of the proof for large M=beta*l with the explicit polynomials y_a (logarithms; mpmath)."""
import numpy as np
import mpmath as mp
from scipy.linalg import eigh, toeplitz


def exp_coeffs(c, l, n):                              # exp(2 l sum_{k=1}^n c_k z^k)
    d = np.zeros(n+1, complex); d[0] = 1; jc = np.arange(n+1)*c[:n+1]
    for k in range(1, n+1):
        d[k] = 2*l*np.dot(jc[1:k+1], d[k-1::-1])/k
    return d


def comb_example(beta, l, arcs, periods, n):          # F^c = {t in I : {period*t} in [0,beta)}
    c = np.zeros(n+1, complex); k = np.arange(1, n+1)
    tot = 0.0
    for (a, b), N in zip(arcs, periods):
        i0, i1 = round(a*N), round(b*N)               # arcs begin and end at multiples of 1/N
        for i in range(i0, i1):
            u, v = i/N, (i+beta)/N; tot += v-u
            c[1:] -= (np.exp(-2j*np.pi*k*u)-np.exp(-2j*np.pi*k*v))/(2j*np.pi*k)
    return exp_coeffs(c, l, n), tot


def gram(d, S):
    n = max(S)+1; V = np.zeros((len(S), n), complex)
    for i, s in enumerate(S):
        V[i, :s+1] = np.conj(d[s::-1])
    return V.conj()@V.T


beta, l, T = .2, 50.0, 240
N1, N2, Ninf = 1, 2, 24
arcs = [(0, 1/12), (1/2, 7/12), (1/12, 1/2), (7/12, 1)]; per = [N1*T, N2*T, Ninf*T, Ninf*T]
print("Part 1: beta=%.1f, l=%g (M=%g), T=%d, arcs I_1=[0,1/12] (period %d), I_2=[1/2,7/12] (period %d), rest: period %d" % (beta, l, beta*l, T, N1*T, N2*T, Ninf*T))
for J in (2, 4):
    j1, j2 = J*N1, J*N2; X1, X2 = int((j1+.25)*T), int((j2+.5)*T)
    d, tot = comb_example(beta, l, arcs, per, X2+1)
    k = np.arange(1, 60); cg = np.zeros(60, complex); cg[1:] = -(1-np.exp(-2j*np.pi*k*beta))/(2j*np.pi*k)
    g2 = np.cumsum(np.abs(exp_coeffs(cg, l, 59))**2)
    W = lambda j: [g2[j//N1], g2[j//N2], g2[j//Ninf], g2[j//Ninf]]
    for s in (1, 2, 4, 6, 9):
        B = list(range(X2-s+1, X2+1)); kap = X1
        ev = eigh(gram(d, B), gram(d, [b-kap-1 for b in B]), eigvals_only=True)[-1]
        def weight(j):
            row = np.zeros(s, complex)
            for q in range(s):
                row[q] = sum(w*((b-a) if q == 0 else (np.exp(-2j*np.pi*q*b)-np.exp(-2j*np.pi*q*a))/(-2j*np.pi*q)) for w, (a, b) in zip(W(j), arcs))
            return toeplitz(row, row.conj())
        lim = eigh(weight(j2), weight(j2-j1), eigvals_only=True)[-1]
        print("  J=%d s=%d:  log of the largest eigenvalue %.4f, limit formula %.4f" % (J, s, np.log(ev), np.log(lim)))

print("Part 2: gain per step c = max_J log(Gamma_g(J)/Gamma_g(floor((1-1/Q)J)))/M for the comb density beta=1/10, and the lower bound of the proof")
mp.mp.dps = 30
beta = mp.mpf(1)/10
for Q in (2, 4, 10):
    cs = []
    for M in (100, 200, 400):
        l = M/beta; n = M+5
        c = [mp.mpf(0)]+[-(1-mp.expjpi(-2*k*beta))/(2j*mp.pi*k) for k in range(1, n+1)]
        d = [mp.mpc(1)]
        for k in range(1, n+1):
            d.append(2*l*mp.fsum(i*c[i]*d[k-i] for i in range(1, k+1))/k)
        G2 = [abs(d[0])**2]
        for k in range(1, n+1):
            G2.append(G2[-1]+abs(d[k])**2)
        gain, J = max((mp.log(G2[j]/G2[(j*(Q-1))//Q])/2, j) for j in range(1, n+1))
        cs.append((float(gain/M), J))
    print("  Q=%d: c = %s (J = %s), proof uses c_Q = 1/(15Q) = %.4f" % (Q, ", ".join("%.4f" % x for x, _ in cs), ", ".join(str(j) for _, j in cs), 1/(15*Q)))
    cQ = cs[-1][0]
    for tau, logC in ((2, 1), (5, 3)):                 # want: log product > n log C + tau M
        A = int(np.ceil(2*(tau+2)/cQ))+1
        L0 = 8*A*A*(logC+np.log(2*A))/cQ; logH = L0+A*np.log(2)+np.log(7)
        M = 40*max(logH, A*np.log(2*A))/cQ; m = np.ceil(M/L0)
        n = sum((a-1)*m+1 for a in range(1, A+1))
        low = (A-1)*(cQ*M-(np.log(2)+logH)/2-A*m*np.log(2*A))
        print("     tau=%d, log C=%d: A=%d, log H=%.3g, M=%.3g: n/M=%.4f, log(product)/M >= %.2f > %.2f = (n log C)/M+tau" % (tau, logC, A, logH, M, n/M, low/M, n*logC/M+tau))
