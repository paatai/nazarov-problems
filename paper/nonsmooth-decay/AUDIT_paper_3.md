# Paper audit 3: `paper/nonsmooth-decay/` (revision 2)

**Paper.** *Failure of instantaneous smoothing for a degenerate evolution equation with Lipschitz nonlinearity*, revision 2.
- `main.tex`: md5 `2b1badbd40c0e76a00f60c94f20c39c0`, 1010 lines.
- `main.pdf`: md5 `69004c048b971ee65e32763f4111f16a`, 25 pages.
- For comparison, revision 1 of `main.tex` (md5 `68ca4122fd25ad3848c0b86faa0cfdbf`, 832 lines), read with `git show adc1efd3~1:paper/nonsmooth-decay/main.tex`.

**Auditor.** Paper Auditor 3, working independently.
- I did not read `AUDIT_paper_4.md` or `code_audit4/`.
- Of the earlier paper audits I read only the header and the section headings of `AUDIT_paper_2.md`, for the format.

**Date.** 2026-12-21, 03:19 PST (`TZ=America/Los_Angeles date`).

**Material used.**
- `REVISIONS.md` ("Revision 2"; md5 `bd8e2ec2c54af76ea6a30a494e4e7e16`) and `STATUS.md` (md5 `5ce95ceba125e1faa9ad277eddeb178d`).
- `targets/ROLES.md` (md5 `7b20597746d6e3b58cd6d8d06b7ad008`).
- `targets/nonsmooth-decay/AUDIT.md` (md5 `64ea692ace57c6753bf829f3af1f8230`): the N180 (vii) entries.
- `targets/nonsmooth-decay/audit_hostile_B.md` (md5 `921b3dd34d874c98f51e16d8b9ed2017`), read in full.
- `targets/nonsmooth-decay/blind_reconstruction_B.md` (md5 `c87dc45574dc5e9726fd65236150cabd`), §§6–8 and §10.
- `problems/N180-bounded-decaying-solutions-of-ax-x-g-x-that-are/problem.tex`: item (vii) and its credit paragraph.
- `constructor_B.md` was not read; Section 12 was checked against the paper's own text.
- The arXiv source of [NZ] (2203.14862v1), downloaded to `/tmp`, outside the repository. I checked Remarks 1.1, 1.2 (with its footnote) and 1.4, steps 1–2 of the proof of Theorem 1.3, and the numbering of Lemma 2.1, Corollary 2.2 and Lemma 2.3.
- Online sources:
  - the Princeton event page for [Zu];
  - the statement of [We, Theorem 3.4];
  - the bibliographic data of [PS] (MR1821747, doi 10.1006/jmaa.2000.7247);
  - a search for a later written proof of the results of Section 12, which found none.

**Own work.**
- `code_audit3/`: two scripts and their outputs, each under 10 KB.
- The rebuild and the comparison of PDF texts were done in `/tmp/audit3_build/`, outside the repository.
- The scripts ran with `nice -n 10`, at most 2 threads and `PYTHONDONTWRITEBYTECODE=1`. No `__pycache__` was left.
- No git write command was run. The only files written in the repository are this report and `code_audit3/`.

---

## 1. Summary

**What revision 2 changes.**
- **New Section 12, "Regularity for C¹ and C^{1,α} nonlinearities".**
  - Lemma 12.1 gives Mikhlin-type bounds for the frozen symbol m = (iωA+I−P₀)⁻¹, with ‖P₀‖ ≤ γ < 1. It does not assume that A and P₀ commute.
  - Lemma 12.2 gives the uniform L^p bound C_{p,γ} ≤ C₁(1−γ)⁻³max{p,(p−1)⁻¹}, via the Benedek–Calderón–Panzone theorem (Theorem 8.1).
  - Lemma 12.3 identifies solutions of the frozen equation with T_{A,P₀}F. Lemma 12.4 derives the differentiated equation (Ay)′ = −y + P(t)y.
  - Proposition 12.5: if 𝒢 ∈ C¹ and sup‖D𝒢‖ ≤ γ < 1, then x′ ∈ L^p_loc for every p < ∞. The proof freezes P(t) = D𝒢(x(t)) on short windows and absorbs the variation by a Neumann series.
  - Lemma 12.6: L^p differences of order β > 1/p give Hölder continuity of order β − 1/p.
  - Theorem 12.7: if D𝒢 is α-Hölder on bounded sets, then x ∈ C¹ and x′ ∈ C^θ_loc for every θ < α.
  - Corollary 12.8: optimality, namely γ_p^{opt,1} = 1 for every p and γ_p^opt = 1 for p ≤ 2.
  - Remarks 12.9–12.10: local Hölder continuity, norm versus strong continuity, the curve of Theorem 9.1, and an L² route for α > 1/2.
- **Fix H1.** Lemma 2.9 is now stated for every γ < 1, credited to [NZ, Remark 1.2]. As a consequence, γ_p := 1/(2C_p) in Theorem 8.3, §1.3 and Remark 9.3(a).
- **Other changes.**
  - The remark after Theorem 8.3 is corrected.
  - The open problem "Intermediate regularity" is replaced by "The modulus of continuity of D𝒢".
  - The abstract and §1.3 are updated, and so are the background, credit and novelty paragraphs of §1.5.
  - The bibliography has new entries [PS], [We] and [Zu].
  - Remark 10.4(b),(c) and the Acknowledgments are updated.

