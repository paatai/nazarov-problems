# Paper audit 2 — `paper/bellman-bump/` ("Nonexistence of a Bellman function for one-sided bumps")

Auditor: paper auditor 2 (independent). A file `AUDIT_paper_1.md` appeared in the directory during this audit; it was not opened.
Audited version: `main.tex` md5 f25ab31f1c6de023a23019a10a1a9344 (632 lines), `main.pdf` md5 f44b7dcb2530b1770b81d07538325e35 (13 pp.).
Sources used: the paper; NRV TeX `data/src/P087/main.tex` (and `data/pdf/P087_arxiv.txt` for page numbers); `targets/bellman-bump/AUDIT.md`;
`STATUS.md`; `code/`. Scratch work in `/tmp/audit2/` (builds, re-run of the paper's script, my own exact-arithmetic script
`/tmp/audit2/my_checks.py`). No git write command was run; this file is the only file written in the repository.

Order of work: the section "Derivations for 2(a)–(c)" below was written after reading only §1, §2 (definitions, Lemmas 2.2, 2.4,
2.5) and the *statements* of Propositions 3.1, 6.1, 7.1, 7.3 (plus NRV §§5–9), before reading the proofs in §§3–7. The comparison
paragraphs at the end of each part of that section were added afterwards.

## Summary

The paper answers the question of Nazarov, Reznikov and Volberg (NRV §9) negatively: no function B with the conditions (27) exists.
This holds in a weak reading that covers every C² function on the interior Ω°, for δ₁ < 2c (Theorem 1.1). It also proves
nonexistence for the thresholds L ≥ Kuv: for δ₁ < 4c/K without the condition B'_A ≥ 0 (Theorem 1.2), and for δ₁ < 3Kc/(K+½)² with
it (Theorem 1.3). Corollary 1.4 deduces nonexistence for every useful δ₁ < c when K ≤ 4.

I re-derived by hand every point, segment membership, identity, move and inequality in the proofs of Theorems 1.1, 1.2 and 1.3. I
then rechecked them in exact rational arithmetic for many parameter sets. All of them are correct. My blind derivations of
Proposition 3.1 / Remark 3.2, Proposition 6.1 / Remark 6.2 and Propositions 7.1 and 7.3 agree with the paper's proofs.

I found one incorrect statement. On line 271 (Remark 3.2(2)), "the condition (b) is not used" is listed as one of three ways in which
Theorem 1.1 improves on the dyadic example. But the example's own argument does not use (b) either: it is carried out in \ocW₁, the
class without (b), and the cases of Lemma 2.5 it uses do not involve (b). The fix is to delete one clause (R1).

