# Curated by Paata Ivanisvili
"""RIGOROUS (arb): interior maximizing position, PROOFS.md P.3, for the rows (n,h)=(90,1.81), (116,1.74), (130,1.74); each row is valid for every N>=n.
Used: (116,1.74) with delta<2.995 in Part R, (130,1.74) in Part U.     usage: python3 interior_check.py"""
from prove_unbounded import interior
for n, h in ((90, "1.81"), (116, "1.74"), (130, "1.74")):
    ok, delta, al, Lp = interior(n, h, rounds=9)
    print("n>=%d h=%s l=.45 ok=%s  alpha<%s  L^(3n/(n-1))>%s  delta<%s" % (n, h, ok, al.str(9), Lp.str(9), delta.str(9)), flush=True)
    assert ok
    if n == 116: assert float(delta.upper()) < 2.995
print("interior position: proved")
