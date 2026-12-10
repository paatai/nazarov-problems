# Paper audit 1, version 2: `paper/busemann-petty-5/`

Paper Auditor 1 for version 2, working independently and adversarially. I did not open the other auditor's report
(`AUDIT_paper_2_v2.md`) or scratch folder (`code_audit2_v2/`); both appeared in the folder while I worked. Date:
2026-12-10 (UTC), from 07:36 to 08:45.

- **Audited files.** `main.tex`, md5 `d78577e08b2bade4102091f9a07f11a4`: 876 lines, identical to the copy in commit
  `dc6bb2cf`, confirmed at the start and at the end. The working-tree `main.pdf`, md5
  `9a99b874fb11c6ff9ea273e2f2ab295e`, 25 pages: confirmed, not committed (the committed PDF is version 1), and neither
  overwritten nor deleted.
- **Read.** `main.tex` (all 876 lines, and §5 twice); `STATUS.md` (Version 2 section and its rerun table); version 1
  (revision 3, `main.tex` md5 `471cf8a6421ac0978aec0d906917375f`, from commit `02ff9dc7`) together with its audits
  `AUDIT_paper_1.md` and `AUDIT_paper_2.md`, and the full diff from version 1 to version 2. In
  `targets/busemann-petty-5-8/`: `AUDIT.md` (the coordinator's verdict, second pass), `NOTE.md`, `constructor_B.md`,
  `audit_hostile_B.md` (F1–F11), `blind_statements_B.md`, `blind_reconstruction_B.md`, and the code in `code_B/`,
  `code_hostile_B/` and `code_blind_B/`. The scripts in `paper/busemann-petty-5/code/`. The literature is listed in §5;
  sources were kept in `/tmp` only.
- **Scratch.** My scripts and outputs are in `paper/busemann-petty-5/code_audit1_v2/` (list in §11). Reruns and builds
  were done from copies in fresh directories under `/tmp`.
- I made no repository writes (no staging, commits or pushes). I edited nothing except this report and
  `code_audit1_v2/`; `main.tex`, `main.pdf`, `STATUS.md`, `code/` and `targets/` are untouched.

## Verdict: PASS WITH FIXES

**Mathematics.** Every statement and proof of the new §5 is correct, and so are the changed version 1 passages and
the endpoint, jet, Radon and root arguments. I checked them line by line (§2).

- **The ‡ step.** The smoothness step marked ‡ in the proof of Theorem 5.14 (l. 622), which nobody had checked, is
  correct and complete. Its one implicit step is a standard fact: the analytic arc h**n** + h′**n**′ fills a
  neighbourhood of (R,0) in ∂M. Spelling it out is optional suggestion O3.
- **The Perron chain.** The chain through [CL55, Chapter 13, Theorems 4.1, 4.3 and 4.5] is applied correctly, with
  every hypothesis checked in the text.
- **No fatal or serious error.** Nothing changes the statement of a theorem, apart from the labelling of the cases
  124 ≤ n ≤ 130.

**The scope n ≤ 130 (§3).** The cases 124 ≤ n ≤ 130 rest on one verification pass, the blind reconstruction, plus the
writer's rerun of the hostile audit's program. The paper's own convention (l. 176) marks such statements †, but
Theorem E(d) and Theorem 5.23 state n ≤ 130 unmarked. The paper must therefore state n ≤ 122 unmarked and
124 ≤ n ≤ 130 with † (R1–R3).

- n ≤ 130 may stay as the headline.
- The root facts themselves are not in doubt. My own exact computation (§4.3) confirms them for every k ≤ 64, with
  code independent of both passes and a count formula that neither pass used.

**Required fixes (R1–R7, all small):**
- R1–R3 put the † on 124 ≤ n ≤ 130.
- R4 restricts an unsupported "for k ≥ 12" (true for every k, but the paper's support stops at k = 64).
- R5 corrects a misapplied citation of Theorem C(d) (its hypothesis is a real-analytic radial function, not a
  real-analytic h).
- R6 removes an unproved assertion that analyticity does not reduce the free parameters.
- R7 corrects "Part (a) contains Theorem C(b)".

All seven Old texts occur exactly once. The fixed copy builds cleanly (§8, `check_fixes_audit1.txt`).

**Numerics.**
- All 19 outputs of the 13 second-pass scripts were rerun single-threaded from copies in `/tmp`, with the arguments
  listed in §8 of the paper. All 19 reproduce the stored files byte for byte: the 18 outputs of the passes and the
  writer's `roots_check_k64.txt`.
- Every number quoted in §6.7, in Remark 5.24 and after Theorem 5.10 agrees with the outputs.
- My three independent programs (§4.3) are:
  - the root data of Q_k for k ≤ 64, computed exactly with code independent of the passes;
  - the n = 6 jet example, recomputed from scratch;
  - (BP5) tested in ℝⁿ by direct slicing, without the paper's reduction. This reproduces the Radon body's six
    violations 0.0374, …, 0.1249 to four digits, and gives ellipsoid residuals of 10⁻¹⁵.

**Build and formalities.** A fresh build with four passes gives 25 pages, with no warnings, no undefined references,
no overfull or underfull boxes and no "??". Its text is identical to that of the working-tree PDF. The author line
and the PDF author field are exactly "Curated by Paata Ivanisvili". The acknowledgment is the required acknowledgment
sentence: it is byte-identical to version 1 and to the line in all 96 papers. There are no other company, product or
tool names, no e-mails and no affiliations.

## 1. Method

I read the diff from version 1 to version 2 hunk by hunk, then the whole of version 2, then §5 a second time with the
record open. The record means the constructor's statements, the hostile audit's findings F1–F11, the blind
reconstruction, and the coordinator's verdict.

- **Proofs.** I re-derived every computation in §5 by hand, and the decisive ones also in code.
- **Literature.** I checked the citations against the sources I could obtain (§5).
- **Reruns.** I reran every second-pass script from a copy, compared the outputs byte for byte, and matched every
  quoted number against the outputs.
- **Independent checks.** I wrote three independent checks (§4.3).
- **Build.** I built the paper from a fresh copy.
- **Fixes.** I wrote and ran a script that checks that each Old text below is unique and that the fixed paper builds
  (§8).

## 2. Mathematics

### 2.1 The Euler form (Lemma 5.3, Proposition 5.4, l. 486–506)

**Lemma 5.3.** Correct: with t = s², D_k = 2s d^k/dt^k, and d/dt(t^aF) = t^{a−1}(δ+a)F applied k times to
t^{k−1/2}W gives t^{−1/2}P_k(δ)W. The kernel consists of the polynomials in t of degree < k.

**Proposition 5.4.**
- *Forward direction.* I_k ∈ C^k(0,1] and D_kI_k = (k−1)!g, then (eq:Ik) with W = 1/H.
- *Converse.* I_k − C′s^{2k−1}/H is a polynomial in t of degree < k, and is O(t^{k−1/2}) because g is bounded and H
  is bounded below, so it vanishes.
- *Constant.* C = c_nC′ is consistent with (eq:volterra); `r1_euler` checks κ_{n−1}/c_n = N_n for k ≤ 12.
- *Angle form.* With s = sin α, δ = t d/dt = ½ tan α d/dα. Correct.

**Attribution paragraph (l. 506).** The inversion is classical. Alfonseca 2010 states it as the third display of its
§3 (eq. (8)) and credits it there to Gardner, Corollary C.2.11, which I confirmed in that source. The regularity is
[Alf10, Proposition 8], as confirmed in that source and as quoted in [AK15].

### 2.2 Endpoint expansions (Propositions 5.6, 5.8, Corollary 5.9)

**Proposition 5.6.**
- J(s) = ∫₀ˢ g(z)(s²−z²)^p dz is C¹ by Tonelli and dominated convergence, since p − 1 > −1 for n ≥ 5.
- J(1) = μ = N_nZR^{n−2}, which is (BP5) at s = 1, and J′(1) = 2pμ′ = (n−4)μ′.
- (𝒜′/𝒜)(1) = 3 − n + (n−4)μ′/μ, hence H′(1) = R − r_e.
- H(cos β) = R + H′(1)(cos β − 1) + o(β²) = R cos β + (r_e/2)β² + o(β²).
- r_e > 0, because (1−z²)^{p−1} > (1−z²)^p.
- (a)–(c) follow as written.
- For n = 6, μ = (2/3)ZR⁴, and (ellcond) becomes ∫ρ⁵ sin ψ = R²Z(2R²+Z²)/3. I re-derived this.

**Proposition 5.8.**
- y = ρz with ρ → R, and ρ² = R² + (1−Rκ_e)y² + o(y²).
- g = R^{n−1}(1 + ((n−1)/2)(1−Rκ_e)z²) + o(z²).
- ∫x²w = N_n/(n−1) gives 𝒜_n[g](s) = 𝒜_n[g](0)(1 + ½(1−Rκ_e)s²) + o(s²).
- Then h = Z cos α + (RZκ_e/2)α² + o(α²).
- The face argument and Lemma 3.10, rotated, give 1/κ_p = RZκ_e, so r_er_p = RZ and κ_e > 0.

**Corollary 5.9.** Follows.

**Attributions.** Correct: the formula is in substance [AK15, Lemma 5.2], and [AK15, Remark 5.3] makes the
qualitative observation. One nuance: the second-derivative formula is in the *proof* of that lemma, written there for
odd n; the even case is referred to [Alf10, Proposition 8]. This is optional suggestion O5.

### 2.3 Jets (Theorem 5.10, Corollary 5.11, Remark 5.12, Theorem 5.14, Remark 5.15)

**Theorem 5.10.**
- β_{k,j} = ½B(j+½, k) = (k−1)!/(2P_k(j)).
- (i)_j is the s^{2j} coefficient of (eq:Ik)/s^{2k−1}.
- (ii)_m is (euler) at s = 1 in q = 1 − s². Whitney's theorem [Whi43] makes both sides C^∞ in q.
- Pivot coefficient. δq^i = −iq^{i−1} + iq^i, so δ^k q^{m+k} has q^m-coefficient (−1)^k(m+k)!/m!, and the
  coefficient of E_{m+k} in [P_k(δ)(1/H)]_{q^m} is −(−1)^k(m+k)!/(m!R²).
- The order of solution, (i)₁..(i)_{k−1}, then (ii)_m and (i)_{m+k}, uses every relation once, and the free data are
  E₁..E_{k−1}.
- (c) follows from e₁ = ((n−1)/2)R^{n−1}(1 − R/r_e) and β_{k,1} = β_{k,0}/(n−1), which give Z + 2P₁ = RZ/r_e.

My from-scratch exact implementation (`jets_example_audit1.py`) does the formal Legendre transform at both ends and
solves the relations in this order.
- It reproduces the example exactly: E₁ = −11/50 gives E₂, E₃, E₄ = 28/625, 13077/125000, 1292511/8750000,
  r_e = 14/25 and r_p = 15/14.
- The ellipsoid's free data give E₂, E₃, E₄ = −32/625, −256/15625, −512/78125, which are the Taylor coefficients of
  √(R²+(Z²−R²)w²).
- The pivot coefficients are −2, −6, −12 for k = 2, and 3/2, 6 for k = 3 with R = 2, as Theorem 5.10(a) states.
- For k = 3 the ellipsoid's free data reproduce its E₃ and E₄.

**Corollary 5.11 (†) and Remark 5.12 (†).**
- Remark 5.12 checked: μ_{k−1} = C′((2k−1)u(1) + u′(1))/(2(k−1)). This follows from
  I_{k−1}(1) = I_k′(1)/(2(k−1)) and I_k = C′s^{2k−1}u.
- The triangularity in u^{(i)}(1) holds.
- The angle form of (eq:moments), with z = cos ψ, holds.
- μ_k = C′/R holds.
- The wording "identities missing for a proof" (l. 610) is accurate only for analytic h. For smooth h, §7 correctly
  adds the need for a Lemma F analogue. This is optional suggestion O6.

**Theorem 5.14 (†) and the ‡ step (l. 622).** I checked the step completely.
- *At the equator.* Since h is analytic, hence C², near π/2, the expansion of Proposition 5.6 forces
  (h + h″)(π/2) = r_e > 0. Indeed h(π/2 − β) = R + ½h″(π/2)β² + o(β²) and R cos β + (r_e/2)β² + o(β²) are the same
  expansion, so h″(π/2) = r_e − R.
- *Regular analytic arc.* Near π/2, the curve x(α) = h**n** + h′**n**′ is a regular analytic arc, since
  x′ = (h + h″)**n**′ ≠ 0.
- *It fills ∂M near (R,0).* Because h is C¹, each outer normal has exactly one boundary point, namely x(α). A
  nontrivial normal cone at (R,0) would make x constant on an interval, which is impossible. Normal cones are upper
  semicontinuous, so the boundary points near (R,0) have normals near the equatorial normal and lie on the arc.
- *At the pole.* So ∂M is analytic near (R,0), κ_e = 1/r_e, and Proposition 5.8 applies. Its expansion with h ∈ C²
  at 0 gives (h + h″)(0) = RZ/r_e > 0. The same argument at (0, Z) gives smoothness there.
- *Identity theorem.* H = h∘arcsin is analytic on [0,1), so it is determined by its Taylor coefficients P_j at 0.
  Theorem 5.10 determines these from the free data, giving (a).
- *Moments.* For the moment form of (a): h(arccos w) is even and analytic in w, hence analytic in q = w², so H is
  smooth at s = 1. The triangular maps between (E_j), (u^{(i)}(1)) and (μ_j) of Remark 5.12 apply.
- *(b).* Follows, since E_{R,Z} has analytic h, the same R and Z, and the free data E_j^ell.

**Ruling on the ‡ step.** It is correct and complete, up to the standard covering fact above, which the text leaves
implicit.
- Under the version 1 convention, ‡ marks text written for the paper and stays even after the paper audits verify it.
  I recommend keeping it.
- Making the covering fact explicit is optional suggestion O3. It is one clause.

**The paragraph after Theorem 5.14 (l. 627)** contains two errors.
- **R5.** It says that for n = 4 "K = E_{R,Z} is Theorem C(d)". But Theorem C(d) assumes a real-analytic *radial
  function*, while the paragraph concerns a real-analytic h. Analytic h does not give analytic ρ where h + h″ vanishes,
  and nothing excludes such points a priori.
- **R6.** It asserts that "analyticity does not reduce the number of free parameters". Read as a claim about
  solutions, nothing in the paper or the record proves this, under either reading:
  - *Locally:* that the formal series with non-elliptic free data converge. The construction argues this only at the
    linear level, in its Remark 4.2, and the hostile audit flagged the decisive sentence there as unproved (F7).
  - *Globally:* that analytic solutions with non-elliptic free data exist. That is the open question which the rest of
    the sentence describes.
  
  The construction's own wording, "Analyticity does not help count parameters: Theorem 3.2 is purely formal", is a
  remark about the method, and the fix restores that meaning.

**Remark 5.15 (†).** The multipliers 1 + (n−1)λ_{2m} vanish only for m = 1; `misc_checks` (d) checks this for n ≤ 30,
m ≤ 40. The transfer to E_{R,Z} by GL(n)-invariance is correct.

### 2.4 Radon meridians (Lemmas 5.16–5.18, Theorem 5.19)

**The chord geometry.** The chord orthogonal to the normal (sin α, cos α) has length 2u(s) with s = sin α. Hence
Hu ≡ RZ, and M° = σ(M)/(RZ), where σ is the reflection in the diagonal. I re-derived both.

**Lemmas 5.16 and 5.17.**
- Lemma 5.16: the constant is forced at s = 0.
- Lemma 5.17: the substitution y = x√(1+γ)/√(1+γx²) gives 1 − y² = (1−x²)/(1+γx²) and the Jacobian
  √(1+γ)(1+γx²)^{−3/2}, so the integral is N_n/√(1+γ).

**Lemma 5.18.**
- In both cases u_β is defined on [0, σ]. In the second case, R^{−2} + βt² is decreasing if β < 0 and ≥ R^{−2}
  otherwise.
- T is monotone, so equality is forced.
- The support-line bound b ≥ −R^{−2} follows from M ⊂ {|x| ≤ R}.

**Theorem 5.19.** The extremum argument is correct, including b₀ = ±∞, and so is the C² case, giving
b₀ = κ_e/R − R^{−2}.

### 2.5 The Radon ODE, Theorem 5.23 and the root data (Proposition 5.20, Theorem 5.23, Remark 5.24)

**Proposition 5.20.**
- *The equation.* u ∈ C^k, and 2P_k(δ)u = (k−1)!u^{2k+1}/(N_nR^{2k}) is (radonode), since N_n = (k−1)!/(2P_k(0)).
- *Autonomy.* With δ = −d/dτ the equation is autonomous.
- *Limits.* δ^i u → 0 for 1 ≤ i ≤ k−1, by the recursion δĨ_j = (j−1)Ĩ_{j−1} − (j−½)Ĩ_j, which I re-derived from
  I_j′ = 2s(j−1)I_{j−1}, together with the constant-G comparison.
- *Characteristic equation.* Linearizing gives P_k(ν/2) = 2^{−k}∏(ν+2j+1) and 2^kP_k(0) = (2k−1)!!, hence (Qk).
- *Bound on real parts.* Re ν ≤ 2, with equality only at the simple root ν = 2.
- *Real roots.* The statement "every other real root is < −1" holds, and is proved in the text.
- *The parenthetical (k ≤ 64).* It is true as stated. In fact it holds for every k, and the root is explicit:
  - on [1−2k, −1] one has |∏(ν+2j+1)| ≤ (2m+2)!!(2k−2m−2)!! ≤ (2k)!! < (2k+1)!!;
  - below 1 − 2k the product is (−1)^k times a function that increases from 0 to ∞;
  - so there is no root in [1−2k, −1], none below it for odd k, and exactly one for even k, namely ν = −(2k+2) = −n,
    since ∏(−2k−1+2j) = (−1)^k(2k+1)!!.
  
  My exact computation finds exactly this root for every even k ≤ 64. This is optional suggestion O2.

**Theorem 5.23, the Perron chain.**
- *Hypotheses.* f is a polynomial with f(0) = 0 and Df(0) = 0, and A is real. Q_k(0) ≠ 0 and the hypothesis exclude
  eigenvalues on iℝ.
- *Theorem 4.1, with its bound (4.12).* It gives S and the exponential decay. Since Y(τ) → 0, Y(τ₀) ∈ S for large τ₀.
  This uses that the system is autonomous, so Theorem 4.1 may be applied at the initial time τ₀. That is implicit in
  the text; spelling it out is optional suggestion O8.
- *Theorem 4.3.* It gives μ = Re λ ≥ −1. Y ≢ 0, so the limit is finite.
- *Theorem 4.5.* It gives Φ with polynomial q_j. The polynomials are needed only for multiple roots, and none occur
  for k ≤ 64.
- *Companion matrix.* φ ≢ 0.
- *The case μ = −1.* It gives b → −2c/R².
- *The case μ > −1.* The eigenvalues with Re λ ∈ (−1, 0) are non-real, because the other real roots are below −1.
  The real trigonometric polynomial T has mean 0 and is ≢ 0, so T ≥ ε₀ on a relatively dense set. Then
  b(e^{−τ_l/2}) ≤ −c′e^{(1+μ)τ_l} → −∞, which contradicts b ≥ −R^{−2}.
- *Theorem numbers.* I could not obtain [CL55]. I take the theorem numbers and the content of Theorems 4.1–4.5 from
  the hostile audit, which checked them (its finding F2 corrected the chain), and from the blind reconstruction. The
  way they are used is consistent with the statements quoted in the record.

**Remark 5.24, first paragraph.**
- *k ≤ 11.* Theorems 4.1 and 4.2 make S a C¹ curve, and the u_b-orbits for b > 0 and b < 0 (each one orbit, by
  scaling) fill its two branches. Correct.
- *Examples.* Q₂ = (ν−2)(ν+6) and Q₃ = (ν−2)(ν²+11ν+45). Q₄ has the roots 2, −10 and −4 ± i√26, from
  w² + 22w − 840 with w = ν² + 8ν. I verified all three by hand.
- *Quoted roots.* The k = 11 and k = 12 pairs and the counts 1/3/5 are confirmed by my computation (§4.3).
- *The Θ_k criterion.* It is correct: on the imaginary axis, |∏(iy+2j+1)| = (2k+1)!! fixes y = y_k, and the argument
  must lie in 2πℤ.
- **R4.** The sentence "For k ≥ 12 this root condition fails, S has dimension at least 3" is supported in the paper
  only for k ≤ 64. The fix restricts it to 12 ≤ k ≤ 64. Alternatively, optional suggestion O1 supplies a short proof
  that the root condition fails for every k ≥ 12. The proof is mine and was checked numerically up to k = 3000:
  - **Count formula.** As t runs from 0 to (2k+1)!!, the roots of ∏(ν+2j+1) − t cross iℝ only from left to right,
    because Re(dν/dt) = Re(t Σ(ν+2j+1)^{−1})^{−1} > 0 there. They cross once at 0 and in pairs at ±iy whenever
    Σ arctan(y/(2j+1)) passes 2πm. Hence #{Re ν > 0} = 1 + 2⌊Θ_k/2π⌋ when Θ_k ∉ 2πℤ.
  - **Θ_k increases.** y_k solves ∏(1 + y²/(2j+1)²) = (2k+1)². The factors j = 0, 1 already give y_k² < 8(k+1), so
    the left-hand side for k+1 at y_k equals (2k+1)² + y_k² < (2k+3)². Hence y_{k+1} > y_k and Θ_{k+1} > Θ_k.
  - **Conclusion.** Since Θ₁₂ = 6.30180 > 2π, every k ≥ 12 has either an imaginary root or at least three roots with
    Re ν > 0.

**Remark 5.24, second paragraph (l. 726).** It describes the record accurately: Routh arrays for k ≤ 60 in the
construction; Sturm sequences, inclusion discs and gcds for k ≤ 60 in the hostile audit; Routh arrays, gcds and
squarefreeness for k ≤ 64 in the blind reconstruction; and the writer's rerun of the hostile program for k ≤ 64,
which I reproduced byte for byte. "Three independent programs" means those of the construction, the hostile audit
and the blind reconstruction. Correct.

### 2.6 Odd dimensions (Remark 5.25) and the proof of Theorem E

**Remark 5.25.** For n = 5, p = ½, so μ = ∫g√(1−z²) and μ′ = ∫g(1−z²)^{−1/2}. Correct.

**The proof of Theorem E** (l. 734–736) is correct:
- (a) is Proposition 5.8;
- (b) is Theorem 5.10;
- (c) is Theorem 5.14 with Remark 5.12;
- (d) is Theorems 5.19 and 5.23.

Part (d) inherits the scope question of §3.

### 2.7 Changed version 1 passages

**Abstract (l. 52).** Accurate, given §3. It already summarizes the †-result Theorem E(c) without a mark, which is
the version 1 practice. n ≤ 130 may therefore stay there; see §3.

**Bodies of revolution (l. 88).**
- The citations [AK15, Theorem 3.5, Lemma 5.2, Theorem 5.4], [Gar06, Cor. C.2.11], [Alf10, (8), Prop. 8] are
  accurate; on the "computes" nuance see O5.
- In the preprint source of [AK15], the section "Iterations of the intersection body operator" is hidden, so "Local
  convexity …" is §5. Within that section the shared numbering is Lemma 5.1, **Lemma 5.2** (ρ_{IK} ∈ C²(0,π),
  n ≥ 5), Remark 5.3, **Theorem 5.4** (IK strictly convex at the equator, power type 2). This is consistent with
  [AK15, Theorem 3.5] and [AK15, Remark 3.6], which are cited since version 1 and were checked in its audits. I have
  not seen the published version.

**Theorem B paragraph (l. 348).** [AK15, Theorem 5.4] gives that IK = CK° is strictly convex at the equator. Hence K
has no ridge there. The direct proofs cited are correct.

**l. 120, l. 133, l. 333, l. 442.**
- *l. 120.* The added clause on the inversion formula is correct.
- *l. 133.* "the method does not extend to odd n …, and for even n ≥ 6 it cannot close (Theorem E(b) below)" is
  correct.
- *l. 333.* "known in substance" is right: for even n the kernel (t² − x²)^{k−1} is polynomial in t², and k of the
  n − 2 applications of (1/t)d/dt evaluate the integral.
- *l. 442.* The Remark 3.13(2) update agrees with Theorem 5.10.

**Theorem E and l. 165.**
- Theorem E (l. 155–163) matches §5.
- **R7.** "Part (a) contains Theorem C(b)" (l. 165) is inaccurate. Part (a) gives only r_er_p = RZ, and it yields
  the radius R²/Z of Theorem C(b) only together with Theorem C(a). Part (a) does not contain the expansion of
  Theorem C(b).

**Credits (l. 168–176).**
- The hostile audit's serious finding (credit to [AK15]) and its moderate and minor findings are all incorporated
  where l. 176 says. I checked each one at its location:
  - F-credit: l. 88, l. 165, l. 539, Remark 5.25;
  - inversion: l. 333, l. 506;
  - Perron chain: l. 165, proof of Theorem 5.23;
  - the superfluous factor in the converse of Proposition 5.4;
  - the angle variable in (eq:moments);
  - the real roots in Proposition 5.20;
  - Jordan blocks (polynomial q_j);
  - infinite limits in Theorem 5.19;
  - r_e = 1/κ_e in Proposition 5.8.
- The blind reconstruction's scope "for every even n ≤ 130" is correct for the blind reconstruction itself.
- l. 176 is where the † definition must be extended (R3).

**§7 (l. 780–786).**
- *Lemma M₆.* The equivalences r_e = 1 and h″(π/2) = 0 hold, using h ∈ C²(0,π) by [AK15, Lemma 5.2] and h + h″ = r_e
  at π/2. So does the unnormalized form R²Z(2R²+Z²)/3. The consequences drawn are correct, including the need for a
  Lemma F analogue in the smooth case.
- *Optional wording point (l. 780).* "their curvature radius at the equator is the moment ratio r_e" should say
  "when it exists", because r_e is in general only the coefficient of the support function. This is O7.

**§6.7 and §8.** See §4.

**Renumbering.** Every internal reference goes through `\ref`. There are no duplicate labels and no undefined
references in a fresh build, and every hard-coded number in the text is a citation of an external source (I checked
all of them). Unused labels (e.g. `sec:R4`, `eq:moments`) are harmless.

## 3. Ruling on the scope "n ≤ 130"

**What the record supports.**
- The proof of Theorem 5.23 is verified by both passes for every k. It is the conditional statement: no purely
  imaginary root ⟹ K = E_{R,Z}.
- The root facts (no imaginary root, the counts, simple roots) are checked:
  - for k ≤ 60, that is n ≤ 122, by the hostile audit, which gave exact Sturm/Cauchy-index counts, inclusion discs
    and gcds, and by the blind reconstruction;
  - for 61 ≤ k ≤ 64, that is 124 ≤ n ≤ 130, by the blind reconstruction only, plus the writer's rerun of the hostile
    program with argument 64. The writer is not a verification pass.
- The coordinator's verdict (`AUDIT.md` l. 90–91, and `NOTE.md`) reads "VERIFIED … every even n ≤ 130". But the
  construction claimed n ≤ 122 (`AUDIT.md` l. 55–56), and the hostile audit checked the roots for k ≤ 60 only
  (`AUDIT.md` l. 73–74).

**What the paper does.**
- l. 176 defines † as "checked by only one of these two passes, the hostile audit".
- l. 176 and l. 726 disclose the 124–130 situation in prose.
- But Theorem E(d) (l. 161) and Theorem 5.23 (l. 708) state n ≤ 130 without a mark.

**Ruling.** The paper must split the statement: n ≤ 122 unmarked, and 124 ≤ n ≤ 130 marked † (fixes R1, R2), with the
† definition extended to statements checked only by the blind reconstruction (R3).
- This is a labelling fix, not a mathematical doubt. Three independent programs agree on the root facts for k ≤ 64:
  the hostile program (rerun), the blind program, and my own (§4.3). Mine shares no code with the stored programs. It
  computes the count in two ways:
  - from exact Hurwitz determinants;
  - from the closed count formula 1 + 2⌊Θ_k/2π⌋, which I prove in §2.5.
  
  The hostile audit computed dist(Θ_k, 2πℤ) only as a test for imaginary roots.
- Following the version 1 convention, under which labels record the verification passes and not the paper audits, my
  check does not remove the †.
- "n ≤ 130" may remain the headline:
  - in the abstract (l. 52), which already states the †-result Theorem E(c) unmarked;
  - in l. 165;
  - in l. 685 ("at least for n ≤ 130").
- Exact texts are R1–R3 in §8.

**For the coordinator.**
- (a) Whether to amend the record's wording "VERIFIED … every even n ≤ 130" (`AUDIT.md`, `NOTE.md`) to "n ≤ 122 by both
  passes; 124 ≤ n ≤ 130 by the blind reconstruction, with the hostile program rerun by the writer". I cannot edit
  `targets/`.
- (b) Whether to count this audit's independent computation as a second check of 61 ≤ k ≤ 64. If so, the † could be
  dropped, but that departs from the version 1 convention, and I do not recommend it.

## 4. Numerics

### 4.1 Reruns

I copied `code/` to a fresh directory in `/tmp`. I ran the 13 second-pass scripts single-threaded (all thread-count
variables set to 1), with exactly the arguments of the list in §8 (l. 811–815). That makes 19 runs:
- `check_basic`, `check_endpoints`, `radon_roots`;
- `jets_even 28 1 2 3 4`;
- `jets_graph`, `misc_checks`;
- `roots_check 60` and `roots_check 64`;
- `r1_euler`, `r2_r3_numerics`, `r3_radon_curve`, `r4_ode_numerics`;
- `r4_roots 16` and `r4_roots 64`;
- `r5_jets` with `2 4 sym`, `2 8 5/4 2/3`, `2 10 2 3`, `3 7 2 3` and `4 6 2 3`.

All 19 exited with code 0, and **all 19 outputs are byte-identical to the stored files**:
- the 18 outputs of the passes, as §8 states (l. 795);
- `roots_check_k64.txt`, the output labelled "(this paper)" at l. 812.

### 4.2 Quoted numbers

Every number in §6.7 (l. 765–768) agrees with the stored and rerun outputs.

**Ellipsoids and the family u_b.**

| Quoted in §6.7 | Output |
|---|---|
| ellipsoid residual ≤ 4×10⁻³¹ (n = 4…12, 6.25), 4.3×10⁻²⁶ (n = 3.5), 1.6×10⁻¹⁷ (n = 3) | `r2_r3_numerics`: max 3.94e-31, 4.27e-26, 1.6e-17 |
| u_b = T[u_b] to 1.7×10⁻²⁹ (n ≥ 4) and 1.4×10⁻¹⁶ (n = 3), for the stated bR² and n | `r2_r3_numerics`: 1.69e-29, 1.36e-16 |
| closed form of Lemma 5.17 to 6.3×10⁻²² | `misc_checks` (a): 6.31e-22 |

**Endpoint identities and the Euler form.**

| Quoted in §6.7 | Output |
|---|---|
| endpoint identity ≤ 2×10⁻²²; 6×10⁻¹⁷ on perturbed ellipses | `misc_checks` (b) 1.72e-22; `check_endpoints` ≤ 5.76e-17 |
| r_e = Z²/R for n = 5…14; polar expansion error ∼ s² | `r2_r3_numerics` part 3, `check_basic` (d); `check_endpoints` (b) |
| operator identity k ≤ 7, inversion k ≤ 6, (euler) k ≤ 12; r_e and μ_k = C′/R to 1.2×10⁻⁴⁰ | `r1_euler` (exact), `check_basic`: 1.15e-40 |

**The Radon meridian and the stable manifold.**

| Quoted in §6.7 | Output |
|---|---|
| Radon curve: B, θ*, deviation 0.0355, Radon residual 2.0×10⁻¹⁰ | `r3_radon_curve`: 1.97e-10 |
| violations 0.0374, 0.0639, 0.0842, 0.1004, 0.1135, 0.1249 for n = 3…8 | `r3_radon_curve` |
| 323 of 325 running extrema, b ≥ −R⁻² | `r3_radon_curve`: maxima 322 of 324, minima 1 of 1; min b = −0.3333 ≥ −1 |
| shooting 9×10⁻¹⁴; stable manifold 1.04×10⁻¹³ | `r4_ode_numerics`: 9.0e-14, 1.04e-13 |

**Root and jet data.**
- *Remark 5.24.* The root data agree with `radon_roots`, `r4_roots_k16/k64`, `roots_check` and
  `roots_check_k64`:
  - the counts 1 for k ≤ 11, 3 for 12 ≤ k ≤ 55, 5 for 56 ≤ k ≤ 64;
  - the roots quoted for k = 11 and 12;
  - min dist(Θ_k, 2πℤ) = 0.0186 at k = 12.
- *The example after Theorem 5.10.* It agrees with `jets_even.txt` and with my recomputation (§4.3).

### 4.3 Independent checks (`code_audit1_v2/`)

All three programs are deterministic, and their outputs reproduce byte for byte.

**(a) `roots_exact_audit1.py`** (k ≤ 64, about 17 s). For every k it computes the following.
- **(A) Hurwitz count.** The number of roots with Re ν > 0, from the exact Hurwitz minors (fraction-free
  elimination of the integer Hurwitz matrix). This is the Routh–Hurwitz criterion that the construction and the
  blind reconstruction also used, implemented independently.
- **(B) Argument-principle count.** The same number from the count formula 1 + 2⌊Θ_k/2π⌋, where
  Θ_k = Σ_{j<k} arctan(y_k/(2j+1)) is computed with 60 digits (proof in §2.5). No pass used Θ_k as a count. The
  hostile audit computed dist(Θ_k, 2πℤ) to exclude imaginary roots, and observed that Θ_k passes 2π and 4π where the
  pairs cross.
- **(C) Imaginary roots.** The exact gcd of U and V, where Q_k(iy) = U(y) + iV(y). Degree 0 means there is no purely
  imaginary root.
- **(D) Simple roots.** The exact gcd of Q_k and Q_k′.
- **(E) Real roots.** Exact isolation of the real roots.

Results:
- (A) = (B) for every k ≤ 64, giving 1, 3, 5 on the ranges stated in Remark 5.24.
- (C) and (D) have degree 0 for every k ≤ 64.
- The real roots are exactly 2 and, for even k, −(2k+2).
- min dist(Θ_k, 2πℤ) = 0.0186161 at k = 12, and the next is 0.0431496 at k = 56.
- 50-digit roots for k = 11, 12 agree with Remark 5.24: −0.167638 ± 4.946658i and 0.0112647 ± 4.835913i. The roots
  for k = 55, 56, where the count changes from 3 to 5, are 0.0136 to the left and 0.0126 to the right of the axis.
- A double-precision scan supports the monotonicity proof of §2.5:
  - y_k and Θ_k increase strictly for k ≤ 3000, and y_k² < 8(k+1);
  - the count first reaches 3, 5, 7, 9, 11, 13 at k = 12, 56, 171, 428, 951, 1946.

**(b) `jets_example_audit1.py`.** Exact rational arithmetic, written from scratch:
- the formal Legendre transform at both normals (boundary point h**n** + h′**n**′, series reversion);
- the relations (i)_j and (ii)_m;
- the solution order of the proof of Theorem 5.10.

Results:
- For n = 6, (R, Z) = (1, 3/5), E₁ = −11/50 it reproduces the example after Theorem 5.10 exactly: E₂, E₃, E₄ =
  28/625, 13077/125000, 1292511/8750000, r_e = 14/25 and r_p = 15/14 = RZ/r_e.
- The free datum E₁ = −8/25 reproduces the ellipse E_{1,3/5}: E₂, E₃, E₄ = −32/625, −256/15625, −512/78125, the Taylor
  coefficients of √(R² + (Z² − R²)q).
- For n = 8, (R, Z) = (2, 3), the ellipsoid's free data reproduce its E₃ and E₄.
- All pivot coefficients equal −(−1)^k(m+k)!/(m!R²): −2, −6, −12 for k = 2, R = 1, and 3/2, 6 for k = 3, R = 2.

**(c) `bp5_direct_audit1.py`.** It tests (BP5) in ℝⁿ by direct slicing, without the reduction of Lemma 3.1. Every
point of θ^⊥ is tv + u with u ⊥ e₁, e_n, so vol_{n−1}(K∩θ^⊥) = κ_{n−2}∫(f(−t sin α)² − t²cos²α)₊^{(n−2)/2}dt, and h_K is
maximized over the meridian.
- **Ellipsoids.** For E_{1,0.6}, E_{2,0.5} and E_{1,3}, n = 3…8, the oscillation of h·vol over 41 directions is at most
  1.6×10⁻¹⁵, and the value is κ_{n−1}R^{n−1}Z.
- **The Radon meridian of §6.7.** The meridian is rebuilt from its defining formulas: B = −0.439767719993 and
  θ* = 0.937552451379 are recovered, and the deviation from the circle is 0.0355. The violations max_s|h·vol/κ_{n−1} − 1|
  are 0.0374, 0.0639, 0.0842, 0.1004, 0.1135, 0.1249 for n = 3…8, exactly the values quoted in §6.7.

## 5. Claims against the record; labels; literature

### 5.1 Statements against the record

Every statement of §5 corresponds to a claim of `constructor_B.md` with the verdicts recorded in `AUDIT.md`:
- hostile audit VALID or VALID WITH FIXES;
- blind reconstruction R1–R5.

None is stronger than what the record verified, apart from the scope point of §3. In detail:

- **Checked by both passes, unmarked in the paper.**
  - Proposition 5.4 (P1.2; blind R1).
  - Propositions 5.6 and 5.8 (P2.1, P2.2; blind R2).
  - Corollary 5.9 (C2.3; blind R2(c)).
  - Theorem 5.10 (T3.2; blind R5).
  - Lemmas 5.16–5.18 and Theorem 5.19 (L5.1–L5.3, T5.4; blind R3).
  - Proposition 5.20 (P5.5; blind R4).
  - Theorem 5.23: T5.6 for 2 ≤ k ≤ 11, and T5.7 for k = 1 and 12 ≤ k ≤ 60, by both passes (hostile audit and blind
    R4). T5.7 for 61 ≤ k ≤ 64 by blind R4 only (§3).
- **Checked by the hostile audit only, marked † in the paper.**
  - Corollary 5.11 (C3.3).
  - Remark 5.12 (R3.4).
  - Theorem 5.14 (T4.1).
  - Remark 5.15 (R3.6).
  
  The † list at l. 176 is exactly this list. Theorem E(c) carries the †, as Theorem 5.14 does.
- **Omitted.** The construction's heuristic Remark 4.2 is omitted, as it should be (hostile F7), except for the remnant
  in l. 627 (R6).
- **Hostile findings F1–F11.** All are incorporated (§2.7). F7 is incorporated by the omission, and F9–F11 (optional)
  are incorporated too: infinite limits in Theorem 5.19, r_e = 1/κ_e in Proposition 5.8, and h ∈ C² from
  [AK15, Lemma 5.2] in Lemma M₆.
- **Novelty.** The novelty labels at l. 168–172 agree with the record's classification:
  - KNOWN: Lemma 5.3 and the inversion formula;
  - KNOWN IN SUBSTANCE: the regularity in Proposition 5.4, Proposition 5.6 (with [AK15]), Remark 5.15 (with
    [ANRY21, §9]), and Lemma 3.5 of version 1;
  - NEW AS FAR AS WE CAN TELL: the rest.
  
  The paper is more conservative than the record on the Euler form, which it does not count as a result.

### 5.2 The labels † and ‡

- **†.** It is defined at l. 35 and l. 176, and used exactly on Theorem E(c), Corollary 5.11, Remark 5.12,
  Theorem 5.14 and Remark 5.15. Its definition, "checked by only one of these two passes, the hostile audit", must be
  extended if R1–R2 are adopted (R3).
- **‡.** It is defined at l. 174 as "Arguments written for this paper and not checked by any of the passes described
  here". Its only new use is in the proof of Theorem 5.14 (l. 622). Its two version 1 uses (l. 246) are unchanged.
  - The ‡ step is new. The construction's Theorem 4.1 has the same hypothesis as Theorem 5.14 (h real-analytic in the
    normal angle on [0, π/2]). Its proof applies the jet relations, which rest on the endpoint expansions of
    Propositions 5.6 and 5.8, without deriving the regularity of ∂M at (R,0) and (0,Z) that Proposition 5.8 needs.
    The ‡ step supplies that derivation.
  - The label is therefore correct. My verification (§2.3) does not remove it under the version 1 convention.

