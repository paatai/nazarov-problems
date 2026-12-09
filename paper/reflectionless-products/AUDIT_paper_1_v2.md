# Paper audit 1, version 2 — `paper/reflectionless-products/main.tex` / `main.pdf`

Auditor: paper auditor 1 for version 2 (independent; `AUDIT_paper_2*.md` and `code_audit2_v2/` not read).
Audited version: `main.tex` md5 6456fde1d20cd480114a2c12c71c446c (source of commit b6464f15), `main.pdf` md5
d084f751d2a1cbeeb4feeaec2c0e9480 (both recomputed at the start). 30 pages. Version 1 (last source commit dffa07a0) is
final; the text diff `git diff dffa07a0 b6464f15 -- paper/reflectionless-products/main.tex` (419 insertions, 16
deletions) was read in full. Record read: `targets/ROLES.md`, `STATUS.md`, `targets/reflectionless-products/AUDIT.md`
(coordinator's verdict, second pass), `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md`.
Scratch files: `paper/reflectionless-products/code_audit1_v2/`. Third-party sources were kept in `/tmp` only.

Status: FINAL. **Verdict: PASS WITH FIXES** (two required fixes, both wording: F1 on how §1.7 describes the record, F2 on
the scope of two sampled claims in §9.3(k); neither affects a theorem or a proof; §9).

## 1. New statements and proofs against the record (item 1)

Correspondence with the verified claims of `AUDIT.md`: Theorem I = B1 + B1u, Theorem J = B2, Theorem K = B3, Theorem L =
B4 (with the blind reconstruction's sharper range κ ∈ (β, 1+β); κ = β is excluded since D(β) = 1), Proposition M = B7,
Conjecture 1 = B6, the Mellin sentence after Conjecture 1 = P5.1 (a sketch in the record). R7b is not in the paper. No
statement is stronger than the record. Every new proof was checked line by line.

- **Theorem I.** (i) trivial. (ii) W(t) = −1/p = −2/(2−β) for t > 0 by Lemma 8.3, W(0) = −∫_0^1 τ^{−β/2}dτ = −2/(2−β)
  directly; (H1) (density ≤ A^{β/2} on [−A, A]) and admissibility everywhere; Lemma 3.4. (iii) γ = β/2−1 by Proposition
  G(ii); every other γ ≠ β/2 by Lemma 8.3 (W_γ strictly monotone on (0, ∞)) and Lemma 8.1 on O = (0, ∞) with
  g = b_1 − b_2, b_1, b_2 ≥ 0 supported in (1, 2) and (3, 4): ℓ(g) = ∫b_2W dν − ∫b_1W dν ≠ 0. This needs no (H1) and closes
  both cases of the record tagged [sketch] (hostile m2). The ℝ^d consequence is correct ((s−d+1)/2 = β/2).
- **Lemma 8.3.** Admissibility statements correct. (a) the scaling identity W_γ(λt) = λ^pW_γ(t) + (λ^p−1)/p; the first
  range from the computation in the proof of Proposition G(i); the second range by u = 1/τ, the splitting
  1−(1−u)^{−β} = [1−(1−u)^{1−β}] − u(1−u)^{−β} and one integration by parts (boundary term u^{−p}[1−(1−u)^{1−β}] → 0
  since p < 1). The Beta form equals the Gamma form of the record and the continued Beta form of the constructor (§2).
  (b) logarithmic case correct. (c) the argument (B(·, 1−β) strictly decreasing; A ≥ B(γ+1, 1−β) > 0 for β−1 < γ ≤ 0;
  A = (γ/p)[B(γ, 1−β) − B(β−γ, 1−β)] for 0 < γ < β) is correct, and it agrees with the Gamma form, whose zeros on
  (−1, β)∖{β−1} are those of sin(π(β/2−γ)). Remark 8.4: correct, and the credit is exact (see the last bullet and §6).
- **Lemma 8.5.** Re-derived: Tonelli for 0 < x < β/2; h(z) = B(β−z, 1−β) − B(z, 1−β) =
  (Γ(1−β)/π)Γ(z)Γ(β−z)·2cos(πβ/2)sin(π(z−β/2)); ∫τ^{z−β}ρ dτ = −π/sin(π(z−β/2)); 2c_βcos(πβ/2)Γ(1−β) =
  sin(πβ)Γ(1−β)/π = 1/Γ(β); so c_β times the Mellin transform of F is −B(z, β−z), the Mellin transform of −(1+t)^{−β};
  uniqueness by the Fourier transform on the line Re z = x and continuity. Correct.
- **Theorem J.** The three contributions (atom −(1+t)^{−β}; density −m_0 + (1+t)^{−β}; c_βCν_{β/2} gives c_βCD) and the
  constants m_0 = c_βB(1+β/2, β/2), D = (2β/(2−β))B(1+β/2, β/2) re-derived; the difference vanishes iff
  C = (2−β)/(2β). (H1), admissibility and the ℝ^d consequence are correct.
- **Remark 8.6.** (a) correct. (b) W continuous on ℝ∖{−1} (locally bounded density), so W(0−) equals the value on the
  support and W(−1+) = +∞; consistent with Lemma 9.1 and the discussion of Problem 3, as the remark says. (c) checked:
  the ball Poisson kernel [Fa, (2.2)] (taken from [BGR]) has constant Γ(N/2)π^{−N/2−1}sin(sπ), which is c_β for N = 1,
  s = β/2; moving (−r, r) to (0, 2r) and letting r → ∞ gives c_βt^{β/2}(1+t)^{−1} at the exit point −1.
- **Lemma 8.7, (8.8), Lemma 8.9, Theorem K.** Checked line by line (the scale selection is in §2). The proof never divides
  by H(S) and uses H(S) > 0 only for large S, so the hostile's m5 issue (0/0) does not arise. The statement for
  ν([0,R]) = O(R^a), a < β, and Remark 8.10(b) (O(R^β(log R)^{−1−ε})) follow from the displayed Abel-summation formula.
  Remark 8.10(c) (Theorem K applies to ν_{λ,κ}, 0 < κ ≤ β/2, without (H1)) correct.
- **Relation of Theorem K to Theorem F (hostile m1).** l. 249 and Remark 8.10(a) say that Theorem K "contains the case of
  Theorem F in which supp ν is bounded from below or from above … but not Theorem F itself"; the abstract makes no
  containment claim; the Problem 2 discussion ("positive for finite ν (Theorem F) and, more generally, under the moment
  condition of Theorem K") is correct in its context supp ν ⊂ [0, ∞). All occurrences of "contain" (l. 249, 988, 1066)
  are correct.
- **Lemma 8.11, Theorem L.** (a) the two-sided bounds for the double sum, so (H1) holds iff κ > β/2; (b) the scaling
  identity (r = 1 is the only atom in (1/λ, 1], k(−1) = −1); (c) continuity by the Weierstrass test, D(β) = 1, D → −∞ as
  κ → 1+β by monotone convergence. (ii) the induction a_j = a_0 in both directions, (H1) since κ > β; (iii) κ < β by
  Theorem K, κ = β by a_{j−1} = a_j + 1. All correct.
- **Remark 8.12.** (a) q^{−β/2}k(1−q^{−1}) = −q^{β/2}k(1−q), so V(1) = 0; V(λt) = λ^{−β/2}V(t); (H1) fails at 0
  (Lemma 8.11(a) with κ = β/2): correct; the defect at 0 is explicitly "not proved". (b) numerical and labelled so; "We do
  not claim that the exponent in Theorem L(ii) is unique".
- **Proposition M.** Correct. Checked: the bound |Lφ(τ)| ≤ 4‖φ‖_* for |τ| ≤ 1 (using the weight in ‖φ‖_*, the split at
  u = 1 gives at most (β/(2−β) + 2 + 1/8 + 1/4)‖φ‖_* < 3.4‖φ‖_*) and the bound for |τ| > 1 (‖φ‖_{L¹} ≤ ‖φ‖_*); the cut-off
  η_R and ν([−R, R]) = o(R^{1+β}); m(ξ) = m(1)|ξ|^β; with φ̂ = 2πθ(−·)/m one gets Lφ = θ̂, so ν̂ vanishes off 0, ν = P·m_1
  and deg P < β; the last statement via Lemma 3.4. Remark 8.13: (a) matches [Fa, Theorem 1.1] with Fall's definitions
  (§6); the mollification, translation invariance of L and the Fubini step are correct. (b) correct.
- **§1.4, abstract, §1.5–§1.7, §9.** The statements on κ* are labelled numerical (l. 261, Remark 8.12(b), l. 1120).
  Problems 2 (half-line) and 4 (mixed) are marked "answered" and keep their numbers; their discussions are correct (the
  half-space example; the translate of ν^{(2−β)/(2β)} by 1 and ν_{λ,κ} are supported in [0, ∞)). The discussion of
  Problem 3 ("In Theorem J, the only bounded gap (−1, 0) has an atom at −1 and none at 0"; "In the example of Theorem J it
  does") is correct. Problem 6 and Conjecture 1 = B6 are correct; "By Theorem I, the exponent 1+β/2 would be sharp" is
  correct. The Mellin sentence is marked as not rigorous and not used. §1.6 Scope is correct. §1.7 overstates the
  hostile audit's finding (F1).
- **Credit of the classical identity.** Abstract ("the identity behind this is the classical fact that x_+^σ is
  σ-harmonic on the half-line"), l. 229, §1.5 l. 274 ([BV, §2.4], [AV, (2.15)], [AV, Difference 2.8]) and Remark 8.4. The
  reflectionless reading, the balance in Theorem J and Theorems K and L are called "new as far as we can tell",
  Proposition M "new in this context as far as we can tell" with the Fall route stated; the Poisson kernel in Theorem J
  is credited as classical. This matches the coordinator's verdict exactly.

## 2. The writer's flagged items (item 2)

- **Lemma 8.1: verified.** Tonelli gives ∫_I|k(t−τ)|dν(τ) < ∞ for ν-a.e. t ∈ I; for such t in the interior,
  |k(t−τ)| ≤ dist(t, ℝ∖I)^{−β} off I and ν is locally finite, so t is admissible; countable exhaustion of O. For g: the
  bound |W^{(J)}_ε(t)| ≤ ∫_I|k(t−τ)|dν + η^{−β}ν(J) + βR^{2+β}∫_{ℝ∖J}|τ|^{−1−β}dν follows from splitting J into J∩I and J∖I
  (|t−τ| ≥ η there) and (3.3); it is ν-integrable over supp g ⊂ I by the hypothesis; dominated convergence and Lemmas
  3.2 and 3.1(a) give ℓ_ν(g) = −∫g(W_ν + C_J)dν = −∫gW_ν dν, with absolute convergence.
- **Lemma 8.2: verified.** (a) |second difference| ≤ min(‖φ''‖u², 4‖φ‖_∞); for |τ| > 2A, u ≥ |τ|/2 and the bound
  2β(|τ|/2)^{−1−β}‖φ‖_{L¹}. (b) admissibility a.e. by Tonelli (2/(1−β)); local integrability of W with the bounds
  |t−τ|^{−β}+1 (|τ| ≤ 2A+2) and 2^{1+β}βA|τ|^{−1−β} (|τ| > 2A+2); Fubini, ∫φ' = 0, k(t−τ) = ±u^{−β}, integration by parts
  with vanishing boundary terms. The normalization remark L = (β/C_{1,β/2})(−Δ)^{β/2} agrees with Fall's definition
  (−Δ)^sφ(x) = C_{N,s} p.v.∫(φ(x)−φ(y))|x−y|^{−N−2s}dy.
- **Beta form in Lemma 8.3(a): correct; the 2.1·10⁻⁹ is a quadrature artefact, not a formula error.** Derived by hand, and
  recomputed with 50 digits (`beta_form_highprec.py`): at the 21 points of `code/check_powerfield_beta_form.py` the
  Beta, Gamma and continued Beta forms agree to ≤ 2.1·10⁻⁴⁸, and an independent quadrature of W_γ(1) + 1/p (tail ∫_2^∞
  by the binomial series, endpoint singularities moved to 0 and removed by a power substitution) agrees with the Beta
  form to ≤ 2.6·10⁻⁴⁸. At γ = 0.2925, β = 0.3 all four values print as −38.3131339091435156818625417564970907242792037
  (45 significant digits). Cause: `code/` substitutes u = w^M/2 with M = 40 on the far piece; at p = 0.9925 the integrand
  ~ −βu^{−p} becomes ~ w^{M(1−p)−1} = w^{−0.7}, still singular. The same quadrature with M = 40 at 50 digits is off by
  2.05·10⁻¹⁵; with M = 200, 400, 800 it agrees to 1.7·10⁻⁴⁹. With M = 200 at the script's own 30 digits, all 21 points
  agree to ≤ 6.3·10⁻³⁰ (run on a `/tmp` copy; only the three lines with p close to 1 change). The errors 2.8·10⁻¹⁶ and
  9.6·10⁻²⁷ at the other two points with p close to 1 have the same cause (w^{−0.5}, w^{−0.2}).
- **Scale selection in Lemma 8.9: verified.** (a) the three regions with bounds S^{1−β}N(S)², (2S)^{1−β}N(S)N(2S),
  2^βT(2S)H(S); (b) N(S) ≤ N(a) + (1+S)^β∫_{(a,∞)}(1+τ)^{−β}dν; (c) 2S_j = S_{j+1}/2 gives x_{j+1}² ≥ cS_0^β4^{jβ}x_j, i.e.
  y_{j+1}² ≥ y_j with b = cS_0^β4^{−2β}; log y_j ≥ 2^{−j}min(log y_0, 0) by induction, so y_j ≥ ½ eventually and
  N(S_j/2)(S_j/2)^{−β} ≥ (b/2)(2/S_0)^β, contradicting (b). In Theorem K, c = Λ/(8(1+2^{1−β})) from H(S) ≥ (S/2)N(S/2).
- **Remark 6.1(c): verified.** In [β−1, β) the field is constant on (0, ∞) only at γ = β/2 (Lemma 8.3(a)–(c); γ = β−1 is
  logarithmic), where (H1) holds; at γ = β/2−1 (H1) fails at 0. Consistent with Proposition G and Theorem I.
- **κ\*.** Uniqueness, location in (1+β/2, 1+β) and the limit λ → 1 are labelled numerical at l. 261, in Remark 8.12(b)
  and in the paragraph before Conjecture 1 (l. 1120). Independent recomputation (`spot_checks_JKL.py`, a binomially
  resummed form of D not used in `code/`): κ* = 1.27094647737428 for β = 0.5, λ = 2; exactly one sign change of D on a
  grid of 100 points of (β, 1+β) for all 12 pairs (β, λ) ∈ {0.3, 0.5, 0.8} × {1.25, 2, 5, 30}, with zeros in
  (1+β/2, 1+β) increasing in λ.

## 3. Independent computations (`code_audit1_v2/`, mpmath 1.3.0; not reusing `code/` formulas except where stated)

- `beta_form_highprec.py` → `beta_form_highprec_output.txt` (50 digits; §2).
- `spot_checks_JKL.py` → `spot_checks_JKL_output.txt` (30 digits):
  - Lemma 8.5 at β ∈ {0.3, 0.5, 0.8}, t ∈ {0.1, 1, 7.5}: residual ≤ 9.9·10⁻³²;
  - Theorem J: W(−1) − W(t) by direct quadrature equals c_βB(1+β/2, β/2)((2β/(2−β))C − 1) to ≤ 1.0·10⁻³⁰ for
    C ∈ {0, C*, 2C*}, three values of β, t ∈ {0.3, 2, 10};
  - Lemma 8.11(b) from the field series: |W(λ) − λ^{κ−β}(W(1)+1)| ≤ 3.2·10⁻³⁰ (β = 0.5, λ = 2, κ ∈ {0.5, 0.9, 1.27});
    D(β) = 1 to 5·10⁻³⁰ for all 12 pairs; κ* and the sign changes as in §2;
  - for all 12 pairs, |D(β/2)| ≤ 1.0·10⁻³⁰ and D < 0 at κ = βf, f ∈ {0.02, 0.1, 0.25, 0.4} (relevant to F2).
- `rerun_code.sh` → `rerun_code_output.txt` (§4).

## 4. Rerun of `code/` (item 5)

All 16 scripts were run on copies in `/tmp` (two at a time, `nice -n 10`, `timeout 600`, one thread each;
`check_atom_and_density_pairing.py` with its argument `16`, as recorded in its output). **All 16 stored outputs are
reproduced byte for byte**; every exit code is 0 and every stderr is empty; the longest run is `slab_atom.py` (112 s).
The numbers quoted in §9.3(i)–(k) were compared with the stored outputs and agree (e.g. 1.5146·10⁻²⁸ ≤ 1.6·10⁻²⁸,
2.21·10⁻²⁹ ≤ 2.3·10⁻²⁹, 2.04·10⁻⁹ ≤ 2.1·10⁻⁹, 5.68·10⁻²⁹ ≤ 6·10⁻²⁹, 6.35·10⁻²², 5.08·10⁻²¹, −0.181527136068,
−0.0884467768316, 1.97·10⁻³¹, 1.53·10⁻³⁰, ∓0.467258/0.417313/0.319848, 5.76·10⁻¹⁶, 2.53·10⁻¹⁵, max 2.02·10⁻²² at κ*, the
nine values κ* − 1 − β/2, −1.76·10⁻²³, −8.89·10⁻²⁴, 0.0253202647, 0.007086349324, −7.48338444629, −2.31272456247,
8.75·10⁻¹²), except for the scope of two claims in (k) (F2).

## 5. Consistency with version 1 (item 4)

- **Proposition G** (t_+^{β/2−1}dt): statement and proof unchanged (no diff hunk). Consistent with Theorem I: both fields
  are constant on (0, ∞), and only t_+^{β/2}dt satisfies (H1) at 0; explained at l. 229, l. 274 and in Remark 6.1(c).
- **"A vanishing field is not enough"**: the titles of Proposition G and of §6 are unchanged and remain correct. Item (6)
  of `problems/N060-full-description-of-reflectionless-measures-for/problem.tex` (same title, t_+^{β/2−1}dt) remains
  correct and was not edited. (`STATUS.md` gives the path as `targets/reflectionless-products/problem.tex`, which does not
  exist; see O2.)
- **Theorem F**: unchanged. Remark 5.2(b) is updated correctly (Theorem K tests against (R−|t|)_+ under the moment
  condition; Theorems I and L show the condition cannot be dropped).
- Problem 1 (Proposition M removes the periodicity assumption of Proposition H; still open), Problem 3 and the §9.3
  preamble are consistent with version 1.

## 6. References (item 3)

- **[BV]** (new). Crossref: Lecture Notes of the UMI 20, Springer 2016, doi 10.1007/978-3-319-28739-3; the arXiv
  journal-ref says the same. In arXiv:1504.08292v10 the section "An s-harmonic function" (x_+^s is s-harmonic on x > 0)
  is Section 3.4: the arXiv version numbers its Introduction as Chapter 1, and the section is the fourth of Chapter 3
  "An introduction to the fractional Laplacian". In the book, Crossref gives chapter 1 = "A Probabilistic Motivation"
  (pp. 1–5) and chapter 2 = "An Introduction to the Fractional Laplacian" (pp. 7–37), and [AV] (arXiv source l. 591)
  cites "Section 2.4 in [MR3469920]" (the book, bibliography entry at l. 5183) for an elementary proof of (2.15). The
  mapping "§2.4 of the book = §3.4 of arXiv v10" is therefore correct (printed book not seen; the evidence is consistent).
- **[AV]** (new). Crossref: book chapter, pp. 1–105, in "Contemporary Research in Elliptic PDEs and Related Topics"
  (editor S. Dipierro), Springer INdAM Series, 2019, doi 10.1007/978-3-030-18921-1_1 (no volume field). **Volume 33 is
  confirmed** by zbMATH Open, Zbl 1432.35216: "Springer INdAM Ser. 33, 1–105 (2019)", so the entry stays as it is. In the
  source of arXiv:1710.11567v3 (compiled in `/tmp` with the bibliography stubbed; numbers from the `.aux` file):
  (2.15) = label HHA, "(x_n)_+^s is s-harmonic in the halfspace"; (2.19) = label AHHA, (−Δ)^s u_s = const in B_1, followed
  by "(2.15) can be obtained from (2.19) by a blow-up at a point on the zero level set". The Differences have their own
  counter per section: 2.4 (label DIALL), 2.5 Harnack, 2.6 (label 009), 2.7 global regularity, 2.8 "Explosive
  solutions" (2.4 and 2.6 confirmed by the `.aux`); Difference 2.8 says that the derivative of x_+^s is x_+^{s−1} and that
  x_+^{s−1} is s-harmonic in (0, +∞). All three locators are correct.
- **[Fa]** (new). Crossref: PAMS 144 (2016), no. 6, 2587–2592, doi 10.1090/proc/13021; Zbl 1336.35355. Source of
  arXiv:1407.5934v2: Theorem 1.1 "Every s-harmonic function in ℝ^N is affine, and constant if s ∈ (0, 1/2]", with
  s-harmonic meaning u ∈ L¹_s (∫|u|(1+|x|^{N+2s})^{−1} < ∞) and ∫u(−Δ)^sφ = 0 for φ ∈ C_c^∞; normalization
  C_{N,s} p.v.∫(φ(x)−φ(y))|x−y|^{−N−2s}; ball Poisson kernel (2.2) with constant Γ(N/2)π^{−N/2−1}sin(sπ), from [BGR].
  Remark 8.13(a), Remark 8.6(c) and the normalization remark after Lemma 8.2 match.
- **[BGR]** (new). Crossref: "On the distribution of first hits for the symmetric stable processes", Blumenthal, Getoor,
  Ray, TAMS 99 (1961), no. 3, 540–554, doi 10.1090/S0002-9947-1961-0126885-4. Correct.

## 7. Author line, acknowledgment, names (item 6)

`\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 43) and `pdfauthor={Curated by Paata Ivanisvili}` (l. 5;
`pdfinfo` of the fresh build: "Author: Curated by Paata Ivanisvili"). The acknowledgment section (l. 1194) consists of
exactly the prescribed sentence, character for character, and the sentence occurs once in `main.tex`. A grep of
`main.tex`, `code/` and `code_audit1_v2/` (sources only) finds no other company or product names, no e-mail address (the only "@" is numpy's matrix product in `code/slab_atom.py`) and no
affiliation (the only "University" is "Cambridge University Press" in [Ma]).

## 8. Build (item 7)

Fresh build in `/tmp/rp_v2_audit1_build_MGdO` (new `mktemp` directory): four `pdflatex` passes of the audited `main.tex`
(md5 checked). Clean log: no warning, no overfull or underfull box, no undefined reference, no error; `rerunfilecheck`
reports that `main.out` has not changed (the only match for "warning" is the package name `infwarerr`). 30 pages; title
and author metadata correct, creator and producer empty. The workspace `main.pdf` (md5 d084f751…) also has 30 pages.

## 9. Required fixes (both wording; neither affects a theorem or a proof)

**F1 — §1.7 Verification (main.tex l. 282).** The hostile audit of the second pass reports "no fatal issue and no serious
mathematical issue", one serious attribution issue and nine minor fixes m1–m9, and says that every claim tagged [proved]
"holds as stated, or after a minor fix" (`audit_hostile_B.md` l. 12–13). Some of the minor fixes are mathematical slips
in the record (m3, a wrong exponent; m5, a missing hypothesis H(R) > 0; m9, an admissibility statement). "Found no
mathematical error" is stronger than the record.
Replace
"The audit found no mathematical error in the second pass; it required the attribution of the identity behind Theorem~\ref{thm:I} to the classical $\sigma$-harmonicity of $x_+^\sigma$, and a correct description of the relation between Theorems~\ref{thm:K} and~\ref{thm:F}."
by
"The audit found no fatal and no serious mathematical issue in the second pass; it required the attribution of the identity behind Theorem~\ref{thm:I} to the classical $\sigma$-harmonicity of $x_+^\sigma$ and, among nine minor fixes, a correct description of the relation between Theorems~\ref{thm:K} and~\ref{thm:F}."

**F2 — §9.3(k) (main.tex l. 1190).** The sentence is quantified over β ∈ {0.3, 0.5, 0.8} and λ ∈ {1.25, 2, 5, 30}, but
`code/check_geometric_hyperplanes.py` (function `low_scan`, l. 85–88) evaluates D(β/2) and D below β/2 only for
β ∈ {0.3, 0.8} and λ ∈ {1.25, 2, 30}; "D > 0 on (β/2, β] (sampled)" is covered for all 12 pairs (l. 72–74). The claims
are true (D(β/2) = 0 is proved in Remark 8.12(a), and `code_audit1_v2/spot_checks_JKL.py` confirms both for all 12
pairs), but the cited scripts do not show them.
Replace
"and $D>0$ on $(\frac\beta2,\beta]$ (sampled), $D(\frac\beta2)=0$ up to $10^{-25}$, and $D<0$ below $\frac\beta2$ (sampled)."
by
"and $D>0$ on $(\frac\beta2,\beta]$ (sampled). For $\beta\in\{0.3,0.8\}$ and $\lambda\in\{1.25,2,30\}$, moreover, $D(\frac\beta2)=0$ up to $10^{-25}$, and $D<0$ below $\frac\beta2$ (sampled)."
(Equivalent alternative: extend the loops at l. 85–86 of `code/check_geometric_hyperplanes.py` to all 12 pairs,
regenerate `check_geometric_hyperplanes_output.txt`, and keep the sentence if the new output supports "up to 10⁻²⁵".)

## 10. Optional suggestions (not required)

- **O1 (§9.3(i) and `code/check_powerfield_beta_form.py`).** Change `M = 40` to `M = 200` (l. 29), regenerate the output
  (only lines 8, 15, 22 and 24 change), and in l. 1188 replace
  "up to $3\cdot10^{-16}$ at $20$ of these points and up to $2.1\cdot10^{-9}$ at the remaining one, $\gamma=0.2925$ for $\beta=0.3$, where the quadrature is hardest;"
  by "up to $7\cdot10^{-30}$ at all $21$ points;". The present text is accurate as it stands.
- **O2 (`STATUS.md`).** Flagged item 2 can be closed (Zbl 1432.35216 gives Springer INdAM Ser. 33, pp. 1–105); flagged
  item 6 is a quadrature artefact (§2); the path in "Consistency with version 1" should be
  `problems/N060-full-description-of-reflectionless-measures-for/problem.tex`. The Beta form of A(γ) and its derivation
  are already in the record as Lemma 2.3 of `blind_reconstruction_B.md` (l. 128–146), so the row "Lemma 8.3" and
  flagged item 5 understate the record's coverage.
- **O3 (§9.3(k)).** One could add "(as it must be, by Remark~\ref{rem:L}(a))" after "$D(\frac\beta2)=0$ up to $10^{-25}$".
- **O4 (abstract).** "a product measure whose field is constant Lebesgue-almost everywhere" refers to the renormalized
  field W_ν of the one-dimensional factor; acceptable for an abstract.
- **O5.** Five script docstrings still use the record names (R1–R5, B2–B4); each has a mapping line (STATUS item 7).
  Harmless.

## 11. Verdict

**PASS WITH FIXES.** All new theorems (I, J, K, L), Proposition M and Lemmas 8.1–8.11 are correct as stated and agree
with the verified record without strengthening; the classical σ-harmonicity of x_+^σ is credited exactly; the relation of
Theorem K to Theorem F is described correctly; the four new references and all their locators are verified (including
INdAM Ser. 33); the scripts reproduce byte for byte; the build is clean (30 pages); the author line and acknowledgment
are exact. Required: F1 (§1.7, wording about the audit's finding) and F2 (§9.3(k), scope of two sampled claims).

## Confirmation round (version 2, revision 1)

Checked: source commit cbdcf906, `main.tex` md5 03e358babd4e8695467d7a9a9c014223 (equal to the committed source),
`main.pdf` md5 ecd5df847dd55a6c4de08101ce49f852 (working tree), 30 pages; `REVISIONS.md`, "Version 2, revision 1".

- **Text diff** (`git diff b6464f15 cbdcf906 -- paper/reflectionless-products/main.tex`): two lines changed, l. 282 and
  l. 1190. A script confirms that the revised source equals the version-2 source with exactly three substitutions: F1 and
  F2 of this audit (the "new" texts of §9, character for character; the old texts no longer occur) and the other
  auditor's Fix 1 (the two qualifications, inserted after "Propositions B, G and H" in the first-pass sentence). Nothing
  else changed.
- **F1 resolved** (l. 282), verbatim.
- **F2 resolved** (l. 1190), verbatim, in the restrict-the-sentence form. The restricted pairs are exactly those of
  `low_scan` in `code/check_geometric_hyperplanes.py` (unchanged), so every claim of §9.3(k) is now backed by the cited
  scripts.
- **Other auditor's Fix 1** (l. 282): correct against the first-pass record. (a) For the equally spaced members the blind
  reconstruction proved only "a linear piece of dimension 1 + dim ker J_y ≤ N−1" (`blind_reconstruction.md` l. 365–369),
  an upper bound. The first-pass hostile audit confirmed the exact description (`audit_hostile.md` l. 158–163: equally
  spaced support iff x is constant; w ∈ span(1, (−1)^j) by Lemma 3.5; this subspace lies in Z), which gives the dimensions
  3 (N even) and 2 (N odd) of Theorem D(iii). (b) The hostile audit rated Corollary 3.6 (now Corollary E) VALID WITH FIXES
  and asked for the precise "no finite list" wording (its F3; l. 181–187 and l. 343). The addition reads well next to F1:
  the two qualifications belong to the first-pass sentence, the F1 sentence says explicitly "in the second pass", and
  "The reconstruction proved …" still follows "In the second pass …".
- **Build.** Fresh four-pass build of the revised `main.tex` in `/tmp/rp_v2r1_audit1_build_baJL`: clean log (no warning
  apart from the package name `infwarerr`, no overfull or underfull box, no undefined reference, no error; `main.out`
  unchanged), 30 pages, Author "Curated by Paata Ivanisvili", creator and producer empty. The PDF embeds its creation
  date. Rebuilt with `SOURCE_DATE_EPOCH` set to 2026-12-09 04:40:00 UTC (the date stored in the working-tree PDF) in
  `/tmp/rp_v2r1_audit1_epoch_UesX`, it reproduces the working-tree `main.pdf` byte for byte (md5
  ecd5df847dd55a6c4de08101ce49f852).
- The optional suggestions O1–O5 were not applied; none is required.

**Verdict: PASS.**
