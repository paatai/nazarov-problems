Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N134; reduction to one extremal inequality)

Audited file: `targets/semi-one-sided-5/constructor_A.md`, md5 `66daa992f71c400f6029ebe323692742` (unchanged during the audit).
Rules: `/tmp/work/RULES_AUDIT2.md`. Started 09:34 PT, first version 10:05 PT, 22 December 2026. No `blind_*` file was opened. Own code and outputs: `code_audit_A/`.
"[SOS]" is `paper/semi-one-sided/main.tex`, version 4 (md5 8fa5288ac0c72b190b266bdc13015100).

## 1. Verdicts

| claim | verdict |
|---|---|
| Theorem 1 (reduction of N134 to (1.1)) | **VALID** |
| Corollary 1.1 (what Conjecture X would give) | **VALID** |
| Theorem 2 (heads {1,…,n}) | **VALID** |
| Proposition 3 (a)–(d) | **VALID** |
| Proposition 4, the implication (S) ⇒ Conjecture X | **VALID as an implication, but EMPTY: inequality (S) is FALSE** (Section 2). A repaired statement, my own, is in Section 3 |
| Conjecture X | open; not refuted by my searches (Section 5). It contains, for one head term, an inequality of the type of Krzyż's conjecture (Section 6) |
| N134 | stays open; the file does not claim more |
| Numerical claims of Section 7 of the file | the claim on (S) is wrong (the search used an insensitive quantity); the list of equality cases of Conjecture X is incomplete (F2) |
| Proposed sheet text (Section 11 of the file) | not acceptable as it stands: the last sentence rests on (S). Accepted wording in Section 8 |

## 2. Inequality (S) is false

(S) says: for every probability measure μ̄, every M ≥ 0 and every finite K with |K| = n, the minimizer v = v_{Mμ̄,K} satisfies ∫|v|²dμ̄ ≤ Ψ_n(‖v‖²).

**Counterexample** (exact rational arithmetic, `S_is_false.py`). K = {3}, n = 1, μ = (21/4)δ_1 + (11/4)δ_{−1}, so M = 8 and μ̂(1) = 5/2. Here Ψ_1(s) = s + 2√(s−1), because D(t,1)² = 1+4t² and E_0+E_1 = 1+2t. One finds
‖v‖² = 77.7066…, ∫|v|²dμ̄ = 95.7099…, Ψ_1(‖v‖²) = 95.2230…. So (S) fails.

**The failure is not small.** Let T = (∫|v|²dμ̄ − ‖v‖²)/(Ψ_n(‖v‖²) − ‖v‖²), so that (S) says T ≤ 1. For the same K and two antipodal atoms with c_1 = μ̂(1)/M = a: T = 1.21 (M = 50, a = 1/8), 8.4 (M = 1000, a = 1/32), 119 (M = 10⁶, a = 1/1001).
*Reason.* For n = 1 write δ = δ_{Mμ̄}, K = {k}, Γ² = Σ_{i<k}|δ̂(i)|², r = |δ̂(k)|/Γ. By Proposition 3(a), cost² = 1+r², and by Proposition 3(c), T = r′(M)/2. So (S) for n = 1 is the statement r′ ≤ 2. For two antipodal atoms δ̂(1) = −2Ma,
δ̂(2) = −2M(1−Ma²), δ̂(3) = −a(2M − 4M² + (4/3)M³a²). If Ma² = 1 − τM^{−1/2} with fixed τ and M → ∞, then Γ² ≈ 4M(1+τ²), |δ̂(3)| ≈ (8/3)M^{3/2}, r ≈ (4/3)M(1+τ²)^{−1/2}, and at fixed a
r′ ≈ (4/3)M^{1/2}τ(1+τ²)^{−3/2}. For τ = 1/√2 this gives T ≈ 0.257·√M → ∞. So (S) also fails with any constant factor in front of Ψ_n(s) − s. The cost itself stays below the bound: r ≤ (4/3)M < 2M.
In words: a coefficient of δ below the head passes through zero, the denominator Γ has a sharp minimum, and the cost, seen as a function of the mass, makes a steep step without ever reaching D.