### 5.3 Literature

I obtained the preprint sources of [AK15] and [Alf10] (kept in `/tmp` only) and checked every citation of them.
- **[AK15].**
  - Theorem 3.5: modulus of convexity at the equator, n ≥ 4.
  - Remark 3.6: the failure for n = 3.
  - Lemma 5.2: ρ_{IK} ∈ C²(0, π) for n ≥ 5, with the second derivative at the equator computed in the proof for odd
    n, and for even n by reference to [Alf10, Proposition 8]; see O5.
  - Remark 5.3: the axis behaves like the equator.
  - Theorem 5.4: strict convexity at the equator, power type 2.
  
  All are accurate. The numbering in the preprint source matches the published numbering quoted by the record
  (the source hides one section, so "Local convexity" is §5).
- **[Alf10].** Equation (8) is the inversion formula, credited there to [Gar06, Corollary C.2.11]. Proposition 8 is
  the regularity. Accurate.
- **[Gar06], [Whi43], [CL55].** Not available to me. The bibliographic data are correct as far as I can check them
  (Gardner, *Geometric Tomography*, 2nd ed., 2006; Whitney, *Differentiable even functions*, Duke Math. J. 10 (1943),
  159–160; Coddington and Levinson, *Theory of Ordinary Differential Equations*, 1955). For the theorem numbers in
  [CL55] I rely on the hostile audit, which checked the chain Theorems 4.1, 4.3, 4.5 and the bound (4.12), and on
  §2.5 above for the way they are used.
