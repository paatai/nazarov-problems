Curated by Paata Ivanisvili

# N112, transport lemmas and their programs: hostile reading

30 December 2026, finished 02:42 PT. Read: LEMMA_29_30.md; CLOSING_PLAN.md Section 2, items 1–4; VARIANCE.md Section 2; PROOF_n14_n40.md (all, in detail 5.5, 6.1–6.6, 7, 9); both checkers of `code_53_64/` (verify_cov.py 21997856…, rig.py c864fe4e…, check_cover.py eb4a506e…, local.py c41b363e…, verify2_cov.py d335e8d3…; the first and the last are newer than the md5 in Section 6 of the plan). Not opened: CHECK_VARIANCE_by_B.md. Own programs: `hostile_transport_code/`.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Lemma (1)–(4) of LEMMA_29_30.md | **VALID WITH FIXES** (three missing words in the text, T1–T3; no step is wrong) |
| The four scalar lines | **VALID**, proved a third time with an own program |
| Plan, item 2 (second transport inequality, `t2`) | **VALID** |
| Plan, item 3 (entropy start, `triv`) | **VALID** |
| Plan, item 4 (13 letters, no new inequality) | **VALID** |
| VARIANCE.md Section 2 (5.36 n and 24.48 n) | **VALID** (derived again, certificate checked with an own exact program) |
| Both checkers use exactly these inequalities, rounded to the safe side | **YES** (Section 4) |
| Checker 1 accepts only proved records | **NO**: it accepts false ball records with moment orders kB < 1 (issue P1). No existing certificate has such a value |
| Checker 2 accepts only proved records | **NO** (corrected at 03:31 PT; my first verdict was too positive): with B < 0 in `ax` **both** checkers accept every radius R, and with L_r < 0 in `lx` checker 2 accepts the local criterion (issue P6). No existing certificate has such a value |
| n = 41 and n = 57 | both repaired checkers accept everything (full runs on a fresh machine from the packed files) |

**No fatal issue for the mathematics.** P1–P3 must be repaired before the final runs. The repairs only add tests; all 10,954 existing records (n = 14–41, 57) satisfy them.

## 2. Issues with complete repairs

**P1 (to be fixed, checker 1, `local.py`).** `axes_entropy(n, H, B, Lr, kB, kL)` does not test kB, kL ≥ 1. For kB < −(n−2)/2 the loops are empty, the variance term is 0 and ((2kB−1)/(n+2kB−2))^{1/2} > 1. So "c/R > B" is accepted with B > 1, which is false even for the ball. Example (`neg_order.py`): n = 57, ball record with a = −.0045, i.e. only H_f ≤ .005. No honest choice of (kB, kL, Lr) passes 9.3. With `lx` = [1.02, .74, −400, 700] checker 1 says OK. Checker 2 stops with a program error. Repair: first line of `axes_entropy`
`if not all(type(k) is int and k >= 1 for k in (kB, kL)): return False`
and the same test for k in `axes`.

**P2 (to be fixed, checker 1, `verify_cov.py`).** For the latitudes only w ≥ 0 is tested, not 0 < ξ < 1. For ξ > 1 there is no mean M_ξ, and `P_tail` is no bound of |P_j(ξ)|. Repair: `need(all(w >= 0 and 0 < xi < 1 for *_, xi, w in lat) and …, 'sign lat/wu')`.

**P3 (to be fixed, checker 1, `verify_cov.py`).** The cap radius b₁ is not tested. For b₁ > π `capC` returns a value between 1/2 and 1, but `_cap_phi` uses C(3): b₁ = 4.7124 gives κ = 1.85·10⁻⁴ instead of 1.29·10⁻⁴ (n = 57, r = 1.02), which is not proved. Checker 2 returns a correct κ in this case. Repair: add `0 < b1 <= 3` to the test 'sign cap' (also in checker 2, for uniformity).

