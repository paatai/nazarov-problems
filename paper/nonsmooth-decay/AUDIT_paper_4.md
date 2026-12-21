# Paper audit 4: `paper/nonsmooth-decay/` (Revision 2)

**Paper.** *Failure of instantaneous smoothing for a degenerate evolution equation with Lipschitz nonlinearity*, Revision 2.
- `main.tex`: md5 `2b1badbd40c0e76a00f60c94f20c39c0`, 1010 lines.
- `main.pdf`: md5 `69004c048b971ee65e32763f4111f16a`, 25 pages.
- `code/`: unchanged since Revision 1 (Section 12 adds no numerics).

**Auditor.** Paper Auditor 4, working independently. I did not read `AUDIT_paper_3.md` or `code_audit3/`.

**Date.** Mon Dec 21 2026, 03:16 AM PST (`TZ=America/Los_Angeles date`).

**Material used.**
- In the repository:
  - `REVISIONS.md` ("Revision 2") and `STATUS.md`;
  - `AUDIT_paper_1.md` and `AUDIT_paper_2.md` (audits of Revision 1), for format and context;
  - `targets/ROLES.md`;
  - `targets/nonsmooth-decay/AUDIT.md`: the N180 (vii) entries (constructor B, blind reconstruction B, hostile audit B, coordinator verdict 2026-12-21 02:13 PT);
  - item (vii) of `problems/N180-bounded-decaying-solutions-of-ax-x-g-x-that-are/problem.tex`.
- Revision 1 of `main.tex`, extracted read-only with `git show efa0cbd7:paper/nonsmooth-decay/main.tex` into `/tmp/aud4/rev1.tex` (md5 `68ca4122…`, 832 lines). I used it for a word diff of every changed passage.
- Third-party sources, kept in `/tmp/aud4/` only:
  - the arXiv source of [NZ] (arXiv:2203.14862, `nz.tex`, md5 `22121e90…`) and the landing page of the published version;
  - the Princeton PACM and Mathematics event pages for [Zu];
  - MathSciNet and DOI data for [PS] and [We];
  - Arendt–Bu (J. Aust. Math. Soc. 2004), which cites [We, Theorem 3.4] as the operator-valued Mikhlin theorem.
- My own scratch work: `code_audit4/check_section12.py` and its output `check_section12.out`. It was run with `nice -n 10` on 2 threads, takes about 8 s, and left no `__pycache__`.
- No git write command was run. The only files I wrote in the repository are this report and `code_audit4/`.

---

## 1. Summary

**What Revision 2 adds.**
- **Section 12** (l. 784–939):
  - hypothesis (C¹_γ): 𝒢 is Fréchet C¹ with norm-continuous D𝒢, 𝒢(0)=0 and sup‖D𝒢‖ ≤ γ;
  - Lemma 12.1: bounds on the frozen symbol m = (iωA+I−P₀)⁻¹, with no commutation between A and P₀ assumed;
  - Lemma 12.2: a uniform L^p bound C_{p,γ} for the frozen multiplier, proved via Theorem 8.1 (Benedek–Calderón–Panzone);
  - Lemma 12.3: the frozen identity; Lemma 12.4: the differentiated equation;
  - **Proposition 12.5:** x′ ∈ L^p_loc for every p < ∞, for every γ < 1 and every A;
  - Lemma 12.6: L^p differences of order β > 1/p give Hölder continuity of order β − 1/p;
  - **Theorem 12.7:** if D𝒢 is α-Hölder on bounded sets, then x ∈ C¹, and x′ is locally θ-Hölder for every θ < α;
  - Corollary 12.8: sharpness, γ_p^{opt,1} = 1, γ_p^{opt} = 1 for p ≤ 2, and γ < 1 cannot be removed;
  - Remarks 12.9–12.10.
- **Other changes:**
  - Lemma 2.9 now holds for every γ < 1, credited to [NZ, Remark 1.2], with a short alternative proof of H¹_loc;
  - γ_p := 1/(2C_p);
  - the corrected remark after Theorem 8.3, and Remark 10.4(b),(c);
  - in Section 13, the item "The modulus of continuity of D𝒢", which replaces "Intermediate regularity";
  - abstract, introduction, credit and novelty paragraphs;
  - new bibliography entries [PS], [We], [Zu];
  - the acknowledgment sentence.

**What I checked and found.**

1. **Independent derivation, done before reading Section 12** (§5.1). I proved the main new result myself:
   - Lemma 2.9;
   - differentiate the equation, giving (Ay)′ = −y + P(t)y with P = D𝒢∘x continuous in norm;
   - freeze P on short windows, using the factorization iωA+I−P₀ = (I+iωA)(I−m_A P₀) and Mikhlin-type bounds that are uniform in A and P₀;
   - Benedek–Calderón–Panzone, a Neumann series in L²∩L^p, and uniqueness in L²;
   - a difference equation for Δ_τy with source (Δ_τP)y of size τ^{α(1−1/p)}, absorbed using the L^p bound already obtained;
   - an averaging (Campanato-type) embedding.

   Section 12 follows the same route, and every constant agrees: 1/(1−γ), 2/(1−γ)², 8/(1−γ)³, Σ_j min{2^j, 2^{−j}t^{−2}} ≤ 4/|t|, Hörmander sums 16 + 8, C_σ = 1 + 2(1−2^{−σ})^{−1}, and β = α(1−1/p) > 1/p exactly when p > (1+α)/α. **I found no gap.** Remark 12.10's iteration (an L² proof for α > ½) is also correct.
2. **Consistency after the γ_p and Lemma 2.9 changes** (§5.3).
   - No remnant of min{¼, 1/(2C_p)} is left. Every remaining "¼" is either NZ's own hypothesis or a numerical constant of Sections 3–9.
   - γ_p ≤ ½ < 1 because C_p ≥ 1 (stated at l. 585), so Lemma 2.9 applies in Step 0 of Theorem 8.3, and Step 3's bound γ max{1, C_p} ≤ ½ holds.
   - All twelve uses of Lemma 2.9 are consistent with the new hypothesis γ < 1.
