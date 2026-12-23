Curated by Paata Ivanisvili

# Hostile audit S — one Λ(4)-set for all q > 4 (N127; Theorem A1 of Appendix A of `paper/log-integrability-spectra/AUDIT_paper_2.md`)

21 December 2026, Pacific time; start 17:23, first version 17:38, final version 17:43. `blind_reconstruction_S.md` was not opened.

- Audited file: `AUDIT_paper_2.md`, md5 247493ebda7f09d0bdca309c91898f92, Appendix A (Theorem A1, Proposition A2, Remarks).
- Used with it: `main.tex`, md5 dafbf8d8b7fe8e1bc71d74091c2ec3ef (Sections 4, 6, 7); `constructor_A.md`; the sheet N127, md5 35d3dcce6a49b0fcd110d222aafde04e.

## 1. Verdict: VALID WITH FIXES (fatal 0, major 0; five minor fixes, all specified in Section 3)

There is one Λ(4)-set of positive integers that satisfies (1.4), hence K_p < ∞ for every p > 2, and is not a Λ(q)-set for any q > 4. I found no gap that matters. The corrected proof with all details is in `supplement_S.md`.

| Step | Verdict | What was done |
|---|---|---|
| Preliminaries: λ_s({0,1}^r) = c(s)^r, c(4)⁴ = 3/2 | VALID | re-derived; Γ-formula against quadrature |
| Step 1 (duality, splitting of h) | VALID | re-derived |
| Step 2 (Talagrand's theorem) | VALID after fixes 1, 2 | source opened; every hypothesis checked, Section 2 below |
| The window 0.53064 < β < 0.58599 | VALID | recomputed with 40 digits: 0.530639062… < β < 0.585994446…; closed form below |
| Step 3 (Giné–Zinn, contraction) | VALID | re-derived with explicit constants |
| Step 4 (close pairs) | VALID | re-derived; H(1/25) = 0.242292 < 0.292481 |
| Step 5 (λ_q → ∞ for all q > 4) | VALID after fix 4 | re-derived; test function also checked numerically |
| Gluing; Λ(4); "all q > 4 at once" | VALID after fix 5 | re-derived; the identity for ‖f‖₄ also in exact arithmetic |
| Novelty | main theorem NEW as far as we can tell; the analytic core of Proposition A2 is KNOWN | fix 3: a credit is due |

**The most useful result of the audit** is a second, published route to the hardest point. E λ_4(F)² = O(1) at the density δ = λ_4(B)^{−2} is a special case of Demeter–Jung–Ryou, *Maximal Λ(p)-subsets of manifolds*, Mathematika 71 (2025), no. 3, e70026,
Theorem 5.2(b) (I read the statement in the published version and in arXiv:2411.04248v1, and the proof there). That proof does not use a window for β. So the theorem does not depend on the numerical coincidence on which Appendix A rests, and the two proofs of the main step support each other. The appendix does not mention this paper.

## 2. The suspicious places, one by one

**2.1. [Tal, Theorem 1.3], printed page 276 (page image read; also pp. 274–275, 280–283, and the reductions on pp. 284–299).** Exact statement: 1 < θ ≤ 2, ϱ = θ/(θ−1), vectors x_1,…,x_n in a Banach space X, 𝓕 = {(|x*(x_i)|^ϱ)_i : ‖x*‖ ≤ 1}, τ = sup_𝓕Σf_i; another norm
‖·‖_~ on X, larger than ‖·‖, with ‖x_i‖_~ ≤ 1, which is θ-smooth, that is, ‖x+y‖_~+‖x−y‖_~ ≤ 2+C‖y‖_~^θ for ‖x‖_~ = 1, ‖y‖_~ ≤ 1; independent δ_i ∈ {0,1} with mean **equal to** δ = 1/(τ(log n)^Kn^ε). Conclusion: E sup_𝓕Σδ_if_i ≤ K/ε. K depends only on the constant implicit in the smoothness.

| Question | Answer |
|---|---|
| exponent θ | θ = 2 is allowed, and then ϱ = 2. This is the exponent that one needs for Σ\|ĥ(m)\|². |
| smoothness, uniformity in r | ‖·‖_4 on complex functions is 2-smooth with C = 3 on every probability space: \|x+y\|⁴+\|x−y\|⁴ ≤ 2\|x\|⁴+12\|x\|²\|y\|²+2\|y\|⁴, hence ‖x+y‖+‖x−y‖ ≤ 2(1+3‖y‖²)^{1/2}. So K is absolute. The other parameter, ε = η = 0.000543, does not depend on r either. |
| real or complex | the theorem is applied to a real space; the functionals are f ↦ Re∫f h̄, and their values at z^m are Re ĥ(m). The imaginary part follows with ih. This costs a factor 2. |
| the norm ‖·‖ | L⁴(𝕋^r) is **not complete** in the norm sup_{H_a}\|∫f h̄\| (this norm is equivalent, with constants depending on A, to that of L¹). So "X = L⁴" is not a Banach space with this norm. Take the finite-dimensional space of functions with spectrum in B (fix 1). H_a is convex, weakly compact and circled, so the bipolar theorem applies. |
| meaning of the density | the mean is prescribed exactly. A smaller density is allowed, because the supremum is a nondecreasing function of the δ_i. The prescribed number has to be ≤ 1: true, because τ ≥ 1 (h = z^m). Fix 2. |
| N or r | the number of vectors is N = 2^r. N^η beats (log N)^K for large r; δτ ≤ N^{−2η} is what is needed. |

In Talagrand's own derivation of Bourgain's theorem (Proposition 2.3 and (2.6)) the two pieces and the two arguments are the same; only L^{q,∞} and the trivial bound for a bounded system are replaced by L^{4/3} and the bound c(s)^r of the cube.

**2.2. The window.** Upper end: 12D/log 2 with D = 7/48−(log 6)/16, that is (7−3 log 6)/(4 log 2) = 0.5859944. Lower end: ¾(1−½log₂(3/2)) = 0.5306391. The window is nonempty **if and only if log 96 < 14/3, i.e. 96 < e^{14/3} = 106.34…**; this can be checked by hand. At s = 3.66, β = 0.55 the binary logarithm of the bracket is
−0.000543036 (the appendix has −0.00054), and the exponent in Step 3 is −0.012907. The upper end is not an artefact of the interpolation: it is the mean of log₂|ψ| for the extremal function h = Πψ(z_j), ψ = |1+z|²(1+z)/‖1+z‖₄³, under the measure |ψ|^{4/3}dμ. Below it the truncation at A removes almost all of the mass of h, above it almost nothing (`exponents_direct.py`).

**2.3. Step 3.** h1_{|h|>A} ∈ H_b by Chebyshev's inequality. H_b is not convex, but this is not used. |ĥ(m)| ≤ ‖h‖_{4/3}P(h≠0)^{1/4} ≤ A^{−1/3}. Contraction principle for x² on [−a,a], a = A^{−1/3}, with Lipschitz constant 2a: factor 4a for the real and 4a for the imaginary parts, 16a after symmetrization. sup|∫hḠ| ≤ A^{−1/3+4/(3p)}‖G‖_p, p = 4+log A,
A^{4/(3p)} ≤ e^{4/3}; Khintchine's inequality is applied for fixed F, then E|F|^{1/2} ≤ (δN)^{1/2}. Everything is correct.

**2.4. Step 4.** λ_4 is monotone, so the removal of points cannot increase it. Three events: probability ≤ 1/4 for λ_4(F)² > 4K_1 and o(1) for |F| < ½δN and for more than ¼δN close pairs. At least ¼δN points remain.

**2.5. Step 5 and all q > 4 at once.** The sets F_r and the test functions f_{F_r} do not depend on q; only the dual function φ does. ‖f_{F_r}‖_q|F_r|^{−1/2} ≥ ½ρ_q^r with ρ_q > 1 for every q > 4. (ρ_4 = 1: at the critical size of F the bound gives nothing for q = 4, as it must be.)

**2.6. Gluing.** With n = 2 the digits are 0 and 1, sums of two elements have digits ≤ 2 < 4 ≤ q_l, so there are no carries, and ‖f‖₄ is that of independent variables. The formula ‖f‖₄⁴ = Σ‖f_j‖₄⁴+2Σ_{i≠j}‖f_i‖₂²‖f_j‖₂² (ordered pairs) is correct: exact test in 400 random cases, and failure in 200 of 200 cases for bases q_l = 2.
The proof of (1.4) in Section 7.3 uses E_j only through (5.2), with constants A, γ that do not depend on j. Here A = 8K_0⁴, γ = 1/(100 log 3): correct. Lemma 6.3 needs only A ≥ 1, 0 < γ ≤ 1. The numbers T_j, δ_j, q_l are chosen after the sets E_j; there is no circle. I re-derived Lemmas 6.1–6.3 and Section 7.3; the proofs are repeated in the supplement.

**2.7. Attacks that failed.** (i) Subcubes: |F∩C| for a d-dimensional subcube C has to be O((4/√6)^d). A union bound over all 3^r subcubes confirms this at the density δ, already with the factor 4 (`subcubes.py`); no logarithmic growth. (ii) The family in item (5) of the sheet: it says that λ_4(F_r) grows exponentially for α > log_4(8/3).
The set F here is this family at the endpoint α = log_4(8/3) = log₂(4/√6) = 0.70752. So the two statements fit together exactly. (iii) Necessary conditions in item (3) of the sheet and the theorem of Mikheev and Hare: Hilbert cubes of dimension ≥ 4 do not occur in F for large r. No contradiction. (iv) Numerics: lower bounds for λ_4(F) by power iteration for
r = 6,…,13 lie between 1.30 and 1.38, without growth; for the whole cube λ_4 grows from 1.84 to 3.74. (v) Small balls for one thinned random set, r = 11, |F| = 149: P(|f| ≤ ε) is about ε² for generic coefficients and about ε/2 for two terms (`small_ball_random.py`). (vi) Base 2 instead of ≥ 3: the gluing fails, so the condition on the bases is needed; it is satisfied.

## 3. Fixes (all minor), exact replacement texts for Appendix A

All are already carried out in `supplement_S.md`.

**Fix 1 (Step 2, the space X).** Old:
```
Now apply [Tal, Theorem 1.3] with θ = 2 to X = L⁴(T^r) as a real space, the norms ‖f‖ = sup_{h∈H_a}|∫f h̄| ≤ ‖f‖_~ = ‖f‖_4 (2-smooth)
and the N vectors z^m. By the bipolar theorem the dual unit ball of ‖·‖ is H_a.
```
New:
```
Now apply [Tal, Theorem 1.3] with θ = 2 to the real vector space X of all functions with spectrum in B (its dimension is 2N), the norms ‖f‖ = sup_{h∈H_a}|∫f h̄| ≤ ‖f‖_~ = ‖f‖_4 and the N vectors z^m. The norm ‖·‖_4 is 2-smooth with constant 3,
because |x+y|⁴+|x−y|⁴ ≤ 2|x|⁴+12|x|²|y|²+2|y|⁴ for complex numbers. By the bipolar theorem the dual unit ball of ‖·‖ consists of the functionals f ↦ Re∫f h̄, h ∈ H_a; their values at z^m are Re ĥ(m).
```
**Fix 2 (Step 2, the density).** Old:
```
The theorem allows every density up to 1/(τ(log N)^K N^η), and δ is smaller for large r.
```
New:
```
The theorem gives the bound K/η for the density δ' = 1/(τ'(log N)^K N^η), where τ' = sup_{H_a}Σ_{m∈B}(Re ĥ(m))². Here 1 ≤ τ' ≤ τ (for the lower bound take h = z^m), so δ' ≤ 1, and δ ≤ N^{−2η}/τ ≤ δ' for large r. The mean of the supremum does not decrease if the density increases, so the same bound holds for δ.
```
**Fix 3 (credit; after "(iii) |F_r| ≥ ¼(4/√6)^r.").** Insert:
```
The estimate E λ_4(F)² = O(1), which is proved in Steps 1–3, is a special case of a theorem of Demeter, Jung and Ryou (Mathematika 71 (2025), no. 3, e70026, Theorem 5.2(b)); their proof does not need a condition on β.
```
**Fix 4 (Proposition A2 and Step 5).** Section 7.2 of the paper needs the function f_{F_r} = Σ_{m∈F_r}z^m, not only the constant λ_q(F_r). Old: `For every q > 4 it follows that λ_q(F_r) ≥ ½ρ_q^r,` New: `For every q > 4 it follows that ‖f_{F_r}‖_q ≥ ½ρ_q^r|F_r|^{1/2}, hence λ_q(F_r) ≥ ½ρ_q^r,` (this is what Step 5 proves).
**Fix 5 (proof of Theorem A1).** After "The proof in Section 7.2 gives ‖f‖_q ≥ ½ρ_q^{r_j} − ½ → ∞ for every q > 4" insert `with the same functions f for all q`, and at the end add `For infinite spectrum use the partial sums over the first blocks and Fatou's lemma.`

## 4. Novelty and credits

- **Known.** Λ(4)-sets that are not Λ(q) for any q > 4: Rudin 1960, Theorem 4.8; by (8.1) of the paper they violate (c)_p for p > 4. Random Λ(p)-sets: Bourgain 1989, Talagrand 1995. Subsets of a general orthonormal system Φ of size |Φ|/K_q(Φ)² with bounded K_q: Demeter–Jung–Ryou 2025, Theorems 5.1(b), 5.2(b), 5.11(b); for exponents p > q
  Bourgain, Israel J. Math. 67 (1989), 291–311, Theorem 4 (statement taken from the paper of Demeter–Jung–Ryou and from the review of Bourgain's paper; the article itself was not opened). With p = 4 > q this older theorem gives sets for each given q > 4, but not one set for all q; for this the endpoint is needed.
- **New as far as we can tell.** The combination: one Λ(4)-set with uniform integrability of all powers of the logarithm that is not Λ(q) for any q > 4. Five web queries (Λ(4) versus Λ(q) with log-integrability, twice; random Λ(4)-subsets of the cube; maximal Λ(p)-subsets; the endpoint theorem for general systems), three arXiv queries and the reference lists of the papers above gave no such statement. A search in the works that cite Demeter–Jung–Ryou failed for technical reasons; no review database was used.
- **Due credits:** [Tal, Theorem 1.3], Giné–Zinn, Demeter–Jung–Ryou, Bourgain (squares). They are in the new texts.
- **Price of one set.** The construction gives no bound for R(Λ), while the sets that depend on q have R(Λ) = 1. This has to be said wherever the new statement appears. Whether R(Λ) < ∞ is possible for one set is open as far as I know.

## 5. Texts

1. **Sheet N127:** `code_audit_S/n127_text_S.tex` (six exact pairs old/new: status line, first paragraph, new part (6)(d), outline (6d), credits, bibliography) and the patch `n127_sheet_S.diff`. Tested on a copy: 7 pages, no errors, no overfull lines, only macros of the sheet. "Still open" and the Precise restatement do not change. The new text may be
   used only after the blind reconstruction S has passed, because the sheet says "passed hostile audit and blind reconstruction".
2. **Paper, item (4) of Section 1.7:** `code_audit_S/paper_item4_S.tex`, two variants; use one of them. Both compile without warnings.
   *Variant A (recommended):* item (4) below together with a new Section 8.3 (Theorem 7 with a complete proof, about 1.7 pages), references and two small sentences; patch `paper_item4_S.diff`; 20 pages.
```tex
\item[(4)] \emph{One set with $R(\Lambda)<\infty$ for all $q>4$.} The set in Theorem~\ref{thm:kis} depends on $q$. By Theorem~\ref{thm:one} below there is one $\Lambda(4)$-set that satisfies \eqref{eq:sqrt} and is not a $\Lambda(q)$-set for any $q>4$, but its construction gives no bound for $R(\Lambda)$. We do not know whether there is one set $\Lambda$ with $R(\Lambda)<\infty$ that satisfies (c)$_p$ for all $p>2$ and is not a $\Lambda(q)$-set for any $q>4$.
```
   *Variant B:* item (4) with a five-line sketch that rests on the published theorem of Demeter, Jung and Ryou, and one new reference; no new section; 19 pages.

## 6. Not checked

- The proof of [Tal, Theorem 1.3] was read only in outline (the three reductions on pp. 298–299 and the statements 3.1, 4.1, 5.1–5.3); it is a published theorem. The same holds for Theorem 19.3.1 of Talagrand's book (2021), on which Demeter–Jung–Ryou rely and which I did not open.
- [N93, Theorem 1.4] is used as quoted in the paper; two earlier audits compared the quotation with the source.
- The value of r_0 is astronomically large, because η = 0.00054. This is irrelevant for the theorem, but the numerical experiments with r ≤ 13 are no evidence for the constants in the proof.

Code (`code_audit_S/`, evidence only): `window.py`, `exponents_direct.py`, `random_sets.py`, `gluing.py`, `subcubes.py`, `small_ball_random.py` with outputs `*_out.txt`.
