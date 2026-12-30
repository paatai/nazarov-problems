Curated by Paata Ivanisvili

# N054, paper cauchy-combs, version 1: audit of the paper, auditor 1
**Verdict: ACCEPT WITH FIXES.** No fatal issue, no major issue; 5 minor issues (m1-m5) and 11 cosmetic ones (c1-c11). Every theorem, proposition, corollary and lemma is true as printed, up to the words "up to a common factor" in Proposition 12.1 (c8). The minor issues are sentences outside of the proofs (abstract, examples, literature) and one missing convention (m3).
main.tex read: md5 65763f46494e2c04dd938d8aff08fa38, main.pdf md5 696d9acfd2e02d07a773665b003aab6b (commit e59b43d0e). Started 06:17 AM PT, finished 06:40 AM PT, December 30, 2026. The complete text was read line by line. The report of the other auditor was not read. (Editorial correction at 06:47 AM, after the second report was final: the numbers of the subsections of Section 1 in Part B and one in Part C; nothing else.)

## A. All statements
| statement | verdict |
|---|---|
| Theorem 1.4 (lines, comb), Theorem 1.5 (existence; every embedding gives a solution), Theorem 1.6 (a), (b), (c), Theorem 1.7 (criterion) | VALID |
| Proposition 1.8, Corollary 1.9, Corollary 1.10, Proposition 1.11, Lemma 1.12 | VALID (Lemma 1.12: c1 in the proof) |
| Lemma 2.1; Lemmas 3.1-3.4, Propositions 3.5-3.8, Lemma 3.9, Proposition 3.10 | VALID (c2, c3 in proofs) |
| Lemmas 4.1-4.3, Proposition 4.4; Lemma 5.1 | VALID (c4 in a proof) |
| Lemmas 6.1-6.4; Lemmas 7.1-7.3 | VALID (c5, c6 in proofs) |
| Lemmas 8.1-8.4 | VALID (m3: a convention that the proof of Lemma 8.3 needs) |
| Lemmas 9.1-9.3, Proposition 9.4, Lemma 9.5, Proposition 9.6 | VALID (c7 in a proof) |
| Lemmas 10.1-10.5 | VALID |
| Proposition 12.1 | VALID WITH FIX (c8) |
| Proposition 12.2 | VALID |
| Theorem 1 (a)-(e) of the sheet = Theorems 1.4, 1.5, 1.6, 1.7 and Proposition 1.8 | same hypotheses and conclusions |

**The eight points to attack of STATUS.md.** 1 (Lemma 5.1), 2 (Lemma 3.9 and Proposition 4.4(v)), 3 (Proposition 3.10), 4 (Lemmas 6.2, 6.3 with (T0), 6.4), 5 (Lemmas 7.1(b), 7.3(c)), 6 (Lemma 8.1 with (R), Lemma 8.3, end condition in 8.4), 7 (Proposition 9.4, Step 3), 8 (10.3, Step 2; Section 11, (E2) and (E4)): each argument was derived again and is complete. The details are in the tables of Part D.

## B. Issues with the replacing text
All replacements are also in the program `fixes.py` at the end of Part B (every old text occurs exactly once). I applied all of them to a copy: 40 pages, no undefined reference, no overfull box, no number changed.

**Minor**

m1. Section 1.7, Example (7), line 233. The sentence says that every measurable pairing without crossings is realized. Theorem 1.5 gives this only for pairings that preserve length; for the others it is the open welding problem of Section 1.9.
   old: `every measurable way to pair the points of a circle without crossings is realized almost everywhere by the outside of a compact connected set.`
   new: `every measurable way to pair the points of a circle that preserves length and has no crossings is realized almost everywhere by the outside of a compact connected set.`

m2. Abstract, line 47. (i) "We characterize the combs that occur": with atoms this is not done, since a balanced embedding is needed; Section 1.8 says so itself ("we do not know a condition on the comb alone"). (ii) "the known condition": in the literature the condition is known for rectifiable comb-like domains only; \cite[p. 306]{MPV} says "For non-rectifiable domains we have no criteria". The general case is \cite{N054} of this project.
   old: `We characterize the combs that occur by rules for sets that do not cross and by one condition at almost every line that does not end at an atom. For measures on a line this is the known condition for the comb-like domains of Melnikov, Poltoratski and Volberg.`
   new: `The combs satisfy rules for sets that do not cross and one condition at almost every line that does not end at an atom, and every such comb without atoms occurs. For measures on a line the combs are the comb-like domains of Melnikov, Poltoratski and Volberg, and the condition extends the one that they found for rectifiable domains.`

m3. Section 8.2, line 936. The numbering of the points has to start at a fixed place of the circle. Otherwise the interval of q_k is not near q_k, and sup|theta_N(v)-v|->0 in the proof of Lemma 8.3 is false (rotate the numbering).
   old: `consists of $2N$ points $q_1,\dots,q_{2N}$ of $\Sm$ in the positive order, an involution`
   new: `consists of $2N$ points $0\le q_1<\dots<q_{2N}<2\pi m$ of $\Sm=\R/2\pi m\Z$, an involution`

