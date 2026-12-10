"""Confirmation round (version 2, revision 1) of paper audit 1.

Arguments: the version-2 main.tex (commit 52f3a58d), the directory with the two L128 certificate files, the output path.
The revised main.tex and main.pdf are read from the paper folder (one level up).
"""
import hashlib
import json
import os
import statistics
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.normpath(os.path.join(HERE, ".."))
RECORD = os.path.normpath(os.path.join(PAPER, "..", "..", "targets", "uncentered-maximal-dimension"))
sys.path.insert(0, HERE)
from audit1_exact_verify import load_certificate  # noqa: E402

D = 2 ** 20
EXPECTED = {"main.tex": "e354fdc7669151708dfc4f93cdf39143", "main.pdf": "967bce901bc7c595017bb08ac63d57a9"}

# (label, old strings that must be absent from revision 1, new or merged strings that must be present)
FIXES = [
    ("F1 (l.150, merged with audit 2 F4, weakened per ruling)",
     [r"by Theorem~\ref{thmCE}, for $n\ge2$ the best constants in (a) and (b) are at least $1+1.454\cdot10^{-5}$."],
     [r"for $n\ge2$ the best constants in (a) and in the first inequality of (b) are at least $1+1.454\cdot10^{-5}$, "
      r"and by the proof of Theorem~\ref{thmCE}(e) the best constant in the second inequality of (b) is at least "
      r"$1/(1-9\cdot10^{-6})$."]),
    ("F2 (l.381, merged with audit 2 S2)",
     [r"exceeds $|S|=L^k|V|$ only if", r"this means $L>1.7606"],
     [r"exceeds $|S|=L^k|V|$ if and only if $(1-2D/L)^k(1+\delta)>1$",
      r"this sufficient condition reads $L>1.7606\cdot10^7k$"]),
    ("F3a (l.415, inside counts)",
     [r"and $64484$ at $\theta=0$;"],
     [r"Inside: $2063876$ families $(P,\sigma,m)$ visited, of which $65528$ are admissible for $\theta\in(0,1)$ and "
      r"$130012$ at $\theta=1$ (the $32503$ squares of integer side, once for each vertex); the $64484$ families with "
      r"$m\ge1$ among the former are also tested at $\theta=0$, and every other admissible $Q_0$ is the square $Q_1$ of "
      r"the family $m-1$; $7313$ interior vertices $\theta^*$; no violation; over the squares of side at least $1$ the "
      r"largest value of $\Phi$ is"]),
    ("F3b (l.415, crossing maximum)",
     [r"no violation; the largest value is $-24797"],
     [r"no violation; over the squares of side at least $1$ the largest value is "
      r"$-24797/50385125376\approx-4.92\cdot10^{-7}$"]),
    ("F3c (l.416, category maxima)",
     [r"by category, the largest values of $\Phi$ are"],
     [r"by category, the largest values of $\Phi$ over the squares of side at least $1$ are $-4.92\cdot10^{-7}$, "
      r"$-2^{-18}$ and $-2^{-20}$."]),
    ("F4 (l.621, open problem 2)",
     [r"both decay exponentially in $n$"],
     [r"Below that value, as far as we know, there is no lower bound independent of $n$: the gain over $1$ in the bound "
      r"of \cite{IJN} is at most $\frac1{(p-1)2^n}$ (Remark~\ref{rem:besicovitch}), the bounds of \cite{PD} also go "
      r"through the Besicovitch constant, Theorem~\ref{thmCov}(c) is non-trivial only for "
      r"$p<\frac{2^{n/2}}{2^{n/2}-1}$, and the centered inequality is known only for $n\le2$ \cite{Zb} and for $p$ "
      r"close to $1$ \cite[\S1]{IZ}."]),
    ("F5a (l.622, open range; merged with audit 2 F6)",
     [r"$t\in(0.7506,1)$"],
     [r"hold in the plane for $t\in(2^{19}/698525,1)$? For $t\le2^{19}/698525=0.75056\ldots$ it fails, by the proof "
      r"of Theorem~\ref{thmCE}(e)."]),
    ("F5b (l.622, bounds for C_n(lambda))",
     [r"lies between $1/(2^{n/2}\lambda)$"],
     [r"is at least $\max\{1/(2^{n/2}\lambda),\,1+\frac{1-\lambda}{B_n\lambda}\}$ (Theorem~\ref{thmCov}(d) and "
      r"\cite{Le26}) and at most $(1-9\cdot10^{-6})/\lambda$ for $\lambda\le\frac34$?"]),
    ("F6 (l.202, novelty labels)",
     [r"and the finite reduction (Lemma~\ref{lem:finite}) are known in substance"],
     [r"In its proof, weak duality (Lemma~\ref{lem:duality}) and the passage from a certificate to a failure of the "
      r"level-set inequality (Lemma~\ref{lem:lsa}) are known in substance; the finite reduction "
      r"(Lemma~\ref{lem:finite}) and the slicing of certificates (Lemma~\ref{lem:slicing}) use routine methods and are "
      r"new in this form."]),
    ("F7 (l.53, abstract)",
     [r"The conjectured sharp value is not refuted"],
     [r"Whether the one-dimensional value is sharp for $n\ge2$ remains open, but this route to it is closed."]),
    ("F8a (l.394, Lemma 5.6(b); merged with audit 2 F1)",
     [r"depends only on which of the closed cells met by $Q_\theta$ are cells of $V$"],
     [r"depends only on which of the closed cells and which of the open cells met by $Q_\theta$ are cells of $V$.",
      r"The closed cells met by $Q_\theta$ are the $(m+2)^2$ cells with indices $i,j\in\{-1,0,\dots,m\}$ for "
      r"$0\le\theta<1$, and those with $i,j\in\{-1,\dots,m+1\}$ for $\theta=1$;",
      r"the open cells met by $Q_\theta$ have indices $i,j\in\{0,\dots,m-1\}$ for $\theta=0$ and "
      r"$i,j\in\{0,\dots,m\}$ for $0<\theta\le1$.",
      r"In particular, membership in $\mathcal A$ is the same for all $\theta\in(0,1)$; for $\mathcal A=\cQ(V)$ only "
      r"the closed cells matter, and membership is the same for all $\theta\in[0,1)$."]),
    ("F8b (l.399, proof of Lemma 5.6(b))",
     [r"are among them."],
     [r"The closed and the open cells met by $Q_\theta$ are those listed."]),
]

