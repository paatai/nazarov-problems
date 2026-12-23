# Status — paper/dilation-transport

## FINAL (version 2; 2026-12-09 07:24 PT). Version 2, revision 1 passed both paper audits: audit 1 (`AUDIT_paper_1_v2.md`) PASS WITH FIXES → confirmation PASS; audit 2 (`AUDIT_paper_2_v2.md`) PASS WITH FIXES → confirmation PASS. `main.tex` md5 001e140df6081f847c3ef6f132bc2916, `main.pdf` md5 34cd005d3e5fe014ce645e6f548d1a47, 24 pp. History: Version 2: draft (awaiting two paper audits)

- Files: `main.tex` md5 2afd78f156a6338c4bcdf017c850c1ee, `main.pdf` md5 09753a612bef7b34b4221a966e6ba77f, **24 pp.**
  (version 1: 15 pp., FINAL; it is commit 703053c9, `main.tex` md5 1cb4b446291fb7ff155a27298c0f71fb, `main.pdf` md5
  2fae769811e112e16974f1b6c09cbb2c; its record is kept unchanged below).
- Title unchanged: "A transport proof of the one-dimensional sharp dilation inequality and an obstruction for transference plans".
  Author line and pdfauthor "Curated by Paata Ivanisvili"; PDF Creator and Producer empty. The acknowledgment is the required
  sentence, unchanged from version 1; it is the only mention of companies or software agents. No e-mail addresses or affiliations.
- Build: three pdflatex passes in /tmp (`/tmp/dt_v2/build`); only `main.pdf` copied into the repository. Third pass and final
  log: no warnings, no undefined references, no duplicate destinations, no overfull or underfull boxes (none > 5pt, none at
  all). Pass 1 has the usual undefined-reference warnings; pass 2 has none.
