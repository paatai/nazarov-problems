"""N2b (evidence only): the branch L^2/a of R3.  gamma = 64, L = 32, theta = 1, chi = gamma, eps = 1,
M0 = 2*(gamma+1)*e^a for several a >> gamma/8.  Far grid refined (h <= 0.005) to limit lattice-tail error.
Compare tau_C with L^2/(4a) (Gamma-law arrival scale) and with the chemotactic time (~0.33 L^2/gamma)."""
import types, numpy as np
src = open('n2_halftime.py').read()
src = src.replace("h = min(0.02, 0.004 + 0.01 * (r - 2.0))", "h = 0.005")
mod = types.ModuleType('n2d'); exec(compile(src, 'n2d', 'exec'), mod.__dict__)
g, L = 64, 32.0
print(f"chemotactic reference: 0.33*L^2/gamma = {0.33*L*L/g:.3f}")
print("   a     tau_C    L^2/(4a)   tau_C*a/L^2")
for a in (20.0, 40.0, 80.0, 160.0):
    M0 = 2 * (g + 1) * np.exp(a)
    tau, n, dt = mod.run(g, L, B=M0 / g, nsteps_est=6000)
    print(f"{a:5.0f}  {tau:.4f}   {L*L/(4*a):.4f}     {tau*a/L**2:.4f}   (cells {n})", flush=True)