Further violations found by maximizing T (`enum_small.cpp`, mode 2; list in `S_violations.txt`): K = {5} already at M = 3 (T = 1.02) and M = 4 (1.12), K = {4} at M = 6 (1.17), K = {7} at M = 8 (1.45), and for n = 2 K = {1,7}, {1,8} at M = 8 (1.14, 1.16). No violation was found for M ≤ 2 and n = 1, k ≤ 12.
*Why the constructor's search missed it.* It maximized ∫|v|²dμ̄/Ψ_n(‖v‖²), which is close to 1 whenever ‖v‖ is large or close to 1, and it stopped at M ≤ 8. The quotient T is the sensitive quantity.

**Consequences.** Proposition 4 is a correct implication with a false hypothesis. Section 8(i) of the file ("(S), which gives Conjecture X"), the abstract, the claim ledger ("Inequality (S): open"), Section 7 ("no violation") and the last sentence of Section 11 must be corrected. The variant in Section 8 (the inequality only along
one well chosen path from 0 to μ) is not refuted. Theorems 1, 2, Corollary 1.1 and Proposition 3 do not use (S).

## 3. Repair (mine): it suffices to have the inequality at the maximizers

**Proposition 4′.** Let K be finite, |K| = n ≥ 1. Suppose that for every M > 0 and every measure μ that maximizes cost_μ(K) among the measures with μ(𝕋) = M (maximizers exist by Proposition 3(d)), the minimizer v = v_{μ,K} satisfies

    (S_max)  max_𝕋|v|² ≤ Ψ_n(‖v‖²).

Then cost_μ(K) ≤ D(μ(𝕋),n) for every finite positive measure μ. If (S_max) holds for all K, then Conjecture X holds.

*Proof.* For a probability measure μ̄ and s ≥ 0 let g(s,μ̄) = 2(∫|v_{sμ̄,K}|²dμ̄ − cost_{sμ̄}(K)²); by Proposition 3(c) this is ∂_s cost_{sμ̄}(K)². By Section 5 of the file, cost² and the coefficients of v are rational functions, with denominators ≥ 1, of the numbers sμ̄^(q), |q| ≤ max K, and ‖x‖² ≥ e^{−2s|K|}; so g and
cost² are continuous on [0,∞)×P(𝕋) (weak-∗ topology), and c(M) := max{cost_μ(K)² : μ(𝕋) = M} is continuous with c(0) = 1. Let M > 0 and let Mμ̄ be a maximizer. For 0 < h < M

    c(M−h) ≥ cost_{(M−h)μ̄}(K)² = c(M) − ∫_{M−h}^M g(s,μ̄)ds ≥ c(M) − h(g(M,μ̄) + ω(h)),

where ω is the modulus of continuity of g in s on the compact set [0,M]×P(𝕋). By Proposition 3(d), |v|² = max_𝕋|v|² on supp μ̄, so g(M,μ̄) = 2(max|v|² − c(M)) ≤ 2(Ψ_n(c(M)) − c(M)) = f(c(M)). Hence limsup_{h↓0}(c(M)−c(M−h))/h ≤ f(c(M)). On an interval (a,M_1] where c > 1 and c(a) = 1, the continuous function Γ∘c
(Γ = d^{−1}, Γ′ = 1/f, as in Section 6 of the file) has upper left Dini derivative at most 1, so Γ(c(M_1)) ≤ M_1 − a ≤ M_1, that is, c(M_1) ≤ D(M_1,n)². ∎

The measures of Section 2 are not maximizers, so they do not contradict (S_max). *Numerical evidence* (`maximizers.cpp`, `one_head.cpp`; not a proof): for all heads K ⊂ {1,…,9} with 2 ≤ |K| ≤ 4 that are not of the form d{1,…,n} and M ≤ 16, the best measures found satisfy T < 1 once the search has converged; T tends to 1 only as M → 0. (Three
values above 1 came from starts that had stopped at local maxima; with more starts they disappear, for example K = {2,8,9}: T ≤ 0.32 for 8 ≤ M ≤ 18.) (S_max) is stronger than Conjecture X in form, and it is as open.

