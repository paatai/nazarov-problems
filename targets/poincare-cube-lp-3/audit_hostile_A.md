Curated by Paata Ivanisvili

# N207 (poincare-cube-lp-3), constructor A: hostile audit

Audited file: `targets/poincare-cube-lp-3/constructor_A.md`, md5 4d6fc94962720fbcf6cbe87ea599ddc3 (checked, agrees with `MAIN_READY.txt`), with the programs in `code/`. Audit started 30 December 2026, 12:45 PT; first skeleton: 30 December 2026, 12:46 PT.
Independence: read were the audited file, its programs and `log.md`, the sheets N207 and N205 (item (viii)), the statement of Proposition E in `paper/poincare-cube-lp`, and the rules. No other report on this target.

## 0. Verdict table (final, 30 December 2026, 13:07 PT)

| Statement | Verdict | Remarks |
|---|---|---|
| Theorem 1 (transfer from Gauss space, corners allowed) | **VALID** | tested on the cube with corners up to n = 10^7 |
| Theorem 2 (T_p < 1 for p <= 1.1155) | **VALID** | re-run identical; own certificate by another method agrees |
| Theorem 2' (T_p < 1 for p <= 1.115575) | **VALID** | same; one exponent would be enough (Lemma A) |
| Proposition 3 (upper bound near p = 1) | **VALID** | superseded by Proposition B of this report |
| Proposition 3' (odd nondecreasing, p <= 1.1) | **VALID** | constants recomputed; true for all odd functions; superseded by Proposition B |
| Theorem 5 (G^odd_p = Lam(p), T_p <= min(1, Lam(p))) | **VALID WITH FIXES** | say why P and Z are not empty (3.3); the step itself is right |
| Claim 5 / Remark 5 (two-point inequalities) | **VALID** | known (Proposition E); second proof in 3.5 |
| Claim 6 / Remark 6 (Mehler type formula) | Gauss: **VALID**; cube: **INVALID as written** | factor x_j missing, and one "equals" must be "is at most" (issues 1, 2); nothing else depends on it |
| "p* is the root of Lam(p) = 1", table of lam(p) | numerics confirmed to all printed digits; uniqueness **NOT PROVED in the file** | proof supplied here: Lemma A (needs a second reader), with 1.115575 < p* <= 1.11558 |

Fatal issues: none. No value of c_p or T_p for 1 < p < 4/3 is determined; the file says so.
Not checked: the numerics on symmetric and mixed cube functions, the oddness runs, the remark on q = 6. `blind_statements_A.md` was not opened.

## 1. Step table

| Step | What I checked | Result |
|---|---|---|
| Theorem 1 (i) | E S_n^4 <= 3, uniform integrability, convergence of both denominators | OK |
| Theorem 1 (ii) | on A_n the points S and S-2x_j/sqrt n are in one component; mean value theorem; Hoelder continuity of t^(p/2); off A_n bound L^p; P(S_n near E) small; portmanteau with a gamma-null discontinuity set | OK; phi' on E itself must be given any value of modulus <= L (cosmetic) |
| Theorem 2, 2' monotonicity in p | 0 < phi' <= 1 and 0 <= phi < 1, so N and D are nonincreasing in p; N(p_j) < D(p_(j+1)) suffices | OK |
| Theorem 2, 2' programs | re-run (python-flint 0.9.0): output identical to the stored files (38 and 43 intervals); analyticity test, head [0,delta], tail [X,infinity), exact rational p | OK; own certificate in Section 4 |
| Proposition 3 | numerator w^(1-p) sqrt(2/pi), denominator 1 - sqrt(2/pi) w p/(p+1), w = p-1, expansion | OK |
| Proposition 3' | (a) layer cake and Hoelder, exponent p-1 of theta; (b) monotonicity; (c) q >= 11, delta <= 0.436, h decreasing on [0, 0.79], W(delta) <= 1/q, theta <= 4 log q/q; (d) log 4 + (1/2)log(pi/2) + 1.1 = 2.712 <= 2.72 | OK, all constants recomputed |
| Theorem 5 | uniqueness at x = 0 (phi as variable); u <= e^(x^2/2), so no blow-up while u > 0; Picone; boundary terms at 0 and infinity; cut-off; truncated solution; at a zero u' = -lam phi^(p-1) < 0, so u changes sign | OK; P and Z not empty must be said (issue 4); Lam itself belongs to P |
| Section 4, table | own program (inverse iteration, no shooting; function `lam` in `two_sided_bound.py`) at 11 exponents and p* = 1.11557722488 | agrees with all printed digits |
| Remarks 5, 6 | see 3.5 | Remark 5 OK; Remark 6 needs issues 1, 2 |

