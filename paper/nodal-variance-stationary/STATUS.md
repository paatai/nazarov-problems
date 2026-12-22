Curated by Paata Ivanisvili

# STATUS — paper/nodal-variance-stationary

Status: DRAFT 1, waits for two paper audits

- Title: *The variance of the number of nodal and level components of stationary Gaussian fields*. 25 pages, 23 references, `amsart`. Draft 1 written 22 December 2026, 06:58–07:45 PT.
- Problem N225, Question 2 of Sodin's lecture notes (partial; Theorems C, D, E and item (19) of the sheet). Target `targets/nodal-variance-general` (`AUDIT.md`, the two parts N225, both VERIFIED).
- Companion papers, cited and not repeated: [IvL] = `paper/nodal-count-variance-lower` ((2.1), Lemmas 2.2–2.4, Theorem 4 are used; Corollary 5, Theorems 2, 6 are quoted), [IvM] = `paper/nodal-variance-manifolds` (Section 2.5, (2.2), Definition 2.2, Lemmas 2.1, 2.3, 2.7 are used; (4.2) and Remark 4.5 only in Remark 7.3), [IvU] = `paper/nodal-count-variance-upper` (only for comparison). [IvM] is the final version of 07:32 PT; the numbers were compared with it.
- The sheet N225 does not link this paper yet; that waits for the final version.

| File | md5 |
|---|---|
| `main.tex` | 1624ef8a657194fa9b9d9bdb685ead3c |
| `main.pdf` (25 pages) | 1ae57232451ac74555c1fa3dd96f0544 |
| [A3] = `constructor_A3.md` | 7211ad4da4f73363546c35bbd3f26703 |
| [A4] = `constructor_A4.md` (with errata) | 56c4a5330b428402110735d264b26b59 |
| HA3, HA4 = `audit_hostile_A3.md`, `audit_hostile_A4.md` | 57f72ef8d62ea3fb3e2b46753eea8dec, d3396911136b08fd45d8ca797ab4e19f |
| BA3, BA4 = `blind_reconstruction_A3.md`, `blind_reconstruction_A4.md` | c418184f169e92fea6c7f8a2eb378a7b, 77bfaa43f2df7c2bd83fdf0ec65ff7e7 |
| SR = `second_reading_E1.md` | 9b9d0c8577b8eb60f7c86777352afbc4 |
| `AUDIT.md` | 921781dbbc8882126aff05c2e3aa3528 |
| [IvL], [IvM], [IvU]: `main.tex` | 44aec3703c3846aab39f7dd8218ed8f2, 9dc514f4613ae37faff16b9b33882f60, 431c47690e964bc9f092a31d2717fddf |
| `NOTES_FROM_AUDIT.md` (working file of the recorder, respected in the text) | 9a237fb1b599f7e76844943c860bbd33 |

Build: three runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. No program belongs to the paper; it does not use numerical evidence.

**The general part can be switched off.** Sections 5–8, Section 1.4 and the sentences that belong to them (Theorems 4, 7, 8, 9, Corollaries 5, 6) stand between `\ifgeneral` and `\fi`. Replace `\generaltrue` by `\generalfalse` in line 11 of `main.tex`: the rest is a complete paper of 11 pages (Theorems 1, 2, Proposition 3) and compiles without warnings. Sections 1–4 do not use Sections 5–8. Both checks of [A4] are final (VALID, recorded 07:11 PT); so the switch is not needed at the moment.

## Statements: source, who checked the statement, printed proof

"Both 3", "both 4" = hostile audit and blind reconstruction (level 1) of [A3], [A4]. The printed text itself has been read by its writer only.