m4. Section 1.7, Example (10), line 239. The symmetry alone does not give lines. The statement is true, by the conformal map of the half-plane (ends exist: U is not -infinity on an interval and U(x+iy)>=U(x); only countably many v belong to gaps of the support).
   old: `They have lines, by the symmetry $z\mapsto\overline z$; here $A=\Sm$, and the conditions (iii) and (iv) are empty.`
   new: `They have lines: a primitive $U+iV$ of $F$ maps the upper half-plane conformally onto a domain $\{u+iv:0<v<\pi m,\ u>h(v)\}$, the inverse map together with its reflection $z\mapsto\overline z$ is a system of lines (compare Section~\ref{s:line}), and $h=-\infty$ almost everywhere, because almost every line ends on the support. So $A=\Sm$, and the conditions (iii) and (iv) are empty.`

m5. Section 1.9, "Weldings and laminations", line 305. "can be any full continuum" is false: a closed disc is not the complement of the image for a comb as in Example (7), since the pairing would be the identity. What [Glue, Theorem 1.3] gives is that the complement can contain an arbitrary full continuum, of harmonic measure 0.
   old: `and the complement of the image can be any full continuum.`
   new: `and the complement of the image can contain an arbitrary full continuum \cite[Theorem~1.3]{Glue}.`

**Cosmetic**

c1. Proof of Lemma 1.12, line 341: n already points to the side in question, so the sign is + on both sides.
   old: `converges in $L^1(B(0,K))$ to $\pm\pi g(x)n$ on the two sides of $\R l$,`
   new: `converges in $L^1(B(0,K))$ to $\pi g(x)n$ on the two sides of $\R l$,`

c2. Lemma 3.4, (3.3), line 423: the letter A is the set {H=-infinity} of the comb.
   old: `\iint_{A}\varphi(Z)|Z_u|^2du\,dv=\int_{Z(A)}\varphi\,dA\qquad\text{for measurable $A\subset\Omega^*$ and Borel functions $\varphi\ge0$.}`
   new: `\iint_{E}\varphi(Z)|Z_u|^2du\,dv=\int_{Z(E)}\varphi\,dA\qquad\text{for measurable $E\subset\Omega^*$ and Borel functions $\varphi\ge0$.}`

c3. Proof of Lemma 3.9, line 510: in Step 1 the common point can be the end e(v) if H(v)=u; this is excluded for almost every u.
   old: `We consider levels $u$ for which $\{U=u\}$ has area $0$, Proposition`
   new: `We consider levels $u$ for which $\{U=u\}$ has area $0$, $\{H=u\}$ has length $0$, Proposition`

c4. Proposition 4.4(iii), line 621: uniqueness alone does not give measurability; the measurable graph does.
   old: `By (i) and (ii) $a(v)$ is unique; so the map $a$ is measurable.`
   new: `By (i) and (ii) $a(v)$ is unique. So the graph of $a$ is a measurable set, and $a$ is measurable.`

c5. Lemma 6.3, (T0), line 789: (6.6) counts also the lines that end at atoms; they have to be excluded for V'.
   old: `By \eqref{eq:most}, (c) and Fatou's lemma there is a set of positive measure of $v\in V'$ for which`
   new: `Since $V'\cap A=\varnothing$, by \eqref{eq:atomsets} the part of $V'$ in the sets $\{e_n=x_j\}$, $j\le j_k$, has a measure that tends to $0$. So by \eqref{eq:most}, (c) and Fatou's lemma there is a set of positive measure of $v\in V'$ for which`

c6. Section 7.1, line 824: F is the conjugate of the gradient, so "F.n" is not the component of the gradient in the notation a.b=Re(a conj b).
   old: `are at most the integral of $|F\cdot\mathbf n|$, where $F\cdot\mathbf n$ is the component of $\nabla U$ in the direction normal to the segments.`
   new: `are at most the integral of $|\nabla U\cdot\mathbf n|$, where $\mathbf n$ is the unit normal of the segments.`

c7. Section 9.2, line 1058: (a) of Lemma 9.2 is (T); the classes coincide by (C2).
   old: `By (a) the classes of $v_0$ and $v_0'$ of the level $H_0+1$ are the same class $C^*$; by (C2) $\tau$ maps it to itself.`
   new: `By (C2) the classes of $v_0$ and $v_0'$ of the level $H_0+1$ are the same class $C^*$, and $\tau$ maps it to itself.`

c8. Proposition 12.1, line 1388: another zero of l on A_j multiplies beta_j by a number of modulus 1, separately for every j.
   old: `in Proposition~\ref{prop:balance} are determined by the comb up to a common factor.`
   new: `in Proposition~\ref{prop:balance} are determined by the comb and by the zeros of the functions $l$ on the atoms up to a common factor.`

