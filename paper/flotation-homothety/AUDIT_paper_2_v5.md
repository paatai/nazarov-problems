# Paper audit 2, version 5: `paper/flotation-homothety/`

**Auditor:** paper auditor 2 for version 5 (problem N123), 2026-12-10.

**Files audited:**
- `main.tex`, md5 `d4888138dfb4da6ff20276bc8bf15f87` (commit `2d735da3`).
- Working-tree `main.pdf`, md5 `8004380a79b621b9ab9ecee8e2d854e5`, 46 pages.
- `STATUS.md` (section "Version 5") and `code/`.

**Compared with:** version 4 (FINAL, commit `164f6cda`) via `git diff 164f6cda 2d735da3 -- main.tex`.

**Fifth-pass record read:**
- `targets/flotation-homothety/AUDIT.md`, from "Fifth pass" to "Coordinator's verdict, fifth pass".
- `constructor_E.md`, `audit_hostile_E.md`, `blind_reconstruction_E.md` and `blind_reconstruction_E2.md`.
- Also `blind_statements_E.md`, to see what the level-1 blind reconstruction was given.

**Scope and constraints.**
- I did not open `AUDIT_paper_1_v5.md` or `code_audit1_v5/`.
- I ran no git write command.
- I wrote only this report and the three scripts in `code_audit2_v5/`.
- I used at most 2 cores; the scripts and the builds were pinned with `taskset` to one core each.
- Following the owner directive, I did not re-derive, improve or interval-certify any constant. I reran the existing scripts in `code/` and compared their output with the printed numbers.

## Verdict: PASS WITH FIXES

**Consistency.** Version 5 is consistent after the change:
- Every version-4 statement that called uniform C³ rigidity open or conditional has been updated.
- No conditional claim is left, and nothing is overclaimed.
- Uniform C² rigidity, rigidity for a single D and non-smooth Radon limits are stated as open.
- Theorem 1.9 is stated as a local result.

**Correctness.** As far as I can check at referee level, the new proof (Section 7 and the proof of Theorem 1.9) is correct. I reconstructed:
- the key identity;
- why it removes the derivative loss;
- the tame remainder, including the fact that every 1/λ term carries d₁ or d₂;
- the uniform high-frequency inversion;
- the case split at λ₁ = sin(κ/16) and the absorption step;
- the passage to the GL(2) form, and the uniformity in D.

**Code and build.** The four new scripts rerun byte-identically, and their md5s and sizes match `STATUS.md`. The build is clean. With the epoch environment variables (section 5) it reproduces the working-tree `main.pdf` byte for byte.

**Required fixes.** There are six, all minor; R4 and R6 each have two parts. None changes a main statement or a constant used in a proof.
- R1: a missing (†) on Lemma 7.7.
- R2: an inaccurate rule for counting constants.
- R3: §1.9 does not say that both fifth-pass checks rest on Lemma 6.2, which is (†).
- R4: an imprecise "fixed function" claim (two places).
- R5 and R6: two printed numbers rounded in the unsafe direction (the κ-sensitivity of γ_u, and the coefficient K₄ in Remark 7.4).

---

## 1. Consistency after the change (check 1)

I read the whole diff `164f6cda..2d735da3` of `main.tex` and every passage that discusses uniform rigidity:
- the abstract;
- §1.3: Theorem 1.9, the sentences on Problems 8.3 and 8.4, and the C³ corollaries;
- §1.4 (outline), §1.5 (novelty), §1.6 (scope), §1.7 (passes), the last paragraph of §1.8, §1.9 (new) and §1.10 (organisation);
- the introduction of Section 6 and the text after Proposition 6.10;
- Section 8: the discussion of Problem 8.3, Problem 8.4, Remark 8.5, §8.6 (Problem 8.6 and its answer), Remark 8.7 and §8.7.

**No leftover conditional claim.** Searching for "conditional", "open", "would follow" and "tame" turns up three remaining "conditional" passages, all historical:
- §1.8: "The fourth version left uniform $C^3$ rigidity conditional on Problem 8.6; the fifth version proves it".
- The title of §8.6.
- Remark 8.7, which is explicitly a record of the version-4 route ("Section 7 does not use it").

The version-4 abstract sentence ("would follow from an open tame estimate") and its counterparts in §1.6 and §8.7 are gone.

**No overclaim.**
- The abstract, §1.6 and §8.7 all say that uniform C² rigidity, rigidity for a single D and non-smooth Radon limits remain open.
- Problem 8.4 (C²) and Question (Q) remain open.
- Theorem 1.9 assumes C³ closeness to an ellipse after a linear map, so the result is local, and the paper says so.

**Title.** "… uniform local rigidity in C³ and C² limits as the density tends to one half" is accurate: Theorem 1.9 gives the first part and Theorem 1.1 the second. The `pdftitle` matches. The word order invites the misreading "rigidity in C³ and C²"; optional O9 reorders it.