**What I checked.**
- **Section 12, line by line, by hand** (§5.1–5.2): every inequality, every quantifier, the hypotheses of every cited theorem, the localisation, and the bootstrap from L^p to Hölder continuity.
- **Every changed sentence outside Section 12** (§5.1, §5.5). A sentence-level diff of revisions 1 and 2 has 25 hunks. I examined all of them, and they match the list in `REVISIONS.md`.
- **Credits** against the [NZ] source and the talk page (§5.4).
- **Build, numbering, cross-references and bibliography** (§5.6).
- **Independent numerics** (§5.3) for:
  - Lemma 12.1;
  - the elementary sums and the kernel of T_{A,P₀} in Lemma 12.2, with A and P₀ not commuting;
  - Lemma 12.6;
  - Remark 12.10.

**I found no mathematical error in any theorem, proposition, lemma or corollary.**
- Section 12 is correct as written, and the changes elsewhere are consistent with the rest of the paper.
- One stated inequality in Remark 12.10 is false at an endpoint: the strict inequality fails for α = 1. The conclusion is unaffected, and replacing ">" by "≥" fixes it (R1).
- Five suggestions are optional: four on wording and one bibliographic.

---

## 2. FINAL VERDICT

**PASS WITH FIXES.** One required change, of a single character (R1). Everything else is optional.

---

## 3. Required changes

**R1. Remark 12.10: strict inequality at α = 1** (`main.tex` l. 938).
- **Text:** "If $\alpha>\frac12$, then $\eta_{k+1}-\eta_k=\frac12-(1-\alpha)\eta_k>\frac{2\alpha-1}{2\alpha}$".
- **Problem:** Theorem 12.7 allows α ∈ (0,1] (l. 884), and the remark treats every α > 1/2. For α = 1 the middle expression equals 1/2 = (2α−1)/(2α), so the strict inequality is false. For α < 1 it is true, because αη_k < 1/2 gives (1−α)η_k < (1−α)/(2α).
- **Why the conclusion survives:** "after finitely many steps" needs only "≥", since (2α−1)/(2α) > 0.
- **Fix:** on l. 938, replace `>\frac{2\alpha-1}{2\alpha}` by `\ge\frac{2\alpha-1}{2\alpha}`.
- **Evidence:** `code_audit3/check_section12_out.txt`, Part 4, shows the equality at α = 1.

---

## 4. Optional suggestions

**O1. The idea paragraph of Section 12** (l. 792).
- **Text:** "Theorem~\ref{thm:BCP} turns them into $L^p$ bounds for every $p<\infty$".
- **Point:** Theorem 8.1 needs bounds on the kernel, not on the symbol. The proof of Lemma 12.2 gets the kernel bounds from the bounds on m, m′ and m″ through a dyadic decomposition.
- **Suggested wording:** "Through a dyadic decomposition of the kernel, Theorem~\ref{thm:BCP} turns them into $L^p$ bounds for $1<p<\infty$".

**O2. The dependency sentence** (l. 150).
- **Text:** "Section~\ref{s:holder} uses Sections~\ref{s:prelim} and~\ref{s:sobolev}, and, for Corollary~\ref{cor:holder}(a), Corollary~\ref{cor:C1}".
- **Point:** Corollary 12.8(b) also uses the definition of γ_p^opt in Section 9 (l. 690, referred to at l. 909). The sentence after Corollary 12.8 and Remark 12.9(c) also refer to Corollary 9.2 and Theorem 9.1.
- **Suggested wording:** "Section~\ref{s:holder} uses Sections~\ref{s:prelim} and~\ref{s:sobolev}, the definition of $\gamma_p^{\mathrm{opt}}$ in Section~\ref{s:power}, and, for Corollary~\ref{cor:holder}(a), Corollary~\ref{cor:C1}".

**O3. [NZ, Remark 1.4] for r = 2** (l. 174).
- **Text:** "gives $C^1$ solutions for $\cG\in C^2$".
- **Point:** In [NZ] the remark is made under (1.2), that is, sup‖D𝒢‖ ≤ 1/4 with bounded derivatives, and for bounded solutions. l. 62 and Remark 12.9(a) give this context, but l. 174 does not.
- **Suggested wording:** "gives $C^1$ solutions for $\cG\in C^2$ satisfying the size conditions of \eqref{eq:NZhyp}".

**O4. Section 13, "The bilinear model"** (l. 943). This sentence is unchanged from revision 1.
- **Text:** "[NZ, Theorem 1.3] applies to solutions of small supremum norm, but not directly to solutions whose values reach the region where $\|D\cG\|>\frac14$".
- **Point:** The sentence is true of Theorem 1.3 as stated. Revision 2, however, adopts [NZ, Remark 1.2] (γ < 1) elsewhere, at l. 44, 72, 176 and 286–301.
- **Suggestion:** add "(or $\|D\cG\|\ge1$, if \cite[Remark~1.2]{NZ} is used)", or reword so that the threshold is not read as essential.

**O5. [Zu]** (l. 1005–1006). A talk abstract is hard to find, so the entry could give the URL of the event page: https://www.math.princeton.edu/events/instantaneous-smoothing-and-exponential-decay-solutions-degenerate-evolution-equation. I checked that this page shows the title, the date (9 February 2023), the seminar series and the wording quoted on l. 174.

---

## 5. Verification record

### 5.1 Proof check by hand

