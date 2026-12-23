Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N127, Λ(p)-sets versus uniform log-integrability)

File audited: `targets/lambda-p-log-integrability/constructor_A.md`, md5 `982c6ab3a53153e9356b23691affb3b3` (checked), with `code_A/`. The auditor had not seen the work before. Started 14:08 PT,
Monday 21 December 2026. Read besides: `targets/ROLES.md`, the sheets N127, N129, N132, N233, and `blind_statements_A.md` (statements only). Not read: `AUDIT.md`, `blind_reconstruction_A.md`.
Scripts, outputs and the sheet patch: `code_audit_A/`.

## 1. Verdict

| Item | Verdict |
|---|---|
| Theorem 1 (gluing; both parts, all p > 2 at once, C_p depends only on p) | **VALID** |
| Corollary 1.1 (finite form of both directions, pair by pair) | **VALID** |
| Theorem 2(a) ((c)_p ⇒ Λ(2), with the constant) | **VALID** |
| Theorem 2(b) | **VALID** (immediate from (a)) |
| Theorem 2(c) (conditional on hypothesis (H)) | **VALID** |
| Theorem 3(a) (progressions, exponent 2/p) | **VALID** |
| Theorem 3(b) (Hilbert cubes) | **VALID** |
| Proposition 4 | **VALID** |
| Remark 5 | **VALID WITH FIXES** (F4, one formula, cosmetic) |
| Remark 6 | **VALID WITH FIXES** (F1: one missing argument for sets of integers; F2: missing credit; F3: a doubt that can be removed) |
| Section 9 (sheet text) | **VALID WITH FIXES** (F1, F2, F5, F8); the corrected text is `code_audit_A/n127_sheet.diff` |

I found no fatal error and no gap in a proof. Every inequality in Sections 3–5 was re-derived by hand. The conjecture itself stays open, as the report says.

## 2. Fixes (all minor, with replacement text)

**F1 (Remark 6 and sheet item (5): F_r as a set of integers).** Remark 6 proves "at most 2 points on every progression" and "bounded cube dimension" for progressions and cubes *of ℤ^r*. The sheet text then regards F_r as a
set of integers and says that all conclusions of (3) hold with constants independent of r. In ℤ the two-point statement is false: the interval [0, ΣN_j] contains all of φ(F_r). The conclusion is still true if the N_j grow
fast enough, but this needs an argument that the report does not give. Add at the end of the proof of Remark 6:

> *Progressions and cubes in ℤ.* Let D = 2^{r²} and N_{j+1} > 2D(N₁+…+N_j) for all j. If u ∈ ℤ^r, |u_j| ≤ 2D for all j and φ(u) = 0, then u = 0 (look at the largest j with u_j ≠ 0). (i) Let P ⊂ ℤ be a progression with at
> most D terms, and let φ(m_i) = A+b_iq, i = 1,2,3, be distinct points of P∩φ({0,1}^r), 0 ≤ b_i < D. Then u = (b₃−b₁)(m₂−m₁)−(b₂−b₁)(m₃−m₁) has φ(u) = 0 and |u_j| < 2D, so u = 0 and three distinct points of {0,1}^r lie on a
> line, which is impossible. So |P∩φ(F_r)| ≤ 2. If |P| > D, then |P∩φ(F_r)| ≤ 2^r ≤ 2^{p/2}|P|^{2/p}: for r ≥ p/2 because |P|^{2/p} > 2^{2r²/p} ≥ 2^r, and for r < p/2 because 2^r < 2^{p/2}. (ii) Let H(a;d₁,…,d_k) ⊂ φ(F_r) with nonzero integers d_i and k+2 ≤ 2D. Write
> a = φ(m₀), a+d_i = φ(m_i), a+Σε_id_i = φ(m_ε). Then φ(m₀+Σε_i(m_i−m₀)−m_ε) = 0 with entries of modulus at most k+2, so m_ε = m₀+Σε_i(m_i−m₀), and H is the image of a Hilbert cube of dimension k in F_r. Hence φ(F_r) satisfies the
> conclusions of Theorem 3 for every p > 2 with constants that depend only on p and α.