## 2. Issues (13:05 PT)

No fatal issue. Theorems 1, 2, 2', 5 and Propositions 3, 3' are correct as stated.

1. **To be fixed (Remark 6 and claim 6, cube formula).** With the file's own d_jf(x) = (f(x)-f(S_jx))/2 the formula Tg(x) = int_0^1 E[(xi-sx)g(xi)] ds/(1-s^2) is false for x != (1,...,1): the j-th component needs the factor x_j (check for n = 3: error 1.28 without the factor, 3*10^(-16) with it). Text: "(Tg)_j(x) = x_j int_0^1 E[(xi_j-s x_j)g(xi)] ds/(1-s^2); so x_j d_j, the derivative in the variable x_j, has exactly the Gaussian kernel form". |Tg| does not change.
2. **To be fixed (Remark 6, q = infinity).** "sup over |g| <= 1 of a.Tg(x) equals int_0^1 E|a.(xi-sx)| ds/(1-s^2)" is false: g may not depend on s, and the sign of a.(xi-sx) does. For n = 3, a = (1,1,1), x = (1,1,1) the supremum is 1.75, the integral 1.8889. Replace "equals" by "is at most".
3. **To be fixed ("p* is the root of Lam(p) = 1", "exactly below p*").** Lam(2) = 1 too, and nothing in the file shows that Lam(p) - 1 changes sign only once in (1,2). (N205 (viii) gives Lam >= 1 on [8/7,2]; between 1.1156 and 8/7 the file has only numerics.) Lemma A (3.1) supplies this.
4. **To be fixed (Theorem 5, step (iii)).** Say why P and Z are not empty; see 3.3 (a), (b).
5. **To be fixed (Section 3, last paragraph).** "If the conjecture c_p = min(1, G_p) is true, then c_p - sqrt(2/pi) ~ ..." needs a lower bound for G_p over all functions, which Proposition 3' does not give. Write min(1, Lam(p)); for T_p and G'_p use Proposition C.
6. **Improvement.** Proposition 3' holds for all odd functions (first lines of Section 3), and Proposition B replaces Propositions 3 and 3' by a stronger result with a shorter proof.
7. **Cosmetic (Theorem 1).** Give phi' on E any value of modulus <= L (S_n may hit E); the term w_n^2 in e_n is not needed. In Theorem 5 no approximation is needed for T_p <= Lam(p): the truncated solutions are C^1 with compactly supported phi', so Theorem 1 applies to them directly.
8. **Wording.** "Before: 1.1122" to 1.115575 is a gain of a constant only; the structural content is T_p <= Lam(p) and T_p < 1 for all p < p*.

## 3. Own derivations (13:04 PT)

3.1, 3.2, 3.3 (c), (d) and 3.4 are supplements of the auditor. They are not in the audited file and **need a second reader** before they count as proved.
Notation: rho = 2 times the Gaussian density on (0,inf) (a probability density), R(x) = e^(x^2/2) int_x^inf e^(-t^2/2) dt, so int_x^inf rho = R rho; R(0)^2 = pi/2; q = p/(p-1); Lam(p) = G^odd_p.
For odd phi put h = |phi'| on (0,inf) and Phi(x) = (Ah)(x) = int_0^x h. As |phi| <= Phi and Phi (extended oddly) has the same |phi'|, Lam(p) is the infimum of int h^p rho / int (Ah)^p rho over h >= 0. So "nondecreasing" is no restriction in Proposition 3'.