**P4 (to be fixed, checker 2, `verify2_cov.py`).** `sB2` uses the four lines, but `vlines2.py` is never called (checker 1 does this in `main`). Repair: a cached function `lines_proved()` that compares `LINES2[:4]` with `vlines.json`, runs `vlines2.prove` on all four lines and restores `ctx.prec` (the import of `vlines2` sets it to 100); first statement of `sB2`: `lines_proved()`. So it also works in `verify2_par.py`.

**P5 (cosmetic, checker 2).** `axes_ok` refuses negative orders only by an IndexError. Repair: `need(all(type(k) is int and k >= 1 for k in (kB, kL)), 'moment order')`.

All repairs as a patch: `hostile_transport_code/repairs.diff`. Tested on copies: 19 variants of the ball record (`neg_triv.py`), all as expected in both checkers; full runs: `full_runs_repaired_checkers.txt`.

**P6 (to be fixed, both checkers; found after the first version of this report).** The signs of the axis bounds are not tested. B enters the test by its square, but the radius is 1/(i_lB). With `ax` = [−.8047, …] the condition R ≥ 1/(i_lB) is empty, and both programs accept R = 1.2420 < 1.2428, or any other R. With `lx` = [.80, −.5, 250, 2000] checker 2 accepts a certificate that gives only H_f ≤ .005; with B = −.9565 in `lx` checker 1 does (`checkers_final/negative_tests/signs.py`). Repair: B > 0 and 0 < L_r < 1 in `axes`, `axes_entropy`, `axes_ok`.
**P7 (to be fixed).** `contraction` and `contracts` do not test the hypothesis 0 < L < 1 < H of Proposition 9.1 completely. Repair: test it.
**P8 (to be fixed, checker 1).** A ball record with the undocumented fields `mu`, `mm` would be proved only on a slab. Repair: both programs refuse these fields.
All 17,227 records of n = 14–64 satisfy the tests (`checkers_final/negative_tests/scan_all.py`). P1–P8 are built into `checkers_final/`; complete run with these versions: `FINAL_RUN_14_64.md`; corrected text of the lemma: `LEMMA_29_30_v2.md`.

**T1 (to be fixed, text of the lemma, approximation).** "So let μ be good" is right for (1), but (2) has a condition ψ(δ₀) ≤ e that may fail for the approximations μ_k (for instance if ψ(δ₀) = e and e_k < e). Insert: "Let δ*(e) be the δ ≥ 0 with ψ(δ) = e, and δ*(e) := 0 for e < ψ(0). ψ is continuous and strictly increasing, so δ* is continuous. For good μ we prove B ≥ exp(δ*(e) − e). By 6.4 B(μ_k) → B(μ) and e(μ_k) → e(μ), so this holds for every μ, and it implies (2). In (3): if δ₀ − t > 0, then ψ(δ₀ − t) ≤ ψ(δ₀) − t ≤ e, so δ*(e) ≥ max(δ₀ − t, 0) in all cases, and sB ≥ C^{−1/n}exp(δ*(e)) as before. In (4), case δ₀ < 0, use δ*(e) ≥ 0."

**T2 (to be fixed, position).** 6.2(a) is written for the special w of 6.2. Insert: "For w(x) = x we have H(x) = x − 1. The proof of 6.2(a) uses of H only that it is concave, H(x) < 0 for small x and H(x) ≥ c₁x − c₂ with c₁ > 0; so it applies and gives E τ − Id = E H(τ) = 0."

**T3 (to be fixed, the family Q).** The proof is only quoted from another file. Insert: "Here w is continuous, ≥ 0 and nondecreasing, k is real, 0 ≤ c < 1. Put J := H(τ) − k(τ − Id), W := Id + c(τ − Id) > 0. As E τ = Id, E J = E H(τ) and E W = Id. The matrices (J²W^{−1}, J; J, W) are ≥ 0, so (E J)² ≤ E J²W^{−1}. Lemma 6.1 says 2E tr H² − 2tr(E H)² ≤ E tr F(τ)τ^{−1}. Together E tr Q(τ) ≤ 0."

## 3. The lemma and items 2, 3: own derivation