Everything else in the paper is accurate:
- The attribution of the question to NRV, the quotation and the description of NRV Theorem 9.1 match the NRV source.
- The statements about the conjecture being open (Lerner's quotation, the neutrally cited unrefereed preprint) are accurate, and so is
  the hedged novelty claim.
- The paper says clearly and repeatedly that it proves nothing about the conjecture itself.
- The references are correct.
- The build is clean, the committed PDF is current, and the metadata and acknowledgment requirements are met.
- `code/check_cycles.py` reproduces `code/check_cycles.txt` byte for byte.

## FINAL VERDICT: PASS WITH MINOR REVISIONS

| Item | Verdict |
|---|---|
| Theorem 1.1 (§3.2) | VALID |
| Theorem 1.3 (§5) | VALID |
| Theorem 1.2 (§4), second reading, and Corollary 1.4 | VALID, no problem found |
| Proposition 3.1 | VALID |
| Remark 3.2 | VALID except the clause on line 271 (R1) |
| Proposition 6.1, Remark 6.2 | VALID |
| Proposition 7.1, Remark 7.2 | VALID |
| Proposition 7.3 | VALID |
| Lemmas 2.2, 2.4, 2.5, Remark 2.3, §2.3; Remarks 3.3, 4.1, 5.2; §8 | VALID |

Required change: R1 only (line 271). The optional suggestions O1–O5 are not conditions for acceptance.

## Detailed checks

### Task 1: Theorem 1.1 (proof in §3.2, lines 274–293)

- Parameters (lines 275–278). You can choose λ > 1 with δ₁(λ+1)/(2λ) < c, because δ₁(λ+1)/(2λ) decreases to δ₁/2 < c. Then choose
  θ < 1 with η' = cθ − δ₁(λ+1)/(2λ) > 0, and ℓ > 0 with λℓ < P² and (λ+1)²ℓ < 4δ. ✔
- Points (line 281). X_{λw} = (λw, ℓ/w, ℓ, θ/λ). It differs from Y'_w only in L, and Y'_w differs from Y_w only in A. ✔
- Membership of X_w, Y_w, Y'_w in Ω°:
  - uv = λℓ < (λ+1)²ℓ/4 < δ, using (λ+1)² > 4λ for λ ≠ 1;
  - L ≤ λℓ < P√(λℓ), which is equivalent to λℓ < P²;
  - A ∈ {θ, θ/λ} ⊂ (0,1). ✔
- The segment (Z_w, Y_w] (line 283):
  - Z_w + t(Y_w − Z_w) = (tλw, (λ+1−tλ)ℓ/w, tλℓ, tθ). ✔
  - With τ = tλ, uv = τ(λ+1−τ)ℓ ≤ (λ+1)²ℓ/4 < δ. ✔
  - The condition tλℓ < P√(τ(λ+1−τ)ℓ) is equivalent, after squaring and dividing by τℓ, to tλℓ < P²(λ+1−tλ). This holds because
    λ+1−tλ ≥ 1 and tλℓ ≤ λℓ < P². ✔
  - At t = 1/λ the point is X_w. ✔
- The moves (line 289):
  - (2.7) with u(Z_w) = 0 gives g(X_w) ≥ g(Y_w).
  - Y_w is in the gain region because L = λℓ = (λw)(ℓ/w). The gain is cλℓ(θ − θ/λ) = cθ(λ−1)ℓ.
  - The L-move at uv = λℓ costs δ₁(λ²ℓ² − ℓ²)/(2λℓ) = δ₁(λ²−1)ℓ/(2λ).
  - The total increment is (λ−1)ℓη'. ✔
- The end point is X_{λw} = R_λX_w. Iterating over w = λ^j gives g(X₁) ≥ n(λ−1)ℓη', which contradicts g ≤ 1. ✔
- Only (a), (c₁), (d) and (e) are used, never (b). This matches "with the possible exception of (B)'_A ≥ 0".
- The C² statement follows from Lemma 2.2(i), and the reading on Ω̂ from Lemma 2.2(ii). Both lemmas checked (below). ✔
- This is the cycle I had constructed myself before reading §3.2, with s = λℓ: my X = (u, v, s/λ, θ/λ) with uv = s.
- Exact re-check in `my_checks.py`: seven parameter sets, including δ₁/c = 1.99 and 1.999 (λ = 512 and 4096), each with three values
  of w. The memberships, the segment (as a polynomial-positivity check), X_w = Z_w + (Y_w − Z_w)/λ and the gain region all pass.
  The increment equals s(1 − 1/λ)(cθ − δ₁(1 + 1/λ)/2) exactly and is positive. ✔

### Task 1: Theorem 1.3 (proof in §5, lines 360–462)

- q = (2−λ)(2−1/λ) = 5 − 2(λ+1/λ) ∈ (0,1] for λ ∈ (½, 2). The parameters a_E, α ∈ [½,1], a ∈ [¼,½) and κ = 2^{d+1}(2−λ) are as
  stated. ✔
- (5.1):
  - u_E = 2^d(2−λ) = κ/2;
  - s_E = 4^d qσ;
  - L_E = 2^d(K−2a)σ = (2^d(K−1)+α)σ, using 2^{d+1}a = 2^d − α;
  - A_E = 2^d(1−2a)θ = αθ. ✔
- (5.2):
  - ½(R_λX + Y₀) = (1, σ, (K−a)σ, (1−a)θ) = X̄;
  - Y_i = ½Y_{i+1};
  - ½(R_κX + E_R) = (κ/2, v_E, Kσ/2, θ/2) = Ē, which uses u_E = κ/2. ✔
- Lemma 5.1:
  - (i): uv = σ < s_E < δ. For X, X', X̄ the condition L < P√(uv) is K²σ < P²q ≤ P². For Y_i it is (K−2a)²σ < P²q, and
    A ≤ αθ < 1.
  - (ii): Lemma 2.4 with the products σ, qσ, σ gives uv ≤ 2σ < δ on the segment. L < P√(uv) holds on it by concavity of
    P√(uv) − L.
  - (iii): uv = t(1−t)(4s_E − σ) + t²σ ∈ [t²σ, s_E + σ]. Since σ < s_E and 2s_E < δ, this is below δ. Also
    (tKσ)² < P²t²σ ≤ P²·uv. ✔
- (5.3): L_E − Kσ/2 = ((2^d − ½)(K−1) + a_E)σ = a_E(4^d q − 1)σ + a_Eσ = a_E s_E. ✔
- The six steps:
  - (1) The gain at X is cKσ·aθ.
  - (2) The loss is δ₁σ(K² − (K−a)²)/2 = δ₁aσ(K − a/2).
  - (3) (2.8) with u(R_λX) = λ and u(Y₀) = 2−λ.
  - (4) Splits towards 0.
  - (5) (b) applies because αθ ≥ θ/2. The loss is δ₁(L_E − Kσ/2)(L_E + Kσ/2)/(2s_E) = σγ₂, and L' = Kσ/2 ≤ L_E.
  - (6) (2.7) with t = ½.
  - Combined, they give (5.4) with the stated Γ. ✔
- The recursion: λ/2 + (2−λ)/2 = 1, so Γ > 0 gives β ≥ rσΓ for all r, which is impossible. Hence (5.5). ✔
- The limit (§5.2) for fixed t > 2(K−1):
  - λ_d exists and is unique, since (2−λ)(2−1/λ) decreases from 1 to 0 on [1,2];
  - a_E → (K−1)/t < ½;
  - (2−λ_d)/q_d = 1/(2 − 1/λ_d) → 2/3;
  - the middle term tends to (K−1)²/6 and the last term tends to 0;
  - D → ½(K − ¼) + (K−1)²/6 = (K+½)²/6, so ρ → (K/2)/D = 3K/(K+½)². ✔
- Remark 5.2: for K = 1, ρ = 1/(1 − a/2) → 4/3. ✔ The condition (b) is used only in step (5). ✔
- Exact re-check in `my_checks.py`: K ∈ {1, 3/2, 2, 3, 933/500, 10} and d ∈ {3, 6, 10, 14}, with rational λ_d. It checks
  (5.1)–(5.3), Lemma 5.1, the six moves and the bookkeeping for Γ, and prints ρ(d, λ_d) next to 3K/(K+½)². Results under
  "Machine checks" below.

### Second reading: Theorem 1.2 (§4, lines 299–358) and Corollary 1.4 — no problem found

- Parameters: τ = 1 − δ₁K/(4c) ∈ (0,1], ε = τ/2, θ = 1 − τ/4, λ = 1/θ, Λ = λ^n ≥ 4/τ; s₀ and L₀ = KΛs₀ as stated.
- The identities (4.1):
  - (1−ε)y₋ + ε(x₀,θ) = y: the v-coordinate is (Λ² − ε² + ε²)v₀/Λ = Λv₀.
  - λ^{-1}(x_{k+1},θ) = (x_k, θ/λ).
  - R_{Λ/ε}y = (Λ²u₀/ε, εv₀, εL₀, εθ) = y*.
  - y* and (x_n, εθ) differ only in L (εL₀ against ΛL₀). ✔
- Membership:
  - (i) uv = λ^{2k}s₀ ≤ Λ²s₀ < δ. The gain region condition λ^kKΛs₀ ≥ Kλ^{2k}s₀ uses λ^k ≤ Λ. L < P√(uv) is K²Λ²s₀ < P².
  - (ii) εL₀ < KΛs₀ < PΛ√s₀.
  - (iii) q(t) = t(1−t)(Λ²−ε²)s₀/(ε(1−ε)) + t²s₀ ≤ δ/4 + δ/4, and (tL₀)² < t²P²s₀ ≤ P²q(t).
  - (iv) Multiplication by t ∈ (0,1] maps Ω° into itself. ✔
- The moves:
  - The gain at x_k is cλ^kL₀θ(1 − 1/λ), and Σ_{k<n} λ^k(1 − 1/λ) = (Λ−1)/λ. The final A-move gains cΛL₀θ(1−ε).
  - The single L-move at uv = Λ²s₀ costs δ₁(Λ²−ε²)L₀²/(2Λ²s₀) = ΛL₀(δ₁K/2)(1 − ε²/Λ²), using L₀/(Λ²s₀) = K/Λ.
  - So η is as displayed. ✔
- The bound: (1 − 1/Λ)/λ ≥ θ(1 − τ/4) = θ², θ³ ≥ 1 − 3τ/4 and θ(1 − τ/2) = 1 − 3τ/4 + τ²/8. These give
  η/(cΛL₀) ≥ θ³ + θ(1 − τ/2) − 2(1−τ) ≥ τ/2. ✔
- Iteration: y with u₀ replaced by u₀Λ/ε is (Λ²u₀/ε, εv₀, εL₀, εθ) = y*, while s₀, L₀ and η do not depend on u₀. ✔
- Remark 4.1: as τ → 0, the gain divided by ΛL₀ tends to 2c and the loss to δ₁K/2. The ratio L/(uv) is KΛ at x₀ and K at x_n. ✔
- Corollary 1.4: c ≤ 4c/K for K ≤ 4. ✔
- The claims around line 110:
  - 3K/(K+½)² < 4/K, which is equivalent to 3K² < 4(K+½)²;
  - 3K/(K+½)² ≥ 1 if and only if K² − 2K + ¼ ≤ 0, that is K ∈ [1 − √3/2, 1 + √3/2];
  - for K ≤ 1, (27)_K implies (27)_1. ✔
- Exact re-check in `my_checks.py`: nine parameter sets (K from 1/10 to 100, τ down to 0.01, n up to about 2400), each with two
  values of u₀. All identities, (i)–(iv), the η formula and η ≥ cτΛL₀/2 pass. For example, τ = 0.025 gives η/(cΛL₀) = 0.01271 and
  τ = 0.05 gives 0.02588.
- A heuristic cross-check of the constant: for cycles in which every split has one endpoint at u = 0 (as here and in Theorem 1.1),
  a potential-function count suggests that 4c/K is the natural limit, consistent with Remark 4.1.

### Supporting material (§2)

- Definition 2.1 and the reading of (27). Lemma 2.2:
  - (i): the A-segments and L-segments at fixed (u, v) lie in Ω°, and in the gain region where needed; uv·B'_L ≥ −δ₁uL is
    equivalent to B'_L ≥ −δ₁L/v.
  - (ii) ✔.
  - (iii): concavity on each [t₀, 1] together with φ ≥ 0 gives φ(t) ≥ tφ(1). ✔
- Remark 2.3: the two points have uv = δ; their midpoint is (5√δ/4, 5√δ/4) with uv = 25δ/16. √(uv) is concave on the quadrant. ✔
- Lemma 2.4: if h₁h₂ ≥ 0, the product is a convex quadratic in τ. If h₁h₂ < 0, r₁ ≤ m₁ and r₂ ≤ m₂ + |h₂| ≤ 2m₂, because
  m₂ − |h₂| = min{p₂, q₂} ≥ 0. ✔
- §2.3: μ^{-1}B∘R_μ satisfies (a), (b), (c_K), (d) and (e) with the same constants. ✔ The move inequalities (2.6), (2.7) and (2.8) ✔
- §2.1:
  - The dynamics (2.2) follow from the definitions of L_J and A_J;
  - N_J = ½(N_{J+} + N_{J−});
  - (2.3) gives the testing condition, because ∫_J(Σ_{I⊆J} a_I u_I χ_I)² v ≤ 2Σ_{I⊆J} a_I u_I L_I|I|. ✔
- Lemma 2.5:
  - m = (u_J, v_J, L_J − a u_J v_J, A_J − a) and p lie in Ω̂;
  - Lemma 2.4 gives uv ≤ δ on [x_{J−}, x_{J+}];
  - the loss is δ₁a u_J(L_J − a u_J v_J/2);
  - (c_K) is used only if L_J ≥ K u_J v_J, and (b) only for the "all cases" bound;
  - the telescoping after (2.4) ✔.

### Task 3: attribution, openness, novelty, the conjecture

- Attribution of the question:
  - The question is NRV's: §9 "Why function ε was so needed?", NRV TeX lines 1048–1080, pp. 14–15 of the fourth arXiv version.
  - The quotation on lines 66–83, including (27) and "Remark 5", agrees with the NRV TeX up to macro names.
  - The description of NRV Theorem 9.1 and of hypothesis (31) on line 85 is accurate.
  - The abstract's "they prove its nonexistence under an additional concavity hypothesis" is accurate.
- The NRV method (lines 60–64):
  - The description is accurate: reduction via Lerner's theorem and testing (NRV §5); B₁ from NRTV, where the bump condition enters
    (NRV Lemma 2.1); B₂ uses (9).
  - The Ψ construction on line 471 is NRV Lemma 2.1 and the parametrisation in NRV §2.
  - The formula for B₂ and its threshold L ≥ φ(uv) on line 548 match NRV §7 (TeX lines 936–946).
- The conjecture (lines 49–58):
  - The formulation matches NRV §1 (TeX lines 337–351). The two-sided theorem is credited to Lerner and NRTV, and the partial
    results to CRV, Lacey and NRV Theorem 3.1.
  - "Open in the refereed literature" is supported by the verified Lerner (2022) quotation, "This conjecture is still open." It is
    in the subsection "On the separated bump conjecture" of Lerner's arXiv source.
  - The 2026 preprint is cited neutrally: "unrefereed preprint … we have not checked it, and nothing in this paper depends on it".
    Its arXiv metadata (title, author) was checked.
- What is said about the conjecture: the abstract ("they say nothing about the conjecture itself"), line 113, Remark 3.2(1)
  ("consistent with the conjecture") and §8, line 575 are consistent. The paper never claims progress on the conjecture or evidence
  against it. ✔
- Novelty, line 119: "We are not aware of any work after NRV that discusses the function (27), and the results are new as far as we
  can tell." This is appropriately hedged and consistent with the literature check in `targets/bellman-bump/AUDIT.md`. ✔
- §8:
  - Question 8.1: the open range K > 4, 4c/K ≤ δ₁ < c is correct, since Theorem 1.3 adds nothing for K > 4.
  - Line 581: the "for any K > 0" there is consistent with Remark 6.2.
  - Question 8.2 has the lower bound 4c/K.
  - The remark after Question 8.3 is accurate: the cycles use points with L < Kuv, such as X_w, and the condition (d).

### Task 4: references (lines 598–630)

- All ten entries are cited in the text, on lines 49 and 58.
- The eight DOIs resolve in Crossref to the stated authors, titles, journals, volumes, issues and pages. Crossref lists online-first
  dates of 2021 for Lerner and 2017 for Rahm–Spencer; the print years given, 2022 and 2018, are correct.
- The seven arXiv identifiers match their entries (arXiv API). The current NRV version is v4, as stated.
- The NRV entry is a "preprint (2013)" and pins the arXiv version. The Zhou entry is an "unrefereed preprint (2026)".
- The text describes no unrefereed preprint as established.
- No company names appear anywhere except the required acknowledgment line.

### Task 5: build, metadata, acknowledgment, code

- Three pdflatex runs in `/tmp/audit2/build/` give a clean log: no warnings, no undefined references, no overfull boxes.
- The committed `main.pdf` is bit-identical to a rebuild with SOURCE_DATE_EPOCH set to its CreationDate (and FORCE_SOURCE_DATE=1).
  So the committed PDF is current. It has 13 pages.
- `pdfinfo`: Title as in the paper, Author exactly "Curated by Paata Ivanisvili", Creator empty, Producer empty. ✔
- The required acknowledgment line is line 596 of `main.tex`, the last line before `\begin{thebibliography}`. A case-insensitive scan
  of `main.tex`, the text of `main.pdf`, `STATUS.md` and `code/` finds no other company or agent mention. ✔
- `code/check_cycles.py` re-run: exit code 0, about 70 s, and the output is byte-identical to `code/check_cycles.txt`
  (66361 exact checks). ✔

### Machine checks (`/tmp/audit2/my_checks.py`, independent of `code/`)

- (7.1): verified symbolically for a general cubic F(s, L, A) with symbolic coefficients, together with B'_A = uF_A and B'_L = uF_L.
- Proposition 3.1: verified exactly for N ∈ {1, 2, 3, 4, 6, 8} on all dyadic intervals down to length 2^{−N}: A_J ≤ 1, u_Jv_J ≤ s,
  the points x_{I_k} and the sum (N/2 + 1)s.
- B₁ of Proposition 6.1: tested with a valid Ψ, namely Ψ(s) = k((1+σ) − log s)^{1+σ} with σ = ½, which is decreasing, has sΨ
  increasing and ∫₀¹ ds/(sΨ) = 1. The gain (6.2) and concavity were checked on 20000 random samples each; the worst margins are
  +2.4·10⁻⁸ and +1.3·10⁻¹¹, both nonnegative.
- NRV's T = 100√(uv) − uv/(A+1): the Hessian is negative semidefinite on {uv ≤ 2, 0 ≤ A ≤ 1} in 20000 samples (largest normalized
  eigenvalue ≤ 2.2·10⁻¹⁶). See also the analytic proof under 2(b).