The sheet patch avoids the point: it states the two properties for progressions of ℤ^r and for F_r ⊂ ℤ^r.

**F2 (missing credit in Remark 6 and Section 7).** The report cites Hare's paper but not its Section 4, which is the direct precedent of Remark 6. Insert in the Hare item of Section 7:

> Hare, Proposition 4.1: "For each p > 8/3 there is an integer d = d(p) and a set E = E(d,p) which contains no parallelepipeds of dimension d but is not a Λ(p) set." E is a random set of integers (n is chosen with probability n^{−α}, the method
> of Erdős and Rényi), and Λ(p) fails because |E∩[1,N]| violates Rudin's Theorem 3.5. Her conclusion: "the notion of parallelepipeds is not strong enough to characterize Λ(p) sets for p > 8/3. The question as to whether or not
> parallelepipeds characterize Λ(p) sets for p ≤ 8/3 remains open." (For 2 < p ≤ 8/3 Bourgain's theorem of 1989 answers it in the negative: a Λ(p')-set, 2 < p' < p, that is not a Λ(p)-set contains no large parallelepipeds.) All these sets violate the
> progression bound. Remark 6 adds that sets can pass the cube test *and* the progression test for every p and still have λ₄ → ∞, and it connects such sets with K_p.

In the verdict list of Section 7 replace "R6: NEW AS FAR AS WE CAN TELL (the ingredients … are standard)" by "R6: a refinement of Hare's Proposition 4.1; the version with both tests and the link with K_p are NEW AS FAR AS WE CAN TELL".

**F3 (Remark 6, context paragraph: "we have not checked that his theorem covers the independent-selection model").** It does. Replace the two sentences from "so one expects" to "used here). If so," by:

> the proof uses independent selectors: for n real functions, orthogonal and bounded by 1, and independent selectors of mean n^{2/q−1}, 2 < q < 4, the best constant K of the selected subsystem satisfies 𝔼K^q ≤ C(q) (H. Jung, B. Langowski,
> A. Ortiz, T. Vu, Expo. Math. 43 (2025), no. 5; arXiv:2504.18533, (3.15)–(3.16)). For n = 2^r and q = 2/α ∈ (2, 2.83) the mean is 2^{−(1−α)r} = δ. Apply this to cos(m·y) and to sin(m·y), m ∈ {0,1}^r. So λ_{2/α}(F_r) is bounded in probability.
> Hence

(The printed statement for complex functions and uniformly chosen subsets, with probability ≥ 1−1/N, is Theorem 1.1 of W. Burstein, A. Iosevich, B. Krause, arXiv:2609.12566, September 2026.)

**F4 (Remark 5).** "|K₄(Λ) − sup{…}| ≤ 1" is ∞−∞ when both sides are infinite. Replace by: "sup{log(‖f‖₂/M(f)) : 0 ≠ f ∈ L²_Λ} ≤ K₄(Λ) ≤ 1 + sup{log(‖f‖₂/M(f)) : 0 ≠ f ∈ L²_Λ}, in [0,∞]". The proof given proves exactly this.

**F5 ("Still open", Sections 6 and 9).** "Both directions for p, q > 2" is too wide. For q > p the implication (b)_p ⇒ (c)_q is *false*, by the report's own Theorem 3(a): by Bourgain's Theorem 1 there are S_n ⊂ {1,…,n} with |S_n| ≥ n^{2/p} and
λ_p(S_n) ≤ C(p), and Theorem 3(a) for q gives K_q(S_n) ≥ c_q n^{q/p−1} → ∞. So Φ_{p,q}(C(p)) = ∞, and Theorem 1 glues the S_n to one Λ(p)-set with K_q = ∞ for all q > p. Replace by: "Still open: (b)_p ⇒ (c)_q and (c)_p ⇒ (b)_q for every pair
2 < q < p; whether (c)_p for some p > 2 implies Λ(q) for some q > 2." (The counterexample for q > p is a sharpness remark that the coordinator may add; it is not in the patch, because it is not among the statements given for blind reconstruction.)

