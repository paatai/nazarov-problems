# Paper audit 1, version 4 — paper/flotation-homothety (N123)

Auditor: paper auditor 1 (version 4). 2026-12-10, 11:42–12:05 UTC. At most two cores used; no git write command run.

Files audited:
- `main.tex`, md5 21a9479bf3dfbb3d61e4827e45dfe361 (commit 2b3f58b0);
- `main.pdf`, md5 fcd99a9bac240cb8d342745ec52d3221 (working tree, 36 pp.);
- `STATUS.md`, section "Version 4";
- `code/`.

Fourth-pass sources read: `targets/flotation-homothety/AUDIT.md` (the fourth pass and its verdict), `audit_hostile_D.md`,
`blind_statements_D.md` and `blind_reconstruction_D.md`; the md5s of these files and of `constructor_D.md` match STATUS.
`constructor_D.md` was not read in detail. `constructor_E.md`, `AUDIT_paper_2_v4.md` and `code_audit2_v4/` were not
opened.

My scripts are in `code_audit1_v4/`:
- `audit_constants_v4.py`: my own interval arithmetic (mpmath `iv`, 50 digits, outward rounding); imports nothing from
  `code/` or the target code folders. Output in `audit_constants_v4_output.txt`: **55 checks, 0 failed**.
- `check_fixes_v4.py`: checks that every Old string below occurs exactly once in `main.tex`, and writes a patched copy to
  /tmp (never to `main.tex`). Output in `check_fixes_v4_output.txt`.

## Verdict: PASS WITH FIXES

The mathematics of version 4 is correct and complete as stated. I found no error in Theorem 1.8, Section 6, Problem 7.6
or Remark 7.7. I re-enclosed with my own interval code every constant of Section 6 and every threshold in the proof of
Theorem 1.8, for both values of λ₀, and they all hold.

Checks 4–6 also pass:
- the five new scripts reproduce their stored outputs byte for byte;
- the md5s and sizes in `code/` match `STATUS.md`;
- the build is clean and reproduces `main.pdf` byte for byte;
- the writing rule is satisfied;
- the new bibliography entry [Sh] is correct (verified against its DOI metadata).

Three **minor** required fixes concern presentation and attribution only. No statement or proof changes.
1. The rounding convention: the "unrounded enclosures" caveat applies to ξ₃′ for λ₀ = ½ and to Table 2, not only to ξ₃′
   for λ₀ = 2/5.
2. The §1.8 description of the blind reconstruction omits two statements that the blind saw.
3. A missing (†) marker and a misplaced one in the paragraph after Problem 7.6.

## Required fixes (all minor)

All six Old strings occur exactly once in `main.tex` (`check_fixes_v4.py`: "Old occurs 1 time(s)" for each). The
patched copy compiles in four passes with 0 errors, 0 warnings, no overfull or underfull boxes and no "??"; it has 37
pages instead of 36.

**Fix 1 (minor): the rounding convention, for both values of λ₀ and for Table 2.**

Lemma 6.4 says that ξ₃′ ≤ 15.9295 is computed from the unrounded enclosures, but only for λ₀ = 2/5. The same holds,
unflagged, for λ₀ = ½. From the rounded bounds, 7.0782 + 1.9090 + 16.2878/S₋ = 27.98858... > 27.9884, while my
closed-form enclosure is 27.4525.

Likewise, recomputing the Table 2 chain from the rounded printed entries exceeds nine printed entries in the last digit:
- λ₀ = 2/5, Lemma 6.4 column: A₁′ 10.23715 > 10.2369, E₁′ 1.784271 > 1.7842, A₂′ 5.279231 > 5.2792,
  A₃′ 8.803699 > 8.8036, A₄′ 12.871864 > 12.8717, C_A′ 100.751363 > 100.75;
- λ₀ = 2/5, Lemma 6.5 column: A₁′ 5.885348 > 5.8850, A₃′ 5.646421 > 5.6462, A₄′ 9.240119 > 9.2399;
- λ₀ = ½: E₁′ 2.195429 > 2.1954, A₃′ 15.421716 > 15.4217.

Every entry is a true bound for the constant as defined (see check 2). Γ₃, γ₃ and γ₂ are unaffected; for instance,
100.7514 · 2.58·10⁻⁴ = 0.025994 < 0.026. Still, a reader who recomputes Table 2 from its own entries should be warned.

1a. In Lemma 6.4 (Computer-assisted part):