c9. Proposition 1.8(c), line 189: overfull box of 8.5 pt.
   old: `For an atom $x_j$ the integral of $|w-x_j|^{-1}d\nu(w)$ over $\C\setminus\{x_j\}$ is finite`
   new: `Let $x_j$ be an atom. The integral of $|w-x_j|^{-1}d\nu(w)$ over $\C\setminus\{x_j\}$ is finite`

c10. Bibliography: the companion papers have new versions; the quoted numbers are the same in them (checked).
   old: `\emph{Positive measures on finite unions of arcs with vanishing Cauchy transform}, companion preprint, version~2, 2026.`
   new: `\emph{Positive measures on finite unions of arcs with vanishing Cauchy transform}, companion preprint, version~2.1, 2026.`

   old: `gluing data, hidden continua and typical solutions}, companion preprint, 2026.`
   new: `gluing data, hidden continua and typical solutions}, companion preprint, version~1.1, 2026.`

c11. Section 1.9, line 303: the reader belongs to this project (catalog/recheck/panel_N054_C2.md), "anonymous reader" suggests a person from outside.
   old: `The folded comb was suggested by an anonymous reader of an earlier version of \cite{N054}.`
   new: `The folded comb was suggested in a review of an earlier version of \cite{N054} within the same project.`

**Optional.** (o1) After Theorem 1.7: "(iii) says that the lines that end at almost every point without mass come in pairs" is closer to (iii) than "two lines end"; that there are exactly two follows from all four conditions. No other wishes.