**F6 (Section 7, two quotations).** (a) Fournier's sentence "Every set that is known to be a Λ(2) set is, however, known to be a Λ(4) set too" is from 1987 and is out of date: Bourgain (1989) gives Λ(p)-sets, 2 < p < 4, that are not Λ(4). Add
"(1987; no longer true after Bourgain's theorem)". (b) Hare credits the theorem on parallelepipeds in ℤ to Miheev's paper of 1975 for p = 2 and to that of 1983 for p > 0. The first is `\cite{Mik}` on the sheet, and it is enough here, because
(c)_p gives Λ(2). The patch cites both.

**F7 (cosmetic).** The comments of `code_A/checks.py` use old numbers: "Theorem 4(a)", "Theorem 4(b)", "Lemma 2.3" must read "Theorem 3(a)", "Theorem 3(b)", "(P4)".

**F8 (sheet).** The status line, the disclosure sentence and the audit record were missing. The patch contains them.

## 3. Statements against the sources

* **The conjecture.** (b)_p, (c)_p, the exponent (p−2)/2 and the quantifiers agree with the verbatim text on the sheet. "(i) for all 0 < ε < p−2" is the same as "all pairs 2 < q < p".
* **[N93, Theorem 1.4].** The sheet of N129 gives Σ|c_k| ≤ (16e/(πμ(E)))^{n−1} sup_E|p| ≤ (14/μ(E))^{n−1} sup_E|p| for n terms with integer frequencies on 𝕋, μ normalized. I confirmed this independently in print: K. Dyakonov's paper arXiv:2301.11162 (Ann. Fenn.
  Math. 48 (2023), 681–690), Lemma 2.1 and the text after it, quotes the theorem for functions with at most n nonzero frequencies, exponent n−1, the Wiener norm Σ|q̂(k)| on the left and c = π/(16e). The version for real frequencies in arXiv:1301.0529, §2.3.1, has
  the same exponent (terms minus one).
* **Rudin, Theorem 3.5** (read): if ‖f‖_q ≤ B‖f‖₂ for E-polynomials, q > 2, then α_E(N) ≤ 4B²N^{2/q}. Same exponent as Theorem 3(a). Definition 1.5 and Theorem 1.4 make "Λ(2)" independent of the lower exponent, so r = 1 is allowed.
* **Hare, Theorem 1.2, Corollary 2.4, Proposition 4.1** (read), **Fournier 1987** (read), **Astashkin 2014, introduction and Example 2** (read): quoted correctly, except for F2 and F6.

## 4. Hand check, step by step

1. **(P1), (P2).** Correct. In (P2) the integrand converges in [0,∞] at almost every point of the subsequence, also where f = 0, so Fatou applies. K_p(Λ) ≥ log^s 2 > 0 for Λ ≠ ∅.
2. **(★).** P has N ≤ M+1 terms including the constant, so the exponent N−1 ≤ M is right; 14/μ(E) ≥ 1 allows the exponent M. A² omits the constant term, which only weakens the left side.
3. **(P4).** w″ = −(1+1/(4u²))w, 𝓔' = −w'²q'/q² ≥ 0, 𝓔 → 2/π: correct. (ii): 1−u²/4+u⁴/64 ≤ 1−15u²/64 on [0,1], and (2/π)^{1/2} = 0.7979 < 0.8187 = e^{−1/5}.
4. **(P5), (P6).** Correct. In (P6) a+bm'+cn' ≠ 0 for |a|,|b|,|c| ≤ R, (a,b,c) ≠ 0, uses m' > R(1+n') and n' > R only. The order "first R, then n', then m'" is respected everywhere.
5. **Lemma A.** (iii) ‖v‖_∞+‖g‖_∞ ≤ BA: correct. (i) The frequencies of v+e^{im'x}g(n'x) are distinct and positive because m' > max 𝓛 and F ⊂ {0,1,…}, so (★) applies with M = |𝓛|+|F|; the bound for the torus integral follows from (P6) for one function. (ii) After
   scaling to A = 1 the three ranges t ≤ t₀, t ≥ t₁, t₀ ≤ t ≤ t₁ cover (0,∞), and t₀ < 1/2 < 2 < t₁. In the middle range |w| is bounded by (iii), the parameter set is compact in a finite-dimensional space, and its image in C(𝕋³) is compact. So R depends on
   (𝓛,F,δ) only: not on v, g, w, t, p. For fixed (v,g,t) both integrals are Lipschitz in w, so e(W_j) is measurable and 𝔼e_j makes sense. The lemma is used for each fixed value of w, which is what it gives.