**Cross-references and numbering.**
- There are 0 undefined references, and the PDF contains no "??".
- The printed numbers (read from `main.aux`) agree with the numbering map in `STATUS.md`:
  - Theorem 1.9, §1.9 and §1.10;
  - Section 7: Lemma 7.1, Lemma 7.2, Theorem 7.3, Remark 7.4, Proposition 7.5, Remark 7.6, Lemma 7.7, Proposition 7.8 and Remark 7.9, §§7.1–7.7, and Table 3;
  - Section 8: old Section 7, with Problems 8.3, 8.4 and 8.6, Remarks 8.5 and 8.7, and §§8.6–8.7.
- `main.tex` contains no hard-coded statement numbers. The only literal numbers in references are theorem numbers of external works.

**Wording, optional.**
- O1: "it gives" became ambiguous once Theorem 1.9(b) was added to the preceding sentence.
- O5: a sentence in §1.3 still describes only the neighbourhoods below C⁴ that shrink as D → ½.
- O6: "The fifth version of this paper does this" refers to the paper by its version number.

## 2. The logic of the new proof (check 2)

**2.1 Key identity (Lemma 7.1).**
- (a) At the upper endpoint of the chord at level u, x = u e(θ) + b e′(θ), so |x|² = u² + b².
- (b) Hence 𝒢 = ½(b(u)² − b(−u)²) = ½(R(β₊(u)) − R(β₊(−u))), where R = h² + h′², because the u² terms cancel.
- (c) Lemma 6.1(iv) gives Φ′ = ½ h′ℓ(u₁) − 𝒢(u₁)/(2λ). The chord at −u₁ is the reflection of the chord at u₁, because the bodies in the class 𝒦 are origin-symmetric.

The identity then follows, and it holds for every λ ∈ (0,1); the paper notes this, crediting the blind reconstruction. The geometric reading in the remark after Lemma 7.1 is also correct: rotating the body changes h by h′, and