- Theorems 1.1, 1.2 and 1.3: as described above. Results:
  - Theorem 1.1: all seven parameter sets pass.
  - Theorem 1.2: all nine parameter sets pass. In the hardest case, τ = 0.01 (K = 4, δ₁/c = 0.99, n = 2394), η/(cΛL₀) = 0.005034,
    which is at least τ/2.
  - Theorem 1.3: ρ(d, λ_d) increases with d towards 3K/(K+½)² for every K tested:

    | K | ρ at d = 3, 6, 10, 14 | limit 3K/(K+½)² |
    |---|---|---|
    | 1 | 1.3061, 1.3299, 1.33312, 1.33332 | 4/3 |
    | 3/2 | 1.0684, 1.1181, 1.12457, 1.12497 | 1.125 |
    | 2 | 0.8904, 0.9517, 0.95948, 0.95997 | 0.96 |
    | 3 | 0.6495, 0.7251, 0.73410, 0.73466 | 0.734694 |
    | 933/500 | 0.9332, 0.9920, 0.99951, 0.999977 | 1.0000079 |
    | 10 | not admissible, 0.2607, 0.27146, 0.27207 | 0.272109 |

    K = 933/500 lies just below 1 + √3/2, where the limit is just above 1.
  - Total: 46615 exact checks passed, exit code 0, 431 s. The output is in `/tmp/audit2/my_checks.out`.

