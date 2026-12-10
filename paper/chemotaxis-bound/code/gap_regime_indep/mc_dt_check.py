# Hostile auditor H -- evidence only. The residual of the potential identity of Lemma 3.2(b) in mc_identities.py should be
# Euler-Maruyama bias, i.e. shrink linearly with dt (a sign error in the d_u Phi~ term would not). Window w = 5 (the hole
# expands on [0, 5]), start |x| = 1/2, the same random seed for each dt.
import sys
import numpy as np
import mc_identities as m

if __name__ == "__main__":
    w = 5.0
    for name, hist in [("expanding hole", m.hist_hole), ("static thinned core", m.hist_static_thinned)]:
        for dt in [1e-3, 5e-4, 2.5e-4]:
            o = m.simulate(hist, (0.5, 0.0), w, npart=4000, dt=dt, seed=7)
            lhs = m.GAMMA * o["EJ"]
            print(f"{name}, dt={dt:g}: chi E J = {lhs:.3f} +- {m.GAMMA*o['seJ']:.3f}; RHS of (b) = {o['pot_rhs']:.3f} "
                  f"(E int d_uPhi = {o['Edu']:.3f}); residual RHS-LHS = {o['pot_rhs']-lhs:.3f}; "
                  f"virial residual = {o['virial_rhs']-o['EA']:.4f}")
            sys.stdout.flush()