3. **Section 12 does not contradict Sections 1–11** (§5.4).
   - Theorem 9.1's curve (x′ ∉ L^{1/β}_loc) is a Lipschitz-class example. Proposition 12.5 excludes it for every C¹ nonlinearity with γ < 1, as Remarks 10.4(c) and 12.9(c) say.
   - Corollary 10.3 (D𝒢 continuous, solution not Lipschitz) and Theorem 12.7 (D𝒢 Hölder, solution C¹) differ exactly in the modulus of D𝒢. Remark 10.4(b)'s logarithmic modulus is correct and consistent with Theorem 12.7. "Sharp in the Hölder scale" is accurate.
   - γ_p^{opt} (Lipschitz class: ≤ C/√p for p > 2) and γ_p^{opt,1} = 1 (C¹ class) are consistent.
   - **One sentence of the abstract is not accurate:** "We show that no smoothing beyond this holds" (l. 44). It is contradicted by Theorem 8.3 and by two later sentences of the same abstract (W^{1,p}_loc for γ ≤ γ_p; C¹ for C^{1,α}). It was already in Revision 1, but Revision 2 adds positive regularity results to the abstract, which makes the conflict visible. → **R1.**
4. **Credit** (§5.5).
   - The paraphrases of [NZ, Remark 1.2] (and its footnote) and [NZ, Remark 1.4] are exact. Steps 1–2 for γ < 1 (energy factor 2(1−γ), the bound (1+γ)∫‖x‖, [NZ, Corollary 2.2] applied to AΔ_τx/(2(1−γ)τ), and the rate e^{−2(1−γ)t}) match the NZ source.
   - [Zu]: title, date, seminar and "joint work with Fedor Nazarov" match the event pages, and the paraphrase of its abstract is accurate.
   - [PS], [We], [BCP] and [NZ] have correct bibliographic data. [We, Theorem 3.4] is the operator-valued Mikhlin theorem.
   - The sentence saying that a reading of [Zu] for C¹ nonlinearities "would contradict Corollary 10.3" is justified only if the smallness threshold depends on γ and A alone. It does not follow from Corollary 10.3 if the threshold may depend on 𝒢, as it does for the bilinear model in [NZ]. → **R2** (wording). O1 gives an argument that makes the stronger claim true.
5. **Rules** (§5.7).
   - The author line is exactly "Curated by Paata Ivanisvili", on the title page, the running heads and the PDF Author field. PDF Creator and Producer are empty.
   - The acknowledgment is exactly "The proofs in this paper were generated using Grok Bot using Grok Build." It is the only place in `main.tex` or the PDF text that names a company or product.
   - Constants are explicit only where they come for free. There is no constant chasing.
   - `main.tex` recompiles with no warnings to a 25-page PDF whose text is identical to the shipped PDF.
6. **Numerics** (§5.6), all as sanity checks:
   - Lemma 12.1's bounds hold in 144 random instances and in an adversarial search (non-commuting, strongly non-normal P₀);
   - the sums in the proof of Lemma 12.2 are within their bounds (the bound 16 is attained);
   - Lemma 12.6's constant holds on test functions;
   - Remark 12.10's iteration claims hold in exact arithmetic;
   - in an FFT model, L^p ratios of T_{A,P₀} stay at most about 1.3 up to p = 32.

---

## 2. FINAL VERDICT

**PASS WITH FIXES.** I found no mathematical error. Two one-sentence wording fixes are required (R1 in the abstract, R2 in §1.5); everything else is optional.

---

## 3. Required changes

**R1. Abstract (l. 44): "We show that no smoothing beyond this holds."**
- *Why.* The preceding sentence says that bounded solutions lie in H¹_loc for γ < 1. "No smoothing beyond this" is false in the Lipschitz class:
  - Theorem 8.3 gives x′ ∈ L^p_loc, p > 2, for γ ≤ γ_p;
  - the same abstract says so two sentences later ("for γ below a threshold γ_p … bounded solutions have derivatives in L^p_loc");
  - the new last sentences give W^{1,p}_loc for every p, and C¹, for C¹ and C^{1,α} nonlinearities.

  What the paper proves is that bounded solutions need not be (locally) Lipschitz. That is how §1.1 puts it (l. 78: "need not be Lipschitz, or differentiable, at given times") and how Corollary E is phrased ("locally Lipschitz").
- *Change.* Replace the sentence by:

> We show that they need not be locally Lipschitz.

- *Check.* The next sentence ("For $A=\diag(2^{-n})$ and every $\gamma>0$ we construct …, where it is neither differentiable nor Lipschitz …") then reads as its elaboration. No other text depends on the old sentence; it occurs only at l. 44.

**R2. §1.5, background paragraph (l. 174): the reading of [Zu] for C¹ nonlinearities.**
- *Current text.* "Read for nonlinearities that are only $C^1$, the second statement would contradict Corollary~\ref{cor:C1}, whose solutions are arbitrarily small; presumably the smoothness assumptions of \cite{NZ} are understood there."
- *Why.* Corollary 10.3 gives, for each ε, a different nonlinearity 𝒢_ε with a non-Lipschitz solution of size about ε. By the scaling 𝒢 ↦ λ𝒢(·/λ) of §1.1, the nonlinearity and the size of its solution scale together.
  - If "sufficiently small in L^∞" in [Zu] means below a threshold that depends only on γ and A, Corollary 10.3 contradicts the C¹ statement, as the paper says.
  - If the threshold may depend on the nonlinearity, Corollary 10.3 alone gives no contradiction. This is how smallness enters in [NZ, Remark 1.1], where the threshold for the bilinear model is of order 1/‖B‖.

  The paper should not attribute a contradiction to another author's announcement on a reading it has not justified.
- *Change.* Replace the first clause by:

> Read for nonlinearities that are only $C^1$, with a smallness threshold that depends only on $\gamma$ and $A$, the second statement would contradict Corollary~\ref{cor:C1}, whose solutions are arbitrarily small;

  Keep the rest of the sentence ("presumably the smoothness assumptions of \cite{NZ} are understood there.") unchanged.
