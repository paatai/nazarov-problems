Curated by Paata Ivanisvili

# N213: paper audit 1 of paper/heat-smoothing-iterated-averages (version 1.0, 11 pages)

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 3, cosmetic 2. All theorems, lemmas, proofs and constants are correct as printed; I found no gap. The fixes concern sentences of the introduction. Two optional changes are recommended (O1 on the dependence of c_p on p, O2 on the condition for lambda).
main.tex read: md5 eba2e29a6738fb0f2503783c354eb42b; main.pdf 7bbf9ef6f4790e4e95299461fc07b739 (commit babe29bbb).
Started 30 December 2026, 06:02 PT; finished 06:23 PT. The report of auditor 2 was not opened. No git write command. Programs: `n213_AUDIT_paper_ia_1_code/`.

## The points of the task

- **Range 2 <= p < infinity:** correct. p = 2 is trivial (c_2 = 1); for 2 < p <= 4 m = 0 and c_* = 1/(e(2p-3)); for p > 4 m >= 1. Nothing is claimed for 1 < p < 2, and the paper says that the inequality is false there. p > 2 is used where it is needed (phi and psi are C^1).
- **Dependence of the constants on p:** c_p depends only on p; order p -> q -> m -> r -> lambda_0(r,m) -> Lambda -> c_* -> kappa -> c_p. But with the printed choice of m (least m with q < 2^(m+1)) r tends to 2 when p increases to 8, 16, ..., so lambda_0 is unbounded and the constant of the proof tends to 0 there. This contradicts no statement. A small change of m repairs it (O1).
- **Hypercontractivity:** really not used. The only bound for long times is |P_s f| <= e^(-ds) sum |f_k| (Step 3 of Theorem 4.1), with a constant that depends on f and disappears for s -> infinity. The blind reconstruction uses hypercontractivity, the printed proof does not.
- **Low degrees:** Theorems 1.1 and 4.1 hold for d = 1 (log(ed) = 1) with the same proof; in (5.4) d = 1 means t = kappa >= 1. The quoted rate d/(log d)^2 has no meaning for d = 1 (correction 1).
- **Conjecture of Mendel and Naor:** [MN14, Remark 5.5 (2), (3)] asks for p >= 2 and real functions on the cube; quoted correctly. The paper proves nothing on the cube for p > 4 and says so. Dimension one: see correction 2.
- **Companion paper** (one logarithm): Theorem 1.3 (ii) there contains the case 2 < p <= 4 in Gauss space, also for Hilbert space values; Lemma 3.1 there is the inequality used in Corollary 7.2 (0 < c <= 1, u > 0). Both citations are correct. The companion mentions one earlier bound for small times that is missing here (correction 3).
- **Small cubes:** see the numerical tests; no violation, no visible logarithm.

## Statements

| Statement | Verdict | What was checked |
|---|---|---|
| Lemma 2.1 | VALID | end point R = 0; lower bound in (c) |
| (3.1), examples (A), (B), chain, (3.2) | VALID | derived again |
| Proposition 3.1 | VALID | by hand; own test in dimension 2, m = 1 (6 to 8 digits) |
| Lemmas 3.2, 3.3, (3.8), (3.9) | VALID | by hand |
| Proposition 3.4 | VALID | by hand; own test in dimension 2, m = 1 (8 digits) |
| Proposition 3.5, Theorem 1.2 | VALID | all products except the main one have a factor 1/lambda; M depends only on m |
| Theorem 4.1, Lemma 4.2, (4.3) | VALID | four steps by hand; tests on the Gaussian line |
| Theorem 1.1 (a), Section 5.1 | VALID | the step of the integrator (integration over the whole segment) is correct |
| Theorem 1.1 (b), (c), Section 5.2 | VALID | (5.3), (5.4), all constants |
| Remarks 5.1, 5.2 | VALID | |
| Proposition 6.1 | VALID | by hand; own radial computation for q = 3: limit -1.121 confirmed |
| Theorem 7.1, Corollary 7.2, star graph | VALID | by hand; -0.4552 confirmed; cubes n <= 4 |
| Abstract, Section 1 | VALID WITH FIX | corrections 1 to 5 |
| References | VALID | opened: MN14, HMO17, EI23, HI26, Cort26, WY26, the companion. Not opened: CGR10, Mey84 |