Old:
```latex
and $\xi_3'\le15.9295$ (computed from the unrounded enclosures); for $\lambda_0=\frac12$ it gives $7.0782$, $1.9090$, $16.2878$ and $\xi_3'\le27.9884$.
```
New:
```latex
and $\xi_3'\le15.9295$; for $\lambda_0=\frac12$ it gives $7.0782$, $1.9090$, $16.2878$ and $\xi_3'\le27.9884$. Both bounds for $\xi_3'$ are computed from the unrounded enclosures; computed from the rounded bounds, they would exceed the printed values in the last digit.
```

1b. In the caption of Table 2:

Old:
```latex
with $\eta_0=\frac1{100}$; upper bounds are rounded up.
```
New:
```latex
with $\eta_0=\frac1{100}$; upper bounds are rounded up. Each entry is computed from the unrounded enclosures of the constants it depends on, so recomputing an entry from the rounded entries can exceed it in the last digit (for instance $C_A'\le100.7514$ for $\lambda_0=\frac25$); this does not change $\Gamma_3$, $\gamma_3$ or $\gamma_2$.
```

**Fix 2 (minor): what the blind reconstruction saw (§1.8).**

The sheet `blind_statements_D.md` gave the blind two statements that §1.8 does not mention:
- R2 includes "The order λ cannot be improved to λ²", which is the content of Proposition 6.6;
- R3 includes the normalised form "f ∈ C³, (N), ‖f‖_{C³} ≤ 2.58·10⁻⁴·λ and λ ≤ 2/5 force K = B", which is
  Proposition 6.8 for λ₀ = 2/5.

As written, the bullet suggests that the blind found Proposition 6.6 and the normalised Proposition 6.8 without being
told them. The fix also matches the sentence "Hence … Proposition 6.8 for λ₀ = 2/5 with Γ₃ = 2.58·10⁻⁴ … were checked by
both verifications".

Old:
```latex
of Lemma~\ref{lem:E3} with the constants $1.635$ and $1.703$, and of the fact that
```
New:
```latex
of Lemma~\ref{lem:E3} with the constants $1.635$ and $1.703$ and the claim that its order $\lambda$ cannot be improved to $\lambda^2$, of Proposition~\ref{prop:rig3} for $\lambda_0=\frac25$ with $\Gamma_3=2.58\cdot10^{-4}$, and of the fact that
```

**Fix 3 (minor): markers in the paragraph after Problem 7.6.**

§1.7 says: "A marker applies to the item, sentence or statement that it begins". In the paragraph after Problem 7.6:
- The sentence "For Φ₀ in place of Φ_λ the corresponding remainder is not tame in C³ …" is fourth-pass material. It
  comes from the hostile audit's fix m1 and was not seen by the blind. It carries no marker, whereas the parallel
  statement after Lemma 6.9 ("its diagonal part … is the quadratic part of Φ₀(1+f)") and the other half of m1 (F ∈ C³,
  after Lemma 6.1) are both marked (†).
- The (†) of the next sentence stands in the middle of the sentence, after "Problem 7.6", so by the stated convention it
  would apply to "this does not prove the bound in the supremum norm".

The statement itself is correct: I checked it (see check 1, m1).

3a. Old:
```latex
For $\Phi_0$ in place of $\Phi_\lambda$ the corresponding remainder is not tame in $C^3$,
```
New:
```latex
\onepass\ For $\Phi_0$ in place of $\Phi_\lambda$ the corresponding remainder is not tame in $C^3$,
```
3b. Old:
```latex
(f'f'''')(\cdot+\frac\pi2)$. At $\lambda>0$ the symbol
```
New:
```latex
(f'f'''')(\cdot+\frac\pi2)$. \onepass\ At $\lambda>0$ the symbol
```
3c. Old:
```latex
by the right-hand side of Problem~\ref{prob:tame} \onepass; this does not prove
```
New:
```latex
by the right-hand side of Problem~\ref{prob:tame}; this does not prove
```

## Optional suggestions (not required)

1. The hypothesis d₃ ≤ η₀ is not used in Lemma 6.3 or for (E3′) in Lemma 6.4; it enters only through the bound for 𝔅′ in
   (E4′). Harmless.
2. §1.8, hostile bullet: "eight minor corrections, all applied here" could read "eight minor corrections, all applied
   here (two of them in corrected form, see STATUS)". As written, it is accurate: it lists only what was applied.
3. §1.8: "so the reason for the λ-average in Problem 7.6 is tameness and not regularity" is cryptic. Possible wording:
   "so Problem 7.6 is posed for Φ_λ with λ > 0, rather than for Φ₀, because of tameness and not regularity".
4. In the caption of Table 2, the two (†) markers stand at the ends of sentences that already name the single
   verification ("computed only by the blind reconstruction", "checked only by the hostile audit"). They could be moved
   to the beginnings of these sentences, for uniformity with the convention of §1.7.