- *Alternative.* Keep the sentence unconditional and add the argument of O1, which gives one C¹ nonlinearity with non-Lipschitz solutions of arbitrarily small supremum norm. Either option suffices.

After R1 and R2, recompile and update the md5 sums in `STATUS.md`.

---

## 4. Optional suggestions

**O1. One C¹ nonlinearity with arbitrarily small non-Lipschitz solutions.** This would make the unconditional form of l. 174 true. It would also complement the scaling remark at l. 78 ("smallness has no intrinsic meaning in the Lipschitz class") with a single nonlinearity rather than a family. I checked the following sketch against the proof of Corollary 10.3 (l. 728–754).
- *Setup.*
  - Let ℍ = ⊕_{k≥1} ℍ_k with ℍ_k ≅ ℓ² and A = ⊕_k diag(2^{−n}). Then A is bounded, positive and injective, its range is not closed, and ℍ is separable.
  - In ℍ_k run the construction of Corollary 10.3 with γ_{0,k} := 2^{−k} min{1, γ/(16C³)} and ε_k := 2^{−k}. This gives S_k, f_k and D_k as in Lemma 10.2, with D_k(z) = D_k(z)P_k.
  - Put S := {0} ∪ ⋃_k S_k, f|_{S_k} := f_k, D|_{S_k} := D_k. The set S is compact, since sup_{S_k}‖·‖ → 0.
- *Across copies, f is L-Lipschitz with L = sup_k γ_{0,k}.* For u ∈ S_k and w ∈ S_l with k ≠ l, f(u) ⊥ f(w) and u ⊥ w. Hence ‖f(u)−f(w)‖² = ‖f(u)‖² + ‖f(w)‖² ≤ max(γ_{0,k}, γ_{0,l})² ‖u−w‖².
- *Condition (W) and continuity of D away from 0.* If z ∈ S_k∖{0}, then dist(z, S_l) ≥ ‖z‖ for l ≠ k, so both properties are local and hold as in Lemma 10.2.
- *Condition (W) and continuity of D at 0.*
  - Given ε′, only finitely many k have γ_{0,k} > ε′.
  - For those k, f_k = 0 and D_k = 0 near 0 (proof of Lemma 10.2: near 0, S_k ⊂ x_k((1,∞])).
  - For the other k, the chord constant is ≤ ε′.
  - Across copies, orthogonality gives ‖f(u)−f(w)‖ ≤ ε′‖u−w‖ near 0.
  - The same splitting gives ‖D(u)‖ → 0 as u → 0.
- *Conclusion.* [JZ, Theorem 34] with L = sup_k γ_{0,k} gives one 𝒢 ∈ C¹(ℍ;ℍ) with 𝒢(0) = 0, D𝒢(0) = 0 and sup‖D𝒢‖ ≤ γ. Each x_k solves (Ax_k)′ = −x_k + 𝒢(x_k), is not Lipschitz near t = 1, and has ‖x_k‖_∞ ≲ 2^{−k}.

This is a suggestion, not a requirement. R2's conditional wording needs none of it.

**O2. Remark 12.9(a): the full case r = 2 of [NZ, Remark 1.4].** If D𝒢 is locally Lipschitz (for example 𝒢 ∈ C² satisfying (C¹_γ)), the paper's proof gives more than C¹_loc.
- Once x ∈ C¹ is known, rerun the proof of Theorem 12.7 with ‖Δ_τx‖ ≤ ‖x′‖_∞ τ. Then ‖Δ_τP‖ ≲ τ, and with ‖χ′Aw_τ‖_p ≲ τ (already in the proof) this gives ‖F_τ‖_p ≲ τ, so ‖Δ_τy‖_{L^p} ≲ τ.
- Hence y ∈ W^{1,p}_loc, by bounded difference quotients in the reflexive space L^p(ℍ), 1 < p < ∞, as in the alternative proof after Lemma 2.9.
- So x ∈ W^{2,p}_loc for every p < ∞, in particular x ∈ H²_loc ∩ C¹_loc. This is the whole H^r_loc/C^{r−1}_loc statement for r = 2, with γ < 1 and no global bounds on D²𝒢.

One sentence in Remark 12.9(a) could say this. The paper currently claims only "the C¹_loc part", which is accurate.

**O3. Dependency sentence (l. 150).** It is accurate for theorems, lemmas and corollaries. Some remarks also refer forward or across:
- Remark 10.4(b),(c) use Theorem 12.7 and Remark 12.9(c);
- the remark after Corollary 12.8 uses Corollary 9.2;
- Remark 12.9(c) uses Theorem 9.1.

Consider adding "(apart from remarks)" after "depend only on Sections~\ref{s:prelim} and~\ref{s:A}".

**O4. Corollary 12.8(a) (l. 912): "of some order $\alpha>0$".** For uniformity with Theorem 12.7 this could read "of some order $\alpha\in(0,1]$". The statement is also correct as written, since a derivative that is Hölder of order α > 1 on balls is constant.

**O5. [Zu] (l. 1006).** Optionally add the URL of the event page (Princeton PACM, "Analysis of Fluids and Related Topics", 9 February 2023), since a talk abstract is harder to locate than a paper. Other entries have no URLs, so this is a matter of taste.

**O6. Theorem 8.3 (l. 604).** The statement could note "(so $\gamma_p\le\frac12$, since $C_p\ge1$)". The proof needs γ < 1 in Step 0 and C_p ≥ 1 in Step 3. Both follow from l. 585, which a reader has to find.

**Note for the coordinator (not a paper change).** The N180 sheet (`problems/N180-…/problem.tex`, l. 135–136) still says "main.pdf, 19 pp.; paper final, passed two independent paper audits. The paper covers (i)–(vi); its remark after Theorem 7 … is superseded by (vii)." Revision 2 has 25 pages, covers (vii) in Section 12 and replaces that remark (l. 631). The sheet should be updated once Revision 2 is final.

---

## 5. Verification record

### 5.1 Independent derivation (before reading Section 12)

