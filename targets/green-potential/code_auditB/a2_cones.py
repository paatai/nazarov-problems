"""Hostile audit B: direct evaluation of the perturbed Poisson extensions on the cones S_z of copy N.

For the pair (W+U, V+U) of constructor_B.md we evaluate, at sample points zeta of the cones S_z
(z in Z_{<N}, N = 13 by default):
    U~ = P_H[U], grad U~, W~ = P_H[W], grad W~, V~ = P_H[V], d_eta V~, P_H[V_N-hat]
and compare with Lemma 5.1 (|grad U~| <= Xi_N, U~ <= u_N + Xi_N eta), the paper's inequalities (C4.a, b, d)
and constructor B's perturbed versions (a~), (b~), (d~), (and Lemma 6.2(c)).
Evidence only (float64 with relative coordinates near the own atom; Cantor sums by adaptive recursion).

Model of the weights (global coordinate t on R):
  copy M: T_M(x) = 2^-M + 8^-M x;  atoms z in Z_{<M} (zeros of H omega in the gaps), smeared at half-width
  eps_M = c0^2 9^-M/16 with height s_z/(2 eps_M);  V_M-hat = omega_eps pushed by T_M (mass 8^-M).
  U = kappa, b_M on B_M \\ A_M, a_M on A_M \\ dips, u_M on dips of half-width ell_M = (c0/4) 24^-M.
Approximations (all with negligible error at the evaluation points, which lie at distance >= c0 lam 3^-N/2
from every smeared atom other than the own one and from supp V_N-hat):
  * other atoms of copy N: point masses (relative error (eps_N/dist)^2 < 1e-18);
  * the eps-smoothing of omega in copy N is dropped (relative error (eps_N/d)^2 < 1e-18);
  * copies M < N: atoms as point masses, V_M-hat by the Cantor recursion on T_M([0,1]);
  * copies M > N (M <= 80): point masses at T_M(1/2); dips of copies M != N aggregated at T_M(1/2).
"""
import math
import sys
import time

sys.path.insert(0, ".")
from scipy.optimize import brentq
from cantor import cauchy_sums, hilbert_omega, gaps

N = int(sys.argv[1]) if len(sys.argv) > 1 else 13
c0 = 3.0 ** -6
rho = c0 / 8
kap = 0.01
lam = 8.0 ** -N
epsN = c0 ** 2 * 9.0 ** -N / 16
ellN = (c0 / 4) * 24.0 ** -N           # global dip half-width
ell_loc = ellN / lam                    # local dip half-width = (c0/4) 3^-N
uN = epsN / 16
aN = kap * N * N * 8.0 ** -N
bN = kap * 2.0 ** (-N / 2)
Xi = 4 / math.pi * (aN / ellN + bN * 8.0 ** N + 4 * kap * 2.0 ** N)

t0 = time.time()
G = gaps(N)                             # gaps of generations 0..N-1
atoms = []                              # (k, z, gap_left, gap_right)
for (k, l, r, a, L) in G:
    g = r - l
    z = brentq(hilbert_omega, l + c0 * g, r - c0 * g, xtol=1e-16, rtol=1e-15, maxiter=200)
    atoms.append((k, z, l, r))
print(f"# N={N}: {len(atoms)} atoms computed in {time.time()-t0:.1f}s", flush=True)
dmin = min(min(z - l, r - z) / (r - l) for (k, z, l, r) in atoms)
print(f"# min dist(atom, gap end)/|gap| = {dmin:.6f}  (Lemma 6.1: >= c0 = {c0:.6f})")


def T(M, x):
    return 2.0 ** -M + 8.0 ** -M * x


def interval_terms(c, h, dens, w):
    """Poisson value and h' for dens * 1_[c-h, c+h] at zeta with zeta - c = w (complex)."""
    val = dens / math.pi * math.atan2(2 * h * w.imag, abs(w) ** 2 - h * h)
    hp = dens * 2 * h / (math.pi * (w * w - h * h))
    return val, hp


def complement_terms(h, dens, w):
    """Poisson value and h' for dens * 1_{R \\ [c-h, c+h]} at zeta with zeta - c = w; computed without
    cancellation (angle subtended by the complement = atan2(2 h eta, h^2 - |w|^2))."""
    val = dens / math.pi * math.atan2(2 * h * w.imag, h * h - abs(w) ** 2)
    hp = -dens * 2 * h / (math.pi * (w * w - h * h))
    return val, hp