**Lemma 12.1** (l. 798–808).
- Since ⟨iωAv,v⟩ is purely imaginary, the proof of Lemma 8.2 gives ‖m_A(ω)‖ ≤ 1.
- The factorisation iωA+I−P₀ = (I+iωA)(I−m_A(ω)P₀) is correct. With the Neumann series it gives ‖m‖ ≤ (1−γ)⁻¹.
- The derivatives are m′ = −m(iA)m and m″ = 2m(iA)m(iA)m.
- Q := m·iωA = I − m(I−P₀), so ‖Q‖ ≤ 1 + (1+γ)/(1−γ) = 2/(1−γ). Hence ‖ωm′‖ = ‖Qm‖ ≤ 2(1−γ)⁻² and ‖ω²m″‖ = 2‖Q²m‖ ≤ 8(1−γ)⁻³.
- Conjugation gives conj m(ω) = m(−ω), so T_{A,P₀} maps real functions to real functions.
- No commutation of A and P₀ is used anywhere. Complexification preserves norms, by the identity on l. 796.

**Lemma 12.2** (l. 810–834).
- **Dyadic pieces.** N_γ = 8(1−γ)⁻³. The pieces use ϑ = ϑ₀ − ϑ₀(2·), whose partial sums lie in [0,1] and tend to 1. On S_j the Leibniz rule gives:
  - ‖m_j^{(k)}‖ ≤ cN_γ2^{−jk};
  - ‖ωm_j‖ ≤ 2N_γ2^j;
  - ‖(ωm_j)″‖ = ‖ωm_j″ + 2m_j′‖ ≤ cN_γ2^{−j}.
- **Kernel bounds (Kj).** Two integrations by parts give K_j(t) = −(2πt²)⁻¹∫m_j″e^{iωt}dω and K_j′(t) = −i(2πt²)⁻¹∫(ωm_j)″e^{iωt}dω. Together with |S_j| = 3·2^j, these give (Kj).
- **The kernel.** Σ_j min{2^j, 2^{−j}t^{−2}} ≤ 4/|t|: the terms with 2^j ≤ 1/|t| sum to at most 2/|t|, and so do the others. So K = Σ_j K_j converges in norm off 0, and ‖K(t)‖ ≤ 4cN_γ/|t|.
- **Hypothesis (a).**
  - The K_j are Schwartz functions, so Fourier inversion applies to them; Fubini's theorem then gives the transform of K_j∗u.
  - Plancherel's theorem and dominated convergence apply to the partial sums Σ_{|j|≤J}m_j = m·(ϑ₀(2^{−J}·) − ϑ₀(2^{J+1}·)).
  - Off the support, pointwise convergence follows from the uniform bound 4cN_γ/δ.
- **Hypothesis (b).**
  - If 2^j|s| ≤ 1: the segment from t−s to t lies in {|r| ≥ |t|/2}, and ∫min{2^{2j}, 4t^{−2}}dt = 8·2^j.
  - If 2^j|s| > 1: |t−s| > |s|, so I_j ≤ 2∫_{|r|>|s|}‖K_j‖ ≤ 4cN_γ2^{−j}/|s|.
  - The two geometric sums are at most 16 and 8, so B = 24cN_γ.
- **Conclusion.**
  - For p ≤ 2, Theorem 8.1 applies with N₀ = (1−γ)⁻¹ ≤ N_γ.
  - For p ≥ 2 one uses duality: m(ω)* = (iω(−A)+I−P₀*)⁻¹, so T* = T_{−A,P₀*}, and ‖P₀*‖ ≤ γ.
  - C₁ = 8C(1+24c) and the factor max{p,(p−1)⁻¹} are right.

**Lemma 12.3** (l. 836–842). It is immediate: for v ∈ L² with Av ∈ H¹, the Fourier transform of (Av)′ is iωAv̂.

**Lemma 12.4** (l. 845–854).
- (C¹_γ) implies (H_γ) by the mean value inequality. So Lemma 2.9 gives a continuous representative in H¹_loc, and P is norm-continuous as a composition of continuous maps.
- The chain rule is proved in weak form. The coordinates ⟨z,e⟩ of z = 𝒢(x) − ∫_{s₀}^t Py are absolutely continuous. Their derivative is 0 wherever x is differentiable and t is a Lebesgue point of Py ([DU, Ch. II]).
- Hence (𝒢∘x)′ = Py, and Ay = −x + 𝒢(x) almost everywhere. The bounds follow.

**Proposition 12.5** (l. 857–867).
- **Setup.**
  - ε₀ = ½min{1−γ, C_{p,γ}⁻¹}, and h < t₀/4 is chosen with ‖P(t)−P₀‖ ≤ ε₀ for |t−t₀| ≤ 2h.
  - v = χy, and f = χ′Ay lies in L² ∩ L^∞, because Ay coincides almost everywhere with the bounded continuous function −x+𝒢(x). Nothing beyond y ∈ L²_loc is assumed.
  - ℬ = χ₁(P−P₀) has norm at most ε₀ on every L^q.
- **Neumann series.**
  - Lemma 12.3 gives v = Tℬv + Tf.
  - On X = L² ∩ L^p with the max-norm, ‖Tℬ‖_X ≤ ε₀max{(1−γ)⁻¹, C_{p,γ}} ≤ ½, so the Neumann series converges in X.
  - Uniqueness holds in L², since ‖Tℬ‖_{L²→L²} ≤ ½. So v ∈ L^p.