- **The literature-search sentence (l. 172).** It agrees with the hostile audit's §5.

## 6. Changes from version 1, and the version 1 fixes

**The diff.** The diff from version 1 (revision 3) to version 2 consists of these hunks:
- l. 16: the `lemmaM` environment;
- l. 35: the macro for †;
- l. 52: the abstract;
- l. 88: [AK15, Lemma 5.2, Theorem 5.4], [Gar06], [Alf10];
- l. 120: the inversion-formula clause;
- l. 133: the remark after Theorem C;
- l. 153–166: Theorem E and the paragraph after it;
- l. 168–176: credits, version 1's Lemma 3.5 no longer new, ‡ defined for all passes, and the second-pass paragraph;
- l. 179: the outline;
- l. 333: Lemma 3.5 known in substance;
- l. 348: the Theorem B paragraph;
- l. 442: Remark 3.13(2);
- l. 463–737: the new §5;
- l. 765–769: §6.7;
- l. 778–786: §7, including Lemma M₆;
- l. 795: §8;
- l. 811–815: the code list;
- the four new bibliography items.

I checked every hunk (§2.7). Outside these hunks version 2 equals version 1 revision 3, so the version 1 text, with
all fixes of `AUDIT_paper_1.md` and `AUDIT_paper_2.md`, is unchanged.