6. **Lemma B.** Inversion constant: k̂ = (2π)²ψ∗ψ, so ℙ(|Z| ≤ r) ≤ κ₀^{−1}(π/4)r²∫_{|ξ|≤1/r}|Φ|. Case 1: ∫_{|ξ|≤1/r}|ξ|^{−1/2}dξ = (4π/3)r^{−3/2}, total ≤ Cr^{1/2}c^{−1/2} ≤ Cr^{1/4}. Case 2: min(u²,1) ≥ ru² for u < r^{−1/2}, r ≤ 1. Correct. The exponent 1/4 is not sharp, and it need not be.
7. **Lemma C.** (a) Minkowski in L^{p/2} needs p ≥ 2: fine. (b) If G² < r, the indices with |h_i|² ≥ 2r carry weight < 1/2; Markov then gives the factor 2. {|h_i| < √2e^{−u/2}} = {2log(√2/|h_i|) > u}. Correct; the constant depends on s only.
8. **Telescoping (4.2).** With W_{j−1} = e^{iφ_j}g_j(y_j)+W_j, T_{j−1} and T_j are averages over W_j of exactly the two integrals of Lemma A with v = Σ_{i<j}f_i ∈ L²_{Λ_{<j}}, g = g_j, n = n_j, m = m_j, A = A_j. The blocks after j are already constants, the blocks before j are the slow part.
   Correct. If A_j = 0 the two terms coincide.
9. **Theorem 1(1).** For t = R/2 ≥ 2B_j the error lives on |W_j| ≥ R/4; for t < 2B_j one has M_j > R²/32 and δ_j ≤ 2^{−j}e^{−R²/32}. The integral against pR^{p−1}dR is right, and λ ≥ 1 absorbs the constant.
10. **Theorem 1(2), Case 1.** (2t^{1/2})^{1/M_j} = e^{−ℓ²/M_j} ≤ e^{−ℓ} for M_j ≤ ℓ, and M_j ≥ j leaves at most ℓ such j. **Case 2.** A_j < t^{1/2} ≤ 1/2, so j < N and σ_j² > 3/4. For M_j ≤ t^{−1/2}: B_jA_j ≤ 2^{1/2}t^{1/4}, 2t ≤ 0.7072t^{1/4}, sum 2.122t^{1/4}, divided by σ_j
    at most 2.46t^{1/4} ≤ 3t^{1/4}. Correct. The integration against d(log^s(1/t)) converges for every s > 0, and the sum over j costs only Σδ_j ≤ 1. So C_p depends on p only: the number of blocks, the sizes |F_j| and the coefficients do not enter.
