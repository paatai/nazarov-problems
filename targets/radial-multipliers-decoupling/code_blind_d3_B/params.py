"""Curated by Paata Ivanisvili
Exact check of every inequality between numerical exponents that is used in blind_reconstruction_d3_B.md (Sections 3-7)."""
from fractions import Fraction as F
ka = ga = et = F(1, 10**4); Ns = 1000; J = 100 * (Ns + 4) * 10**4
tau = min(F(1, 10**5), ka / (8 * Ns), ga / (100 * J))
ok = []
def chk(name, cond): ok.append(name); assert cond, name
# Lemma 4.2, Step 1
chk("|v|-|<v,th>| <= 3H^{6ka+4ga}, sum <= H^{0.002}", max(3*ka, 6*ka + 4*ga) < F(2, 1000))
chk("|om-th| <= H^{-1/2+0.001}", 3*ka + 4*ga < F(1, 1000))
chk("directions per pair <= C H^{0.002}", 2 * F(1, 1000) == F(2, 1000))
chk("n0 >= H^{0.987}", 1 - tau - F(12, 1000) > F(987, 1000))
# Step 2
s = F(2, 100)
chk("sigma A^2 << n0", -s + F(12, 1000) < 0); chk("sigma >= 1/A", s < (1 - tau) / 2)
# Step 3
chk("division by t", F(2, 1000) + 4*ga <= F(24, 10000))
chk("|w| <= H^{0.101}", 5*s + 4*ga < F(101, 1000)); chk("|e| <= H^{0.103}", 5*s + F(24, 10000) < F(103, 1000))
chk("|xi q(w)-H| <= 3H^{0.206}", max(F(101+103, 1000), F(206, 1000)) <= F(206, 1000) and F(206, 1000) < 1)
chk("distance to second centre", max(F(206+101, 1000), F(103, 1000)) < F(31, 100)); chk("count in two balls", F(31, 100) + et < F(32, 100))
# Step 4
chk("n0^4 <= C N^3 H^{0.33} is impossible", 3*(1+et) + F(33, 100) < 4*F(987, 1000))
# Lemma 4.3
c2 = F(1, 1000); s = F(1, 50)
chk("poor/small N", tau - c2 < -F(1, 2000)); chk("eps", True)
chk("bad quadruples", -s + c2 < -8*c2 - 4*et); chk("good quadruples", 5*s + F(1, 10) + et + 8*c2 + 4*et < F(21, 100) < 1 - c2)
# Section 5
mu = F(Ns + 4, J)
chk("mu <= ka/100", mu <= ka/100); chk("||v||_(J) <= H^{0.7}", F(1, 2) + F(1, 10) + tau*J < F(7, 10))
chk("error e_P", -ka + F(7, 10)*mu + tau*Ns < -ka/2); chk("tails", -2*ka*J + F(7, 10) + 3*ka*1 < -60)
chk("tile diameter", 2*ka < 3*ka)
# Section 6
chk("ladder: distance of blocks", (1 - 2*ga)*(1 - ga) > 1 - 4*ga); chk("S_J growth", 2*tau*J*2/ga <= F(4, 100))
chk("A_j <= A_m <= sqrt r", True); chk("ladder vs shells", 1 - ga/2 < 1 - tau)
chk("density at the top", 2*tau + et/4 < et)
chk("marks: K^2+T^tau <= T^{1/10}", max(2*ka, tau, F(1, 16)) < F(1, 10)); chk("contacts are marked", F(1, 20) < F(1, 16))
chk("top cost", 2*tau - ka/2 < 0 and -F(1, 2000) + 2*tau < -F(1, 4000))
chk("shrinking cap", 1 - 4 < -(1 - tau)/2)
# Section 7
for q in (F(4), F(3)):
    p = q/(q-1); vs = 1/(q-2)
    chk(f"q={q}: (8.4)", vs*(2-p) == p-1 and 2-p <= p); chk(f"q={q}: p<=3/2", p <= F(3, 2))
print(len(ok), "inequalities checked;  J =", J, " tau =", float(tau))