## Derivations for 2(a)–(c) (blind) and comparison with the paper

### 2(a) Proposition 3.1 / Remark 3.2 (dyadic example)
Data: I_k = [0, 2^{-k}] (0 ≤ k ≤ N), J_k = [2^{-k-1}, 2^{-k}] (0 ≤ k < N), so I_k = I_{k+1} ∪ J_k (left/right halves);
u = 2^N, v = s2^{-N} on I_N; u = 0, v = (3/2)s2^{-k} on J_k; a_{I_k} = 1/2 (k < N), a_{I_N} = 1, a_J = 0 otherwise.

- Every dyadic J ⊆ [0,1] is some I_k, or lies in some J_k, or lies strictly inside I_N.
- u_{I_k} = 2^k · 2^N · 2^{-N} = 2^k.
- v_{I_k} = 2^k s[4^{-N} + (3/4)Σ_{j=k}^{N-1} 4^{-j}] = 2^k s[4^{-N} + 4^{-k} − 4^{-N}] = s2^{-k}. Hence u_{I_k}v_{I_k} = s.
- A_{I_k} = 2^k[(1/2)Σ_{j=k}^{N-1}2^{-j} + 2^{-N}] = 2^k[2^{-k} − 2^{-N} + 2^{-N}] = 1, and A_J = 0 for the other J. So A_J ≤ 1.
- L_{I_k} = 2^k[(1/2)Σ_{j=k}^{N-1} s2^{-j} + s2^{-N}] = s. So x_{I_k} = (2^k, s2^{-k}, s, 1), which lies on L = uv. ✔
- u_Jv_J = 0 for J ⊆ J_k (u = 0 there), and u_Jv_J = s for J ⊆ I_N and for J = I_k. So u_Jv_J ≤ s (joint A₂ with constant s). ✔
- Σ a_J u_J L_J |J| = Σ_{k<N} (1/2)·2^k·s·2^{-k} + 2^N·s·2^{-N} = (N/2 + 1)s, while u(I_0) = 2^N·2^{-N} = 1. ✔ This is unbounded in N.
- Bump constant: ‖u‖_{L^Φ_{I_0}} = inf{λ: 2^{-N}Φ(2^N/λ) ≤ 1} = 2^N/Φ^{-1}(2^N). So ‖u‖_{L^Φ_{I_0}} v_{I_0} = s·2^N/Φ^{-1}(2^N) → ∞,
  because Φ convex with Φ(0) = 0 and ∫^∞dt/Φ < ∞ force Φ(t)/t → ∞. ✔ The bump constant is unbounded, so the example is consistent
  with the conjecture.
