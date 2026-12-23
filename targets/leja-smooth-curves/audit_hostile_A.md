Curated by Paata Ivanisvili

# Hostile audit A: `targets/leja-smooth-curves/constructor_A.md` (problem N162)

Audited file: md5 5e98f399862919f2932992b6e505db8c. Audit: 21-22 December 2026, 23:38-00:12 PT. No `blind_*` file of the target was read. Read before: the sheet N162, `paper/leja-complex` (as described on the sheet), `targets/leja-complex-2/constructor_A.md`, the sweep block N162. Code and outputs: `code_audit_A/`.

Notation as in the report: M_m = log(||w_m||_K / cap(K)^m), lambda = max_{m<=n} M_m, l = log(e/tau), U_m = log|w_m| - m log cap K in the parameter in which the equilibrium measure is uniform.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 1 (parametrization, end points of arcs), Lemma 2 (kernel) | VALID |
| Lemma 3 (coercivity) | VALID WITH FIX F1 (one false sentence in the proof; the lemma is correct) |
| Lemma 4 (smooth statistics <= C lambda) | VALID |
| Lemma 5, Lemma 6 (balanced references), Lemma 7 (comparison) | VALID |
| Lemmas 8, 9 (averages), 10-12 (energy) | VALID |
| Proposition 13 = Theorem 1' (excess <= C(K) l log(en)) | VALID |
| Theorem 1, parts 1, 2, 3 | VALID |
| tau-Leja version (x_j on the outer boundary for j >= 1), start x_0 inside, several components | VALID |
| Match with the sheet | a partial answer: polynomial growth for the class of sets with smooth outer boundary; the question for uniformly perfect K stays open |
| Novelty | new as far as I can tell |
| **Overall** | **VALID WITH FIXES** (F1 repairs one sentence; F2-F4 are references and wording) |

I found no gap. The result is a theorem for all n and for the genuine Leja sequence of K, not for images of disc points.

## 2. Line-by-line check

**Section 1.1.** The components of C \ Gamma are Omega and the D_i; no Gamma_j lies in a D_i. For tau = 1 and j >= 1 the maximum of |w_j| over K is attained only on Gamma (maximum principle on the hull). (1.2) follows from Beurling's estimate because the nearest point of K to a point of Omega lies on Gamma.

**Lemma 1.** Curves: boundary regularity and Hopf's lemma. Arcs: near an end point E the map (z-E)^{1/2} opens the slit; both sides of the arc become one smooth curve, on which theta is a smooth coordinate, because y(theta)-E = -(1/2) Y'(1) theta^2 (1+theta^2 kappa(theta)). So the two-sided density is smooth and positive also at theta = 0, pi. After symmetrization h is an odd diffeomorphism, z_i is even, z_i = F_i(cos), and F_i' does not vanish at +-1 (second derivative at 0). Correct.

**Lemma 2.** |cos x - cos y| = (1/2)|e(x)-e(y)||e(x)-e(-y)|. The divided differences do not vanish. The smooth part has zero mean because both K and s have. Correct.

**(1.3)-(1.8).** For x_0 in D_i the harmonic measure of D_i at x_0 represents log|z(x)-x_0| also for z(x) in Gamma_i. int U_m dmu~ = 0, so int |U_m| <= C lambda: this is the only a priori information, and it suffices. The separation constant c tau n^{-2} is right for arcs and curves.

**Lemma 3.** The compactness argument is right: E + q is a nonnegative continuous form, q is compact, so E is weakly lower semicontinuous. Strict positivity on H^{-1/2} (distributions, not only measures) is obtained by mollification on the circles and Fatou; f~ is a nonzero compactly supported distribution, so its Fourier transform is a nonzero entire function. See F1 for one sentence.

**Lemma 4.** The kernel and the cokernel of (f,t) -> (sf+t, int f) both have dimension N-1 (N = number of components), so the index is 0; injectivity follows from Lemma 3. The means of f over single components are not controlled by s alone; it is the smooth part that makes the form definite there. Correct for arcs (even functions) and for several components.

**Lemma 5.** Rechecked, including e^{1/5} + log(e^{1/5}-1) < 0 and the case min(A,B) < e^kappa xi in (E2).