## Corrections (every old text occurs exactly once in main.tex)
Applied to a copy with `n213_AUDIT_paper_ia_1_code/fix.py main.tex new.tex` (with `opt` also O1, O2): 11 pages, no undefined reference, no overfull box, in both cases.

**1** (minor; abstract; Section 1.1). The rate of [Cort26, Theorem 1] is (p-1)d/(256p^2(1+floor(log_2 d))^2). For d = 1, which is allowed here, d/(log d)^2 has no meaning.

*1a, line 40.* Old:
```latex
For $p>4$ the best rate known before was $d/(\log d)^2$, which is due to Cortooms.
```
New:
```latex
For $p>4$ the best rate known before was $d/(\log(ed))^2$, which is due to Cortooms.
```

*1b, line 54.* Old:
```latex
proved the rate $c_pd/(\log d)^2$ in place of $c_pd$ on the cube
```
New:
```latex
proved the rate $c_pd/(\log(ed))^2$ in place of $c_pd$ on the cube
```

**2** (minor; Section 1.1 (twice)). Section 1.1 says that (1.1) is open in Gauss space for every p > 2, Section 1.4 says: in dimension n >= 2. The second one is right, but the reason for n = 1 is missing: [EI23, Corollary 2] is only the bound for N. The new text gives the reason (checked: only (5.3) and the lines after (5.4) are used).

*2a, line 52.* Old:
```latex
In Gauss space \eqref{eq:HS} is open for every $p>2$.
```
New:
```latex
In Gauss space of dimension $n\ge2$ it is open for every $p>2$.
```

*2b, line 54.* Old:
```latex
proved $\|Nf\|_p\ge c_pd\,\|f\|_p$ for all $1<p<\infty$, without a logarithm.
```
New:
```latex
proved $\|Nf\|_p\ge c_pd\,\|f\|_p$ for all $1<p<\infty$, without a logarithm. For $p>2$ this gives \eqref{eq:HS} for scalar functions and $n=1$: the semigroup $(P_t)$ is analytic in $L^p(\gamma)$, so $\|P_tf\|_p\le\frac1{c_pd}\|NP_tf\|_p\le\frac{C_p}{dt}\|f\|_p$, hence $\|P_tf\|_p\le\frac12\|f\|_p$ for some $t$ of order $1/d$, and the argument after \eqref{eq:half} applies.
```

**3** (minor, credit; Section 1.1). Theorem 1.1(a) improves an earlier bound for small times by one logarithm, not only the bound with log d. The companion paper and the sheet mention it, this paper does not. Statement read in the source: `SmallTimeBound`, rate (p-1)dt/(65536 p^2 m^2) with m = min(1+floor(log_2 d), 1+log_2(1/t)) for t <= 1.

*3, line 54.* Old:
```latex
so this rate holds in Gauss space too.
```
New:
```latex
so this rate holds in Gauss space too. The formal proofs that accompany \cite{Cort26} (see Section~8 there; not checked by us) contain, for real functions on the cube and $0<t\le1$, also the bound $\|P_tf\|_p\le\exp\bigl(-c_pdt/(\log(e/t))^2\bigr)\|f\|_p$.
```

**4** (cosmetic; abstract). c_p must not depend on d either.

*4, line 40.* Old:
```latex
where $c_p>0$ does not depend on the dimension.
```
New:
```latex
where $c_p>0$ depends only on $p$.
```

**5** (cosmetic; Section 1.2, after Theorem 1.2). [WY26, Theorem 4] assumes Ric(L) >= 0 for the weighted (Bakry-Emery) tensor and the convergence of some integrals. In Gauss space this tensor is the identity, while the Ricci curvature of the manifold is 0.

*5, line 78.* Old:
```latex
proved on weighted manifolds with nonnegative Ricci curvature.
```
New:
```latex
proved, under integrability conditions, on weighted manifolds with nonnegative Bakry--\'Emery Ricci curvature.
```