\[ \int_{\tau^-}^{\tau^+} h'(h+h'')\,d\beta = \tfrac12\bigl[R(\tau^+)-R(\tau^-)\bigr]. \]

**2.2 Why the identity removes the derivative loss.**
- *Where the loss comes from.* In the first variation (Lemma 5.3) the radius of curvature ρ = h + h″ appears under the integral. The remainder of Proposition 5.12 is (1/(2λ))∫∫ f(ρₜ − 1). Three θ-derivatives of that representation put (fρ)″, and hence f⁗, at the endpoints. At λ = 0 the loss is real: by §8.6 the quadratic part of Φ₀‴ contains f′f⁗(· + π/2).
- *Why the rotation direction avoids it.* In the direction h′ the integrand h′ρ = ½(h² + h′²)′ is exact. So Φ_λ′ involves h only through h and h′ at the endpoints τ^± (and through ℓ, which is also a function of h and h′ at the endpoints).
- *Why no derivative is left in the linear part.* With h = 1 + f we get |x|² = 1 + 2f + q, where q = f² + f′². The linear part 2f carries no derivative, so N′ consists of three terms:
  - ½(ℓ − 2cos β₀)f′;
  - (1/(2λ)) Σ± ±[f∘τ^± − f∘τ₀^±];
  - (1/(4λ))[q∘τ⁺ − q∘τ⁻].
- *Conclusion.* Two more derivatives need only f‴ and τ″. The derivative τ″ contains ρ′, and hence f‴, at most linearly.

I re-derived this formula for N′ and the linearisation (L_λ f)′ = cos β₀ f′ + (1/(2λ))[f(τ₀⁺) − f(τ₀⁻)] (from Lemma 5.4(c)). Both agree with Step 1 of the proof of Theorem 7.3.

**2.3 Every 1/λ term carries d₁ or d₂ (Theorem 7.3, Lemma 7.2).** In N‴ = (I) + (II) + (III):

| Term | Bound | Factor |
|---|---|---|
| (II) f″∘τ − f″∘τ₀ | ≤ a₃ C_α d₁ | f‴ times the endpoint displacement, which is O(d₁) uniformly in λ (Lemma 5.11(b)) |
| (II) f″∘τ·(τ′² − 1) | ≤ (1+λ₀)(2+δ̄) d₂²/(ρ₋S₋) | T = τ′ − 1 = (f′C − f″S − u′)/(ρS) = O(d₂) |
| (II) f′∘τ·τ″ | ≤ c_τ d₁d₃ | f′ = O(d₁) |
| (III) q″ | \|q″\| ≤ 2(d₁d₃ + d₂²) | quadratic |
| (III) q′τ″ | \|q′\| ≤ 2d₁d₂ | quadratic |
| (I) | no 1/λ | b_σ′ = (f′∘τ_σ − u_σ′C)/S contains no curvature; \|ℓ − 2cos β₀\| ≤ C_ℓ d₁ |

- *Formulas.* I re-derived the formulas for τ′, T and b_σ′ in Lemma 7.2(a), the bound on τ″ with κ_t and c_τ, and the coefficient formulas K₁ = C_α + c_τ(1+η₀) + (1+δ̄)², K₂, K₃ and C_N = max{K₁ + λ₀K₃, K₂}. They agree with the paper's formulas.
- *Blind refinement.* The cancellation noted in Remark 7.4, (R∘τ)′ = 2f′(τ)(b − u′)/S with no ρ, is correct.
- *Bound in (E3) form.* Since d₁ ≤ d₂ ≤ d₃, the tame bound λ‖N‴‖ ≤ C_N d₂d₃ for λ ≤ λ₀ follows, which is (E3) with λ⁰ in place of λ.

**2.4 Uniform inversion above κ/λ (Proposition 7.5).**
- *Multiplier formula.* L_λ e^{ikθ} = [cos β₀ + (1/(2λ))∫_{π/2−β₀}^{π/2+β₀} e^{ikt} dt] e^{ikθ}, which gives m_k = cos β₀ + i^k ς sinc(kβ₀). On each residue class mod 4, m_k = m^{(c)}(kβ₀), where the function m^{(c)} also depends on λ through cos β₀ ≥ c_κ and ς ∈ [1, b_κ]. At κ = 0.091, c_κ ≈ 0.9999838 and b_κ ≈ 1.000005 (see R4).
- *Step 1.* The lower bound m_lo = 71/480 = 1/6 − 1/96 − 1/120 uses β₀ ≤ κ/16, and this is where λ ≤ sin(κ/16) enters.
- *Step 2.* The cut-off is v = 2F₆ − F₃. Convex sequences give ‖M_v‖ ≤ 3 and ‖I − M_v‖ ≤ 4.
- *Step 3, high part.* By Bohr–Favard, ‖A₀G_>‖ ≤ (πb_κ/6)‖G_>‖ ≈ 0.5236‖G_>‖ < c_κ‖G_>‖, so a Neumann series converges.
- *Step 4, band.*
  - Transference to Z with symbol χ̃(εn), then Carlson's inequality ‖χ̌‖₁ ≤ (‖χ̃‖₂‖χ̃′‖₂)^{1/2}. I re-derived the constant by weighted Cauchy–Schwarz: the minimum of (aA + bB)π/√(ab) is 2π√(AB).
  - Periodisation, with ‖p‖_{L¹(T)} ≤ ‖χ̌‖_{L¹(R)}.
  - I checked the elementary integrals behind n₂ₐ, n₀ₐ, n₂_b and n₀_b.
- *Size of C_L.* The leading term (n₂ₐn₂_b)^{1/4} ≈ 36.95κ⁻² agrees with Remark 7.6(ii). The lower bound in Remark 7.6(i) is right: the smallest admissible k ≡ 2 (mod 4) has kβ₀ → κ.

**2.5 Theorem 1.9(a): case split and absorption.**
- *Case λ₁ < λ ≤ 2/5.* d₃ ≤ γ_u ≤ Γ₃λ₁ < Γ₃λ, so Proposition 6.8 applies. The entry Γ₃λ₁ = 1.4673·10⁻⁶ in the minimum defining γ_u is what makes this case uniform.
- *Case λ ≤ λ₁, setup.* Take N₀ = ⌈κ/λ⌉ and f_< = V_{N₀}f, where ‖V_N‖ ≤ 3 because V_N = 2σ_{2N} − σ_N.
  - *Smooth part.* deg f_<″ ≤ 2N₀ − 1, so Bernstein gives λ²‖ρ_<″‖ ≤ 3(λ² + 4(λN₀)²)a₂ ≤ B_<d₂ with B_< = 3[λ₁² + 4(κ+λ₁)²].
  - *Rough part.* Bohr–Favard twice gives ‖ρ_>′‖ ≤ (1 + (πλ₁/(2κ))²)‖f_>‴‖.
- *Case λ ≤ λ₁, inversion.*
  - G = f_>‴ is π-periodic with Ĝ_k = 0 for |k| ≤ N₀, the same N₀ as in Proposition 7.5.
  - L_λ f = const − N_λ(f). Differentiate three times; f and N are C³ by Theorem 7.3, and L_λ commutes with ∂ and V. This gives L_λ f_>‴ = −(I − V_{N₀})N‴, hence ‖f_>‴‖ ≤ 4C_L‖N‴‖.
  - Since λ ≤ λ₁ and d₁ ≤ d₂ ≤ d₃, λ‖N‴‖ ≤ K_Σ d₂d₃.
- *Absorption.* Proposition 7.8 gives d₂ ≤ [A_<B_< + (4A_>B_>C_LK_Σ + A_qλ₁)γ_u]d₂ + A₀λ²d₃.
  - The requirement A_<B_< ≤ ¼ fixes κ. At κ = 0.091, B_< ≈ 0.1123 (about 13.6κ², because λ₁ adds to κ) and A_< ≤ 2.21998, so A_<B_< ≤ 0.24926. `constants_E.py` takes κ = 0.091 as the largest value on the grid 0.001j with A_<B_< ≤ ¼.
  - The entry 1/(4[4A_>B_>C_LK_Σ + A_qλ₁]) of γ_u bounds the second term by ¼. This entry is of order κ²/(16·37·A_>B_>K_Σ), because C_L ≈ 37κ⁻². By Remark 7.6(i) the order κ⁻² of C_L cannot be improved. This entry is the binding one: 2.2993·10⁻⁷, against 1.4673·10⁻⁶ (Γ₃λ₁), 7.2426·10⁻⁵ (c₀′/(2A₀)) and η₀.
  - Hence d₂ ≤ 2A₀γ_uλ² ≤ c₀′λ² (third entry), and Proposition 5.12 applies. Since κ is an absolute constant, γ_u does not depend on λ.

**2.6 Theorem 1.9(b): GL(2) form and uniformity in D.**
- *GL(2) form.* Lemma 5.13 with M = 3 and C₃(0.01) ≤ 122.24 gives Γ′ = C₃γ_u′ = 122.24 · 1.87·10⁻⁹ ≤ 2.2859·10⁻⁷ ≤ γ_u. Then Proposition 2.6(b), with r = 1 − Γ′ and R = 1 + Γ′, gives λ ≤ π((1+Γ′)/(1−Γ′))²(½ − D) < 0.349067 < 2/5. By affine invariance and part (a), K′ is a disc, so K is an ellipse.
- *Uniformity in D.* D enters only through λ, and (a) holds for every λ ∈ (0, 2/5]. So the neighbourhood in (b) is the same for all D ∈ (7/18, ½).

**2.7 The (‡) items, which I checked by hand.** All three are correct.
- The comparison 1.87·10⁻⁹/3.3·10⁻⁶ = 5.67·10⁻⁴ > 5.6·10⁻⁴ is right.
- Corollaries 1.6 and 1.7 in C³: the proofs in §5.9 carry over with m = 3. They use only Corollary 1.4 with m = 3, the Leibniz and Faà di Bruno argument in C³, and C⁰ closeness for [ANRSY].
- "Convergence in C³ suffices" follows from Theorem 1.9(b).

**2.8 Precision (R4).** "Fixed function of $k\arcsin\lambda$" (§1.4 and §7.4) is not literally true, because m^{(c)} depends on λ through cos β₀ and ς. The proof handles this correctly in Step 1. The wording should match.

## 3. Markers and attribution (check 3)

**(†) items.**
- I compared every (†) in `main.tex` with the `STATUS.md` table and with §1.9. All are present except on Lemma 7.7. §1.9 says that Lemmas 7.2 and 7.7 "were checked only by the hostile audit", but Lemma 7.7 has no marker (R1).
- In the caption of Table 3, the (†) stands at the end of a sentence. The §1.7 convention is that a marker applies to what it begins (O3).

**(‡) items.** There are three: the 5.6·10⁻⁴ comparison, the C³ Corollaries 1.6 and 1.7, and "convergence in C³ suffices". All are correctly marked as checked by neither verification, and all are correct (section 2.7).

**[numerical].** No new [numerical] items; all of Section 7 is proved.

**Rule for "checked by both" (§1.7).**
- The two-stage blind rule (the hostile audit together with one stage) is stated and applied consistently.
- The rule for constants says "a smaller constant that implies it". This is wrong for the radii γ_u and γ_u′, where the implying constant is larger (R2).

**Dependence on the fourth pass (R3).**
- Both fifth-pass checks of Proposition 7.8 take Lemma 6.2 as proved. Section 7 uses it four times:
  - the proof of Proposition 7.8 says "By Lemma 6.2, F = c − λ²ℰ is C³";
  - the proof of Lemma 7.7 uses Lemma 6.2(b) twice and Lemma 6.2(d) once.

  It also uses the bounds from the proof of Lemma 6.4.
- Lemma 6.2 is (†): only the fourth-pass hostile audit checked it, symbolically.
- The fifth-pass blind re-derived Lemma 6.1(iv), but not Lemma 6.2.
- So "checked by both" for Proposition 7.8 and Theorem 1.9 is conditional on a (†) lemma, and §1.9 should say so.
- The record supports this: `blind_reconstruction_E.md` R4 says "Start from lem:chordid2(d)" and "bounded as in lem:E3", and `AUDIT.md` says "Uses … the verified fourth-pass Lemmas D.2–D.4".
- I see no mathematical doubt about Lemma 6.2, which I spot-checked through its use in Lemma 7.7. The issue is the accuracy of the record.

**Credits in §1.9.**
- *Level-1 blind.* §1.9 says it received the statements of Lemma 7.1, Theorem 7.3, Propositions 7.5 and 7.8 and Theorem 1.9(a)–(b), with constants but without proofs. This matches `blind_statements_E.md` (R1–R5).
- *Level-2 blind.* The hint given to the level-2 blind reconstruction is disclosed in two places: in §1.9 (the third bullet, with the sentence that its check is "less independent") and in Remark 7.6(iii).
  - According to its header, E2 also read Remark 8.7 of the paper. The last sentence of that remark sketches the route to (T2b) through residue classes and the smoothness of 1/m_k.
  - Since that sketch is part of the paper itself, the disclosure is adequate. A coordinator note is below.

**Better blind constants.** All appear as (†) remarks with attribution: Remark 7.4 (C_N ≤ 4.0788), Remark 7.6(iii) (1016.58 and 9.557/κ²), Remark 7.9(iii) (the A constants), the end of §7.6 (γ_u = 1.097·10⁻⁶ and γ_u′ = 8.97·10⁻⁹) and §8.6. The main statements use the write-up's constants, which the hostile audit re-enclosed. The paper also says that the better constants were not combined into a larger γ_u, in line with the owner directive.

**Printed numbers against the outputs.** I checked against the script outputs:
- all of Table 3;
- Remark 7.9(i)–(ii) and the enclosure of λ₁;
- the three terms of C_L;
- the blind constants in Remarks 7.4 and 7.9(iii);
- the `certify.py` values (1016.5737 → 1016.58; 724.8502 → 724.85; 9.55618 → 9.557);
- the hostile values (C_N ≤ 5.92751, C_L ≤ 4478.21, C_A′ ≤ 100.75).

All agree, rounded in the safe direction, with two exceptions:
- **R5.** `constants_E_output.txt` gives γ_u ≥ 4.4652·10⁻⁸ at κ = 0.04 and γ_u ≥ 1.7793·10⁻⁷ at κ = 0.08. The paper prints the lower bounds 4.5·10⁻⁸ and 1.8·10⁻⁷, which are rounded up.
- **R6.** `constants_blind_E_output.txt` gives K₄ ≤ 2.062015; the script prints upper endpoints with `%.6f`. Remark 7.4 prints the upper bound 2.0620 in two places.
  - The consequence C_N ≤ 4.0788 still holds: 3.253957 + 0.4 · 2.062015 = 4.078763.
  - "Term by term" still holds: 3.2540 + 0.4 · 2.0621 = 4.0788 ≤ K₂ = 4.1626.

## 4. Code (check 4)

`code_audit2_v5/rerun_v5_scripts.sh` copies the four new scripts to a fresh `/tmp/a2v5_run`. It sets every thread variable to 1, runs each script with `taskset -c 0`, and compares the output with `code/*_output.txt` using `cmp`. (`constants_E.py` writes its own output file.) All four exit with status 0, with empty stderr and **byte-identical** outputs.

| Script | Paper's time | My time | Output | md5 and size (script; output) as in `STATUS.md` |
|---|---|---|---|---|
| `constants_E.py` | 0.2 s | 0.20 s | identical | `3714d17c…`/10991; `5d2ca357…`/3820 |
| `constants_hostile_E.py` | 0.15 s | 0.14 s | identical (86 OK, 3 FAIL as described) | `c5913af2…`/16401; `d46bb24b…`/9911 |
| `constants_blind_E.py` | 0.07 s | 0.07 s | identical | `5f1eaa6b…`/5622; `259ad2b1…`/1568 |
| `certify.py` | 4.8 s | 4.5 s | identical | `c91766ca…`/7970; `2615c578…`/1896 |

- `README.md` (`1231974a…`/14084) matches. `code/` has 38 files, the largest 16 401 bytes.
- The hostile output's three FAIL lines are the write-up's 2.29935·10⁻⁷ (enclosure 2.299349553·10⁻⁷) and 0.349066 (enclosure 0.3490661696). The latter is tested twice, with C₃ = 122.24 and with C₃ enclosed. The paper uses the safe values 2.2993·10⁻⁷ and 0.349067 (O4).

## 5. Build (check 5)

`code_audit2_v5/build_v5.sh` runs four `pdflatex` passes in `/tmp`, pinned to one core, with pdfTeX 1.40.25 (TeX Live 2023).
- **Passes and log.** All four passes exit with status 0. The log has 0 errors, 0 LaTeX/package/class/pdfTeX warnings, 0 undefined references, 0 overfull and 0 underfull boxes, and 0 rerun requests.
- **PDF.** There is no "??" in the PDF text. It has 46 pages.
- **Author.** The author line and the PDF Author field are exactly "Curated by Paata Ivanisvili". Subject, Keywords, Creator and Producer are empty.
- **Acknowledgment.** "This work was done with Grok Bot and Cursor agents." occurs exactly once in `main.tex` and once in the PDF text.
- **Names, e-mail addresses, affiliations and URLs.**
  - No other company or product names, and no e-mail addresses.
  - The only affiliation-like string is "Concordia University", inside the bibliographic entry [RMS] (a repository name).
  - The only URLs are the 7 DOI `\href` links of the bibliography, which are unchanged from version 4.
- **Reproducibility.** With `SOURCE_DATE_EPOCH=1796909400 FORCE_SOURCE_DATE=1` the build is byte-identical to the working-tree `main.pdf` (md5 `8004380a…`).
- **Patched copy.** I applied all required and optional fixes below to a copy (`check_old_strings.py --apply`). It also builds with 0 errors, warnings, undefined references, over/underfull boxes and "??", in 46 pages.

---

## Required fixes

`code_audit2_v5/check_old_strings.py` checks each Old string: it occurs exactly once in `main.tex` (md5 `d4888138…`), and its New string does not occur. All are graded **minor**.

**R1 (minor, marker).** Lemma 7.7 was checked by only one verification (§1.9, `STATUS.md`) but has no (†).

Old:
```
\begin{lemma}[two-scale expansion estimates]\label{lem:twoscale}
Assume \eqref{eq:SA}, $f\in C^3(\T)$ and $d_3\le\eta_0$, and let $f=f_<+f_>$
```
New:
```
\begin{lemma}[two-scale expansion estimates]\label{lem:twoscale}
\onepass\ Assume \eqref{eq:SA}, $f\in C^3(\T)$ and $d_3\le\eta_0$, and let $f=f_<+f_>$
```

**R2 (minor, rule wording).** For radii such as γ_u and γ_u′, the implying constant is the larger one.

Old:
```
a constant counts as checked by both if each of them certified it or a smaller constant that implies it.
```
New:
```
a constant counts as checked by both if each of them certified it or a better constant that implies it (a smaller upper bound, or a larger radius).
```

**R3 (minor, verification record).** Disclose that both fifth-pass checks rest on the (†) Lemma 6.2 (section 3).

Old:
```
were checked by both verifications. Lemmas~\ref{lem:endpoint} and~\ref{lem:twoscale}, the constants
```
New:
```
were checked by both verifications. Both checks of Proposition~\ref{prop:twoscale} take the identities of Lemma~\ref{lem:chordid2} as proved; these come from the fourth pass, in which only the hostile audit checked them (Lemma~\ref{lem:chordid2} is marked \onepass). Lemmas~\ref{lem:endpoint} and~\ref{lem:twoscale}, the constants
```

**R4 (minor, precision; two places).** The multiplier depends on λ through cos β₀ and ς as well (section 2.8).

R4a, Old:
```
the multiplier $m_k$ is a fixed function of $k\arcsin\lambda$;
```
R4a, New:
```
the multiplier $m_k$ is a function of $k\arcsin\lambda$ that depends on $\lambda$ only through two parameters close to $1$;
```
R4b, Old:
```
So on each residue class modulo $4$ the multiplier is a fixed function of $k\beta_0$, and this is what makes an inversion uniform in $\lambda$ possible.
```
R4b, New:
```
So on each residue class modulo $4$ the multiplier is a function of $k\beta_0$ that depends on $\lambda$ only through the parameters $\cos\beta_0$ and $\varsigma$, which stay in fixed intervals near $1$ (Step~1 of the proof below); this is what makes an inversion uniform in $\lambda$ possible.
```

**R5 (minor, rounding of lower bounds; not used in any proof).** The output gives γ_u ≥ 4.4652·10⁻⁸ at κ = 0.04 and γ_u ≥ 1.7793·10⁻⁷ at κ = 0.08.

Old:
```
also gives $\gamma_u\ge1.1\cdot10^{-8}$, $4.5\cdot10^{-8}$, $1.0\cdot10^{-7}$ and $1.8\cdot10^{-7}$ for $\kappa=0.02$, $0.04$, $0.06$ and $0.08$
```
New:
```
also gives $\gamma_u\ge1.1\cdot10^{-8}$, $4.4\cdot10^{-8}$, $1.0\cdot10^{-7}$ and $1.7\cdot10^{-7}$ for $\kappa=0.02$, $0.04$, $0.06$ and $0.08$
```

**R6 (minor, rounding of an upper bound in a (†) remark; two places).** The output gives K₄ ≤ 2.062015.

R6a, Old:
```
+1.2753\,d_1d_3+2.0620\,d_2^2 ,
```
R6a, New:
```
+1.2753\,d_1d_3+2.0621\,d_2^2 ,
```
R6b, Old:
```
since $2.0620\,d_2^2\le2.0620\lambda_0d_2^2/\lambda$.
```
R6b, New:
```
since $2.0621\,d_2^2\le2.0621\lambda_0d_2^2/\lambda$.
```

## Optional suggestions

All Old strings are unique and all New strings are absent (checked by the same script).

**O1 (§1.3).** After Theorem 1.9(b) was added to the preceding sentence, "it" became ambiguous.

Old:
```
Combined with Corollary~\ref{cor:compact} and with \cite[Theorem~1.1]{ANRSY}, it gives the following two corollaries.
```
New:
```
Combined with Corollary~\ref{cor:compact} and with \cite[Theorem~1.1]{ANRSY}, Theorem~\ref{thm:local}(b) gives the following two corollaries.
```

**O2 (§1.3 outline).** Mention the case split.

Old:
```
Together these give $\nrm f_{C^2}\le\frac12\nrm f_{C^2}+C'\lambda^2\nrm f_{C^3}$, and Proposition~\ref{prop:Cprime} applies.
```
New:
```
Together these give $\nrm f_{C^2}\le\frac12\nrm f_{C^2}+C'\lambda^2\nrm f_{C^3}$, and Proposition~\ref{prop:Cprime} applies. Proposition~\ref{prop:hf} needs $\lambda\le\sin(\kappa/16)$; for larger $\lambda$ the radius $\Gamma_3\lambda$ of Proposition~\ref{prop:rig3} is bounded below, and that proposition applies.
```

**O3 (Table 3 caption).** Put the marker at the start of what it qualifies, following the §1.7 convention.

Old:
```
so the constants of Lemmas~\ref{lem:endpoint} and~\ref{lem:twoscale} and of Proposition~\ref{prop:twoscale} were checked only by these two computations \onepass.}
```
New:
```
so \onepass\ the constants of Lemmas~\ref{lem:endpoint} and~\ref{lem:twoscale} and of Proposition~\ref{prop:twoscale} were checked only by these two computations.}
```

**O4 (§7.7).** Explain why three failures correspond to two values.

Old:
```
the three failures are the two values $2.29935\cdot10^{-7}$ and $0.349066$ of the write-up,
```
New:
```
the three failures are the two values $2.29935\cdot10^{-7}$ and $0.349066$ of the write-up (the second is tested twice, with $C_3=122.24$ and with the enclosed $C_3$),
```

**O5 (§1.3).** This sentence still describes only the neighbourhoods that shrink.

Old:
```
Below $C^4$ we obtain explicit neighbourhoods that shrink as $D\to\frac12$. The markers
```
New:
```
Below $C^4$ we first obtain explicit neighbourhoods that shrink as $D\to\frac12$ (Theorem~\ref{thm:local3}), and then, in $C^3$, one that does not (Theorem~\ref{thm:uniform3}). The markers
```

**O6.** Do not refer to the paper by its version number.

Old:
```
must use the equation at the frequencies $|k|\gtrsim1/\lambda$. The fifth version of this paper does this in $C^3$.
```
New:
```
must use the equation at the frequencies $|k|\gtrsim1/\lambda$. Theorem~\ref{thm:uniform3} below does this in $C^3$.
```

**O7 (Remark 8.7).** Proposition 7.5 is stated for π-periodic G.

Old:
```
and (T2b) only for $\kappa\le\frac12$ and $\lambda\le\sin(\kappa/16)$ (Proposition~\ref{prop:hf} applied to $G=g'''$)
```
New:
```
and (T2b) only for $\pi$-periodic $g$, $\kappa\le\frac12$ and $\lambda\le\sin(\kappa/16)$ (Proposition~\ref{prop:hf} applied to $G=g'''$)
```

**O8 (§1.4).** Say in one sentence why the identity removes the derivative loss (section 2.2).

Old:
```
Two more derivatives of this identity, together with derivative formulas for the normal angles of $x^\mp$ (Lemma~\ref{lem:endpoint}), give the tame bound of Theorem~\ref{thm:tame}.
```
New:
```
In the first variation \eqref{eq:firstvar} the radius of curvature appears under the integral, and differentiating that representation of the remainder three times produces fourth derivatives of $h_K$; in the direction $h_K'$ of the rotation the integrand $h_K'(h_K+h_K'')=\frac12(h_K^2+h_K'^2)'$ is exact, and the integral reduces to the values of $h_K^2+h_K'^2$ at the endpoints. Two more derivatives of this identity, together with derivative formulas for the normal angles of $x^\mp$ (Lemma~\ref{lem:endpoint}), give the tame bound of Theorem~\ref{thm:tame}.
```

**O9 (title; two places).** Reorder so that the title cannot be misread as "rigidity in C³ and C²".

O9a, Old:
```
uniform local rigidity in \texorpdfstring{$C^3$}{C3} and \texorpdfstring{$C^2$}{C2} limits as the density tends to one half}
```
O9a, New:
```
\texorpdfstring{$C^2$}{C2} limits as the density tends to one half, and uniform local rigidity in \texorpdfstring{$C^3$}{C3}}
```
O9b, Old:
```
uniform local rigidity in C\textthreesuperior{} and C\texttwosuperior{} limits as the density tends to one half},
```
O9b, New:
```
C\texttwosuperior{} limits as the density tends to one half, and uniform local rigidity in C\textthreesuperior{}},
```

## For the coordinator

1. **Verdict.** PASS WITH FIXES. The six required fixes (R1–R6) are all minor. None changes a main statement or a constant used in a proof. R3 concerns the verification record, not the mathematics.
2. **Fourth-pass lemmas.** The fifth-pass section of `AUDIT.md` calls fourth-pass Lemmas D.2–D.4 "verified". The paper marks them (Lemmas 6.1–6.3) (†), because the fourth-pass blind did not address them.
   - Theorem 1.9 depends on Lemma 6.2(b) and (d) (D.3) and on the bounds from the proof of Lemma 6.4. Both fifth-pass checks of Proposition 7.8 used them as proved.
   - Consider recording this dependency in the ledger, as R3 does in the paper. An independent re-check of Lemma 6.2 would remove it, but it is not needed for this version if R3 is applied.
3. **K₄ in `AUDIT.md`.** `AUDIT.md` records "K₄ ≤ 2.0620", but the blind script's certified upper bound is 2.062015 (R6). C_N ≤ 4.0788 is unaffected.
4. **κ-sensitivity printout.** The κ-sensitivity lower bounds in `constants_E_output.txt` (γ_u at κ = 0.02, …, 0.08) are printed to four digits. The paper rounded two of them up (R5). No proof uses them.
5. **Blind γ_u.** `constants_blind_E.py` prints the lower endpoint of γ_u with `%.4e`, which rounds to nearest, giving 1.0970e-06. So the output alone does not show that the printed "γ_u = 1.097·10⁻⁶" (end of §7.6, a (†) remark) is a lower bound; it only shows γ_u ≥ 1.09695·10⁻⁶. This is harmless. If a guaranteed lower bound is wanted, "≥ 1.09·10⁻⁶" follows from the existing output without a rerun.
6. **Level-2 independence.** Besides the one-line strategy, the level-2 blind (E2) also read the paper's Remark 8.7, whose last sentence sketches the version-4 route to (T2b). This is part of the paper, and §1.9 already calls the level-2 check "less independent". Mentioning Remark 8.7 there is optional.
7. **Rebuild after fixes.** The working-tree `main.pdf` is reproducible byte for byte with `SOURCE_DATE_EPOCH=1796909400 FORCE_SOURCE_DATE=1`. After applying the fixes, rebuild the PDF. I checked that the fully patched source (all required and optional fixes) builds cleanly in 46 pages.
8. **URLs.** The only URLs are the 7 DOI links, unchanged from version 4.

## Scripts of this audit (`code_audit2_v5/`)

- `rerun_v5_scripts.sh`: fresh `/tmp` copy, one thread, `cmp` against the stored outputs, md5s and sizes.
- `build_v5.sh [dir]`: four `pdflatex` passes and all the log and PDF checks of section 5. With `EPOCH=1` it does the reproducible build and the md5 comparison.
- `check_old_strings.py [--apply OUT]`: checks the counts of the Old and New strings of every fix above. With `--apply` it writes the fully patched copy used for the test build.

---

## Confirmation of revision 1

**Result: PASS.** I checked revision 1: commit `ebe367cb`, `main.tex` md5 `867f75fbdd2441e1a88525390ec90663`, and working-tree `main.pdf` md5 `1b1ebb3a7959f6dca3741f74cbb75a57` (46 pages). The working-tree `main.tex` is identical to the committed one. I ran no git write command and edited only this report; the checks ran in `/tmp/a2v5_conf`.

**(a) My fixes are in place.** I took my eight exact replacements from `code_audit2_v5/check_old_strings.py`: R1, R2, R3, R4a, R4b, R5, R6a and R6b.
- Each Old string occurs once in the audited file (`d4888138…`, commit `2d735da3`) and not at all in revision 1.
- Each New string occurs exactly once in revision 1.
- For R5 the other auditor's shorter Old string gives the same result: only 4.5·10⁻⁸ → 4.4·10⁻⁸ and 1.8·10⁻⁷ → 1.7·10⁻⁷ change on that line.

**(b) The other changes are correct.** After applying my eight replacements to the audited file, it differs from revision 1 only on lines 174, 222 and 1594.
- *Line 174, §1.3 outline.* "for $\lambda\le\sin(\kappa/16)$ and" is inserted before "on the frequencies above $\kappa/\lambda$". After "Proposition 5.12 applies", the text "; for $\lambda>\sin(\kappa/16)$, Proposition 6.8 applies directly" is added. This is correct: Proposition 7.5 needs λ ≤ sin(κ/16). For λ₁ < λ ≤ 2/5, the proof of Theorem 1.9(a) uses d₃ ≤ γ_u ≤ Γ₃λ₁ < Γ₃λ and then Proposition 6.8 directly.
- *Line 222, §1.9.* The hint is now quoted as "Neumann series plus Bohr–Favard above |k|β₀ = 3; on the band, the classes k ≡ 0, 2 (mod 4), Poisson summation and the Carlson inequality".
  - This is the constructor's one-line strategy, word for word, from item 3 of `constructor_E.md`, except that the quotation stops before the formula for Carlson's inequality.
  - `blind_reconstruction_E2.md` confirms that it was given "the constructor's one-line strategy".
- *Line 1594, Remark 7.6(iii).* The shorter quotation is replaced by "which was given the one-line strategy of the write-up as a hint". This is consistent with §1.9.

**(c) Nothing else changed.**
- The remaining differences in `main.tex` are exactly the three lines above.
- In the paper folder, `2d735da3..ebe367cb` changes only `main.tex`, `STATUS.md`, the two v5 audit reports and the two audit-code folders. The new section "Version 5, revision 1" in `STATUS.md` describes the revision accurately.
- `code/` is unchanged.
- Apart from this report, the working tree differs from `ebe367cb` only in the held-back `main.pdf`.

**(d) The build is clean and matches the working-tree PDF.**
- I ran `build_v5.sh /tmp/a2v5_conf/build` on revision 1. All four `pdflatex` passes exit with status 0.
- The log has 0 errors, 0 warnings, 0 undefined references, 0 overfull and 0 underfull boxes, and 0 rerun requests. The PDF has no "??".
- The PDF has 46 pages and the Author field "Curated by Paata Ivanisvili". The acknowledgment occurs once in `main.tex` and once in the PDF text.
- Its `pdftotext` output, both plain and `-layout`, is identical to that of the working-tree `main.pdf`.
- With `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1` the build is byte-identical to the working-tree `main.pdf` (md5 `1b1ebb3a…`). This epoch is the PDF's own date, `D:20261209044000Z`. It replaces, for revision 1, the epoch given in item 7 of "For the coordinator".