### 3.1 Lemma A (one threshold; one exponent is enough)
Lam(p)^(-1/p) is the norm of the fixed positive linear operator A on L^p((0,inf), rho dx). By Riesz-Thorin F(s) = -s log Lam(1/s) is convex on [1/2, 1] (A is positive, so real and complex norms agree); F(1/2) = 0 (Lam(2) = 1), F(1) = (1/2) log(pi/2) > 0. A convex function that vanishes at 1/2 and is positive at 1 is <= 0 exactly on an interval [1/2, s*]. With the explicit bounds of 3.2 (Lam(1.09) < 0.988, Lam(1.15) > 1, Lam(1.2) > 1.006) this gives, without a computer: **there is exactly one p* in (1,2) with Lam(p*) = 1; Lam < 1 on [1, p*), Lam > 1 on (p*, 2), Lam(2) = 1; 1.09 < p* < 1.15**; Lam is continuous on (1,2).
Consequences. (i) If the ratio of one odd function is < 1 at one exponent p_0 < 2, then Lam(p) < 1 for all p in [1, p_0]. So the partition in p in Theorems 2 and 2' is not needed. (ii) c_p <= T_p <= Lam(p) < 1 for **every** p < p*, not only up to 1.115575. (iii) With 4.2 and 4.3: 1.115575 < p* <= 1.11558. (iv) In one variable every h in L^p(gamma) is a derivative, so G'_p = |B|^(-p) for the linear operator Bh = phi - int phi dgamma, phi' = h, and G_p >= 1 means that (m,h) -> m+Bh is a contraction. So also {p in [1,2]: G'_p >= 1} and {p in [1,2]: G_p >= 1} are intervals [p_1, 2]. On the cube this argument is not available (gradient fields are a proper subspace); it is not known that {p: c_p = 1} is an interval.

### 3.2 Proposition B (replaces Propositions 3 and 3')
Let M(p) = (2/pi)^(p/2) (p-1)^(-(p-1)) and e = p-1. Then
 **(2-p)^(p-1) M(p) <= Lam(p) (1 < p < 2), and T_p <= Lam(p) <= M(p)/(1-2e^2-e^3) (1 < p <= 3/2).**
Hence Lam(p) = M(p)(1+O((p-1)^2)) = sqrt(2/pi) (1 + (p-1)[log(1/(p-1)) - (1/2) log(pi/2)] + O((p-1)^2 log^2(1/(p-1)))) as p -> 1.
*Lower bound.* Let D = int Phi^p rho, N = int h^p rho (first h bounded with compact support). By Tonelli D = int_0^inf h(t) (int_t^inf Phi^(p-1) rho) dt, and by Hoelder int_t^inf Phi^(p-1) rho <= D^(1/q) (R rho)(t)^(1/p). So D^(1/p) <= int h rho^(1/p) R^(1/p) dt <= N^(1/p) (int_0^inf R^(q-1) dt)^(1/q), that is
 N/D >= (int_0^inf R^(q-1) dx)^(-(p-1)).   (B1)
Next -R' = 1-xR >= (2/pi) R^2 on [0,inf) (see below), so int_0^inf R^(q-1) dx <= (pi/2) int_0^(R(0)) r^(q-3) dr = R(0)^q/(q-2) for q > 2. As q(p-1) = p and q-2 = (2-p)/(p-1), this is the claim.
*The inequality for R.* Let G = 1-xR-(2/pi)R^2. G(0) = 0 and x^2 G -> 1-2/pi > 0. At a zero of G one finds G' = R[(4/pi^2)R^2-(1-2/pi)], and the bracket is decreasing in x and positive at 0. So G > 0 near 0 and near infinity; if G < 0 somewhere, there is a downward zero a and a later upward zero b > a, but the bracket is <= 0 at a and >= 0 at b, a contradiction. (It also follows from Sampford's theorem, Ann. Math. Statist. 24 (1953), 130-132, that 1/R is convex.)
*Upper bound.* phi(x) = sign(x)(1-e^(-|x|/w)), w = (p-1)(pi/2)^(1/2); phi' is continuous, Theorem 1 applies. N <= sqrt(2/pi) w^(1-p)/p = M(p)/p, and D >= 1-sqrt(2/pi) w H_p = 1-(p-1)H_p with H_p = int_0^1 (1-(1-s)^p) ds/s. H is concave in p, H_1 = 1, H'_1 = pi^2/6-1 < 1, so H_p <= p, and p(1-(p-1)p) = 1-2e^2-e^3. QED
Numbers: p = 1.02: 0.85858 <= Lam = 0.85896 <= 0.85963; p = 1.1: 0.9718 <= 0.9837 <= 1.0031.