def evaluate(zs, ks, r, th):
    """All quantities at zeta = T_N(zs + r_loc e^{i th}) where r = global radius |zeta - zs_hat|."""
    rl = r / lam                                   # local radius
    e = complex(math.cos(th), math.sin(th))
    dzl = rl * e                                   # local offset from the own atom
    eta = r * math.sin(th)                         # global imaginary part
    xg = T(N, zs)                                  # global real base point (offset negligible for far terms)
    dzg = complex(0.0, eta)                        # global offset used for far terms (real offset ~ r, dropped: r << dist)
    # ---------------- W ----------------
    s_own = (2.0 / 9.0) ** ks
    Wv, Wh = interval_terms(0.0, epsN, s_own / (2 * epsN), dzl)   # local; value is scale invariant
    Wh /= lam
    W_own_v, W_own_h = Wv, Wh
    for (k, z, l, rr) in atoms:                    # other atoms of copy N, point masses s_z (local)
        if z == zs:
            continue
        w = (zs - z) + dzl
        s = (2.0 / 9.0) ** k
        Wv += s * w.imag / (math.pi * abs(w) ** 2)
        Wh += s / (math.pi * w * w) / lam
    W_copyN_v, W_copyN_h = Wv, Wh
    for M in range(1, 81):                         # other copies (global)
        if M == N:
            continue
        if M < N:
            for (k, z, l, rr) in atoms:
                if k >= M:
                    continue
                w = (xg - T(M, z)) + dzg
                s = 8.0 ** -M * (2.0 / 9.0) ** k
                Wv += s * w.imag / (math.pi * abs(w) ** 2)
                Wh += s / (math.pi * w * w)
        else:
            mass = 8.0 ** -M * sum((4.0 / 9.0) ** k for k in range(M))
            w = (xg - T(M, 0.5)) + dzg
            Wv += mass * w.imag / (math.pi * abs(w) ** 2)
            Wh += mass / (math.pi * w * w)
    # ---------------- V ----------------
    # copy N, local coordinates: P[omega](zeta'), h'_omega(zeta') = (1/pi) int dω/(y - zeta')^2
    S1, S2 = cauchy_sums(zs, dzl)
    VN_v = 0.0
    # value: (1/pi) int eta'/|y - zeta'|^2 = (1/pi) Im int 1/(y - zeta')
    VN_v = S1.imag / math.pi
    VN_h = S2 / math.pi / lam
    Vv, Vh = VN_v, VN_h
    for M in range(1, 81):
        if M == N:
            continue
        if M < N:
            S1m, S2m = cauchy_sums(xg, dzg, a=T(M, 0.0), L=8.0 ** -M, m=8.0 ** -M)
            Vv += S1m.imag / math.pi
            Vh += S2m / math.pi
        else:
            w = (xg - T(M, 0.5)) + dzg
            Vv += 8.0 ** -M * w.imag / (math.pi * abs(w) ** 2)
            Vh += 8.0 ** -M / (math.pi * w * w)
    # ---------------- U ----------------
    # U - u_N = (a_N-u_N) 1_{R\own dip} - (a_N-u_N) 1_{other dips of copy N} + (b_N-a_N) 1_{R\A_N}
    #           + (kappa-b_N) 1_{R\B_N} + sum_{M != N} [-(kappa-b_M) 1_{B_M} - (b_M-a_M) 1_{A_M} - (a_M-u_M) 1_{dips_M}]
    # (every term is of the size of the result: no cancellation).  Uv below is U~ - u_N.
    Uv, Uh = 0.0, 0j
    v_, h_ = complement_terms(ell_loc, (aN - uN), dzl); Uv += v_; Uh += h_ / lam
    for (k, z, l, rr) in atoms:                    # other dips of copy N
        if z == zs:
            continue
        v_, h_ = interval_terms(0.0, ell_loc, -(aN - uN), (zs - z) + dzl); Uv += v_; Uh += h_ / lam
    # A_N, B_N of copy N (local coordinates): A' = [-1/16-1, 17/16+1], B' = [-1/16-4^N/4, 17/16+4^N/4]
    cA, hA = 0.5, 9.0 / 16 + 1.0
    cB, hB = 0.5, 9.0 / 16 + 4.0 ** N / 4
    v_, h_ = complement_terms(hA, (bN - aN), (zs - cA) + dzl); Uv += v_; Uh += h_ / lam
    v_, h_ = complement_terms(hB, (kap - bN), (zs - cB) + dzl); Uv += v_; Uh += h_ / lam
    for M in range(1, 81):                         # other copies (global)
        if M == N:
            continue
        lM = 8.0 ** -M
        aM = kap * M * M * lM
        bM = kap * 2.0 ** (-M / 2)
        uM = c0 ** 2 * 9.0 ** -M / 256
        ellM = (c0 / 4) * 24.0 ** -M
        cM = T(M, 0.5)
        hAM = lM * (9.0 / 16) + lM
        hBM = lM * (9.0 / 16) + 2.0 ** (-M - 2)
        w = (xg - cM) + dzg
        v_, h_ = interval_terms(0.0, hAM, -(bM - aM), w); Uv += v_; Uh += h_
        v_, h_ = interval_terms(0.0, hBM, -(kap - bM), w); Uv += v_; Uh += h_
        mass = -(aM - uM) * (2 ** M - 1) * 2 * ellM
        Uv += mass * w.imag / (math.pi * abs(w) ** 2); Uh += mass / (math.pi * w * w)
    return dict(eta=eta, Wv=Wv, Wh=Wh, W_own_v=W_own_v, W_own_h=W_own_h, W_copyN_v=W_copyN_v,
                Vv=Vv, Vh=Vh, VN_v=VN_v, VN_h=VN_h, Uv=Uv, Uh=Uh)