**The version 1 fixes, checked mechanically.** I compared the New texts of both version 1 reports with both versions.
- Every New text present in revision 3 is present in version 2, with one exception. The exception is "it follows from
  [AK15, Theorem 3.5] and (eq:IK).", which version 2 extends by ", and for n ≥ 5 also from [AK15, Theorem 5.4] and
  (eq:IK)" (l. 168), as the record requires.
- The other New texts had already been merged with edits in revision 3, and those passages are outside the hunks or
  were checked within them: the KYZ11 question, the 15 bodies, c₃, the restarts, ANRY21 §9, Spe26, and [AK15, Remark 3.6].

The labels and statements of version 1 that version 2 changes are all justified by the record's note for Paper 95:
- Lemma 3.5 is known in substance;
- Theorem B for n ≥ 5 now also cites [AK15, Theorem 5.4];
- Remark 3.13(2) agrees with Theorem 5.10;
- Theorem C's remark points to Theorem E(b).

## 7. Build and formalities

**Build.** I built a fresh copy of `main.tex` in `/tmp` with four passes of the standard engine.
- Result: 25 pages, 544193 bytes.
- The log has no warning, no undefined reference or citation, no overfull or underfull box and no missing character.
  There is no "??" in the text.
- The text extracted from the fresh PDF is identical to that of the working-tree `main.pdf`.
- The working-tree `main.pdf` has 25 pages, and its md5 was unchanged at the end of the audit.

