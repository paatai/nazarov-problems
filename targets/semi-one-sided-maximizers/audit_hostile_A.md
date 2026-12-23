Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N134; the extremal cost as an integral over the maximizing measures)

Audited file: `targets/semi-one-sided-maximizers/constructor_A.md`, md5 `294025f1d9096a32c4ebd4f546150f43` (unchanged during the audit).
Rules: `/tmp/work/RULES_AUDIT2.md`. Started 11:44 PT, first version 12:00 PT, final version 12:15 PT, 22 December 2026. No `blind_*` file of the target was opened before this version was finished. Own code and outputs: `code_audit_A/`. Notation as in the file. "[S5]", "[S5b]" are the reports A and A2 of `targets/semi-one-sided-5`; "audit A", "audit A2" are the hostile audits there.

## 1. Verdicts

| claim | verdict |
|---|---|
| Lemma 3.1 (differential of e^{2μ(𝕋)}cost²) | **VALID** |
| Lemma 3.2 (Danskin) | **VALID** |
| Theorem 1 (a), (b) | **VALID** |
| Proposition 2 | **VALID** |
| Corollary 3 (i), (ii), (iii) | **VALID**; the hypotheses can be weakened (Section 3) |
| Proposition 4 (dilation identity) | **VALID**, for every finite positive measure |
| Corollary 5 (i), (ii), last bound | **VALID** |
| Section 5 (numerics) | the bounds quoted there are confirmed, but at least 10 of the 96 measures of the survey are **not maximizers** (Section 4) |
| Missing lemma (U), inequality (V), Conjecture X, N134 | open; not refuted |

No fatal and no major error. The required fixes (Section 6) concern credits, the numerics and the sheet text, not a proof.

## 2. The proofs, line by line (own derivations)

**Lemma 3.1.** B[J] is the Gram matrix of polynomials C_j of degree j with leading coefficient 1, for arbitrary complex values of the parameters; so det B[J] ≥ 1 on all of ℂ^N, and the row operation behind det B[{0}∪K] = det B[K−1] needs only B_{00} = 1. So Φ and the coefficients of v are rational with denominators ≥ 1. The factor e^{2μ(𝕋)} removes the term −ν(𝕋): for ν ≥ 0 the right derivative is e^{2μ(𝕋)}(2ν(𝕋)‖v‖²+2∫|v|²dν−2ν(𝕋)‖v‖²). Linearity of the differential gives all real ν. **Sign:** adding mass anywhere never lowers e^{2μ(𝕋)}cost², at the rate 2e^{2μ(𝕋)}|v|² at the point; moving mass from ζ to ξ gives 2e^{2μ(𝕋)}(|v(ξ)|²−|v(ζ)|²). For cost² itself the rate is 2(|v|²−‖v‖²), which can be negative. Correct. Checked for directions with new atoms and negative parts: relative error 2·10^{−23} (`checks_A.py`).

**Lemma 3.2.** The three steps (Lipschitz constant uniform in x; lower bound with a fixed x ∈ X_s; upper bound with x_i ∈ X_{s+η_i}, the mean value theorem and compactness) are complete. No uniqueness of the maximizer is used. The left derivative is the right derivative of t ↦ h(s−t), with max turned into min. Correct.

**Theorem 1.** The choice set X (probability measures) does not depend on M, and f(μ̄,M) depends on μ̄ only through finitely many Fourier coefficients; so f and ∂_Mf are continuous on X×[0,∞), also at M = 0. *M = 0:* 𝓜_K(0) = {0}, v = 1, V = 1, and m_K′(0+) = 2 = 2V². *The support:* |v| = V on supp μ for a maximizer, and V ≥ |v(0)| = 1; so v never vanishes on the support, and ∫|v|²dμ̄ = V². (b) needs only that a locally Lipschitz function is the integral of its a.e. derivative, and that V_K^+ is measurable. The second formula uses that cost² has the same value e^{−2M}m_K(M) at all maximizers. Correct. Test: for K = {k} with the k-periodic measure, exp(2∫_0^M4t/(1+4t²)dt) = 1+4M².

**Proposition 2.** cost_{μ_k}({k})² = 1+4M², and enlarging K does not lower the cost; so cost² ≥ 1+4M² > 1 for every maximizer and every M > 0, hence v ≠ 1. If |v| is constant on 𝕋, then v is a monomial, so v = 1. So V²−|v|² = |h|² with h ≠ 0 a polynomial of degree ≤ N, which has at most N zeros. Correct; at most N atoms, all at maximum points of |v|.