- Emptiness of \ocW₁(δ,P,c,δ₁) for δ₁ < c. Take s ≤ min{δ/2, P²}.
  - All Bellman points lie in Ω̂: x_J = (0, v_J, 0, 0) for J ⊆ J_k; (2^N, s2^{-N}, 0, 0) inside I_N; L = s ≤ P√s at x_{I_k}. Also
    uv ≤ δ/2 and v > 0.
  - Every J has a_J = 0 or L_J = u_Jv_J. So Lemma 2.5 with K = 1 gives Δ(J) := B(x_J) − ½(B(x_{J+}) + B(x_{J−})) ≥
    (c − δ₁)a_Ju_JL_J for every J, without (b).
  - Summing |J|Δ(J) over |J| > 2^{-N-1} telescopes: (c − δ₁)(N/2 + 1)s ≤ B(x_{I_0}) − Σ_{|J| = 2^{-N-1}}|J|B(x_J) ≤ u_{I_0} = 1.
    This is false for N large. ✔
  - The argument needs B on Ω̂, since the points x_J with u = 0, L = A = 0 are boundary points. So it applies to \ocW₁, not 𝒲₁, and
    it is weaker than Theorem 1.1 combined with Lemma 2.2(ii).
- Point to check in the paper: u vanishes on the J_k, so u is not a "weight" in the sense of line 49 ("positive almost everywhere").

Blind verdict 2(a): the statement is correct as stated (all values verified by hand).

**Comparison and verdict 2(a).**
- The paper's proof (lines 257–265) is the same computation: the same classification of dyadic J, ∫_{I_k}v = s4^{-k}, and the same
  A, L and sum.
- Remark 3.2(1):
  - The bump-constant argument is mine. The paper states the hypothesis Φ(t)/t → ∞, which follows from (1.1).
  - The paper notices that u vanishes and proposes u + η. The quantities it lists do change continuously. But with u + η the
    charged points are no longer on the surface: L_{I_k} − u_{I_k}v_{I_k} = (ηs/3)(2^{k−2N} − 2^{−k}) < 0 for k < N. So "on the
    surface L = uv" (lines 113 and 269) holds only for the degenerate u (optional O1).
- Remark 3.2(2) is my argument, with the same s = min{δ/2, P²}. It is carried out in \ocW₁ (no (b)) and uses only the a_J = 0 and
  gain-region cases of Lemma 2.5, which do not involve (b). So the clause "the condition (b) is not used" on line 271, listed as an
  improvement of Theorem 1.1 over the example, is incorrect (R1).
- **Proposition 3.1: VALID. Remark 3.2: VALID except the clause on line 271.**

### 2(b) Proposition 6.1 / Remark 6.2 (threshold K in NRV Theorems 6.1–6.2)
Checked against the NRV TeX (`data/src/P087/main.tex`):
- Theorem 6.1 (`mainineq`, lines 701–738; proof lines 841–934);
- Theorem 6.2 (`thenglav`, lines 741–773);
- Lemma 6.4 (lines 788–831, the function T = 100√(uv) − uv/(A+1));
- §7 (B₂, lines 936–1037);
- §8 (B₁, lines 1039–1044: B₁ = CN − N∫_0^{N/A} ds/(sΨ₀(s))). For N/A > 1 this integral is not even defined, since Ψ₀ lives on
  (0,1], and it tends to −∞ as A → 0. This is the reason for NRTV's variable N/(A+1).

My derivation. Let G(x) = ∫_0^x ds/(sΨ(s)) on (0,1] (G(1) = 1), ψ(x) = x(1 − G(x)), and
B₁(N, A) := (A+1) ψ(N/(A+1)) = N(1 − G(N/(A+1))), (N, A) ∈ [0,1]², B₁(0, A) = 0.
- 0 ≤ B₁ ≤ N, since N/(A+1) ∈ [0,1] and 0 ≤ G ≤ 1.
- ψ is concave. Indeed (xG(x))' = G(x) + 1/Ψ(x) a.e., a sum of increasing functions (Ψ is decreasing), and xG(x) is absolutely
  continuous with limit 0 at 0; so xG is convex. Hence the perspective (N, M) ↦ Mψ(N/M) is concave on [0,1] × [1,2], and B₁ is
  concave on [0,1]².
- Gain in A:
  - ∂_M[Mψ(N/M)] = ψ(x) − xψ'(x) = x/Ψ(x) with x = N/M ∈ [N/2, N].
  - x/Ψ(x) = x²/(xΨ(x)) ≥ (N/2)²/(NΨ(N)) = N/(4Ψ(N)), because sΨ(s) is increasing.
  - So B₁(N, A) − B₁(N, A − a) ≥ aN/(4Ψ(N)). A derivative-free version: Mψ(N/M) is concave in M, so the increment is at least a
    times the left derivative at M = A + 1, which gives the same bound.
