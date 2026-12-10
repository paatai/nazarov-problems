"""Evidence only: periodic slab + atom (code_A/slab_atom.py), ratio w/(rho_bar*g) as the gap g=1-2l -> 0.
usage (from targets/reflectionless-products): nice -n 10 python3 code_H/gap_scaling.py beta n l1 l2 ...
run for this pass: beta in 0.3 0.5 0.8, n = 8, l in 0.45 0.475 0.4875 0.49375; output in code_H/gap_scaling.out."""
import sys, time
sys.dont_write_bytecode = True
sys.path.insert(0, 'code_A')
import slab_atom as sa

beta = float(sys.argv[1])
n = int(sys.argv[2])
for l in [float(s) for s in sys.argv[3:]]:
    t0 = time.time()
    c, res, pmin, mass = sa.solve(beta, l, n, b=1.0, verbose=False)
    g = 1 - 2 * l
    rho_bar = mass / (2 * l)
    print(f"beta={beta} n={n} g={g:.5f} rel.resid={res:.1e} min(poly)={pmin:.4f} w/(rho_bar*g)={1.0/(rho_bar*g):.5f} "
          f"[{time.time()-t0:.0f}s]", flush=True)
