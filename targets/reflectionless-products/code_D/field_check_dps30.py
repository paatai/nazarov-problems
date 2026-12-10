"""(N5) Precision dependence of the direct field check for beta = 0.8 (atoms {0, 0.5, 0.9}, half-line [1, inf)):
W(t) - W(1) at interior points t of the half-line, at 20 and 30 digits."""
import mpmath as mp
import atoms_halfline as ah

m = ah.Model(0.8)
ps = [mp.mpf(0), mp.mpf('0.5'), mp.mpf('0.9')]
wts = m.solve(ps)
for dps in (20, 30):
    mp.mp.dps = dps
    print(dps, [(t, mp.nstr(m.field_diff(ps, wts, mp.mpf(t)), 5)) for t in ['1.05', '1.3', '1.5', '2.0', '3.0']])