## For the coordinator

1. **STATUS misquotes m1.** It says the hostile's text has the quadratic part "only C¹". In fact the hostile
   (`audit_hostile_D.md`, ll. 74–79) says the *linearisation* L₀f = f + (f + f″)(·+π/2) is only C¹. Both the formula and
   that claim are wrong: L₀f = f + f(·+π/2) by Lemma 5.4(c), which is C³. The hostile's statement about the quadratic
   part (its third derivative contains f′f⁗) is right and was used. The paper is correct; only the STATUS wording is off.
2. **The λ₀ = ½ case of flagged item 2 is not flagged.** ξ₃′ ≤ 27.9884 needs the unrounded enclosures (Fix 1a). From
   27.9884, C′_E4 ≤ 3.16339999699 ≤ 3.1634 holds, with margin 3·10⁻⁹; the true values are ξ₃′ ≤ 27.4525 and
   C′_E4 ≤ 3.1169.
3. **Table 2 convention.** Entries come from unrounded enclosures, not from the rounded entries above them (Fix 1b).
4. **The blind's own printed bounds.** The write-up `blind_reconstruction_D.md` prints λ-bounds "< 0.34915" (l. 317) and
   "< 0.35017" (l. 341) and "≤ 0.025317" (l. 344). These are rounded to nearest and marginally false: the true values are
   0.3491524, 0.3501706 and 0.02531796. They are three of the six bounds the writer loosened (flagged item 3). The
   paper's values 0.34916, 0.35018 and 0.025318 are correct.
5. **PDF commit.** At commit 2b3f58b0 (and at HEAD dd8b3f35), the committed `main.pdf` is still the version-3 PDF
   (27 pp., md5 dda3b16f1dc5921607d0362f96b3a06b), as the commit message says ("PDF held back"). The audited 36-page PDF,
   md5 fcd99a9b…, exists only in the working tree. After the fixes the PDF has 37 pages, so "36 pp." in STATUS and in the
   commit message will need updating.
6. **STATUS marker table.** It has no row for the "not tame" sentence after Problem 7.6 (Fix 3).
7. **Flagged item 4** (Proposition 6.8 at λ₀ = ½ counted as hostile-only) is honest and conservative:
   c₀′/123.18 ≥ 1.764·10⁻⁴ ≥ 1.244·10⁻⁴ (my enclosure 1.76409·10⁻⁴).

## Check 1: Theorem 1.8 and Section 6, line by line

I read Section 6 (ll. 1072–1402), Problem 7.6 with the paragraph after it, and Remark 7.7, and re-derived every step by
hand. Pass attribution follows the §1.8 summary and the STATUS marker table; I checked both against the fourth-pass
sources.

**Lemma 6.1 (chord identities; (†), hostile only).**
- (i): ∂_u b = −cot(β₊ − θ) and ∂_θ b = −b ∂_u b − u, from the implicit function theorem on ⟨x(β), e(θ)⟩ = u.
- (ii) ∂_θ ℓ = −∂_u 𝒢 and (iii) ∂_θ 𝒢 = −∂_u ℋ − uℓ, by differentiating the chord integrals and using (i).
- (iv), the midpoint form of Φ_λ′, and (v), the formula for 𝓜 = λ²𝓔_λ′: correct.

**Paragraph after Lemma 6.1.**
- The (‡) midpoint reading is correct. 𝒢(u₁) = w₁ℓ(u₁), and λx(θ) has e′-coordinate λh′. So Φ_λ′ = ½ℓ(u₁)(h′ − w₁/λ),
  and Φ_λ′ = 0 is the midpoint property.
- The (†) claim F ∈ C³ (fix m1) is correct. F′ = h′b(0) + h b(0) cot(ψ − θ), since ℓ(0) = 2b(0) by symmetry. With
  h ∈ C³, x ∈ C², and the implicit function theorem gives ψ ∈ C², because ⟨x′(β), e(θ)⟩ = −ρ_c sin(β − θ) ≠ 0.

**Lemma 6.2 (second-order identities, remainder 𝓡; (†)).** Correct.

**Lemma 6.3 (W formula, w₀; (†)).** The algebra is correct, and w₀ ≤ 2.6058 / 3.0451 (mine: 2.605717 / 3.045097).

**Lemma 6.4 ((E3′), (E4′)).** The proof is correct.
- C′_E3 ≤ 1.6348 / 2.0027 (mine: 1.634731 / 2.002639).
- The three suprema in ξ₃′ come from g = −(P₁S + 3PC)/(P³S⁵), with ∂_P g = 3P₁/(P⁴S⁴) + 6C/(P³S⁵), ∂_{P₁} g = −1/(P³S⁴)
  and ∂_α g = 4P₁C/(P³S⁵) + 3/(P²S⁴) + 15C²/(P²S⁶).