## Recommended optional changes

**O1** (dependence on p; Section 4 and Remark 5.2). As m is the least integer with q <= (3/2)^(m+1) and q > 2, we have m >= 1 and q > (3/2)^m, so r > (3/2)^(m/(m+1)) >= sqrt(3/2). For a = r-1 in (0.2247, 0.5] a(1-a) > 0.174. The proof of Theorem 4.1 uses only 1 < r < 2 and r^(m+1) = q.

*O1a, line 318.* Old:
```latex
For $q>2$ let $m$ be the least integer with $q<2^{m+1}$, let $r=q^{1/(m+1)}\in(1,2)$, and let
```
New:
```latex
For $q>2$ let $m$ be the least integer with $q\le(\frac32)^{m+1}$ and $r=q^{1/(m+1)}$, so that $m\ge1$ and $\sqrt{3/2}<r\le\frac32$, and let
```

*O1b, line 441.* Old:
```latex
which could be computed from the proof of Proposition~\ref{prop:positive}. We do not do this.
```
New:
```latex
which could be computed from the proof of Proposition~\ref{prop:positive}. We do not do this. By the choice of $m$ in Section~\ref{sec:onetime} the factor $a(1-a)$ in that proof is larger than $\frac16$. So $c_p$ is bounded from below by a positive number on every bounded interval of exponents $p$.
```

**O2** (Section 6, last paragraph). It shows that the hypothesis on lambda in Theorem 1.2 cannot be omitted. Own computation (r = sqrt 3, m = 1, the function of Proposition 6.1 with q = 3, B = 1, n = 10^6): the second derivative at s = 0 is negative for lambda = 0, 0.1, 1, 2, 3 and 4, and positive for lambda = 6. So also equal speeds are not enough.

*O2, line 470.* Old:
```latex
We do not know the optimal condition on $\lambda$ in Theorem~\ref{thm:conv}.
```
New:
```latex
We do not know the optimal condition on $\lambda$ in Theorem~\ref{thm:conv}. Some condition is necessary if $q=r^{m+1}>2$: for fixed $\rho_0$ and $g_0$ the second derivative of $\log\E K_m^r$ at $s=0$ is a polynomial in $\lambda$, and its value at $\lambda=0$ is the second derivative of $\log\E(P_{\rho_0s}g_0)^q$ at $s=0$. This is negative for the function $g_0$ in the proof of Proposition~\ref{prop:sharp}. So the convexity fails for this $g_0$ and all small $\lambda>0$.
```

## Sheet N213 and other files (for the merger and the integrator)

Item (x) of the sheet agrees with the paper (range p >= 2, all four bounds, Theorem 1.2, one average).

**S1** (after the merge). Old: `The paper on (x) is a draft; its two audits are pending.` New: `Two further readers checked all proofs in the paper on (x); the paper is final (two independent paper audits).` Old: `11~pp.; draft, two paper audits pending)` New: `11~pp.; paper final, passed two independent paper audits)`.

**S2** (minor; credits; the same point as correction 2). Old: `In (viii) the case $m=1$ is due to \cite{EI2}, and expansions` New: `In (viii) the case $m=1$ is due to \cite{EI2} (there for the weak form; for $p>2$ statement (G) with $m=1$ follows from it by the argument of (i) and the comparison of quadratic forms in (ix)), and expansions`

**S3** (record). `targets/heat-smoothing-7Q/AUDIT.md`, "This step is by the integrator and was read by nobody else": add `(30 December 2026: read and derived again by paper auditor 1; correct.)`

**S4** (optional). The companion paper is final and says for p > 4 "our method gives nothing new". This is still right for its method. One sentence "In Gauss space the rate c_p d/log(ed) holds for every p > 2, see [Iterated averages]" could be added at its next change.

## Other optional improvements

