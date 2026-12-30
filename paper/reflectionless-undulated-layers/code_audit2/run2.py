# Curated by Paata Ivanisvili
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from pairing import run
for m, s, a in [(2, 1.5, 0.372317648254), (2, 1.2, 0.60879927), (4, 1.1, 0.96832667)]:
    for J in (20, 200, 2000, 20000):
        t, S = run(a, s, m, J); print(m, s, a, J, t, 'abs', round(S, 2), 'expected decay per decade 10^(a-s) =', round(10**(a-s), 3))