## 4. The proofs, line by line (own derivations)

**Conventions.** Herglotz: ∫(ζ+z)/(ζ−z)dμ = μ(𝕋)+2Σ_{q≥1}μ̂(q)z^q, so |δ_μ| = exp(μ(𝕋)−P[μ]) ≤ e^{μ(𝕋)}, δ_μ(0) = 1. The set of admissible v is a nonempty closed affine subspace of H² (it contains (1/δ_μ)_{≤max K}); so the minimizer exists and is unique, for every finite measure. Correct.

**Theorem 1.** (1) Shrinking F to measure 1−β weakens the hypothesis and leaves the conclusion; correct. (2) Ω(0) = ρ^{−(1−β)}; log|Ω/Ω(0)| = lβ − lχ_E = log|δ_μ| a.e.; both functions are outer and positive at 0, so Ω/Ω(0) = δ_μ. Correct. (3) K = {k ∈ {1,…,N}: ĥ(N−k) ≠ 0} has at most n elements, as N−k runs through 0,…,N−1; h·δ_μv ∈ H¹; its N-th
coefficient is Σ_{k≤N}(δ_μv)^(k)ĥ(N−k) = ĥ(N). Correct. (4) |ĥ(N)| ≤ Ω(0)^{−1}∫|h||Ω||v| ≤ ρ^{1−β}·√2·‖v‖ and e^{Alβ} = ρ^{−Aβ}. Correct; the exponent 1−β−Aβ is positive exactly for A < (1−β)/β. (5) √2c_0e^{Bn} ≤ (√2c_0e^B)^n for n ≥ 1. (6) [SOS, Proposition 8.1(c)] with ν = 1−β ∈ [½,1), C = √2c_0e^B > 1: the hypothesis there is exactly
the inequality of (L*) for all n ≥ 1, N ≥ 0, h, ρ and all F with |F| ≥ ν, and its conclusion is Problem Q with every C_Q > 4log C/((1−ν)ϑ). This is the stated constant. Problem Q is N134 in the form α_f, β_f; the equivalence with the majorants of the source is [SOS, Section 1.2]. Correct. I also checked the inequality numerically with the best h for a given head: the quotient of the two
sides reaches 0.9997, so the duality loses nothing.

**Corollary 1.1.** Re(z/(1−z)) ≤ r/(1−r) on |z| = r, so D(M,n) ≤ r^{−n}e^{2Mr/(1−r)}; r = ¼, β = ½: A = ⅔, B = log 4, Aβ = ⅓, ϑ = ⅙, C = 4√2, and 4log C/(½·⅙) = 48log(4√2) = 83.18…. Correct.

**Theorem 2.** The conditions for k = 1,…,n determine v_{≤n} = φ_{≤n} (triangular system with unit diagonal), and the tail of v is free; correct. Coefficientwise majorization; correct. For a point mass all is equality. (φ need not be in H²; only φ_{≤n} is used.)