- Termwise bounds with P ≥ r₋, |P₁| ≤ η₀, S ≥ S₋, |C| ≤ C₊ give rigorous closed-form bounds below the paper's cell
  enclosures (check 2).
- Flagged item 2: ξ₃′ ≤ 15.9295 is **true** (mine 15.6356; hostile 15.6724), and the parenthetical is honest for
  λ₀ = 2/5. The same applies to λ₀ = ½ without being said (Fix 1a).
- With the printed ξ₃′ = 15.9295, C′_E4 ≤ 1.702263 ≤ 1.7023. From the sum of the rounded entries the bound is
  1.702265 ≤ 1.7023, so for λ₀ = 2/5 the bound for C′_E4 is robust.

**Lemma 6.5 (once-integrated form; blind only, (†)).** The proof is correct.
- λ₀ = 2/5: max c̃_j = 0.635647 ≤ 0.6357 and max ẽ_j = 0.976930 ≤ 0.9770.
- λ₀ = ½: 0.847629 ≤ 0.8477 and 1.742210 ≤ 1.7423.

**Proposition 6.6 (sharp order λ; blind only, (†)).** Correct. The numbers 1/(2·3.6·1.14258) = 0.121557 > 0.1215,
the n_k bound 1.333182 > 1.3331 and 0.0139175 > 0.0139 hold. The paragraph after it (the version-3 asymptotic ratios 1/π
and 2(π²/6 − 1)/π³ = 0.041600) is correct. The (†) claim that 𝓔 − Ψ₂ need not be C² is consistent with the
construction.

**Proposition 6.7 (chain A₁′ … A₄′, C_A′ = C_S A₄′).** The chain is correct. Every Table 2 entry holds for the constants
as defined (check 2). The rounded-input chain issue is Fix 1b.

**Proposition 6.8.**
- 100.75 · 2.58·10⁻⁴ = 0.0259935 < 0.026; 72.33 · 3.5·10⁻⁴ = 0.0253155 < 0.026; 174.59 · 1.244·10⁻⁴ = 0.0217190 < 0.02173.
- Γ₃λ₀ < η₀ in all three cases, so (SA) holds inside the proof.

**C_M paragraph (§6.3).**
- The normalisation constants are certified by my own implementation of eq. (normconst): C₂(0.01) = 46.4925 ≤ 46.50,
  C₃(0.01) = 122.2372 ≤ 122.24, C₂(1.9·10⁻⁵) = 41.38348 ≤ 41.384, C₃(6·10⁻⁷) = 102.77188 ≤ 102.772.
- As a control I also reproduced the version-3 value C₄(0.01) = 357.5727 ≤ 357.5728.
- I spot-checked monotonicity in η on samples in [10⁻⁹, 0.01]. The proof of monotonicity is the hostile's.

**Proof of Theorem 1.8.** The logic is complete. The chain is:
- Lemma 5.13 gives ‖f‖ ≤ C_M η ≤ Γ′;
- Proposition 2.6(b) with r = 1 − Γ′ and R = 1 + Γ′ gives λ ≤ π(R/r)²ε ≤ λ₀ and ½ − D ≤ (2/π)(R/r)²λ;
- the closing conditions then give Proposition 6.8 for M = 3, and Proposition 5.12 together with (SA) for M = 2.

Using R/r at the stated upper bound for Γ′ is legitimate, because R/r increases with Γ′. Each of the six bullets
(a), (a,†), (b), (b,†), (c, C³), (c, C²) holds: η* is admissible, the Γ′ bounds hold, and the λ-bounds and closing
chains are as in check 2.

**The six loosened bounds (flagged item 3).** The old values 0.34915, 0.35017, 0.47987, 0.025317, 6.3750·10⁻² and
5.3094·10⁻² all fail; the new values 0.34916, 0.35018, 0.47988, 0.025318, 6.3749·10⁻² and 5.3091·10⁻² all hold. My
recomputed values agree with STATUS item 3 to every printed digit: 0.3491285, 4.0519267·10⁻⁴; 0.3491524, 3.4684745·10⁻⁴;
0.3501664, 6.3749794·10⁻²; 0.3501706, 0.02531796; 0.4775786, 1.9538393·10⁻⁴; 0.4798773, 5.3091625·10⁻².