**Formalities.**
- The author line and the PDF author field are exactly "Curated by Paata Ivanisvili". The creator and producer fields
  are empty.
- The acknowledgment is the required acknowledgment sentence, byte-identical to version 1 and to the corresponding
  line of every other paper in `paper/`.
- `main.tex` contains no other company, product or tool name, no e-mail address and no affiliation. This includes the
  code paragraph, which refers only to "scripts", "programs", "computer algebra" and "the passes".
- The new bibliography entries are standard.
- The fixed copy (§8) builds equally cleanly.

## 8. Required fixes

**Format.** Line numbers refer to `main.tex` md5 `d78577e08b2bade4102091f9a07f11a4`. Each Old text occurs exactly
once in that file, as checked by `code_audit1_v2/check_fixes_audit1.py` (output `check_fixes_audit1.txt`). That
script also applies R1–R7 to a copy in `/tmp`, builds the copy with four passes, and finds 25 pages and no warnings,
undefined references or overfull boxes. R1–R3 belong together.

### R1 (l. 161). Theorem E(d): mark the cases 124 ≤ n ≤ 130 with †

**Old (l. 161)**
```latex
or if $n$ is even and $n\le130$, then $K=E_{R,Z}$.
```
**New**
```latex
or if $n$ is even and $n\le122$, then $K=E_{R,Z}$. \onepass\ The same holds if $n$ is even and $124\le n\le130$.
```
Reason: §3. For k = 61–64, the root facts on which the conclusion rests were checked by one pass only, the blind
reconstruction.

### R2 (l. 708). Theorem 5.23: the same split

