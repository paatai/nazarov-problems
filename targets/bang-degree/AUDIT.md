# AUDIT — target `bang-degree` (problems N143, N144, N145)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-20 23:57 PT)
`constructor_A.md` (md5 4c717c82…, 610 lines, v4) and `code_A/` (check_lemma45.py, results_lemma45.txt). It was written by
the relaunched constructor (bc-dbc0465b); the first constructor (bc-560ea44f) crashed before saving.

**Setting** (NSV, Math. Scand. 95 (2004), §1):
- C_A is the normalized Denjoy–Carleman class on [0,1]: ‖f^{(j)}‖ ≤ M_j = Π_{i≤j} A(i), with A non-decreasing (log-convex M).
- The Bang degree is 𝔫_f = N_A(‖f‖) := max{N : Σ_{log(1/‖f‖)<j≤N} 1/A(j) < e}.
- φ is a real-analytic diffeomorphism of [0,1], and κ = max|φ′|.
- An admissible class is a log-convex A′ with C_A∘φ ⊂ C_{A′}.

**Claims for N145** (the sheet's precise question asks for an admissible class with 𝔫_{f∘φ} ≤ C𝔫_f + C′):
- **Theorem 4.3:** if M_k ≤ α^k k!, the linear bound holds in the class A′ = j/r.
- **Proposition 4.4:** if A(j)/j → ∞, for every δ > 0 some admissible class has N_{A′} = N_A^{((κ+δ)e)}, i.e. threshold (κ+δ)e.
- **Lemma 4.12, extremal functions with bounded loss:** sup_{f∈C_A} ‖(f∘φ)^{(j)}‖ ≥ κ′^j M_j e^{−E} for every κ′ < κ. It uses
  only A(j)/j → ∞, via the test functions a·Re(i^{−j}e^{iλΨ∘φ^{−1}}) and positivity in the rotated variable.
- **Lemma 4.7, window lemma:** S_{A′}(L,N) ≤ q^{−1}S_A(L,N) + o_L(1), uniformly over all log-convex M′ ≥ c q^j M_j.
- **Theorem 4.8 / 4.13:** if A(j)/j → ∞, Σ1/A = ∞ and κ > 1, then every admissible class has N_{A′} ≥ N_A^{(θ)} for every
  θ < κe. So the linear bound fails for every admissible class; the invariance that holds is the threshold change e ↦ κe,
  sharp in both directions.
- **Dichotomy:** the linear bound holds iff sup A(j)/j < ∞, for every quasianalytic A with A(j)/j bounded or tending to ∞.
  Undecided: weights with growth spurts.
- **For A = j log j:** the sharp distortion is N_{A′} = N_A^{e^{e(κ−1)}+o(1)}.

**Claims for N143:**
- **Proposition 5.1, an exact fixed-class formula:** with ‖P‖_{C_A} = 1, max_{deg P ≤ d} 𝔫_P = N_A(e^{−Λ_A(d)}), attained by a
  rescaled Chebyshev polynomial. This uses V. A. Markov's inequality.
- **Corollary 5.2:** the maximum is e^{e/r}·2 arcsinh(√r)·d(1+o(1)) in the Cauchy class, and d^{e^e+o(1)} for j log j.
- **Remark 5.3:** 𝔫_f/𝔅_f → e^{e/r}.

**Claims for N144:**
- **Proposition 5.4, a product rule** via NSV Theorem B: linear in the Cauchy class, polynomial for j log j.
- **Proposition 5.5:** a derivative rule for functions with a zero.

**Numerics:** Lemma 4.5 was checked for j ≤ 280 (pre-asymptotic).

**Literature, by the constructor:**
- known: the qualitative composition theory (Rainer–Schindl) and the dilated-weight upper bounds (Rainer 2026);
- not found: any lower bound for the Bang degree under a change of variables.

**Sheet:** no change until verification. The proposals are in §7 of the report.

**Next:** a hostile audit (`audit_hostile_A.md`) and a blind reconstruction A from the statements-only brief
`blind_statements_A.md` (claims B1–B10).

## Hostile audit A (2026-12-21 00:35 PT)
`audit_hostile_A.md` (md5 bd331d6c…, 412 lines) and `code_audit_A/` (5 scripts with outputs), by bc-c4c28f54. The
audited file is constructor_A.md md5 4c717c82… (v4, 610 lines), unchanged. The auditor did not read the blind.

**No result is INVALID.**
- **VALID:** Lemmas 4.1, 4.2, 4.7, 4.12; Theorems 4.3, 4.8, 4.13; Propositions 4.4, 5.1 (with ‖P‖_{C_A} = 1) and 5.5;
  Corollaries 4.6 (via Theorem 4.13, with no regularity), 4.9(i)–(iii) and 5.2(a)–(c); Remarks 4.10 and 5.6. Lemma 4.5 is
  superseded by Lemma 4.12.
- **VALID WITH FIXES:**
  - **F1, Proposition 5.4** (one proof step; the statement is unchanged). Read literally, NSV Theorem B fails when 𝔫_f = 0.
    Counterexample: A(j) = j/e, f = ½ + 0.3x, E = [0, 0.1]. Its proof runs verbatim for every integer n ≥ max(𝔫_f, 1);
    use it in that form.
  - **F2, Corollary 4.9(iv)** and §7 N145 item 5 (wording). Replace "N_{A′} = N_A^{γ(φ)+o(1)} is the best possible
    distortion" by: no admissible class has a smaller limiting exponent, every exponent γ′ > γ(φ) is attained, and
    γ(φ) > 1 unless φ ∈ {x, 1−x}. A single class attaining γ is not proved.
  - **F3, Remark 5.3 and §6** (citation). Change ⌊en⌋ to ⌊Cen⌋, which is what Rainer 2023 §6.1 proves.
  - **F4, the remark after Lemma 4.7** (wording). Replace "the defect is o(1) exactly when A(j)/j → ∞" by "o(1) when
    A(j)/j → ∞; for A(j) = j it is not (defect (e−2)/q + o(1))". The "only if" direction is unproved and unused.
- **Numerics** (evidence only):
  - an independent Lemma 4.12 implementation reproduces E_eff and R_j exactly;
  - the window lemma has no violations for L ≤ 3000;
  - the Markov equality holds for T_d;
  - 2 arcsinh(√r) is confirmed;
  - the Theorem B counterexample at 𝔫_f = 0 is confirmed.
- **Literature:** the constructor's citations are accurate, except the ⌊Cen⌋ point (F3).
  - The auditor's own search found no prior lower bound for composition in Denjoy–Carleman classes, and no
    change-of-variables statement for the Bang degree.
  - New related item: Bhowmik–Pradhan, arXiv:2606.04530. It uses the NSV Bang degree in charts of quasianalytic manifolds,
    with unspecified dilation constants, and makes no comparison.
- **Novelty:**
  - New as far as we can tell (the main contribution, the sharp threshold κe and the dichotomy): Lemmas 4.5/4.12 and 4.7,
    Theorems 4.8 and 4.13, Corollary 4.9(ii)–(iv).
  - Folklore level: Theorem 4.3 and Proposition 4.4.
  - Elementary: Proposition 5.1 and Corollary 5.2 (N143), and Proposition 5.5.
  - Modest: Proposition 5.4.
- **Sheet wording:** recommended LaTeX for N145, N143 and N144 is in §"Recommended sheet wording" of the audit. For N143 it
  also suggests citing Rainer 2023 §6.1 (⌊en²⌋ for real polynomials with an adapted weight) and softening "Neither paper
  bounds…".

**Status:** passes, with F1–F4 to be applied in the recorded statements. The verdict waits for blind A (bc-8140629d).