11. **Corollary 1.1.** Both directions and the quantifier "for every C" are right; Theorem 1 is used with sup λ_p(F_j) ≤ C and K_q(F_j) ≥ j (and conversely), and only the trivial lower bound is needed for the unbounded constant.
12. **Theorem 2.** (a) Chebyshev with 2K gives measure ≥ 1/2. (c) The negation with q = 2+1/n, C' = n is right; one set Λ has K_p(Λ) ≤ C_p(1+C); (H) gives q > 2 with λ_q(F_n) ≤ D for all n; interpolation between 2 and q gives the contradiction.
13. **Theorem 3(a).** m−1 conditions, m unknowns; |G^{(m−1)}| ≤ (N−1)^{m−1}m^{1/2} even without Bernstein; (m−1)! ≥ ((m−1)/e)^{m−1}; θ₀ ≤ e^{−2} because m ≤ N; m−1 ≥ log m. Final constants right, 2^{2s/p} ≤ 2.
14. **Theorem 3(b).** ∫log|1+e^{iθ}| = 0, second moment π²/12; Σr(h)² ≥ 2^k also with repeated sums; ∫Z² ≤ (1+(π²/12)(2/log 2)²)L² = 7.85L². For s < 1 the Hölder exponents 2−s and (2−s)/(1−s) are conjugate, and L^{2−s}(8L²)^{s−1} = 8^{s−1}L^s ≥ L^s/8. Correct.
    For d₁ = … = d_k the cube is a progression with k+1 terms, and 3(b) then agrees with 3(a) (length ≤ C·K^{2/(p−2)}).