## C. Formal points and sources
* Three runs of pdflatex: 40 pages, no undefined reference, no citation without entry and no entry without citation; one overfull box (c9). pdfauthor and author line are "Curated by Paata Ivanisvili"; the acknowledgment is the agreed sentence; no e-mail address, no other company or product name.
* The sheet says "version 1, 40 pp.; draft, paper audit pending" (line 652). STATUS.md of the paper calls pv-cauchy-gluing a draft; it is final now.
* **Opened at the source:** [MPV] (quotation of p. 306, definition of comb-like domains, Theorem 5.1 and its remarks), [JN] (quotation, p. 4 of the arXiv version), [EY] (Theorem 5), [LR] (first pages), [To] (author's version; Theorem 1.3 is a statement on the restriction to the set of the points with the o-condition, exactly what Section 9.4 uses), and the project papers [Arc], [Glue] (Theorems 1.3, 1.5), [L], [S] (Theorem 2), [Z] (Theorem 1), [N054] ((C)(b) covers every upper semicontinuous function, also with the value -infinity on intervals, as needed in Section 11).
* **Not opened (quoted facts known to me and used correctly):** [AB], [BC], [Fal], [Fe], [Fu], [GR], [Hae], [He], [Ho], [JS], [MM], [NSV], [Ran], [Smi], [Sta].
* A short search found no earlier statement of the four theorems.
* Numerical tests (`tests.py`): the word lemma behind Lemma 6.2 for 2, 3, 4 letters; (C5) for the lines of 12 random sums of 4 to 7 point masses (5.9 million quadruples, no violation); (12.1) for a sum of four point masses; the masses in Example (4).

### Program fixes.py
```python
# Curated by Paata Ivanisvili
# The fixes of the first paper audit of cauchy-combs, version 1 (md5 of main.tex 65763f46494e2c04dd938d8aff08fa38).
# Usage: python3 fixes.py old_main.tex new_main.tex ; every old text must occur exactly once.
import sys
FIX = [
("m1", r"every measurable way to pair the points of a circle without crossings is realized almost everywhere by the outside of a compact connected set.",
 r"every measurable way to pair the points of a circle that preserves length and has no crossings is realized almost everywhere by the outside of a compact connected set."),
("m2", r"We characterize the combs that occur by rules for sets that do not cross and by one condition at almost every line that does not end at an atom. For measures on a line this is the known condition for the comb-like domains of Melnikov, Poltoratski and Volberg.",
 r"The combs satisfy rules for sets that do not cross and one condition at almost every line that does not end at an atom, and every such comb without atoms occurs. For measures on a line the combs are the comb-like domains of Melnikov, Poltoratski and Volberg, and the condition extends the one that they found for rectifiable domains."),
("m3", r"consists of $2N$ points $q_1,\dots,q_{2N}$ of $\Sm$ in the positive order, an involution",
 r"consists of $2N$ points $0\le q_1<\dots<q_{2N}<2\pi m$ of $\Sm=\R/2\pi m\Z$, an involution"),
("m4", r"They have lines, by the symmetry $z\mapsto\overline z$; here $A=\Sm$, and the conditions (iii) and (iv) are empty.",
 r"They have lines: a primitive $U+iV$ of $F$ maps the upper half-plane conformally onto a domain $\{u+iv:0<v<\pi m,\ u>h(v)\}$, the inverse map together with its reflection $z\mapsto\overline z$ is a system of lines (compare Section~\ref{s:line}), and $h=-\infty$ almost everywhere, because almost every line ends on the support. So $A=\Sm$, and the conditions (iii) and (iv) are empty."),
("m5", r"and the complement of the image can be any full continuum.",
 r"and the complement of the image can contain an arbitrary full continuum \cite[Theorem~1.3]{Glue}."),
("c1", r"converges in $L^1(B(0,K))$ to $\pm\pi g(x)n$ on the two sides of $\R l$,",
 r"converges in $L^1(B(0,K))$ to $\pi g(x)n$ on the two sides of $\R l$,"),
("c2", r"\iint_{A}\varphi(Z)|Z_u|^2du\,dv=\int_{Z(A)}\varphi\,dA\qquad\text{for measurable $A\subset\Omega^*$ and Borel functions $\varphi\ge0$.}",
 r"\iint_{E}\varphi(Z)|Z_u|^2du\,dv=\int_{Z(E)}\varphi\,dA\qquad\text{for measurable $E\subset\Omega^*$ and Borel functions $\varphi\ge0$.}"),
("c3", r"We consider levels $u$ for which $\{U=u\}$ has area $0$, Proposition",
 r"We consider levels $u$ for which $\{U=u\}$ has area $0$, $\{H=u\}$ has length $0$, Proposition"),
("c4", r"By (i) and (ii) $a(v)$ is unique; so the map $a$ is measurable.",
 r"By (i) and (ii) $a(v)$ is unique. So the graph of $a$ is a measurable set, and $a$ is measurable."),
("c5", r"By \eqref{eq:most}, (c) and Fatou's lemma there is a set of positive measure of $v\in V'$ for which",
 r"Since $V'\cap A=\varnothing$, by \eqref{eq:atomsets} the part of $V'$ in the sets $\{e_n=x_j\}$, $j\le j_k$, has a measure that tends to $0$. So by \eqref{eq:most}, (c) and Fatou's lemma there is a set of positive measure of $v\in V'$ for which"),
("c6", r"are at most the integral of $|F\cdot\mathbf n|$, where $F\cdot\mathbf n$ is the component of $\nabla U$ in the direction normal to the segments.",
 r"are at most the integral of $|\nabla U\cdot\mathbf n|$, where $\mathbf n$ is the unit normal of the segments."),
("c7", r"By (a) the classes of $v_0$ and $v_0'$ of the level $H_0+1$ are the same class $C^*$; by (C2) $\tau$ maps it to itself.",
 r"By (C2) the classes of $v_0$ and $v_0'$ of the level $H_0+1$ are the same class $C^*$, and $\tau$ maps it to itself."),
("c8", r"in Proposition~\ref{prop:balance} are determined by the comb up to a common factor.",
 r"in Proposition~\ref{prop:balance} are determined by the comb and by the zeros of the functions $l$ on the atoms up to a common factor."),
("c9", r"For an atom $x_j$ the integral of $|w-x_j|^{-1}d\nu(w)$ over $\C\setminus\{x_j\}$ is finite",
 r"Let $x_j$ be an atom. The integral of $|w-x_j|^{-1}d\nu(w)$ over $\C\setminus\{x_j\}$ is finite"),
("c10a", r"\emph{Positive measures on finite unions of arcs with vanishing Cauchy transform}, companion preprint, version~2, 2026.",
 r"\emph{Positive measures on finite unions of arcs with vanishing Cauchy transform}, companion preprint, version~2.1, 2026."),
("c10b", r"gluing data, hidden continua and typical solutions}, companion preprint, 2026.",
 r"gluing data, hidden continua and typical solutions}, companion preprint, version~1.1, 2026."),
("c11", r"The folded comb was suggested by an anonymous reader of an earlier version of \cite{N054}.",
 r"The folded comb was suggested in a review of an earlier version of \cite{N054} within the same project."),
]
if __name__ == "__main__":
    s = open(sys.argv[1]).read()
    for name, old, new in FIX:
        n = s.count(old); print(name, "found", n); assert n == 1, name
        s = s.replace(old, new)
    open(sys.argv[2], "w").write(s)
```

### Program tests.py
```python
# Curated by Paata Ivanisvili
# Short tests for the paper cauchy-combs: (a) cyclic words without equal neighbours and without the pattern abab have at most 2K-2 letters;
# (b) (C5) and the ultrametric inequality for random sums of point masses (lines from infinity, J from the saddle points);
# (c) c_j = -m_j beta/alpha^2 for an isolated atom; (d) Example (4): residue a/b, positive densities, one level.
import numpy as np, itertools, random
random.seed(1); rng = np.random.default_rng(1)
def ok(w):
    n = len(w)
    if any(w[i] == w[(i + 1) % n] for i in range(n)): return False
    return not any(w[i] == w[k] and w[j] == w[l] and w[i] != w[j] for i, j, k, l in itertools.combinations(range(n), 4))
for K in (2, 3, 4):
    m = 0
    for n in range(2, 2 * K + 1):
        if any(len(set(w)) == K and ok(w) for w in itertools.product(range(K), repeat=n) if w[0] == 0): m = n
    print("(a) K=%d: longest word %d, 2K-2=%d" % (K, m, 2 * K - 2))
bad = tot = 0
for trial in range(12):
    N = random.randint(4, 7); x = rng.normal(size=N) + 1j * rng.normal(size=N); p = rng.random(N) + .2; m = p.sum()
    F = lambda z: (p / (z[..., None] - x)).sum(-1); U = lambda z: (p * np.log(abs(z[..., None] - x))).sum(-1)
    def down(z):                                               # steepest descent dz/du = 1/F, downwards; returns the index of the end
        z = np.array(z, complex)
        for _ in range(4000):
            d = abs(z[:, None] - x).min(1); act = d > 1e-3
            if not act.any(): break
            f = F(z[act]); k1 = np.conj(f) / abs(f); zz = z[act] - .5 * .05 * d[act] * k1; f = F(zz); z[act] -= .05 * d[act] * np.conj(f) / abs(f)
        return abs(z[:, None] - x).argmin(1)
    v = np.sort(rng.random(60)) * 2 * np.pi; c = (p * x).sum() / m; e = down(c + 60 * np.exp(1j * v))
    zc = np.roots(sum(p[k] * np.poly(np.delete(x, k)) for k in range(N))); ends = []
    for z in zc:
        f2 = -(p / (z - x) ** 2).sum(); dirs = np.exp(1j * (np.pi - np.angle(f2)) / 2); ends.append(down([z + 1e-3 * dirs, z - 1e-3 * dirs]))
    J = np.full((N, N), np.inf); np.fill_diagonal(J, -np.inf); comp = list(range(N))
    for i in np.argsort(U(zc)):
        a, b = comp[ends[i][0]], comp[ends[i][1]]
        for s in range(N):
            for t in range(N):
                if {comp[s], comp[t]} == {a, b} and a != b: J[s, t] = U(zc[i:i + 1])[0]
        comp = [a if q == b else q for q in comp]
    for i1, i2, i3, i4 in itertools.combinations(range(60), 4):
        v1, w1, v2, w2 = e[i1], e[i2], e[i3], e[i4]; tot += 1; bad += J[v1, w1] > max(J[v1, v2], J[w1, w2]) + 1e-9
print("(b) quadruples:", tot, "violations of (C5):", bad)
x = np.array([0, 1.3 + .4j, -.7 + 1.1j, .2 - 1.5j]); p = np.array([1., .7, .4, .9]); ck = (p[1:] / (0 - x[1:])).sum()
G = lambda z: np.exp((p[1:] * (np.log(z[..., None] - x[1:]) - np.log(-x[1:] + 0j))).sum(-1) / p[0]) * z          # q = G(z), up to a factor
h = 1e-3; t = h * np.exp(2j * np.pi * np.arange(16) / 16); g1 = (G(t) / t).mean(); g2 = (G(t) / t ** 2).mean(); alpha = 1 / g1; beta = -g2 / g1 ** 3
print("(c) c_j =", np.round(ck, 6), " -m beta/alpha^2 =", np.round(-p[0] * beta / alpha ** 2, 6))
a, b = .6, 1.7; s = np.linspace(a, b, 200001)[1:-1]; dens = np.sqrt((s ** 2 - a ** 2) / (b ** 2 - s ** 2)) / s / np.pi
print("(d) total mass a/b + 2*int density =", round(a / b + 2 * np.sum(dens) * (s[1] - s[0]), 3))
```

## D. What was derived again, section by section
### D1. Section 1 (introduction, definitions, statements), read completely
**Theorem 1 of the sheet against the paper.** Sheet (a)=Theorem 1.4, (b)=Theorem 1.5, (c)=Theorem 1.6, (d)=Theorem 1.7, (e)=Proposition 1.8: same hypotheses, same conclusions. Only the names differ: (T*) of the sheet is (T); (E1)-(E4) of the sheet are (E2)-(E5) here, and (E1) here is the first half-sentence of the definition there. No difference in content.
| item | what I checked | result |
|---|---|---|
| 1.2-1.5 definitions | U<=m log(1+|z|), grad U=conj F, J_U(x,x)=U(x), equivalence relation from (C2), Z_u=1/F(Z), Z_v=iZ_u in (E2), factor 2 pi in (1.1) | correct |
| Examples (1)-(6), (9), (10) | (4): residue a/b, positive density on both segments, |A|=2 pi a/b, U increasing on (0,a), so one finite level; (9): (C1)-(C6) hold, (T) fails for eps<k | correct; the reason given in (10) is not enough, issue m4 |
| Example (7) | (E2) with C=S makes Z holomorphic, (E3) injective, (E5) Z->infinity | correct, wording issue m1 |
| (Q1)-(Q3) | (Q2): differences along the curve converge uniformly, one good point exists because a curve has positive capacity; (Q3): w -> kernel is continuous into W^{1,p}_loc and tends to 0 at infinity | correct |
| Lemma 1.12 | scaling, tail C|y|/L, limit of the local part, Jensen's formula, both means 2g(x) | correct, issue c1 |

### D2. Sections 2 and 3, read completely
| statement | what I derived again | result |
|---|---|---|
| Lemma 2.1 | Frostman p>=log(d/4); the three ranges of |w| (r>=16 makes (1/2)log r-log 4>=0; m-omega(r^{1/2})>=c needs r>=R^2); (b): |w|-R-2>=|w|/2 for |w|>2R+8; K_1=m log(8(2R+8)) | correct |
| **Lemma 3.1** (new) | "for all u>J(v,w)" with one null set; A_i=C^i in both directions by Fubini; exceptional levels by monotone limits; density points through a countable dense set | correct |
| Lemma 3.2 | L^2-bound from (E3), end point included; (c): int rho^2=2 pi, double logarithm | correct |
| Lemma 3.3 | sum over C is 0, closed curve; (3.2) with the factor 2 | correct |
| Lemma 3.4 | approximate derivative iZ_u, Jacobian |Z_u|^2, multiplicity <=1 a.e. by (E3) | correct, issue c2 |
| Proposition 3.5 | sign and factor in dbar G_L=pi nu_L; growth O(R(log R)^{1/2}); U=-infinity on a curve excluded | correct |
| Propositions 3.6, 3.7 | Z_u=0 on a whole class gives a constant level curve, excluded by Lemma 3.2(c); k(v) constant because J<infinity | correct |
| Proposition 3.8 | dbar g_i=pi(nu_i-omega_i), curl 0; psi_i psi_k=0; sum=Y by Poincare; theta_i in {0,1}; both directions for J; atoms | correct |
| **Lemma 3.9** (new) | Step 1 (positive length on c), Step 2 (U constant on a further bounded component contradicts |{U=u}|=0), Step 3 (n_1,n_2) | correct, issue c3 |
| **Proposition 3.10** | crossing: s>=u, D_1 and D_2 disjoint, lines of w do not enter D_1; common level u_0 in [s,t], one of four cases for infinitely many t->s, continuity also at the end s=H(v); (C4), (C5) by a fixed point p and (3.6); (C3): for all but countably many s one has H(w)=s; triangles for tau tau=id | correct |

### D3. Sections 4 and 5, read completely
| statement | what I derived again | result |
|---|---|---|
| Lemma 4.1 | monotone T by (C3), |T(E)|=int|T'|, injective because tau tau=id | correct |
| Lemma 4.2 | factor 1/2 in d_L: each separating pair has exactly one point in the arc; derivative rule under tau; (b): both cases for tau(v), density points of A_j | correct |
| Lemma 4.3 | k.(i grad phi)=chi F-bar.grad phi; two cancellations; L^2 away from x_i; derivatives Re(i)=0 along lines and chi along level curves; (b) for any other system of lines | correct |
| Proposition 4.4 (i)-(iv) | (ii): component (u_1,u_2) of an open dense set, Jordan curve, no line enters; (iii): two disjoint closed sets; (iv): measure of {H<u} | correct, issue c4 |
| **Proposition 4.4 (v)** (new use of Lemma 3.9) | all hypotheses of 3.1 hold for (H^,J^,Z^), k_0=0; the same component D for C and a^{-1}(C); c'=i/F(c) for both, so same direction and d lambda=|F|ds (lambda is absolutely continuous in arc length because c' != 0 a.e.) | correct |
| **Lemma 5.1** (new) | nested classes C_n in C_n(t_k); H_n(v)<u for large n; weak convergence of means over subsets of {H<u}; P has positive length; first error term 2s|S| pi R^2 in the square, second one ->0; Cauchy sequence for every s; (E1); (E2): k_n->k boundedly a.e. and q_n->q weakly, psi_n X_n != 0 forces v_2 in C_n; (E3) by weak lower semicontinuity; the weak limit for another class C (difference lives on C minus C_n) | correct |