def main():
    pi = math.pi
    th_a = (1 - 2 * pi * rho ** 2 / 225) / (1 + 2 * pi * rho ** 2 / 225 / 6)
    th_b = 1 - 25 * pi / 192
    th_d = 2 / (2 + 25 * pi / (512 * math.sqrt(2)) + pi / 16)
    alpha = math.log(2) / math.log(3)
    Cup = (14 / 13) ** 2 * 8 / (2 - alpha) * (7 * c0 / 24) ** (alpha - 2)
    print(f"# lam={lam:.4e} eps_N={epsN:.4e} ell_N={ellN:.4e} u_N={uN:.4e} a_N={aN:.4e} b_N={bN:.4e} Xi_N={Xi:.4e} Xi/8^N={Xi*lam:.5f}")
    # choose own atoms: generation 0, 1, 6, N-1 (leftmost and one next to 1/3), and the deepest atom with smallest gap distance
    chosen = []
    for kk in sorted(set([0, 1, min(6, N - 1), N - 1])):
        cand = [t for t in atoms if t[0] == kk]
        chosen.append(cand[0])
        if kk == N - 1:
            # an atom of the deepest generation adjacent to 1/3 and the one closest to its gap end
            chosen.append(min(cand, key=lambda t: abs(t[2] - 1.0 / 3)))
            chosen.append(min(cand, key=lambda t: min(t[1] - t[2], t[3] - t[1]) / (t[3] - t[2])))
    worst = {}
    hdr = ("k", "r/rmax", "theta", "U1=|gradU|/Xi", "U2=(U-uN)/(Xi eta)", "Ca1=|gradW|/(lam s/2pi r^2)",
           "Ca2=W/(3 lam s eta/pi r^2)", "Cb=dV/(192/625pi (9/2)^k/lam)", "Cd1=PVN/(16/25 (9/2)^k eta/pi lam)",
           "Cd2=V/(2PVN)", "at=12eta|W~'|/W~", "bt=|V~'|/(96/625pi (9/2)^k/lam)", "dt=V~/PVN", "c62=PVN/(Cup..)")
    print("# " + " | ".join(hdr))
    for (ks, zs, gl, gr) in chosen:
        Gz = 3.0 ** (-ks - 1)
        rmin, rmax = 4 * lam * epsN, rho * lam * Gz
        for fr in (rmin / rmax, math.sqrt(rmin / rmax), 0.5, 1.0):
            r = fr * rmax
            for th in (pi / 4, pi / 2, 3 * pi / 4):
                q = evaluate(zs, ks, r, th)
                eta = q["eta"]
                s = (2.0 / 9.0) ** ks
                main_grad = 0.5 * lam * s / (pi * r * r)
                main_val = lam * s * eta / (pi * r * r)
                gradU = abs(q["Uh"]); gradW = abs(q["Wh"])
                dVeta = q["Vh"].real                     # d_eta P = Re h'
                Vb = 192 / (625 * pi) * 4.5 ** ks / lam
                PVN = q["VN_v"]
                PVb = 16 / 25 * 4.5 ** ks * eta / (pi * lam)
                Ut = q["Uv"] + uN
                Wt = q["Wv"] + Ut; Vt = q["Vv"] + Ut
                gWt = abs(q["Wh"] + q["Uh"]); gVt = abs(q["Vh"] + q["Uh"])
                row = dict(
                    U1=gradU / Xi, U2=q["Uv"] / (Xi * eta),
                    Ca1=gradW / main_grad, Ca2=q["Wv"] / (3 * main_val),
                    Cb=dVeta / Vb, Cd1=PVN / PVb, Cd2=q["Vv"] / (2 * PVN),
                    at=12 * eta * (0.5 * gWt) / Wt, bt=(0.5 * gVt) / (96 / (625 * pi) * 4.5 ** ks / lam),
                    dt=Vt / PVN, c62=PVN / (Cup * 4.5 ** ks * eta / (pi * lam)))
                for kk, vv in row.items():
                    worst.setdefault(kk, []).append(vv)
                print(f"{ks:2d} {fr:9.2e} {th/pi:5.2f}pi | {row['U1']:.4f} | {row['U2']:+.4f} | {row['Ca1']:.4f} | {row['Ca2']:.4f} | "
                      f"{row['Cb']:.4f} | {row['Cd1']:.4f} | {row['Cd2']:.4f} | {row['at']:.6f} | {row['bt']:.4f} | {row['dt']:.4f} | {row['c62']:.2e}",
                      flush=True)
    print("\n# extreme values over all sample points (required: U1<=1, U2<=1, Ca1>=1, Ca2<=1, Cb>=1, Cd1>=1, Cd2<=1,"
          " -- note |W'| = |grad W|/2 in the paper's convention W' = d/dz, so 12 eta |W~'| uses half the gradient --"
          f" at>=theta_a={th_a:.9f}, bt>=theta_b={th_b:.4f}, dt<=2/theta_d={2/th_d:.4f}, c62<=1)")
    for kk, vv in worst.items():
        print(f"#   {kk}: min {min(vv):.6g}  max {max(vv):.6g}")


main()