The target result:
- A is bounded and self-adjoint, γ < 1, and 𝒢 satisfies (C¹_γ).
- Then bounded weak solutions have x′ ∈ L^p_loc for all p < ∞.
- If, in addition, D𝒢 is α-Hölder on bounded sets, then x ∈ C^{1,θ}_loc for every θ < α.

My route, step by step, then compared with the paper:

| Step | My derivation | Paper | Agreement |
|---|---|---|---|
| H¹_loc, continuity, decay | NZ steps 1–2 with γ < 1 | Lemma 2.9 | same |
| Differentiated equation | 𝒢∘x ∈ H¹_loc with (𝒢∘x)′ = Py (chain rule at a.e. t, weak-* identification); Ay = −x+𝒢(x) | Lemma 12.4 | same; the paper's "⟨z,e⟩ constant" argument is clean |
| Frozen symbol | iωA+I−P₀ = (I+iωA)(I−m_A P₀), ‖m_A‖ ≤ 1 (normal), so ‖m‖ ≤ (1−γ)^{−1}; Q := m·iωA = I−m(I−P₀), ‖Q‖ ≤ 2/(1−γ); ωm′ = Qm and ω²m″ = 2Q²m | Lemma 12.1 | identical constants 1/(1−γ), 2/(1−γ)², 8/(1−γ)³ |
| Uniform L^p bound | dyadic pieces, two integrations by parts, ‖K_j‖ ≲ min{2^j, 2^{−j}t^{−2}}, ‖K_j′‖ ≲ min{2^{2j}, t^{−2}}; Hörmander via mean value / tails; duality T* = T_{−A,P₀*} | Lemma 12.2 | same; sums 16cN_γ + 8cN_γ |
| L^p for C¹ | freeze P(t₀) on |t−t₀| ≤ 2h with ‖P−P₀‖ ≤ ε₀; cut-off χ; Neumann series in L²∩L^p; uniqueness in L² | Prop. 12.5 | same; ε₀ = ½min{1−γ, C_{p,γ}^{−1}} makes both norms ≤ ½ |
| Difference equation | (Aw_τ)′ = −w_τ + P(·+τ)w_τ + (Δ_τP)y | proof of Thm 12.7 | same |
| Source size | ‖Δ_τx‖ ≤ τ^{1−1/p}‖y‖_p, so ‖Δ_τP‖ ≤ C_Rτ^{α(1−1/p)}‖y‖_p^α; ‖χ′Aw_τ‖_p ≤ (1+γ)τ‖y‖_p | same | same |
| Absorption | needs v ∈ L^p a priori: from Prop. 12.5 | same | same |
| Embedding | averages u_r, u_r − u_{r/2} ≲ r^{β−1/p}, telescoping | Lemma 12.6 | same; C_σ = 1+2(1−2^{−σ})^{−1} |
| Exponent | σ = α(1−1/p) − 1/p = α − (1+α)/p → α; β > 1/p iff p > (1+α)/α (so p > 2 automatically) | Theorem 12.7 | same |

**No gap found.** Two small remarks, neither needed for the paper:
- With locally Lipschitz D𝒢 the same proof gives W^{2,p}_loc (O2).
- Reaching θ = α would need a Zygmund-type estimate, which the paper does not claim.

### 5.2 Line-by-line check of Section 12

- **l. 784–792.**
  - (C¹_γ) is defined with norm-continuous D𝒢, and (C¹_γ) ⇒ (H_γ) by the mean value inequality.
  - The heuristic paragraph is accurate, including "here γ < 1 suffices" against γ ≤ γ_p in Theorem 8.3.
- **Lemma 12.1** (l. 796–808).
  - Complexification: ‖T(u+iv)‖² = ‖Tu‖² + ‖Tv‖² for real T, so norms are preserved.
  - Invertibility and the factorization were checked.
  - m′ = −m(iA)m and m″ = 2m(iA)m(iA)m were checked, numerically as well (finite differences, relative error 4·10⁻⁷).
  - Realness: conj(m(ω)) = m(−ω) for real A and P₀.
- **Lemma 12.2** (l. 810–834).
  - The partition of unity is right: Σ_{|j|≤J} ϑ(2^{−j}ω) = ϑ₀(2^{−J}ω) − ϑ₀(2^{J+1}ω) ∈ [0,1].
  - Supports: S_j = {2^{j−1} ≤ |ω| ≤ 2^{j+1}}, of measure 3·2^j.
  - Leibniz bounds, including ‖(ωm_j)″‖ ≲ 2^{−j}.
  - Kernel bounds (12.1); the integral ∫min{a², 4/t²} = 8a.
  - Hypothesis (a): Fubini, Plancherel, a.e. convergence along a subsequence, dominated convergence off the support.
  - Hypothesis (b): for 2^j|s| ≤ 1 the segment stays in {|r| ≥ |t|/2}; for 2^j|s| > 1 the tails are bounded.
  - Conclusion: Theorem 8.1 for 1 < p ≤ 2, and duality T*_{A,P₀} = T_{−A,P₀*} for p ≥ 2.
  - "Known in substance [We, Theorem 3.4]" is accurate (§5.5).
- **Lemma 12.3** (l. 836–842). Fourier transform plus invertibility.
- **Lemma 12.4** (l. 846–855).
  - Continuity of P = D𝒢∘x.
  - The function z(t) = 𝒢(x(t)) − ∫P y has weakly absolutely continuous components with zero derivative a.e. Here a.e. differentiability of x ∈ H¹_loc and Lebesgue points of Py come from [DU, Ch. II].
  - Bounds ‖Ay‖ ≤ (1+γ)‖x‖_∞ and ‖(Ay)′‖ ≤ (1+γ)‖y‖.
- **Proposition 12.5** (l. 857–867).
  - h < t₀/4 keeps the windows inside (0,∞).
  - (Av)′ + v − P₀v = 𝓑v + f with f = χ′Ay ∈ L²∩L^∞.
  - ‖T𝓑‖_X ≤ ε₀max{(1−γ)^{−1}, C_{p,γ}} ≤ ½.
  - Uniqueness uses ‖T𝓑‖_{L²} ≤ ½.
  - "In particular" Hölder of every order θ < 1 follows from Hölder's inequality.