### D4. Section 6, read completely
| statement | what I derived again | result |
|---|---|---|
| 6.1 lines, flux, classes, crossing | normalization arg Z_n-v/m->0 fixes v; class = lines that end in D, boundary velocity i d_uZ_n, so (E2); (T0) for J_n holds because {e_n=x_{n,k}} has length 2 pi p_{n,k} | correct |
| 6.2 boxes | 2 pi nu(B)=4a rho; 3 delta from (Q3); nodes: (3/4-1/4) eps^2 and (3/4+1/4) eps^2; R_i in b; diameter <= 17^{1/2} eps^2 rho | correct |
| Lemma 6.1 | downward crossings out of R_i: delta'+delta'+2 delta'=4 delta'; entries >= a Delta-2 delta'; P >= a Delta-10 delta'; L <= 11 delta' | correct |
| (6.6) | 20N delta' <= eps a/5; sets disjoint because no x_j, j<=j_k, lies in a box | correct |
| **Lemma 6.2** (atoms) | opposite edge of the same rectangle: such v would be in L^n_mu; x_j common end only for the same label; cyclic word of length <=2K-2 | correct |
| 6.4, (a)-(d) | (a): a_b rho_b<=eps_k; (b): flux through the boundary <=3a_b eps_k^2 rho_b; (c): (6.7) and (iii); (d): Lemma 2.1(b), uniform in n | correct |
| **Lemma 6.3** | L^1 distance for one t; pairs with |h_b-t|<=eps_k give |H-t|<=2 eps_k; relation ~ finite for fixed k; J>=H; **(T0)**: P^n_b in the class of level t', length >= a_b rho_b>=c for infinitely many n; atoms by (d) | correct, issue c5 |
| 6.5, **Lemma 6.4** | choice of v_n, 2 pi omega-bar(R_1)<|C|/2; one n(k) per k and Borel-Cantelli serve all levels; Fatou for a weighted sum, also for tuples; equicontinuity; k_0=0 | correct |

