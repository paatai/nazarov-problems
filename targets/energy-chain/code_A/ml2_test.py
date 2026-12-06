"""Evidence for/against ML2: start from data with S_1(u(0)) <= K (not just u <= 1), forcing f == 1 or 0,
track S_1(t) = max-subarray of (u_k^2 - 1) and max u; report sup_t S_1, sup_t u, and S_1 at the end."""
import numpy as np
from numba import njit
from chain import rhs
from excess import kadane


@njit(cache=True)
def run_track(u0, fval, dt, nsteps, every, nmax):
    N = u0.shape[0]; u = u0.copy()
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    nrec = nsteps // every + 1
    S = np.empty(nrec); M = np.empty(nrec)
    S[0] = kadane(u, 1.0, nmax); M[0] = u[:nmax].max(); r = 1
    s = np.sqrt(fval)
    for n in range(nsteps):
        rhs(u, s, k1)
        for i in range(N): tmp[i] = u[i] + 0.5 * dt * k1[i]
        rhs(tmp, s, k2)
        for i in range(N): tmp[i] = u[i] + 0.5 * dt * k2[i]
        rhs(tmp, s, k3)
        for i in range(N): tmp[i] = u[i] + dt * k3[i]
        rhs(tmp, s, k4)
        for i in range(N): u[i] += dt / 6.0 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i])
        if (n + 1) % every == 0 and r < nrec:
            S[r] = kadane(u, 1.0, nmax); M[r] = u[:nmax].max(); r += 1
    return S, M


def S1(u):
    return kadane(np.asarray(u, float), 1.0, len(u))


if __name__ == "__main__":
    K = 1.5
    A = np.sqrt(1 + K)
    cases = {}
    cases["plateau1 + peak A + zeros"] = [1.0] * 30 + [A] + [0.0] * 5
    cases["zeros + peak A + zeros"] = [0.0] * 30 + [A] + [0.0] * 5
    cases["plateau1 + peak A + 1 + zeros"] = [1.0] * 30 + [A, 1.0] + [0.0] * 5
    for L in [1.1, 1.2, 1.3]:
        ell = int(K / (L * L - 1))
        cases["plateau1 + %d sites at %.1f + zeros" % (ell, L)] = [1.0] * 30 + [L] * ell + [0.0] * 5
    cases["alternating peaks A,0"] = sum([[A, 0.0, 0.0] for _ in range(10)], [])
    cases["plateau1 + peaks A separated by K-deficit"] = [1.0] * 10 + sum([[A, 0.0, 0.0] for _ in range(6)], [])
    cases["plateau1 + A,1,A? (check)"] = [1.0] * 10 + [A, 0.0, 1.0, 1.0, A] + [0.0] * 5

    dt = 0.01; T = 60.0; nsteps = int(T / dt); every = 10
    print("K=%.2f, A=sqrt(1+K)=%.4f" % (K, A))
    for name, data in cases.items():
        s0 = S1(data)
        if s0 > K + 1e-12:
            print("%-45s skipped (S_1(0)=%.3f > K)" % (name, s0)); continue
        N = len(data) + int(4 * A * T) + 200
        u0 = np.zeros(N); u0[:len(data)] = data
        for fval in [1.0, 0.0]:
            S, M = run_track(u0, fval, dt, nsteps, every, N - 100)
            t = np.arange(S.size) * dt * every
            back = t[(S <= K) & (t > 0.5)]
            tb = back[0] if back.size else np.nan
            print("%-45s f=%.0f S_1(0)=%.3f  sup_t S_1=%.4f (t=%.1f)  sup u=%.4f  S_1(T)=%.4f  first return<=K after t>0.5: %.2f"
                  % (name, fval, s0, S.max(), t[S.argmax()], M.max(), S[-1], tb))