- **Lemma 12.6** (l. 871–881).
  - Identity u_r − u_{r/2} = r^{−1}∫_t^{t+r/2}(u(ϱ+r/2) − u(ϱ))dϱ.
  - Hölder bound ≤ Mr^σ, using (½)^{1−1/p+β} ≤ 1.
  - Uniform convergence, identification a.e. via Lebesgue differentiation, independence of r, the three-term estimate, and the domain bookkeeping (a, b+τ₀) ⊂ (a, b+2τ₀).
- **Theorem 12.7** (l. 883–905).
  - Window bookkeeping: τ ≤ h, t+τ ∈ (t₀−h, t₀+2h); a = t₀ − h/2, b = t₀ + h/4, τ₀ = h/4, so (a, b+2τ₀) = (t₀ − h/2, t₀ + 3h/4) ⊂ I′.
  - The difference bound is needed on (a, b+τ₀) = (t₀ − h/2, t₀ + h/2), where χ = 1.
  - Covering and Lebesgue-number argument; x(t) − x(s) = ∫ỹ gives C¹.
- **Corollary 12.8** (l. 911–921).
  - (a): Corollary 10.3 plus Theorem A(iv) plus Proposition 12.5; the second statement is Theorem 12.7.
  - (b): γ_p^{opt,1} ≥ 1 by Proposition 12.5, and γ_p^{opt} ≥ 1 for p ≤ 2 by Lemma 2.9. Both fail for γ ≥ 1 by A = 0, 𝒢 = Id, since Id satisfies (H_γ) and (C¹_γ) for every γ ≥ 1. The definition at l. 690 makes the property monotone in γ.
  - (c) is correct.
- **l. 923.** "The decay of γ_p^{opt} in p is due to nonlinearities that are not of class C¹" is correct, given (b) and Corollary 9.2.
- **Remark 12.9** (l. 925–931).
  - (a): Lebesgue-number argument with δ = min r_i; the case ‖u−w‖ ≥ δ uses ≤ 2γδ^{−α}‖u−w‖^α. C² implies a locally Lipschitz D𝒢. "The C¹_loc part of the case r = 2" is accurate; O2 notes that more follows.
  - (b): the uniform boundedness principle applied twice is correct.
  - (c): Theorem 9.1 gives ‖x′(t)‖ ≥ c|t−1|^{−β}, so x′ ∉ L^{1/β}_loc, and Proposition 12.5 excludes every C¹ nonlinearity with γ < 1, for every A.
- **Remark 12.10** (l. 933–939).
  - Energy identity with ζ²: (1−γ)‖ζv‖ ≤ (1+γ)L‖ζ′‖τ^η + C_RL^α‖y‖_{L²(I)}τ^{αη}.
  - For α > ½ the increment is ½ − (1−α)η_k > (2α−1)/(2α).
  - For α ≤ ½, η_k ↑ 1/(2(1−α)) and αη_k < ½ for all k. I checked this in exact arithmetic, including α = ½, where η_k = 1 − 2^{−k−1}.
- **Section 13, "The modulus of continuity of D𝒢" (l. 945).**
  - The statements are correct.
  - (log 1/r)^{−1/2} fails the square-Dini condition, since ∫dr/(r log(1/r)) diverges. (log 1/r)^{−1/2−ε} satisfies it.
  - "Lemma 12.6 requires β > 1/p" correctly explains why the proof needs a power modulus.

### 5.3 Global consistency: every passage changed from Revision 1

I compared Revision 1 with Revision 2 by word diff (23 hunks outside Section 12, three of them new bibliography entries).

- **l. 44, abstract.** "γ<1" is correct. The added last sentence matches Proposition 12.5 and Theorem 12.7. The old sentence "no smoothing beyond this" is the subject of R1.
- **l. 72.** "(H_{1/4}), and, as noted in [NZ, Remark 1.2], they work for every γ<1" is correct.
- **l. 78.** "Lipschitz nonlinearities with constant γ<1" is correct.
- **l. 101, l. 127.** "for γ<1" is correct, by Lemma 2.9.
- **l. 150.** γ_p := 1/(2C_p) is correct. The dependency sentence is fine for results (O3).
- **l. 154 ("Third").** "the C^{r−1}_loc conclusion of [NZ, Remark 1.4] is sharp for r=1 … W^{1,p}_loc for every p<∞ (Proposition 12.5)" is correct.
- **l. 156 ("Fourth").** Matches Proposition 12.5, Theorem 12.7 and Corollary 12.8(b).
- **l. 174.** The background paragraph is accurate except for the point in R2.
- **l. 176, novelty.** The attributions are honest. Methods are said to be standard and C¹ regularity announced in [Zu]. The lemmas listed as elementary (12.1, 12.3, 12.4, 12.6) are elementary, and 12.2 is "known in substance".
- **l. 179.** Organization is correct.
- **l. 285–291, Lemma 2.9.** Checked against the NZ source (§5.5). The A = 0 case is handled.
- **l. 293–301, alternative proof of H¹_loc.**
  - ‖Aw‖ ≤ (1+γ)‖x‖_∞τ.
  - (Av)′ + v = F with F = χ(Δ_τ𝒢(x)) + χ′Aw.
  - ∫⟨(Av)′, v⟩ = 0 by Lemma 2.8 and compact support.
  - ‖v‖ ≤ ((1+γ)/(1−γ))‖χ′‖‖x‖_∞τ.
  - The weak limit of the difference quotients is identified by summation by parts.
- **l. 582.** "For a particular diagonal A … for the same A" is correct.
- **l. 604.** Theorem 8.3 with γ_p = 1/(2C_p). C_p ≥ 1 (l. 585) gives γ_p ≤ ½, so Step 0 (Lemma 2.9) and Step 3 (γ max{1, C_p} ≤ ½; injectivity on L² from γ < 1) are valid (O6).
- **l. 607.** γ_p ≥ c₀/p with c₀ = 1/(2C₀) by Lemma 8.2.
- **l. 631, corrected remark.** Correct:
  - p = 2 holds for every γ < 1;
  - p = ∞ fails for Lipschitz and for C¹ nonlinearities;
  - χw = D𝒢(x)z, so B(t) may be replaced by D𝒢(x(t));
  - the remark points to Proposition 12.5.