SUGGESTIONS = [
    ("S1 (l.410; merged with audit 2 S4)", [r"about $0.99$"],
     [r"between $0.985$ and $0.995$ on the cells that share an edge with a hole, and between $0.93$ and $0.96$ on the "
      r"cells that share only a vertex with a hole."]),
    ("S2 (l.412; merged with audit 2 S8)", [],
     [r"the values on mirror cells differ on average by $2.4\cdot10^{-3}$ for $w$ and $1.2\cdot10^{-3}$ for $f$, with "
      r"medians below $5\cdot10^{-4}$, and by at most $0.24$ and $0.071$."]),
    ("S3 (l.441)", [r"$t\le1/W=0.75056$."], [r"$t\le1/W=0.75056\ldots$."]),
    ("S4 (l.404)", [], [r"squares that miss $\interior V_*$ have $\Phi=-s^2$, and squares that meet"]),
    ("S5 (renames)", [r"$f=w*\varphi_\eps", r"\kappa=10^{-6}"],
     [r"the function $g=w*\varphi_\eps\in C_c^+$ satisfies", r"Let $\gamma=10^{-6}$",
      r"the function $g=w*\varphi_\eps$ has the required property."]),
    ("S6 (l.305)", [r"and if $C=1$ it violates"],
     [r"and it violates the level-set inequality~(i) with constant $C$ (Lemma~\ref{lem:lsa})"]),
    ("S7 (l.204)", [],
     [r"; the parts of Theorems~\ref{thmCE} and~\ref{thmCov} marked \auditonly{} or \newinpaper{} were not among these "
      r"statements."]),
    ("S8 (l.480)", [r"$56$--$80$"], [r"$10$ & $1$ & $56,64,72,80$ &"]),
]