1. "The constant in (1.1) cannot be larger than 2/p+o(1) as d -> infinity": as c_p does not depend on d, one can say "In (1.1) one cannot have c_p > 2/p".
2. The companion also mentions the bounds with other powers of d (Eskenazis-Ivanisvili 2020, Ivanisvili-Nazarov 2022) and functions with values in {-1,0,1} [HMO17, Theorem 1.3]; half a sentence would be enough here.
3. The condition on B in Proposition 6.1 is stronger than necessary; (5/32)a/(a-1) < qB+1/32 is enough.

## Not checked

- [CGR10] and [Mey84] were not opened (they are quoted for d = 1 and through [MN14]; [HI26] quotes [CGR10, Theorem 1.5] in the same way).
- The formal proofs that accompany [Cort26]: I read only the statement `SmallTimeBound` in the file ExpectedHeat.lean.
- Novelty: one search on 30 December 2026 found no better rate for p > 2. This is evidence only.

## Notes of the derivation

### Step 1: Sections 2 and 3, every step derived again by hand
- Lemma 2.1(a), (b), (c): correct. (b): sigma sigma' = rho e^2, no negative power of sigma, end point R = 0 by continuity of the derivative. (c): the Hermite component of degree D of v is sigma^D e^{-Ds} u_D; correct.
- Section 3.1: (3.1) for (A) and (B), chain, density of (X_j,...,X_m), (3.2): correct.
- **Proposition 3.1: correct.** Parts (1) to (4) checked, the algebraic identity in (4) expanded by hand, weights r^(m+1-j) -> r^(m-j) in each step correct; true for every r > 1.
- Lemma 3.2 (i), (ii), including the change of variables to a standard Gaussian vector (Hessian contraction with e_il^2, vectors d^l alpha): correct. Lemma 3.3: correct.
- (3.8), (3.9) (numbers omega_j, functions Psi_j), **Proposition 3.4** (telescoping sum, covariances): correct.
- **Proposition 3.5:** (a) correct. (b) tau_j <= 2 rho_j, |omega_j| <= 4 rho_j, |hat omega_j| <= 6 rho_{j-1}; every product except the main one has a factor 1/lambda; the constant M depends only on m. Correct. **Theorem 1.2: correct.**

### Step 2: Section 4 (inequality at one time), derived again
- Lambda = q-1 for q <= 2; r = q^(1/(m+1)) is in (1,2) for q > 2. Correct.
- Lemma 4.2: E|grad^2 v|^2 = ||Nv||^2 - E<Nv,v>, sigma^(-2) = 1+1/(e^(2 tau)-1). Correct.
- **Theorem 4.1: correct.** Step 1: M_l xi_j = xi_l/(r^(l-j) e_jl), formula (4.3). Step 2: b'' >= 2c(T+l s) b' (uses only Q >= 0, so also q = 2), Gronwall with 2c = (log(1-e^(-2 tau)))'. Step 3: Jensen; |P_s f| <= e^(-ds) sum |f_k| (no hypercontractivity). Step 4: at s = 0 all X_j are equal, K_j = g^(r^j), density g^q, y(0) = 2q M theta + q(1+l) Lambda M|grad log g|^2. Then (4.1), (4.2) with |grad g|^2 <= 4 g P_T|grad f|^2. All correct.

### Step 3: Section 5 (proof of Theorem 1.1), derived again
- (5.1): 1-e^(-2T) >= e^(-h(T)), 1+2(1+l)Lambda <= (1+4 Lambda) l for l >= 1. Correct.
- Segment: beta' <= -2q c_* d/h(t-s), continuity at s = t (dominated convergence), h(t/2) <= 2h(t); exponent c_* d t/(4h(t)) after division by p = 2q. Correct. d = 1 and t = 1: no special case is needed.
- (5.3) for z >= 0 and z < 0, (5.4) with kappa = max{1,(log 2)/c} (t <= 1 and t > 1; also d = 1: t = kappa >= 1), derivatives of phi(f), psi(f) (C^1 for p > 2), Gaussian pair, spectral theorem, Hoelder: correct. A >= ||f||^p/(p^2 t). (b), (c): correct.
- Remark 5.1 (all of L^p) and Remark 5.2 (c_* = 1/(e(2p-3)) for 2 < p <= 4): correct.

