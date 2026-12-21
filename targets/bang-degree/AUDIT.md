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
