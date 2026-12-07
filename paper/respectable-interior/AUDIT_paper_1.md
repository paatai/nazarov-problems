# Paper audit 1 — `paper/respectable-interior/`

Auditor: paper auditor 1, working independently (`AUDIT_paper_2.md` not read). Audit on 2026-12-07, 06:34–07:10 UTC.
No git write command was run; all scratch work is in `/tmp/audit1/`.

Audited version: `main.tex` md5 16aa988f47c4d93b53e6a199ca776408 (819 lines), `main.pdf` md5
d134a56012a6a679c8d7fb8107f1a51a (16 pages), `STATUS.md`, and the six programs in `code/` with their outputs.
Sources: BNP = Baratchart, Nazarov, Peller, J. Approx. Theory 158 (2009), TeX in `data/src/P045/newestlpap.tex` (macros in
`classstart.tex`), arXiv v1 PDF `data/pdf/ax_0805.4366.pdf`; verified results in `targets/respectable-interior/AUDIT.md`.
Line numbers "l." refer to the audited `main.tex`, "BNP l." to `newestlpap.tex`.

## 1. Summary

The paper answers the question of the closing Remark of BNP §5: for 2 ≤ p < ∞ and m, n ≥ 2 the weird functions form an
open dense subset of L^p(M_{m,n}) (Theorem A, Corollary B). So the respectable functions are nowhere dense and diag(z̄,0) is
not an interior point. It also proves the radius-½ form of BNP's first assertion (Theorem C), a density result for higher
order (§7) and a partial result for the L^∞ topology (§8), and reports numerical evidence (§9).

I checked every proof in §§2–8 and the two results of §9 line by line. I compared the quotation and every use of BNP with
the TeX, and derived the statements of §§7–8 myself before reading their proofs. I also rebuilt the PDF, reran all six
programs and added independent numerical checks. **I found no mathematical error in any theorem, proposition, lemma or
corollary.** Three local corrections are required:

- R1: the abstract says the Hankel norm decouples as an ℓ^p sum; for p = 2 only the upper bound is proved, and the paper
  itself lists the p = 2 limit as an open question.
- R2: Remark 5.2 misstates BNP Theorem 4.4, because the L^p-closure of the regularly approximable functions also contains H^p.
- R3: §9 says that each program runs on one core. Four of the six programs import NumPy before setting the thread
  variables, so they run multithreaded, and the residuals quoted in §9.1 are reproduced only in a single-threaded run.

Beyond the verified list: **Lemma 7.1 VALID, Proposition 7.2 VALID, Remark 7.3 VALID; Proposition 8.2 VALID.** The constant ½
in Proposition 8.2 can be improved to 1 by a one-line orthogonality argument, and numerically 1 is best possible.

## 2. FINAL VERDICT: **PASS WITH MINOR REVISIONS**

All results are correct and all proofs are complete. The required changes R1–R3 are local: two sentences of text, and the
order of imports in four programs. They change no result and no number in the PDF.

## 3. Detailed checks