### Step 4: Sections 6 and 7, derived again
- Proposition 6.1: the formulas of Section 3 for m = 0 do not use r <= 2; Z_0 = Y_0 = 2aLw+aq|grad w|^2; passage delta -> 0 by dominated convergence (g <= 1, |grad log(g+delta)| <= |grad log g|); density of tau, critical point 4 (3/8+1/8-1/2 = 0), second derivative -(qB+1/32); |grad^2 log g|^2, L log g; y'(4) = -(5/2) a w_1; limits (25/4)a^2 w_1^2/(qB+1/32) and 40 a(a-1) w_1^2. **Correct.**
- Theorem 7.1: all derivatives and the two groups of terms: **correct**, for every real c. Corollary 7.2: formula for F M UY correct; c = 0 correct; R_0 = 0 only gives a one-sided second derivative, enough by continuity.
- Star graph, own program: M UY = -2.178, Var Y = 1.723, (log F)''(0) = -0.4552 < 0. Correct. Random functions on cubes with n <= 4: M UY >= 0 for 0 <= c <= 1, negative values for c > 1.

### Step 5: sources opened
- [MN14, Remark 5.5 (2), (3)]: question (107) for p in [2, infinity), real functions; [Lemma 5.4]: min{t,t^2}, p >= 2. Agrees.
- [HMO17, Conjecture 1.1, Theorem 1.2, Proposition 5.5]: agrees. [EI23, Corollary 2]: dimension one, all 1 < p < infinity. Agrees. [HI26]: agrees.
- [Cort26, Theorem 1]: rate (p-1)d/(256 p^2 L(d)^2), L(d) = 1+floor(log_2 d); so "d/(log d)^2" is not defined for d = 1. (7), (8), Section 5: agree. Theorem 5 (examples on the Gaussian line, 2/p+O(sqrt(log(d+1)/d))): agrees.
- [WY26, Theorem 4]: Ric(L) >= 0, orders 1 <= alpha <= 2, with integrability conditions. Agrees.

### Step 6: own numerical tests (evidence only)
- `chain2d.py`: Propositions 3.1 and 3.4 in dimension n = 2, m = 1, example (B), five random polynomials of degree 3, r between 1.3 and 1.9: (log F)' and (log F)'' agree with finite differences to 6 to 8 digits; the sum of the r^(m-j) M Q_j computed from (3.3) agrees with the right side of Proposition 3.4 to 8 digits. (The integrator had tested n = 1 only.) For lambda = 1.2 and 1.5 the form is negative (-10.8, -11.6), so a condition on lambda is really used.
- `cube.py`: small cubes n = 4, 5, 6, p = 3, 4, 6, 8, 12, all d: local minimization of E|f|^(p-2) f Delta f/(d E|f|^p) over all d-tails. Smallest values for n = 6: p = 3: 0.933, p = 4: 0.839, p = 6: 0.686, p = 8: 0.578, p = 12: 0.440 (always at d = 1 or 2; the values 0.933.. for d = 1, 2 are the same). No sign of a violation, no visible logarithm. (For p > 4 the paper claims nothing on the cube.)
- `onetime.py`: quotient E g^(q-1) P_T|grad f|^2/(d E g^q) for q = 1.5, 3, 5 and T between 0.003 and 2, on the Gaussian line (degrees d..D, d = 1, 3, 6) and on cubes n = 5, 6 (d = 1, 2, 3), hill climbing: always > 0.15, far above the bound (4.2).
- `lam.py`: Proposition 6.1 for q = 3 without the formulas of Section 3 (F, F', F'' by radial quadrature): (log F)''/n at s = 0 tends to the printed limit -1.121. The same program for m = 1, r = sqrt 3 and small lambda: the function of Theorem 1.2 is not convex. So some lower bound on lambda is necessary if r^(m+1) > 2.
- Build: three runs, 11 pages, no warning, text identical with the PDF in the repository; first page, pdfauthor, acknowledgments sentence correct; no other product or company name, no e-mail address.
