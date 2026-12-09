"""Proposition A (expansion step  d2 <= C_A lam^2 d4)  --  constant chain in interval arithmetic.

Notation as in blind_reconstruction_C.md, Section 4.  All "small atoms" (sup norms of v^(j), j<=4, of r - 1 = v + v'',
r' and r'', and w_j = sup sqrt(v^(j)^2 + v^(j+1)^2)) are bounded by d := d4 <= delta.  Every bound below has the form
lam^2 * d * (nondecreasing function of (lam, d)), so evaluating at (lam_max, delta) and dividing by lam_max^2 delta gives
an admissible constant (Section 4.9 of the write-up).
"""
from mpmath import iv
from ia import I, hi, lo, acos_bracket

N_TOT = I("3.2458")      # >= N0 + N1 + N2, certified by kernels.py (3.245787...)


def defect_constant(delta):
    """C_* of Lemma D for the class K(1-delta, 1+delta, 1-delta, 1+delta)."""
    d = I(delta)
    r, R, rm, rp = 1 - d, 1 + d, 1 - d, 1 + d
    g0 = acos_bracket(r / R)                       # gamma_0 = arccos(r/R)
    c1 = iv.sin(2 * g0) / (2 * g0)                 # (enclosure; decreasing in gamma_0)
    c1 = iv.mpf(c1.a)
    L = R**2 / (rm * r)
    Cs = R * rp * L**2 / (2 * c1**2 * r**4)
    return dict(gamma0=g0, c1=c1, L=L, Cstar=Cs)