def md5(path):
    with open(path, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()


def check_text(out, v2, r1):
    ok_all = True
    for title, items in (("required fixes", FIXES), ("optional suggestions", SUGGESTIONS)):
        out.append(f"--- {title}")
        for label, olds, news in items:
            res = []
            for s in olds:
                res.append(("old", s in v2, r1.count(s)))
            for s in news:
                res.append(("new", v2.count(s), r1.count(s)))
            ok = all((r1c == 0) for kind, _, r1c in res if kind == "old") and \
                all((r1c == 1) for kind, _, r1c in res if kind == "new")
            ok_all &= ok
            detail = "; ".join(f"{kind}: in v2 {int(a)}, in r1 {b}" for kind, a, b in res)
            out.append(f"  {'OK ' if ok else 'BAD'} {label}: {detail}")
    return ok_all


def changed_lines(v2, r1):
    a, b = v2.split("\n"), r1.split("\n")
    assert len(a) == len(b), (len(a), len(b))
    return [k + 1 for k in range(len(a)) if a[k] != b[k]]


def cells_met(m, theta, closed):
    """indices i with the closed (or open) unit interval [i,i+1] (or (i,i+1)) meeting [0, m+theta]."""
    a = m + theta
    rng = range(-4, m + 5)
    if closed:
        return {i for i in rng if i <= a and i + 1 >= 0}
    return {i for i in rng if i < a and i + 1 > 0}


def check_lemma_cells(out):
    ok = True
    for m in range(0, 8):
        for theta in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
            cl = cells_met(m, theta, True)
            op = cells_met(m, theta, False)
            want_cl = set(range(-1, m + 1)) if theta < 1 else set(range(-1, m + 2))
            want_op = set(range(0, m)) if theta == 0 else set(range(0, m + 1))
            ok &= (cl == want_cl) and (op == want_op) and (theta == 1 or len(cl) ** 2 == (m + 2) ** 2)
    out.append(f"Lemma 5.6(b) cell lists (m = 0..7, theta in {{0, 1/4, 1/2, 3/4, 1}}, one coordinate; the square is "
               f"the product): {'agree' if ok else 'DISAGREE'}")
    return ok


def cert_statistics(out, certdir):
    holes = [(55, 63), (72, 63)]
    ok = True
    for fname, tag in (("cert_inside_L128_g16_h1.txt", "w"), ("cert_cross_L128_g16_h1.txt", "f")):
        _, M, W = load_certificate(os.path.join(certdir, fname))
        M, W = M.tolist(), W.tolist()
        n = len(W)
        cells = [(i, j) for i in range(n) for j in range(n) if M[i][j] == 1]
        edge, diag = [], []
        for (hx, hy) in holes:
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    if (dx, dy) == (0, 0):
                        continue
                    (edge if dx == 0 or dy == 0 else diag).append(Fraction(W[hx + dx][hy + dy], D))
        # the cells with a vertex on dV_*: the outer ring of cells and the eight neighbours of each hole
        bd = {(i, j) for k in range(n) for (i, j) in ((0, k), (n - 1, k), (k, 0), (k, n - 1))}
        bd |= {(hx + dx, hy + dy) for (hx, hy) in holes for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)}
        nbd = len(bd)
        mxbd = max(W[i][j] for (i, j) in bd)
        dV = [abs(W[i][j] - W[n - 1 - i][j]) for (i, j) in cells]
        mean = Fraction(sum(dV), len(dV) * D)
        med = Fraction(statistics.median(dV)) / D
        mx = Fraction(max(dV), D)
        out.append(f"certificate {tag} ({fname}):")
        out.append(f"  edge neighbours of the holes: {float(min(edge)):.4f} .. {float(max(edge)):.4f}; "
                   f"vertex-only neighbours: {float(min(diag)):.4f} .. {float(max(diag)):.4f}")
        out.append(f"  cells with a vertex on dV_*: {nbd}; max there = {Fraction(mxbd, D)}; <= 1 - 2^-20: {mxbd <= D - 1}")
        out.append(f"  mirror x1 -> 128 - x1 over the {len(cells)} cells of V_*: mean {float(mean):.4e}, "
                   f"median {float(med):.4e}, max {float(mx):.6f}")
        ok &= mxbd <= D - 1 and med < Fraction(5, 10 ** 4)
        if tag == "f":
            ok &= Fraction(985, 1000) <= min(edge) and max(edge) <= Fraction(995, 1000)
            ok &= Fraction(93, 100) <= min(diag) and max(diag) <= Fraction(96, 100)
            ok &= round(float(mean), 4) == 0.0012 and mx <= Fraction(71, 1000)
        else:
            ok &= round(float(mean), 4) == 0.0024 and mx <= Fraction(24, 100)
    return ok