**Old (l. 708)**
```latex
In particular $K=E_{R,Z}$ for every even $n\le130$ (Remark~\ref{rem:roots}).
```
**New**
```latex
In particular $K=E_{R,Z}$ for every even $n\le122$ and, \onepass, for every even $n$ with $124\le n\le130$ (Remark~\ref{rem:roots}).
```

### R3 (l. 176). Extend the definition of †

**Old (l. 176)**
```latex
Statements of \S\ref{sec:higher} that were checked by only one of these two passes, the hostile audit, are marked \onepass: Corollary~\ref{cor:contact}, Remarks~\ref{rem:moments} and~\ref{rem:rigid}, and Theorem~\ref{thm:analytic}. In Theorem~\ref{thm:radoneven}, the root computations for $124\le n\le130$ were made in the blind reconstruction and, for this paper, by a rerun of the program of the hostile audit (Remark~\ref{rem:roots}).
```
**New**
```latex
Statements of \S\ref{sec:higher}, and their versions in Theorem~\ref{thmE}, that were checked by only one of these two passes are marked \onepass. They are Corollary~\ref{cor:contact}, Remarks~\ref{rem:moments} and~\ref{rem:rigid}, and Theorem~\ref{thm:analytic}, checked by the hostile audit only, and the cases $124\le n\le130$ of Theorem~\ref{thm:radoneven}, whose root computations were made in the blind reconstruction only; for this paper the program of the hostile audit was rerun for these cases (Remark~\ref{rem:roots}).
```
Reason: the current definition names the hostile audit as the only possible single pass. It also covers only
statements of §5, while Theorem E(c), and with R1 Theorem E(d), carry the mark in §1.

### R4 (l. 724). Remark 5.24: "for k ≥ 12" is not supported beyond k = 64

**Old (l. 724)**
```latex
For $k\ge12$ this root condition fails,
```
**New**
```latex
For $12\le k\le64$ this root condition fails,
```
Reason: the paper supports this only by the computations for k ≤ 64; nothing in it covers k > 64. The claim is true
for every k ≥ 12 (§2.5), and adopting O1 instead, which proves it, makes R4 unnecessary.

### R5 (l. 627). The case n = 4 is not Theorem C(d) as stated

**Old (l. 627)**
```latex
For $n=4$ there are no free data, and $K=E_{R,Z}$ is Theorem~\ref{thmC}(d).
```
**New**
```latex
For $n=4$ there are no free data, and Theorem~\ref{thmC}(d) gives $K=E_{R,Z}$ when the radial function of $M$ is real-analytic.
```
Reason (§2.3):
- The paragraph concerns a real-analytic h, while Theorem C(d) assumes a real-analytic radial function. Where
  h + h″ has a zero the meridian is not analytic: for example, h + h″ ∼ (α − α₀)² gives a boundary point of the form
  y ∼ |x|^{4/3}.
- Neither hypothesis implies the other.
- The stronger statement, that analytic h gives K = E_{R,Z} for n = 4, is true by the proof of Theorem 5.14 with
  Theorem C(a) in place of Proposition 5.6. That is optional O4, and it would be ‡.

### R6 (l. 627). Remove the unproved claim about analyticity

**Old (l. 627)**
```latex
is purely formal, and analyticity does not reduce the number of free parameters:
```
**New**
```latex
is purely formal and does not use analyticity:
```
Reason (§2.3): neither reading of "analyticity does not reduce the number of free parameters" is proved. The new text
restores the construction's meaning ("Analyticity does not help count parameters: Theorem 3.2 is purely formal").
The rest of the sentence already states what would be needed.

### R7 (l. 165). Part (a) does not contain Theorem C(b)

**Old (l. 165)**
```latex
Part (a) contains Theorem~\ref{thmC}(b), where both radii are forced.
```
**New**
```latex
For $n=4$, Theorem~\ref{thmC}(a) and part (a) force both radii.
```
Reason:
- Theorem E(a) gives only r_er_p = RZ. The polar radius R²/Z of Theorem C(b) follows only together with Theorem C(a),
  and the expansion in Theorem C(b) needs no regularity at (0,Z).
- The New text is short on purpose. Longer versions, such as "For n = 4, part (a) and Theorem C(a) give the curvature
  radius R²/Z at (0,Z) of Theorem C(b)", push the paragraph after it to page 5 and leave an underfull page there.

## 9. Optional suggestions

These are labelled "optional". New mathematics is marked ‡, following the paper's convention.

**Checks.** Their Old texts are also unique and on the stated lines (`check_fixes_audit1.txt`, where the optional
pairs are numbered 1–7 in the order O1, O2, O3, O5, O6, O7, O8).
- Each one applied singly on top of R1–R7 builds with no warning.
- With all of them applied at once, the log's only entry is one underfull page box (badness 6876) on p. 24. It is a
  page-break artifact, and any further edit removes or moves it.

### O1 (l. 724). Prove the root condition fails for every k ≥ 12

This adds the count formula and the monotonicity of Θ_k (§2.5). If adopted, R4 can be dropped.

**Old, optional (l. 724)**
```latex
where $y_k>0$ solves $\prod_{j<k}(y^2+(2j+1)^2)=((2k+1)!!)^2$.
```
**New, optional**
```latex
where $y_k>0$ solves $\prod_{j<k}(y^2+(2j+1)^2)=((2k+1)!!)^2$. \newinpaper\ If $\Theta_k\notin2\pi\mathbb Z$, the number of roots with positive real part is $1+2\lfloor\Theta_k/2\pi\rfloor$. Indeed, as $t$ increases from $0$ to $(2k+1)!!$, the roots of $\prod_{j<k}(\nu+2j+1)=t$ cross $i\R$ only from left to right, since there $\mathrm{Re}\,(d\nu/dt)=\mathrm{Re}\,S/(t|S|^2)>0$ with $S=\sum_{j<k}(\nu+2j+1)^{-1}$; they cross once at $\nu=0$, and in a pair at $\pm iy$ whenever $\sum_{j<k}\arctan\frac{y}{2j+1}$ reaches a multiple of $2\pi$ with $y\le y_k$. Moreover $y_k^2<8(k+1)$, by the factors $j\le1$ of $\prod_{j<k}(1+y_k^2/(2j+1)^2)=(2k+1)^2$; hence the corresponding product for $k+1$ at $y_k$ is $(2k+1)^2+y_k^2<(2k+3)^2$, so that $y_{k+1}>y_k$ and $\Theta_{k+1}>\Theta_k$. Since $\Theta_{12}>2\pi$, the root condition fails for every $k\ge12$.
```

### O2 (l. 696). Prove the real-root statement for every k

The real-root statement in Proposition 5.20 holds for every k, with an explicit root (§2.5).

**Old, optional (l. 696)**
```latex
(for $k\le64$ there is exactly one such root if $k$ is even and none if $k$ is odd)
```
**New, optional**
```latex
(\newinpaper\ there is exactly one such root, $\nu=-2k-2$, if $k$ is even, and none if $k$ is odd: on $[1-2k,-1]$ one has $|\prod_{j<k}(\nu+2j+1)|\le(2k)!!<(2k+1)!!$, and on $(-\infty,1-2k]$ the product is $(-1)^k$ times a function that increases from $0$ to $\infty$ as $\nu$ decreases)
```

### O3 (l. 622). Spell out the covering step in the ‡ proof of Theorem 5.14

**Old, optional (l. 622)**
```latex
so $\partial M$ is a smooth curve near $(R,0)$,
```
**New, optional**
```latex
so the curve $x(\alpha)=h(\alpha)(\sin\alpha,\cos\alpha)+h'(\alpha)(\cos\alpha,-\sin\alpha)$, which for $h\in C^1$ is the boundary point with outer normal $(\sin\alpha,\cos\alpha)$, is regular and analytic near $\frac\pi2$; since $(R,0)$ has only one outer normal and normal cones are upper semicontinuous, it covers $\partial M$ near $(R,0)$. Thus $\partial M$ is a smooth curve near $(R,0)$,
```

### O4 (l. 627, prose only). The stronger n = 4 statement

Instead of R5, one could state the stronger fact, which would be ‡: for n = 4 and real-analytic h, the proof of
Theorem 5.14, with Theorem C(a) in place of Proposition 5.6 and Proposition 5.8 as it stands (n ≥ 3), gives
K = E_{R,Z}. Since R5 and O4 replace the same text, the checker tests only R5.

### O5 (l. 539). Precision on [AK15, Lemma 5.2]

The lemma states C² regularity. Its proof computes the second derivative at the equator for odd n, and for even n
it refers to [Alf10, Proposition 8]. l. 88 may stay as a summary.

**Old, optional (l. 539)**
```latex
For $n\ge5$, \cite[Lemma~5.2]{AK15} computes the second derivative at the equator of the radial function of the intersection body of a convex body of revolution; under \eqref{eq:IK}, that is $h_K=C/\rho_{IK}$, this is the coefficient $r_e$, and that lemma even gives $h\in C^2(0,\pi)$.
```
**New, optional**
```latex
For $n\ge5$, \cite[Lemma~5.2]{AK15} shows that the radial function of the intersection body of a convex body of revolution is $C^2$ on $(0,\pi)$, so that $h\in C^2(0,\pi)$ under \eqref{eq:IK}, that is $h_K=C/\rho_{IK}$; for odd $n$ its proof computes the second derivative at the equator, which is the coefficient $r_e$ (for even $n$ the lemma refers to \cite[Proposition~8]{Alf10}).
```