- 𝒢(J) := ∫_0^∞ B₁(N_J(t), A_J)dt ∈ [0, u_J]. Since N_J = ½(N_{J+} + N_{J−}) and A_J = ½(A_{J+} + A_{J−}) + a_J:
  𝒢(J) − ½(𝒢(J+) + 𝒢(J−)) ≥ (a_J/4)∫ N_J/Ψ(N_J) dt ≥ (a_J/4) u_J²/∫N_JΨ(N_J)dt ≥ a_J u_J² v_J/(4C_Φβ). This uses
  Cauchy–Schwarz, ∫N_J = u_J, (6.1) and ‖u‖_{L^Φ_J}v_J ≤ β.
- 𝒞(J) := B(x_J) + λ𝒢(J) with λ = 4cKC_Φβ.
  - If L_J ≥ Ku_Jv_J, Lemma 2.5 gives ≥ (c − δ₁)a_Ju_JL_J, and the 𝒢 part is ≥ 0.
  - If L_J < Ku_Jv_J, Lemma 2.5 with (b) gives ≥ −δ₁a_Ju_JL_J, and λa_Ju_J(u_Jv_J)/(4C_Φβ) ≥ c a_Ju_JL_J. The total is
    ≥ (c − δ₁)a_Ju_JL_J.
  - With 0 ≤ 𝒞 ≤ (1 + λ)u_J, telescoping gives Σ a_Ju_JL_J|J| ≤ (1 + 4cKC_Φβ)/(c − δ₁)·u(I_0). I get 4 where the paper states 8;
    8 is weaker, so it is harmless.
- Normalizations:
  - Joint A₂ gives u_Jv_J ≤ δ/2 after v ↦ tv (L ↦ tL, β ↦ tβ).
  - NRV Lemma 6.4 gives L_J ≤ P√(u_Jv_J) with an absolute P.
  - Lerner's Carleson constant 2 is handled by rescaling the a_J.
  - The map B̃(u,v,L,A) = B(u, v/t, L/t, A) sends \ocWb_K(δ,P,c,δ₁) to \ocWb_K(tδ, P√t, c/t, δ₁/t). For (c_K), L/t ≥ Kuv/t is
    equivalent to L ≥ Kuv; for (d), δ₁ ↦ δ₁/t. So δ₁/c and K are preserved.
- K > 0 is arbitrary. For K < 1 the class is smaller than for K = 1 (the gain is required on a larger set), so the useful range is
  K ≥ 1.

Blind verdict 2(b): the statement is correct (with constant 4 in place of 8 by my estimate).

**Comparison and verdict 2(b).**
- The paper's B₁ = M(2N − T(A+1, N)) with T(A,N) = NG(N/A) equals MN + M·(my B₁). The two differ by the linear term MN, which
  changes neither concavity nor the A-gain. The paper's bounds MN ≤ B₁ ≤ 2MN give the factor 1 + 2M where mine gives 1 + M. So
  the stated constant (1 + 8cKC_Φβ)/(c − δ₁) is correct; mine is 4 because of the normalization.