**Lemma 6.9 and the paragraph after it ((†)).**
- I re-derived 𝔟_{2,2} = m₄ through c² − 4c²x and sin 4β₀ = 4λcx.
- The λ → 0 limit is i^j + i^l + i^k jl.
- The ellipse check with factor ⅛ (fix m3) is right: h_{e^{tY}B} = 1 + t cos 2θ + t²(¾ − ¼ cos 4θ) + O(t³).
- The size bound is correct.

**Proposition 6.10 (obstruction; (†)).**
- (i)–(iii), including the matching upper bounds of (ii) (fix m4), are correct, and 2√2 · 1.11 < 3.2.
- (iv) is correctly labelled [numerical].
- The interpretation after it is labelled heuristic (fix m5).

**Problem 7.6 and the paragraph after it.**
- The "not tame" sentence is correct: d³/dθ³[f′(·+π/2)²] = 2(f′f⁗ + 3f″f‴)(·+π/2). There is no contradiction with
  Φ₀(1+f) ∈ C³, because the radial function depends on f through a composition, which loses a derivative in the
  expansion, not in the function. It lacks its marker (Fix 3).
- The coefficient-wise bound is correctly said not to give the supremum-norm bound.
- The slaving test (max ratio 0.2127 ≤ 0.213; 35 of 40 cases with round-off control) is correctly labelled [numerical].

**Remark 7.7.** The implication is correct, with γ_u ≤ η₁ (fix m6). The paper says that (T1) and (T2b) were only
sketched and that Problem 7.6 is open.

**m1: the writer is right.** By Lemma 5.4(c), L₀f = f + f(·+π/2), not f + (f + f″)(·+π/2). Only the correct part of m1
(F ∈ C³; the reason is tameness) was applied. The misquote in STATUS is coordinator item 1.

**m8: the writer is right.** See check 5.

**Pass attribution in the paper (§1.8, markers):** consistent with the sources.

| Item | Support |
|---|---|
| (a) with 3.3·10⁻⁶(½ − D) and (b) with 1.37·10⁻³(½ − D)² | both verifications (hostile re-enclosed the thresholds; blind proved 5.3·10⁻⁶ and 1.5·10⁻³) |
| (E3′), (E4′) with 1.6348/1.7023 | both |
| Proposition 6.7 (100.75) and 6.8 for λ₀ = 2/5 (2.58·10⁻⁴) | both |
| part (c), chord identities, Lemmas 6.2, 6.3, 6.9, Proposition 6.10, Remark 7.7, Proposition 6.8 at λ₀ = ½ | hostile only (†) |
| Lemma 6.5, Proposition 6.6, the better constants | blind only (†) |
| the two (‡) items | neither (I checked both) |

## Check 2: independent recomputation (`code_audit1_v4/audit_constants_v4.py`, 55 checks, 0 failed)

Upper ends of my enclosures. "Closed form" means rigorous termwise bounds, not the paper's 400-cell enclosures.