### O6 (l. 610). "missing for a proof" holds only in the analytic case

The phrase is accurate only for analytic h (Theorem 5.14). For smooth h, §7 rightly adds a Lemma F analogue.

**Old, optional (l. 610)**
```latex
The $k-1$ identities missing for a proof that $K=E_{R,Z}$ are therefore
```
**New, optional**
```latex
The $k-1$ identities left open by the jets are therefore
```

### O7 (l. 780). r_e is a curvature radius only when it exists

**Old, optional (l. 780)**
```latex
and their curvature radius at the equator is the moment ratio $r_e$ of Proposition~\ref{prop:equator};
```
**New, optional**
```latex
and the moment ratio $r_e$ of Proposition~\ref{prop:equator} is their curvature radius at the equator whenever the meridian is twice differentiable there;
```

### O8 (l. 714). Name the use of autonomy

The step "Y(τ₀) ∈ S" applies [CL55, Theorem 4.1] at the initial time τ₀.

**Old, optional (l. 714)**
```latex
Since $Y(\tau)\to0$, $Y(\tau_0)\in S$ for large $\tau_0$,
```
**New, optional**
```latex
Since $Y(\tau)\to0$ and the system is autonomous, $Y(\tau_0)\in S$ for large $\tau_0$,
```

### Minor points, without text

- **Notation.** Two symbols are overloaded, but each is defined where it is used, so this is harmless:
  - u is 1/H in Remark 5.12 (l. 606) and u(s) = ρ(arccos s) in §5.4 (l. 636);
  - w is cos α in §5.3 (l. 570) and the weight (1−x²)^{(n−4)/2} in §5.4 (l. 638).
- **l. 726.** If the coordinator includes this audit's root program in `code/`, l. 726 could mention it as a further
  independent check for k ≤ 64.

## 10. For the coordinator

1. **The scope n ≤ 130.**
   - My recommendation is to adopt R1–R3: n ≤ 122 unmarked, and 124 ≤ n ≤ 130 marked †.
   - The alternative is to count this audit's independent root computation (§4.3) as a second check for
     61 ≤ k ≤ 64 and leave Theorem E(d) and Theorem 5.23 unmarked. That would depart from the version 1 convention,
     under which the labels record the verification passes and not the paper audits. If it is chosen, R1–R3 become
     unnecessary, but l. 176 and l. 726 should then say which check was counted.
2. **The record.** `AUDIT.md` (coordinator's verdict, second pass) and `NOTE.md` say "VERIFIED … every even n ≤ 130",
   but the hostile audit checked the root facts only for k ≤ 60. The coordinator may want to annotate the record. I
   did not edit `targets/`.
3. **The abstract and l. 685.** "n ≤ 130" may stay in the abstract (l. 52) and at l. 685 ("at least for n ≤ 130").
   The abstract already summarizes the †-result Theorem E(c) without a mark.
4. **The ‡ on the proof of Theorem 5.14.** It stays, under the version 1 convention. My verification is §2.3 here.
   O3 spells out its one implicit step.
5. **New mathematics offered here.**
   - O1 proves that the root condition fails for every k ≥ 12; if adopted, R4 is unnecessary.
   - O2 proves the real-root statement for every k.
   - O4 gives the analytic-h statement for n = 4.
   
   All would be ‡. They are optional, and the paper is correct without them once R4 and R5 are applied.
6. **The audit scripts.** Whether to include them in `code/`, as was done for the version 1 paper audits. If they are
   included:
   - the code list needs a label distinct from the version 1 label "(paper audit 1)", for example "(paper audit 1 of
     version 2)";
   - the l. 795 sentences on the paper-audit scripts should mention them;
   - l. 726 could cite `roots_exact_audit1.py` as a further check for k ≤ 64.
   
   The sentence "all 18 outputs agree byte for byte" concerns the second-pass scripts and stays as it is.
7. **Merging with the other paper audit.** All Old texts here are unique in the audited `main.tex`, but some may
   overlap with the other report's fixes. After merging, rerun `check_fixes_audit1.py` against the merged file, or
   rebuild and check the log for underfull page boxes. Page breaks on p. 4–5 and p. 24 are sensitive (§9).

## 11. Files in `code_audit1_v2/`

Each script is run from `code_audit1_v2/` with its output redirected to the file of the same name (see its "Run:"
line). The checker writes its own output file.

| Script | Output (md5) | Content | Time |
|---|---|---|---|
| `roots_exact_audit1.py` (args `64 3000`, the defaults) | `roots_exact_audit1.txt` (`311fe327eba0ca47517915518303dd0f`) | root data of Q_k for k ≤ 64, exact (§4.3a); monotonicity scan to k = 3000 | 17 s |
| `jets_example_audit1.py` | `jets_example_audit1.txt` (`eef76102660a78445418b6f92ca187d2`) | exact jets for n = 6 and n = 8 (§4.3b) | 1 s |
| `bp5_direct_audit1.py` | `bp5_direct_audit1.txt` (`1a30a9eaa31a2a989366e17b7650d724`) | (BP5) by direct slicing: ellipsoids, the Radon meridian of §6.7 (§4.3c) | 4 s |
| `check_fixes_audit1.py` | `check_fixes_audit1.txt` (`dd007f81ffa73e5374b0c7746d10a4bd`) | uniqueness and line numbers of all Old texts; builds with the fixes (§8, §9) | 14 s |

All outputs are deterministic and reproduced byte for byte after the last edit of each script. The three
computational scripts were rerun from copies in `/tmp`. The checker, which reads `../main.tex` and this report, was
rerun in place; its builds go to `/tmp`.

STATUS: complete.

## Confirmation round (version 2, revision 1)

Date: 2026-12-10 (UTC), from 09:10 to 09:20.

**What I checked.**
- Revision 1 of version 2 (commit `23aa78be`), against version 2 as extracted from commit `dc6bb2cf`.
- The fix table and the "Revision 1 of version 2" section of `STATUS.md`.
- The other paper audit, `AUDIT_paper_2_v2.md` (md5 `77c80471ace6245f926cfa0851db2a39`), read in full now that it is
  permitted.
- The record correction in `targets/busemann-petty-5-8/AUDIT.md` (md5 `ccaa4ae9c040090784e125938497cb12`) and `NOTE.md`
  (md5 `aca658b2ba22b66e8c736cb726dce25c`).
- `blind_statements_B.md` again, for the other audit's R2b.

I made no repository writes (no staging, commits or pushes). I edited nothing except this section and two new files in
`code_audit1_v2/`. The earlier files there are unchanged.

### Verdict: PASS

All seven of my required fixes are applied verbatim. The other audit's fixes and the merged texts are correct, and
nothing introduces a new error. The fresh build is clean, and the formalities are met. **No further change is
required.**

### 1. md5s

| File | md5 | Notes |
|---|---|---|
| `main.tex` | `850fe1469e4d78235ab1b0834fdc783a` | 876 lines, identical to commit `23aa78be` |
| `main.pdf` (working tree) | `0901e3dea28e74b23d3c423b75e24f08` | 25 pages, not committed, untouched |
| `STATUS.md` | `b30eec81ba31255d7d15ddb205a0af98` | |
| version 2 base | `d78577e08b2bade4102091f9a07f11a4` | at `dc6bb2cf` |

No line was added or removed. Exactly 18 lines differ from version 2: l. 3, 52, 88, 161, 165, 172, 176, 539, 610,
622, 627, 685, 708, 714, 724, 731, 780 and 824. This is the list in `STATUS.md`.

### 2. My required fixes

`confirm_r1_audit1.py` counts every Old and New text of both reports in revision 1. Each of R1–R7 has Old 0 and New 1,
so each is applied verbatim:

| Fix | Line | Result |
|---|---|---|
| R1 | l. 161 | n ≤ 122 unmarked; † for 124 ≤ n ≤ 130 |
| R2 | l. 708 | the same split |
| R3 | l. 176 | the extended definition of † |
| R4 | l. 724 | "For 12 ≤ k ≤ 64" |
| R5 | l. 627 | Theorem C(d) for a real-analytic radial function |
| R6 | l. 627 | "is purely formal and does not use analyticity" |
| R7 | l. 165 | "For n = 4, Theorem C(a) and part (a) force both radii." |

**My optional suggestions.**
- O6 (l. 610), O7 (l. 780) and O8 (l. 714) are applied verbatim.
- O3 (l. 622) is applied with one added pointer; see §4.
- O5 (l. 539) is merged into the other audit's R1b; see §4.
- O1, O2 and O4 were declined by the ruling. Their Old texts are unchanged.

### 3. The other audit's fixes, and the merged edits

I read every changed line in the source and in the rendered text. All are correct.

**Scope wording (C1–C5).**
- **C1 (l. 52), verbatim.** The abstract now states only "every even dimension n ≤ 122". This is conservative and
  consistent with the body.
- **C2 and C5.** Superseded by my R1 and R2, under the coordinator's ruling.
- **C3 (l. 165).** The first pair, "for n ≥ 26 we use Perron's theorem", is verbatim and correct as a statement of
  method. The second pair is adapted to the † split:
  - "The bound 122 comes from exact computations … checked by both the hostile audit and the blind reconstruction of
    the second pass (§1.4)" is true, since both checked k ≤ 60.
  - "the extension (†) to 124 ≤ n ≤ 130 rests on computations checked by the blind reconstruction only" is true of the
    verification passes. The writer's rerun of the hostile program is disclosed at l. 176 and l. 726.