**Which law.** X′ = R₁ϱ(θ)θ/s, R₁ ~ χ_n, θ ~ ν. Its density is proportional to exp(−s²|x|²_K/2), so it is even and log-concave. Cov X′ = Id by (N1), i.e. K is in covariance position. Its entropy gives e = log(sC^{1/n}). This is the law of (5.5) and of `t2`. (6.5 and 6.6 use another law, with R₁ ~ Γ(n,1).)

| Step | Checked | Result |
|---|---|---|
| Lemma 6.1 | Monge–Ampère differentiated twice, L_c in divergence form, cyclic sum ½Σ(x+y)F[x,y] ≥ ΣzF[x,y] (oppositely ordered), H[x,y]² ≤ F[x,y]/(xy), spectral gap 2 for even functions | OK; hypotheses: μ good, w ≥ 0 continuous, nondecreasing |
| Position | Brouwer argument of 6.2(a) for H(x) = x − 1; only good laws; D#μ is good again | OK (T2) |
| Regularity | for good laws T is smooth and τ is bounded above and below (Caffarelli; Cordero-Erausquin and Figalli on Rⁿ); all integrations by parts are for bounded τ, τ⁻¹ | OK |
| V ≤ n/5 | G(x) = x²/3, E tr τ² = n + V: 6V ≤ n + V | OK |
| V ≤ α_iΔ + β_i n | T3; α ≥ 0, b_j ≥ 0; E tr(τ − Id) = 0; w piecewise linear, w(0) = 0, slopes ≥ 0 | OK |
| Covariance | degree-1 part of T is (E τ)Z = Z; T odd; N of degree ≥ 3, E\|N\|² ≤ V/3; S = Id + E NNᵀ = D² | OK |
| Coupling | D⁻¹T(Z) ~ μ, E X·Z = tr S^{−1/2} | OK |
| (1) | Jensen: (16/15)^{−1/2} = √15/4 = .96825 > .96667 | OK |
| (2) | e = δ + (log det S)/(2n) ≤ ψ(δ); B ≥ (det S)^{−1/(2n)} = e^{δ−e} | OK for good μ, T1 in general |
| (3), (4) | ψ(x) − x nondecreasing; uniform for all s ≥ u, C ≤ H | OK (T1) |
| Approximation 6.4 | B is continuous in W₂, entropies converge, normalization Cov^{−1/2} → Id | OK |

*The scalar lines* (`scalar_lines.py`): integer interval arithmetic with an own logarithm, mean value form on 642, 1296, 911, 892 intervals; smallest values 9.8·10⁻⁵, 3.3·10⁻⁵, 3.2·10⁻⁵, 3.3·10⁻⁵; both ends (x ≤ .001, x ≥ 2000) by separate estimates. *Plausibility:* for eleven one-dimensional laws exp(−|x|^p) the bound is below the true B (`test_lemma.py`).

**Item 2.** (i) min(ϱ,h) ≤ t·min(ϱ/t,1)·max(1,h/t): for ϱ ≤ t the right side is ≥ ϱ, for ϱ > t it is ≥ h. (ii) 2ab ≤ a² + b² with a = R₁min(ϱ/t,1), b = R₂max(1,h/t); R₁ is independent of θ and R₂ of ω in every coupling, because these are functions of the two marginals. So 2sB/t ≤ E_ν min(ϱ²/t²,1) + ⟨max(1,h²/t²)⟩. (iii) max(1,1/(ty)²) ≤ 1 + k₂(y − y*)² for all y ≥ 1/R (trivial for y > 1/t; if t ≥ R, k₂ = 0). (iv) Divide by C; 1/C = ⟨ϱⁿ⟩ ≤ 1/L; β ≤ sB only increases the left side of the claim. ∎ For ℓ_p balls, n = 14, 41, 57, p = 1, 1.3, 3, 8, ∞, both transport inequalities hold; for p = 3 with a margin of only .6 % (`test_bodies.py`).