- The covering argument and the final Hölder bound are right.

**Lemma 12.6** (l. 871–881).
- **Main estimate.** The identity for u_r − u_{r/2} is right. With Hölder's inequality it gives Mr^σ2^{−1−σ} ≤ Mr^σ.
- **Domains.** u_r(t) for t ≤ b, r ≤ τ₀ uses u on (a, b+τ₀). The hypothesis needs u on (a, b+2τ₀).
- **Limit.** The telescoping series converges uniformly. By the Lebesgue differentiation theorem the limit equals u almost everywhere, so it does not depend on r.
- **Constant.** The three-term estimate gives C_σ = 1 + 2(1−2^{−σ})⁻¹.

**Theorem 12.7** (l. 883–907).
- **Exponents.** p > (1+α)/α and β = α(1−1/p) > 1/p. At α = 1 this means p > 2.
- **Equation for the differences.** (Aw_τ)′ = −w_τ + P(·+τ)w_τ + (Δ_τP)y.
- **Frozen perturbation.** On supp v ⊂ (t₀−h, t₀+h) one has |t+τ−t₀| < 2h, so the perturbation has norm at most ε₀, and ‖v‖_p ≤ 2C_{p,γ}‖F_τ‖_p.
- **Bounds for F_τ.**
  - Minkowski's inequality and Aw_τ(t) = ∫_t^{t+τ}(Ay)′ give ‖χ′Aw_τ‖_p ≤ ‖χ′‖_∞(1+γ)τ‖y‖_{L^p(I′)}. This is at most ‖χ′‖_∞(1+γ)h^{1−β}τ^β‖y‖_{L^p(I′)} for τ ≤ h.
  - ‖Δ_τP‖ ≤ C_Rτ^{α(1−1/p)}‖y‖^α_{L^p(I′)}, and α(1−1/p) = β.
- **Lemma 12.6.** It is applied with a = t₀−h/2, b = t₀+h/4 and τ₀ = h/4. It needs y on (a, b+2τ₀) = (t₀−h/2, t₀+3h/4) ⊂ I′, and the difference bound on (a, b+τ₀) = (t₀−h/2, t₀+h/2), which is available for τ ≤ h.
- **Conclusion.**
  - The covering argument with a Lebesgue number gives Hölder continuity on compact intervals.
  - x(t)−x(s) = ∫_s^t ỹ gives x ∈ C¹.
  - β − 1/p = α − (1+α)/p tends to α as p → ∞.

**Corollary 12.8** (l. 909–921).
- (a): by Theorem A(iv), the solution of Corollary 10.3 is not Lipschitz near t = 1, and it has x′ ∈ L^p_loc by Proposition 12.5.
- (b): the definitions concern L^p_loc. For p ≤ 2, the H¹_loc of Lemma 2.9 therefore suffices, and no decay is needed.
- Failure for γ ≥ 1: A = 0 and 𝒢 = Id satisfy both (H_γ) and (C¹_γ), and 1_{[1,2]} times a unit vector has no continuous representative.
- (b) is consistent with Corollary 9.2 for p > 2, because γ_p^opt is nonincreasing in p.

**Remark 12.9** (l. 925–931).
- (a):
  - The covering argument is right. It uses balls B(z_i, r_i) such that D𝒢 is Hölder on B(z_i, 2r_i), sets δ = min r_i, and uses 2γδ^{−α}‖u−w‖^α for pairs at distance at least δ.
  - 𝒢 ∈ C² implies that D𝒢 is locally Lipschitz.
- (b): the uniform boundedness principle is applied twice. This is right.
- (c): the curve of Theorem 9.1 is bounded and x′ ∉ L^{1/β}_loc, which contradicts Proposition 12.5.

**Remark 12.10** (l. 933–939).
- **Bounds.** Av = Δ_τ(−x+𝒢(x)), so ‖Av‖ ≤ (1+γ)Lτ^η. Also ‖Δ_τP‖ ≤ C_RL^ατ^{αη}.
- **Energy step.**
  - Lemma 2.8 makes Φ absolutely continuous with Φ′ = 2⟨(Av)′,v⟩.
  - Integrating against ζ² gives the displayed bound. It uses ζ² ≤ ζ and ∫2ζ|ζ′|‖Av‖‖v‖ ≤ 2(1+γ)Lτ^η‖ζ′‖₂‖ζv‖₂.
  - τ ≤ τ₁ ≤ 1 gives τ^η ≤ τ^{αη}.
- **Gain in Hölder order.** If αη < 1/2, the dyadic summation gives Hölder order 1/2 + αη.
- **Recursion.** It is right except for the endpoint inequality corrected in R1. For α ≤ 1/2, the exponents η_k increase to 1/(2(1−α)), and αη_k < 1/2 for every k.

**Changes outside Section 12.**
- **Lemma 2.9** (l. 285–301).
  - For 1/4 < γ < 1, the paper's account matches steps 1–2 of the proof of [NZ, Theorem 1.3]. The energy rate is −2(1−γ), the bound is ‖AΔ_τx‖ ≤ (1+γ)∫‖x‖, and [NZ, Corollary 2.2] is applied with h = AΔ_τx/(2(1−γ)τ).
  - The alternative local proof is correct. Since ⟨Av,v⟩ has compact support, ∫‖v‖² = ∫⟨F,v⟩. This gives ‖v‖₂ ≤ γ‖v‖₂ + ‖χ′Aw‖₂, and the weak-limit argument gives H¹ on the interior of I.