### D5. Section 7, read completely
| statement | what I derived again | result |
|---|---|---|
| 7.1, (7.2) | int int 1_ring |Z_u| = int |F| dA by (L3); normal component for parallel segments | correct, issue c6 |
| Lemma 7.1(a) | sum over C/rho discs of theta' rho^2/(K rho); area of {u<=theta} -> 0 for slowly decreasing theta | correct |
| **Lemma 7.1(b)** | every complementary arc G_i has an end in G; crossing of the ring d_i<t<2d_i; int |F| <= C d_i^2 uniformly on G | correct |
| Lemma 7.2 | orientation: upper side with decreasing f, then lower side; also if an end of Gamma' carries the point x_i (one prime end) the cyclic order is right; Y_i disjoint after shortening | correct |
| Lemma 7.3(a), (b) | (2a+3 eps) rho + 10 eps a rho; upper sides in B' and B agree | correct |
| **Lemma 7.3(c)** | k_x(S_B^+)=theta^+/(2a)<=1/2; k_x(V_j)->0; two different atoms of mass ->1/2 | correct |
| 7.4, 7.5, Theorem 1.4 | tau preserves length; Proposition 3.10 applies; h >= integral of theta^+ between the ends; U<=U(x)+o(r) on the arc | correct |

### D6. Section 8, read completely
| statement | what I derived again | result |
|---|---|---|
| **Lemma 8.1, remark (R)** | an open condition true at density points is true on a set of positive measure; tau_j(v) is a density point for a.e. v; J(v,.)=J_j on A_j; all cases of (C3) (v or w in A, i != j, i=j), (C4) with (w_1,w_2) fixed | correct |
| 8.2 | extension of the finite data: all coincidences of pairs in (C4), (C5) follow from J>=H, the ultrametric inequality or (C3) | correct, issue m3 |
| Lemma 8.2 | blocks do not cross (all combinations class/pair); a gapless block exists; local coordinate (w-w_i)^{2/j} (angle j pi); (E1)-(E5) | correct |
| **Lemma 8.3** | pi m/N times the count over 2N points; circle-valued maps (Lusin); pairs: mean 1-1/N, variance O(1/N), N=k^2; arctan max(H,-N) | correct |
| Lemma 8.4 | diameter 1 and 0 in D_N give D_N in the closed unit disc; -m log 2 and m log 16 | correct |
| **8.4, (E4) outside of the atoms** | weak limit of 1_{C_N}e_N: bad v have measure ->0 and q_N is bounded in L^2; 1_V(tau_N)->0 off V, so weak convergence on V is enough | correct |
| 8.4, atoms | J_N(v,w)->-infinity a.e. on A_j x A_j; both points in B(e_N(v),2r) | correct |

