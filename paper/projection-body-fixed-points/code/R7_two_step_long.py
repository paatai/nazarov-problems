"""R7: sup_x (L^*)^k 1 (x) for k = 1, 2, 4 on the full half-line x = |tan alpha| in (0, inf), by nested quadrature.
||L^k||_{TV} = sup_x (L^*)^k 1 (x).  If sup (L^*)^2 1 = 2 then r(L) <= sqrt 2, hence r(L) = sqrt 2 with the lower bound.
(L^* f)(x) = 4 int_0^{pi/2} w(x, sin b) f(pi / (4 x sin b)) db,  w(x,s) = sqrt((1/16 + x^2 s^2/pi^2)/(1+x^2)).
f is tabulated on a log grid in x and extended by its exact limits at x -> 0 and x -> inf (both are attained continuously).
"""
import numpy as np

PI = np.pi
g_nodes, g_w = np.polynomial.legendre.leggauss(64)


def w(x, s):
    return np.sqrt((1 / 16 + x ** 2 * s ** 2 / PI ** 2) / (1 + x ** 2))


def apply_Lstar(f_tab, ygrid, f0, finf, x):
    """(L^* f)(x) with f given on log-grid (ygrid=log x) and limits f0 (x->0), finf (x->inf)."""
    # composite Gauss on [0, pi/2] split into pieces, refined near b=0 where x' blows up
    pieces = np.r_[0, np.geomspace(1e-12, PI / 2, 60)]
    tot = 0.0
    for a, b in zip(pieces[:-1], pieces[1:]):
        bb = 0.5 * (b - a) * g_nodes + 0.5 * (b + a)
        s = np.sin(bb)
        xp = PI / (4 * x * s)
        yp = np.log(xp)
        fv = np.interp(yp, ygrid, f_tab, left=f0, right=finf)
        tot += 0.5 * (b - a) * np.sum(g_w * 4 * w(x, s) * fv)
    return tot


def main():
    ygrid = np.linspace(-40, 40, 4001)
    xg = np.exp(ygrid)
    f = np.ones_like(ygrid)
    f0, finf = 1.0, 1.0
    out = []
    for k in range(1, 41):
        newf = np.array([apply_Lstar(f, ygrid, f0, finf, x) for x in xg])
        # exact limits: x->0: L^*f -> (pi/2) * finf ; x->inf: L^*f -> (4/pi) * f0 (weight s/pi, x' -> 0)
        new0, newinf = (PI / 2) * finf, (4 / PI) * f0
        f, f0, finf = newf, new0, newinf
        i = np.argmax(f)
        out.append(f"k={k}: sup (L^*)^k 1 = {f.max():.8f} at x={xg[i]:.3e}; limits x->0: {f0:.6f}, x->inf: {finf:.6f}; "
                   f"sup^(1/k) = {f.max()**(1/k):.6f}")
    out.append(f"sqrt2 = {np.sqrt(2):.6f}, pi/2 = {PI/2:.6f}")
    txt = "\n".join(out)
    print(txt)
    with open(__file__.replace(".py", ".txt"), "w") as fh:
        fh.write(txt + "\n")


if __name__ == "__main__":
    main()