- **γ_p := 1/(2C_p)** (l. 150, Theorem 8.3 at l. 603–629, Remark 9.3(a) at l. 705).
  - With H1 fixed, the cap ¼ is no longer needed. Step 3 only needs γC_p ≤ ½.
  - C_p ≥ ‖m(0)‖ = 1, so γ_p ≤ ½ < 1, and Lemma 2.9 applies.
  - Corollary 9.2 (c₀/p ≤ γ_p^opt) and Remark 9.3(a) remain consistent.
- **The remark after Theorem 8.3** (l. 631). Its statements are correct.
  - For p = 2: every γ < 1, by Lemma 2.9.
  - For p = ∞: failure, by Theorem A and Corollary 10.3.
  - Lemma 12.4 gives χw = D𝒢(x)z for 𝒢 ∈ C¹.
  - The final pointer to Proposition 12.5 is right.
- **Remark 10.4.**
  - (b): the logarithmic modulus follows from ‖D𝒢(x(t))‖ ≤ (e²m₁/J)N(t)^{−1/2} together with the clock bound ‖x(t)−x(1)‖ ≥ ae⁻¹(1−t). The final sentence follows from Theorem 12.7, since the solution is bounded and not Lipschitz.
  - (c): this follows from Remark 12.9(c).
- **Sentence-level diff.** All 25 hunks of the diff were read. Besides Section 12 they lie in the abstract, §1.1–1.5, §2, §8, §9, §10, §13, the acknowledgments and the bibliography. Each one corresponds to an item of `REVISIONS.md`.

### 5.2 Hypotheses of the cited theorems

- **Theorem 8.1 (Benedek–Calderón–Panzone).** In Lemma 12.2 all its hypotheses are verified for 𝔼 = the complexified ℍ:
  - the L² bound;
  - the kernel representation off the support, for bounded compactly supported u;
  - a kernel on ℝ∖{0} that is continuous in the operator norm;
  - the Hörmander condition.

  The theorem is used for 1 < p ≤ 2, and duality gives p ≥ 2.
- **[We, Theorem 3.4].** It is cited only to say that Lemma 12.2 is "known in substance"; no proof uses it.
  - Its hypotheses are UMD spaces, m ∈ C¹(ℝ∖{0}), and R-boundedness of {m(ω)} and {ωm′(ω)}.
  - Here they hold because Hilbert spaces are UMD and bounded sets of operators on a Hilbert space are R-bounded.
  - The paper's paraphrase is accurate.
- **[PS].** It is cited for a method, freezing a coefficient that is continuous in time, and not for any statement. Prüss and Schnaubelt prove maximal L^p regularity for u′ = A(t)u + f with A(·) continuous. The phrase "the classical device of non-autonomous maximal regularity; see [PS]" is accurate.
- **Other tools.**
  - Lebesgue differentiation for Bochner-integrable functions ([DU, Ch. II]) is used in Lemmas 12.4 and 12.6.
  - The uniform boundedness principle is used in Remark 12.9(b).
  - The energy lemma, Lemma 2.8, is used in Remark 12.10 and in the alternative proof of Lemma 2.9.

### 5.3 Numerics (evidence only; `code_audit3/`)

**`check_section12.py`** (output in `check_section12_out.txt`; 42 s).
- **Lemma 12.1, random cases.** 22,500 random triples (A, P₀, ω):
  - A indefinite or singular, with condition number up to 2³⁰;
  - P₀ Gaussian, near-Jordan, rank one or orthogonal;
  - γ ∈ {0, 0.3, 0.6, 0.9, 0.99}.

  The largest ratios to the three bounds are 1.000, 0.250 and 0.096. The first is attained, at A = 0.
- **Lemma 12.1, adversarial search.** A Nelder–Mead search over n = 2, 3 and γ = 0.5, 0.9 finds largest ratios of 1, 0.147 and 0.041.
- **Lemma 12.1, identities.** The formulas for m′ and m″ agree with finite differences to 4×10⁻⁹. Q = I − m(I−P₀) holds to 3×10⁻¹⁴, and m(−ω) = conj m(ω) holds exactly.
- **Sums in Lemma 12.2.**
  - max_t |t|Σ_j min{2^j, 2^{−j}t^{−2}} = 3 ≤ 4.
  - ∫min{2^{2j}, 4t^{−2}}dt = 8·2^j.
  - The geometric sums are at most 16 and 8.
  - Random sampling confirms the inclusion of the segment and |t−s| > |s|.
- **Lemma 12.6.** The ratio (Hölder constant)/(C_σM) lies between 0.002 and 0.14, for p = 2 and 4. The test functions are |t−c|^{0.3}, sign(t−c)|t−c|^{0.7} and a Weierstrass sum of order 1/2.
- **Remark 12.10.**
  - For α > 1/2 the recursion terminates. The increments exceed (2α−1)/(2α) for α < 1 and equal it at α = 1 (R1).
  - For α ≤ 1/2 the products αη_k stay below 1/2.
- **Section 13.** For ω(r) = (log 1/r)^{−1/2}, the partial square-Dini integrals grow logarithmically. For the exponents −1/2−ε they converge to (log 2)^{−2ε}/(2ε).