def chain(lam_max, delta, ncell=400, verbose=True):
    lam = I(lam_max)
    d = I(delta)
    hp = 1 + d
    Pm, Pp = 1 - d, 1 + d
    um = lam * (1 + d)                 # chord levels |u| <= lam h <= u_m
    Cst = um + d                       # |cos(beta - theta)| <= u_m + w_1
    Sm = iv.sqrt(1 - Cst**2)
    # ---- theta-derivatives of Xi = -1/(P S^3) at fixed u (Section 4.4)
    tau = d / (Pm * Sm)
    ntheta = (1 + tau) * d + tau * d
    PStheta = d * (1 + tau) + Pp * Cst * tau
    tautheta = ntheta / (Pm * Sm) + d * PStheta / (Pm * Sm)**2
    Ptheta = d * (1 + tau)
    Ptt = d * (1 + tau)**2 + d * tautheta
    Stheta = Cst * tau
    Stt = tau**2 + Cst * tautheta
    Q0m = Pm * Sm**3
    q1 = Ptheta + 3 * Pp * Stheta
    q2 = Ptt + 6 * Ptheta * Stheta + 6 * Pp * Stheta**2 + 3 * Pp * Stt
    X0 = 1 / Q0m
    X1 = q1 / Q0m**2
    X2 = q2 / Q0m**2 + 2 * q1**2 / Q0m**3
    B1 = hp**2 * d * X0 / 2 + hp**3 * X1 / 6              # >= sup |E'|
    B2 = hp * d**2 * X0 + hp**2 * d * X0 / 2 + hp**2 * d * X1 + hp**3 * X2 / 6   # >= sup |E''|

    # ---- fourth-order term E4 = E - Psi2 against the disc (Section 4.5)
    def MDelta(w):
        C = w + d
        S2 = 1 - C**2
        S = iv.sqrt(S2)
        f = (3 * S2**(-2) / S + 15 * C**2 * S2**(-3) / S) / Pm**3        # f(P_-, C)
        fC = (45 * C * S2**(-3) / S + 105 * C**3 * S2**(-4) / S) / Pm**3   # sup |d f/dC|
        return (d / (Pm**4 * S**5) + 3 * d**2 / (Pm**5 * S**5) + 10 * d * C / (Pm**4 * S**6)
                + 3 * f / Pm * d + fC * d)

    integ = I(0)
    for j in range(ncell):
        s0 = hp * j / ncell
        s1 = hp * (j + 1) / ncell
        Mmax = MDelta(lam * s1)            # MDelta nondecreasing in w
        integ += iv.mpf(Mmax.b) * ((hp - s0)**5 - (hp - s1)**5) / 5
    E4main = lam**2 * integ / 24
    E4H = d * lam**2 * hp**4 * (1 - um**2)**(-2) / iv.sqrt(1 - um**2) / 8
    oscE4 = 2 * (E4main + E4H)

    # ---- assembly (Sections 4.6-4.8)
    Cs = defect_constant(delta)["Cstar"]
    Fm, Fp = (1 - d)**2, (1 + d)**2
    Qm = (1 - d)**6 / (1 + d)**4
    estar = lam**2 * (2 * hp * lam**2 * B1**2 + hp * Fp * B2 + 2 * d * Fp * B1) / (Fm**2 * Pm)
    astar = (6 * oscE4 + 6 * Cs * lam**2 * B1**2) / Qm
    bstar = Cs * lam**4 * B1**2 / Fm
    X2b = (estar + astar + bstar + astar * bstar) / ((1 - astar) * (1 - bstar))
    Xs = X2b / (1 + iv.sqrt(1 - X2b))
    aG = lam**2 / 6
    Gmax = 1 / ((1 - aG * (1 + Xs))**2 * (1 - Xs))
    dGmax = 1 / ((1 - aG * (1 + Xs))**3 * (1 - Xs)**2)
    et = oscE4 / 2
    ct = Fp + lam**2 * et
    qk = ct**2 * dGmax * Xs + (2 * ct * lam**2 * et + lam**4 * et**2) * Gmax
    nu_nl = d * (6 + 4 * d + d**2)
    CS = N_TOT / (1 - N_TOT * nu_nl)
    d2 = CS * qk
    CA = d2 / (lam**2 * d)
    out = dict(um=um, Sm=Sm, tau=tau, B1=B1, B2=B2, X0=X0, X1=X1, X2=X2, E4main=E4main, E4H=E4H, oscE4=oscE4,
               Cstar=Cs, estar=estar, astar=astar, bstar=bstar, Xs=Xs, Gmax=Gmax, dGmax=dGmax, qk=qk, CS=CS, CA=CA)
    if verbose:
        print(f"--- lam_max = {lam_max}, delta = {delta}, cells = {ncell}")
        print(f"  u_m <= {hi(um):.6f}, S_- >= {lo(Sm):.6f}, tau* <= {hi(tau):.6f}")
        print(f"  Xi* <= {hi(X0):.6f}, Xi_1* <= {hi(X1):.6f}, Xi_2* <= {hi(X2):.6f}")
        print(f"  B1 = sup|E'| bound <= {hi(B1):.6e} (= {hi(B1)/float(delta):.4f} d),  B2 = sup|E''| bound <= {hi(B2):.6e} (= {hi(B2)/float(delta):.4f} d)")
        print(f"  osc E4 <= {hi(oscE4):.6e} = {hi(oscE4/(lam**2*d)):.4f} lam^2 d   (main {hi(E4main/(lam**2*d)):.4f}, H-term {hi(E4H/(lam**2*d)):.4f}; x2)")
        print(f"  C_* <= {hi(Cs):.6f}")
        print(f"  e* <= {hi(estar/(lam**2*d)):.4f} lam^2 d,  a* <= {hi(astar/(lam**2*d)):.4f} lam^2 d,  b* <= {hi(bstar/(lam**2*d)):.6f} lam^2 d")
        print(f"  |Lambda - 1| <= X* <= {hi(Xs/(lam**2*d)):.4f} lam^2 d;  Gamma_max <= {hi(Gmax):.6f}, |Gamma'|_max <= {hi(dGmax):.6f}")
        print(f"  ||q - kappa|| <= {hi(qk/(lam**2*d)):.4f} lam^2 d;  C_S' <= {hi(CS):.6f}")
        print(f"  ==> C_A <= {hi(CA):.4f}")
    return out


if __name__ == "__main__":
    dc = defect_constant("0.01")
    print(f"defect constant: gamma0 in [{lo(dc['gamma0']):.6f},{hi(dc['gamma0']):.6f}], c1 >= {lo(dc['c1']):.6f}, "
          f"L <= {hi(dc['L']):.6f}, C_* <= {hi(dc['Cstar']):.6f}")
    for lm in ["0.4", "0.5"]:
        chain(lm, "0.01", ncell=400)
