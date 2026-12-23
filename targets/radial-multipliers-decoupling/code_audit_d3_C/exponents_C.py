"""Curated by Paata Ivanisvili
Independent exact check of the exponents used in blind_reconstruction_d3_B.md (Sections 3-7), derived from the text.
A bound C H^a <= H^b for large H needs a < b; every line prints the slack b - a (must be > 0).
The parameters are taken as upper bounds (ka = ga = eta = 1e-4, tau up to its maximal admissible value, J at its minimal value)."""
from fractions import Fraction as F
ka = ga = eta = F(1, 10000); N = 1000; J = 100*(N+4)*10000
tau = min(F(1, 100000), ka/(8*N), ga/(100*J)); worst = {}
def lt(name, a, b):
    a, b = F(a), F(b); worst[name] = b - a
    assert b > a, (name, float(a), float(b))
A = (1-tau)/2                                      # A_H = H^A
# --- Lemma 4.2
v = 1-4*ga                                         # |v|, |t| >= c H^v
gap = 2*A + 6*ka - v; lt("| |v|-|t| | <= H^.002", max(gap, 3*ka), F(2, 1000))
lt("|omega-theta|^2 <= H^(-1+.002)", gap - v, -1 + F(2, 1000))
lt("directions per pair <= H^.002 (area count)", 2*A + gap - v, F(2, 1000))
n0 = 2*A - F(1, 100) - F(2, 1000); lt("n0 >= H^.987", F(987, 1000), n0)
sig = F(2, 100); lt("contact error <= sigma", (gap - v)/2, -sig); lt("sigma A^2 << n0", 2*A - sig, n0)
q = F(1002, 1000); lt("q(P-P') = O(H^1.002)", F(2, 1000) + 1, q + F(1, 10**9))
ep = q - v; lt("pi(z) = mu xi + O(H^.0024)", ep, F(24, 10000) + F(1, 10**9))
z1 = 5*sig + 4*ga; lt("|z1| <= H^.101", z1, F(101, 1000)); e = 5*sig + F(24, 10000); lt("|eps| <= H^.103", e, F(103, 1000))
xi = max(F(101+103, 1000), F(206, 1000)); lt("two balls", max(xi + F(101, 1000), F(103, 1000)), F(31, 100)); lt("count", F(31, 100) + eta, F(32, 100))
lt("double counting is contradictory", F(1, 100) + F(32, 100) + 3*(1+eta), 4*F(987, 1000))
# --- Lemma 4.3
c2 = F(1, 1000); s = F(1, 50); g = -F(1, 2000)
lt("small N / poor planes", max(1-c2, 1-2*c2) - 2*A, g); lt("rich planes", -c2, g)
lt("non-spread quadruples", -s + c2, -4*(2*c2+eta)); lt("spread quadruples", eta + 5*s + F(1, 10) + 4*(2*c2+eta), 1-c2)
# --- Lemma 5.1-5.3
vJ = J*tau + A + F(1, 10); lt("||v||_(J) <= H^.7", vJ, F(7, 10)); mu = F(N+4, J)
lt("error e_P", -ka + mu*F(7, 10) + tau*N, -ka/2); lt("tail beyond K^2", 3*ka - 2*J*ka + F(7, 10), -60)
lt("cells -> (4.2)", 2*ka, 3*ka); lt("discarded part", A - 60 + 1, -50); lt("(1+H)|b|^2", 1 - 100, -1)
# --- Section 6
lt("bad points", 0, ga); lt("distance of blocks", v, (1-2*ga)*(1-ga)); lt("S_J growth", 2*tau*J*2/ga + F(1, 100), F(1, 10))
lt("H_j vs radii, j<m", 1-ga/2, 1-tau); lt("top density", 2*tau, eta); lt("top level: A^2 <= r", 2*A, 1-tau+F(1, 10**30))
lt("claim (6.8)", max(F(1, 16), 2*ka, 1-2*A), F(1, 10)); lt("contact is marked", F(1, 20), F(1, 16)); lt("cap of the contact", 1-4, -A)
lt("L1 cost, top (ii)", 2*tau - ka/2, 0); lt("L1 cost, lists", g + 2*tau, -F(1, 4000)); lt("L1 cost, contacts", 2*tau - F(1, 100), -ka/2)
lt("(6.12)", 2+1+eta+3-20-3+F(0), 2-2*tau); lt("(6.13) contacts", -2+1+eta+1-20, -1)
lt("(6.13) case beta", 1+1+eta-3, -1+eta+F(1, 10**9))
# --- Section 7
for qq in (F(4), F(3)):
    p = qq/(qq-1); vs = 1/(qq-2); assert vs*(2-p) == p-1 and 2-p <= p <= F(3, 2)
print(f"{len(worst)} inequalities hold; J={J}, tau={float(tau):.2e}")
print("smallest slacks:"); [print(f"   {float(b):.3e}  {a}") for a, b in sorted(worst.items(), key=lambda t: t[1])[:12]]