**Item 3.** ⟨f⟩ = 1, log f = m log ϱ_o with ϱ_o = ι^{−1/m}ϱ, so ⟨f log f⟩ = m∫log ϱ_o·f dσ ≤ m log⟨fϱ_o⟩ = m log(ι^{−1−1/m}⟨ϱⁿ⟩) = m log(ι^{−n/m}/C). On a box: ≤ m log(i_l^{−n/m}/L), i_l = 1/(Hv). ∎

## 4. The checkers against the text

| Object | Direction needed | Checker 1 | Checker 2 |
|---|---|---|---|
| β ≤ sB | down | `sB_low`: form (3), one line ψ_i ≥ ψ, certain ≤ in balls, `rdown` | `sB2`: form (4), exact u·b, `down` for 1 − .35e |
| E = log u + (log H)/n | upper end | ball, "≤" must be certain | the same |
| k₂ | up | 400 cells: numerator left, denominator right end, ceiling | 1500 cells, exact |
| ϱⁿmin(ϱ²/t²,1), t = 1/x_k | exact | 1 for segments left of x_k, x_k²/x² right | the same |
| constants of `t2` | 1/C ≤ 1/L, y* > x_k | tested | tested |
| `tr`: k, L_* (left end), C ≥ L | L_* down | floor | exact |
| `triv` | V₀ up | `rup` of m log(i_l^{−n/m}/L), only entropy mode | `up`, only entropy mode |

Signs and factors in the pointwise matrix agree with 7.3 and with item 2. The 13 letters of the field `sg` do not collide with the names k, g, D. The bound 1 − .35e needs e ≤ 1.8; true for all boxes.

**Own program** (`constants.py`, `own_check.py`, `own_ball.py`; written from the text, no code of the checkers, no ball library, all tests in exact integers): conditions (C1)–(C4) completely, i.e. gradient blocks, all S_j with tail, constant block, matrix on every segment. Random sample with fixed seed: 8 certificates of n = 41 and 14 of n = 57 (9 with `t2`, 52 to 72 terms each): **all accepted** (`sample_out.txt`). The ball record of n = 57 with `triv`: accepted, H_f ≤ 8.5·10⁻³ → 1.389·10⁻⁴, local ratio .3690 as in both logs.

## 5. Attempts to construct a false certificate

`neg_triv.py`: 14 changes that concern `triv` (field missing or 0, B or L_r too large in `ax` or `lx`, radii too good, larger box, variance mode, pass on a smaller box, better a or q, no pass) are refused by both checkers. So the missing negative test for `triv` exists now. Outside of `triv` I found P1–P3 in checker 1. With P1 a record that is not proved is accepted; "n = …: OK" would then rest on checker 2 alone.

## 6. VARIANCE.md, Section 2

Derived again: β = (N+1)⁻¹τ, Stein kernel βτ, E βτ = Id, E₀ ≤ Id; (d)–(h); P₁, P₂, P₃ with all traces (only tr g(τ)h(β) occurs); splitting of Q. `own_variance.py`: identity and seven matrices exact; three changed certificates refused. The certificates for n = 41, 57 do not use these numbers (they use 5.568 and 28.223).

## 7. Order of the constants, what was not checked, closing remarks

μ → approximations μ_k → D_k → T_k, τ_k → δ_k → limit; then box (u,H) → line i → b → β. No circle. Not checked: Letwin's theorem; Sections 5.6–5.9 and 10 of the proof text beyond reading; other dimensions than 41 and 57; Sections 3 and 4 of VARIANCE.md; the interior position (n ≥ 65).

**(1) Meaning for the problem.** With T1–T3 the constant used for 41 ≤ n ≤ 64 is proved. n = 41 and n = 57 are confirmed by both repaired checkers. The other dimensions still need their certificates and runs with the repaired programs. Everything for n ≥ 14 still depends on Letwin's theorem or its proof in VARIANCE.md Section 3.
**(2) Credit.** Weighted inequality: Kipp and Milman, and the preprint; transport inequality (5.5): the preprint. The constant √15/4, the form exp(δ₀ − e) and `t2` are the project's own as far as the texts say; I made no literature search for them.