- Concavity is proved by the same perspective argument (h' = G + 1/Ψ a.e., h convex, T convex).
- The gain (6.2) is the same bound (M/4)aN/Ψ(N), obtained by integrating 1/(sΨ) over an interval of length ≥ Na/4 inside (0, N].
- Cauchy–Schwarz, M = 4cKC_Φβ and the case split at L_J = Ku_Jv_J are the same as mine.
- Against NRV: in NRV's proof of Theorem 6.1 (TeX lines 841–934), B₂ gives the gain where L ≥ φ(uv), and B₁, via Ψ₀ and ε, gives
  it where L < φ(uv). Replacing B₂ by B with (27)_K and Ψ₀ by Ψ gives exactly the paper's proof, in which K enters only through M.
- Remark 6.2(1) is my observation about NRV §8.
- Remark 6.2(2):
  - It uses my three normalizations. Jensen's bound u_J ≤ Φ^{-1}(1)‖u‖_{L^Φ_J} is correct.
  - NRV's proof of Lemma 6.4 is only a sketch, so I proved it. Write s = uv, w = A+1, α = v·du, β = u·dv, c = dA, m = α − β,
    p = α + β. Then d²T = −m²(25s^{−3/2} − 1/(2sw)) − (p − 2sc/w)²/(2sw) ≤ 0 for s ≤ 2500.
  - With Lemma 2.4 (uv ≤ 2 on the dyadic segments), the A-gain a·uv/((A+1)(A+1−a)) ≥ a·uv/4 and 0 ≤ T ≤ 100√(uv), telescoping
    gives L_I ≤ 400√(u_Iv_I). So the cited step holds with P₀ = 400.
  - The last sentence of Remark 6.2 follows from Corollary 1.4 and Lemma 2.2(ii).
- **Proposition 6.1: VALID. Remark 6.2: VALID.**

### 2(c) Proposition 7.1 (scaling reduction; Hessian criterion) and Proposition 7.3 (no Cu − h(L,A)/v)
7.1(i).
- The classes are closed under infima of rescaled families. If B ∈ 𝒲_K, put B*(x) := inf_{μ>0} μ^{-1}B(R_μx); each
  μ^{-1}B∘R_μ is in 𝒲_K (Section 2.3).
- (a): the values stay in [0, u].
- (c_K), (b), (d): μ^{-1}B(R_μx) ≥ μ^{-1}B(R_μx') + (gain) ≥ B*(x') + (gain); then take the infimum over μ.
- (e): an infimum of functions concave on a segment is concave on it.
- Invariance: B*(R_νx) = νB*(x). Hence for u > 0, B*(u,v,L,A) = uB*(1, uv, L, A) = uF(uv, L, A).
- The same holds for 𝒲^b_K, \ocW_K and \ocWb_K; at u = 0 we have L = 0, and B = 0 by (a). ✔

7.1(ii).
- With s = uv and B = uF(s, L, A), the first derivatives are B_u = F + sF_s, B_v = u²F_s, B_L = uF_L, B_A = uF_A.
- The second derivatives are B_uu = 2vF_s + uv²F_ss, B_uv = 2uF_s + u²vF_ss, B_vv = u³F_ss, B_uL = F_L + sF_sL,
  B_uA = F_A + sF_sA, B_vL = u²F_sL, B_vA = u²F_sA, and B_{LL,LA,AA} = uF_{..}.
- For a direction (a, b, l, m), put σ = va + ub and w = (σ, l, m). Since u > 0, (a,b,l,m) ↦ (a,w) is a linear bijection. Then
  d²B[(a,b,l,m)] = u wᵀ(d²F)w + 2a ξ·w − 2vF_s a², with ξ = (2F_s, F_L, F_A). (The F_s terms 2va² + 4uab equal 4aσ − 2va²;
  together with 2a(F_Ll + F_Am) this gives 2aξ·w − 2vF_sa².)
- w = 0 forces F_s ≥ 0.
- If F_s > 0, maximizing over a gives d²B ≤ 0 ⇔ u d²F + ξξᵀ/(2vF_s) ⪯ 0 ⇔ −d²F − (2sF_s)^{-1}ξξᵀ ⪰ 0.
- If F_s = 0, the form is linear in a, so ξ·w = 0 for all w, that is F_L = F_A = 0, and d²F ⪯ 0. ✔ The criterion is exactly as
  stated.
- The first-order conditions are 0 ≤ F ≤ 1, F_A ≥ 0, F_A ≥ cL on L ≥ Ks, and F_L ≥ −δ₁L/s. ✔
- Example: F = A (B = uA, bilinear, not concave) has F_s = 0 and d²F = 0 but F_A ≠ 0. So the conditions F_L = F_A = 0 in case (2)
  cannot be dropped.

7.3. Let X = Ω̂ ∩ {v > 0}, and suppose B = Cu − h(L,A)/v satisfies (a), (c_K) and (e) on X.
- (a) at u = 0 (then L = 0): −h(0,A)/v ∈ [0,0], so h(0, A) = 0.
- (e) along v, with u > 0 fixed and 0 < L < P√δ (the admissible v form a nondegenerate interval): −h/v is concave in v, so
  h(L,A) ≥ 0.
- (c_K) at a point with uv = L/K (possible for 0 < L ≤ min{Kδ, P²/K}): h(L,A') − h(L,A) ≥ (c/K)L²(A − A') for A' ≤ A.
- (e) on the segment from y = (u, v_a, L, 1) to (u, v_b, 0, 0), with v_b ↓ 0 (inside X for fixed u): at parameter t,
  B(u, tv_a + (1−t)v_b, tL, t) ≥ tB(y) + (1−t)Cu. In the limit v_b → 0 this gives h(tL, t) ≤ t²h(L, 1).
- Put η(L, A) = h(L,A)/L². Then η(L,1) ≥ η(tL, t) ≥ η(tL, 1) + (c/K)(1 − t). Iterating, η(L,1) ≥ η(t^jL, 1) + j(c/K)(1−t) ≥
  j(c/K)(1−t) for all j, which is impossible for the real number η(L, 1). ✔ This holds for every K > 0 and C ∈ ℝ; the upper bound
  in (a) is not even needed.

Blind verdict 2(c): both statements are correct as stated.

**Comparison and verdict 2(c).**
- 7.1(i): the paper's B* = inf_λ λB(R_{1/λ}x) is my infimum with λ = 1/μ. The argument is the same: conditions of the form
  B(x) − B(x') ≥ r(x,x') pass to infima, infima of concave functions are concave, and B* is homogeneous.
- 7.1(ii): the paper's (7.1), with α = du/u and ŵ = (u dv + v du, dL, dA), is my formula after substituting a = αu. Indeed
  2aξ·w = 2uαξ·ŵ and 2vF_s a² = 2usα²F_s. The two cases are the same as mine, including the conclusion F_L = F_A = 0 when F_s = 0.
- Remark 7.2 is my F = A example.
- 7.3: the paper's steps (1), (3), (4), (5) and (6) are my five steps. Its L_* = min{P²/K, Kδ, P√δ} is exactly the range in which
  they apply; I rechecked the segment in step (4): τ²L² ≤ τP²δ ≤ P²uv(τ).
- Step (2) of 7.3 (h ≤ CL²/P²) is used only for the final contradiction; the finiteness of h(L,1) already suffices (optional O3).
- **Proposition 7.1: VALID. Remark 7.2: VALID. Proposition 7.3: VALID.**

## Required changes

**R1 (line 271, Remark 3.2(2)).**
- Problem: the last sentence lists "the condition (b) is not used" as one of three ways in which Theorem 1.1 improves on the
  example. The example's argument does not use (b) either. It is carried out for B ∈ \ocW₁, the class without (b) (Definition 2.1),
  and it uses only the cases a_J = 0 and L_J ≥ u_Jv_J of Lemma 2.5, which do not use (b).
- Fix: replace
  "Theorem~\ref{thm:A} improves this in three respects: $B$ is only required on $\Oi$, so that boundary points such as $x_{I_k}$,
  which have $A=1$, are avoided; the condition (b) is not used; and $\delta_1<c$ is replaced by $\delta_1<2c$."
  with
  "Theorem~\ref{thm:A} improves this in two respects: $B$ is only required on $\Oi$, so that boundary points such as $x_{I_k}$,
  which have $A=1$, are avoided; and $\delta_1<c$ is replaced by $\delta_1<2c$. Neither argument uses the condition (b)."
- Then rebuild the PDF. No other text depends on this clause.

## Optional suggestions

- **O1 (lines 113 and 269: positivity of u).**
  - Line 49 defines weights as positive a.e., but the u of Proposition 3.1 vanishes on I₀ \ I_N.
  - Remark 3.2(1) proposes u + η. Then L_{I_k} − u_{I_k}v_{I_k} = (ηs/3)(2^{k−2N} − 2^{−k}) < 0 for k < N, so the charged Bellman
    points lie slightly below the surface L = uv, at distance O(η), outside the gain region for K = 1. This formula was
    checked in exact arithmetic for N = 1, …, 8.
  - Suggested addition to the parenthetical on line 269: "; the Bellman points x_{I_k}, k < N, then lie at distance O(η) below the
    surface L = uv". On line 113, "weights" could be "a pair (u, v), with u vanishing on part of I₀,".
  - No stated result is affected: Proposition 3.1 and Remark 3.2(2) use the exact u, which only needs Bellman points in Ω̂.
- **O2 (line 118).** "satisfies the conditions (27)$_K$ other than the one for $(B)'_L$" is implied by Proposition 7.3 but
  understates it: the proposition also drops (b), and it is formulated on Ω̂ ∩ {v > 0}. Suggested replacement for these words:
  "satisfies the conditions (a), \cK\ and (e) on $\Oh\cap\{v>0\}$", keeping ", for any $K>0$ (Proposition~\ref{prop:ansatz})".
- **O3 (Proposition 7.3, steps (2) and (6)).** The bound h(L,1) ≥ jcL²/K for every j already contradicts the finiteness of h(L,1),
  so step (2) can be dropped. Alternatively, end with "which is impossible (and contradicts (2))".
- **O4 (Remark 6.2(2)).** NRV Lemma 6.4 is only sketched in NRV. A one-line justification would make the remark self-contained:
  T = 100√(uv) − uv/(A+1) is concave on {uv ≤ 2500}, by the formula for d²T given under 2(b); combined with Lemma 2.4 this gives
  P₀ = 400.
- **O5 (Proposition 6.1, cosmetic).** With B₁ := MN(1 − G(N/(A+1))) ∈ [0, MN] instead of M(2N − T), the constant becomes
  (1 + 4cKC_Φβ)/(c − δ₁). The stated 8 is correct, so this change is optional.

## Re-review (round 1)

**Verdict: PASS.** Exactly the four requested edits were made, each verbatim and correct. The build is clean, the committed PDF
is current, and the metadata is unchanged. No new issues.

Versions compared:

| | commit | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|---|
| audited | `b36a24b` | `f25ab31f1c6de023a23019a10a1a9344`, 632 | `f44b7dcb2530b1770b81d07538325e35`, 13 pp. |
| revised | `897c78a` (= working copy) | `44bb4d99dbfbfed8c1022edb41cc20a2`, 632 | `0acd347e63447ee3c46cab827e9f5d75`, 13 pp. |

### The diff

`git diff b36a24b 897c78a -- paper/bellman-bump/main.tex` changes exactly four lines (4 insertions, 4 deletions): 57, 113, 271
and 587. Each edit replaces text inside an existing line, so the line numbers in both audits stay valid. I read audit 1's
required changes R1–R3 (`AUDIT_paper_1.md`, lines 338–354) and compared each edit with the text specified there or in my R1:

- **Line 57 (audit 1 R3): verbatim and correct.** "the preprint [NRV] proves it" became "the unrefereed preprint [NRV] gives a
  proof".
  - NRV has no journal version: a Crossref title search finds none, and the bibliography already lists it as "preprint (2013)".
  - The neutral wording agrees with the next sentence, "open in the refereed literature".
- **Line 113 (audit 1 R1): verbatim and correct.** "the cases δ₁ ≥ 4c/K, which are not useful" became "the range
  δ₁ ≥ max{c, 4c/K}, which is not useful".
  - The unresolved set is δ₁ ≥ 4c/K. Theorem 1.2 excludes δ₁ < 4c/K, and Theorem 1.3 is contained in it.
  - The sentence's first clause covers K > 4 with 4c/K ≤ δ₁ < c, which is useful for NRV. The new clause is exactly the part
    that is not useful: δ₁ ≥ 4c/K when K ≤ 4, and δ₁ ≥ c when K > 4. Together the two clauses cover the whole unresolved set.
  - The old wording called the useful range 4c/K ≤ δ₁ < c "not useful" when K > 4. I agree with audit 1 that this needed fixing;
    I missed it in round 1.
  - "as do the range …, and Theorem 9.1 …" has a compound subject, so the plural verb is grammatical.
- **Line 271 (my R1): verbatim and correct.** The sentence now says "improves this in two respects", the clause about (b) is
  removed, and it ends with "Neither argument uses the condition (b)." Both Theorem 1.1 (class 𝒲₁) and the example (class \ocW₁)
  work without (b).
- **Line 587 (audit 1 R2): verbatim and correct.** The sentence now begins "For δ₁ ≥ c such functions would not be useful …" and
  adds "(for K > 4 the range 4c/K ≤ δ₁ < c is Question 8.1)".
  - When K ≤ 4, every δ₁ that Question 8.2 allows (δ₁ ≥ 4c/K ≥ c) satisfies δ₁ ≥ c.
  - When K > 4, the parenthetical points to the useful range. The reference `q:large` prints as "Question 8.1".
  - Question 8.1 asks about the classes with (b), and only those are usable in NRV's argument, since Proposition 6.1 uses (b).
    So the pointer is accurate.

### Build (in `/tmp/audit2/rr1/`)

- Three passes of `pdflatex -interaction=nonstopmode` exit with code 0.
- The final log has no warnings, no overfull or underfull boxes and no undefined references. Its only hits for those terms are
  informational `rerunfilecheck` lines. The PDF text contains no "??".
- A rebuild with SOURCE_DATE_EPOCH = 1796626923 (the committed CreationDate, 2026-12-07 07:02:03 UTC) and FORCE_SOURCE_DATE=1 is
  **bit-identical** to the committed `main.pdf` (md5 0acd347e…). So the committed PDF is current.
- `pdfinfo`: Title unchanged, Author exactly "Curated by Paata Ivanisvili", Creator empty, Producer empty, 13 pages. ✔
- The pdftotext output of the old and new PDFs differs only at the four edits. One apparent extra difference, near "route … is"
  on line 113, is only where pdftotext places the radical sign after the line reflowed.
- The required acknowledgment line is unchanged. It is still line 596, the last line before the bibliography, and still the only
  such mention.
- `STATUS.md` records the new md5s.

### Optional suggestions

My round-1 optional suggestions O1–O5 were not applied. That is acceptable: none of them is needed for correctness.