- **l. 705, Remark 9.3(a).** "γ_p^{opt} ≥ 1/(2C_p)" is correct.
- **l. 759, Remark 10.4(b).** Correct:
  - ‖D𝒢(x(t))‖ ≤ (e²m₁/J)N(t)^{−1/2}, with D𝒢(x(1)) = 0;
  - ‖x(t) − x(1)‖ ≥ ae^{−1}(1−t), and N(t) ≍ log₂(1/(1−t)), give the modulus C(log(1/r))^{−1/2};
  - the consequence via Theorem 12.7 is correct.
- **l. 761, Remark 10.4(c).** Correct, via Remark 12.9(c).
- **l. 945, Section 13.** Replaces "Intermediate regularity". Theorem 12.7 answers the Revision 1 question negatively, for every α ∈ (0,1] and γ < 1.
- **l. 950, acknowledgments.** Exactly the mandated sentence.
- **Bibliography.** New entries [PS], [We], [Zu] (§5.5).

**Grep for the old threshold.** No "min{¼" remains. Every remaining ¼ is one of:
- NZ's hypothesis (l. 44, 60, 72, 290, 926, 943);
- a numerical value (l. 465–467, 555, 557);
- part of the constant 2^{11/4} or 2^{1/4} in Theorem 9.1 (l. 640–707).

### 5.4 Section 12 against Sections 1–11

- **Theorem 9.1** uses a Lipschitz 𝒢 for 0 < γ ≤ 1. Section 12 excludes its curve for every C¹ nonlinearity with γ < 1 (Remark 12.9(c)), and Remark 10.4(c) now says so. There is no conflict: Corollary 9.2's upper bound concerns γ_p^{opt}, the Lipschitz class.
- **Theorem A / Corollary 10.3 against Theorem 12.7.** These are compatible because D𝒢 in Corollary 10.3 has only a logarithmic modulus at x(1) (Remark 10.4(b)). "Sharp in the Hölder scale" (l. 44, 156, 786) is accurate: Hölder D𝒢 gives C¹, and continuous D𝒢 does not even give Lipschitz.
- **Corollary E** (characterization of A) concerns (H_γ), the Lipschitz class. For C^{1,α} nonlinearities, every A gives C¹ solutions; the paper does not claim otherwise.
- **Thresholds.** γ_p^{opt} = 1 for p ≤ 2 (Corollary 12.8(b)) is consistent with Corollary 9.2, which is stated for p > 2.
- **Title.** "… with Lipschitz nonlinearity" remains accurate.

### 5.5 Credit and bibliographic data

- **[NZ], arXiv source** (`/tmp/aud4/nz.tex`):
  - Remark 1.2 (l. 466–477): "can be weakened to sup‖D𝒢‖ ≤ γ for γ<1, with essentially no change in the arguments". The footnote gives the first-step energy factor −(1−γ)|x|², "and similarly in higher-derivative estimates throughout".
  - Remark 1.4 (l. 496–498): "For 𝒢 ∈ C^r, we obtain instantaneous H^r_loc/C^{r−1}_loc smoothing by the same argument." "Stated there without a separate proof" is accurate.
  - Corollary 2.2 (l. 589–598) and steps 1–2 (l. 662–752): the bound |AΔ_τx/τ| ≤ 2S_τ|x| and the bounds 4/t and 4e·e^{−t} match l. 290 for γ ≤ ¼. The γ < 1 modifications at l. 290 are what the footnote prescribes.
  - The published version (KRM 15 (2022), no. 4, 729–752) has the same numbering: Remarks 1.1, 1.2, 1.4 and Theorem 1.3.
- **[Zu].** The Princeton PACM and Mathematics event pages confirm:
  - "Analysis of Fluids and Related Topics", Thursday 9 February 2023, 3 pm, Fine Hall 314;
  - the title as in the entry, and "Joint work with Fedor Nazarov";
  - the abstract text "G(0)=0, |dG| ≤ γ<1, and A is bounded, self-adjoint, but singular … L²_loc solutions that merely remain sufficiently small in L^∞ (i) decay exponentially, and (ii) are C¹ for t>0".

  The paraphrase at l. 174 is accurate; its interpretation is the subject of R2.
- **[PS].** Correct: MR1821747, J. Math. Anal. Appl. 256 (2001), no. 2, 405–430, doi 10.1006/jmaa.2000.7247. The title matches MathSciNet. The paper cites it only for the freezing device, which is accurate (the title says "coefficients continuous in time").
- **[We].** Correct: Math. Ann. 319 (2001), no. 4, 735–758, doi 10.1007/PL00004457.
  - Theorem 3.4 is the operator-valued Mikhlin theorem (UMD space, m ∈ C¹(ℝ∖{0}), R-bounded {m(ω)} and {ωm′(ω)}). Arendt–Bu cite it the same way, as "[18, Theorem 3.4]" with [18] = Weis, Math. Ann. 319.
  - The paper's paraphrase (l. 814) and "in a Hilbert space every bounded set is R-bounded" are correct.
- **[BCP].** PNAS 48 (1962), 356–365, title correct. It is used as Theorem 8.1, unchanged since Revision 1.
- **Novelty search.** A web search for later work (2023–2026) on C¹ or C^{1,α} regularity for (Ax)′ = −x + 𝒢(x) found nothing beyond [NZ], [Zu] and the Pogan–Zumbrun papers. "As far as we can tell" plus the credit sentence at l. 176 is appropriate.

### 5.6 Numerics (`code_audit4/check_section12.py`, output in `check_section12.out`)

