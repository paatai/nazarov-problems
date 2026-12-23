Curated by Paata Ivanisvili

# Hostile audit A: `constructor_A.md` (N213, heat smoothing conjecture, real functions, p > 2)

Audited file: `constructor_A.md`, md5 cb1ba6763e1a3de1908dad1b553edf84. Audit: 22 December 2026, 03:31–04:06 PT. No `blind_*` file was opened before this verdict was saved.

## 1. Verdict

| Claim | Verdict |
|---|---|
| (3.1)–(3.6), **Theorem E** and its consequence (ED_{2/p}) ⟹ (HS_p) | **VALID** |
| Lemma 5.1, **Theorem F** (constant 2(p−1)/(p²−2p+2), no condition on the signs) | **VALID** |
| **Theorem B** | **VALID** |
| **Theorem A**, (HS_p) ⟺ (P_p) ⟺ (P_p) for η = ¼ | **VALID** |
| **Theorem D**, (ED) ⟹ (ML_p) ⟹ (HS_p) | **VALID** |
| **Theorem C**, 1+2Λ_d ≥ ½e^{(d−1)/64} | **VALID** |
| **Proposition G** | **VALID** |
| (HS_p) with the constant c is form (C1) of the sheet with the same c, for all t ≥ 0 | **VALID** |
| Proposed sheet text (Section 14) | **VALID WITH FIXES** F1–F3 (wording) |

No gap was found in a proof. The conjecture stays open for every p > 2; the status **partial** is correct.

## 2. Required fixes (all in the proposed sheet text)

- **F1 (overstatement in (d)).** "So the conjecture cannot be proved by exact real interpolation between L² and L^∞ on tails" does not follow. K-closedness is a *sufficient* condition for (T_d∩L², T_d∩L^∞)_{θ,p} = T_d∩L^p with uniform constants; it is not a necessary one for a fixed θ. Theorem C refutes K-closedness only. (I tried to turn the example of Theorem C, by duality, into a counterexample for a fixed exponent: on the dual side the interpolation norm and the quotient norm of the truncated function G·1_{Z>zD} have the same exponential order, so this gives nothing.) Replace the sentence by: "So K-closedness, the usual sufficient condition for real interpolation on a pair of subspaces, is not available for tails."
- **F2 (meaning of (b)).** Theorems F and B bound E|f|^{p−2}f·Nf, and hence ‖Nf‖_p, **for the given f**. The modulus of e^{−tN}f is in general not a product, so no decay ‖e^{−tN}f‖_p ≤ e^{−cdt}‖f‖_p for all t follows, in contrast to [HMO, Theorem 1.3] for {−1,0,1}-valued functions. Say this on the sheet, and avoid "linear rate" without explanation.
- **F3 (numerical claim in (a)).** "numerically with C = 1" should say what was tested: a local maximization over all R for n ≤ 6 and one family of symmetric R for n ≤ 160 (Section 5); the ratio stayed below 1. This is not a verification for all R with n ≤ 6. A useful addition: no constant C < 1−2/p is possible, because (ED_{2/p}) gives (C1) with c = 4(p−1)/(p²(1+C)), and c ≤ 2/p by [Cor26, Theorem 5].

Optional: in (ML_p) say that k ≥ 1 is a real number (the proof of (ML_p) ⟹ (HS_p) uses k = max(1,𝓔)); with integers only the constants change.

## 3. The attack points of the task

1. *Equivalence with the sheet.* For p > 2 the function φ(t) = E|e^{−tN}f|^p is C¹ with φ′ = −pE|u|^{p−2}u·Nu, u = e^{−tN}f, and T_d is invariant. So (HS_p) with c gives φ(t) ≤ e^{−pcdt}φ(0) for all t ≥ 0, which is (C1) with the same c. Conversely (C1) with c gives φ′(0) ≤ −pcdφ(0), which is (HS_p) with the same c. The quantifiers agree (all n ≥ d ≥ 1, all real f ∈ T_d). (C2) ⟹ (C1) with the same c (tensor powers) and (W) ⟹ (C2) with another constant are on the sheet.
2. *Theorem A.* The annihilator of 𝒫_D in L^p is T_{D+1}, so dist_{L^q}(h,𝒫_D) = max E hF is the right duality. E(h−Ph)F uses Jensen's inequality for the correlated pair and (3.4) on its probability space; 4√2 < 6. With t = η²/(144k) both terms are ≤ η/2. In the converse Ck < d gives f ⊥ 𝒫_{Ck}; (1−¼)² /16 = 9/256 > 1/32. For k = 0 the function g is constant and E f = 0. The self-improvement is a consequence: η = ¼ ⟹ (HS_p) ⟹ every η. The constant C(η) = 1+(144/(cη²))ln(2/η) is correct.
3. *Theorem E.* For 0 ≤ j ≤ d−1 we have f𝒫_j ⊂ T_{d−j} ⊥ 𝒫_{d−1−j}. At zeros of f both R and R^s vanish, so the choice σ = 1 there does no harm: multiplication by σ is an isometry that maps R^s𝒫_j onto f𝒫_j exactly. The sum over j gives Σ_{i<d}‖H_{>i}‖² ≤ E HNH and Σ_{j<d}dist² ≤ 𝔇_s(R), since d ≤ n. Equality for characters.
4. *Theorem F.* The reduction to one coordinate is exact (orthogonal products in L²(ρ)), including zeros after the passage to a smaller subcube. (1−s)² comes from sinh(λv) ≤ λ sinh v. The signs enter only through E|H|N|H| ≤ E HNH. In (5.1) the points x and x^{(i)} are in different leaves only if i was queried on the path of x; each such pair counts ½E H². For d = 1 the constant is that of [HMO, Theorem 1.2]. Tests with signs: Section 5.
5. *Theorem C.* The inequality that fails is K(t,F;T_d∩L²,T_d∩L^∞) ≤ ΛK(t,F;L²,L^∞) at t = (√3/2)^{d−1} on n = 3(d−1) variables, for some F = u−v obtained from Hahn–Banach. The group average maps 𝒫_D into the multiples of G, because |S| ≤ D and |S∩B_i| odd for D blocks force |S∩B_i| = 1. Hoeffding: 2D/8² = D/32 in both cases. The minimum in the decomposition is attained (finite dimension).
6. *Known results.* Section 6.