| Quantity | Paper | Mine |
|---|---|---|
| C_* (Lemma 5.6), C_S (Lemma 5.7) | 0.6069, 7.8273 | 0.60689284, 7.8272551 |
| **λ₀ = 2/5** | | |
| w₀ | 2.6058 | 2.6057165 |
| C′_E3 | 1.6348 | 1.6347307 (1.6347733 with printed w₀) |
| sup∣∂_P g∣, sup∣∂_{P₁} g∣, sup∣∂_α g∣ | 4.2245, 1.5011, 9.2884 | 4.1416614, 1.501068, 9.0963243 |
| ξ₃′ | 15.9295 | 15.6356496 (from the rounded entries: 15.9295283) |
| C′_E4 | 1.7023 | 1.6767812 |
| max c̃_j, max ẽ_j (Lemma 6.5) | 0.6357, 0.9770 | 0.6356468, 0.9769300 |
| A₁′, E₁′, A₂′, A₃′, A₄′, C_A′ (Lemma 6.4 column) | 10.2369, 1.7842, 5.2792, 8.8036, 12.8717, 100.75 | 10.084035, 1.7841958, 5.2791517, 8.7138757, 12.768542, 99.942633 |
| the same (Lemma 6.5 column) | 5.8850, 0.7018, 4.1380, 5.6462, 9.2399, 72.33 | 5.8849285, 0.7017369, 4.1379172, 5.6461421, 9.2397987, 72.322262 |
| **λ₀ = ½** | | |
| w₀ | 3.0451 | 3.0450971 |
| C′_E3 | 2.0027 | 2.0026393 (2.0026407 with printed w₀) |
| the three suprema | 7.0782, 1.9090, 16.2878 | 6.9390899, 1.908911, 15.947616 |
| ξ₃′ | 27.9884 | 27.452526 (from the rounded entries: 27.988584) |
| C′_E4 | 3.1634 | 3.1169306 |
| max c̃_j, max ẽ_j | 0.8477, 1.7423 | 0.8476294, 1.7422098 |
| A₁′, E₁′, A₂′, A₃′, A₄′, C_A′ (Lemma 6.4 column) | 19.0321, 2.1954, 8.0328, 15.4217, 22.3043, 174.59 | 18.753236, 2.1953632, 8.0327270, 15.258188, 22.116165, 173.10886 |
| C_A′ (Lemma 6.5 constants; §1.8) | 123.18 | 123.17141 |
| **Normalisation and Theorem 1.8** | | |
| C₂(0.01), C₃(0.01), C₂(1.9·10⁻⁵), C₃(6·10⁻⁷) | 46.50, 122.24, 41.384, 102.772 | 46.492545, 122.23718, 41.383476, 102.77188 |
| Γ′: (a), (a,†), (b), (b,†), (c,C³), (c,C²) | 4.49e-5, 6.2e-5, 7.87e-4, 7.9e-4, 2.96e-5, 1.23e-3 | 4.482133e-5, 6.052129e-5, 7.864815e-4, 7.663704e-4, 2.954296e-5, 1.224743e-3 |
| π(R/r)²ε, same order | 0.34913, 0.34916, 0.35017, 0.35018, 0.47758, 0.47988 | 0.3491285, 0.3491524, 0.3501664, 0.3501706, 0.4775786, 0.4798773 |
| closing: C₃γ (a) / right side | 4.0340e-4 / 4.0519e-4 | 4.03392e-4 / 4.0519267e-4 |
| (a,†): C₃γ(2/π)(R/r)² | 3.4685e-4 < 3.5e-4 | 3.4684745e-4 |
| (b): C₂γ / right side | 6.3705e-2 / 6.3749e-2 | 6.3705e-2 (exact) / 6.3749794e-2 |
| (b,†): C₂γ(4/π²)(R/r)⁴ | 0.025318 < 0.026 | 0.02531796 |
| (c,C³): C₃γ / right side | 1.9437e-4 / 1.9538e-4 | 1.943616e-4 / 1.9538393e-4 |
| (c,C²): C₂γ / right side | 5.3010e-2 / 5.3091e-2 | 5.301e-2 (exact) / 5.3091625e-2 |

The script also certifies:
- C_*: γ₀ bracketed and certified with `iv.cos`;
- Table 1's ξ₀, ξ₁, C_E2 and M₄^B for both λ₀;
- the Proposition 6.8 products and flagged item 4;
- the numbers of Proposition 6.6, and 2√2 · 1.11 < 3.2 in Proposition 6.10(i).

"Record" lines document the rounded-input recomputations of Fix 1.

## Check 3: scope and honesty

- **Abstract (l. 58).** It states the C³ and C² radii with "explicit neighbourhoods that shrink as D → ½". It says that
  "At each fixed D such local rigidity is known qualitatively from the theorem of Alfonseca et al.; what is new is the
  explicit size of the neighbourhoods". It notes the loss of one factor λ "which we show cannot be avoided in these
  estimates" (correctly limited to the estimates), and that the tame estimate "remains open". Its last sentence lists the
  non-shrinking case below C⁴ as open. Accurate.
- **§1.3.** The paragraph after Theorem 1.8 (l. 165) says the same. "The radius in (a) is larger than that in (b) when
  ½ − D < 3.3·10⁻⁶/(1.37·10⁻³)" is correct and meaningful, since d₂ ≤ d₃.
- **§1.5 (l. 182).** "Theorem 1.8 is an incremental result … new, as far as we can tell, are the explicit neighbourhoods
  and their dependence on ½ − D, and Theorem 1.8(b) is a direct consequence of Proposition 5.12" (fix m7). The novelty
  claims are hedged ("as far as we can tell").
- **§1.6.** The scope is correct. The numerical items of Section 6 and Problem 7.6 are declared evidence only.
- **§1.7.** The account of the four passes is accurate. "The first three versions of this paper were also read by two
  independent auditors each" is accurate; version 4 is not claimed to be audited.