| Paper | Source | Statement checked by | Printed proof |
|---|---|---|---|
| Theorem 1, Var N_R ≤ C B(R)R^m | [A4] Lemma 1.4(b); for bounded densities and waves item (19) of the sheet | both 4 | gradient as in [IvM] and [A4] Lemma 1.3; **Lemma 3.2 is new**: a simpler estimate at the levels ℓ ≠ 0 (see 1 below) |
| Theorem 1, (1.2) | BA4 (7.1) and Section 11 (compact support); [A4] Lemma 1.1(e) | BA4, HA4 | the sum over z ∈ ℤ^m is written for the paper; same proof |
| Theorem 2 (a), (c) | [A3] Theorem 13 with S1, S2, E1 of HA3; [A4] Corollary 17 | both 3 (cubes, with (O)); HA3, SR (balls, without (O)); both 4 | as BA4 Section 11, but with the spectral measure of Θ_t instead of the single chaoses; lower bound: [IvL, Theorem 4] |
| Theorem 2 (b) | the same | the same | **new combination**: Proposition 4.1 |
| Proposition 3 | [A4] Proposition 16; HA3 R1 | both 4 | [A4] |
| Theorem 4 (a), (b) | [A4] Theorem 15 | both 4 | (a) [A4]; (b) W_R/B(R) → 0 in measure with respect to μ^{*q}, q ≥ 2 (BA4 has the same integrals ∬K^{q+1} for each chaos) |
| Theorem 4 (c) | [A4] Theorem 15(c) | both 4 | Proposition 4.1 |
| Remark 5.2 | HA4 R1 | HA4 (author), recorder | same idea |
| Corollary 5 | [A4] Corollary 18; angular factor: sheet, Theorem D(c) | both 4 | Q_R by the same argument as Theorem 4(b) |
| Corollary 6 | [A4] Corollary 19 | both 4 | one majorant Π for both windows instead of coordinate patches |
| Theorem 7 | [A4] Theorem 20 | both 4 | [A4]; continuity of ν by the sandwich estimate in balls |
| Remark 6.3 (mixed spectra) | [A4] Section 7, Remark (2) | – | written out for the paper |
| Theorem 8, Lemma 7.2 | [A4] Theorem 21, Lemma 8.2 | both 4 | [A4] |
| Lemma 7.1 | [A4] Lemma 8.1 | both 4 | excursion sets as in [A4]; level sets reduced to "good" in [IvM] |
| Remark 7.3, first part (ν ∈ C¹) | HA3 R1 | HA3 (author), recorder | same proof with Dini's theorem |
| Theorem 9 (a)–(c), (e) | [A4] Theorem 22; error term as on the sheet | both 4 | [A4] Section 9; the mixed term for close points with Lemma 2.1(a); limit law as HA4 R6 |
| Theorem 9 (d), isotropic examples | BA4 10.7, HA4 R3 | both 4 | BA4 10.7, arranged so that only levels in a compact set are needed |

## What is new in the text and has been checked by the writer only
1. **Condition (A)** is weaker than in the sources: ∂_v³F(0) does not occur. This is possible because the density of the pair of jets at the level ℓ contains the factor e^{−q/2}, which compensates the growth of the conditional means of the Hessians (Lemma 3.2, (3.3)).
2. **Proposition 4.1**: one central limit theorem for bounded and unbounded B(R), at every level. Stein's identity, approximation of Θ_s by a function of finitely many values of F, Poincaré's inequality; the bound is Var T̃ ≤ C_* B(R)³R^m = o((B(R)R^m)²), because B(R) = o(R^m).
3. The common treatment of Theorems 2 and 4 through (3.6), E‖I[θ_t]‖² = R^m∫W_R dS_t + o(B(R)R^m).
4. **Remark 2.2**: an integrable covariance with unbounded B(R). So Theorem 2 does not contain [BMM25, Theorem 3]; the text says so.
5. **Remark 7.3, second part**, and the comments on [BMM22, Conjecture 2.21] in Sections 1.3 and 1.5: the condition of that paper on four-arm saddle points holds if μ ≥ ε_0 1_O dξ, and the conjecture needs a condition on the whole spectral measure (Remark 6.3).
6. Lemma 2.3(b) for C¹ paths of functions (needed in Theorem 7), with the claim in its proof.

## Restrictions on claims that the text respects
Question 2 is not called solved. ν′(s) in Theorem 7(c) is not computed, and no particular s is exhibited; no claim ν″(0) ≠ 0 for a given field. A bounded density is not called necessary. The isotropic monochromatic wave at the nodal level is named as the main open case, and fields with C² paths or K not tending to 0 as not covered.

## What a referee should check first
1. Lemma 3.2: the factor e^{−q/2} and det Σ ≥ cλ²(λ+ϱ)^{2k}, on the sphere as well.
2. Lemmas 2.3, 2.4 and 7.1: the jump is that of the *bounded* components.
3. Proposition 4.1: the order of the limits (R → ∞, then ε → 0, then s → 1).
4. (5.3): convergence in measure for μ^{*q}, q ≥ 2; B(R) → ∞ is used.
5. Lemma 8.1 (shift of the level, the average over the shift) and Lemma 8.2 (fields with twice the covariance operator, p close to 1).
6. Section 8.6: the exponents in (iv) and (v).
7. Theorem 9(d): uniformity in λ, the exchange of the limit and the sum over i.
8. The quotations from [BMM22], [BMM25], [MM25], [McA26] (numbers of the arXiv versions).