**`check_kernel_frozen.py`** (output in `check_kernel_frozen_out.txt`; 88 s on 2 threads).
- **Setup.**
  - A = diag(1, −1, …, 2^{−(N−1)}, −2^{−(N−1)}), indefinite, with N ≤ 20 dyadic scales, so the condition number is up to 2¹⁹.
  - P₀ is a shift, a non-normal rank-one matrix, or a random orthogonal matrix. None of them commutes with A.
  - γ ∈ {0.5, 0.9}.
- **Kernel formula.** With M = A⁻¹(I−P₀), the kernel is K(t) = e^{−tM}Π₊A⁻¹ for t > 0 and −e^{−tM}Π₋A⁻¹ for t < 0. Π± are computed from an ordered Schur form and a Sylvester equation. This implementation is my own, independent of hostile audit B's.
- **Validation.** The Fourier transform of K reproduces m(ω):
  - to a relative error between 10⁻¹⁶ and 2×10⁻¹⁰ by the exact block formula;
  - to 1.3×10⁻⁸ by quadrature, for N = 4.
- **Results.**
  - sup_t|t|‖K(t)‖ and sup_s∫_{|t|>2|s|}‖K(t−s)−K(t)‖dt stay bounded and level off as N grows from 2 to 20. All values lie between 0.38 and 2.4.
  - This is the uniformity in A that Lemma 12.2 asserts. The values are far below the proof's bounds 4cN_γ and 24cN_γ.

These are finite-dimensional illustrations, not proofs.

### 5.4 Credits and citations

- **[NZ, Remark 1.2]**, checked in the arXiv source. It says the bound "can be weakened to sup‖D𝒢‖ ≤ γ for γ < 1, with essentially no change in the arguments", and has a footnote.
  - Crediting Lemma 2.9 for γ < 1 to this remark is accurate (l. 72, 176, 290).
  - So is the paper's description of the changes for 1/4 < γ < 1.
- **[NZ, Remark 1.4]** reads: "For 𝒢 ∈ C^r, we obtain instantaneous H^r_loc/C^{r−1}_loc smoothing by the same argument."
  - The paper says correctly that it is stated without a separate proof.
  - Its uses for r = 1 (l. 154) and for r = 2 (l. 174, Remark 12.9(a)) are accurate; see O3.
- **[NZ] numbering.** Lemma 2.1, Corollary 2.2 and Lemma 2.3 share one counter in [NZ]. The paper's citations [NZ, Corollary 2.2] and [NZ, Lemma 2.3] are therefore right.
- **[Zu].**
  - The Princeton event page confirms the title, the date (9 February 2023) and the seminar series (Analysis of Fluids and Related Topics).
  - The abstract announces C¹ smoothing for solutions that are small in L^∞, under 𝒢(0) = 0, |d𝒢| ≤ γ < 1, and A bounded, self-adjoint and singular.
  - The paper treats the abstract as an announcement. It observes, correctly, that a literal reading for nonlinearities that are only C¹ would contradict Corollary 10.3, whose solutions can be arbitrarily small and are not Lipschitz. "Presumably the smoothness assumptions of [NZ] are understood there" is suitably hedged.
  - The novelty paragraph says that the methods are standard and that "C¹ regularity was announced in [Zu]". This is fair credit.
- **[We]** Math. Ann. 319 (2001), no. 4, 735–758, Theorem 3.4: correct.
- **[PS]** J. Math. Anal. Appl. 256 (2001), no. 2, 405–430 (MR1821747): correct.
- **Novelty.** My search found no later written proof of x′ ∈ L^p_loc for C¹ nonlinearities, or of C¹ solutions for C^{1,α} nonlinearities. This agrees with hostile audit B. "As far as we can tell" is appropriate.
- **Agreement with the N180 records.** The paper agrees with sheet item (vii) and with the AUDIT.md entries:
  - D1 is Lemma 2.9 for γ < 1, D2 is Lemma 12.2, D3 is Proposition 12.5, D4 is Theorem 12.7, and D5 is the example in Corollary 12.8.
  - Both suggestions from hostile audit B and blind reconstruction B were adopted. One is the talk abstract; the other is the wording of revision 1's l. 619, now corrected at l. 631.
  - Blind reconstruction B's open question on strong continuity is stated in Remark 12.9(b).

### 5.5 Scope and consistency

- **Abstract and §1.3 "Fourth".** They state exactly Proposition 12.5 and Theorem 12.7, with the same hypotheses: every bounded self-adjoint A, γ < 1, bounded solutions, D𝒢 Hölder on bounded sets, and θ < α.
  - "Sharp in the Hölder scale" is justified by Corollary 10.3 together with Theorem 12.7.
  - "The optimal threshold … is 1 for every p < ∞" is Corollary 12.8(b).
  - For Lipschitz nonlinearities, c/p ≤ γ_p^opt ≤ C/√p for p > 2 is unchanged, and consistent with γ_p^opt = 1 for p ≤ 2.
- **The change from ¼ to γ < 1** is made everywhere it applies: l. 44, 72, 78, 101, 127, 150, 154, 176, 286–301, 604, 631 and 705.
  - Every remaining ¼ either quotes [NZ] or is unrelated: l. 44, 59–61, 72, 290, 926, 943, and the constants in §§4, 7 and 9. See O4 for l. 943.
- **Section 13.** "Intermediate regularity" is answered by Theorem 12.7. The new question on the modulus of continuity is consistent with Remark 10.4(b): the modulus (log 1/r)^{−1/2} along the curve of Corollary 10.3 just fails the square-Dini condition (checked numerically).

