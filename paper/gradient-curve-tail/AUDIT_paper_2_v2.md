# Paper audit 2 (version 2): gradient-curve-tail (N064)

- **Paper:** "Tails of the length of the gradient curve to the sink for the Gaussian entire function potential",
  `paper/gradient-curve-tail/main.tex` / `main.pdf`, **version 2** (23 pp.), commit 59151efa.
- **md5 checked at the start:** `main.tex` 1d483bff8094f3feb099d357083e4177 (matches), `main.pdf`
  d0a00d64b1ba448952f8fa2ae79f399d (matches).
- **Independence:** independent of paper audit 1 v2 (not read; neither `AUDIT_paper_1_v2.md` nor `code_audit1_v2/` was
  opened, and there was no coordination).
- **Status:** COMPLETE
- **Files written by this audit:** this report, and the scratch directory `code_audit2_v2/`: `audit2_checks.py` (my own
  independent checks, 50-digit arithmetic) with its output `audit2_checks.txt`, and `sim_flow_400k.txt`,
  `check_grid_100k.txt` (reduced reruns of the committed simulations). Builds and reruns were done in `/tmp/aud2v2/`.

## Verdict: PASS WITH FIXES (3 required fixes, all textual; no mathematical error)

Theorem D (Λ(R) ≤ 26 R^{3/2}(log R)^{1/4} for R ≥ 5·10¹¹, and limsup Λ(R)/(R^{3/2}(log R)^{1/4}) ≤ 4(6 + 1/π)) and
Corollary 1.1 (the window for R ≥ 2 with C_0 = 10¹⁹, and the ratio of the length and distance tails tends to ∞) are
correct as stated. I re-derived every lemma of the new Section 6 by hand: the tentacle lemma, the construction, the
robust spiral theorem, the cost bound, the constant 26 and the threshold 5·10¹¹. I also recomputed all numerical
constants with my own script, which includes a direct quadrature of the model function. The flagged bound 0.52 in
Remark 6.12 is rigorous: it needs only C ≥ 1, vC ≤ 0.01 and v ≤ 0.01, all of which are available, so no weakening is
needed. The build is clean and reproduces the committed PDF up to dates and /ID, and all code reruns reproduce the
committed outputs.

Required fixes (exact text in H):

- **R1** (`main.tex` line 596): the sentence after (T1)–(T3) says that X "points into S across its long sides". By (T2),
  and by the way (T2) is used in the proof of Lemma 6.1, X points **out of** S there; it is the backward flow that
  enters S. The same words are in the results table of `STATUS.md` (line 261).
- **R2** (`code/sim_flow.py` line 2, `code/check_grid.py` line 1): the docstrings still say "Section 6 of the paper";
  the numerical section is now Section 7.
- **R3** (`code/check_spiral.py` line 222, and line 88 of its output `code/check_spiral.txt`): the script prints the
  false comparison "log L/log R <= 1.025731377 (<= 1.025731)". The paper correctly uses 1.025732.

## A. Build, metadata, author line, acknowledgment, code

1. **Checksums.** At the start, `main.tex` and `main.pdf` matched the md5s above, which are also the ones recorded in
   `STATUS.md`. `code/check_spiral.py` (f83d172dfa00a4717c480a1f45cf8ed8) and `code/check_spiral.txt`
   (d09de63d90b658fe9cae70887e9e658b) also match STATUS. The other three scripts (`check_constants.py`,
   `check_grid.py`, `sim_flow.py`), their three outputs, `REVISIONS.md`, `AUDIT_paper_1.md` and `AUDIT_paper_2.md` are
   byte-identical to the version-1 FINAL commit 6b8c0b57, as STATUS says.
2. **Fresh build** in `/tmp/aud2v2/build` from a copy of `main.tex`, with four pdflatex passes in nonstop mode. Pass 1
   gave 23 pages (references not yet resolved), and passes 2–4 each gave 23 pages and 609580 bytes. The final log has
   no warnings, no undefined references or citations, no overfull or underfull boxes and no rerun request; the only hits
   for "warning" and "rerun" are package-loading lines, and rerunfilecheck reports that `main.out` has not changed.
3. **PDF identity.** I compared the fresh `main.pdf` byte by byte (`cmp -l`) with the committed one. Both have 609580
   bytes, and exactly 72 bytes differ: 8 in the /CreationDate and /ModDate strings (offsets 605060–605092) and 64 in the
   two /ID strings of the trailer (offsets 607532–607598). So the committed PDF is identical to a fresh build up to
   dates and /ID. It has 23 pages.
4. **Metadata** (committed PDF): Title is the paper title, Author is "Curated by Paata Ivanisvili", and Creator,
   Producer, Subject and Keywords are empty; there is no XMP metadata stream. These are set by `\hypersetup` on line 6.