1. **Lemma 12.1.** 144 instances: γ ∈ {0.1, 0.5, 0.9, 0.99}; A dyadic, indefinite multi-scale with a kernel, or Gaussian; P₀ real, complex, nilpotent or Jordan-type; d ∈ {2, 3, 6}; ω on a two-sided log grid from 10⁻⁴ to 10⁸.
   - Largest ratios to the bounds: 0.9943 for ‖m‖, 0.2338 for ‖ωm′‖, 0.0833 for ‖ω²m″‖.
   - An adversarial local search (γ = 0.9) found at most 0.989, 0.073 and 0.0075.
   - No violation. The bound 1/(1−γ) is essentially attained; the other two bounds are not sharp, and the paper does not claim they are.
2. **Proof of Lemma 12.2.**
   - sup_t |t|Σ_j min{2^j, 2^{−j}t^{−2}} = 3.000 ≤ 4.
   - Hörmander sums: sup 16.000 ≤ 16 (attained) and 7.9996 ≤ 8.
   - ∫min{a², 4/t²}dt = 8a for a ∈ {0.01, 1, 37}.
3. **Lemma 12.6** on u = |t|^{s₀}, for (p, β) = (2, 0.7), (4, 0.6), (8, 0.725): the Hölder quotients 0.67, 0.86, 0.97 are below C_σM = 9.2, 6.5, 5.6.
4. **Remark 12.10**, exact rational arithmetic:
   - α = 0.51, 0.6, 0.9 and 1 reach αη ≥ ½ after 4, 2, 1 and 0 steps, with every increment > (2α−1)/(2α);
   - for α = 0.2 and 0.5, η_k stays below 1/(2(1−α)) and αη_k < ½ for 200 steps.
5. **Periodic FFT model of T_{A,P₀}.** d = 6, A with scales 1 to 2^{−10} and mixed signs, not commuting with P₀; γ = 0.9; period 64, 2^{16} points.
   - L^p ratios for p = 2 to 32 stay between 0.74 and 1.28, for P₀ = 0, random P₀ and nilpotent P₀, on an indicator, random ±1 steps and a Gaussian bump.
   - This is a sanity check of the uniformity, not a proof.

### 5.7 Compilation, metadata, writing rule

- `main.tex` was copied to `/tmp/aud4/build/` and compiled with pdflatex three times. The log has no warnings, no undefined references and no overfull boxes. The PDF has 25 pages.
- `pdftotext -layout` of my build and of the shipped `main.pdf` are identical.
- Numbering checked in `main.aux`: Lemmas 12.1–12.4, Proposition 12.5, Lemma 12.6, Theorem 12.7, Corollary 12.8, Remarks 12.9–12.10, Section 13 "Open problems".
- `pdfinfo`: Title is correct, Author is "Curated by Paata Ivanisvili", Creator and Producer are empty.
- The author line (l. 38) is exactly "Curated by Paata Ivanisvili", and so are the title page and the running heads.
- The acknowledgments (l. 949–950) are exactly "The proofs in this paper were generated using Grok Bot using Grok Build." The earlier sentence has been removed, as `targets/ROLES.md` requires for new versions.
- I scanned `main.tex`, the PDF text and `code/` for company, lab and product names (including assistant and model names) and for e-mail addresses. The acknowledgment sentence is the only hit, once in the source and once in the PDF.
- `targets/ROLES.md` rules on page count, author line and acknowledgment are met. Constants appear only where they come for free (Lemma 12.1, the sums in Lemma 12.2, C_σ in Lemma 12.6); there is no constant chasing.

### 5.8 Files

- `main.tex` and `main.pdf` were not modified during the audit; their md5 sums are as in the header.
- I wrote `AUDIT_paper_4.md` (this file), `code_audit4/check_section12.py` (md5 `a0ec5853…`) and `code_audit4/check_section12.out` (md5 `559319eb…`). There is no `__pycache__` and both files are under 11 KB.

---

## Revision 2.1 confirmation

**Date.** Mon Dec 21 2026, 03:41 AM PST (`TZ=America/Los_Angeles date`).

**Audited.** Commit `22ebdbca`.
- `main.tex`: md5 `605a47b34767824cbd6ddf84d7e7a433`, 1010 lines. The working tree and the commit agree.
- `main.pdf`: md5 `1164abab790d67ff63b9459b9191eeca`, 25 pages.

**Compared with.** Revision 2: commit `adc1efd3`, `main.tex` md5 `2b1badbd40c0e76a00f60c94f20c39c0`, extracted read-only with `git show` into `/tmp/aud4/r21/`. I also read `REVISIONS.md`, section "Revision 2.1". I still did not read `AUDIT_paper_3.md`. No git write command was run.

### Verdict: **CONFIRMED**

Both required changes of this audit (R1, R2) are applied exactly as specified. The ten other edits (audit 3 R1 and O1–O5, audit 4 O3–O6) are correct. Nothing else changed in `main.tex` or in the rendered PDF.

### C.1 What changed in `main.tex`

- `diff` against Revision 2 shows exactly ten changed lines: 4, 44, 150, 174, 604, 792, 912, 938, 943 and 1006. No line was inserted or deleted, so all line numbers are unchanged.
- These lines hold twelve edits in the body (two each on l. 150, 174 and 792) plus the preamble line 4. They are exactly the items of `REVISIONS.md` "Revision 2.1", and each old/new pair there matches the diff.
- Commit `22ebdbca` touches only `main.tex`, `main.pdf`, `REVISIONS.md` and `STATUS.md`. `STATUS.md` records the md5 sums above. `code/`, `AUDIT_paper_1.md` to `AUDIT_paper_4.md`, `code_audit3/` and `code_audit4/` are unchanged; this file had md5 `d3ddd25f…` before this section was appended.

### C.2 The required changes of this audit

- **R1, abstract (l. 44).** The new text is exactly "We show that they need not be locally Lipschitz."
  - It says what the paper proves. "They" are the bounded solutions of the preceding sentence. By Theorem A(iv), for A = diag(2^{−n}) and every γ > 0 there is a bounded solution that is not Lipschitz on any neighbourhood of t = 1; Theorems B and C give more examples.
  - "Need not" is existential. It is consistent with the abstract's later sentences: W^{1,p}_loc with p < ∞ (Theorem 8.3, Proposition 12.5) does not give Lipschitz; bounded solutions are Lipschitz when A has closed range (Proposition D, Corollary E); and C¹ holds only for C^{1,α} nonlinearities (Theorem 12.7).
  - In the PDF the sentence ends on p. 1 and is followed by the construction for diag(2^{−n}), which elaborates it.