### D7. Section 9, read completely
| statement | what I derived again | result |
|---|---|---|
| Lemma 9.1 | multiplicity 0/1; o(t^2), O(t^2); C t^{-2} o(t) O(t)->0; injective by open mapping | correct |
| Lemma 9.2(b) | 4cr^2+4cr^2+4cr^2=12cr^2; 12cr^2/2r=6cr; 6cr+3cr<r for c<1/9; geometric sum 6cr; 8cr | correct |
| Lemma 9.3 | (9.6) also for x<0 (both derivatives change sign); norm bound; (9.7), length x+c_j, 8 pi(x+c_j); traces | correct, issue c7 |
| **Proposition 9.4** | Hersch; T_{r,t}(A_j)=B_j; **Step 3**: every open disc of the sphere that meets {|W|<1} and is no disc of radius <=1/8 contains a disc of radius 1/8 in {|W|<2} (also the exterior of a closed disc: it contains a half-plane through the point); 15/16*4a_r; 2a-1/16>=15a/8 for a>=1/2; other r by T_{r,t}; Step 4 | correct |
| Lemma 9.5, Proposition 9.6 | (9.10); area pi((R+a)^2-R^2)+o(1); mean value 3+3f(3r)/(4 pi), 3/(4 pi)<=1/4; f<=4+sup | correct |
| Theorem 1.5(b) | Delta V^r=2 pi nu^r, Delta|Re w|=2 length; 2 d_w h^r(0)=b_r C/r; all rho. Tolsa's Theorem 1.3 (opened at the source) is a statement on the restriction of nu to the set of the points with (9.12), so nothing is needed at the atoms | correct |
| Theorem 1.7 | (T0) from (i) and (T); Proposition 3.10; Theorem 1.5(b) | correct |

