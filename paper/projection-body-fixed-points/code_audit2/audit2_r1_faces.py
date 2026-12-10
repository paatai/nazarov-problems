"""Revision-1 check of the directional-derivative proof of Lemma lem:faces.

mu = a*sigma (uniform probability on S^2) + b*lambda (uniform probability on the great circle u^perp)
     + atoms m_i * (delta_{p_i} + delta_{-p_i})/2, one of them on u^perp.
Closed forms: int |<y,v>| dsigma = |y|/2, int |<y,v>| dlambda = (2/pi)|P y| (P = projection to u^perp).
The proof gives h'(u;x) = <x,x_u> + int_{u^perp} |<x,v>| dmu, x_u = int_{<u,v> != 0} sgn<u,v> v dmu.
"""
import numpy as np

rng = np.random.default_rng(20261210)
out = []


def say(s):
    print(s)
    out.append(s)


worst = 0.0
for trial in range(200):
    u = rng.normal(size=3)
    u /= np.linalg.norm(u)
    P = np.eye(3) - np.outer(u, u)
    a, b = rng.uniform(0.2, 2.0, size=2)
    atoms = [rng.normal(size=3) for _ in range(3)]
    on = P @ rng.normal(size=3)
    atoms.append(on)
    atoms = [p / np.linalg.norm(p) for p in atoms]
    masses = rng.uniform(0.1, 1.5, size=len(atoms))

    def h(y):
        return (a * np.linalg.norm(y) / 2 + b * (2 / np.pi) * np.linalg.norm(P @ y)
                + sum(m * abs(y @ p) for m, p in zip(masses, atoms)))

    x = rng.normal(size=3)
    x_u = a * u / 2 + sum(m * np.sign(u @ p) * p for m, p in zip(masses, atoms) if abs(u @ p) > 1e-12)
    face = b * (2 / np.pi) * np.linalg.norm(P @ x) + sum(
        m * abs(x @ p) for m, p in zip(masses, atoms) if abs(u @ p) <= 1e-12)
    formula = x @ x_u + face
    t = 1e-7
    fd = (h(u + t * x) - h(u)) / t
    worst = max(worst, abs(fd - formula) / max(1.0, abs(formula)))

say("Lemma faces, revision 1: directional derivative of h_{Z(mu)} at u versus <x,x_u> + h_{Z(mu|u^perp)}(x)")
say(f"200 random (u, x, mu) with diffuse part, line part on u^perp, atoms on and off u^perp: max rel. diff {worst:.1e} (t = 1e-7)")

with open(__file__.replace(".py", ".txt"), "w") as fh:
    fh.write("\n".join(out) + "\n")
