# Curated by Paata Ivanisvili
"""Rigorous check of the printed local parameters l. 1765-1781 for n=6..12 (V-bounds taken as given in l. 1764)."""
from flint import arb, fmpq
import rig, local as LC
from rig import Q
def contr(n, L, H, V0, d2):
    m = n - 1; L = arb(L); H = arb(H); Dm = lambda z: 1 / sum((z ** i for i in range(1, m + 1)), arb(0)); A0 = Dm(H)
    PL = -((1 / L - 1) - (1 - L ** (m - 1)) / (m - 1)); J = -PL / (1 - L ** m); l = (Dm(L) - A0) / J; rj = rig.rj(n, 8)
    Gam = abs(rj[6]) + (abs(rj[2]) - abs(rj[6])) * d2; t4 = fmpq(9) if n == 6 else (4 * (n + 2) * rj[4]) ** 2
    T2 = t4 + fmpq(2 * n, m) ** 2 * d2
    return (arb(Gam) + H ** 2 * J * arb(T2) / (4 * l)) / A0, Dm, T2
for n in range(6, 13):
    if n <= 10:
        V0 = fmpq(1, 2500); k, B, L, H = 250, Q('.944'), Q('.885'), Q('1.06'); d2 = fmpq(9 * (n - 1), 2 * (n + 2)) * V0
        ax = LC.axes(n, V0, k, B, L); ra, Dm, T2 = contr(n, L, H, V0, d2)
        Rinv = arb(B) - Dm(arb(L)) * arb(T2).sqrt() * arb(V0)          # 1/R >= b-D_m(L) T_0 V
        print(n, 'axes', ax, '1/R>=', Rinv.str(6), 'R<=1.06:', bool(1 / Rinv <= arb(H)), 'contraction ratio', ra.str(6), bool(ra < 1), flush=True)
    elif n == 11:
        V0 = Q('.00031'); k = 200; eps = (arb(V0) * LC.ratio_M(n, k)).sqrt(); b = (1 - eps) * (arb(2 * k - 1) / (n + 2 * k - 2)).sqrt()
        # K/R in the unit ball cut by the slab of half width .84: support G(y)=.84 sqrt(y)+sqrt((1-.84^2)(1-y)); z=c/h >= b/G
        y = arb(fmpq(2 * k + 1, n + 2 * k)); La = arb(Q('.84')); G = La * y.sqrt() + ((1 - La ** 2) * (1 - y)).sqrt()
        H = Q('1.005') / Q('.954'); ra, *_ = contr(n, Q('.84'), Q('1.06'), V0, fmpq(0))
        print(n, 'b>=', b.str(6), bool(b > Q('.954')), 'r/R>.84:', bool(arb(Q('.954')) / G > 1 + eps), 'R<=', float(H.p) / float(H.q), 'contraction (L=.84,H=1.06)', ra.str(6), bool(ra < 1), flush=True)
    else:
        V0 = Q('.001'); ax = LC.axes(n, V0, 250, Q('.926'), Q('.83')); ra, *_ = contr(n, Q('.83'), Q('1.086'), V0, fmpq(0)); H = Q('1.005') / Q('.926')
        print(n, 'axes', ax, 'R<=', float(H.p) / float(H.q), 'contraction', ra.str(6), bool(ra < 1), flush=True)