- Written from: version 1; `targets/dilation-transport/AUDIT.md` (coordinator's verdict, second pass); `constructor_B.md`;
  `audit_hostile_B.md` (all fixes S1, S2, M1–M10 applied); `blind_reconstruction_B.md` (equality with two components, the
  ω = ψ per-piece form, the explicit Jacobian form, the false linear form, the approximation steps of K′).
- Answer now: **in dimension one, yes — by a single plan.** Theorem 1.4 (= Theorem R): for the monotone plan T from μ_C to μ
  (C relatively closed, 0 < μ(C) < 1), the δ-property of the points of C on the initial pieces of their own transport segments,
  condition (I_T) (= (I2) of the target files), implies μ(A) ≥ φ(μ(C)) for every κ ≤ 1. Corollary 1.5 (= R′): with C = Ã this
  is the sharp inequality. n ≥ 2 by transference plans remains open (Problem 10.1).
- Structure of version 2: new §1.6 (statement of Theorem 1.4 and Corollary 1.5, summary of §8), new §1.7 (credits, novelty,
  verification), new §8 (one transference plan in dimension one). Old §8 → §9, old §9 → §10: Propositions 9.1, 9.2,
  Corollary 9.3, Remark 9.4 (rewritten as a pointer to Remark 8.12); old Problem 9.1 (single plan) removed as answered; old
  Problem 9.2 rewritten as Problem 10.1; new Problem 10.2 (K2 without (b), two-dimensional transfer lemma); old 9.3 → 10.3.
- Reconciled version-1 passages: abstract (rewritten); §1.3 last paragraph (adds Theorem 1.4); §1.4 ("whether one global plan
  can be used is open" replaced); §1.5 after Theorem 1.3 ("whole segments" vs "initial pieces"); Remark 6.3 (pointer to
  Remark 8.5); §7.1 (adds the positive implication with (I_T)); §7.3(a) ("whole segments [T(x),x]"); §7.3(b) rewritten (the
  lost information is exactly the initial-piece information; version 1's "is not a transport segment" was superseded); §7.4
  (product case: (I_T) suffices); Remark 9.4; §10.

### Items of version 2 and how they were checked
"Both" = confirmed by the second-pass hostile audit and the blind reconstruction; "hostile only"; "blind only" = taken from
the blind reconstruction (hostile audit not shown this form); "new in the paper" = written here, in neither check.

| Item | Statement | Checked |
|---|---|---|
| (1.6), (I_T) | Monotone plan T = F⁻¹∘F_C; condition (I_T) on initial pieces of the transport segments | both (definitions) |
| Lemma 8.1 | T nondecreasing, pushes μ_C to μ; gaps, centres z_J = F⁻¹(F_C(a)) = T(a) = T(b) | both (facts); written proof new in the paper (elementary) |
| Lemma 8.2 | (I_T) ⟺ one-sided conditions (S_J), (P_J) at gap endpoints up to the centres | hostile only |
| Lemma 8.3 | ω(w) = χ(w)/w nondecreasing; increasing for κ < 1 | both (star-shapedness); strictness: blind only |
| Lemma 8.4 | Half-line form of Proposition 4.4 | both |
| Thm 1.4 | Theorem R: three cases (z ≤ a, z ≥ b, a < z < b), per-piece bound (8.2), share identities (8.3)–(8.5) | both; identities also symbolic (`code/h1_identities.py`, hostile) |
| Cor. 1.5 | R′: sharp inequality from the plan μ_Ã → μ | both |
| Remark 8.5 | Relation to the proof of Theorem 1.2 (same per-piece step and same star-shapedness; differences: decomposition at the plan's centres and hypothesis (I_T); "the share mechanism needs the plan's centres"); half-line maps Θ(η_y + (1−κη_y)ξ) | wording required by the hostile audit (S2, M8); identity hostile only (h1) |
| Prop. 8.6 | Equality, κ < 1: at most two components | both |
| Prop. 8.6 | Two components force C = (α,a₁] ∪ {c} ∪ [b₂,β), T(a₁) = T(c) = T(b₂) = c; examples with one and two components on the two-sided model | blind only (constructor B had only "at most two gaps") |
| Prop. 8.7 | Hierarchy: C ⊂ Ã ⟹ (I_T) ⟹ (H_T); (H_T) insufficient (Theorem 1.3, recast); (I_T) sufficient; (I_T) ⊋ (C ⊂ Ã) (one-gap example, uniform instance) | hostile only; in (b) "on a set of positive μ_C-measure" new in the paper (immediate from §7.3(a)) |
| Remark 8.8 | Closed-form suprema 0.978134… (C ⊂ Ã) and 0.979322… ((I_T)) relative to χ(1−s) | hostile only (`code/h6_hierarchy_example.py`; M10: closed forms) |
| §8.5, (8.6) | Bobkov's Jacobian–Hölder estimate in 1D; equality ⟺ p(T(x)) = s^{κ−1}p(x), equivalently T′ = s^{−κ} (T affine) | estimate KNOWN [Bob07]; equality (H) hostile only, wording fix M2 |
| §8.5 | Class VT (V1)–(V3); vacuity without (V2)–(V3) (V0); one interval of B: VT reaches φ(s) | hostile only |
| Prop. 8.9 | V: interval-certified failure of every admissible VT time (κ = 0, one boundary gap, four intervals of B): bound ≤ 0.6525379 < φ(s) = 0.7202334… | hostile only (enclosure computed by the audit, `code/h2_vt_recheck.py`); M4 wording; the written induction proof (τ nonincreasing, existence of the crossing points, forced lower bounds) new in the paper |
| §8.6 | Product configurations: (I_T) suffices line by line; Jensen loss of fibrewise bounds | hostile only; "(I_T) fails in Corollary 7.2" new in the paper (immediate) |
| Prop. 8.10 | K2: planar Knothe plan, supergraph cores, (H_T) at boundary points, hypotheses (a) (Φ locally Lipschitz, injective, full image, λ decreasing in x₂) and (b) (ρ nondecreasing) ⟹ sharp | both; regularity wording hostile (M5) |
| (8.8) | det DT^⟨θ⟩ ≥ ((1−θ) + θ√det DT)² = M_{1/2}(1, det DT; 1−θ); the linear form is false (difference −θ(1−θ)(1−T₁′)(1−∂₂T₂)) | blind only (explicit form and false linear form); same bound as constructor B's (δ + (1−δ)√D)² at θ = 1−δ |
| Remark 8.11 | (a) orientation; (b) R_δ extremal, T_δ(C) = K∖R_δ, 1 − μ(R_δ) = s^δ∫a^δ(δ+(1−δ)a) ≥ s^δ; (c) criteria Dh′ ≥ 0, T₁′h(1+h) ≥ h + Dh′ and numbers | hostile only (`code/h3_k2_criteria.py`; M6, M7 values) |
| Remark 8.12 | K′: Klartag's needles with guiding function [Kla, Thms 1.2, 1.5, arXiv numbering] + Theorem 1.4 per needle; hypotheses explicit; approximation steps listed, not written | statement both; credits and "not a transference-plan proof" required by the hostile audit (S1, M1) |
| §1.6, §1.7, §10 | Introduction, credits and novelty, verification paragraph, open problems | new in the paper (text) |

### Flagged items
1. K2 Jacobian bound. The task asked to "correct" it to det DT_t ≥ ((1−t)+t√det DT)². Constructor B's (δ + (1−δ)√D)² =
   M_{1/2}(1,D;δ) was already correct. The paper writes it as (8.8) with T^⟨θ⟩ = (1−θ)id + θT, because §1.3 uses the opposite
   convention T_t = t·id + (1−t)T, so that T^⟨1−δ⟩ = T_δ. This is an explicit restatement, not the correction of an error.
2. Title unchanged. It is still accurate, but it does not mention the main new result (one plan suffices in dimension one).
3. [Kla, p. 65] is known only through Tsuji's citation ([Tsu, §1]); the dilation statement is not in the arXiv version, and the
   published memoir was not inspected. The paper says this in Remark 8.12. Theorem numbers 1.2 and 1.5 are arXiv numbering
   (bibliography note added).
4. Remark 8.12: the approximation steps (truncation, smoothing of p^{κ/(1−nκ)} or log p, inner approximation by compact sets)
   are listed but not written out; the paper says both second-pass checks did them.
5. Proposition 8.9: the data are 16–17-digit decimals, read exactly; the certificate is for those decimals. The class VT needs
   locally BV times; measurable times are not covered (said in the paper).
6. New in the paper, not in either check (all elementary): the written proof of Lemma 8.1; the induction in the proof of
   Proposition 8.9 (monotonicity of τ from (V2)–(V3), existence of the crossing points); "positive μ_C-measure" in
   Proposition 8.7(b); "(I_T) fails in the setting of Corollary 7.2"; the remark that the middle core point carries no
   information.
7. Novelty claims (Theorem 1.4, Lemma 8.2, share identities, Propositions 8.6, 8.7, 8.9, Step 2 of Proposition 8.10) rest on
   the second-pass OpenAlex and arXiv searches; MathSciNet and zbMATH were not available.
8. The paper's verification paragraph (§1.7) describes the checks generically (adversarial audit, blind reconstruction); the
   paper audits of version 2 should check it against `AUDIT.md`.

### Code (`code/`), version 2
Copied from `targets/dilation-transport/code_hostile_B/` and rerun in /tmp; all four outputs byte-identical to the stored ones.
- `h1_identities.py` (sympy, < 1 s) → `h1_identities_output.txt`: share identities (8.3)–(8.5), Γ⁻ + m + Γ⁺ = 1 − s, the
  self-similarity identity of Remark 8.5. Cited in the proof of Theorem 1.4.
- `h2_vt_recheck.py` (fractions + mpmath, < 1 s) → `h2_vt_recheck_output.txt`: exact core x₀ = 0.06538495149025435, forced
  times at 40 and 80 digits, interval enclosure of the bound [0.65253780800024796874…] and of φ(s) [0.72023345457303164962…],
  "certified bound < phi(s): True". Cited in Proposition 8.9.
- `h3_k2_criteria.py` (mpmath + numpy, about 15 s) → `h3_k2_criteria_output.txt`: margins of (b) and μ(R_δ)/χ(1−s). Cited in
  Remark 8.11(c).
- `h6_hierarchy_example.py` (mpmath, < 1 s) → `h6_hierarchy_example_output.txt`: the closed forms of Remark 8.8.
- `p7_check.py` and its output: unchanged from version 1.

## Version 1 (FINAL, 15 pp.): record, unchanged
Everything below describes version 1 (numbering of version 1: its §8 is now §9 and its §9 is now §10).

- Target: dilation-transport (P051-Q2; problem N105). The question is whether the sharp dilation inequality
  μ(A) ≥ (δμ(A_δ)^κ + 1 − δ)^{1/κ} for κ-concave probability measures can be reached "by virtue of suitable transference
  plans, even in dimension one". The question is in Bobkov and Nazarov, *Sharp dilation-type inequalities with fixed parameter of
  convexity*, Zap. Nauchn. Sem. POMI 351 (2007), §1, p. 56. The paper quotes both paragraphs verbatim from
  `data/pdf/P051_bobkov.txt`, lines 92–105. It also quotes the related sentences of Bobkov 2003 (Remark 2.3, p. 156) and
  Bobkov 2007 (§4, p. 1080), and the invitation in Nazarov–Sodin–Volberg (§1, p. 4 of arXiv:math/0108212), all checked verbatim.
- Answer, with the scope of `targets/dilation-transport/AUDIT.md` (partial):
  - In dimension one the sharp inequality is proved by "model transport" (MT). For each side of each gap of the closed core of
    A_δ, the equality case of the extremal measure ν_κ is transported by the increasing map from ν_κ to μ, to a normalized
    restriction of μ, or to the reflection of one of these measures, and κ-concavity enters only through the concavity of these maps. The proof uses no localization, no surgery and no
    rearrangement of μ. It is **not** a single global transference plan. (Theorem 1.2.)
  - Obstruction for κ = 0: the information used by Bobkov's transference-plan scheme, namely the δ-property along the plan's own
    segments (H_T) together with log-concavity, does not imply the sharp inequality with μ(A_δ) replaced by the mass of the source
    set C of the plan, μ(A) ≥ φ_{0,δ}(μ(C)), which is what such a proof would need ((1.4) itself holds for these sets). This
    holds for every δ, already in dimension one. (Theorem 1.3.) The scope remark (§7.3) says the theorem excludes only arguments that use (H_T) alone, and that C ⊄ A_δ
    in the example.
  - **Open:** a single global plan in dimension one (Problem 9.1), and n ≥ 2 by transport (Problem 9.2).
  - The abstract, §1.4–1.5, Remark 6.3, §7.1, §7.3, §8.3 and §9 all say this.
- Paper: `main.tex` / `main.pdf`, **15 pp.**, titled "A transport proof of the one-dimensional sharp dilation inequality and an
  obstruction for transference plans".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). PDF Author is "Curated by Paata Ivanisvili", with
    Creator and Producer empty. The preamble follows `paper/polygon-lebesgue/main.tex`.
  - Built with three pdflatex passes: the third pass has no warnings of any kind, no undefined references, no over- or underfull
    boxes. Auxiliary files removed (`latexmk -c`). Correction: for the audited version (main.tex 6f24414e…) "no warnings" was
    false; every pass gave the pdfTeX warning "destination with the same identifier (name{equation.7.1}) has been already used"
    (found by both paper audits). Fixed by R1 (`equation*` for (H_T)); the revised build has no such warning in any pass.
  - The only mention of companies or software agents is the required last line before the bibliography, in an unnumbered
    Acknowledgments subsection.
  - Files: `main.tex` md5 1cb4b446291fb7ff155a27298c0f71fb, `main.pdf` md5 2fae769811e112e16974f1b6c09cbb2c (revised version;
    audited version: 6f24414e7b71a8e40f8cc98910e6951e, a9f5bea754e6f686de9204cd40b48072). Changes: `REVISIONS.md`.
- Written from `targets/dilation-transport/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`) and the sources listed under References.
  - Theorem 1.2: the constructor's proof (L2 by Abel summation with f = 1/w, P3, P4), with the hostile audit's presentational
    fixes (a)–(d): K is the supporting interval; A_δ = A ∩ Ã; the tail-class remark; and [NSV, Appendix] cited only as the
    analogue of the reduction.
  - Theorem 1.3: the blind reconstruction's explicit construction. It uses a greedy prefix (0, y₀] and a lagging comb
    r_j = δ(h(c_j) − h(c_{j−1})), with the blind's explicit m and ε_δ. The only change is that e^{−τ} ≥ 1 − τ is used to choose
    τ = ε_δ/(2(δ + ε_δ)).
  - The scope remark required by the hostile audit for P7 is §7.3. The C5 fix (Theorem 1.2 applied on the supporting interval of
    the one-dimensional measure, then transferred to (0,1) by monotonicity of the enlargement) is in the proof of Corollary 8.3.
    The P6 fixes (endpoint-form lifting of segments; κ-concavity of μ∘P⁻¹ via compact subsets) are in the proof of
    Proposition 8.1.
- Not included: the numerical cone item N7 (only Problem 9.3 asks the question); the constructor's §12 sub-question on
  variable-time maps; R5′ is mentioned only as an explicitly unclaimed possibility (Remark 8.4).

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to the verdict in `AUDIT.md` (T1 and P7: hostile VALID and blind VALID).
"Hostile only" means hostile-checked, not blind-reconstructed. "BEYOND" means beyond the verified list: these items need a blind
check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1–1.3 | Definitions (A_δ with closed and degenerate segments, κ-concavity, φ_{κ,δ}); verbatim quotes; description of Bobkov's scheme ((4.4)–(4.7) and Theorem 4.1 of [Bob07]) | from the sources |
| Thm 1.1 | Bobkov–Nazarov Theorem 1.1 | KNOWN [BN] (cited) |
| §1.4 | Definition (MT) of a proof by model transport, with disclaimers (not a single global plan; in 1D transport is a change of variables) | from `NOTE.md` / `AUDIT.md` |
| Lemma 2.1 | φ concave, nondecreasing; χ = 1 − φ(1 − ·) convex and superadditive | elementary; verified (part of T1) |
| Lemma 2.2 | Extremal measure ν_κ: (a) monotonicity; (b) S(tξ+(1−t)η) = M_κ(S(ξ),S(η);t); (c) φ(S(ξ)) = S(δξ) = [BN (6.1)]; (d) sharpness for half-lines | (c), (d) KNOWN [BN §6]; verified (part of T1; sharpness checked by the hostile audit §1.8) |
| Lemma 2.3 | T = G⁻¹∘S pushes ν_κ to μ and is concave; w = T′₊ positive, nonincreasing, right-continuous; \|T(X)\| = ∫_X w | (a), (b) KNOWN [BN, proof of Lemma 6.1]; verified (part of T1) |
| Lemma 2.4 | Normalized restrictions and reflections are κ-concave | elementary; verified (part of T1) |
| Lemmas 3.1–3.2 | Closed core Ã: A_δ = A ∩ Ã, Ã closed, \|Ã∖A\| = 0; gap endpoints lie in Ã; one-sided conditions (P_a), (S_b) | verified (T1) |
| Lemma 3.3 | Reduction to single gaps | KNOWN [BN Lemma 4.2]; verified |
| Lemma 4.1 | Transfer lemma (L2) | verified (T1) |
| Remark 4.2 | (a) attribution of the integration by parts; (b) example: the conclusion fails for a nondecreasing weight | (a) from the audits; (b) BEYOND |
| Lemma 4.3 | Bathtub inequality for a nonincreasing density | elementary; verified (part of P3) |
| Prop. 4.4 | Boundary gaps (P3), equality for ν_κ and B′ = (0, δx₀) | verified (T1) |
| Remark 4.5 | Relation to [BN Lemma 6.1] and to the exceptional interval | attribution |
| Prop. 5.1 | Interior gaps (P4), split at the transport centre z, F(z) = u/s | verified (T1) |
| Remark 5.2 | (a) R(a) = R(b) = z for the increasing map R: μ_{K∖J} → μ; (b) one map from the two-sided model (u/s)ν̌_κ + (v/s)ν_κ; (c) the split at z gives the best bound among all splits | (a) checked in the hostile audit §1.7; (b), (c) BEYOND |
| §6 | Proof of Theorem 1.2 (assembly) | verified (T1) |
| Sentence after the proof | μ(A) ≥ φ(μ(Ã)) whenever Ã ≠ ∅, also if μ(Ã) = 0 | edge case checked in the hostile audit §1.8; BEYOND as a written statement |
| Remark 6.1 | List of ingredients | description |
| Remark 6.2 | Theorem 1.2 holds for measures with κ-concave tails (density positive a.e., (6.1)); explicit example p = c(1 + sin(5x)/10) on (0,1), κ = 0, with log-concave tails but neither log-concave nor unimodal | observation: hostile-audit fix (c), hostile only; the example and its hand proof: BEYOND |
| Remark 6.3 | In what sense this is a proof by transport | interpretation (from `AUDIT.md`) |
| §7.1 | Formalization (H_T) of the information in Bobkov's scheme; the implication (H_T) ⟹ μ(A) ≥ φ(μ(C)) is what a sharp proof by this scheme would need | hostile audit §2.2 ("meaningful"), wording as required there |
| Thm 1.3 | Obstruction (P7) for μ = e^x dx on (−∞,0), every δ, with explicit m = min{1/2, ε_δ/(8δ(1−δ))}, ε_δ = (1 − 2/e) min{1−δ, 3δ/(8e)} | verified (hostile VALID, blind VALID); NEW as far as we can tell; τ = ε_δ/(2(δ+ε_δ)) via e^{−τ} ≥ 1 − τ |
| Remark 7.1 | Numerical values for δ = 1/2 (explicit parameters; m = 0.3, τ = 0.002) | numerical illustration from `code/p7_check.py`; BEYOND (numbers only) |
| §7.3 | Scope: (a) C ⊄ A_δ, with the explicit points x − x₀ < (1−δ)y₀/δ; (b) what information is lost; (c) the mechanism | (a) required by the hostile audit; the explicit points BEYOND; (b), (c) interpretation |
| Cor. 7.2 | Product measures μ ⊗ λ in ℝⁿ: the map (T(x), y) is the Knothe map (every ordering of the coordinates) and the Brenier map; (H_T) holds and μ̂(Â) < μ̂(Ĉ)^δ | hostile-checked, not blind-reconstructed — needs a blind check by the paper audits |
| Prop. 8.1 | Cylindrical sets A = K ∩ P⁻¹(E): sharp inequality via the projection argument of [NSV] and Theorem 1.2 | hostile-checked, not blind-reconstructed — needs a blind check by the paper audits (P6, fixes applied) |
| Prop. 8.2 | Naive transfer T⁻¹(A_δ) ⊂ (T⁻¹A)_δ fails for every increasing C² diffeomorphism with T″ ≢ 0 | hostile-checked, not blind-reconstructed — needs a blind check by the paper audits (P8); the written quantitative choice (θ = a₂δ/(4a₁), ω(L) < a₂δ(1−δ)/8) differs from the constructor's o(L) argument |
| Cor. 8.3 | Theorem 1.1 in every dimension from Theorem 1.2 and [BN Lemma 3.3] (localization, not transport) | KNOWN result [BN Thm 1.1]; proof by citation, hostile VALID as cited (C5) |
| Remark 8.4 | Klartag needles + Theorem 1.2: possible transport-type route, explicitly not claimed (smoothness and first-moment hypotheses) | R5′ conditional; not claimed |
| §9 | Problems 9.1 (single plan in 1D), 9.2 (n ≥ 2 by transport), 9.3 (Theorem 1.3 for κ ≠ 0 and for convex bodies) | open |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Remark 4.2(b): with ξ₀ = 2, δ = 1/2, w = 1/10 on (0,1), w = 1 on [1,2] and E = (0, 21/20), condition (4.1) holds but
   |E| > δξ₀. So the monotonicity direction in Lemma 4.1 is needed.
2. Remark 5.2(b): the increasing map from (u/s)ν̌_κ + (v/s)ν_κ to μ sends 0 to z. Its restriction to (0, c_κ) is the map of
   Lemma 2.3 for μ_R, and its restriction to (−c_κ, 0) is ξ ↦ −Ť_L(−ξ).
3. Remark 5.2(c): splitting an interior gap at any z′ gives the bound 1 − M_κ(u, F(z′); δ) − M_κ(v, G(z′); δ) ≥ χ(μ(J)). The
   inequality uses the concavity and homogeneity of M_κ(·,·;δ) for κ ≤ 1.
4. The sentence after the proof of Theorem 1.2: μ(A) ≥ φ(μ(Ã)) whenever Ã ≠ ∅, so μ(A) ≥ (1−δ)^{1/κ} for κ > 0 when μ(Ã) = 0.
5. Remark 6.2:
   - the extension of Theorem 1.2 to probability measures with a density positive a.e. on K whose tails satisfy (6.1) (hostile
     only);
   - the example p(x) = c(1 + sin(5x)/10) on (0,1), with (log G)″ < 0 and (log F)″ < 0 by |p′| ≤ c/2 < (81/110)c ≤ p², and
     (log p)″ > 0 at 3π/10 (new here, proved by hand). Its density is not unimodal.
6. Remark 7.1: the numerical values (from `code/p7_check.py`).
7. §7.3(a): for x ∈ C with x − x₀ < (1−δ)y₀/δ, the segment [x₀ − y₀, x] shows that x ∉ A_δ.
8. Corollary 7.2 (product extension of P7; Knothe for every ordering of the coordinates, Brenier by McCann's uniqueness) —
   hostile-checked, not blind-reconstructed.
9. Proposition 8.1 (P6). The written proof includes the endpoint lifting of segments, the κ-concavity of μ∘P⁻¹ via compact
   subsets of tP⁻¹(X) + (1−t)P⁻¹(Y), and the identification of the supporting interval of μ∘P⁻¹ with P(K). Hostile-checked,
   not blind-reconstructed.
10. Proposition 8.2 (P8), with the explicit Taylor-remainder proof and the reflection T⁻(x) = −T(−x) for T″(x′) > 0 —
    hostile-checked, not blind-reconstructed.
11. Corollary 8.3, details of the reduction to [BN Lemma 3.3]:
    - point masses;
    - the supporting interval K′ ⊂ (0,1);
    - the direction (1.5) ⟹ (2.3) of [BN p. 59];
    - B′^δ computed in K′ is contained in B^δ computed in (0,1).

## References
Fifteen items.
- Checked against texts (sources outside the repository were kept in /tmp):
  - [BN]: `data/pdf/P051_bobkov.txt` (Zapiski pp. 54–78), the text the catalogue entry `catalog/papers/P051.md` is based on.
    Checked:
    - the quote (p. 56) and Theorem 1.1 (p. 55);
    - §2: closed and degenerate segments, the endpoint remark and measurability (p. 57), B^δ (p. 58), (2.1), (2.2),
      Theorem 2.1 and the equivalence (p. 59);
    - Lemmas 3.2–3.3 (pp. 60–61), Proposition 4.1, Lemma 4.2, (4.6)–(4.7), §5;
    - §6: (6.1), (6.2), Lemma 6.1, sharpness (pp. 71–72);
    - the reference list (pp. 77–78).
    Bibliographic data from `catalog/papers/P051.md`.
  - [NSV]: arXiv TeX `data/src/P020/main.tex` and `data/pdf/P020_arxiv.txt`. Checked the title, the quote (p. 4 of the arXiv
    PDF), the Remark on endpoint segments, the Claim (cylindrical sets) and the Appendix. Journal data from [BN]'s reference
    list, item 15.
  - [Bob03]: author's PDF (/tmp). Checked the quote in Remark 2.3 (p. 156), Theorem 2.1 and Remark 2.2 (Brenier map).
    Bibliographic data from [BN]'s list, item 1.
  - [Bob07]: journal PDF (/tmp). Checked the header (vol. 12, paper no. 39, pp. 1072–1100), Theorem 4.1 and the quote
    (p. 1080), (4.4)–(4.7) (p. 1081), and "with y = T(x)" (p. 1082).
  - [Fra]: arXiv:0807.0080v1 (/tmp). Checked the title, Theorem 1 and §4. Journal and DOI 10.1214/ejp.v14-695 (2009) from the
    OpenAlex record; the paper number 71 and the pages 2068–2090 were not checked against the journal.
  - [Kla]: arXiv:1408.6322 (/tmp), Theorem 1.2 and its hypotheses. Mem. AMS no. 1180 from the DOI 10.1090/memo/1180
    (OpenAlex).
  - [Tsu]: arXiv:2104.04705 (/tmp), §1 and Remark 4.2. Journal and DOI 10.1515/agms-2020-0128 (2021) from OpenAlex; no pages
    given.
- Bibliographic data only, from [BN]'s reference list (texts not inspected): [Bor74] (item 3), [Bor75] (item 4), [Bou] (item 5),
  [FG] (item 8), [Kno] (item 12) and [LS] (item 14). The issue number of [LS] is omitted ([BN] gives No. 3).
- [Bre], [McC]: standard references, cited for the existence and uniqueness of the Brenier map. Bibliographic data from memory,
  not checked against a source.

## Code (`code/`)
`code/p7_check.py` is single-threaded (Python with mpmath, 50 digits) and runs in about 30 s. Its output is
`code/p7_check_output.txt`. For δ ∈ {0.2, 0.5, 0.8} with the explicit parameters of Theorem 1.3, and for δ = 1/2 with
m ∈ {0.05, 0.1, 0.2, 0.3} and τ = 0.002, it:
- builds B′;
- checks N(y) ≤ δh(y) on a grid: the minimum margin is ≥ −1.3·10⁻⁴⁸, which is rounding, with equality at the breakpoints c_j;
- checks N(c_j) = δh(c_j);
- evaluates μ(C)^δ − μ(A) by exact interval integrals truncated at z = 80 (the omitted part is positive).
The gap is positive in all seven cases. All numbers in Remark 7.1 come from this output. They illustrate a proved statement and
are not used in any proof.

## Status
**FINAL** (passed two independent paper audits; both round-1 re-reviews PASS on main.tex md5 1cb4b446…, main.pdf md5 2fae7698…, 15 pp.).
Paper audits 1 and 2: PASS WITH MINOR
REVISIONS, no mathematical error. All required changes are applied (audit 1 R1–R7, audit 2 R1–R3; at ll. 35 and 93 one merged
sentence: the obstruction is for κ = 0, and what fails is μ(A) ≥ φ_{0,δ}(μ(C)), not (1.4)). Optional: audit 1 O1 (first
part), O2–O5, O6 (cross-reference only), O8 and audit 2 O1–O5 applied; audit 1 O1 (second part), O6 (added concavity claim), O7
and the κ < 1 add-on of R3 declined, with reasons. One statement change to re-check (`REVISIONS.md`, section "Changes that strengthen a statement"):
Corollary 7.2 now uses Ĉ = C×Ω, Â = A×Ω with Ω the open convex set carrying λ, and states that μ̂ has supporting convex set
K×Ω, so that it is literally an instance of (H_T). Build: third pass and final log without any warning; the duplicate-destination
warning is gone from all passes; 15 pp.

## Audits
- 2026-12-07 03:08 PT: paper audit 1 (bc-d82308bc…) and paper audit 2 (bc-6c71997b…) launched (time box ~2.5 h, incremental saving). Blind checks of the
  statements beyond the verified list, derived before reading the paper's proofs: audit 1 items 1–7; audit 2 items 8–11.
- 2026-12-07 03:34 PT: paper audit 2 finished (`AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS**. Blind checks, derived before reading the proofs:
  items 8 (Cor. 7.2), 9 (Prop. 8.1), 10 (Prop. 8.2), 11 (Cor. 8.3) VALID; items 1–7 checked as written VALID; core (Theorem 1.2 with its lemmas,
  Theorem 1.3 with the scope remark) correct line by line; citations check; `p7_check.py` reproduces; PDF current; metadata fine. Required:
  R1 (ll. 422, 424) use equation* for the (H_T) display — the build gives a pdfTeX duplicate-destination warning, so "no warnings" was false;
  R2 (ll. 35, 93, 494) "violate the inequality" / "(H_T) does not imply (1.4)" read literally contradicts Theorem 1.1 — what fails is
  μ(A) ≥ φ(μ(C)) (replacement text in the report); R3 (l. 403) "half-lines with a common endpoint at infinity" is wrong for bounded K.
  Optional O1–O5. Paper audit 1 pending.
- 2026-12-07 03:39 PT: paper audit 1 finished (`AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS**. Blind checks: items 1, 2, 3, 4, 6, 7 VALID (item 6:
  `p7_check.py` byte-identical on one core, independent recomputation agrees); item 5 VALID WITH FIXES (R3); Theorems 1.2, 1.3 and all proofs
  VALID; citations correct incl. the verbatim question (BN §1, p. 56), Brenier/McCann and Fradelizi's pages; PDF current; metadata fine.
  Required: R1 (ll. 422, 424) equation* for (H_T) (= audit 2's R1; duplicate anchor equation.7.1); R2 (ll. 35, 93) add "for κ = 0" to the
  obstruction; R3 (l. 407) "strictly larger class" false for κ = 1; R4 (ll. 100, 415) say "the increasing transport map"; R5 (l. 399) Lemma 3.1(c)
  also uses the δ-property on [x−r, x+r]; R6 (l. 498) "x close to x₀" contradicts "small y"; R7 (ll. 35, 98, 112, 399, 415) for right boundary
  gaps and left halves of interior gaps the maps go to the reflections of μ and μ_L. Reviser launched.
- 2026-12-07 03:56 PT: revisions applied (`REVISIONS.md`): all required changes of both audits (audit 1 R1–R7, audit 2 R1–R3; ll. 35, 93
  one merged sentence: obstruction for κ = 0, what fails is μ(A) ≥ φ_{0,δ}(μ(C)), not (1.4); small precisions: R3 "with a supporting
  interval", R5 "apart from the closedness of Ã", R7 "transported by such a map", l. 112 "intervals that share an endpoint of K");
  optional applied: audit 1 O1 (first part, = audit 2 O3), O2, O3, O4, O5, O6 (cross-reference only), O8 (`p7_check.py` docstring;
  rerun byte-identical), audit 2 O1, O2, O4, O5; declined with reasons: audit 1 O1 (second part), O6 (concavity claim), O7, R3's
  κ < 1 add-on; one statement change flagged for re-check: Corollary 7.2 (Ĉ = C×Ω, Â = A×Ω, supporting set K×Ω); three pdflatex
  passes, third pass and log without any warning, no duplicate-destination warning in any pass, `latexmk -c`; metadata and
  acknowledgment unchanged; STATUS answer bullets aligned with audit 1 R7 and audit 2 R2; main.tex md5 1cb4b446291fb7ff155a27298c0f71fb,
  main.pdf md5 2fae769811e112e16974f1b6c09cbb2c (15 pp.). Awaiting confirmation by both referees.
- 2026-12-07 04:05 PT: paper audit 1 re-review (round 1, main.tex md5 1cb4b446…): **PASS** — Corollary 7.2 VALID (Ω exists and is unique — the interior of
  λ's support; by [BN, Lemma 3.1] μ̂ is log-concave and concentrated on K×Ω, its supporting set; push-forward, Knothe and Brenier–McCann steps,
  the convex extension of Ψ and the segment estimate hold, so the corollary is an instance of (H_T)); all ten required changes applied correctly;
  optional changes correct, declined items soundly reasoned; zero warnings in pass 3, no duplicate-destination warning in any pass; PDF, metadata
  and writing rule fine. Optional: the new Remark 7.1 sentence could be worded more precisely. Paper audit 2 re-review pending.
- 2026-12-07 04:06 PT: paper audit 2 re-review (round 1, main.tex md5 1cb4b446…): **PASS** — Corollary 7.2 re-derived and VALID (Ω exists and is unique by
  [BN, Lemma 3.1]; μ̂ log-concave with supporting convex set K×Ω; push-forward, Knothe and Brenier claims hold, McCann's Main Theorem applied to
  the convex extension Ψ; an instance of (H_T)); required changes of both reports applied correctly; zero warnings in the final log; PDF current;
  metadata exact. Status: **FINAL** (passed two independent paper audits).

