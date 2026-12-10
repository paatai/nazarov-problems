"""(N5) The two-atom threshold r_*(beta) of Theorem AH(b): zero of F(r) = A r^(1-sigma) - (r-1)^(-beta) - Q(r) on (1, inf)."""
import mpmath as mp
import atoms_halfline as ah

mp.mp.dps = 20
for beta in ['0.02', '0.05', '0.1', '0.2', '0.3', '0.5', '0.7', '0.8', '0.9', '0.95', '0.99']:
    m = ah.Model(mp.mpf(beta))
    F2 = m.F(mp.mpf(2))
    rs = mp.findroot(m.F, (mp.mpf('1.5'), mp.mpf(40)), solver='anderson')
    print(f"beta={beta}: A={mp.nstr(m.A, 8)}, F(2)={mp.nstr(F2, 6)}, r_*={mp.nstr(rs, 10)}, p_*={mp.nstr(1 - 1 / rs, 8)}, "
          f"F(r_*)={mp.nstr(m.F(rs), 3)}")