**Corollary 3.** (i) e^{2M}D(M,n)² = 1+2∫_0^Me^{2t}Λ(t,n)²dt; the equivalence is for fixed K and all M. (ii) c_1²e^{2Bn}(e^{2(1+A)M}−1)e^{−2M}/(1+A) ≤ c_1²e^{2Bn+2AM}; β = 1/(2(1+A)), Aβ < ½ ≤ 1−β. (iii) n^{1−ε}M^ε ≤ (1−ε)n+εM; β = 1/(4C), Aβ = (2C−1)/(4C) < ½. [S5, Theorem 1] then applies, because the cost bound holds for all measures. Correct; also checked for 300 random parameter sets.

**Proposition 4.** For q ≥ 0 the index q+i in y_{q+i} is ≥ 1, so y = x̂ there; the term with P̂(0) has the factor j = 0; Σ_{j∈K}jP̂(j)⟨C_j,x⟩ = 0. The second proof (dilation) gives the same: μ_r = P_r∗μ, δ_{μ_r}(z) = δ_μ(rz), so cost_{μ_r}² = minΣr^{2q}|û(q)|², with derivative 2Σq|v̂(q)|² at r = 1, while the first variation in the direction with Fourier coefficients |q|μ̂(q), a direction of mass 0, is 2∫|D|(|v|²)dμ. Correct. Checked for 60 random measures: 2·10^{−36}.

**Corollary 5.** (i) The integral for |D| is absolutely convergent at a maximum point. (ii) The bathtub step compares ∫_I(V²−g)w ≥ w(πη)∫_I(V²−g) = w(πη)∫_{I^c}g ≥ ∫_{I^c}gw; both sides are finite, although w is not integrable at 0. ∫_{I^c}w dm = π^{−1}cot(πη/2). For U ≥ 2, cot(π/(2U)) ≥ U/2. Correct. For K = {k}, M = ½ one has U = 2, so the constant 2 in (ii) cannot be lowered.

## 3. Weaker hypotheses in Corollary 3 (mine; short proof)

*For all but countably many M all maximizers of mass M have the same V.* Indeed ∂_M²f is bounded on X×[0,S], so m_K(M)+C_SM² is a maximum of convex functions on [0,S], hence convex, and its one-sided derivatives differ at most on a countable set. So in Theorem 1(b) V_K^+(t) may be replaced by V(μ_t) for any choice of μ_t ∈ 𝓜_K(t), and in Corollary 3 (i)–(iii) it is enough that **for almost every mass at least one maximizer** satisfies the bound. In this form Corollary 3(i) contains Proposition 6′ of audit A2.

## 4. Numerics

1. **The survey.** I treated the 96 cases of `code_A/survey.txt` again with my own engine and more starts (`recheck_survey.cpp`, 250 291 maximizations). In 10 cases I found a measure of the same mass with **larger** cost: {2,3,4,5}, M = 4; {5,6,7,8}, M = ½, 1, 2, 4; {1,12}, M = 2; {1,3,5,9,10}, M = 4; {5,16,20,21}, M = 4; {2,6,7,8,9}, M = 2; {2,7,9}, M = 4. Three of them are verified with 40 digits (`witness_check.py`): cost² = 10385.06 against 7109.16 for {2,3,4,5}, M = 4; 9.8341 against 6.3933 for {5,6,7,8}, M = 1; 342.42 against 199.86 for {5,16,20,21}, M = 4. So the values of U and V in these lines do not belong to maximizers. At my better measures the two bounds hold as well; the largest value of U/(1+(n/M)^{1/2}) stays 1.0886. (In 2 cases my search found less than the survey, so it is not perfect either.)
2. **Theorem 1(b) as a test of a search.** For true maximizers log c(M_2)−log c(M_1) = 2∫(U−1). I recommend this check; `curve.cpp` uses it. It fails visibly when the search has stopped at local maxima.
3. **Attempts to refute (V) and (U)** (`maxi_survey.cpp`, `curve.cpp`, `heavy_comb.cpp`; masses 0.25–6): all K ⊂ {1,…,20} with |K| = 2 and all K ⊂ {1,…,11} with |K| = 3 that are not of the form d{1,…,n} (342 heads); 135 random K with |K| ≤ 6, max K ≤ 16; {1,k} with k ≤ 40; clusters {k,k+1}, k ≤ 24, longer clusters, mixed scales, and nearly dense heads with up to 11 elements on fine grids of masses. At the best measures found there is no violation of (V), of Conjecture X, or of U ≤ 1.1(1+(n/M)^{1/2}). For far clusters U is smaller than for clusters near 0.
   *Large values of U came only from searches that had not converged.* Examples: K = {16,20}, M = ¼ (V/Λ = 1.003; the better measure has 0.74); K = {1,31}, M = 4 (U = 11.4 with log cost−log D = −1.43; the best measure has −1.031 and U = 1.43). For K = {1,k} with k ≥ 20 and M ≥ 2 one needs starts with one heavy atom (about half of the mass) and a comb of about k atoms.