**Lemma 6.** This is the substitute for the Key Lemma. I checked the following points.
- (3.3) is an identity with the factor cos((Y-x)/2) <= 1.
- Going down in j, mass is moved only onto positions of x_j, where U_j >= M_j - log(1/tau). On arcs both positions +-theta_j are admissible because U_j is even.
- J_j uses the state before the change at j, so a switching index belongs to the block of the old state. The telescoping (3.5) is right. At j = k and j = 0 nothing is changed; these terms cost C and C + D.
- Logarithmic part: Phi <= 0 for kept positions, and at a switch (E2) is dominated by the decrease of log(AB) and of log min(A,B). A reference that never moves contributes nothing, so tiny a or b do no harm. The number of switches is <= C(1+log(1/d)).
- Smooth part: on a block R, sum_{j in R} nu_j = sigma_{l'+1} - sigma_l + |R| mu~, and k has zero mean, so Lemma 4 gives ||H||_{C^2} <= C(lambda+1) for every block, whatever its length. The balance removes the first derivative up to 0.1 a'b'. The products a'b' decrease geometrically, so the sum over blocks is C(lambda+1)ab. Correct.

**Lemma 7.** The second reference at distance b in [1/2,1] is chosen by (1.6) with U_m >= -2 C_0 lambda; its weight is <= 3|x-x_*|. Correct. This one-sided modulus of continuity, with the constant lambda and an error O(log(1/d)), is the heart of the proof.

**Lemma 8.** (a) follows by averaging Lemma 7 over the base point. (b) is right: S - U_m(y) is bounded by C[r(lambda+1) + l(1+log(1/d)) + D], whose mean is O(r(lambda+1)+L), so |V_m'| <= C(lambda+1+L/r). There is no term lambda/r.

**Lemma 9.** The singular parts of the two smoothings coincide because phi_r is even; the smooth parts differ by O(r^2) in C^3. Correct.

**Lemma 10.** Signs and factors rechecked: E_{m+1} = E_m - 2 int K sigma_m^r dtau_m + E(tau_m), E(tau_m) <= 2 log(1/r) + C, cross term >= M_m - C(r(lambda+1)+L).

**Lemma 11.** From V_m <= E and mean zero: ||V_m||_1 <= CE; with the Lipschitz constant Lambda, ||V_m||_inf <= C(E Lambda)^{1/2} and ||V_m||^2_{H^{1/2}} <= C E^{3/4} Lambda^{5/4}. Correct.

**Lemma 12.** Cauchy-Schwarz for a semidefinite form on neutral distributions; the test function need not be even. Correct.

**Proposition 13.** With E <= 3C_6 r lambda, Lambda <= 3C_4 lambda one gets lambda <= C_10 [r^{3/8}(log(e/rho))^{1/2} + rho + r] lambda. All constants are independent of r, rho, n, tau; first rho, then r is fixed. (7.2) is a correct induction. So lambda < r^{-2} l (1+log n) for a fixed r = r(K).

**Theorem 1, part 2.** Chains of at most 30 steps from a point with U_n >= -C lambda to the node; |w_n'(x_k)| = prod_{j != k}|x_k-x_j| is U_n^{(k)}(theta_k) up to the factor c^{n-1}; d >= c tau n^{-2} because the positions of x_k itself are excluded. For x_0 in D_i the average over the harmonic measure is used; near a node its density is <= C n^2/tau by separation, on intervals of length n^{-10}. The bound for small n follows from separation. Uniform in x_0. Correct.
**Part 3.** Bernstein-Walsh and Cauchy at scale n^{-2}. Correct.

## 3. The attack points of the task

1. *Balanced references:* no failure; see above. The false Key Lemma for separated points (sheet) is not used: Lemma 6 needs that all reference points lie on Gamma and that the nodes in every block follow the equilibrium measure up to C lambda. The stacks of circles on the sheet do not have this property.
2. *Energy argument:* the loop closes only because of Lemma 8(b). I looked for a hidden r^{-1} lambda and found none.
3. *End points of arcs:* handled by even functions of theta. The only slip is F1.
4. *Several components:* they enter only through the smooth part; the masses p_i > 0 are fixed.
5. *Start inside:* one smooth probability density nu_0, the term D, and the averaging in part 2.
6. *tau-Leja:* each switch costs log(1/tau), their number is O(log(1/d)); so the excess is <= C(K) log(e/tau) log(en). For tau < 1 the assumption x_j in Gamma (j >= 1) is a real restriction: points inside the hull are not covered (for the closed disc they are, by the other target).
7. *Uniformity in n:* lambda is the maximum over m <= n, and every lemma is stated for that lambda; no subsequence is used.

## 4. Required fixes

- **F1 (proof of Lemma 3, strict positivity).** "f~ is a measure on Gamma with a bounded density with respect to arc length" is false at the end points of arcs: |z_i'(theta)| = |F_i'(cos theta) sin theta|, so the density is of order dist^{-1/2}. Replace by: "f~ is a finite signed measure, and int int |log|z-w|| d|f~| d|f~| < oo by Lemma 2(c). For a radial mollifier chi_eps, -log(|z|+2 eps) <= -(log|.| * chi_eps * chi_eps)(z) <= -log|z|, so the left side converges by dominated convergence." The conclusion is unchanged.
- **F2 (Section 11, literature).** Add: Taylor-Totik, IMA J. Numer. Anal. 30 (2010) (subexponential growth for piecewise C^2 outer boundaries); M. Goetz, J. Comput. Anal. Appl. 3 (2001), 223-241 (discrepancy of Leja points on quasiconformal curves and arcs); A. Lopez Garcia, E. Saff, Math. Comp. 79 (2010), 2287-2316 (greedy energy points on curves); P.-A. Hofmann, M. Hecht, arXiv:2610.40177 (November 2026; images of disc Leja points under exterior maps, not Leja points of K).
- **F3 ("Relation to the question").** The sentence on what was known should mention the project's new result for the disc (all tau, interior points; target `leja-complex-2`), if it is recorded.
- **F4 (Section 13, sheet text).** Define "outer boundary". The sentence "the averages of log|w_m| over arcs of length r are Lipschitz with constant O(lambda), uniformly in r" is not exact: the constant is O(lambda + 1 + L/r) (Lemma 8(b)); it is O(lambda) only in the regime lambda >= r^{-2} log n of Proposition 13. Use the text in Section 7 below.

## 5. Optional remark (mine; needs a second check)

If the outer boundary is one curve or one arc and x_0 lies on it, parts 1 and 2 are the hypotheses of Theorem 2.2 of H.-P. Blatt, H. N. Mhaskar, *A general discrepancy theorem*, Ark. Mat. 31 (1993), 219-246 (with C_n = max(A_n, B_n, n) <= C n^C). It gives for the discrepancy between the counting measure of n Leja points and the equilibrium measure the bound C (log n)^2/n, the order known there for Fekete points.

## 6. Numerical tests (evidence only)

Programs: `leja.c` (Leja and tau-Leja sequences with refined maxima), `analyse.py` (capacity by a spectral solution of the equilibrium equation; exact cases reproduced to 1e-8 or better), `energy_check.py`.
- *Leja sequences, n <= 1024* (`leja_1024.out`): ellipses with axis ratios 4 and 39, the curve w + .25/w + .15/w^2 + .05i/w^3, the arc |phi| <= 2.4 of the unit circle, [-2,2], a parabola arc, segment + circle, two discs. For n >= 64, lambda/log(en) lies between 0.53 and 0.76 without growth, |w_n'(x_k)| >= cap(K)^{n-1} n^{0.49}, and Lambda_n lies between n^{0.58} and n^{0.78}.
- *Start inside or random on the boundary* (`start_512.out`): the same picture; the smallest exponent for |w_n'(x_k)| is 0.25, the largest for Lambda_n is 0.84.
- *tau-Leja, tau = 0.5 and 0.1, five adversarial rules* (leftmost admissible point, random, nearest to the previous point, nearest to a fixed point, alternating; `tau_512.out`, circle, ellipse, arc, segment + circle): for n >= 64, lambda/(l log(en)) <= 0.50, |w_n'(x_k)| >= cap(K)^{n-1} n^{-0.31}, Lambda_n <= n^{1.8} (n^{1.38} at n = 512).
- *Larger n* (`large_n.py`): ellipse up to n = 8192, arc and segment + circle up to n = 4096, also with a start inside and with tau = 0.1 (adversarial rules): lambda/(l log(en)) is flat or decreasing in n (0.59, 0.59, 0.62 for tau = 1; 0.28 for tau = 0.1), and |w_n'(x_k)| >= cap(K)^{n-1} in all these cases.
- *Single lemmas:* the constant needed in Lemma 7 is <= 1.6 and in Lemma 6 <= 1.7, without growth in m; in Lemma 10 (r = 1/8, 1/32) C_6 = 0.56 suffices, all energies are >= 0; |V_m'| <= 1.25 (lambda+1+L/r); Lemma 12 holds with 0.55.

## 7. Novelty and accepted wording

*Searches (21 December 2026).* arXiv "Leja" in CV, CA, NA (56 papers, titles and the closest abstracts read); web searches on Leja points and smooth curves, polynomial growth in the plane, greedy energy on curves, discrepancy of Leja points, one Russian search, and one preprint server outside arXiv. For compact sets in the plane other than the disc the literature has only Lambda_n^{1/n} -> 1 (Taylor-Totik 2010, Andrievskii 2017, Totik 2023); Pouchol (arXiv:2607.01836v2, September 2026) still says that an extension of polynomial bounds to complex sets requires significantly new ideas. Verdict: NEW AS FAR AS I CAN TELL. For K in R the statement is contained in [AN] with better exponents.

*Accepted text for the sheet* (N162 stays partial):

```latex
\textbf{Smooth outer boundaries.} Let $K\subset\C$ be compact, and let its outer boundary, that is, the boundary of the unbounded component of $\C\setminus K$, be a finite union of pairwise disjoint $C^\infty$ Jordan curves and $C^\infty$ Jordan arcs (smooth
up to the end points). There is $C=C(K)$ such that for every Leja sequence $(x_j)$ of $K$, with any starting point $x_0\in K$, the polynomials $w_n(z)=\prod_{j<n}(z-x_j)$ satisfy, for all $n\ge1$,
\[
\|w_n\|_K\le Cn^C\operatorname{cap}(K)^n,\qquad |w_n'(x_k)|\ge C^{-1}n^{-C}\operatorname{cap}(K)^n\quad(0\le k<n),\qquad \Lambda_n\le Cn^C .
\]
The same holds, with $C=C(K,\tau)$, for every $\tau$-Leja sequence whose points $x_j$, $j\ge1$, lie on the outer boundary. Examples: ellipses and other smooth Jordan domains, finite unions of disjoint discs, smooth arcs, finite unions of intervals and smooth curves.

\emph{Proof in brief.} In the parameter $\theta$ in which the equilibrium measure is uniform, $\log|z-w|$ is $\log|e^{i\theta}-e^{i\varphi}|$ (on arcs, the sum of this and of the same term for the reflected point) plus a smooth kernel with zero mean. Let
$M_m=\log(\|w_m\|_K/\operatorname{cap}(K)^m)$ and $\lambda=\max_{m\le n}M_m$. Smooth linear statistics of the first $m$ points differ from their equilibrium values by $O(\lambda)$. For a base point $x$ one compares $\log|w_m|$ at $x$ with a weighted mean of its
values at two reference points on both sides of $x$ and changes the reference points as in \cite{AN}, going down in the index. The weights are balanced, so that the smooth part contributes only $O(\lambda ab)$ for references at distances $a$, $b$. This gives
$\log|w_m(x_*)|\le\log|w_m(x)|+C\bigl(\lambda|x-x_*|+\log\frac n{\operatorname{dist}(x,\{x_j\})}\bigr)$. Hence the means of $\log|w_m|$ over arcs of length $r$ have derivative $O(\lambda+r^{-1}\log n)$. The energy of the discrepancy, smoothed at scale $r$, decreases
whenever $M_m\ge C(r\lambda+\log n)$. Together these facts give $\lambda\le C(K)\log n$; the lower bound for $|w_n'(x_k)|$ follows from the comparison.

\emph{Credit.} New as far as we can tell; for $K\subset\R$ it is contained in \cite{AN}, with better exponents. The change of reference points and one elementary inequality are from \cite{AN}.

\emph{Still open:} general uniformly perfect $K\subset\C$; outer boundaries with corners or cusps, or of finite smoothness; $\tau$-Leja sequences ($\tau<1$) with points inside the hull, except for the disc.
```

The sentence of the sheet "Polynomial bounds in C for Leja sequences are known only for the unit disk" stays true for the literature. In "What remains", replace "compact sets K in C other than the disk" by "general uniformly perfect K in C".