**Proposition 3.** (a) ⟨v,C_k⟩ = (δv)^(k), ⟨C_k,C_j⟩ = B_{jk}; v = x/‖x‖²; the row operation B_{jk} − δ̂(j)conj(δ̂(k)) = B_{j−1,k−1} gives det B[{0}∪K] = det B[K−1]; the determinants are products of squared distances ≥ 1, because C_j has leading coefficient 1. Correct. (b) Telescoping, det B[K−1] ≥ 1, B[K+I] ≤ e^{2μ(𝕋)}, cost ≥ 1. Correct. (c) *Smooth case:* the terms with p′ vanish since
p_0′ = 0 and x ⊥ C_j, j ∈ K; ∂_ε(δ̄P) = −ḡδ̄P for fixed P; ⟨ḡy,x⟩ = 0 since ḡ and y have only negative frequencies; Re g = dν/dm − ν(𝕋). Correct. *General case* (atoms, no smoothness): both sides of the integrated formula depend continuously on finitely many Fourier coefficients of μ and ν, uniformly on [0,ε_0], because the denominators are ≥ 1 and ‖x‖² ≥ e^{−2(μ+sν)(𝕋)|K|}.
Correct; positivity of μ+εν is used only for the last bound. (d) Weak-∗ compactness and continuity; the variation ν = μ(I)δ_ξ − χ_Iμ is admissible for 0 ≤ ε ≤ 1 and has positive derivative. Correct. A consequence that is worth adding: if cost > 1, then |v|² is a nonconstant trigonometric polynomial of degree ≤ max K, so a maximizer has at most max K atoms.

**Proposition 4.** Ψ_n is well defined; E_q′ = 2Σ_{p<q}E_p; d′ = f(d); the comparison with Γ = d^{−1} avoids the point s = 1, where f is not Lipschitz. The implication is correct. Its hypothesis is false (Section 2).

*Numerical checks of all formulas* (`structure_checks.py`): (a) relative error 2·10^{−13} in 300 random cases against direct minimization; (b) sum over 56 translates at most 0.97 of the bound; (c) right derivative, error 10^{−8}, also with new atoms and negative parts of ν.

## 5. Attempts to refute Conjecture X

1. **More equality cases than the file says.** Equality holds not only for one atom and K = {1,…,n}, but for K = d{1,…,n} and the measure that has mass M/d at each of the d points ζ with ζ^d = w, for all d ≥ 1 and all M: then δ_μ(z) = δ_{Mδ_w}(z^d), and the minimizer is the one of Theorem 2 at z^d. So the statement "the maximum found is equality, for one atom and K = {1,…,n}" describes only d = 1 (F2). These cases are the natural places for a local
   counterexample. *Second variation* (`hessian_equality.cpp`, masses and positions of the d atoms, d ≤ 8, n ≤ 6, 0.05 ≤ M ≤ 25): all nontrivial eigenvalues are negative. New atoms have a negative first variation, because |v| is maximal only at the d points. So no counterexample near the equality cases.