## 4. Remarks from the line-by-line reading

- (3.4): |M_b(s)−M_b(t)| ≤ b|s−t|(|s|+|t|)^{b−1} holds also for opposite signs. (3.5): |E H| ≤ 1 is used.
- Theorem B: Σ_ωλ_ω²e_ω = S; the case of a negative bracket is trivial. θ_T(f) = 1 exactly if |f| has at most one nonzero value on each leaf (equality in Cauchy–Schwarz, p > 2).
- Theorem D: deg G ≤ ⌈2Ck⌉ ≤ (2C+1)k for k ≥ 1; E W^{(p+2)/4}G = (E WG_0²)^{1/2} ≥ 2^{−1/2}.
- Proposition G: ∫_{1/a≤|x|≤a}a/(2|x|)dx = 2a log a; for y = 1/a the bound log a ≤ 1.04 contradicts a ≥ 5.
- Section 9: the formula for dP_j/ds, the reformulation (M), the counterexample for a single j, and the bound E R^{2s}G² ≤ E R² for G = T^{(1−s)/2}1 (Hansen's inequality) are correct. "The supremum over all n is exactly 1" is a heuristic statement, correctly marked.
- Section 10, item 2 (rate d/log²d as the limit of one complex variable) is marked as heuristic; not checked.

## 5. Tests (`code_audit_A/`, own code; evidence only)

- `audit_tests.py`: Theorem E and (3.3) for 400 random tails (n ≤ 7, p from 2.2 to 40; sparse spectra, integer coefficients with many zeros, restrictions to subcubes): minimum of E HNH+𝔇_{2/p}(|H|)−d is −2·10^{−14}. Lemma 5.1: identities (b), (c) up to 7·10^{−15}. Theorems F and B and (5.1) for tensor products of blocks with random signs, and for different products of this kind on the leaves of trees of depth 1, 2: no violation. Theorem C(b) by exact sums for D ≤ 4000: at most 0.51 of the bound.
- Theorem F without a condition on the signs. `signs.py`: the equations E f = E f x_j = 0 (d = 2) were solved for |f| = ∏(1+a_ix_i), for all 128 sign patterns if n = 3 and for 1500 patterns if n = 4; 2383 different solutions with a non-constant modulus. `classify.py`: for n = 3 all of them are tensor products of two mean-zero functions, so this is a weak test; in a larger run for n = 4 (10005 solutions) 235 are not. On the 2383 solutions and on these 235 we have E|f|^{p−2}f·Nf ≥ d·E|f|^p up to rounding; the same for d = 1 (only E f = 0 is required) after minimization over a, for all sign patterns (n = 2, 3; p = 3, 6, 12). `signs_tree.py`: modulus a product on the two leaves of a tree of depth 1, d = 2, n = 4, 5; here 1392 of the solutions are not tensor products. The smallest quotient E|f|^{p−2}f·Nf/E|f|^p after minimization is 1.99, 1.95, 1.84, 1.73 for p = 2.5, 4, 8, 16; Theorem F gives 0.46, 0.30, 0.14, 0.07. No violation.
- Stress test of (ED_s) with C = 1. `search_all_R.py`, local maximization of 𝔇_s(R)/E RNR over all R > 0 with |log R| ≤ 7: for n = 6 the largest values are 0.868, 0.669, 0.350, 0.100 for s = 0.1, ¼, ½, ¾; for n ≤ 5 they are smaller (recomputed with 60 digits). `symmetric_ed.py`: all symmetric R, n = 16: 0.733, 0.452, 0.166 for s = ¼, ½, ¾. Family R² = 1−η+η∏(1+βx_i), maximum over η, β for n = 10, 20, 40, 80, 160: 0.873, 0.898, 0.920, 0.937, 0.952 for s = 0.1 and 0.373, 0.463, 0.562, 0.654, 0.733 for s = ½ (n = 80, 160 confirmed with 120 and 200 digits, `high_precision.py`, `max160.py`). All values are below 1, but they increase with n and may tend to 1. So C = 1 has no margin, and these tests do not decide whether it is correct. **Warning:** in double precision `symmetric_ed.py` shows ratios up to 4.8 for n = 160; at these points the true values are 0.937 and 0.292. Larger n must not be tested in double precision.
- The three programs in `code_A/` were run again: same output.

## 6. Literature and novelty

*Checked in the sources:* [HMO] (arXiv:1406.7855) Theorems 1.2, 1.3, 1.6; [Cor26] version 2, Sections 1, 4, 7 (Theorem 5: the best constant is at most 2/p+O(√(log d/d))), 8; [HI26]; Domelevo et al., Proposition 1.8. (P_p) ⟹ (HS_p) is indeed the argument of [Cor26, Section 4], with the approximation property in place of the decay estimate (6) there. That uniform decay on the unit ball of L^q is dual to the conjecture is remarked in [Cor26, Section 1].
*Search (22 December 2026):* seven arXiv listings (heat smoothing; tail spaces; Hamming cube with heat semigroup, Bernstein or low degree; Bernstein–Markov; K-closedness; weighted polynomial approximation; recent papers of authors in the field). Opened: arXiv:2311.09021 (distances of polynomials to tail spaces in L^p), 2401.07699, 2609.32851 and 2606.13575 (Markov–Bernstein inequalities in Gauss space and for product measures, p ≥ 2; low degree, not tails), 2610.24904 (K-closedness of measurable subspaces; there K-closedness and equality of the interpolation spaces at one parameter are proved to be equivalent for a special family, so they are different questions in general), 2611.13288. None contains the statements of the file.
*Verdict:* Theorems E, F, C, D, (HS_p) ⟹ (P_p), and B for nontrivial trees are **new as far as I can tell**; all are elementary. (P_p) ⟹ (HS_p) belongs to [Cor26] in substance.

## 7. Wording that I accept for the sheet

```latex
\item[(vii)] \emph{Exponents $p>2$: a reduction without signs, and functions whose modulus is a product} (December 2026). Let $2<p<\infty$, let
$\mathcal P_j$ be the space of functions of degree at most $j$ on $\{-1,1\}^n$, and for $R\ge0$ and $0<s\le1$ put
$\mathfrak D_s(R)=\sum_{j=0}^{n-1}\operatorname{dist}_{L^2}(R,R^s\mathcal P_j)^2$; for $s=0$ this is $\E R\Delta R$.
\textbf{(a)} If $f$ is a tail function of level $d$ and $H=\operatorname{sgn}(f)|f|^{p/2}$, then
$\E H\Delta H+\mathfrak D_{2/p}(|H|)\ge d\,\E H^2$. So (C1) for $p$ follows, with $c=\frac{4(p-1)}{p^2(1+C)}$, from the inequality
$\mathfrak D_{2/p}(R)\le C\,\E R\Delta R$ for all $n$ and all $R\ge0$, in which the signs of $f$ play no role. This inequality is open. It holds with
$C=(1-\frac2p)^2$ for products $R=\prod R_i(x_i)$. No constant $C<1-\frac2p$ is possible in general, by \cite[Theorem~5]{Cort26}; in numerical
tests (a local search over all $R$ for $n\le6$, and one family of symmetric $R$ for $n\le160$) the quotient of the two sides stayed below $1$.
\textbf{(b)} If $f$ is a tail function of level $d$ and $|f(x)|=\prod_iu_i(x_i)$, with arbitrary signs of $f$, then
$\|\Delta f\|_p\ge\frac{2(p-1)}{p^2-2p+2}\,d\,\|f\|_p$. The same holds with the additional factor $1-\frac32\delta$ if $|f|$ is a product on every leaf of a
decision tree of depth at most $\delta d$, $\delta<\frac23$. (This concerns $f$ itself; the modulus of $e^{-t\Delta}f$ need not be a product, so no decay
for all $t$ follows.)
\textbf{(c)} The conjecture for $p$ is equivalent to the following statement: for every $\eta>0$ (or only for $\eta=\frac14$) there is $C$ such that for all
$n,k\ge1$ and all $g$ of degree at most $k$ with $\|g\|_2\le1$ the function $\operatorname{sgn}(g)|g|^{2-2/p}$ has distance at most $\eta$ in $L^{p'}$ from the
functions of degree at most $Ck$.
\textbf{(d)} The spaces of tail functions of level $d$ are not $K$-closed in $(L^2,L^\infty)$ uniformly in $n$ and $d$: the constant is at least
$\frac14e^{(d-1)/64}-\frac12$. So $K$-closedness, the usual sufficient condition for real interpolation on a pair of subspaces, is not available for tails.
```

Not acceptable: "the linear rate is proved for a class of functions" without the remark in (b); any wording that suggests that the inequality in (a) is almost proved.