4. **The "critical points with larger U" of the file are not critical points.** For K = {1,26,28,29}, M = 4 (U = 3.37 and "a better one" with U = 2.20 in the file) I found log cost−log D = −3.335 with U = 1.40; three runs of the search of the file gave −4.10 to −4.16 with U between 2.9 and 4.4, and there |v| on the support varies between 0.54 and 1 times max|v|, so the first order conditions fail. **At points that satisfy the first order conditions U was never large:** 123 666 converged points for 79 random heads (|K| ≤ 5, max K ≤ 18, ¼ ≤ M ≤ 8) have U ≤ 1.006(1+(n/M)^{1/2}) (`critical.cpp`, `critical_loop.py`; |v| = max|v| on the support up to 10^{−7}). So (U) may be true for *every* measure with |v_{μ,K}| = max_𝕋|v_{μ,K}| on supp μ. This is a cleaner form of the missing lemma, and Proposition 4, Corollary 5 and no. 2 of Section 5 below use nothing else.

## 5. Remarks on the missing lemma (U) (mine)

1. *The exponent ½ in (U) cannot be lowered.* The file says that numerics suggest it; it follows from Theorem 1. For K = {1,…,n} and M = 1, U ≤ C(1+n^s) with s < ½ would give log D(1,n)² ≤ 2C+2Cn^s/(1−s). But D(1,n) ≥ E_n(1) = Σ_j\binom{n−1}{j−1}2^j/j! ≥ e^{c√n} (take j = ⌊√n⌋). *The constant:* for these heads U/(1+(n/M)^{1/2}) tends to √2 as n/M → ∞ (numerically: 1.40 for n = 1000, M = 0.1). So C ≥ √2 in (U), and the number 1.09 of the survey only reflects |K| ≤ 5.
2. **Many separated atoms (proposition, needs a second reader).** *Let μ be a maximizer of positive mass, N = max K. If supp μ contains J points with mutual distances at least δ (arc length divided by 2π), then U(μ) ≤ (N+δ^{−1})/J. So the support is contained in at most 2N/U(μ) arcs of length 2/N.* *Proof.* |v| = V at these points, and v has N+1 coefficients; the large sieve inequality (Montgomery, Vaughan, Mathematika 20 (1973), 119–134) gives JV² = Σ|v(ζ_j)|² ≤ (N+δ^{−1})‖v‖². For the second claim take a maximal set of points of the support with mutual distances ≥ 1/N. ∎ For K = {k} and the k-periodic measure this is U ≤ 2. So (U) could fail only for maximizers whose atoms lie in few clusters: if U ≥ A(1+(n/M)^{1/2}), then at most 2N/A arcs of length 2/N carry μ. For the extremal functions in Krzyż's problem a lower bound cn for the number of atoms is known (S. F. MacDonald, arXiv:2605.08411); a result of this type for the present problem would be useful.
3. *(V) holds for small mass:* for every K there is m_1(K) > 0 such that every maximizer of mass 0 < M ≤ m_1(K) satisfies V ≤ Λ(M,|K|). For K = d{1,…,n} maximizers have V = Λ. For the other K use the expansion of audit A, Section 5, no. 2: V² = 1+4MS+4M²S+12M²𝒯+O(M³) with S = Σ_{k∈K}|c_k|² ≤ n, and 𝒯 ≤ n(n−1)/2−½ near the maximizers of small mass, while Λ² has S = n and 𝒯 = n(n−1)/2.
4. *Two more identities* (`extras.py`): with v = Σ_{j∈{0}∪K}q_jC_j, ∫zv′dμ = −½Σ_{k∈K}kq_k·conj(δ̂_μ(k)) and Σ_{k∈K}q_k·conj(δ̂_μ(k)) = 1−cost². For K = {k}: ∫Re(zv′)dμ = (k/2)(cost²−1), hence V ≥ (cost²−1)/(2M) at maximizers.