### 3.3 Additions to Theorem 5 (13:04 PT)
(a) P is not empty: by step (ii), P = empty set would give G^odd_p < lam for all lam > 0, so G^odd_p = 0, against (B1) (or against c_p > 0 and Theorem 1). Z is not empty because G^odd_p < infinity. (b) The boundary value belongs to P: if Lam were in Z, step (ii) would give G^odd_p < Lam. (c) For p > 1 the infimum is attained, only at multiples of one strictly increasing function phi_Lam: int_0^inf x Phi^p rho <= p N^(1/p) D^(1/q) gives tightness, so W^(1,p)(gamma) is compactly embedded in L^p(gamma); a minimizer solves the equation, and the solution is unique.
(d) *Beyond odd functions.* **For every phi in W^(1,p)(gamma_n), n >= 1, 1 < p < infinity: Lam(p) min_c int |phi-c|^p dgamma_n <= int |grad phi|^p dgamma_n, and Lam(p) is the best constant.** Proof: by Ehrhard's rearrangement n = 1 and phi is nondecreasing; as in (c) there is a minimizer, normalised to c = 0, and the derivative of min_c int |phi+t eta-c|^p at t = 0 is p int |phi|^(p-2)phi eta; so u = (phi')^(p-1) satisfies (g u)' = -lam g |phi|^(p-2)phi, g the Gaussian density, and u > 0. Let x_0 be the zero of phi. By Picone lam is the first eigenvalue of (x_0, inf) and of (-inf, x_0) with zero value at x_0. The first eigenvalue of (a, inf) increases strictly with a, and the two half lines are reflections of (x_0, inf) and (-x_0, inf); so x_0 = 0 and lam = Lam(p). This covers all phi whose law is symmetric. (The Robin problem on half-lines for the same operator is studied in arXiv:2609.01269, Section 3; (d) is probably known to experts.)

### 3.4 Proposition C (inequality (42) in Gauss space, all functions)
**There is C with sqrt(2/pi) exp((p-1)[log(1/(p-1)) - C]) <= G'_p <= Lam(p) for 1 < p <= 3/2.** So G'_p = sqrt(2/pi)(1+(p-1)log(1/(p-1))+O(p-1)) without oddness; this closes the gap named after Proposition 3'.
*Proof.* By Ehrhard phi is nondecreasing on R; m its mean, D = int |phi-m|^p dgamma, psi = |phi-m|^(p-2)(phi-m), |psi|^q = |phi-m|^p. Then D = int phi' T psi dgamma, T psi(x) = g(x)^(-1) int_x^inf (psi-int psi) dgamma. Let v = gamma(-inf,x), I(v) = g(x), y(v) = psi(x); A_+, A_- the means of y over (v,1), (0,v). Then T psi = (pi/2)^(1/2) k B with B = (A_+-A_-)/2 >= 0 and k = 2(2/pi)^(1/2) v(1-v)/I(v); k <= 1 (this is the case p = 1), k < 1 for v != 1/2, k -> 0 at 0 and 1. *Claim:* int_0^1 (kB)^q dv <= (C/q) D for q >= 3. It gives D <= N^(1/p) (pi/2)^(1/2) (CD/q)^(1/q), i.e. N/D >= (2/pi)^(p/2) (q/C)^(p-1), and q >= 1/(p-1).
By Jensen B^q <= D/(2v(1-v)); so the part with v outside [1/4,3/4] is at most D int k^q/(2v(1-v)) dv, exponentially small in q. Let y change sign at v_0, let v in [1/4,3/4], v > v_0 (the other case is symmetric), t = v_0/v. Then 0 <= A_+ <= (4D)^(1/q) and -A_- <= (1/v) int_0^(v_0) |y| <= t (D/v_0)^(1/q). If v_0 >= 1/8: B^q <= 8D ((1+t)/2)^q <= 8D e^(-(2/3)q(v-v_0)), integral <= 12D/q. If v_0 < 1/8: t <= 1/2 and t(D/v_0)^(1/q) = t^(1-1/q)(D/v)^(1/q) <= (8D)^(1/q)/2, so B^q <= 8D(3/4)^q. QED (Search over step functions and ramps: the largest q |kB|_q^q/D found goes from 1.15 at q = 5 to 1.00 at q = 300.)

