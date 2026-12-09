"""lambda_min of T_J on L^2_{0..l-1} for an arc J of length 1/4 (Arb 256 bits, verified enclosures);
compare with the values v_2..v_8 reported in Section 9 of the paper (found there by search over E)."""
import flint
from flint import arb, arb_mat, acb_mat
flint.ctx.prec = 256
chi = lambda r: arb(1)/4 if r == 0 else (arb(r)/4).sin_pi()/(arb.pi()*r)
paper = {2: 2.5e-2, 3: 1.5e-3, 4: 7.3e-5, 5: 3.3e-6, 6: 1.5e-7, 7: 6.5e-9, 8: 2.8e-10}
for l in range(2, 11):
    M = arb_mat([[chi(b - a) for b in range(l)] for a in range(l)])
    ev = sorted((e.real for e in acb_mat(M).eig(algorithm="rump")), key=lambda z: float(z.mid()))
    print(f"l={l:2d}  arc lambda_min = {ev[0].str(8, radius=False)}   paper v_l = {paper.get(l, '-')}")