## 6. Required fixes

- **F1.** Say that (Z′) of [S5b] is **false** for general measures (audit A2: K = {600}, M = 4), as is (S). So the restriction to maximizers in Corollary 3(i) is necessary, not only convenient. The file (status paragraph, Corollary 3) reads as if (Z′) were open.
- **F2 (credit).** Already in the record of `semi-one-sided-5`: it is enough to look at maximizers (audit A, Proposition 4′; blind reconstruction A, Proposition 8; audit A2, Proposition 6′; sheet, item (9)(d)); at most max K atoms (audit A, Section 4(d); blind reconstruction A, 8.3(c)); cost² ≥ 1+4M² for the maximum (blind reconstruction A, 8.2). The analogue of Proposition 2 for the coefficient |a_n| is due to J. A. Hummel, S. Scheinberg and L. Zalcman, J. Anal. Math. 31 (1977), 169–190. Maximizers are the "least favourable" (or "most indeterministic") spectral densities of robust prediction theory: J. Franke, Z. Wahrsch. verw. Gebiete 68 (1985), 337–364; for missing observations M. Moklyachuk and coauthors (e.g. Stat. Optim. Inf. Comput. 3 (2015), no. 3). There the directional derivative of the prediction error is used in the same way; I found no formula like Theorem 1(b) there (abstracts and introductions read).
- **F3.** Ledger, "for K = {k} the maximal cost² is 1+4M²  [numerical]": proved for k ≤ 2 (`semi-one-sided-5`, both reports) and, with one reader so far, for k ≤ 7 (audit A, Proposition A).
- **F4.** Section 5: mark the 10 cases of Section 4, no. 1, or recompute them; correct "A warning" (Section 4, no. 4: the points with large U are not critical points).
- **F5.** Sheet text: use Section 8. The number (10) is taken, and part of the proposed text is on the sheet already.

*Optional:* the weaker hypotheses of Section 3; Section 5, no. 1.

## 7. Novelty

Theorem 1: an application of Danskin's theorem to this extremal problem; the exact formula is new for this problem as far as I can tell; low to moderate. Corollary 3(iii): new, simple. Proposition 4 and Corollary 5: new as far as I can tell; the identity is of virial type and elementary. Proposition 2: known in this project (F2). Searches (22 December 2026): web (3), OpenAlex and Crossref queries on least favourable spectral measures, prediction with missing observations, extremal problems for zero-free functions, identities for dilated measures.

## 8. Accepted wording for the sheet

```latex
\item[(11)] \emph{The largest cost as an integral} (seventh pass). In the notation of (9), let $K\ne\emptyset$ and $N=\max K$. For $t>0$ let $\mu_t$ be a measure
with the largest cost among those of mass $t$, $v_t=v_{\mu_t,K}$, and $U_K(t)=\max_{\mathbb T}|v_t|^2/\|v_t\|_2^2$.

(a) For all but countably many $t$ the number $U_K(t)$ does not depend on the choice of $\mu_t$, and for every $M\ge0$
\[
\max_{\mu(\mathbb T)=M}\mathrm{cost}_\mu(K)^2=\exp\Bigl(2\int_0^M\bigl(U_K(t)-1\bigr)\,dt\Bigr).
\]
Every $\mu_t$ is a sum of at most $N$ point masses, placed at points where $|v_t|$ is maximal.

(b) So the problem has a positive answer if there are $C\ge1$ and $\varepsilon\in(0,1]$ with $U_K(t)\le C(1+(|K|/t)^{1-\varepsilon})$ for all $K$ and almost all $t>0$.
This is open. For $K=\{1,\dots,n\}$ it holds with $\varepsilon=\frac12$ and with no larger $\varepsilon$.

(c) For every finite positive measure $\mu$ and $v=v_{\mu,K}$, $\int_{\mathbb T}|D|(|v|^2)\,d\mu=\sum_{q\ge0}q|\hat v(q)|^2$, where $|D|$ multiplies the $q$-th Fourier
coefficient by $|q|$. It follows that $U_K(t)\le\max\bigl(2,(2\pi N/t)^{1/2}\bigr)$. This is the bound in (b) with $N$ in place of $|K|$, and it is not enough.

\emph{Limits.} No new case of the problem follows from (11).
```

The statement on K = {1,…,n} in (b) follows from (c), because N = n there; that no larger ε is possible is Section 5, no. 1. The status of N134 does not change (partial).