### 3.5 Remarks 5 and 6
*Remark 5* is correct. Direct proof: with C = kappa = 1 the function M would give E|S_tau|^p <= E(sum a_k^2)^(p/2) for stopped random walks, hence E|B_tau|^p <= E tau^(p/2) for Brownian motion. For tau = inf{t: |B_t| >= c(1+t)^(1/2)}, 1 < c < s_p, one has E tau^(p/2) < infinity and E|B_tau|^p = c^p E(1+tau)^(p/2) > E tau^(p/2), a contradiction for every p < 2.
*Remark 6*: the Gaussian formula is correct. The cube formula is not correct as written, see issues 1 and 2.

## 4. Own certificate and numerical tests (programs in `n207_A_audit_code/`; 12:58 PT)

4.1 *Re-run.* `certify_gauss.py` and `certify_gauss3.py` give exactly the stored outputs.

4.2 *Own certificate for Theorems 2 and 2'* (`own_certificate.py`; other method: real interval arithmetic of mpmath, adaptive midpoint rule with enclosed second derivative, no complex integrator, no FLINT). One exponent: N/D in [0.99993810, 0.99993812] for phi_0 at p = 1.1155 and in [0.9999982008, 0.9999982167] for phi_1 at p = 1.115575. Negative control: phi_1 at p = 1.11558 gives [1.00000315, 1.00000317]. Uniform in p, as in the file: N(p_j) < D(p_(j+1)) on 20 intervals covering [1, 1.1155] (largest upper bound 0.9999763806) and on 25 intervals covering [1, 1.115575] (0.9999995007). So both theorems are confirmed. By Lemma A (3.1) the check at one exponent is already enough.

4.3 *The other side of the threshold* (`supersolution.py`, new): an explicit supersolution (step function psi with about 1.2*10^5 values, ball arithmetic) proves Lam(1.1156) >= 1; a finer mesh proves Lam(1.11558) >= 1. Control: for p = 1.1155 the construction fails, as it must. The file has no rigorous bound of this kind (log.md, item 9 lists it as not pursued).

4.4 *Theorem 1 with corners* (`checks.py`, exact binomial sums, ramp with corners at +-w): p = 1.05, w = 0.05: cube ratio 1.1220, 0.9907, 0.9664, 0.9531, 0.9478 for n = 10^3, ..., 10^7, Gaussian ratio 0.9457; p = 1.02 and p = 1.1 behave in the same way.

4.5 *Supplements.* Proposition B: lower bound <= (B1) <= Lam(p) <= ratio of 1-e^(-x/w) <= upper bound at all tested exponents; (Lam/M-1)/(p-1)^2 is between 0.09 and 0.45. Lemma A: second differences of F are positive on [1/3, 1/1.02]. 3.3 (d): minimisation over nondecreasing phi from three starts, two of them not symmetric, gives 0.98378, 1.10403, 1.06606 for p = 1.1, 1.3, 1.8, against Lam = 0.98372, 1.10400, 1.06583 (grid error).

## 5. Comparison with the sheet; what is new; honest form of the result (13:06 PT)