### 5.6 Build, numbering, bibliography and rules

- **Build.** A fresh build in `/tmp/audit3_build/` takes three pdflatex runs and gives 25 pages.
  - The final log has no warnings, undefined references, multiply defined labels or overfull boxes.
  - The `pdftotext` output is identical to that of the committed `main.pdf`. The md5s of the PDFs differ only because of timestamps.
- **Numbering.** The PDF numbers Lemmas 12.1–12.4, Proposition 12.5, Lemma 12.6, Theorem 12.7, Corollary 12.8 and Remarks 12.9–12.10.
- **Cross-references.** No reference prints as "??". The references to Lemma 2.9, Theorem 8.1, Lemma 8.2, Theorem 8.3, Theorem 9.1, Corollary 9.2, Remark 9.3, Corollary 10.3 and Remark 10.4 point to the right statements.
- **Bibliography.** It has 18 entries, all cited. The new entries [13] (PS), [16] (We) and [18] (Zu) have correct data.
- **PDF metadata.** The title is correct, the author is "Curated by Paata Ivanisvili", and creator and producer are empty.
- **Rules from `targets/ROLES.md`.**
  - The author line is exactly "Curated by Paata Ivanisvili" (l. 38), as are the author lines of the companion preprints [5] and [6].
  - The Acknowledgments subsection (l. 949–950) reads exactly "The proofs in this paper were generated using Grok Bot using Grok Build."
  - A case-insensitive grep for company and product names matches only l. 950.
  - There is no constant chasing: constants such as 8(1−γ)⁻³ and C_σ are explicit, but none is optimised.

## Revision 2.1 confirmation

- **Date:** 2026-12-21, 03:45 PST.
- **Audited:** Revision 2.1, commit 22ebdbca.
  - `main.tex` md5 605a47b34767824cbd6ddf84d7e7a433 (1010 lines).
  - `main.pdf` md5 1164abab790d67ff63b9459b9191eeca (25 pages).
  - These are also the working-tree files; no later commit touches them.
- **Compared with:** Revision 2, commit adc1efd3: `main.tex` md5 2b1badbd40c0e76a00f60c94f20c39c0 and `main.pdf` md5 69004c048b971ee65e32763f4111f16a, both extracted with `git show`.
- **Script:** `code_audit3/check_rev21.py` (rendered-text diff and cross-reference scan), with output in `code_audit3/check_rev21_out.txt`.
- **Independence:** I know audit 4's items only from the coordinator's message and `REVISIONS.md`; I have not read `AUDIT_paper_4.md`.

### Verdict: CONFIRMED

All 13 changes are correct and render correctly. Nothing else changed, and the build is clean. The new wordings in the abstract and at l. 174 are accurate and not overclaimed. There are no required fixes.

### C.1 Nothing else changed

- `git diff --word-diff=plain -U0 adc1efd3 22ebdbca -- paper/nonsmooth-decay/main.tex` shows exactly 13 changes, on lines 4, 44, 150 (two), 174 (two), 604, 792 (two), 912, 938, 943 and 1006.
  - The line count stays 1010, so line numbers are unchanged.
- The only commit since adc1efd3 that touches `main.tex` or `main.pdf` is 22ebdbca. It changes only those two files, `REVISIONS.md` and `STATUS.md`.
- **Rendered text.** A word-level diff of the `pdftotext` output of the two PDFs has 17 segments. The diff undoes line-end hyphenation and drops running heads and page numbers.
  - Twelve segments are the 12 changes in the body: segments 1–3, 7–9 and 12–17 of the script output. The change at l. 4 has no text of its own.
  - The other five are extraction-order artifacts of the reflow; `pdftotext -layout` shows identical text in both PDFs. They are:
    - the superscript "1,p" of W^{1,p}_loc after the dependency sentence (segments 4–5);
    - the superscript of C¹ in "but not necessarily C¹ or Lipschitz ones" (segment 6);
    - the header "Step 1: 𝒢∘x ∈ H¹_loc" in the proof of Theorem 8.3 (segments 10–11).
  - So no theorem, equation, section or citation number changes, and the page count stays 25.

### C.2 The changes

| Line | Change | Origin | Verdict |
|---|---|---|---|
| 4 | `\PassOptionsToPackage{hyphens}{url}` before hyperref | typesetting of the URL | correct |
| 44 | abstract: "they need not be locally Lipschitz" | audit 4 R1 | correct |
| 150 | "(apart from remarks)"; "the definition of γ_p^opt in Section 9" | audit 3 O2, audit 4 O3 | correct |
| 174 | "satisfying the size conditions of (1.2)" | audit 3 O3 | correct |
| 174 | "with a smallness threshold that depends only on γ and A" | audit 4 R2 | correct |
| 604 | "(so γ_p ≤ ½, since C_p ≥ 1)" | audit 4 O6 | correct |
| 792 | dyadic decomposition of the kernel; 1 < p < ∞ | audit 3 O1 | correct |
| 912 | "of some order α ∈ (0,1]" | audit 4 O4 | correct |
| 938 | ">" becomes "≥" | audit 3 R1 | correct |
| 943 | "(or ‖D𝒢‖ ≥ 1, if [NZ, Remark 1.2] is used)" | audit 3 O4 | correct |
| 1006 | URL of the event page in [Zu] | audit 3 O5, audit 4 O5 | correct |