5. **Author line.** Line 57 reads `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. The two companion-paper
   entries [Iva] and [Iva2] are also "Curated by Paata Ivanisvili". There is no other author, affiliation, address,
   e-mail or thanks.
6. **Acknowledgment.** Line 1039 is a single sentence in the unnumbered Acknowledgments subsection. It is the only place
   in `main.tex` that names software tools; elsewhere the paper refers only to its own scripts, by file name (for
   example `code/check_spiral.py`). There is no funding statement. (By instruction, the names are not repeated here.)
7. **Code reruns** (copies of the committed scripts in `/tmp/aud2v2/code`, at nice 10, at most 2 threads, each under
   `timeout 600`):
   - `check_spiral.py` ran in 23.1 s, and its output is byte-identical to the committed `check_spiral.txt`.
   - `check_constants.py` ran in 1.1 s, and its output is byte-identical to the committed `check_constants.txt`.
   - `sim_flow.py` with 4·10⁵ samples, against 8·10⁶ in the committed run (the full run does not fit the 600 s cap on
     2 threads), ran in 86 s. All curves reached a sink, and the self-test error is 3.70e-10, as committed. The other
     statistics agree with the committed output within sampling error: E ℓ = 0.78541 ± 0.00059 (π/4 = 0.78540), mean τ =
     0.50011 ± 0.00079, KS p = 0.729 for Exp(2), Gamma(2,1) KS p = 0.552, no violations of Lemma 4.2(iv), and depth
     tails within about 2 standard errors of the committed P_Palm column. One conditional KS test (Dep > 2) has
     p = 0.022, which is unremarkable among the roughly ten tests; the committed run gives p = 0.57 for it. The output
     is saved as `code_audit2_v2/sim_flow_400k.txt`.
   - `check_grid.py` with 10⁵ Palm samples, against 10⁶ committed, ran in 92 s. The coarse radius is larger than the
     fine one in 0.178% of samples (committed: 0.188%); the mean depth difference is −0.353 (committed: −0.352); and the
     fraction with ρ = ½ is 0.6918 on the coarse grid and 0.6901 on the fine one (committed: 0.6898 and 0.6881). The
     output is saved as `code_audit2_v2/check_grid_100k.txt`.
   - The docstrings of `sim_flow.py` and `check_grid.py` still point to Section 6 (fix R2). The output files
     `sim_flow.txt` and `check_grid.txt` do not contain this reference, so fixing it requires no rerun. In
     `check_spiral.py`, every section, lemma and equation reference matches the compiled numbering (for example (6.6)
     is the Stirling bound, and Parts A–G point to Lemma 6.3, §§6.3–6.5, Lemmas 6.6 and 6.8 and Theorem 6.10,
     Remark 6.12, Lemma 6.11 and §6.8, Lemma 6.7, and (6.6)). The one exception is the false printed comparison of
     fix R3.

## B. Literature, credit, bibliography

1. **Bibliography.** The `thebibliography` environment is byte-identical to version 1 (11 entries: AW09, CPPR10a,
   CPPR10b, HKPV09, HP05, HPZ21, Iva, Iva2, NS10, NSV07, ST04), and every entry is cited (NSV07 35 times, Iva 23,
   CPPR10b 9, HPZ21 6, HP05 4, Iva2 2, NS10 2, CPPR10a 2, AW09 1, HKPV09 1, ST04 1). The NSV07 entry (Geom. Funct.
   Anal. 17 (2007), no. 3, 887–935, arXiv:math/0510654) is correct. Section 1.4 states that NSV numbering refers to
   arXiv v3, and the §9.2, Lemma 9.3 and Lemma 9.5 references below match that version.
2. **NSV §9.2.** I read NSV §9.2 (arXiv v3; `data/pdf/P037.txt`, lines 1829–2020). The description on line 159 is
   accurate: the potential of z^n e^{zR^{δ−1}−R^δ}/√(n!), with n = R² and δ = 2/5, has a crest along |z| = R with drift
   of size about R^{δ−1}; the Taylor coefficients are pinned in Lemma 9.5; and the flux argument of Lemma 9.3 bounds
   from below the area of the points whose curves follow the crest. Credit for the method is given at the start of §6
   (line 583), in the novelty paragraph (line 159), in the abstract ("A flux argument of Nazarov, Sodin and Volberg,
   extended to curved strips") and before the proof of Lemma 6.1 (line 605), which correctly describes the proof as
   the NSV flux argument in Liouville form. The credit is adequate and correctly placed. The genuinely new ingredients
   (the spiral crest, the coherent-state model function, the identity of Lemma 6.7 and the robust spiral theorem) are
   presented as new. Standard tools (coherent states of the Fock space, Stirling, Liouville's formula, the area formula)
   are used without attribution, which is acceptable.
3. **Distance-tail results.** NSV Theorem 1.5 (the distance to the sink, exponent 8/5) is quoted correctly as (1.2),
   two-sided for R ≥ 1. It is used only for the comparison in Corollary 1.1 and in §1.2, where ℓ_z ≥ |z − a_z| gives
   only Λ(R) ≤ CR^{8/5}. Section 2.3 was updated accordingly ("used only for the comparison in Corollary 1.1"). The
   paper does not mention NSV Theorem 1.3 (basin diameter, two-sided tail e^{−R(log R)^{3/2}}) or NSV Theorem 1.4 (a
   gradient curve joining ∂Q(0,R) with ∂Q(0,2R) has probability at most Ce^{−cR(log R)^{3/2}}). Neither bounds ℓ_z for
   a fixed z: a long curve can have small diameter, which is exactly what Theorem D exploits, and a basin of large
   diameter can have tiny area far from its zero. So nothing is missing logically, but a one-sentence mention would help
   readers (optional suggestion O5). There is no conflict with Theorem 1.4: the curves of Theorem D run from radius
   about √(gL/π) to L^{1/4}, and the bound of Theorem 1.4 for such a crossing, about exp(−c√L(log L)^{7/4}), is much
   larger than the probability exp(−O(√g L^{3/2})) produced here.
4. **Own literature search.** I searched the web for results on the tail of ℓ_z or on NSV Question 12.2, and for recent
   work (up to 2026) citing NSV07 on gradient-curve lengths or winding curves. I found NSV07, the ICM survey NS10, the
   exposition in HKPV09, the gravitational-allocation papers (CPPR10a/b and HPZ21, all cited) and lecture notes, but no
   bound on the tail of ℓ_z apart from the R^{8/5} consequence of (1.2). The novelty claim on line 159 ("Theorems A and D
   are new as far as we can tell") is consistent with this search.
5. **Companion cross-reference in §8.** "[Iva2, §7] ... estimate (M2) there" is accurate: in `paper/basin-tails/main.tex`
   (the [Iva2] preprint), Section 7 is "The remaining gap", and (M2) there is "A length version of the long gradient
   curve theorem".

## C. Independent re-derivation of Theorem D (Section 6) and Corollary 1.1

**Method.** I read Section 6 in full (lines 581–976) and re-derived every step by hand. I then checked every numerical
constant with my own script, `code_audit2_v2/audit2_checks.py` (50-digit arithmetic, written from the paper and not
derived from `check_spiral.py`; output in `audit2_checks.txt`, run time 9 s). The flagged items from STATUS are marked
(F1)–(F11). All results below are **correct** unless stated otherwise.

**C1. Lemma 6.1 (tentacle lemma) and Proposition 6.2.**
- *Coordinates.* ∂_sΨ = (1 − κy)t and ∂_yΨ = n, so the Jacobian determinant is 1 − κy ∈ [½, 3/2] because κ_0ω ≤ ½. The
  compactness argument (injective on Q and a local diffeomorphism, hence injective on a neighbourhood) is correct.
  Equation (6.1) follows from Ż = ṡ(1 − κy)t + ẏn. Under (T3), v/3 ≤ εṡ ≤ 4v and |Ż| ≥ ½|ṡ|.
- *Backward curves cross the strip.* This holds with τ_a ≤ 3(s_b − s_a)/v. At y = ±ω, d/dτ(±y) = −⟨X, ±n⟩ < 0 by (T2),
  so the backward curve cannot leave through a long side and must exit through Σ_{s_a}. Note that (T2) says X points
  **out of** S across the long sides, and the proof uses exactly this. The descriptive sentence on line 596 has the
  direction reversed (fix R1). The model computation confirms the sign: at y = +½, ⟨−∇U_F, n_0⟩ ≈ +1 (Lemma 6.8 and my
  quadrature), so the flow runs downhill away from the crest, and only the backward flow is attracted to S.
- *Parametrisation.* Π(K) = T; Π is injective because s decreases strictly along backward curves; K is closed by
  continuous dependence, so T is compact. The flow commutes with its own field, X(Φ^{−τ}q) = DΦ^{−τ}(q)X(q), and
  det DΦ^{−τ} = e^{−2τ} by Liouville's formula since div X = 2. Since det(n, X) = −⟨X, t⟩ for n = it, |det DΠ| =
  e^{−2τ}⟨X(q_x), t(s_b)⟩ ≥ (v/2)e^{−2τ}.
- *Area and length.* For each x, the τ with Π(x, τ) ∈ S_a form an interval of length at least 1/(4v), on which
  e^{−2τ} ≥ e^{−6(s_b−s_a)/v}. The area formula then gives (ω/4)e^{−6(s_b−s_a)/v}, and |Ż| ≥ ½ṡ gives
  ℓ_z ≥ ½(s_b − s_a − 1).
- *Sanity check.* For X = (v, 2y) on a straight strip (div X = 2, and (T1)–(T3) hold), the forward condition is
  |y_0| ≤ ω e^{−2(s_b−s)/v}. So m_2(T ∩ S_a) is of order v ω e^{−2(s_b−s_a)/v}: the exponent 6 is crude (compare the
  value 2.23 in Remark 6.13) but valid.
- *Proposition 6.2.* Tonelli's theorem and averaging over D(0, r), the Borel function of Lemma 2.1(b), (P2), and
  translation invariance (2.2) give the bound.

**C2. Construction and Lemma 6.3** (F6). The parameters on line 661 satisfy vρ_out = π^{−1/2}. The turns of
P(θ) = bθe^{iθ} are 2πb = g apart. The phase ψ = (b²/3)(θ³ − θ_out³) satisfies ψ′ = |p|²(arg p)′ = b²θ²θ′ = Im(p̄p′).
The Taylor coefficients (6.3) and the closedness of E are correct. My values at L = 10¹² agree with the table to every
printed digit:

| quantity | my value | quantity | my value |
|---|---|---|---|
| g | 10.51304354 | ε_2 | 6.4737e-4 |
| ρ_out | 1829318.368 | ε_1 | 1.9382e-6 |
| v | 3.084151962e-7 | 51.2 κ̄′/v | 0.277771 |
| θ_in | 597.656 | log(20Ω̄/v) | −13.9957 |
| L_arm/L | 0.9999997012 | log(20ε_h/v) | −18.7607 |
| κ̄ | 0.0010000028 | log ε_0 | −223.403 |
| (C12) ratio | 9.4404e-6 | (C13) excess | 1.7241e-5 |

On my own grid of 2881 values of L from 10¹² to 10³⁰⁰ (step 10^{0.1}), all of (C1)–(C13) hold. I re-derived the
closed forms used in the monotonicity proof: ε_1, κ̄′/v, log(20Ω̄/v) = log 3400 + (5/2)log g − (3/8)g² + 1.36g − 0.86,
and both terms of 20ε_h/v. The bound on the logarithmic derivative, 1/(4x) + ½ + 2.002 + 1/x − 9 + 5.04/√x, equals
−5.49 at x = 27.6 and decreases. Numerically, d/dx log(20ε_h/v) lies in [−0.9993, −0.9819] for x ∈ [27.6, 690]; the
first term dominates.

**C3. Lemma 6.4** (F3).
- (a) Integrating bu ≤ b√(1+u²) ≤ b(u + 1/(2u)) gives the bounds. They yield L − π√L/g ≤ L_arm ≤ L because
  (b/2)log(ρ_out/ρ_in) ≤ π√L/g. The last claim uses vπ·2ρ_out/g = 2√π/g.
- (b) I re-derived κ = −(θ² + 2)/(b(θ² + 1)^{3/2}) and κ′ = −θ(θ² + 4)/(b²(θ² + 1)³), and expanded
  (θ² + 1)⁵ − (θ² + 2)²θ⁶ = θ⁸ + 6θ⁶ + 10θ⁴ + 5θ² + 1.
- (c) The minimum of b²(2π − δ)² + Kδ² with K = 4ρρ′/π² is 4π²b²K/(b² + K) = g²/(1 + g²/(16ρρ′)), as claimed. In
  the case Δ ≤ π, (2/π)√0.85·2/1.005 = 1.168 ≥ 1.
- (d) The crossing count 2R/g + 1.17, the crossing length ≤ 3.2R and the small-|z| bound 9πR²/g + R are all correct.
- (e) cos 0.18 − κ̄/2 > 0.

**C4. Lemma 6.5** (F4, part (c)).
- (a) The formula for Θ follows from Θ′(σ) = (z − p(s_0 + σ))·conj(t(s_0 + σ)); the two bounds are correct.
- (b) is correct.
- (c) The layer-cake argument with integration by parts is correct, using M(d_0) ≤ 60d_0, M′(d_0 + w) ≤ 90(1 + w)
  and ν(d_0 + w) ≤ ν(d_0) − 8w for d_0 ≥ 9. The constants check: ∫(1 + w)²e^{−8w}dw = 0.16015625 ≤ 0.161;
  e^{ε_1 + √π/g + 1/8} ≤ 1.36649 ≤ 1.367; and 2.01·1.367 = 2.7477 ≤ 2.75. Collecting terms gives
  (165d_0 + 39.64)(1 + d_0)e^{ν(d_0)} ≤ (165d_0 + 39.9)(1 + d_0)e^{ν(d_0)}, and 2 sup Υ ≤ 2.734e^{ν(d_0)}. The δ-step
  uses (g + δ)² ≤ g²e^{2δ/g} and e^{2δ/g − 8δ} ≤ 1, and gives Ω ≤ (165 + 2.734/g²)g²e^{ν(g−1)} ≤ Ω̄.

**C5. Lemma 6.6.** The window integral is 1.339669 ≤ 1.4 by my quadrature. The pointwise bound uses
Re(−vσ + Θ) ≤ 0.01|σ| − 0.495σ² and |y| ≤ ½. The constants check: 1.4κ̄ + Ω + ε_0 ≤ 0.0028 + 0.0005 + 10⁻⁴⁰ ≤ 0.0034;
|√(2π)e^{(iy−v)²/2}| ∈ [2.212, 2.5068]; and |F^♭| = e^{−vs_0}e^{−y²/2}|J| with e^{−1/8}·2.20 ≥ 1.94.

**C6. Lemma 6.7 (exact identity).** I re-derived it:
- d/ds e^{−vs+ϑ} = e^{−vs+ϑ}((z − p)t̄ − v); here ϑ′ = (z − p)t̄ is where ψ′ = Im(p̄p′) is used.
- ∫e^{−vs+ϑ}·conj(p − c_*) ds = conj(z − c_*)F^♭ + F^♯.
- Hence (i/R_*)((z − c_*)·conj(∇U_F) + |z − c_*|² − R_*²) = v + Ξ, and taking components gives both formulas. In
  particular, at y = 0, −∇U_F = (v + Ξ̄)t_0.
- R_* ≥ 500 follows from |κ| ≤ κ̄ ≤ 0.002.

**C7. Lemma 6.8** (F1). The proof is confirmed.
- χ vanishes identically on the osculating circle, since conj(p_*′) = (i/R_*)·conj(p_* − c_*).
- |δ′| ≤ ½κ̄′σ² and |δ| ≤ κ̄′|σ|³/6.
- I expanded χ(p) − χ(p_*) = (z − p)·conj(δ′) − δ·conj(p_*′) − (i/R_*)(z − c_*)·conj(δ), as in the paper. This gives
  |χ| ≤ κ̄′(σ²/4 + (½ + (2 + κ̄/2)/6)|σ|³) with ½ + 2.001/6 = 0.8335 ≤ 0.834, and also |χ(s)| ≤ 1.0006 + 2.001d ≤
  2.001(1 + d).
- The window integral is 4.115214906 ≤ 4.12, which agrees with `check_spiral.py` to all digits.
- The endpoints lie in Far because s_0 ∈ [2g, L_arm − 2g], and Ω contains both 2.01(1 + d)Υ ≥ 2.001(1 + d)Υ and the
  endpoint terms 2 sup Υ.
- |Ξ| ≤ (4.12/51.2 + 1/20)v/2.2 = 0.0593v ≤ 0.06v. With R_*/(R_*+y) ∈ [0.999, 1.00101], the drift lies in
  [0.939v, 1.062v].
- At y = ±½, |y(2R_* + y)/(R_* + y)| = (R_* ± ¼)/(R_* ± ½) ∈ [0.9995, 1.0006], so the push is ≥ 0.998 and
  |∇U_F| ≤ 1.02.

**C8. Lemma 6.9** (F5).
- *The bounds (6.6).* They follow from log k! ≥ k log k − k: the derivative of φ(τ²) − 2(1 − τ)² is −2(1 − τ)²/τ, and
  φ(τ²) − (τ − 1)² = 2(τ − 1 − log τ) ≥ 0. Also |e_k^♯| = |k − r²|/r·|e_k^♭|.
- *Terms with k ≤ K_0.* The factor (vπ/g)(√k + r) ≤ (2√π/g)(1 + 0.5·10⁻⁴) ≤ 0.3546 ≤ 0.36. I redid the lattice
  counting independently. At most four w_m lie in (−2, 2). For j ≥ 2, at most one w_m lies in each of [j, j+1) and
  (−j−1, −j], each with G̃ ≤ sup_{x≥j−1} G, which equals 3.6351 for j = 2 and G(j − 1) for j ≥ 3. My values: max G =
  3.635006 at 1.2492, G(1) = 3.4774, Σ_{i≥1}G(i) = 6.5394, Σ_{i≥1}(i+1)G(i) = 16.737, and the two lattice sums are
  27.9345 ≤ 28 and 76.5803 ≤ 77. Finally 28(2r + 1) + 154 ≤ 60(r + 4).
- *Terms with k > K_0.* |c_k| ≤ L_arm·sup_ρ ρ^k e^{−ρ²/2}/√(k!) ≤ L. Since log k ≤ √k, |δ_k| ≤ 3L + 2u_k. Also
  2m + 1 ≤ L + 2w_m, and T(w + 1) ≤ ½T(w) for w ≥ 2.
- *A cosmetic point.* "w_m ≥ (3/2)g − 3/2 ≥ 14" holds because g ≥ 10.513 when L ≥ 10¹²; from (C1) alone (g ≥ 10) it
  would read ≥ 13.5. The argument needs only w ≥ 2.
- *Conclusion.* 𝒟(r) ≥ vs_0 − 0.01 − 0.17725 ≥ vs_0 − 0.188, and e^{0.188} = 1.2068 ≤ 1.22.

**C9. Theorem 6.10 (robust spiral theorem).** All steps check:
- 1.22ε_h ≤ 1.22·v/20 ≤ 6.1·10⁻⁴.
- The perturbation identity f^♯/f^♭ − F^♯/F^♭ = (h^♯ − (F^♯/F^♭)h^♭)/(F^♭ + h^♭) holds.
- 1.02·1.22/(1.94 − 0.00061) = 0.64165 ≤ 0.642, and 0.642/20 = 0.0321 ≤ 0.033.
- The drift lies in [0.906v, 1.095v] ⊂ [0.9v, 1.1v], and the push is ≥ 0.998 − 0.00033 ≥ 0.99.
- f has no zeros on S, and S ⊂ D(0, ρ_out + ½).
- (T1) follows from Lemma 6.4(e) and the absence of zeros; (T2) and (T3) hold with κ_0 = κ̄ and ω = ½.

**C10. Lemma 6.11 (cost).**
- *Tonelli step and Σ_k|c_k|².* The Tonelli justification is correct. Σ_k|c_k|² ≤ L_arm sup_s ∫e^{−|p(s)−p(s′)|²/2}
  ds′, with √(2π/0.99) = 2.5193 ≤ 2.52 and Ω̄ ≤ v/20 ≤ 0.0005, gives 2.53L.
- *Pinning probabilities.* P{|ξ − c| ≤ ε} ≥ ε²e^{−(|c|+ε)²} holds, and c_t = 0.0761 ≤ 0.26 (my value).
- *The leading term.* Σ_{0≤k≤ρ_out²}(ρ_out² − k) ≤ (ρ_out² + 1)²/2 (checked exactly at L = 10¹²), and
  (vπ/g)ρ_out⁴ = vgL²/π = (√g/π)L^{3/2}.
- *The remaining terms.* (1 + ρ_out⁻²)² ≤ 1 + 3ρ_out⁻² gives the term 3√(L/g). (K_0 + 1)·4 log L ≤ 1.001·(4/π)gL log L
  ≤ 1.28gL log L. And −𝒟(√k) ≤ 3√π(1 + 3g/(4ρ_out)) = 5.3174 ≤ 5.32.
- *The interpretation after the lemma.* (√g/π)L^{3/2} = (2/π)∫_{D(0,ρ_out)} 𝒟(|w|)dm_2(w) is correct.

**C11. Proof of Theorem D: the constant 26 and the threshold 5·10¹¹.**
- *Inputs.* 6(s_b − s_a)/v ≤ 6L/v = 6√g L^{3/2}, and log(8πr²) ≤ log(8.01gL) ≤ 2 log L. The bound B(L) dominates the sum
  of the flux term, Lemma 6.11 and log(8πr²).
- *The threshold.* With L = 2R + 2√R: 2(λ(L) − R) ≥ 2√R − π√L/g − 4g − 1 ≥ 1.55√R − 8√(log 3R) − 1 > 0, using
  π√L/g ≤ 0.45√R. At R = 5·10¹¹, my value is λ(L) − R = 557674.
- *The constant.*
  - log L/log R = 1.025731377 ≤ 1.025732, and its fourth root is 1.006371688 ≤ 1.0064.
  - (L/2R)^{3/2} − 1 = 2.12·10⁻⁶ ≤ 2.2·10⁻⁶.
  - 4(6 + 1/π)·1.0064·(1 + 2.2·10⁻⁶) = 25.43504 ≤ 25.436.
  - At L = 10¹² the other terms of B(L) are about 1.8·10⁻⁵ of the first, and this ratio decreases in L, so the
    paper's 1.2·10⁻⁴ is safe.
  - 25.436·(1 + 1.2·10⁻⁴) ≤ 25.44 ≤ 26.
- *Independent ratio B(L)/(R^{3/2}(log R)^{1/4}).* 25.43479 at R = 5·10¹¹ (check_spiral: 25.434795), 25.4307 at 10¹²,
  25.3678 at 10²⁰, and 25.2796 at 10³⁰⁰, decreasing towards 4(6 + 1/π) = 25.27324. λ(L) > R at every grid point.
- *The limsup claim* is correct.

**C12. Corollary 1.1** (F8). Λ is nondecreasing. 26R_1^{3/2}(log R_1)^{1/4}/(2^{3/2}(log 2)^{1/4}) = 8.1146·10¹⁸ ≤
8.2·10¹⁸ ≤ 10¹⁹, and R^{3/2}(log R)^{1/4} is increasing on [2, ∞). The ratio claim follows from the upper bound in (1.2)
and Theorem D, since cR^{8/5} − 26R^{3/2}(log R)^{1/4} → ∞. The lower bound is Theorem A (unchanged since version 1).

**C13. Remark 6.12** (F2, "0.52 — verify rigorously or require weakening"). **Verified; no weakening needed.**
- At s_0 = C and y = 0, Lemmas 6.5, 6.7 and 6.9 apply because they are stated for s_0 ∈ [0, L_arm]. The window is
  σ ∈ [−C, σ_c) with C < σ_c.
- |ζ| ≤ κ̄C³/6 ≤ 0.01. J differs by at most 0.0034 from J^tr = ∫_{−C}^∞ e^{−vσ−σ²/2}dσ, which lies in
  [1.2434, 2.5068] for all C ≥ 0 and v ≤ 0.01. So |J| ≥ 1.23.
- Over complex ζ with |ζ| ≤ 0.01 and complex J within 0.0034 of J^tr, my worst case is Re(e^ζ/J) = 0.39439 ≥ 0.389. The
  factor e^{vC} ≥ 1 can only increase this.
- The other terms of Ξ are at most (4.12/51.2 + 1/20)v/1.23 = 0.1061v ≤ 0.107v.
- **The bound 0.52:** |v + Ξ| ≤ v + 0.107v + e^{vC+0.01−C²/2}/1.23 ≤ 1.107·0.01 + e^{0.02−1/2}/1.23 = 0.514146 ≤ 0.52
  for C ≥ 1. This uses only vC ≤ 0.01 (a condition on L_1(C)) and v ≤ 0.01 (C4).
- The perturbation step: since |∇U_F(p(C))| ≤ 0.52 ≤ 1, it gives (|h^♯| + |h^♭|)/(1.23 − 0.00061) ≤ 0.99236ε_h ≤
  0.0496v ≤ 0.05v.
- Total: drift ≤ 1.157v − 0.389e^{−C²/2} ≤ 1.22v − 0.389e^{−C²/2} < 0 when v < 0.3e^{−C²/2}, since 1.22·0.3 =
  0.366 < 0.389.
- *Numerical confirmation (direct quadrature at L = 10¹²).* For C = 1, 2, 3 the drift of the model at p(C) is
  −9.325·10⁵v, −1.791·10⁵v and −1.439·10⁴v. These equal v − e^{vC−C²/2}/J^tr to all digits shown and lie below the
  bound 1.107v − 0.389e^{−C²/2}. |∇U_F(p(C))| = 0.2876, 0.0552 and 0.0044, all ≤ 0.52, and the normal component is
  about 5·10⁻⁸.
- Optional (O2): the requirement L_1(C) ≥ 10¹² is implicit in the standing assumption on line 660; it could be stated.

**C14. Remark 6.13** (F9). With the bounds of Theorem 6.10 and |κy| ≤ κ̄/2 ≤ 0.001, the backward rate is ≥ 0.9v/1.001,
so the exponent factor is 2/0.8991 = 2.224 ("about 2.23" is a safe rounding). The length factor is 1 − 0.001 = 0.999;
"about 0.99" understates it (optional O3). The heuristic part is labelled as such.

**C15. §8: the α ≤ 1 argument and the heuristic** (F7). The α ≤ 1 argument is valid.
- On E, |f^♭| ≤ (2.511 + 0.0007)e^{−vs} ≤ 2.52e^{−vs}. For s ≥ L_arm/2, vs ≥ 0.4999√(L/g), so
  U_f < 1 − ⅓√(L/g) on Ψ([L_arm/2, s_b] × [−½, ½]).
- The arcs have length ≥ ½(s_b − L_arm/2) ≥ ½(0.4999L − 2g) ≥ L/5. The curves lie in S ⊂ D(0, ρ_out + ½) ⊂ D(0, ρ⁴)
  with ρ = L/(5β), and log²ρ ≤ M = ⅓√(L/g) − 1 ≤ ρ² for large L.
- Then exp(−(√g/π)L^{3/2}(1 + o(1))) ≤ P(E) ≤ exp(−c′L^{1+α/2}g^{−α/2}). Since L^{1+α/2}g^{−α/2}/(√g L^{3/2}) =
  L^{(α−1)/2}g^{−(1+α)/2} → ∞ for α > 1, this is impossible for large L when α > 1.
- The balancing formula κ = (1 + 2α)/(1 + α) is correct: it gives 8/5 at α = 3/2 and 3/2 at α = 1. The reduction to
  a length version is explicitly marked "We have not checked the details".
- The heuristic for Λ(R) = R^{3/2+o(1)} is labelled as heuristic and names its two unproved inputs. Its
  Cauchy–Schwarz step is right: U decreases along the curve, so {U ≥ −M} is an initial arc of length < R.

**C16. Unflagged text in §1.3 and the abstract.** The rest of the sketch on line 174 is consistent with Section 6:
- the area is e^{−6L/v}/8 (ω = ½);
- the curvature ranges from √π v at the outer end to L^{−1/4} at the inner end;
- κ′ is of order (log L)^{1/2}L^{−3/4};
- neighbouring turns contribute L^{−2+o(1)};
- K_0 ≈ (2/π)L√(log L);
- the total cost is (6 + 1/π)√g L^{3/2}(1 + o(1)).

The sentence "The value of v balances the cost 6L/v of the flux argument against the cost vgL²/π of the pinning" is
imprecise. For v = (gL)^{−1/2} the two costs are 6√g L^{3/2} and √g L^{3/2}/π: the same order, but a factor 6π apart
(optional O1).

## D. Own numerical spot checks (`code_audit2_v2/audit2_checks.py`, output `audit2_checks.txt`)

| check | my value | paper / script claim |
|---|---|---|
| (C1)–(C13) at L = 10¹² and on 2881 grid points up to 10³⁰⁰ | all hold | all hold (6721 points) |
| Lemma 6.6 window integral | 1.339669172 | ≤ 1.4 |
| Lemma 6.8 window integral | 4.115214906 | ≤ 4.12 |
| max G, at x | 3.635006412 at 1.24920 | ≤ 3.6351, on [1.24, 1.25] |
| lattice sums | 27.9345, 76.580307 | ≤ 28, ≤ 77 |
| ∫(1+w)²e^{−8w}dw | 0.16015625 | ≤ 0.161 |
| worst Re(e^ζ/J) in Remark 6.12 | 0.39438605 | ≥ 0.389 |
| \|v+Ξ\| at p(C), C ≥ 1 | 0.51414593 | ≤ 0.52 |
| perturbation at p(C) | 0.0496181 v | ≤ 0.05 v |
| B(L)/(R^{3/2}(log R)^{1/4}) at R = 5·10¹¹ | 25.43479464 | 25.435 (max) |
| 4(6+1/π)·1.0064·(1+2.2·10⁻⁶) | 25.43504423 | ≤ 25.436 |
| Corollary 1.1 constant | 8.1146132·10¹⁸ | ≤ 8.2·10¹⁸ |
| −𝒟(√k) bound, c_t | 5.3173845, 0.07607797 | ≤ 5.32, ≤ 0.26 |

**Direct quadrature of the model function at L = 10¹².** For each point I computed F^♭ and F^♯ as integrals over the
arm, on the window |s − s_0| ≤ 40, with θ(s) obtained by root-finding from the closed form of s(θ). This is independent
of the window method of check_spiral Part F.

| s_0 | y | \|F^♭\|e^{vs_0} | drift / v | ⟨X, n_0⟩ | \|∇U_F\| |
|---|---|---|---|---|---|
| s_a = 21.03 | −½, 0, ½ | 1.952164, 2.5066283, 1.9521641 | 1.0000003, 1.0, 0.99999973 | −1.0000001, 4e-26, 0.99999986 | ≤ 1.0000001 |
| L_arm/2 | −½, 0, ½ | 1.952164, 2.5066283, 1.9521641 | 1.0000004, 1.0, 0.99999961 | −1.0000002, 1e-25, 0.99999981 | ≤ 1.0000002 |
| s_b = L_arm − 2g | −½, 0, ½ | 1.9520825, 2.5066281, 1.9522452 | 1.0007274, 1.0000009, 0.99927543 | −1.0002501, −2e-15, 0.99975013 | ≤ 1.0002501 |

These agree with √(2π)e^{−y²} = 1.9521641 / 2.5066283, with the drift range [0.939v, 1.062v], with the push ≥ 0.998
and with |∇U_F| ≤ 1.02. At the inner end the drift deviates by up to 7·10⁻⁴: about 5·10⁻⁴ comes from
the factor R_*/(R_* + y), with R_* ≈ ρ_in = 1000, and the rest from Ξ (|Ξ|/v ≈ 2.3·10⁻⁴, as in check_spiral Part F).
The push deviates by 2.5·10⁻⁴, which matches (R_* ∓ ¼)/(R_* ∓ ½).

## E. Consistency with version 1

1. **Change map.** I ran a line-level diff (Python `difflib`, on `main.tex` only) of version 1 (md5 972f7dc2…, extracted
   from commit 36e3c214) against version 2. The changes are confined to:
   - the preamble (the Theorem D environment and 13 new macros);
   - the abstract (3 lines);
   - §1.2: Theorem D (new), the statement and proof of Corollary 1.1, the paragraph on line 140, and the novelty
     paragraph on line 159;
   - §1.3: a new paragraph on line 174;
   - §1.4 (line 177): "Section 6 proves Theorem D." is added;
   - §2.3 (line 203): "quoted in (1.2)" is added, and "only for the upper bound" becomes "only for the comparison";
   - the new §6 (lines 581–976, 396 lines);
   - §7 (line 987): one clause, "the construction of Section 6 uses R ≥ 5·10¹¹";
   - §8 (lines 1026–1036).

   Everything else, including all of Theorems A and B, Proposition C and Sections 2–5 apart from the §2.3 sentence, is
   textually unchanged. This matches STATUS's "what changed and where" item by item.
2. **Renumbering.** I compared the labels in the `.aux` files of fresh builds of version 1 and version 2. Version 1 has
   42 labels and version 2 has 71 (29 new, none removed). The only renumbered labels are `sec:numerics` (6 → 7) and
   `sec:gap` (7 → 8). All theorem, lemma, remark, equation and table numbers of §§1–5 are unchanged, and Table 1 stays
   Table 1. All `\ref`s resolve (no undefined references in the log). Hard-coded numbers outside the TeX (for example
   "Lemma 4.2(iv)", "Corollary 4.5", "Section 4.2" and "Section 5" in `sim_flow.py` and `sim_flow.txt`) refer to the
   unchanged §§1–5 and are still right. The two hard-coded "Section 6" docstrings now point to the wrong section
   (R2).
3. **Abstract, introduction, credits, open problems.** All are updated consistently:
   - The window is stated identically in the abstract, Corollary 1.1 and §8.
   - The comparison with the distance tail (abstract, line 140, Corollary 1.1) is correct.
   - The credit to NSV §9.2 appears in the abstract, §1.2, §1.3, §6 and before Lemma 6.1.
   - **The exact order stays open**, and this is said consistently: "The order of decay remains open: we expect ...
     R^{3/2+o(1)}, but we do not know whether it grows faster than linearly" (abstract); "We do not know its order, and
     Question 12.2 remains open" (line 140); "the order of decay ... remains open. What is missing is a superlinear
     lower bound" (§8). The expectation R^{3/2+o(1)} is labelled as heuristic wherever it appears.
   - The new "Open problems" paragraph in §8 is consistent with Theorem D (it asks whether the factor (log R)^{1/4} is
     needed).
   - Version 1's upper side C R^{8/5} survives only as a remark (line 140), as it should.

## F. Name scan

- `main.tex`: there are no e-mail addresses (no at-sign anywhere) and no company, laboratory or product names. A scan of
  `main.tex`, `STATUS.md` and `code/check_spiral.py`/`.txt` for company and product names, assistant/tool names and
  e-mail patterns finds only the acknowledgment line (line 1039) of `main.tex`. The one other hit, "(Ai)" in STATUS
  line 263, is a false positive.
- The author line is "Curated by Paata Ivanisvili" (line 57; also pdfauthor and PDF metadata). The acknowledgment line is
  the only mention of software tools in the paper.
- PDF metadata: Creator and Producer are empty.
- My own files (this report and `code_audit2_v2/*`): the same scan finds no company names, no tool names and no e-mail
  addresses. They contain only the names of open-source scientific libraries used by the paper's own scripts.

## G. STATUS.md "Version 2", item by item

1. **Files and md5s** (lines 167–170): correct. `main.tex` has 1078 lines; 23 pp.; the check_spiral md5s match; "the
   other three scripts and their outputs, REVISIONS.md, AUDIT_paper_1.md, AUDIT_paper_2.md unchanged" holds relative
   to the FINAL commit 6b8c0b57. Commit 59151efa changes exactly `STATUS.md`, `main.tex`, `main.pdf`,
   `code/check_spiral.py` and `code/check_spiral.txt`, as stated on lines 369–370. After fixes R1–R3, the md5s of
   `main.tex`, `main.pdf`, `sim_flow.py`, `check_grid.py`, `check_spiral.py` and `check_spiral.txt` will need updating.
2. **Version-1 record** (lines 171–174): correct. In 36e3c214, `main.tex` has md5 972f7dc2… and `main.pdf` has md5
   2742ffd5…; in acfaa182 and 6b8c0b57, `main.pdf` has md5 3b5a3d8f….
3. **Build** (lines 175–180): confirmed by my fresh build (A2–A6). There are no auxiliary files in the paper directory.
4. **Sources** (lines 181–185): the listed files exist in `targets/gradient-curve-tail/`. `constructor_B.md` has md5
   4a2c83a40136faa1392b66ab9b74ac42, as stated. The paper refers to none of them: a scan of `main.tex` for
   "constructor", "hostile", "blind", "audit", "coordinator" and "targets/" finds nothing.
5. **Answer** (lines 186–191): correct; it agrees with Corollary 1.1 and §8.
6. **Numbering map** (lines 193–198): correct (see E2). Equations (6.1)–(6.7) are, in order: the coordinate equations
   for ṡ and ẏ, the coherent-state identities, the model function, the pinning event, the formulas for F^♭ and J, the
   Stirling bounds, and B(L).
7. **What changed and where** (lines 200–252): correct and complete (see E1). Section 6 runs from p. 12 to p. 21 in my
   build. The §1.3 bullet "v balances 6L/v against vgL²/π" repeats the imprecise sentence of optional O1.
8. **Results table** (lines 258–275): every statement matches the paper except the Lemma 6.1 row. It says "(T2) X points
   into S across the long sides"; by (T2), X points **out of** S (part of R1). The "Status" column records project-internal
   verification and is not audited here; my own verdict on each item is in Section C.
9. **Credits** (lines 277–289): consistent with the paper (B2).
10. **Fixes applied** (lines 291–311):
    - B1: the 0.52 version is in the paper, and it is rigorous (C13).
    - B2: the remark is neutral, and its split between what is proved and what is not is accurate.
    - B3: 1.025732 and 1.0064 are used; 1.026^{1/4} = 1.006437569 > 1.0064 is printed by check_spiral.
    - B4: compactness of T is stated and proved.
    - B5: (C11) is ε_0 ≤ 10⁻⁴⁰ with log ε_0 = −223.4, and (C12) uses 3g/2 + 1.5.
    - F5: s_b ≥ s_a + 1 is a hypothesis of Lemma 6.1 and is proved in Lemma 6.4(e).
    - F6: Proposition 6.2 uses {ℓ_z ≥ λ}.

    All are confirmed.
11. **Flagged items 1–11** (lines 313–360): each is answered in Section C.
    - Item 1: C7.
    - Item 2: C13. STATUS gives "0.3938 computed" for Re(e^ζ/J); my worst-case search gives 0.39439. Both are ≥ 0.389.
    - Item 3: C3.
    - Item 4: C4.
    - Item 5: C8.
    - Item 6: C2.
    - Item 7: C15.
    - Item 8: C12.
    - Item 9: C14 (2.224 and 0.999).
    - Item 10: C16 (with O1).
    - Item 11: A7. The rerun is byte-identical, in 23.1 s. In Part E, STATUS correctly quotes 1.025731377, but the script
      prints the false label "(<= 1.025731)" (R3).
12. **Status** (lines 362–370): correct; this version is now audited (this report).

## H. Required fixes and optional suggestions

### Required fixes

**R1. Direction of the field across the long sides of the strip.**
- *Location:* `main.tex` line 596 (§6.1, the sentence after (T1)–(T3)).
- *Why:* (T2) is ⟨X(Ψ(s, ±ω)), ±n(s)⟩ > 0, so X points out of S across its long sides. The proof of Lemma 6.1 uses
  exactly this ("d/dτ(±y) = −⟨X, ±n⟩ < 0 by (T2)", so backward curves cannot leave through the long sides), and on E the
  field runs downhill away from the crest (Lemma 6.8, Theorem 6.10).
- *Old:*
  `So $S$ is a curved strip of width $2\omega$ along $p$, the field $X$ points into $S$ across its long sides, and it drifts along $S$ at a speed between $\frac v2$ and $2v$.`
- *New:*
  `So $S$ is a curved strip of width $2\omega$ along $p$, the field $X$ points out of $S$ across its long sides (so that backward gradient curves cannot leave $S$ there), and it drifts along $S$ at a speed between $\frac v2$ and $2v$.`
- *Same fix in `STATUS.md` line 261 (results table, Lemma 6.1 row):* old `(T2) X points into S across the long sides`;
  new `(T2) X points out of S across the long sides`.
- *Follow-up:* rebuild `main.pdf` and update its md5 in STATUS.

**R2. Stale section references in the supplementary code.**
- *Locations and text:*
  - `code/sim_flow.py` line 2. Old: `"""Monte Carlo evidence for Section 6 of the paper (not used in any proof).`
    New: `"""Monte Carlo evidence for Section 7 of the paper (not used in any proof).`
  - `code/check_grid.py` line 1. Old: `"""Grid check of the cone radius in sim_flow.py (Section 6 of the paper; not used in any proof).`
    New: `"""Grid check of the cone radius in sim_flow.py (Section 7 of the paper; not used in any proof).`
- *Follow-up:* no rerun is needed, because `sim_flow.txt` and `check_grid.txt` do not contain these lines. Update the
  "unchanged" statement and the md5s in STATUS.

**R3. False printed comparison in `check_spiral.py`.**
- *Location:* `code/check_spiral.py` line 222, which produces line 88 of `code/check_spiral.txt`.
- *Why:* the computed value is 1.025731377, which exceeds 1.025731. The paper (line 959) correctly uses 1.025732.
- *Old (in the f-string on line 222):* `(<= 1.025731)`
- *New:* `(<= 1.025732)`
- *Follow-up:* rerun `nice -n 10 python3 check_spiral.py > check_spiral.txt` (about 23 s). Line 88 then reads
  `at R = 5e11: log L/log R <= 1.025731377 (<= 1.025732), its 4th root = 1.006371688 (<= 1.0064);  1.026^(1/4) = 1.006437569`,
  and nothing else changes. Update both md5s in STATUS.

### Optional suggestions

- **O1** (`main.tex` line 174, end of the Theorem D paragraph of §1.3). For v = (gL)^{−1/2} the two costs are
  6√g L^{3/2} and √g L^{3/2}/π: equal in order, not in size.
  - Old: `The value of $v$ balances the cost $6L/v$ of the flux argument against the cost $vgL^2/\pi$ of the pinning.`
  - New: `The order of $v$ balances the cost $6L/v$ of the flux argument against the cost $vgL^2/\pi$ of the pinning: both are of order $\sqrt g\,L^{3/2}$.`
  - The same word appears in STATUS line 228. For information: v = c(gL)^{−1/2} would give the factor 6/c + c/π, which
    is minimal at c = √(6π), with value 2√(6/π) ≈ 2.76 instead of 6.32. That would require rechecking (C1)–(C13), and
    Remark 6.13 already says the constants are not optimised.
- **O2** (`main.tex` line 970, Remark 6.12). Make the standing assumption explicit.
  - Old: `Indeed, choose $L_1(C)$ so that $C<\sigma_c$,`
  - New: `Indeed, choose $L_1(C)\ge10^{12}$ so that $C<\sigma_c$,`
- **O3** (`main.tex` line 975, Remark 6.13). The length factor is 1 − κ̄/2 ≥ 0.999.
  - Old: `the same argument would give about $2.23$ and $0.99$ instead.`
  - New: `the same argument would give about $2.23$ and $0.999$ instead.`
- **O4** (`main.tex` line 888, Lemma 6.9). The bound 14 uses g ≥ 10.51 (L ≥ 10¹²), not (C1).
  - Old: `now with $w_m\ge\frac32g-\frac32\ge14$`
  - New: `now with $w_m\ge\frac32g-\frac32\ge14$ (as $g\ge10.5$)`
- **O5** (`main.tex` line 89, after "See also the survey \cite{NS10}."). For context, consider adding a sentence such as:
  `The diameter of a basin has a much heavier tail, of order $e^{-R(\log R)^{3/2}}$ \cite[Theorem~1.3]{NSV07}; this does not bound $\ell_z$, since a basin of large diameter may have very little area far from its zero.`

## Confirmation round (version 2, revision 1)

- **Version checked:** commit 9242c6e2. `main.tex` md5 e20ec8df9d1dafe4cf089f5d8d2c8849 (1078 lines) and `main.pdf` md5
  dca6fb2e08963f6475e011c4b2317c2c (23 pp.) both match the stated values.
- **Code checksums:** `check_spiral.py` 3322f1d82d11d89efa7bf364ab9ec40c, `check_spiral.txt`
  0e6c3cdcc603470080140c6b762ecfec, `sim_flow.py` 44c654e42ac159b0b2f98ff3809358ac and `check_grid.py`
  10bbd58318923b6673b1ffb05e73cd8b match `REVISIONS.md` and `STATUS.md`. `check_constants.py`, `check_constants.txt`,
  `sim_flow.txt` and `check_grid.txt` are unchanged since version 2.
- **This report:** the text above this section is unchanged; its md5 was 7cad7226f9c98297287ee047436013e6, as recorded in
  `REVISIONS.md`.
- **Read:** `REVISIONS.md`, section "Version 2, revision 1"; the diff 59151efa → 9242c6e2 of `code/` (`git diff`); the
  same diff of `main.tex`, word by word, using Python `difflib` on the two extracted versions; and the lines of `STATUS.md`
  that are concerned. The other auditor's report was not read.

### Verdict: **PASS**

All three required fixes are correctly applied, every other change is correct and adds no overclaim, and the build and
all reruns are clean. No problem remains.

**1. Required fixes.**
- **R1 (direction of the field).**
  - Line 596 now has exactly my new text: "the field $X$ points out of $S$ across its long sides (so that backward
    gradient curves cannot leave $S$ there)".
  - The Lemma 6.1 row of the `STATUS.md` results table (now line 270) reads "(T2) X points out of S across the long
    sides".
- **R2 (section references).** Line 2 of `sim_flow.py` and line 1 of `check_grid.py` now cite Section 7, with exactly my
  new text. No other line of either script changed, so the committed outputs remain valid.
- **R3 (printed bound).**
  - The script now prints q_up = ⌈10⁹q⌉/10⁹ = 1.025731378. My 50-digit value of q = log L/log R at R = 5·10¹¹ (with
    L = 2R + 2√R) is 1.0257313771842…. So the printed value is a valid upper bound, which the old 1.025731 was not.
  - The computed test `q <= 1.025732` gives True. This is the inequality used on line 959, log L ≤ 1.025732 log R,
    evaluated at the worst case: q decreases in R (checked from 5·10¹¹ to 10³⁰⁰), and the paper's own chain gives it
    for every R ≥ 5·10¹¹ (its middle quantity is 1.02573138037 log R).
  - The next step in the paper also holds: 1.025732^{1/4} = 1.0063718 ≤ 1.0064. The printed fourth root, 1.006371688,
    is that of q and is also ≤ 1.0064; the label there is a fixed literal, but true.
  - Only line 88 of `check_spiral.txt` changed. Going beyond my literal fix (rounding up and computing the test) is an
    improvement.

**2. Other changes.** Exactly seven lines of `main.tex` changed: 137, 174, 596, 814, 889, 970 and 974. No other line
changed, and the line count is the same.
- **137 (proof of Corollary 1.1):** "with the constants $c,C$ of (1.2)" is correct. The bound
  C⁻¹exp(cR^{8/5} − 26R^{3/2}(log R)^{1/4}) uses exactly the upper bound in (1.2).
- **174 (§1.3):** "makes the cost $6L/v$ ... and the cost $vgL^2/\pi$ ... of the same order $\sqrt g\,L^{3/2}$" is
  correct for v = (gL)^{−1/2}: the two costs are 6√g L^{3/2} and √g L^{3/2}/π. The imprecise "balances" is gone.
- **814 (Lemma 6.7):** "by Lemma 6.4(b) and its proof, and (C2)" is correct. The sign κ < 0, which makes R_* positive,
  is shown in the proof of 6.4(b), where κ = −(θ²+2)/(b(θ²+1)^{3/2}). R_* ≥ 500 follows from |κ| ≤ κ̄ ≤ 0.002.
- **889 (Lemma 6.9):** "≥ 13" follows from (C1), since g ≥ 10 gives 13.5. The argument needs only w_m ≥ 2, because
  T(w+1) ≤ ½T(w) and T is decreasing there. My report cited this line as 888; the correct number is 889.
- **970 (Remark 6.12):**
  - "choose $L_1(C)\ge10^{12}$" is my O2.
  - "The limit of a straight crest, and numerical experiments not reported here, suggest that ... but we have not
    proved this" is weaker and more accurate than "indicate". There is no overclaim.
- **974 (Remark 6.13):** "at most 2.23 and at least 0.999" is correct. With the bounds of Theorem 6.10, the backward
  rate is at least 0.9v/(1 + κ̄/2), so the factor that replaces 6 is 2(1 + κ̄/2)/0.9 ≤ 2.2245 ≤ 2.23. And
  |Ż| ≥ (1 − κ̄/2)|ṡ| ≥ 0.999|ṡ| replaces ½. The statement stays conditional ("would give").
- **Not adopted:** O5, and the remark in O1 about optimising v. Both were optional and given for information only, so
  this is acceptable.

**3. Build, metadata and code.**
- **Fresh build** in `/tmp/aud2v2r1/build`, four pdflatex passes. Pass 1 gave 23 pp.; passes 2–4 gave 23 pp. and 609717
  bytes. The final log has no warnings, no undefined references or citations, no overfull or underfull boxes and no
  rerun request: the only hits are package-loading lines, and rerunfilecheck reports that `main.out` has not changed.
- **PDF identity.** `cmp -l` against the committed PDF: same size, and 70 differing bytes, all in /CreationDate and
  /ModDate (4 + 4) and the two /ID strings (62). So the committed PDF equals a fresh build up to dates and /ID.
- **Metadata.** Title is the paper title, Author is "Curated by Paata Ivanisvili", and Creator, Producer, Subject and
  Keywords are empty; there is no metadata stream; 23 pages, letter size.
- **Author line and acknowledgment.** The author line (line 57) and pdfauthor (line 6) are unchanged. The acknowledgment
  line (line 1039) is unchanged and is still the only mention of software tools.
- **Name scan.** There are no e-mail addresses or company names in `main.tex`, `STATUS.md`, `REVISIONS.md` or `code/`.
  The only at-signs in `code/` are Python decorators.
- **Reruns** (copies in `/tmp/aud2v2r1/code`, at nice 10, with 2 threads, each under `timeout 600`):
  - `check_spiral.py` (31.7 s wall time) reproduces the new committed `check_spiral.txt` byte for byte.
  - `check_constants.py` reproduces its committed output byte for byte.
  - `sim_flow.py 400000 400000` reproduces my earlier reduced run (`code_audit2_v2/sim_flow_400k.txt`) except the two
    timing lines.
  - `check_grid.py 100000` reproduces my earlier `code_audit2_v2/check_grid_100k.txt` except the timing line.