2. **Small mass: a proof.** For a finite K that is not of the form d{1,…,n} there is m_0(K) > 0 with cost_μ(K) < D(μ(𝕋),|K|) for all μ with 0 < μ(𝕋) ≤ m_0(K). *Proof.* With c_q = μ̄^(q), uniformly in μ̄, cost_{Mμ̄}(K)² = 1 + 4M²Σ_{k∈K}|c_k|² + 8M³𝒯 + O_K(M⁴), 𝒯 = Σ_{j∈K}Σ_{0<q<j}Re(c̄_jc_qc_{j−q})(1_K(q)+1_K(j−q)−1), while
   D(M,n)² = 1 + 4nM² + 4n(n−1)M³ + O(M⁴). If |c_k| = 1 for all k ∈ K, then μ̄ is carried by a coset of the d-th roots of unity, d = gcd K, so c_{j−q} = c_jc̄_q for j ∈ K, and Re(c̄_jc_qc_{j−q}) = |c_q|², which is 1 if d | q. Hence 𝒯 ≤ Σ_{j∈K}(2#(K∩[1,j)) − (j/d−1)) = n(n−1) − Σ_{j∈K}(j/d−1) ≤ n(n−1)/2 − 1, because K ≠ d{1,…,n}. By compactness 𝒯 ≤ n(n−1)/2 − ½
   in a neighbourhood of these μ̄, and outside it Σ_K|c_k|² ≤ n−η. ∎ (The expansion was checked numerically, `small_mass.py`.)
3. **Exhaustive search for small heads** (`enum_small.cpp`, own engine in extended precision, exact gradient): all K ⊂ {1,…,10}, |K| ≤ 4, all atomic measures with at most 10 atoms; 60 starts for each K and each of three sizes of the starting mass (4, 12, 35), maximizing W = t − μ(𝕋), D(t,|K|) = cost_μ(K), with free mass. No W > 0. For |K| = 1, k ≤ 14 and M = 1, 3, 8, 20, 50: no violation.
4. **Larger heads** (`search_large.cpp`): |K| ≤ 12, positions ≤ 30, M ≤ 15, measure and head optimized in turn, structured starts (residue classes, blocks, several scales, nearly dense heads): no violation; results in `search_large.txt`.
5. **Nearly dense heads, one atom** (`dense_with_holes.py`, with the formula cost(K) = min_q‖(φ·(1+Σ_{j∈H}q_jz^j))_{≤N}‖ for K = {1,…,N}∖H): for 1, 2, 3 holes, N ≤ 60, 0.01 ≤ M ≤ 200: always below D. For M much larger than N the gap of K = {1,…,N−2,N} tends to log(N/(N−1)), so the conjecture is nearly attained there, but not exceeded.
6. **The mechanism of Section 2 with several head terms.** For fixed K and M → ∞ the cost grows like M^{|K|} only for measures that are asymptotically symmetric (all of μ̄ near a coset of d-th roots of unity with d | gcd K); at the resonances of Section 2 it grows more slowly. (Heuristic; it explains why the steps in the mass do not lead to a violation.)

I found no counterexample to Conjecture X and consider it plausible.

## 6. Is Conjecture X known, or stronger than a known conjecture?

- **One head term.** S = e^{−μ(𝕋)}δ_μ runs through the zero-free functions in the unit ball of H^∞ with S(0) = e^{−M} > 0. For K = {k} Conjecture X says: if S = Σa_iz^i is analytic, 0 < |S| ≤ 1 in 𝔻, then

      |a_k|² ≤ 4 log²(1/|a_0|) · Σ_{i<k}|a_i|²    for every k ≥ 1,

  with equality for exp(M(z^k−1)/(z^k+1)), for every M. These are the extremal functions of **Krzyż's conjecture** |a_k| ≤ 2/e (there M = 1). I see no implication in either direction: with Σ_{i≤k}|a_i|² ≤ 1 the inequality gives only |a_k| ≤ 2M/(1+4M²)^{1/2}. I did not find it in the literature, and I do not have a proof. The conjecture for all K is therefore a many-term version of a problem of this type; the file should say so.
- **Krzyż's conjecture has just been proved in preprints:** J. Agler, J. E. McCarthy (arXiv:1803.09718; 2021) reduced it to an entropy inequality for polynomials with all zeros on 𝕋 and a statement on the number of atoms; J. Lei, T. Zhang (arXiv:2605.03949, May 2026) proved ∫|p|²log|p|²dm ≥ N(1+log(N/2)), N = ‖p‖²; T. Zhang (arXiv:2612.21364, version 2 of 15 December 2026) proved the statement on the atoms and so the conjecture. See also
  arXiv:2610.23817 (October 2026) on related coefficient functionals. I read the introductions only. The file cites none of this. *Suggestion:* at a maximizer, max|v|² − |v|² = |p|² with a polynomial p that vanishes at all atoms (Proposition 3(d)), which is the starting point of that method; (S_max) for K = {k} is the first case to try.
- **All K, one atom.** With Laguerre functions the case μ = Mδ_1 says ∫_{2M}^∞|1+Σ_{k∈K}p_kL_k(t)|²e^{−t}dt ≥ e^{−2M}D(M,|K|)^{−2}: a Turán-type inequality for sparse Laguerre sums. Dually, Conjecture X says ‖P_+(δ̄_μP)‖ ≥ |P(0)|/D(μ(𝕋),|K|) for polynomials P with frequencies in {0}∪K. Not found in the literature.

**Novelty verdict.** Theorem 1, Corollary 1.1: a reduction, new as formulated, moderate. Theorem 2: Rogosinski's theorem / the majorant principle, as the file says. Proposition 3(a): known (Bondon); (b)–(d) elementary, I found no source. Conjecture X: new as far as I can tell, with the relation to Krzyż's conjecture to be added. Searches: arXiv (14 queries), web; zero-free bounded functions, prediction with missing observations, sparse
polynomials and model spaces, Laguerre sums.

## 7. Required fixes

- **F1.** (S) is false: correct the abstract, the claim ledger, Proposition 4 (say that its hypothesis fails, and give the example K = {3}, masses 21/4 and 11/4 at ±1), Sections 7, 8(i) and 11. If the comparison argument is to be kept, use Proposition 4′ with (S_max).
- **F2.** Section 7: add the equality cases K = d{1,…,n}, mass M/d at the d-th roots of a point.
- **F3.** Section 9: add the relation of the case |K| = 1 to Krzyż's conjecture and the preprints named in Section 6.
- **F4.** Sheet text: use Section 8 below.

None of the fixes concerns Theorem 1, Corollary 1.1, Theorem 2 or Proposition 3.

## 8. Accepted wording for the sheet

```latex
\item[(9)] \emph{A reduction to one extremal inequality} (fifth pass). For a finite positive measure $\mu$ on $\mathbb T$ let
$\delta_\mu=\exp(-2\sum_{q\ge1}\hat\mu(q)z^q)$, $\hat\mu(q)=\int\bar\zeta^q\,d\mu$, and for a finite set $K$ of positive integers let $\mathrm{cost}_\mu(K)$ be the least norm
in $L^2(\mathbb T)$ of a function $v\in H^2$ with $v(0)=1$ such that $\delta_\mu v$ has the coefficient $0$ at all $k\in K$.

(a) If there are $0<\beta\le\frac12$, $B\ge0$, $c_0\ge1$ and $0\le A<(1-\beta)/\beta$ with $\mathrm{cost}_\mu(K)\le c_0e^{B|K|+A\mu(\mathbb T)}$ for all $\mu=l\chi_E\,dm$,
$l>0$, $|E|=\beta$, and all $K$, then the inequality in (4) holds for all $F$ with $|F|\ge1-\beta$, and the problem has a positive answer.

(b) A sharp form is the \emph{conjecture} $\mathrm{cost}_\mu(K)\le D(\mu(\mathbb T),|K|)$, where $D(M,n)^2=\sum_{q\le n}E_q^2$ and $\exp(2Mz/(1-z))=\sum_qE_qz^q$. It is open. It would give a
positive answer to the problem with every constant larger than $48\log(4\sqrt2)\approx83.2$. It holds for $K=\{1,\dots,n\}$, with equality for point masses, and equality also occurs for $K=\{d,2d,\dots,nd\}$ and the measures with equal
masses at the $d$-th roots of a point. For $K=\{k\}$ it says that $|a_k|^2\le4\log^2(1/|a_0|)\sum_{i<k}|a_i|^2$ for zero-free analytic functions $\sum a_iz^i$ bounded by $1$ in the disc, an inequality with the same extremal functions as in
Krzy\.z's conjecture. Numerical searches found no violation.

(c) $\mathrm{cost}_\mu(K)^2=\det B[K]/\det B[K-1]$ with $B_{jk}=\sum_{i\le\min(j,k)}\hat\delta_\mu(j-i)\overline{\hat\delta_\mu(k-i)}$, and $\sum_{i\ge0}\log\mathrm{cost}_\mu(K+i)^2\le2\mu(\mathbb T)|K|$.
```

If a sentence on the comparison argument is wanted, only this one: "The conjecture would follow if, for every $K$ and every measure that maximizes $\mathrm{cost}_\mu(K)$ for given mass, the minimizer $v$ satisfied $\max|v|^2\le\Psi_{|K|}(\|v\|^2)$, where $\Psi_n(\sum_{q\le n}E_q^2)=(\sum_{q\le n}E_q)^2$; for measures that are not maximizers the corresponding inequality is false."
It needs a second reader first (Proposition 4′ is mine).
The status line of the sheet does not change (partial; the problem is open).