- **Abstract (l. 44).**
  - "They" refers to the bounded solutions of the previous sentence, where 𝒢 is Lipschitz with constant γ < 1.
  - Theorem A gives, for every γ > 0, a bounded solution that is not Lipschitz on any neighbourhood of t = 1, so not locally Lipschitz on (0, ∞). "Need not" claims exactly this much.
  - The sentence is consistent with the rest of the abstract: x′ ∈ L^p_loc (Theorem 8.3), Lipschitz solutions for closed-range A, and the C¹ results.
  - The old sentence, "no smoothing beyond this holds", was contradicted by Theorem 8.3, which gives x′ ∈ L^p_loc for p > 2 when γ ≤ γ_p. My Revision 2 audit missed this.
- **l. 174, second change.**
  - Corollary 10.3 fixes A = diag(2^{−n}), which is singular (injective and compact, so not boundedly invertible). For every γ > 0 and ε > 0 it gives:
    - a map 𝒢 ∈ C¹, depending on ε, with 𝒢(0) = 0 and sup‖D𝒢‖ ≤ γ;
    - a weak L²_loc solution with ‖x(t)‖ ≤ εe^{−t} that is not differentiable at t = 1.
  - So a smallness threshold that depends only on γ and A is contradicted by taking ε below it, while a threshold that may also depend on 𝒢 is not. The new qualifier states exactly the reading under which the contradiction holds.
  - I re-read the talk abstract on the event page today.
    - It states the hypotheses 𝒢(0) = 0, |d𝒢| ≤ γ < 1, and A bounded, self-adjoint and singular, and the conclusion for L²_loc solutions that remain sufficiently small in L^∞.
    - It specifies neither the smoothness class of 𝒢 nor what the threshold depends on.
    - So the conditional "Read for …" and the hedge "presumably …" are accurate and do not overclaim. The paraphrase of the talk abstract is also accurate.
- **l. 174, first change.** [NZ] Remark 1.4 is made under (1.2). For 𝒢 ∈ C² only the conditions on 𝒢(0), D𝒢 and D²𝒢 make sense, which "size conditions" conveys. Accurate.
- **l. 150.** Part 2 of the script lists every cross-section reference made from Sections 8–12.
  - Outside the stated dependencies, the only references are in remarks (l. 705, 759, 761, 930) and in commentary paragraphs outside any environment (l. 631, 635, 786, 923). "(apart from remarks)" covers both.
  - The remaining cross-section uses are exactly the stated ones:
    - the proof of Corollary 9.2 uses Theorem 8.3 (l. 701);
    - Corollary 12.8(b) uses the definition of γ_p^opt given before Corollary 9.2 (l. 909);
    - the proof of Corollary 12.8(a) uses Corollary 10.3 (l. 920).
  - References to Section 1 are to Theorem A, which is proved in Section 3, and to the definitions (1.1), (1.2) and (H_γ).
- **l. 604.** Lemma 8.2 states 1 ≤ C_p, which is proved from T_0 = I, so γ_p = 1/(2C_p) ≤ ½.
- **l. 792.** This matches the proof of Lemma 12.2: the dyadic kernel estimates give the Hörmander condition, and Theorem 8.1 covers 1 < p < ∞.
- **l. 912.** This matches the hypothesis of Theorem 12.7. Hölder continuity of order α > 1 would force D𝒢 to be constant, so (0, 1] is the meaningful range. The condition γ < 1 is stated in "Let 0 < γ < 1".
- **l. 938.** At α = 1, which Theorem 12.7 allows, the two sides are equal, so "≥" is what the recursion needs (see R1).
- **l. 943.** [10] is [NZ] in the bibliography numbering, and the paper uses [NZ, Remark 1.2] (γ < 1) elsewhere.
- **l. 1006 and l. 4.**
  - The URL returned HTTP 200, with no redirect, on 2026-12-21 at 03:43 PST.
  - The page's title, speaker (Kevin Zumbrun), date (9 February 2023), series (Analysis of Fluids and Related Topics) and "Joint work with Fedor Nazarov" match the entry.
  - `pdfinfo -url` shows two link annotations on page 25, one for each line of the broken URL, and both point to exactly this URL.
  - `url.sty` is loaded only by hyperref (it follows `hyperref.sty` in the log), so the option at l. 4 is passed before it loads.
  - The URL breaks once, after "instantaneous-smoothing-", at one of its own hyphens; the `hyphens` option inserts no hyphen. Plain `pdftotext` drops this hyphen when it joins lines, but the `-layout` output and the link target keep it.

### C.3 Build and PDF

- **Build.** A fresh build of the committed `main.tex` in `/tmp` (pdfTeX 1.40.25, TeX Live 2023, three runs) gives 25 pages.
  - The final log has no warnings, undefined references, or overfull or underfull boxes.
  - The `pdftotext -layout` output is identical to that of the committed `main.pdf`.
- **Metadata.** The title is unchanged, the author is "Curated by Paata Ivanisvili", and creator and producer are empty.
- **Fonts.** All 29 fonts are embedded. The only font not in Revision 2 is CMTT8, used for the URL.
- **Rules.** The author line (l. 38) and the Acknowledgments (l. 949–950) are not in the diff, and the changes add no names.
- **Records.** `REVISIONS.md` ("Revision 2.1") and `STATUS.md` report audit 3's verdict and items accurately.
