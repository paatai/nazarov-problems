# Curated by Paata Ivanisvili
"""EVIDENCE ONLY.  Comparison of mu(p) (bessel_remez.py) with the values beta(alpha), p = 2 alpha, of A. J. Carpenter and R. S. Varga,
Some numerical results on best uniform polynomial approximation of x^alpha on [0,1], Lect. Notes Math. 1550 (1993), 192-222, Table 1.1 and (1.15)."""
from flint import arb
from bessel_remez import Approx

T = {"0.0625": "0.45292476871461857962", "0.125": "0.42680839462592380658", "0.1875": "0.40752600965262244796",
     "0.25": "0.392106068652430618102878890650029516740", "0.5": "0.348648232725610043273500666090427053371",
     "0.75": "0.315241274146110718764667385665482499329", "1": "0.280169499023869133036436491230672000042",
     "1.25": "0.236444764833646384095467774828440668053", "1.5": "0.178360331692698367018815335527140747728",
     "1.75": "0.100876797359134544168608882161698102464", "2.5": "0.274965975079699883110437516131434800909",
     "3": "0.591106958627325218719176234767677064562", "3.5": "0.700436705098184747876414835264724759440",
     "4.5": "2.48295484776522075909827536398873708988", "5": "7.28031923891302778383714409174194820714",
     "5.5": "11.2733902588050755856521984424273647995"}
for a, v in T.items():
    p = arb(a).mid()
    A = Approx(p, 44)
    R = A.run()
    lo, hi = A.spread(100)
    mu = R * p.gamma() * abs((arb.pi() * p / 2).sin()) / arb.pi()
    print(f"p={a}: R={R.str(32, radius=False)} mu={mu.str(38, radius=False)}  minus table: {float(mu - arb(v)):.1e}  spread[{lo:.0e},{hi:.0e}]", flush=True)