- **§1.8.** Accurate, except for the omission in Fix 2. The concluding paragraph ("Uniform C³ rigidity remains conditional
  on the tame estimate of Problem 7.6 (Remark 7.7)"; "Theorem 1.8 is incremental") is honest.
- **Markers.**
  - (†) begins its item at ll. 159, 160, 161, 1084, 1104, 1107, 1151, 1170, 1201, 1247, 1258, 1267, 1279, 1286,
    1298–1302, 1334, 1364, 1369 and 1485, consistent with the STATUS marker table.
  - (‡) at ll. 182 and 1104.
  - [numerical] at ll. 1378 and 1482.
  - The only defects: the missing (†) and the mid-sentence (†) at l. 1482 (Fix 3), and the two end-of-sentence (†) in
    the Table 2 caption (optional 4).

## Check 4: code

- **md5s and sizes.** All twelve files listed in STATUS match exactly: the five new scripts, their five outputs,
  `README.md` and `nb.py`. The largest file in `code/` is 16 204 bytes, and no file in `paper/flotation-homothety/` is
  above 1 MB (`main.pdf` is 734 022 bytes).
- **Reruns.** I copied `code/` to `/tmp/audit1v4_rerun/code` and ran each script there with every thread variable set to
  1 (OMP, OPENBLAS, MKL, NUMEXPR, VECLIB), pinned with `taskset -c 1`, under `timeout 900`. Every script exited 0 with
  empty stderr and rewrote its own `*_output.txt` (new timestamps). Each new output file, and each stdout, is
  **byte-identical** to the stored output:

| Script | Time | Result |
|---|---|---|
| `constants_D.py` | ≈0.3 s | "all checks passed" |
| `intervals_D.py` | ≈6 s | "all independent checks passed: True" |
| `constants_interval.py` | ≈0.8 s | 23 [OK], 0 FAIL |
| `bilinear_D.py` | ≈0.3 s | numerical only |
| `slaving_D.py` | ≈28 s | numerical only |

  The total of about 36 s matches §6.5 and STATUS.

## Check 5: bibliography

- **[Sh]** V. Shaw, *On the homothety conjecture for the body of buoyancy in the Euclidean plane*, recorded lecture
  (2026), doi:10.14288/1.0452427. I resolved the DOI through doi.org (CSL-JSON) and the DataCite API:
  - creator "Shaw, Vincent";
  - title "On the Homothety Conjecture for the Body of Buoyancy in the Euclidean Plane";
  - publisher Banff International Research Station for Mathematical Innovation and Discovery; year 2026;
  - resource type Audiovisual / MovingImage.

  So it is a **recorded lecture**, as the paper says, and the hostile's "thesis" (m8) is wrong. The paper's (‡) sentence
  in §1.5 matches the abstract in the metadata exactly: δ ∈ (0, ½|K|), ε(δ) > 0, (1 − ε)B ⊂ K ⊂ (1 + ε)B, a body of
  buoyancy homothetic to K implies an ellipse. It is correctly described as concerning the body of buoyancy, not that of
  flotation. Optionally, the entry could name the publisher (Banff International Research Station).
- **[RMS].** The only change is that the version-3 `\url{…spectrum.library.concordia.ca…}` is replaced by "eprint
  997132". "Spectrum Research Repository, Concordia University" remains as a bibliographic locator. It is not an
  affiliation, and it is unchanged from the audited version 3.
- No other entry changed; there are 17 entries, as STATUS says. The only link targets are seven doi.org `\href`s, printed as "doi:…";
  no URL is printed.

## Check 6: build

I ran four passes of `pdflatex -interaction=nonstopmode` in `/tmp/audit1v4_build`, with SOURCE_DATE_EPOCH=1796902620
and FORCE_SOURCE_DATE=1. All four exited 0.
- **Identical output.** The PDF is **byte-identical** to the working-tree `main.pdf` (md5 fcd99a9b…, 36 pages).
- **Final log.** 0 errors (`^!`), 0 warnings (the only hit for "warning" is the package name `infwarerr`), 0 overfull or
  underfull boxes, nothing undefined, and no rerun request (`rerunfilecheck`: "main.out has not changed"). Pass 2 had one
  warning and passes 3–4 had none.
- **No "??".** `pdftotext` finds no "??".
- **Author.** `pdfinfo` gives Author "Curated by Paata Ivanisvili", and Creator, Producer, Subject and Keywords are
  empty. The author line in the source is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
- **Acknowledgment.** "This work was done with Grok Bot and Cursor agents." occurs exactly once, in `main.tex` (l. 1497)
  and in the PDF text.
- **Writing rule.** A case-insensitive search of `main.tex` and of the PDF text found no other mention: no other company
  or product names (AI labs, their products, software names), e-mail addresses (no "@"), affiliations (no
  university/department/institute except the [RMS] repository locator) or printed URLs.
- **Patched copy.** After Fixes 1–3 (`/tmp/audit1v4_fixed`), four passes give 0 errors, 0 warnings, 0 over- or underfull
  boxes, nothing undefined and no "??"; 37 pages.

## Confirmation of revision 1

2026-12-10, 12:09–12:15 UTC. Checked against `git diff 2b3f58b0 7dad4c74 -- paper/flotation-homothety/main.tex
paper/flotation-homothety/STATUS.md`. The other auditor's files in that commit were not opened. All work was done in
/tmp; no git write was run, and only this report was edited.

Files confirmed: `main.tex` md5 a78f135889d70d07a6a28940eb13450e (working tree = commit 7dad4c74); working-tree
`main.pdf` md5 27c3f5808cfad4a59069230fea7f9b96, 37 pages.

**Verdict: PASS.**

**(a) My fixes are in place.** Each of the New strings of 1a, 1b, 2, 3a, 3b and 3c occurs exactly once in the revised
`main.tex`. The Old strings of 1a, 2, 3b and 3c no longer occur. The Old strings of 1b and 3a still occur, but only
inside their New strings, which extend them.

**(b) The other auditor's five replacements are correct and consistent with the paper.**
- **R1 (abstract) and R2 (l. 165).** Remark 7.7 has three hypotheses: (T1), (T2a) = a positive answer to Problem 7.6,
  and (T2b). It says "its hypotheses (T1) and (T2b) were only sketched, and Problem 7.6 is open". So "an open tame
  estimate … together with two further estimates that were only sketched" in R1, and "which we could not prove, together
  with two further estimates that were only sketched" in R2, describe the conditional route exactly. (T1) and (T2b) are
  indeed estimates.
- **R3 (end of §1.8).** "conditional on the tame estimate of Problem 7.6 and on the hypotheses (T1) and (T2b) of
  Remark 7.7, which were only sketched" is accurate.
- **R4 (l. 165) and R5 (opening of Section 6).** In §6.4, the paragraph before Proposition 6.10 says that "at the
  quadratic level" the output of Proposition 6.7 (d₃ ≤ γ, d₂ ≲ λd₃) allows a response of relative size γ/λ. The
  paragraph after it is labelled "Heuristic interpretation (not proved)" and concludes that a uniform C³ or C² result
  "has to use the equation at the frequencies |k| ≳ 1/λ". R4 ("an obstruction at the quadratic level which indicates,
  heuristically") and R5 ("an obstruction, at the quadratic level, to obtaining a uniform C³ result by estimating the
  remainder through the output of the expansion step alone") match this. They are more accurate than the old "shows
  that …" and "shows that … cannot be obtained".
- **No stale wording elsewhere.** I searched for "cannot be obtained", "must/has to use the equation", "tame estimate",
  "remains open", "conditional on", "only sketched" and every reference to §6.4, Problem 7.6 and Remark 7.7. No other
  passage keeps the stronger wording. For example, Remark 7.5 (l. 1469) says "we could not prove it (Remark 7.7)", and
  §1.6 says the question "is open".
- **Location (cosmetic).** STATUS and the request place R2 and R4 in "§1.4". Line 165 is the paragraph after Theorem 1.8,
  in §1.3 (Main results); §1.4 starts at l. 167. Only the STATUS description is affected; the replacements are where
  they belong.

**(c) Nothing else changed in `main.tex`.** Applying the eleven replacements as exact strings to the audited source
(md5 21a9479b…), in order 1a, 1b, 2, 3a, 3b, 3c, R1–R5, gives a file byte-identical to the revised `main.tex`
(md5 a78f1358…). Each Old string occurred exactly once when applied. The line count is unchanged (1558).

**STATUS.** The m1 description now says that the hostile called the *linearisation* "only C¹", and that its remark on
the quadratic part (f′f⁗) is right and was used. Correct.

**(d) Build.** Fresh copy in `/tmp/audit1v4_conf/build`: four `pdflatex -interaction=nonstopmode` passes with
SOURCE_DATE_EPOCH=1796791200 (the working-tree PDF's creation date) and FORCE_SOURCE_DATE=1. All four exited 0.
- **Output.** 37 pages. The PDF is byte-identical to the working-tree `main.pdf` (md5 27c3f580…), and the `pdftotext`
  outputs are identical.
- **Final log.** 0 errors, 0 warnings, 0 overfull or underfull boxes, nothing undefined, and no rerun request
  ("main.out has not changed").
- **Text.** No "??".
- **Writing rule.** Author "Curated by Paata Ivanisvili". The acknowledgment occurs exactly once, in the source and in
  the PDF. The search for other names, e-mail addresses, affiliations and URLs gives the same result as for the audited
  version: only the acknowledgment, the [RMS] repository locator, and the seven doi.org links printed as "doi:…".