| Statement | On the sheet N207 today | New? |
|---|---|---|
| Theorem 1 | as a remark without proof ("by the central limit theorem ...") | folklore; the written proof is useful |
| T_p <= Lam(p), Lam(p) = first eigenvalue (Theorems 1 + 5) | no | **new on the sheet, structural** |
| T_p < 1 for p <= 1.115575 (Theorems 2, 2') | item (4): p <= 1.1122 | only a better constant; with Lemma A it becomes "T_p < 1 for every p < p*" |
| Upper bound near p = 1 (Proposition 3) | no; the sheet has only T_p -> sqrt(2/pi) | **new**; Proposition B is stronger |
| Asymptotics of the odd Gaussian constant (Proposition 3') | no | **new**; Propositions B and C are stronger |
| Remark 5 | Proposition E of `paper/poincare-cube-lp`, implicit in the companion paper of the source | known |
| Remark 6 | cube half at the point (1,...,1) | elementary, needs correction |
| p* = 1.11557... | N205 has p* = 1.1156 as numerics | proved here: 1.115575 < p* <= 1.11558 (4.2, 4.3 and Lemma A) |

Literature: Bobkov and Volzone (Electron. J. Probab. 29 (2024), no. 45, p. 3) state that the best constant of (42) in Gauss space is unknown except for p = 1, 2. I found no earlier proof of the statements marked new (short web search).

**Honest form.** The sentence "the constant 1 fails exactly below p*" is true only in Gauss space: *for odd functions of a Gaussian variable, and for all functions with int |phi|^(p-2) phi dgamma = 0, the inequality with constant 1 holds for p* <= p <= 2 and fails for 1 <= p < p*.* On the cube only one half transfers: *for every p < p* the constant 1 fails in (41) and in (42).* For p* <= p < 4/3 it is open on the cube whether c_p = 1 or T_p = 1, also for odd functions on the cube. The conjecture c_p = T_p = min(1, Lam(p)) rests on numerics. If it is true, the lower bound (2/pi)^((4-3p)/2) is not sharp for any p in (1,4/3): by Lemma A F lies below its chord from (1/p*, 0) to (1, F(1)), so Lam(p) > (2/pi)^((4-3p)/2) on (1,p*).

## 6. Proposed sheet text (13:07 PT; compiled inside a copy of `problem.tex`, no errors)

Items (4)(b), the first claim of (4)(c) and formula (E) rest on Lemma A and Proposition B of this report: print them as verified only after a second reader has confirmed 3.1 and 3.2. *Fallback without them:* (b) "T_p < 1 for 1 <= p <= 1.1155 (computer-assisted)"; (c) only the displayed chain, whose right side is Proposition 3 of the audited file.

**6.1 Replaces item (4) "Small p":**
```latex
\item[(4)] \emph{Upper bounds from Gauss space.} Let $\gamma$ be the standard Gaussian measure on $\R$. For $1\le p\le2$ let $\Lambda(p)$ be the infimum of
$\int|\varphi'|^p\,d\gamma\big/\int|\varphi|^p\,d\gamma$ over all odd Lipschitz functions $\varphi\not\equiv0$ on $\R$.
\begin{itemize}
\item[(a)] \emph{For all $1\le p\le2$, $c_p\le T_p\le\min\{1,\Lambda(p)\}$.} For $1<p\le2$ the number $\Lambda(p)$ is the first eigenvalue of a nonlinear problem: let $q=\frac p{p-1}$, and for $\lambda>0$ let
$(\varphi,u)$ be the solution of
\[
\varphi'=|u|^{q-2}u,\qquad u'=xu-\lambda|\varphi|^{p-2}\varphi,\qquad\varphi(0)=0,\quad u(0)=1 .
\]
Then $u>0$ on $[0,\infty)$ if $\lambda\le\Lambda(p)$, and $u$ changes its sign if $\lambda>\Lambda(p)$.
\item[(b)] \emph{There is exactly one $p_*\in(1,2)$ with $\Lambda(p_*)=1$.} We have $\Lambda<1$ on $[1,p_*)$ and $\Lambda>1$ on $(p_*,2)$. Hence $c_p\le T_p<1$ for every $p\in[1,p_*)$, and $c_p=1$ on an interval $[p_1,2]$ is possible only
if $p_1\ge p_*$. By hand one gets $1.09<p_*<1.15$; computer-assisted proofs give $1.1155<p_*\le1.1156$.
\item[(c)] \emph{As $p\downarrow1$, $\Lambda(p)=(2/\pi)^{p/2}(p-1)^{-(p-1)}\bigl(1+O((p-1)^2)\bigr)$.} So, together with (5),
\[
\sqrt{\tfrac2\pi}\Bigl(1+\tfrac32\log\tfrac\pi2\,(p-1)+O\bigl((p-1)^2\bigr)\Bigr)\le c_p\le T_p\le\sqrt{\tfrac2\pi}\Bigl(1+(p-1)\log\tfrac1{p-1}+O(p-1)\Bigr).
\]
\end{itemize}
In Gauss space the inequality $\int|\varphi|^p\,d\gamma\le\int|\varphi'|^p\,d\gamma$ holds for all odd $\varphi$ if $p_*\le p\le2$, and it fails for some odd $\varphi$ if $1\le p<p_*$. Only the second half says something about the cube. For $p_*\le p<\frac43$ we do not
know whether $c_p=1$ or $T_p=1$.
```
**6.2 New item (f) after (e) in "Proofs in brief":**
```latex
\item[(f)] \emph{Statement (4).} Apply (42) to $f(x)=\varphi\bigl(n^{-1/2}(x_1+\dots+x_n)\bigr)$ and let $n\to\infty$; the central limit theorem gives $T_p\le\Lambda(p)$, and $f=x_1$ gives $T_p\le1$. If $u>0$ on $[0,\infty)$, then Picone's inequality, applied with the
solution $\varphi$, gives $\Lambda(p)\ge\lambda$. If $z$ is the first zero of $u$, then the odd function that equals $\varphi$ on $[0,z]$ and is constant on $[z,\infty)$ has a ratio smaller than $\lambda$. For (b) note that $\Lambda(p)^{-1/p}$ is the norm of
the operator $h\mapsto\int_0^xh$ on $L^p((0,\infty),\gamma)$. By the theorem of Riesz and Thorin $s\mapsto-s\log\Lambda(1/s)$ is convex on $[\frac12,1]$. It is $0$ at $s=\frac12$ and $\frac12\log\frac\pi2$ at $s=1$, and by \textup{(E)} below it is negative at $p=1.2$. This gives $p_*$, and \textup{(E)} at $p=1.09$ and $p=1.15$ gives the bounds by hand. One odd function
with ratio less than $1$ at $p=1.1155$, and one supersolution of the equation with $\lambda=1$ at $p=1.1156$, prove the last claim of (b); both were verified in interval arithmetic. For (c) let $R(x)=e^{x^2/2}\int_x^\infty e^{-t^2/2}dt$. Fubini's theorem and H\"older's inequality give
$\Lambda(p)\ge\bigl(\int_0^\infty R^{1/(p-1)}dx\bigr)^{-(p-1)}$, and $-R'\ge\frac2\pi R^2$ on $[0,\infty)$. This gives the lower bound in
\[
(2-p)^{p-1}\le\frac{\Lambda(p)}{(2/\pi)^{p/2}(p-1)^{-(p-1)}}\le\frac1{1-2(p-1)^2-(p-1)^3}\,,\tag{E}
\]
for $1<p<2$. The upper bound, for $1<p\le\frac32$, comes from the odd function with $\varphi(x)=1-e^{-x/w}$ for $x\ge0$, $w=(p-1)\sqrt{\pi/2}$.
```
**6.3 First lines of "Our progress":** replace "$(2/\pi)^{(4-3p)/2}\le c_p\le T_p\le1$" by
```latex
$(2/\pi)^{(4-3p)/2}\le c_p\le T_p\le\min\{1,\Lambda(p)\}$, where $\Lambda(p)$ is the constant for odd functions in Gauss space, see (4)
```
**6.4 In "What remains open":** replace the text from "What is known there is" up to "for $1.12\le p<\frac43$." by
```latex
What is known there is $(2/\pi)^{(4-3p)/2}\le c_p\le T_p\le\min\{1,\Lambda(p)\}$; so $T_p<1$ for $1\le p<p_*$. We do not know whether $c_p=T_p$. In Gauss space the inequality in (1) holds with constant $1$ for every $p\in[\frac87,2]$ (N205, item (viii)), and for odd functions it holds for every $p\in[p_*,2]$. So for $p\ge\frac87$ the central
limit theorem gives no obstruction to $c_p=1$ or $T_p=1$. Numerically $p_*=1.11557\ldots$, and the experiments (see N205) are consistent with $c_p=T_p=\min\{1,\Lambda(p)\}$ for all $p\in[1,2]$; this is evidence, not proof. If it is true, the lower bound in (5) is not sharp for any $p\in(1,\frac43)$.
```
**6.5 Credits, add:** "In (4), the bound by the Gaussian constant is the usual central limit argument. The description of $\Lambda(p)$, the threshold $p_*$ and the asymptotic formula are new as far as we can tell; Bobkov and Volzone (Electron. J. Probab. 29 (2024), no. 45) state that the best constant in the Gaussian form of (42) is unknown except for $p=1,2$."