- **C4 (l. 685), adapted.** "at least for n ≤ 122 and, (†), for 124 ≤ n ≤ 130 (Theorem 5.23)". Correct.

**Alfonseca–Kim Lemma 5.2 (R1a–R1c).** I checked all three against the preprint source. The lemma states
ρ_{IK} ∈ C²(0, π) for n ≥ 5. Its proof refers even n to [Alf10, Proposition 8] and treats odd n, computing the
second derivative at the equator, with n = 5 handled separately.
- **R1a (l. 88), verbatim.** Correct. For the convex bodies considered there, the lemma's hypotheses hold, including
  the finite one-sided derivatives of ρ_K that the other audit reports from the journal statement.
- **R1b (l. 539), merged with my O5.** The text now reads "For odd n ≥ 5, the proof of [AK15, Lemma 5.2] computes …
  this is the coefficient r_e. For every n ≥ 5 that lemma gives h ∈ C²(0, π); for even n its proof refers to
  [Alf10, Proposition 8]." Correct, and h ∈ C² follows from (eq:IK) because ρ_{IK} is C² and positive.
- **R1c (l. 176).** "are in substance in the proof of [AK15, Lemma 5.2] and in [AK15, Theorem 5.4]". Correct.

**The blind reconstruction (R2a, R2b, l. 176), verbatim.** Both are correct against `blind_statements_B.md`, which
gave the blind reconstruction:
- the statements R1–R5, with formulas;
- an optional hint for R3, which is Theorem 5.19;
- for R4, the outline "stable manifold for k ≤ 11, … for larger k (up to 60) a Perron-type argument plus the
  support-line bound";
- the reference to Coddington and Levinson;
- no proofs.

**The other audit's optional fixes.**
- **O1 (l. 165, 172, 731).** "proof of" is added to the remaining locators. At l. 731 the text reads "in substance in
  the proof of [AK15, Lemma 5.2]", which is grammatical and correct for n = 5.
- **O5 (l. 824).** "no. 1" is added for Alf10.
- **O2 and O3 were not applied.** Their Old texts are unchanged, which is consistent with the ruling.

**Unchanged on purpose.** l. 174 (the definition of ‡), l. 696, l. 716 and l. 726 describe computations or their
provenance and remain accurate. A scan of the whole file for "130" finds only:
- the † statements (l. 161, 165, 176, 685, 708);
- the blind reconstruction's own range at l. 176;
- the descriptions of the k ≤ 64 computations (l. 696, 716, 724, 726).

### 4. The writer's flagged points

1. **† at l. 161, 165, 685 and 708, and the extended definition at l. 176.** Consistent with each other and with the
   record as corrected: `AUDIT.md`, "Coordinator's correction to the second-pass verdict"; the `NOTE.md` claims table,
   "VERIFIED (n ≤ 122)". This resolves my coordinator item 2.
2. **The merged text at l. 176.** Correct (§3). My R3 is verbatim, and the R1c, R2a and R2b changes fit around it
   without conflict.
3. **l. 622, the ‡ step with O3 and the new note.**
   - The O3 text is verbatim, with one addition: "since (R,0) has only one outer normal (Proposition 5.6(a))". The
     pointer is correct. Proposition 5.6(a) says that the equator is not a ridge. By the symmetry y ↦ −y, a
     nontrivial normal cone at (R,0) would contain an interval around π/2, on which h(π/2+β) = R cos β. That
     contradicts the expansion with r_e > 0.
   - Proposition 5.6 needs n ≥ 5, and Theorem 5.14 has n ≥ 6.
   - The covering argument is complete as written.
   - The new sentence "Both independent audits of the present version of this paper checked this argument" is true.
     It does not conflict with the unchanged ‡ definition at l. 174 ("not checked by any of the passes described
     here"), because l. 174 distinguishes the verification passes from the later independent audits of the paper. The
     ‡ therefore remains accurate.
4. **l. 539.** Correct (§3).
5. **The geometry option `heightrounded` (l. 3).** I measured both versions in scratch copies.
   - The text height changes from 650.43 pt to 646 pt, which is 10 pt plus 53 lines of 12 pt. The text width is
     unchanged at 469.76 pt.
   - The page count stays 25.
   - I inspected pages 5 and 24 as images: both are full text pages with normal margins and no visible gap.
   - The change is layout only.

### 5. Build and formalities

**Build.** A fresh build in a new `/tmp` directory, holding only a copy of `main.tex`, ran four passes, each with exit
code 0.
- 25 pages, 546804 bytes.
- The log has no warning, no undefined or multiply defined reference, no overfull or underfull box and no missing
  character. There is no "??".
- All 25 fonts are embedded.
- The text extracted from the fresh PDF is identical to that of the working-tree `main.pdf`.

**Formalities.**
- The author line (l. 46) and the PDF author field are exactly "Curated by Paata Ivanisvili". The creator and producer
  fields are empty.
- The acknowledgment (l. 820) is the required acknowledgment sentence, byte-identical to version 2.
- A scan of `main.tex` finds no other company, product or tool name, no e-mail address, and no `\thanks`, `\address`
  or `\email`.

### 6. Files added in `code_audit1_v2/`

`confirm_r1_audit1.py` (md5 `85f3b92565f5e7b3c8b877c3b30557b4`) writes `confirm_r1_audit1.txt` (md5
`58042e084c357ed005f3e62f229b5bb5`) in about 2 s. The output is deterministic: two runs gave the same md5. The script
does the following:
- reads the version-2 text from `/tmp` (extracted from commit `dc6bb2cf`, and checked by its md5);
- lists the changed lines;
- classifies every Old/New pair of both reports, taken from this report before this section;
- builds revision 1 with four passes in `/tmp`.

`check_fixes_audit1.py` and its output are unchanged. They document the check of version 2, and that script cannot be
rerun against revision 1, whose Old texts are gone.

STATUS: confirmation complete (PASS).

## Confirmation round (version 2, revision 2)

Date: 2026-12-10 (UTC), from 09:22 to 09:26. I checked revision 2 (commit `f825d04c`) against revision 1, as extracted
from commit `23aa78be`, and read the revision-2 note at the top of `STATUS.md`. I made no repository writes (no
staging, commits or pushes). I edited nothing except this section.

### Verdict: PASS

The single change is correct and introduces no error. Nothing else in the paper refers to the dropped count. The fresh
build is clean, and the formalities are met.

**md5s.**

| File | md5 | Notes |
|---|---|---|
| `main.tex` | `d532c4f5f21ad5882051fa22880051ee` | 876 lines, identical to commit `f825d04c` |
| `main.pdf` (working tree) | `1c08ee832bb9f05894d79fffd4b66677` | 25 pages, not committed, untouched |
| revision 1 base | `850fe1469e4d78235ab1b0834fdc783a` | at `23aa78be` |
| `STATUS.md` | `ac40f9eba3fab75709640a7c7c039db4` | as now committed |

**The only change.** The source diff against revision 1 is the single line 696 of Proposition 5.20. The clause
"(for k ≤ 64 there is exactly one such root if k is even and none if k is odd)" is removed, and the sentence now ends
"every other real root is less than −1."

**Why the change is safe.**
- The retained statement is exactly what the proof at l. 704 establishes. There 2 is shown to be the only real root
  greater than −1, and −1 is not a root.
- The record agrees. Hostile finding F6 (`audit_hostile_B.md`) supported the count by Sturm counts for k ≤ 60 only, and
  says that "only 'every other real root is < −1' is used later".

**No other reference to the count.** I searched the whole source for real roots, "such root", the parity of k and
k ≤ 64.
- The only remaining uses of real roots are the retained statement, its proof (l. 704) and l. 720. Line 720 uses only
  "the real roots of Q_k other than 2 are less than −1".
- At l. 176, the description of the incorporated hostile finding on "the real roots of Q_k in Proposition 5.20"
  remains accurate.
- The remaining "k ≤ 64" at l. 716 concerns simple roots, and those at l. 724 and l. 726 concern the root counts with
  positive real part and their provenance. None of them refers to the dropped count.

**My fixes still apply.** A copy of `confirm_r1_audit1.py` was run in `/tmp` on revision 2. R1–R7 are still applied
verbatim. Revision 2 differs from version 2 in 19 lines: the 18 lines of revision 1 and l. 696. The Old texts of my
declined O2 and of the other audit's O3 at l. 696 are gone with the clause. This is consistent with the ruling, since
no new mathematics is added. The stored `confirm_r1_audit1.txt` was not regenerated, and its md5 is still
`58042e084c357ed005f3e62f229b5bb5`.

**Build and formalities.** A fresh build in a new `/tmp` directory ran four passes, each with exit code 0.
- 25 pages. The log has no warning, no undefined or multiply defined reference, no overfull or underfull box and no
  missing character. There is no "??".
- All 25 fonts are embedded. The title and author fields are as before, with the author exactly "Curated by Paata
  Ivanisvili", and the creator and producer fields are empty.
- The extracted text is identical to that of the working-tree `main.pdf`.
- Compared with revision 1, only page 18 changes, and its first and last lines are unchanged, so no page break moved.
  The text extraction also differs in one display of the proof of Lemma 5.18 on the same page. That is a
  line-grouping artifact of the shifted vertical spacing: the source of the display is unchanged, and the two
  renderings of page 18 look the same apart from the shortened sentence.
- The author line and the required acknowledgment sentence are unchanged.

STATUS: confirmation of revision 2 complete (PASS).