### D8. Sections 10.1 and 10.2, read completely
| statement | what I derived again | result |
|---|---|---|
| Theorem 1.6(a) | injective by Theorem 1.4(a), surjective, aZ+b | correct |
| Proposition 1.8 | (a) both directions; (b) t>=(m/3)log r and D_t in B(0,2e^{4t/m}), J>=(m/4)log(|e(w)|/2); (c) (10.2), (10.3): log(4/rho)+log 2, 2 rho I_0(...) bounded, log(1/|w|)<=1/|w| | correct |
| **Corollary 1.9** (new) | Z=alpha q+beta+O(1/q); the additive constants of u and v fix |alpha| and arg alpha, so exactly one pair; (1.2) implies (E5) | correct |
| Lemma 10.1 | nu_i(X_i)=0; three disjoint parts; Lusin; (b) by one class of level u_0 | correct |
| Lemma 10.2 | psi_u+i psi_v=2 phi_zbar conj(d_uZ_1); factor 1/2; i(-i)=1 cancels the terms with Y_u; chi_n(H) and chi_n' give the parts off A and on A | correct |
| Theorem 1.6(c) | meromorphic, bounded, injective | correct |

### D9. Section 10.3 and Section 11, read completely
| statement | what I derived again | result |
|---|---|---|
| tangents, sector property | component of Gamma in the closed disc reaches its boundary (bumping), so length >= r; a point outside of the sector would bring length c theta |x-y| outside of a smaller sector | correct |
| Lemma 10.3 | int ds/(zeta-st)=t-bar(-+ pi i+O(|zeta|/L)); part singular to length has density 0 | correct |
| Lemma 10.4 | domain between q and q+rho/4 lies in O; E' on its boundary; Stolz angles go into cones of H^+(x); Privalov | correct |
| Lemma 10.5 | projection of the points with t(x) parallel to omega: factor sin theta | correct |
| Theorem 1.6(b), Step 1 | F^+=0 and d>0 impossible; d=0 gives F^-=F^+=0; crossing from component to component | correct |
| **Step 2** | f^+-=y-+a_1/q; second identity 2ya_1-+a_1^2/q=a_2 for both signs, so a_1=0 | correct |
| Steps 3, 4 | |f'|^2 integrable = area of the image; absolutely continuous on a.e. line; balance scales with 1/a | correct |
| **Section 11** | (L4) under v->-v, z->z-bar; s/2; (11.1) in both cases; h upper semicontinuous, h=H a.e., J=max h; (T) <-> (1.3) (a jump at w_n fills a set of length >=|w_n-v|); (E2): limits at alpha, beta real; **(E4) at atoms**: diameter ->0 by Lemma 2.1(b), x_j real | correct |

### D10. Section 12, read completely
| statement | what I derived again | result |
|---|---|---|
| Proposition 1.11 | Z=g(q), F(g)g'=m_j/q; c_j=-m_j beta/alpha^2 from 1-2(beta/alpha)q and 1-(beta/alpha)q; inner radius: derivative rho beta/alpha; arc: kappa onto C minus [rho_0,infinity), coefficients 4 rho_0 alpha and 16 rho_0^2 beta-8 rho_0 alpha, |a_2|=2 forces the Koebe function | correct |
| Proposition 12.1 | l_1; atoms as discs with coordinate q; uniqueness: removable points, traces, injective, two conformal maps fixing infinity | correct, issue c8 |
| Proposition 12.2 | (C4), (C5) for this comb; Y_0 = two discs glued along one open arc (the end points of B^+ are in K); van Kampen; condenser; double covering, f^2=g; m=1: log|Z|=u+O(1); mass l/pi; symmetric, so balanced; K would contain an interval; 2k bounded components | correct |