- **R2, §1.5 (l. 174).** The new text is exactly the proposed one: "Read for nonlinearities that are only $C^1$, with a smallness threshold that depends only on $\gamma$ and $A$, the second statement would contradict Corollary~\ref{cor:C1}, whose solutions are arbitrarily small; …". The rest of the sentence is unchanged.
  - It says what the paper proves. Take A = diag(2^{−n}), which is bounded, self-adjoint, injective and not boundedly invertible, and γ ∈ (0,1). For every ε > 0, Corollary 10.3 gives 𝒢 ∈ C¹ with 𝒢(0) = 0 and sup‖D𝒢‖ ≤ γ, and a bounded solution with ‖x(t)‖ ≤ εe^{−t} (Theorem A(ii)) that is not differentiable at t = 1. So any threshold depending only on γ and A is contradicted, and the sentence claims no more than that.
  - I re-checked the paraphrase of [Zu] against the event page now cited. The page gives "G(0)=0, |dG| ≤ γ<1, and A is bounded, self-adjoint, but singular" and "L²_loc solutions that merely remain sufficiently small in L^∞ (i) decay exponentially, and (ii) are C¹ for t > 0". The paper's paraphrase is accurate.

### C.3 The other edits

- **l. 938 (audit 3 R1), ">" → "≥".** This is correct.
  - For α ∈ (½, 1) the inequality ½ − (1−α)η_k > (2α−1)/(2α) is strict, because η_k < 1/(2α).
  - At α = 1, which Theorem 12.7 allows, both sides equal ½.
  - "After finitely many steps" needs only (2α−1)/(2α) > 0.
  - *Correction to my §5.2:* I recorded the strict inequality as correct, which is wrong at α = 1. My numerical check did not catch this because it runs zero iterations at α = 1.
- **l. 792 (audit 3 O1).** "Through a dyadic decomposition of the kernel, Theorem 8.1 turns them into L^p bounds for 1<p<∞" is accurate. In the proof of Lemma 12.2, K = Σ_j K_j, built from the dyadic pieces of the symbol, and Theorem 8.1 gives 1 < p < ∞.
- **l. 150 (audit 3 O2, audit 4 O3).** Accurate.
  - "(apart from remarks)" covers Remark 10.4(b),(c), which refer to Section 12.
  - The definition of γ_p^{opt} (l. 690) is used in γ_p^{opt,1} (l. 909) and in Corollary 12.8(b).
  - The Section 12 clause says "uses", not "uses only", so remarks of Section 12 that cite Section 9 (the remark after Corollary 12.8, Remark 12.9(c)) do not make it false.
- **l. 174 (audit 3 O3).** "for 𝒢 ∈ C² satisfying the size conditions of (1.2)" is accurate. [NZ, Remark 1.4] is made under (1.2); for C² the relevant conditions are 𝒢(0) = 0, sup‖D𝒢‖ ≤ ¼ and sup‖D²𝒢‖ < ∞.
- **l. 943 (audit 3 O4).** "(or ‖D𝒢‖ ≥ 1, if [NZ, Remark 1.2] is used)" is accurate. With Remark 1.2 the hypothesis is sup‖D𝒢‖ ≤ γ for some γ < 1. So [NZ, Theorem 1.3] does not apply directly to solutions whose values reach {‖D𝒢‖ ≥ 1}, and the sentence claims nothing about other solutions.
- **l. 604 (audit 4 O6).** "(so γ_p ≤ ½, since C_p ≥ 1)" is accurate; C_p ≥ 1 is stated at l. 585.
- **l. 912 (audit 4 O4).** "of some order α∈(0,1]", as proposed.
- **l. 1006 and l. 4 (audit 3 O5, audit 4 O5).**
  - At 03:39 PST the URL returned HTTP 200 with no redirect. The page shows the exact title, "February 9, 2023 - 03:00", "Analysis of Fluids and Related Topics", Kevin Zumbrun, Indiana University, "Joint work with Fedor Nazarov", and the abstract quoted in C.2.
  - It is the only `\url` or `\nolinkurl` argument containing a hyphen; the six `\nolinkurl` names contain none. So the `hyphens` option changes no other line break.
  - The log shows url.sty loaded by hyperref, after the option is passed.
  - In the PDF the URL breaks after "smoothing-", with no added hyphen. Both link annotations on p. 25 point to the full URL.

### C.4 Rendered PDF, compilation, rules

- **Fresh build.** Copied to `/tmp/aud4/r21/build/` and compiled with pdflatex three times. There are no warnings, overfull or underfull boxes, or undefined references. The PDF has 25 pages, and its `pdftotext` output is identical to that of the committed `main.pdf`.
- **Word-level comparison** of the rendered text of Revision 2 (`main.pdf` md5 `69004c04…`) and Revision 2.1, with running heads removed. It finds 18 difference blocks:
  - the twelve listed edits;
  - six reflow effects: two superscripts (W^{1,p}, C¹) placed differently by pdftotext, one running head moved, and the hyphenation of "applications" in the title of [Zu].
- **Metadata.** Unchanged: Author "Curated by Paata Ivanisvili", empty Creator and Producer, all fonts embedded.
- **Unchanged text.** The author line (l. 38) and the Acknowledgments (l. 949–950, exactly the mandated sentence) are unchanged. No company or product name was added.

### C.5 Not adopted, and the N180 sheet

- O1 and O2 of this audit were not adopted. I agree: neither is needed for correctness, and the paper claims neither. Remark 12.9(a) still says "the C¹_loc part", which is accurate.
- The note for the coordinator in §4 still applies. `problems/N180-…/problem.tex`, l. 135–136, still describes Revision 1 ("19 pp.", "covers (i)–(vi)").