### 3.1 Preliminaries (§2)
- Notation and duality (l. 135–158): 1/p + 1/q = ½, L^p(M_{m,n})* = L^{p'}(S_1) with ⟨Φ,Θ⟩ = ∫tr(ΦΘ) dm. The annihilator of
  H^p(M_{m,n}) is H^{p'}_0(M_{n,m}), since ∫tr(QΘ) = Σ_j tr(Q̂(j)Θ̂(−j)). Correct.
- Lemma 2.1 (l. 160–188). (a) Best approximants exist (L^p(M_{m,n}) is reflexive for 1 < p < ∞); the duality formula and
  the existence of a dual extremal function follow from Hahn–Banach. (b) H_{Φ−Q} = H_Φ for Q ∈ H^p, since Qf ∈ H² by
  Hölder. (c) h_Φ ≤ d_Φ. (d) h and d are 1-Lipschitz in L^p, so the weird set is open and {h = d} = R_p ∪ H^p is closed.
  BNP's sentence "the set of respectable functions is closed in L^p" (BNP l. 938) is slightly inaccurate, since H^p lies in
  its closure; the paper's formulation is the correct one. (e) Compactness: for a bounded sequence converging coefficientwise,
  approximate Φ by a trigonometric polynomial Φ_η (p < ∞), for which H_{Φ_η} depends on finitely many coefficients.
  Maximizing vectors exist by weak compactness for q < ∞ and by weak-* compactness for q = ∞ (H^∞(C^n) is weak-* closed).
  Correct for every q ∈ (2,∞].
- Lemma 2.2 (l. 189–201): (a) padding by zero blocks preserves h and d (compression of a matrix does not increase its
  norm); (b) so does multiplication by constant unitary matrices. Correct.
- Constancy of rank (l. 204): the k×k minors of Θ ∈ H^{p'} lie in H^{p'/k} and vanish identically or only on a null set.
  Correct. Theorem 2.3 is stated with "rank 1 on a set of positive measure", which is how it is used in Lemma 6.2.
- Theorems 2.3 and 2.4 (l. 206–216) quote BNP Theorem 4.4 (iii)⇒(i) (BNP l. 891–912) and Theorem 6.1 (BNP l. 1421–1458)
  correctly. BNP prove them for p > 2 and call the case p = 2 an elementary exercise (BNP l. 123–125, page 3). I checked
  that the case p = 2 goes through: the Sarason-type factorization of BNP Theorem 3.1 (BNP l. 550–590) holds for p = 2, and
  the bounded factor, which has pointwise S_2 norm 1 and lies in H², is in H^∞ by Smirnov's theorem. The paper correctly
  says these theorems are not used in Theorem A or Corollary B.
- Example 2.7 (l. 260): Θ = zE_11 and H_{Φ_0}e_1 = z̄e_1 give h_{Φ_0} = d_{Φ_0} = ‖Φ_0‖_p = 1. Correct.

### 3.2 BNP's U is weird for every p ∈ [2,∞) (Theorem 2.5, l. 218–255), checked against BNP l. 1169–1380
- Construction (l. 218–230): as in BNP. For the example, det B = ¼ − a²cos²2θ − b² ≥ ¼ − a² − b² > 0, and
  1, α, β, β̄ are linearly independent because they carry the Fourier modes 0, ±2, ±1 (a, b > 0). From U = z̄Q^{-1}A and
  A² = QQ*, U*U = A(QQ*)^{-1}A = I, AU* = zA²Q^{-*} = zQ and A^{-1} = z̄U*Q^{-1}. All checked.
- d_U = ‖U‖_p = 1, with Θ_U = zQ of rank 2 and ‖Θ_U(ζ)‖_{S_1} = tr A = 1 (BNP Lemma 5.2). Correct.
- Lemma 5.3 of BNP (l. 238): C = Ψ^{-1}FΨ is self-adjoint and lies in H^∞, hence is constant. Correct (BNP l. 1316–1348).
- h_U < 1. **Patch 1:** BNP Theorem 5.4 (BNP l. 1350) starts from a maximizing vector, whose existence BNP's Corollary 4.2
  gives only for p > 2. For p = 2 (q = ∞) the paper takes it from Lemma 2.1(e), by weak-* compactness. This addition is
  correct and needed. **Implicit step made explicit:** F = ff*A^{-1} = (z̄ff*U*)Q^{-1} ∈ H^∞, because
  ff*U* = (conj(Uf) f^t)^t ∈ H^∞_0 (|f| = 1 and Uf ∈ H²_-). BNP state only ff*U^{-1} ∈ H^∞_0 and then apply their
  Lemma 5.3, which needs F ∈ H^∞. Correct. **Patch 2:** BNP Lemma 5.1 (BNP l. 1176–1216) parametrizes a rank-one
  self-adjoint C as [[a, b],[b̄, |b|²/a]] with a ≠ 0, which omits C = diag(0, c_22). The paper instead uses
  tr(BC) = (c_11 − c_22)α + c_21β + c_12β̄ + c_22 ≡ 1, which forces C = I, contradicting rank C = rank F = 1, for every C at
  once. The omitted case is harmless in BNP, since c_22(1 − α) ≡ 1 is impossible, but the paper's argument is complete.
  Correct.
- Remark 2.6: U does not depend on p. Correct.

### 3.3 Möbius covariance (§3, l. 264–365)
- Branches (l. 266–270): (φ_r')^s := (1 − r²)^s exp(−2s Log(1 − rz)) is analytic and zero-free on |z| < 1/|r|, since
  Re(1 − rz) > 0 there, and (φ_r')^s(φ_r')^u = (φ_r')^{s+u}. Correct.
- Lemma 3.1 (l. 276–297): (a) |φ_r'| = P_r and ζφ_r'/φ_r = P_r on T, using (1 − rζ)(ζ − r) = ζ|1 − rζ|²; (b) the change of
  variables ∫G∘φ_r P_r dm = ∫G dm, since the argument γ of φ_r(e^{iθ}) has γ' = P_r > 0; (c) the branch identity
  (φ_r')^s(φ_{−r}(w))(φ_{−r}')^s(w) = 1, via 1 − rφ_{−r}(w) = (1 − r²)/(1 + rw); (d) φ_{−r}(z) = −φ_r(−z) and
  (φ_{−r}')^s(z) = (φ_r')^s(−z); (e) for 0 < δ ≤ 2 and 1 − r < δ/2, |1 − rζ| ≥ δ/2 on |ζ − 1| ≥ δ, hence
  |φ_r(ζ) + 1| = (1 − r)|1 + ζ|/|1 − rζ| ≤ 4(1 − r)/δ and P_r ≤ 8(1 − r)/δ². All checked by hand; (a)–(c) also
  numerically (§3.8).
- Lemma 3.2 (l. 305–333), for 1 ≤ t < ∞: (i) V^{1/t}_r is an isometry of L^t(X), and V^0_r of L^∞(X). The proof (l. 318)
  says φ_r maps null sets to null sets; for the reverse direction one also needs this for φ_r^{-1} = φ_{−r}, which is
  equally clear (Suggestion S6). (ii) V^s_{−r}V^s_r = I by Lemma 3.1(c). (iii) H^t and H^∞ are mapped onto themselves: by
  density of polynomials for t < ∞, and for H^∞ via V^0_rF = V^{1/2}_rF · (1 − r²)^{−1/2}(1 − rz), which lies in
  H² ∩ L^∞ = H^∞. (iv) V^s_rF · V^u_rG = V^{s+u}_r(FG). (v) V^{1/2}_r is unitary on L² and maps H² onto H², hence
  H²_- = (H²)^⊥ onto H²_-, so it commutes with P_-. (vi) V^s_{−r} = RV^s_rR. Correct.
- Proposition 3.3 (l. 335–361): (a) H_{V_rΦ}V^{1/q}_rg = P_-V^{1/2}_r(Φg) = V^{1/2}_rH_Φg by Lemma 3.2(iv), (v), since
  1/p + 1/q = ½. For p = 2, q = ∞, V^{1/q}_r = V^0_r is an isometry of H^∞ onto H^∞ (Lemma 3.2(i)–(iii)), so
  h_{V_rΦ} = h_Φ holds there too. (b) V_r is an isometry of L^p onto itself preserving H^p, so d is preserved. (c) Weird
  functions, R_p and p.b.a. functions are mapped onto themselves (the inverse V_{−r} also preserves them).
  (d) V^#_rΘ = zV^{1/p'}_r(z̄Θ) maps H^{p'}_0 onto itself, and ‖V^#_rΘ(ζ)‖_{S_1} = ‖Θ(φ_r(ζ))‖_{S_1}P_r^{1/p'}, so it is
  isometric. Since V^#_rΘ(ζ) = ζ\overline{φ_r(ζ)}Θ(φ_r(ζ))(φ_r')^{1/p'}(ζ), \overline{φ_r} = 1/φ_r on T and
  (φ_r')^{1/p}(φ_r')^{1/p'} = φ_r', the trace of V_rΦ · V^#_rΘ equals tr(ΦΘ)∘φ_r · ζφ_r'/φ_r = tr(ΦΘ)∘φ_r · P_r. Then
  Lemma 3.1(b) gives ⟨V_rΦ, V^#_rΘ⟩ = ⟨Φ,Θ⟩. The factor z/φ_r is essential: the transform without it fails, as the
  output of `transport_check.py` also shows (error 1.18). Correct.
- Remark 3.4 (l. 364): every automorphism is λφ_r(μ̄z), and (F∘ψ)(ψ')^{1/p} = c R_{μ̄}V_rR_λF with |c| = 1. Branches
  differ by unimodular constants, and rotations preserve every structure used. Correct; for part (d) one should say
  V^#_ψ := c̄ R_{μ̄}V^#_rR_λ (Suggestion S4).

### 3.4 Decoupling (§4, l. 367–511)
- Definition 4.1 and Lemma 4.2 (l. 371–385): for 1 ≤ t < ∞ and G ∈ L^t(X), V^{1/t}_kG concentrates at 1 and
  V^{1/t}_{−r_k}G at −1. The proof uses ∫_E|V^{1/t}_kG|^t = ∫_{φ_k(E)}|G|^t for E = T∖I_δ(1), Lemma 3.1(e) (φ_k(E) lies in
  an arc of length O((1 − r_k)/δ) around −1), absolute continuity of the integral, and Lemma 3.2(vi) for −1. Correct.
- Lemma 4.3 (l. 387–411), weak-null and norm-splitting statements, for (u_k) concentrating at a in L^t(X), 1 ≤ t < ∞.
  (a) If t > 1, then ∫|u_k||v| dm → 0 for every v ∈ L^{t'}, so u_k → 0 weakly. The hypothesis t > 1 is needed, since
  t' < ∞ is used to make ‖v‖_{L^{t'}(I_δ(a))} small. (b) For every fixed A ∈ L^t(X),
  ‖A + u_k‖_t^t − ‖A‖_t^t − ‖u_k‖_t^t → 0, for every t ≥ 1. The proof applies Minkowski's inequality separately on I_δ(a)
  and on its complement, and uses |x^t − y^t| ≤ t(2C')^{t−1}|x − y| on [0, 2C']. Correct. Uses checked against these
  hypotheses: (a) is used with t = p and t = p' ∈ (1,2] (Proposition 4.5), t = 2 (cross terms in Propositions 4.6 and
  4.7) and t = q < ∞ (Proposition 4.7, p > 2 only); (b) with t = p' and the trace norm and t = p and the operator norm
  (Proposition 4.5), and t = q (Proposition 4.7). All uses satisfy the hypotheses.
- Lemma 4.4 (two-frame lemma replacing Brezis–Lieb, l. 416–428). Hypotheses: 1 < t < ∞, f_k ∈ L^t(X),
  g_k := V^{1/t}_{−r_k}f_k, f_k → f and g_k → g weakly in L^t(X). Conclusion: ‖f‖_t^t + ‖g‖_t^t ≤ liminf‖f_k‖_t^t. With
  K = T∖I_δ(1) and L = T∖I_η(−1), Lemma 3.1(e) gives φ_k(K) ⊂ I_η(−1) for large k, so K ∩ φ_k^{-1}(L) = ∅. Since
  f_k = V^{1/t}_kg_k, ∫_{φ_k^{-1}(L)}|f_k|^t = ∫_L|g_k|^t; weak lower semicontinuity of the restricted norms and monotone
  convergence in δ, η give the claim. Correct. It is used only for p > 2 (t = q < ∞); for p = 2 the bound needs only
  ‖f‖_∞, ‖g‖_∞ ≤ 1. The example ‖1 + z^k‖_t^t ↛ 1 + ‖z^k‖_t^t for t ≠ 2 (l. 413) is correct (e.g. t = 4: 6 ≠ 2).
- (4.1) (l. 430–434): ax + by ≤ (a^p + b^p)^{1/p}(x^{p'} + y^{p'})^{1/p'} with equality at (a^{p−1}, b^{p−1}), and for
  p > 2, a²x² + b²y² ≤ (a^p + b^p)^{2/p}(x^q + y^q)^{2/q} (exponents p/2, q/2) with equality at (a^{p/q}, b^{p/q}), since
  2 + 2p/q = p. Correct.
- Proposition 4.5 (distance, all p ∈ [2,∞), l. 436–458). Lower bound: Ξ_k = αΘ_1 + βV^#_kΘ_2 ∈ H^{p'}_0 with Θ_1, Θ_2
  dual extremal for Φ and W (or 0 if in H^p). The pairing identity of Proposition 3.3(d) gives the main terms
  αd_Φ + βεd_W. The cross terms vanish by Lemmas 4.2 and 4.3(a) with t = p and t = p', and
  ‖Ξ_k‖^{p'} → α^{p'}‖Θ_1‖^{p'} + β^{p'}‖Θ_2‖^{p'} by Lemma 4.3(b) with t = p' (A = αz̄Θ_1). The choice
  (α, β) = (d_Φ^{p−1}, (εd_W)^{p−1}) gives liminf d ≥ (d_Φ^p + ε^pd_W^p)^{1/p}. Upper bound: Q_1 + εV_kQ_2 ∈ H^p and
  Lemma 4.3(b) with t = p. Correct, including p = 2.
- Proposition 4.6 (Hankel upper bound, the delicate step, l. 461–475). After passing to a subsequence with h_{X_k} → limsup,
  take f_k with ‖f_k‖_q = 1 and ‖H_{X_k}f_k‖ ≥ h_{X_k} − 1/k, and g_k := V^{1/q}_{−r_k}f_k (‖g_k‖_q = 1,
  f_k = V^{1/q}_kg_k). By Lemma 2.1(e), along a further subsequence f_k → f and g_k → g weakly (weak-* if q = ∞), and
  H_Φf_k → H_Φf, H_Wg_k → H_Wg in L². By Proposition 3.3(a), H_{V_kW}f_k = V^{1/2}_kH_Wg_k, so
  H_{X_k}f_k = H_Φf + εV^{1/2}_kH_Wg + o(1). The cross term (H_Φf, V^{1/2}_kH_Wg) → 0 by Lemmas 4.2 and 4.3(a) with t = 2.
  Hence lim h²_{X_k} ≤ ‖H_Φf‖² + ε²‖H_Wg‖² ≤ h_Φ²x² + ε²h_W²y² with x = ‖f‖_q, y = ‖g‖_q. For p = 2, x, y ≤ 1 gives
  h_Φ² + ε²h_W², which is the claim for p = 2. For p > 2, weak convergence in H^q implies weak convergence in L^q, and
  Lemma 4.4 with t = q gives x^q + y^q ≤ 1, so the second form of (4.1) finishes. Both cases are correct; the reduction to
  sequences is legitimate since r_k → 1 is arbitrary (l. 493).
- Proposition 4.7 (Hankel lower bound, p > 2 only, l. 477–491): F_k = αf_1 + βV^{1/q}_kf_2 with maximizing vectors f_1, f_2.
  The two mixed terms αεV^{1/2}_kH_W(V^{1/q}_{−r_k}f_1) and βH_Φ(V^{1/q}_kf_2) tend to 0 in L², because these sequences
  are weakly null in H^q (Lemmas 4.2, 4.3(a), t = q) and by compactness. The remaining cross term tends to 0 as before,
  ‖F_k‖_q^q → α^q + β^q by Lemma 4.3(b), and the choice (α, β) = (h_Φ^{p/q}, (εh_W)^{p/q}) gives the claim. Correct.
  Remark 4.9 correctly says the p = 2 lower bound is not claimed, because Lemma 4.3(b) is unavailable in L^∞.
- Remark 4.10 (l. 507–512): the identity ⟨Ψ, fg^t⟩ = (H_Ψf, ḡ) for f ∈ H^q, g ∈ H²_0, the three-term Hölder inequality
  with exponents p, q, 2, and lower semicontinuity off I_δ(−1) give the displayed bound. Correct as a sketch.
- Theorem 4.8 (l. 495–501) assembles Propositions 4.5–4.7 exactly as stated: distance limit for all p, Hankel limsup for all
  p, Hankel limit for p > 2. Correct.

### 3.5 Theorem A and Corollary B (§5, l. 513–549)
- Theorem A (l. 517–523): ‖εV_rW‖_p = ε‖W‖_p, and by Theorem 4.8 with h_Φ ≤ d_Φ, h_W < d_W,
  limsup h^p ≤ h_Φ^p + ε^ph_W^p < d_Φ^p + ε^pd_W^p = lim d^p. Correct for all p ∈ [2,∞), including Φ ∈ H^p (then
  h_Φ = d_Φ = 0) and Φ weird.
- Corollary B (l. 525–533). (i) Open by Lemma 2.1(d), and dense by Theorem A with W = U ⊕ 0 (Theorem 2.5, Lemma 2.2).
  (ii) Nowhere density: R_p ⊂ {h = d} = R_p ∪ H^p, the complement of the open dense weird set; a closed set with dense
  complement is nowhere dense. Correct. (iii) Φ_0 is respectable and p.b.a. (Example 2.7), Φ_0 + εV_r(U⊕0) is weird for r
  near 1 by Theorem A, and its L^p-distance to Φ_0 is exactly ε, since ‖V_r(U⊕0)‖_p = ‖U‖_p = 1. Correct.
- Remark 5.1 (l. 535–545): pointwise norm εP_r^{1/p}, ess sup ε((1+r)/(1−r))^{1/p}; the gap
  (1+ε^p)^{1/p} − (1+ε^ph_U^p)^{1/p} for p > 2. Correct. The bound "outside I_δ(1)" needs 1 − r < δ/2 and 0 < δ ≤ 2
  (Suggestion S5).
- Remark 5.2 (l. 547–549): see R2.

### 3.6 Theorem C and the matrix lemma (§6, l. 551–599)
- Lemma 6.1 (l. 555–566): with the SVD B = Σλ_jx_jy_j*, equality in |tr(AB)| ≤ Σλ_j‖Ax_j‖ ≤ ‖A‖Σλ_j forces ‖Ax_j‖ = ‖A‖.
  Since ‖A‖² − A*A ≥ 0, this gives A*Ax_j = ‖A‖²x_j for j = 1, 2, so s_1(A) = s_0(A). Correct (a variant of BNP Lemma 4.6,
  arXiv p. 19).
- Lemma 6.2 (l. 568–577): the chain of equalities for a dual extremal function Θ of the p.b.a. Φ, the constant a.e. rank
  of the analytic Θ (minors are analytic, so they vanish either identically or on a null set), rank ≠ 1 by Theorem 2.3,
  then Lemma 6.1. Correct.
- Theorem C (l. 579–583): Weyl's inequality |s_j(X) − s_j(Y)| ≤ ‖X − Y‖ for j = 0, 1 gives
  ‖Φ − Φ_0‖ ≥ max(|ρ − 1|, ρ) ≥ ½ a.e.; then ‖·‖_p ≥ ‖·‖_1. Correct. The last sentence is also correct (‖Φ‖_p > ½ > 0
  gives Φ ∉ H^p).
- The radius is at most 1, via t(U⊕0) (l. 587). Corollary 6.3 (triangle inequality) and Remark 6.4 (lack of uniform
  convexity) are correct.

### 3.7 §9: Lemma 9.1, Proposition 9.2, and the identity V_rV_r = V_s (l. 697, 716–749)
- φ_r∘φ_r = φ_s with s = 2r/(1 + r²) (direct computation), and both branches are positive at 0, so V_rV_r = V_s. Correct.
- Lemma 9.1 (l. 719–732): h of a block-diagonal function is at most the ℓ^p sum. For p > 2 this follows from Hölder in R²
  (exponents p/2, q/2) and the pointwise inequality |f_1|^q + |f_2|^q ≤ |f|^q (q/2 ≥ 1); for p = 2 it is immediate.
  Correct.
- Proposition 9.2 (l. 734–749). h_{V_{−r}z̄} = h_{z̄} = 1 and Lemma 9.1 give h_{Ψ_r} ≤ T. The test function
  G = diag(bV^#_{−r}z, aΘ_U) ∈ H^{p'}_0(M_3) has ⟨Ψ_r, G⟩ = b + aε and ‖G(ζ)‖_{S_1} = a + bP_{−r}^{1/p'} (block-diagonal
  trace norms add), so d ≥ Λ(r). Λ(r) → (1 + ε^p)^{1/p} follows from Lemma 4.3(b) with (a, b) = (ε^{p−1}, 1) and the
  bound Λ ≤ (1 + ε^p)^{1/p} from superadditivity of u^{p'} and ∫P_r = 1. Finally
  V_{−r}(Φ_0 + εV_r(0⊕U)) = Ψ_r. All correct. The result is a sufficient condition (Λ(r) > T), so "the threshold r_0"
  on l. 121 and l. 717 means an admissible value (Suggestion S7). The crossing points in Table 3 use h_asc ≤ h_U and are
  labelled evidence only (l. 751).

### 3.8 Numerics: reruns and independent checks (evidence only; no proof depends on them)
Reruns in `/tmp/audit1/code` (copies of the committed programs):
- `transport_check.py`: output identical to the committed file; maximal error 6.3e-13, so "below 10^{-12}" (l. 678) holds.
- `weird_U.py`: run as documented (`python3 weird_U.py > weird_U.txt`) it used several threads (user time 35 s against
  10 s wall), and the residual columns differed at round-off level (max|U*U − I| = 5.1e-13 instead of 2.2e-13,
  max|AU* − zQ| = 5.3e-14 instead of 3.8e-14). Run with OMP_NUM_THREADS=1 and OPENBLAS_NUM_THREADS=1 exported, the output
  is byte-identical to the committed file. The cause is that `weird_U.py` (l. 12–14), `block_family.py`,
  `family_2x2.py` and `focus_r090.py` import NumPy before importing `bnp_weird`, whose `os.environ.setdefault` calls
  therefore come too late (see R3). All h_asc, d_dual and d_primal values are unaffected.
- `block_family.py`: identical (single-threaded); the values of Λ at l. 751 and in Table 3 match.
- `focus_r090.py`: identical (single-threaded): K = 600 and 900, M = 8192, d_dual = 1.283742, all sixteen starts give
  h_asc = 1.283547 for each K (l. 714).
- `family_2x2.py` (single-threaded, about 13 minutes): every numerical value is identical to the committed file, and the
  only differences are two entries of the timing column (380 s against 379 s, 61 s against 62 s).
- Table 2 matches the committed `family_2x2.txt` and `focus_r090.txt`; Table 1 matches `weird_U.txt`.
Independent checks (`/tmp/audit1/my_checks.py`, `/tmp/audit1/nehari_conv.py`, (a, b) = (0.3, 0.38), M = 4096):
- ‖Ψ(ζ)‖_{S_2} = 1 to 3e-16; the Fourier coefficients of UΨ of index ≥ 0 are below 8.8e-15, and ‖UΨ‖_2² = 1. This
  confirms the explicit maximizing vector in my derivation for Remark 7.3.
- The singular values of H_U on H²(C²) (p = ∞ analogue) are 1, 1, 0.667, … (two-dimensional top space).
- Nehari norms ‖H_{tU−Φ_0}‖_{H²→H²_-}, i.e. dist_{L^∞}(tU − Φ_0, H^∞(M_2)) by Page's theorem. Block Hankel truncations
  with N = 60, 120 and 240 blocks agree to 8 digits (|Û(−k)| < 10^{-16} for k ≥ 200):
  t = 0.5: 0.96186940; t = 1: 1.15193269; t = 2: 2.00000000; t = 5: 5.00000000. All are ≥ t = ess inf‖tU(·)‖, as my
  constant-1 version of Proposition 8.2 requires, and equality holds for t ≥ 2. So the constant 1 appears best possible.
- Pairing and isometry identities of Proposition 3.3 (p = 3, r = 0.7, random trigonometric polynomials, 2^15 points):
  agreement to about 1e-15.

### 3.9 Task 3: quotation, attribution, novelty, the L^∞ question
- Quotation (l. 66–76): word for word identical to the Remark ending BNP §5 (BNP l. 1392–1402; `\be` is `\infty` by
  `classstart.tex` l. 130). Equation number (5.5) and page 24 of arXiv:0805.4366v1 confirmed in the local PDF. The
  last quoted sentence is garbled in BNP itself; the paper says so (l. 77) and reads it as asking whether the function
  (5.5) is an interior point of the respectable set in L^p(M_{m,n}). This is explicitly an interpretation and the natural
  one.
- Attribution: the construction of U, Lemmas 5.2–5.3, Theorems 4.4 and 6.1, the definitions of respectable, weird, order
  and regularly approximable, and Lemma 4.6 (as the model for Lemma 6.1) are credited to BNP. The isometries are credited
  to Forelli, and Brezis–Lieb and Lions are cited for the method. The two patches and the implicit step are labelled as
  additions. All cited BNP numbers and pages match arXiv v1: Lemma 4.1 and Corollary 4.2 p. 15, Lemma 4.3 p. 16,
  Lemma 4.6 p. 19, Theorem 5.4 p. 23, Theorem 6.1 p. 24, Theorem 6.6 p. 28, Definition of order p. 29, Corollary 2.2 p. 8.
- Novelty: l. 127 reads "The results of this paper are new as far as we can tell." This agrees with the literature search
  in `targets/respectable-interior/audit_hostile.md` §4. I independently checked that the citing works of BNP in OpenAlex
  are 7 records = 6 distinct works (Condori 2009, Bessonov 2013, Tan–Qian–Chen 2015, Abakumov–Fedorovskiy 2018,
  Fedorovskiy 2018 in Russian and English, Chiotis–Lykova–Young 2021), as described on l. 126–127.
- The L^∞ question is stated as open: abstract ("remains open"), l. 105 ("We do not know"), Question 8.1 ("remains open"),
  §10 item 1. Proposition 8.2 is presented as partial ("does not settle Question 8.1", l. 667).

### 3.10 Task 4: references and absence of company names
- All 12 references are cited, and the log has no undefined citations. Checked against OpenAlex, all matched: [BNP] JAT
  158(2) 242–278 (2009); [BS] JFA 191(1) 52–122 (2002); [Be] JAT 174, 113–120 (2013); [BL] PAMS 88(3) 486–490 (1983);
  [CLY] Trans. LMS 8(1) 299–412 (2021); [Co] JFA 257(3) 659–682 (2009); [Fo] Canad. J. Math. 16, 721–728 (1964); [Li]
  Ann. IHP Anal. Non Lin. 1(2) 109–145 (1984); [Ne] Ann. of Math. 65(1) 153–162 (1957); [Pr] JAT 116(2) 380–396 (2002);
  [WM] Acta Math. 98, 111–150 (1957). [Pe] (Hankel operators and their applications, Springer Monographs in Mathematics,
  2003) is standard.
- Company names: none in `main.tex`, the PDF text, `STATUS.md` or the code, except the prescribed acknowledgment sentence
  (l. 777). `STATUS.md` l. 12 uses generic wording only.

### 3.11 Task 5: build and metadata
- `pdflatex` run three times on a copy in `/tmp/audit1/build`: every pass exits with 0. The final log has no warnings, no
  undefined references or citations and no overfull or underfull boxes. The result has 16 pages and 462610 bytes.
- The committed `main.pdf` is current: after normalizing CreationDate, ModDate and /ID it is byte-identical to the rebuild.
- Metadata (pdfinfo): Title correct; Author exactly "Curated by Paata Ivanisvili"; Creator and Producer empty.
  `\hypersetup{…, pdfauthor={Curated by Paata Ivanisvili}, pdfcreator={}, pdfproducer={}}` (l. 5) and
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 47). The author line and the running heads are not capitalized.
- The last line before the bibliography is exactly the prescribed acknowledgment sentence: l. 776 is
  `\subsection*{Acknowledgments}`, l. 777 is the sentence, l. 779 is `\begin{thebibliography}{CLY}`. In the PDF it is the
  last text before "References". There is no other mention of companies, AI labs or agents in the paper. No auxiliary
  build files are in the paper directory.

## 4. Statements beyond the verified list: own derivations (written BEFORE reading the paper's proofs of §§7–8)

The text of §4.1 and §4.2 was written into this file at 06:50–06:52 UTC, before I read the proofs on l. 613–627 and
l. 647–667. At that point I had read only the definitions of §7 and the statements of Lemma 7.1, Proposition 7.2, Remark 7.3,
Question 8.1 and Proposition 8.2. The only later addition there is the paragraph marked "added after the derivation".

### 4.1 2(a) Lemma 7.1, Proposition 7.2, Remark 7.3 (order > k)
Setting (paper l. 603–607, BNP §6): for Φ ∈ L^p(M_n), 1 ≤ k ≤ n, H^{k}_Φ F = P_-(ΦF) on H^q(S_2^{n,k}); order = least k with
‖H^{k}_Φ‖ = d_Φ; ‖H^{k}_Φ‖ is nondecreasing in k (pad with zero columns), and ‖H^{n}_Φ‖ = d_Φ [BNP Thm 6.1], so
"order > k" ⟺ ‖H^{k}_Φ‖ < d_Φ.

*Lemma 7.1.* For F = [F_1,…,F_k] put vec F = (F_1;…;F_k) ∈ H^q(C^{nk}). Pointwise |vec F(ζ)|_{C^{nk}} = ‖F(ζ)‖_{S_2}, so vec is
an isometry of H^q(S_2^{n,k}) onto H^q(C^{nk}) (also of L^2(S_2^{n,k}) onto L^2(C^{nk}), commuting with P_-, which acts
entrywise), and vec(ΦF) = (I_k⊗Φ) vec F. Hence vec ∘ H^{k}_Φ = H_{I_k⊗Φ} ∘ vec and ‖H^{k}_Φ‖ = h_{I_k⊗Φ}.
Distance: if Q is a best approximant of Φ then I_k⊗Q ∈ H^p(M_{nk}) and ‖(I_k⊗(Φ−Q))(ζ)‖ = ‖(Φ−Q)(ζ)‖, so d_{I_k⊗Φ} ≤ d_Φ;
conversely for any Q̃ ∈ H^p(M_{nk}) its (1,1) block Q̃_{11} ∈ H^p(M_n) and compression gives
‖(I_k⊗Φ − Q̃)(ζ)‖ ≥ ‖(Φ − Q̃_{11})(ζ)‖, so d_{I_k⊗Φ} ≥ d_Φ. **VALID.**

*Proposition 7.2.* Openness: Φ ↦ I_k⊗Φ is a linear isometry L^p(M_n) → L^p(M_{nk}), and by Lemma 7.1
O_{>k} = {Φ : I_k⊗Φ weird}, the preimage of the open weird set of L^p(M_{nk}) (Lemma 2.1(d)). (Directly: both Φ ↦ ‖H^{k}_Φ‖
and Φ ↦ d_Φ are 1-Lipschitz, since ‖AF‖_{S_2} ≤ ‖A‖‖F‖_{S_2}.) Density: V_r acts by composition and a scalar factor, so
I_k⊗(Φ + εV_rW) = I_k⊗Φ + εV_r(I_k⊗W). If W ∈ O_{>k}, then I_k⊗W is weird in L^p(M_{nk}), and Theorem A in L^p(M_{nk})
(stated and proved for arbitrary sizes) gives r_0 with I_k⊗Φ + εV_r(I_k⊗W) weird for r ∈ (r_0,1), i.e.
‖H^{k}_{Φ+εV_rW}‖ < d_{Φ+εV_rW}, i.e. Φ + εV_rW ∈ O_{>k}, at L^p-distance ε‖W‖_p from Φ. So O_{>k} is empty or open and
dense. (For k = n the set is empty by BNP Thm 6.1; the statement is then trivially true.) **VALID.**

*Remark 7.3 (U ⊕ 0 ∈ L^p(M_n), n ≥ 2, has order exactly 2).* Order > 1: U ⊕ 0 is weird (Thm 2.5 + Lemma 2.2(a)), and order 1
⟺ respectable. Order ≤ 2: always ‖H^{2}_Φ‖ ≤ d_Φ (subtract a best approximant; QF ∈ H^2 columnwise; Hölder). For the lower
bound take F = Ψ (2×2, from B = Ψ*Ψ), padded with n−2 zero rows. Pointwise ‖Ψ(ζ)‖²_{S_2} = tr(Ψ*Ψ) = tr B = 1, so
‖F‖_{L^q(S_2)} = 1 for every q ∈ (2,∞]. Moreover Ψ*U* = Ψ^{-1}AU* = Ψ^{-1}zQ ∈ H^∞_0(M_2), so UΨ = (Ψ^{-1}zQ)* has entries in
conj(zH^∞) ⊂ H^2_-; hence H^{2}_{U⊕0}F = (UΨ; 0) and ‖H^{2}_{U⊕0}F‖_2² = ∫tr(Ψ*U*UΨ) = ∫tr B = 1 = d_{U⊕0}. So the order is
exactly 2 — with an explicit maximizing vector, for every p ∈ [2,∞) including p = 2, and without BNP Thm 6.1 (alternatively:
BNP Thm 6.1 for the 2×2 function U plus padding by zero rows). **VALID.**

### 4.2 2(b) Proposition 8.2 (2×2 p-badly approximable weird G)
Claim: ‖G − (Φ_0 − Q)‖_∞ ≥ ½ ess inf ρ, ρ = ‖G(·)‖, for every Q ∈ H^p(M_2). My derivation gives the stronger constant 1.
Assume c := ess inf ρ > 0 (otherwise trivial).
1. By Lemma 6.2, s_0(G) = s_1(G) = ρ a.e., so |G(ζ)x| = ρ(ζ)|x| for x ∈ C².
2. By BNP Thm 6.1, ‖𝐇_G‖ = d_G = ‖G‖_p; a maximizing vector F ∈ H^q(S_2^2), ‖F‖_q = 1, exists (Lemma 2.1(e) applied to
   H_{I_2⊗G} via Lemma 7.1; weak-* for q = ∞). Then d_G = ‖P_-(GF)‖_2 ≤ ‖GF‖_2 = ‖ρ‖F‖_{S_2}‖_2 ≤ ‖ρ‖_p‖F‖_q = d_G, so
   GF ∈ H^2_-(M_2); both columns F_1, F_2 lie in K := {f ∈ H^q(C²) : Gf ∈ H^2_-(C²)}.
3. F_1, F_2 are linearly independent over C: if F = f w^t (f ∈ H^q(C²), w ∈ C² constant), then
   d_G = ‖𝐇_G F‖_2 = |w|‖H_G f‖_2 ≤ |w| h_G ‖f‖_q = h_G ‖F‖_q = h_G < d_G. Hence some f = aF_1 + bF_2 ≠ 0 has f_1(0) = 0.
4. Put Ξ := f (Gf)* = f · conj(Gf)^t. Since conj(Gf) ∈ H^2_0(C²) and f ∈ H^q, Ξ ∈ H^{p'}_0(M_2) (1/q + 1/2 = 1/p'), with
   ‖Ξ(ζ)‖_{S_1} = |f||Gf| = ρ|f|², tr(GΞ) = |Gf|² = ρ²|f|². Further ⟨Q,Ξ⟩ = 0 for Q ∈ H^p, and
   ⟨Φ_0,Ξ⟩ = ∫ z̄ Ξ_{11} dm = (Ξ_{11})^(1) = 0, because Ξ_{11} = f_1 · conj((Gf)_1) is a product of two functions vanishing at 0.
5. With Y := G − (Φ_0 − Q): ∫ρ²|f|² = ⟨Y,Ξ⟩ ≤ ‖Y‖_∞ ∫ρ|f|², so ‖Y‖_∞ ≥ ∫ρ²|f|² / ∫ρ|f|² ≥ ess inf ρ.
The "Consequently" part: G := Φ − Q is p.b.a. and weird (Lemma 2.1(b)) and G − (Φ_0 − Q) = Φ − Φ_0. So the statement of
Prop. 8.2 holds, even with ½ replaced by 1. Sanity check: for G = tU, K ⊃ {Ψv : v ∈ C²}; by Nehari–Page the bound says
‖H_U − t^{-1}H_{Φ_0}‖_{H²→H²_-} ≥ 1, consistent with H_U attaining its norm 1 on a 2-dimensional subspace and H_{Φ_0} having
rank one. **Statement VALID (constant improvable to 1)**; comparison with the paper's proof below.

(Two notes added after the derivation: in step 4, f_1(0) = 0 and conj((Gf)_1) ∈ conj(zH^2) make Ξ_{11} vanish at 0 to
order two, so its Fourier coefficient of index 1 is zero. In step 5 the integrals are finite because f ∈ H^q and ρ ∈ L^p.)

### 4.3 Comparison with the paper's proofs (read after the derivations above)
- Lemma 7.1 (l. 613–615): same proof (vec; I_k⊗Q; compression). Agrees. **VALID.**
- Proposition 7.2 (l. 621–623): same proof (preimage of the open weird set under the isometry Φ ↦ I_k⊗Φ; Theorem A for
  I_k⊗W in M_{nk}). Agrees. **VALID.**
- Remark 7.3 (l. 626–627): uses BNP Theorem 6.1 for the 2×2 function U plus zero rows, which is my alternative route; the
  upper bound ‖H^{2}‖ ≤ d is the monotonicity sentence of l. 607. Agrees. **VALID.** (Optional: explicit maximizing
  vector Ψ ⊕ 0, Suggestion S2.)
- Proposition 8.2 (l. 647–665): steps 1–3 as mine (maximizing vector F of 𝐇_G, the space K_G, dim K_G ≥ 2, x ∈ K_G with
  x_1(0) = 0). The last step differs: from Yx ∈ H² and Gx ∈ H²_- the paper uses the triangle inequality,
  (c − δ)‖x‖_2 ≤ ‖Yx‖_2 ≤ δ‖x‖_2, so δ ≥ c/2. This is correct. Since Yx ⊥ Gx in L²(C²),
  ‖Gx‖²_2 ≤ ‖Yx‖²_2 + ‖Gx‖²_2 = ‖(Y − G)x‖²_2 ≤ δ²‖x‖²_2 gives δ ≥ c directly, so the constant ½ can be replaced by 1. This
  agrees with my dual-test-function derivation, and the numerics of §3.8 (G = 2U) indicate that 1 is best possible.
  **VALID** (the constant in the proof is not sharp; Suggestion S1). The small remaining points of the proof are correct:
  "unitarily equivalent" on l. 650 should read "isometrically equivalent", since vec is an isometry of H^q(S_2^{2,2}) onto
  H^q(C^4) with q ≠ 2 in general (S3), and the letter c is used for two objects on l. 656 and l. 658 (S9).

**Verdicts beyond the verified list:** Lemma 7.1 VALID; Proposition 7.2 VALID; Remark 7.3 VALID; Proposition 8.2 VALID
(constant improvable from ½ to 1).

## 5. Required changes

**R1 (abstract, l. 53; overclaim at p = 2).** Replace the sentence "As the arc shrinks, the distance and the Hankel norm of
the sum of a fixed function and a transplanted one decouple as $\ell^p$ sums." by:
"As the arc shrinks, the distance from the sum of a fixed function and a transplanted one to the Hardy class decouples as
an $\ell^p$ sum of the two distances, while its Hankel norm is asymptotically at most the corresponding $\ell^p$ sum of
the two Hankel norms, with equality in the limit for $p>2$."
Reason: for p = 2 the paper proves only the limsup bound (Proposition 4.6, Remark 4.9) and lists the limit as open
(§10 item 5, l. 774). The introduction (l. 107–111) is already correct.

**R2 (Remark 5.2, l. 548; misstatement of BNP Theorem 4.4).** Replace "and they show that the respectable functions are
exactly the functions in the $L^p$-closure of the regularly approximable ones \cite[Theorem~4.4]{BNP}." by:
"and they show that a function $\Phi\notin H^p(\M_{m,n})$ is respectable if and only if it lies in the $L^p$-closure of
the regularly approximable functions \cite[Theorem~4.4]{BNP}."
Reason: the closure also contains H^p; for instance Φ_0 is regularly approximable, and so is εΦ_0, which tends to 0 ∈ H^p.
The next sentence ("In particular every regularly approximable function is respectable …") remains correct.

**R3 (§9, l. 671 and the programs; reproducibility).** The sentence "each runs on one core" is false for the committed
`weird_U.py`, `block_family.py`, `family_2x2.py` and `focus_r090.py`. They `import numpy` (l. 12, 11, 13, 11
respectively) before `from bnp_weird import …`, so the `os.environ.setdefault(…, "1")` calls in `bnp_weird.py` (l. 18–19)
run only after NumPy has loaded its BLAS library, which reads these variables when it is loaded. Run as documented on a multicore machine, `weird_U.py` uses several
threads and prints max|U*U − I| = 5.1e-13 and max|AU* − zQ| = 5.3e-14 instead of the values 2.2e-13 and 3.8e-14 quoted on
l. 680. Fix: in each of these four programs, put
```python
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
```
before `import numpy as np` (as `transport_check.py` already does, l. 8–13). The committed outputs need no change: I
verified that single-threaded runs reproduce `weird_U.txt`, `block_family.txt` and `focus_r090.txt` exactly, and
`family_2x2.txt` up to the timing column (§3.8). Alternatively keep the code and change l. 671 to "… and is run as
\texttt{OMP\_NUM\_THREADS=1 OPENBLAS\_NUM\_THREADS=1 python3 name.py > name.txt}".

## 6. Optional suggestions

- **S1 (Proposition 8.2, constant 1).** Replace l. 662 by: "On the other hand $Yx\in H^2(\C^2)$ and $Gx\in H^2_-(\C^2)$
  are orthogonal in $L^2(\C^2)$, so $\delta^2\|x\|_2^2\ge\|(Y-G)x\|_2^2=\|Yx\|_2^2+\|Gx\|_2^2\ge\|\rho\,|x|\|_2^2\ge
  c^2\|x\|_2^2$. Since $x\ne0$, we get $\delta\ge c$." The display on l. 659–661 is then no longer needed; it suffices
  to say that $Yx\in H^2(\C^2)$. Then delete "\tfrac12" on l. 642 and "\frac12" on l. 644, and on
  l. 667 replace "$\essinf\rho\le2\delta$" by "$\essinf\rho<\delta$", "$4\delta^2$" by "$\delta^2$", and "at least
  $\frac12$" by "at least $1$". One could add that the constant 1 is best possible numerically: for G = 2U the
  L^∞-distance from 2U − Φ_0 to H^∞(M_2), computed as a Hankel norm by Page's theorem, is 2.00000000 = ess inf ρ (§3.8).
  `STATUS.md` and the notes would change accordingly.
- **S2 (Remark 7.3, l. 626).** Give the explicit maximizing vector: F = Ψ padded with n − 2 zero rows has
  ‖F(ζ)‖_{S_2} = (tr B)^{1/2} = 1, and UΨ = (Ψ^{-1}zQ)* ∈ H²_-(M_2), so ‖H^{2}_{U⊕0}F‖_2 = 1 = d_{U⊕0}. This avoids
  BNP Theorem 6.1 and its p = 2 adjustment.
- **S3 (l. 650).** "unitarily equivalent" → "isometrically equivalent" (vec is an isometry of H^q(S_2^{2,2}) onto
  H^q(C^4)).
- **S4 (Remark 3.4, l. 364).** Add "with $V^\#_\psi:=\bar c\,R_{\bar\mu}V^\#_rR_\lambda$ in part (d)".
- **S5 (Remark 5.1, l. 540).** Add the conditions of Lemma 3.1(e): "… outside $I_\delta(1)$ when $0<\delta\le2$ and
  $1-r<\delta/2$".
- **S6 (Lemma 3.2(i), l. 318).** "because $\phi_r$ maps null sets of $\T$ to null sets" → "because $\phi_r$ and
  $\phi_r^{-1}=\phi_{-r}$ map null sets of $\T$ to null sets".
- **S7 (l. 121 and l. 717).** "the threshold $r_0$" → "an admissible $r_0$" (Proposition 9.2 gives a sufficient value,
  not the least one).
- **S8 (notation).** Q denotes both the Wiener–Masani factor in U = z̄Q^{-1}A (§2.4, Theorem 2.5, Proposition 9.2) and a
  generic analytic approximant (Lemma 2.1, Theorem C, Corollary 6.3, Proposition 8.2), and (a, b) denotes both the
  parameters of B and the maximization variables of Proposition 9.2 (l. 738 and l. 744 against l. 751). Renaming one of
  each would help.
- **S9 (Proposition 8.2 proof, l. 656 and l. 658).** The letter c is the constant vector of l. 656 and ess inf ρ on
  l. 658; rename the vector, e.g. $w$.
- **S10 (§9 intro, l. 680).** Even with R3 fixed, the residuals are machine-dependent at round-off level; "of order
  $10^{-13}$" would be a more robust phrasing than the exact bounds.

## Re-review (round 1)

**Versions checked:**
- `main.tex` md5 bc7af58d49deeb668b170bf19b36c3f1 (819 lines);
- `main.pdf` md5 afcd015320de914d8ad439d66d4b49ce (16 pp.);
- `REVISIONS.md`, `STATUS.md` and `code/` as in the working tree.

**Method.**
- I took a line diff of `main.tex` against the audited version (md5 16aa988f…). Exactly the 18 lines listed in
  `REVISIONS.md` changed: l. 49, 53, 121, 318, 364, 540, 548, 650, 656, 680, 694, 717, 738, 744, 746, 748, 751 and
  771. Every change is inside a line, so old and new line numbers coincide.
- To check the items of paper audit 2, I read only its "Required changes" and "Optional suggestions" sections, for this
  re-review. My audit above had already been filed.

**Verdict: PASS (no required change remains).**

### 1. Required changes

*This audit.*
- **R1 (abstract, l. 53): applied correctly and completely.**
  - The abstract now states the distance limit for every p. For the Hankel norms it states the limit for p > 2 and
    only an asymptotic upper bound for p = 2.
  - This is exactly Theorem 4.8 (Propositions 4.5–4.7) and Remark 4.9, and it agrees with Question 5 of §10.
  - "The two distances" and "the two Hankel norms" are d_Φ, ε d_W and h_Φ, ε h_W, by Proposition 3.3.
- **R2 (l. 548): applied verbatim.** The sentence is correct: it is BNP Theorem 4.4, (i) ⟺ (ii), for Φ ∈ L^p∖H^p.
- **R3 (l. 671 and `code/`): applied correctly and completely.**
  - *The change.* `weird_U.py`, `block_family.py`, `family_2x2.py` and `focus_r090.py` now set `OMP_NUM_THREADS` and
    `OPENBLAS_NUM_THREADS` before `import numpy` (l. 10–16, 12–17, 11–17 and 9–15 respectively). They use
    `setdefault`, so a value the user has set explicitly is respected.
  - *Unchanged files.* `bnp_weird.py` and `transport_check.py` already did this and are unchanged. Since the audited
    commit, only these four `.py` files changed in `code/`; the five output files are untouched.
  - *Thread probe.* For each of the six programs I ran the preamble up to `import numpy`, followed by a matrix product.
    No thread variable was set in the environment, and two cores were allowed. Each program's process then had 1
    thread; bare NumPy had 2.
  - *Reruns.* I reran the five programs that write output files, each pinned to one core, with no thread variable
    exported. `block_family.txt` and `transport_check.txt` are byte-identical to the committed files. `weird_U.txt` and
    `focus_r090.txt` differ only in wall-clock entries. `family_2x2.txt` (13 lines) differs only in its timing column
    and the timing of its line 4; CPU time 773 s, wall-clock time 906 s.
  - In every rerun, CPU time was at most wall-clock time.
  - The sentence "each runs on one core" (l. 671) is now true.

*Paper audit 2.*
- **R1 (l. 121 and l. 717): applied correctly and completely.**
  - New wording at l. 121: "a sufficient condition for weirdness, and hence an admissible value of $r_0$ in Theorem A,
    is given in terms of $h_U$ and one-dimensional integrals".
  - New wording at l. 717: "an admissible value of $r_0$ in Theorem A can be expressed through $h_U$ and
    one-dimensional integrals".
  - Both are correct. By Proposition 9.2, Ψ_r is weird whenever Λ(r) > T. Since Λ(r) → (1 + ε^p)^{1/p} > T as r → 1,
    the value sup{r : Λ(r) ≤ T} < 1 is admissible.
  - The word "threshold" no longer occurs.
- **R2 (l. 751 and l. 771): applied correctly and completely.**
  - Λ(r) is now described as a maximum, over the ratio x/y, of quotients built from the one-dimensional integrals
    ∫(x + y P_r^{1/p'})^{p'} dm. This is exact, because the quotient is homogeneous of degree 0 in (x, y).
  - The singular "a one-dimensional integral" no longer occurs.
  - The md5s in `STATUS.md` are updated, as audit 2 asked.

### 2. Applied optional changes: correct, no new unconditional claim
- **S3 (l. 650):** "isometrically equivalent". ✓
- **S4 (l. 364):** the remark now defines V^#_ψ := c̄ R_μ̄ V^#_r R_λ. ✓
  - The duality ⟨V_ψΦ, V^#_ψΘ⟩ = ⟨Φ, Θ⟩ follows from Proposition 3.3(d). The pairing is bilinear, |c| = 1, and
    rotations preserve the pairing, the L^{p'}(S_1) norm and H^{p'}_0.
  - The change only makes explicit what the remark already claimed.
- **S5 (l. 540):** "for 0 < δ ≤ 2 and 1 − r < δ/2". These are the hypotheses of Lemma 3.1(e), and they only restrict
  the claim. ✓
- **S6 (l. 318):** "φ_r and φ_r^{-1} = φ_{−r} map null sets". ✓
- **S8, second half (same as audit 2's O1; l. 738, 744, 746, 748, 751):** (a, b) → (x, y) throughout Proposition 9.2
  and its proof. ✓
  - The same renaming is made in `LB` of `block_family.py`; its output is unchanged.
  - Now (a, b) means only the parameters of B.
  - The last step of the proof is now literally the first inequality of (4.1) with (a, b) = (ε, 1).
- **S9 (l. 656):** the constant vector c is renamed w. ✓
  - The letter c at l. 658 (ess inf ρ) is now unambiguous.
  - The vector x mentioned after the proposition (l. 667) is the x of l. 658, so it is unaffected.
- **S10 (l. 680):** "of order $10^{-13}$ or smaller". ✓
  - This is a weaker statement.
  - It covers both the single-threaded values in the outputs (2.2e-13 and 3.8e-14) and the multithreaded values I
    obtained in the audit (5.1e-13 and 5.3e-14).
- **Audit 2's O3 (l. 751):** ✓
  - The new sentence is hedged: "suggests", "the monotonicity of Λ is not proved", "evidence only".
  - Its factual part, "At the sampled radii Λ(r) increases with r", is confirmed by `block_family.txt`. Λ is strictly
    increasing over the seven sampled radii for all four pairs (p, ε).
- **Audit 2's O4 (l. 694):** ✓
  - "1 − h_U ≤ 1 − h_asc" is the correct direction, since h_asc ≤ h_U.
  - The extremes of Table 1, 0.004552 and 0.023622, lie between 0.004 and 0.024.
  - The condition "if the ascent finds the maximum" is stated explicitly.
  - The sentence agrees with Remark 2.6 (l. 257, "computed values").
- **Audit 2's O6 (l. 771):** ✓
  - The audited text already said that Proposition 9.2 shows Φ_0 is not interior for m, n ≥ 3.
  - The new conditional sentence is correct. Suppose h̄ is a rigorous bound with h_U ≤ h̄ < 1, and put
    T̄ = (1 + ε^p h̄^p)^{1/p}. Then T ≤ T̄ < (1 + ε^p)^{1/p}, so sup{r : Λ(r) ≤ T̄} is an explicit admissible r_0.
- **Audit 2's O7 (l. 49):** the secondary MSC classes 41A50 (best approximation) and 47A56 (operator-valued functions)
  fit the content. ✓
- **Docstrings:** they agree with the code and the paper. ✓
  - `weird_U.py`: single core, a few seconds.
  - `block_family.py`: one-dimensional integrals, maximization over the direction of (x, y).

### 3. Declined items: reasons sound
- **S1 (constant 1 in Proposition 8.2):** this was an optional strengthening and would be a new claim. The text claims
  only the constant ½ ("at least ½", l. 667) and nowhere says that ½ is sharp. Sound.
- **S2 (remark on UΨ):** optional; the present proof of Theorem 2.5 is complete. Sound.
- **S8, first half (two meanings of Q):** sound.
  - The factor Q appears in §2.4, Theorem 2.5, §9.1 and Proposition 9.2.
  - The approximant Q appears in Lemma 2.1, Proposition 4.5, Remark 5.2, Corollary 6.3, Lemma 7.1, Proposition 8.2,
    and the definition of d_primal at l. 676.
  - The two never occur in the same statement or proof. The approximant at l. 676 and the factor at l. 680 are four
    lines apart, but in different subsections (the introduction of §9 and §9.1), and each is defined where it is used.
- **Audit 2's O2:** a closed form for Λ(r) would rest on unproved quasi-concavity. Sound.
- **Audit 2's O8 (the engine banner key of the PDF):** sound. The key names only the TeX engine and its distribution:
  no company, product or person. The writing rule requires Creator and Producer to be empty, and they are.
- **Audit 2's O9:** an additional reference would need a bibliographic check, and it is optional. Sound.

### 4. Build, PDF currency, metadata, writing rule
- **Build:**
  - I ran three `pdflatex` passes on a copy of `main.tex` in /tmp; each exited with status 0.
  - The final log has no warning, no undefined reference or citation, and no overfull or underfull box.
  - The auxiliary files were created only in /tmp and have been removed. The paper directory contains none.
- **PDF currency:** the committed PDF is current.
  - The rebuilt PDF (16 pp., 464130 bytes) is byte-identical to the committed `main.pdf` after normalizing
    CreationDate, ModDate and the document ID.
  - The two `pdftotext` outputs are identical and contain no "??".
- **Metadata:**
  - Author is exactly "Curated by Paata Ivanisvili", Creator and Producer are empty, and Title is unchanged.
  - `\hypersetup` (l. 5) and `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 47) are unchanged.
- **Writing rule:**
  - I ran a case-insensitive search over all files of `paper/respectable-interior/` for the names of companies, labs
    and products, and for e-mail addresses and URLs.
  - In `main.tex` it finds only l. 777, the prescribed acknowledgment sentence, which is unchanged. In the PDF text it
    finds only the rendering of that sentence. It finds nothing in any other file.
  - The sentence is still the last line before `\begin{thebibliography}`, and the last text before "References" in the
    PDF.
  - `STATUS.md` and `REVISIONS.md` mention companies and software agents only generically ("no other mention …"),
    without names.

### 5. Code reruns
- At most two cores were used throughout, each process pinned with `taskset`; see R3 above.
- The core was shared with other load, so wall-clock times were longer than the committed ones. For example,
  `focus_r090.py` took 93 s of CPU time and 276 s of wall-clock time. The numbers are unaffected.

**Remaining required changes: none.**