15. **Proposition 4.** 𝔼b_k² = 2+2^{1−k}; orthonormality from 𝔼z_k = 0 and independence; G ≥ 3^{−1/2} because b_k ≥ 1; closed span by Fatou; ‖ψ_k‖_q^q ≥ 3^{−q/2}2^{k(q−2)}. Correct.
16. **Remark 6(a).** Orbits under m_j ↦ 1−m_j give the same degree for all points; the counts 2^{#{x_i≠y_i}} and 2^{#{x_i=y_i}} are right; 12, 4·24 = 96 and the exponents 7, 6, 4 of δ are right; the three terms tend to 0 for α > 0.7075. **(b)** correct. **Transfer of λ_q and K_p:** correct; (★)
    controls the part {|f| < τ} uniformly over the unit sphere.
17. **Consequence for direction (ii).** If ℙ(K_p(F_r) ≤ C) ↛ 0, then for infinitely many r one realization has K_p ≤ C and λ₄ large; so Ψ_{p,4}(C+1) = ∞ and Corollary 1.1(b) applies. Correct.

## 5. Computer checks (evidence only; own code)

* `block_model.py`: Theorem 1(2) on 18 glued examples (6 families, s = 1/2, 1, 2): glued/(1+sup_j K(F_j)) ≤ 0.982. Lemma C(b) for up to 40 independent blocks: ratio ≤ 0.945. (3.1) holds on all samples.
  *An error of mine, corrected:* in a first version the optimizer returned points worse than its start near the logarithmic singularity, and then placed zeros on grid points; the final version keeps only values re-evaluated on a finer, shifted grid.
* `scales.py`: two copies of {0,1}, s = 2, scale factors 9, 30, 100. The excess of the glued value over K({0,1}) is 0.586, 0.231, 0.083. It comes from a double zero in a window of length n/m, and it dies out as Lemma A predicts.
* `telescoping_and_family.py`: T₃, T₂, T₁, T₀ for three blocks, also with small weights in the first or last block: each step is of the size of the Monte Carlo error (0.001) at large scales; the support statement in (4.1) holds pointwise. λ₄(glued)/λ₄(F) ≤ 1.06, below the limit bound
  2^{1/4}. Samples of F_r up to r = 12: size, energy and cube dimension as claimed.
* `lemma_checks.py`: (★) (largest quotient 0.064), (P4), Lemma B (largest value of ℙ(|Z| ≤ r)(G/r)^{1/4} is 1), Lemma A, Theorem 3(a) and (b) (repeated and negative d_i, s from 0.1 to 3), Proposition 4.
* `remark6_counts.py`: exact enumeration for r ≤ 5: E = 6^r, |𝒬| = 6^r−2·4^r+2^r, equal degrees, all three pair counts below their bounds; cubes ≤ (2k+2)^r; no three collinear points; short progressions of ℤ meet φ({0,1}^r) in at most two points and the long interval contains it (F1).

## 6. Novelty

**The Λ(2)-set problem is open; the wording of Theorem 2 can stay.** Exact statements:
* Rudin 1960, introduction: "no set is known to be of type Λ(2) which is not also of type Λ(4); in view of 5.3, Λ(2) certainly deserves further study."
* J.-P. Kahane, in *Remembering Walter Rudin (1921–2010)*, Notices Amer. Math. Soc. 60 (2013), no. 3, 295 ff.: "The situation for p = 2 is not yet settled."
* Astashkin 2014, introduction: "the question whether any Λ(2)-set is a Λ(q)-set for some q > 2 remains still open (the so-called Λ(2)-set problem)."
* H. and M. Queffélec 2019, §3.2.1: "Whether there exist "true" Λ(2)-sets is an open question".
* 2024–2026: Astashkin–Semenov (Sb. Math. 215 (2024), no. 3, 291–307, on Λ(2)-spaces), the exposition arXiv:2504.18533 (2025) and arXiv:2609.12566 (September 2026) treat other questions or p > 2 only. I found no paper, preprint or announcement that claims a solution for p = 2.

Searches on 21 December 2026: web searches on the Λ(2)-set problem (five formulations, with 2024–2026), log-integrability and Λ(p)-sets, Nazarov's note and its citations, Mahler measure against the L² norm for thin spectra, finite reductions and gluing for Λ(p)-sets, random subsets of the cube and Λ(4);
arXiv listings for Λ(p)-sets, Rudin, Sidon and thin sets, log-integrability, and by author. The arXiv index handles "Λ(2)" badly, so this part is weak evidence.

| Claim | Novelty |
|---|---|
| T1(1) | standard device (Rudin's proof of his Theorem 4.8 already takes a union of stretched copies; Littlewood–Paley) |
| T1(2), C1.1 | NEW AS FAR AS WE CAN TELL. Inside the project, Theorem 1.1 of the N132 paper also glues finite configurations, but there the preserved property is R(Λ) ≤ R; an upper bound for K_p of the glued set is new |
| T2a | elementary; not found stated |
| T2b, T2c | NEW AS FAR AS WE CAN TELL |
| T3a | KNOWN IN SUBSTANCE (Mandelbrojt's theorem on the sheet, (c) ⇒ (a) with α = 2/p, and dilations) |
| T3b | NEW AS FAR AS WE CAN TELL in this form (repeated sums, bound polynomial in K_p). For distinct sums a qualitative version follows from T2a and Miheev 1975 |
| P4 | variant of Astashkin's Example 2 |
| R5 | elementary |
| R6 | refinement of Hare 1988, Proposition 4.1, and of Bourgain's examples (see F2); both tests at once and the link with K_p are NEW AS FAR AS WE CAN TELL. The test λ₄(F)⁴ ≥ E(F)/\|F\|² is standard (for the Walsh system, Kirshner–Samorodnitsky, arXiv:1801.08507, Proposition 1.1: it is sharp up to O(log³\|A\|) after passing to subsets) |

**Not checked:** the printed texts of [N92], [N93], of Miheev and of Mandelbrojt (used through the sheets, Hare's paper and the 2023 quotation above); Bourgain's proof.

## 7. Sheet patch

`code_audit_A/n127_sheet.diff`, against `problem.tex` with md5 `e77d348e85a73c0a00cbbbefa9d9cdfa`; apply with `patch -p1` from the repository root. Tested on a copy in /tmp: it applies cleanly; three runs of pdflatex, no errors, no undefined references, no overfull boxes; 5 pages, all pages
inspected. The new section has about 1.1 pages; the disclosure sentence and the audit record occur once each. The status line presupposes that the blind reconstruction also ends with VALID; apply the patch only then.
