"""Paper audit 1 (v5), evidence only. Re-reads the hostile audit's output e4_green_out.txt (code/exponent_indep/)
and recomputes the ratio of the computed quantity e*Rlam to three right-hand sides:
  B32   : the write-up's bound (3.2) (theta(alpha) * eps_writeup(gamma,V) * J), as printed by the audit;
  Bpap  : the paper's (eq:circle) with P_a(tau_b<V) replaced by eps(gamma,V)=0.15(1+V)gamma^2 e^{-gamma/8} (Lemma 9.9);
  B0    : the paper's (eq:circle) with P_a(tau_b<V) replaced by 0 (a lower bound for the right side of eq:circle).
Usage: python3 ratio_circle.py ../code/exponent_indep/e4_green_out.txt
"""
import sys
import numpy as np

def eps_E2(g, V):
    b0 = g / 2 - 4
    return (b0 ** 2 * V / 16 + b0 ** 1.5 * np.sqrt(3 * V) / 8) / (np.exp(3 * b0 / 16) - 1) + np.exp(-3 * b0 / 16)

def eps_paper(g, V):
    return 0.15 * (1 + V) * g * g * np.exp(-g / 8)

def bound(g, a, alpha, V, P):
    b = 2 * max(a, 1.0)
    J = 8 * V / a ** 2 + 8 * np.sqrt(V) / a
    th = 1 + np.sqrt(np.pi / alpha)
    return 2.954 * ((1 + th * P) * J + np.sqrt(np.pi) * (16 * b * np.sqrt(V) / a ** 2
                    + 8 * b / a * np.arcsinh(np.sqrt(V / (b * b * alpha)))))

rows = []
g = a = V = None
for line in open(sys.argv[1]):
    if line.startswith("# gamma="):
        parts = dict(p.split("=") for p in line[2:].split() if "=" in p)
        g = float(parts["gamma"]); a = float(parts["a"]); V = float(parts["V"])
        continue
    if line.startswith("#") or not line.strip():
        continue
    f = line.split()
    al, rho, eR, B32 = float(f[0]), float(f[1]), float(f[2]), float(f[3])
    rows.append((g, a, rho, al, eR, B32,
                 bound(g, a, al, V, eps_paper(g, V)), bound(g, a, al, V, 0.0), bound(g, a, al, V, eps_E2(g, V))))
rows = np.array(rows)
print("check: our recomputation of B32 vs printed: max rel diff = %.2e" % np.max(np.abs(rows[:, 8] / rows[:, 5] - 1)))
for name, col in (("B32 (write-up, as printed)", 5), ("Bpap (paper, eps of Lemma 9.9)", 6), ("B0 (paper, P=0)", 7)):
    r = rows[:, 4] / rows[:, col]
    k = int(np.argmax(r))
    print(f"max ratio e*R/{name:32s} = {r[k]:.4f}  at gamma={rows[k,0]:g}, a={rows[k,1]:.4f}, rho={rows[k,2]:.6f}, alpha={rows[k,3]:.0e}")
print("eps_writeup(100,1.5) = %.4f, eps_paper(100,1.5) = %.4f" % (eps_E2(100, 1.5), eps_paper(100, 1.5)))
print("eps_writeup(1600,1.5) = %.3e, eps_paper(1600,1.5) = %.3e" % (eps_E2(1600, 1.5), eps_paper(1600, 1.5)))
for gg in (100.0, 1600.0):
    sel = rows[:, 0] == gg
    for name, col in (("B32", 5), ("Bpap", 6), ("B0", 7)):
        r = rows[sel, 4] / rows[sel, col]
        print(f"gamma={gg:g}: max e*R/{name} = {r.max():.4f}")