def table2_zeros(out):
    rows = []
    for name in ("twohole_scan_jsonl.txt", "twohole_runs_jsonl.txt"):
        with open(os.path.join(PAPER, "code", name)) as fh:
            for line in fh:
                line = line.strip()
                if line:
                    r = json.loads(line)
                    rows.append((r["g"], r["h"], r["L"], r["excess_cells"]))
    zeros = sorted(r for r in rows if r[3] < 1e-2)
    out.append("Table 2 runs with lattice excess reported as 0 (g, h, L, excess in cells):")
    for r in zeros:
        out.append(f"  {r[0]:>3} {r[1]} {r[2]:>4}  {r[3]:.3e}")
    mx = max(r[3] for r in zeros)
    out.append(f"  largest: {mx:.3e}; below 4e-5: {mx < 4e-5}")
    return mx < 4e-5


def blind_brute_record(out):
    path = os.path.join(RECORD, "code_blind_B", "blind_check_details_out.txt")
    with open(path) as fh:
        rec = json.load(fh)
    windows = [(52, 59, 60, 67), (69, 76, 60, 67)]
    windows += [(-2, 3, -2, 3), (125, 130, -2, 3), (-2, 3, 125, 130), (125, 130, 125, 130),
                (60, 66, -2, 2), (-2, 2, 60, 66), (60, 66, 126, 130), (126, 130, 60, 66)]
    q = 8
    grid = sum(len(range(0, (xb - xa) * q + 1, 3)) * len(range(0, (yb - ya) * q + 1, 3)) * len(range(1, 3 * q + 1, 2))
               for (xa, xb, ya, yb) in windows)
    out.append("Blind reconstruction, exact-rational brute force (stored output of its details script):")
    for mode in ("inside_brute", "cross_brute"):
        r = rec[mode]
        out.append(f"  {mode}: tested {r['tested']} = {grid} grid squares + {r['tested'] - grid} random squares with "
                   f"rational corners; admissible {r['admissible']}; positive {r['positive']}; max {r['max_F']}")
    return rec["cross_brute"]["tested"] - grid == 40000 and rec["cross_brute"]["positive"] == 0


def constants(out):
    t = Fraction(2 ** 19, 698525)
    out.append(f"2^19/698525 = {float(t):.8f} (= 1/W); 2^-20 = {2 ** -20:.4e}; 1/(1-9e-6) - 1 = "
               f"{1 / (1 - 9e-6) - 1:.6e}; 1/W > 3/4: {t > Fraction(3, 4)}")
    return t > Fraction(3, 4)


def main():
    v2_path, certdir, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    out = []
    ok = True
    for name, want in EXPECTED.items():
        got = md5(os.path.join(PAPER, name))
        out.append(f"md5 {name}: {got} (expected {want}): {'match' if got == want else 'MISMATCH'}")
        ok &= got == want
    with open(v2_path) as fh:
        v2 = fh.read()
    with open(os.path.join(PAPER, "main.tex")) as fh:
        r1 = fh.read()
    out.append(f"version 2 source md5: {hashlib.md5(v2.encode()).hexdigest()}")
    out.append(f"changed lines (version 2 -> revision 1): {changed_lines(v2, r1)}")
    ok &= check_text(out, v2, r1)
    ok &= check_lemma_cells(out)
    ok &= cert_statistics(out, certdir)
    ok &= table2_zeros(out)
    ok &= blind_brute_record(out)
    ok &= constants(out)
    out.append(f"ALL CHECKS: {'PASS' if ok else 'FAIL'}")
    with open(out_path, "w") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
