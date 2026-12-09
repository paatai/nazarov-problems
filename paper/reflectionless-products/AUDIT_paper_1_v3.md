# Paper audit 1 (independent), version 3: `paper/reflectionless-products/` (N060)

Audited: `main.tex` md5 `cdec107cf6cf0f859322115b261256b8` (identical to commit b1c0ab58), working-tree `main.pdf` md5 `f1a18bd486d4239f704fd26c9d1c4c86`, 42 pp. I read STATUS.md (version 3 section), `targets/reflectionless-products/AUDIT.md` (third pass and coordinator's verdict), `constructor_C.md`, `audit_hostile_C.md` and `blind_reconstruction_C.md`. I did not read any other auditor's report. I made no git writes and did not edit `main.tex`. Scratch work is in `code_audit1_v3/`.

## Verdict: PASS WITH FIXES

Theorems N, P, Q and S, and every lemma, proposition and remark of §§9–10, are correct as written. This includes the parts that are the writer's own:
- the domination bound in Proposition 9.5(a);
- the minimum principle in Lemma 10.2(d);
- the Riemann-sum argument for λ→1 in Theorem P;
- the Fejér/monotone-convergence justifications in Lemma 9.9 and Theorem S;
- the restriction κ>0.

Remark 9.6 is correct as written (see §2 below). The hostile fixes m1, m2, m3, m5 and m6 are applied. All six new scripts reproduce their stored outputs, and the clean build is byte-identical to `main.pdf`.

The four required fixes are wording only, with no change to the mathematics:
- the abstract misattributes the lower bound to the version-2 conjecture and calls (H1) "mild";
- ω₀ is used for d=2 but left undefined;
- one numerical check is described as if done by quadrature;
- one credit sentence attributes the writer's Fejér step to the blind reconstruction.

## Required fixes

Each old text occurs exactly once in `main.tex` (checked by script).

**F1. Abstract (l. 53).** Version 2 conjectured only that growth o(R^{1+β/2}) forces a single atom (Conjecture 1). The bound ν([0,R]) ≥ cR^{1+β/2} was posed there as "a stronger question", not conjectured. Also, "mild" conflicts with §1.5 ("The hypothesis (H1) is a genuine restriction"), and the body itself calls (H1) "the local integrability condition".

Old:
```
under a mild energy condition when the growth exponent is at least $\beta$, that reflectionlessness forces $\nu([0,R])\ge cR^{1+\beta/2}$ for large $R$, as conjectured in the second version of this paper;
```
New:
```
under a local integrability condition when the growth exponent is at least $\beta$, that reflectionlessness forces $\nu([0,R])\ge cR^{1+\beta/2}$ for large $R$, which settles, for these measures, the growth conjecture of the second version of this paper and the stronger bound asked there;
```

**F2. Opening of §9 (l. 1112).** Lemma 9.1(a),(b) use ω_{d−2} three times (ll. 1140, 1142, 1154). For d=2 this is ω₀ = H⁰(S⁰) = 2, but the convention is stated only for n ≥ 2.

Old:
```
Throughout this section, $\omega_{n-1}=\cH^{n-1}(S^{n-1})$ for $n\ge2$,
```
New:
```
Throughout this section, $\omega_{n-1}=\cH^{n-1}(S^{n-1})$ for $n\ge1$ (so $\omega_0=2$),
```

**F3. §11.3, item (n).** `check_selfsimilar_energy.py` computes this quantity from the two-mode formula proved in Theorem S, Q = (λ^{κ−β}−1)[Λ𝓑(κ) + (a²Λ/2)Re 𝓑(κ+2πi/Λ)], not by quadrature. Only the field differences E(t) at the 12 points are computed by quadrature.

Old:
```
for $a=0.6$ the quantity $\int_{[1,\lambda)}t^{\beta-2\kappa}(W_\nu(\lambda t)-W_\nu(t))\dd\nu(t)$, a positive multiple of the quadratic form $\sum_na_n|\hat\varrho_0(n)|^2$ of that proof, is positive
```
New:
```
for $a=0.6$ the quantity $\int_{[1,\lambda)}t^{\beta-2\kappa}(W_\nu(\lambda t)-W_\nu(t))\dd\nu(t)$, a positive multiple of the quadratic form $\sum_na_n|\hat\varrho_0(n)|^2$ of that proof, computed from the same two Fourier modes rather than by quadrature, is positive
```

**F4. §1.6, last paragraph (l. 317).** The blind reconstruction proves Σ_λ(1)>0 by Poisson summation with absolutely summable coefficients (its §3.6, via its Corollary 0.5(c)); it does not use Fejér's theorem. The Fejér justification is the writer's. The verification paragraph (l. 323) already says this correctly: "Poisson summation applied to the even part of the summand, which we justify by Fejér's theorem". §1.6 contradicts it.

Old:
```
the Fej\'er argument for $\Sigma_\lambda(1)>0$
```
New:
```
the Poisson summation argument for $\Sigma_\lambda(1)>0$ (which we justify by Fej\'er's theorem)
```

## Optional suggestions (not required)

- **S1. Remark 10.5(a).** The Fourier formula covers only β<κ≤1+β/2; for 0<κ≤β, Theorem Q rests on Theorem L(iii). Replace `this is a direct proof of Theorem~\ref{thm:Q}.` with `this is a direct proof of Theorem~\ref{thm:Q} for $\beta<\kappa\le1+\frac\beta2$.`
- **S2. §11.3(m).** The script's grid includes both edge lines Re z = β and Re z = 1+β/2, and uses Im z ∈ [−10⁵, −10⁻⁶]. This is equivalent because 𝓑(z̄) is the conjugate of 𝓑(z). A precise wording would replace `a $61\times111$ grid of the strip $\beta<\Re z<1+\frac\beta2$ with $\Im z\in[10^{-6},10^5]$` with `a $61\times111$ grid of the closed strip $\beta\le\Re z\le1+\frac\beta2$ with $|\Im z|\in[10^{-6},10^5]$`.
- **S3. §1.5 (l. 306).** In version 2 the formal Mellin computation was mentioned in the paragraph after Conjecture 1, not directly after Problem 6. Consider replacing `mentioned after Problem~\ref{prob:growth} in the second version` with `mentioned after Conjecture~\ref{conj:growth} in the second version`.
- **S4. Verification paragraph.** "honest precisions for the numerical checks" is unusual wording; for example, use "a statement of what the quoted precisions of the numerical checks mean".
- **S5. Verification paragraph.** "both checks confirmed Theorems N, P, Q and S": for Theorem N(i), the blind proved diffuseness only for κ>κ_D (its §3.1). The converse is elementary and was checked by the audit only. A qualifier like the one for Theorem D(iii) in the first pass would be fully accurate, but this is a one-line computation, so I do not require it.
- **S6. Lemma 9.1(c).** The derivative bounds added for m1 are no longer used by any proof (Lemma 9.9 uses Fejér; Theorem P uses only continuity and |h| ≤ C|u|^{−β}). Harmless; keep or drop.
- **S7. Packaging (coordinator).** The committed `main.pdf` at b1c0ab58 is still the version-2 PDF (30 pp.); the version-3 PDF exists only in the working tree. `code/__pycache__/` (git-ignored) can be deleted before the code directory is packaged.

## What I checked

### 1. The new part, line by line

**Lemma 9.1 (sphere field).**
- (a): the bound for the image measure ω_{d−2}(1−t²)^{(d−3)/2}dt, valid for all d ≥ 2 given ω₀ = 2.
- (b): absolute convergence off the sphere; scaling r^{−β}; the radial form by symmetry; the principal value via (w−z)·w = ½|w−z|²; 0 ≤ φ_δ ≤ φ(1) < ∞ (needs β<1).
- (c): the three bounds, smoothness, and |φ^{(m)}| ≤ C_m u^{−s−m} for u ≥ 2 (m1).
- (d): φ(0)=0; φ(u) ≤ −c₀u on (0,1) with c₀ = βω_{d−1}2^{−1−s}/d; positivity outside via subharmonicity of ∫|x−y|^{1−s}dσ.

**Lemma 9.2 (Kelvin).** The identity |ρe₁−y| = ρ|ρ⁻¹e₁−y| and positivity of φ^♯. Credited in §1.6 and in the proof (m6).

**Lemma 9.3.** Local finiteness; growth ≍ R^{d−1+κ} for all R>0; restricted growth iff κ<1+β; diffuse iff κ>κ_D (energy ∑λ^{j(2κ+2d−1−s)}); no translation invariance.

**Lemma 9.4.**
- Locally uniform convergence (θ = min(1+β−κ₁, d−1+κ₀)).
- Strict monotonicity on all of (1−d, 1+β), term by term.
- Σ_λ → −∞ as κ → 1+β.
- Σ_λ(κ_H) = φ(1) + ∑λ^{−js/2}φ^♯(λ^j) > 0, using κ_H − β = −s/2.
- (b): the limit of F^U_ε and the ε-uniform bound C(1+|i|)(1+|x|^{κ−β}).

**Proposition 9.5.**
- (a), domination (writer's own): the bound on S_i is integrable over B(0,R_f) because d−1+κ > 0 and d−1+2κ−β = 2(κ−κ_H) > 0. The outer part is handled by restricted growth and the oddness of K.
- (b), one-sphere test function: f = x₁χ(|x|) ∈ Lip₀ with ∫f dμ = 0. In the annulus U, μ|_U = σ, and Lemma `lem:local`(a) applies, since it only needs U bounded with dist(supp f, U^c) > 0. The self term is −φ(1)ω_{d−1}/d e₁. The other spheres give −λ^{j(κ−β)}φ(λ^{−j})ω_{d−1}/d e₁ (bounded kernel, Fubini, oddness). The sum is −(ω_{d−1}/d)Σ_λ(κ)e₁, valid for all κ_D<κ<1+β.

**Theorem N.** Exactly one zero κ* in (κ_H, 1+β); non-reflectionless elsewhere in that range.

**Lemma 9.7 (Mellin closed form).** Re-derived:
- integration by parts (all boundary terms vanish for 1−d<κ<β−1);
- polar coordinates with |e₁−ry| = |re₁−y|;
- the composition formula with a = 2−β and b = β−κ−1 (hypotheses 0<a<d, b>0, a+b = 1−κ < d hold);
- the Gamma identities, and continuation to the strip;
- real-axis signs: zero at κ=1, negative on (1, 1+β).

**Lemma 9.8 (phase).**
- ϑ_τ′ = Im ψ(x+iτ) = ∑τ/((x+k)²+τ²) via DLMF 5.7.6, decreasing;
- ∫₀¹ϑ_τ′ = π/2 from log Γ(w+1) = log Γ(w) + log w;
- the argument of 𝓜(1+iξ) lies in (−π/2, 0).

**Lemma 9.9 (Fourier series).**
- h ∈ L¹ with exponential decay; ĥ(ξ) = 𝓜(κ−iξ).
- h_e formula with a = κ−κ_D, re-derived from φ(v) = (1/2v)[(v²−1)q₂ + q₀]. Q₀ and Q₂ are even by Kelvin, and Q₂ ≤ C|u|^{−1−β}. Hence h_e is continuous with h_e(0) = φ(1).
- Fejér at x=0 gives the formula; at κ=1 all terms are ≥ 0, so the Cesàro means converge to the sum. Hence Σ_λ(1) > 0.

**Theorem P.**
- κ* > 1 from Σ_λ(1) > 0 and monotonicity.
- Continuity from joint continuity.
- λ→∞: |Σ_λ(κ₁) − φ(1)| ≤ C∑λ^{−jθ}.
- λ→1 (writer's own): Riemann sums of h with |h| ≤ C|u|^{−β} near 0, uniform continuity on δ ≤ |u| ≤ A, and uniform tails. The limit is 𝓜(κ₁) < 0.
- Range by connectedness; growth from Lemma 9.3(a).

**Lemma 10.1.** (a)–(d): growth ≍ R^κ, not a single atom; (H1) ⇔ finite off-diagonal β-energy on [1,λ²)² for κ>β/2, and (H1) fails for κ ≤ β/2; the scaling of W_ν and b_ν > 0; S_ν and V_ν(λt) = λ^{κ−β}V_ν(t).

**Lemma 10.2.**
- (a): splitting at 1; the identity theorem for G; residue 1 at β; the product form with h_β; the third form.
- (b) real-axis signs. (c) Stirling with DLMF 5.11.9.
- (d) right edge: the formula for Re 𝓑(1+β/2+iξ) re-derived.
- (d) left edge: the argument −π/2 + ∫_{β/2}^{β}[ϑ′(x) − ϑ′(x+1−β)] lies in (−π/2, 0).
- (d) interior, minimum principle (writer's own):
  - u ≥ 0 on ∂Ω∖{β};
  - u ≥ −M near the pole;
  - δ(T) ≤ CT^{β−1} by (c);
  - the barrier ε log(R_T/|z−β|) is positive on Ω_T;
  - letting ε→0 and then T→∞ gives u ≥ 0, and the strong minimum principle gives u > 0.
- The zeros at β/2 and 1+β/2: checked against Lemma 8.3 (𝓑(γ+1) = A(γ)).

**Lemma 10.3.** 𝓖 ∈ L¹ with decay e^{−c|u|}, c = min(α, 1−α); 𝓖̂(ξ) = 𝓑(κ+iξ) via v = e^{−u}; the even-part formula re-derived; 𝓖_e(0) = 1 = 𝓖(0), consistent with k(0) = 0.

**Theorem S.**
- κ<β: Theorem K, without (H1).
- κ=β: b_ν > 0 contradicts W_ν = c a.e.
- β<κ≤1+β/2:
  - V_ν = 0 a.e.;
  - the absolute-integrability bound (eq:Eabs), in three ranges of τ, using S_ν, (H1) on [λ⁻¹,λ²]² and restricted growth;
  - periodization, symmetrization, and Fejér plus monotone convergence give ∑a_n|ϱ̂₀(n)|² = 0 with a_n = Λ⁻¹Re 𝓑(κ+iξ_n) ≥ 0;
  - a₀ > 0 if κ<1+β/2;
  - the equality case κ = 1+β/2: by Fourier–Stieltjes uniqueness ϱ₀ is uniform, so ν = c t^{β/2}dt, which is reflectionless by Theorem I.
- The (H1) qualifier appears in the statement, in §1.5, in the abstract, in §11.1, in the scope paragraph and in Remark 10.5(c).

**Theorem Q and Remark 10.5.** Theorem Q follows from Theorems L(iii) and S: ν_{λ,κ} is λ-self-similar, satisfies (H1) for κ>β/2, and is purely atomic. In Remark 10.5(a) the Fourier formula for D gives D>0 on (β, 1+β/2], using the right-edge positivity at κ = 1+β/2. In (c), the density counterexample to (H1) holds by homogeneity (2−β−2γ ≤ 0).

### 2. Remark 9.6 (κ_D < κ ≤ κ_H)

Confirmed. Lemma 9.4(a) states strict monotonicity on all of (1−d, 1+β), so Σ_λ(κ) ≥ Σ_λ(κ_H) > 0. Proposition 9.5(b) is proved for every κ_D<κ<1+β (one-sphere test function; Lemma `lem:local`(a) on an annulus; R(fσ) is bounded near 0, where μ has finite mass because κ > 1−d). The integrability failure for κ ≤ κ_H (∑λ^{2j(κ−κ_H)}, j→−∞) correctly explains why part (a) needs κ>κ_H. The text is already a remark with a complete short proof. Both the remark and the sentence after Theorem N say it was checked by the adversarial audit only. This matches the blind's "I make no claim there" (its §6).

### 3. Hostile fixes

| Fix | Status | Where |
|---|---|---|
| m1 | applied | Lemma 9.1(c) states smoothness on (1,∞) and \|φ^{(m)}\| ≤ C_m u^{−s−m}, m = 0,1,2 (now unused, see S6) |
| m2 | applied | h_β in Lemma 10.2; c_β kept for Theorem J |
| m3 | applied | Covered cases after Theorem S and in Remark 10.5(c), including the uncovered density \|t−t₀\|^{−γ}, 1−β/2 ≤ γ < 1. The (H1) qualifier is everywhere it is needed; F1 removes "mild" |
| m5 | applied | §11.3 intro: precisions are observed deviations, not proved bounds. No quote rests on the constructor's Mellin offsets or on the audit's λ=10 direct-vs-Poisson discrepancy |
| m6 | applied | Kelvin inversion (§1.6, Lemma 9.2); Beta difference of Lemma 8.5 and σ-harmonicity (§1.6, Lemma 10.2) |

### 4. Citations

**[La].** The DOI 10.1007/978-3-642-65183-0 resolves on Crossref to N. S. Landkof, *Foundations of Modern Potential Theory*, Springer, 1972. In Crossref's chapter records, Chapter I ("Potentials and Their Basic Properties") is pp. 43–130, after an unnumbered Introduction (pp. 1–42). The composition formula is Landkof's (1.1.3) on p. 45; Di Fazio, J. Math. Anal. Appl. 163 (1992), cites it as "[LA, p. 45 (1.1.3)]". So "[La, Chapter I, §1]" is correct. "Springer, New York–Heidelberg" is the imprint as usually listed (Crossref gives Berlin–Heidelberg); both are acceptable.

**[DLMF].**
- 5.7.6 is ψ(z) = −γ + ∑_{k≥0}(1/(k+1) − 1/(k+z)), as used.
- 5.11.9 reads "as y → ±∞, |Γ(x+iy)| ∼ √(2π)|y|^{x−1/2}e^{−π|y|/2}, uniformly for bounded real values of x". The paper's "uniformly for x in compact intervals" is equivalent.

**JNRT, JN1, JN2, BV, AV, Fa.** Entries unchanged from the final version 2. All DOIs resolve on Crossref to the stated titles, authors, volumes, issues and pages:
- Mem. AMS 266 no. 1293;
- JEMS 21(2) 549–583;
- J. Anal. Math. 135(2) 599–638;
- UMI Lecture Notes 20;
- Springer INdAM 33 pp. 1–105;
- PAMS 144(6) 2587–2592.

### 5. Scope

- **Abstract and introduction.** They match Theorems N, P, Q and S apart from F1. The growth range (d, s+1) is (d, d+β). "Unique in an explicit range" is accurate. "In particular … (d+β/2, d+β)" is Theorem Q.
- **Problem 5 (`prob:nonproduct`).** Marked answered (negatively), with an accurate list of what remains open: non-geometric radii, cylinders, no symmetry, exponents γ ∈ (d−1, d). The list of known growth exponents (γ = d−1 or γ ∈ [d, d+β)) is correct.
- **Conjecture 1 (`conj:growth`).** Stated as proved only for λ-self-similar measures, under (H1) if κ ≥ β, and as open otherwise.
- **Numerical-only items** are labelled:
  - "κ* increasing in λ": sentence after Theorem P, Remark 9.10(b), §11.3(l);
  - uniqueness, monotonicity and limit of the zero of D: §1.4 paragraph after Theorem L, Remark 8.12(b), §11.1.
- **Verification paragraph.** It says three passes, and its third-pass account is accurate (see S5).
- **Title.** "…: product measures and concentric spheres" is appropriate: concentric spheres are the only non-product class studied. The running head and keywords are updated.

### 6. Version-2 material

The diff against v2 (`cbdcf906`) touches only:
- the title, abstract and keywords;
- §1.4 (Theorem L paragraph);
- the new §1.5;
- §§1.6–1.8;
- Remark 8.12(b);
- the new §§9–10;
- §11 (intro, Problem 5, the paragraph after Conjecture 1, the §11.3 intro and items (l)–(n));
- two new bibliography entries.

There are no hard-coded section or theorem numbers in the unchanged text; all cross-references are `\ref`s and resolve (no undefined references). Statements that v3 made obsolete were removed or updated: "Measures that are not product measures are not studied", the v2 sentence on κ ∈ (β, 1+β/2], and the numerical-only location of Theorem L's exponents.

### 7. Scripts

The md5s of all seven new files and their stored outputs match STATUS. I reran them on copies in `code_audit1_v3/rerun/` with `run_all.sh` (single-threaded, `nice -n 10`, Python 3.12.3, mpmath 1.3.0, numpy 2.5.5):

| Script | Time | Rerun output vs `code/` |
|---|---|---|
| check_halfline_symbol.py | 20 s | identical except the absolute script path in the two numpy warning lines |
| check_selfsimilar_energy.py | 15 s | byte-identical |
| check_halfline_poisson.py (+ tools) | 7 s | byte-identical |
| check_spheres_direct.py | 6 s | byte-identical |
| check_spheres_poisson.py | 156 s | byte-identical |
| check_spheres_exponents.py | 24 s | byte-identical |

Every figure quoted in §11.3(l)–(n) matches the outputs:
- (l):
  - 6.22e−31 ≤ 6.3e−31;
  - Kelvin identity ≤ 9.8e−28;
  - max |Σ(κ*)| = 9.5e−26;
  - the six values of κ* for (3, 2.5);
  - κ* differences ≤ 7.6e−15;
  - 36 Mellin points ≤ 2.32e−14;
  - 72 series points ≤ 1.27e−17;
  - 46/48 single sign changes, with the two d=4, λ=10⁶ exceptions at 0.0083 and 0.0099 from 1+β;
  - κ*(1.05) = 1.00076 and κ*(10⁶) = 1.28179.
- (m): 4.16e−21; no nonpositive grid value; no sign change exactly for λ=1.01, β ∈ {0.3, 0.5}; D = 5.31e−11; 27 points ≤ 1.19e−18.
- (n): 12 points ≤ 6.5e−16; the a=0 case ≤ 2.05e−16; Q > 0 (computed by formula, see F3).

**Independent checks.** These are in `code_audit1_v3/audit1_v3_checks.py` and its supplement `audit1_v3_checks_supp.py`, with outputs in the matching `*_output.txt` and `*_stdout.txt` files.
- φ is computed by direct angular quadrature, not from a closed form, with u−1 passed exactly near u=1.
- The first script uses the plain tanh-sinh rule, which is truncated at the endpoints. Where an integrand has a strong algebraic endpoint singularity x^γ, this costs digits (about eps^{γ+1}).
- The supplement removes every such singularity by a power substitution.

- **(A) Lemma 9.7, Mellin closed form vs quadrature of ∫u^{β−κ−1}φ(u)du.** Cases: (d,s) = (2,1.8), (3,2.9), (4,3.2), i.e. β = 0.8, 0.9, 0.2. The exponents are κ = 1−d+0.4, 0.5, 1, 1+β/2 and 1+2i. The values β = 0.8 and 0.9 are not covered by `check_spheres_poisson.py`.
  - First script, interior exponents: agreement 9e−19 to 6e−16 at κ = 0.5, 1 and 1+2i for β = 0.8 and 0.9, and at κ = 0.5 for β = 0.2.
  - First script, strip ends: 6e−10 to 4e−8.
  - First script, (4,3.2) with κ ≥ 1: here the integrand behaves like u^{−0.8} or u^{−0.9} near u=0, and the plain rule is off by 1.5e−4 (κ=1), 5.4e−2 (κ=1.1) and 1.5e−5 (κ=1+2i).
  - Supplement, with the singularities at 0, 1 and ∞ removed:
    - (2,1.8) and (3,2.9): 1e−17 to 4e−16 at both ends, except 2.6e−10 at κ=−1.6 for (3,2.9).
    - (4,3.2): 5e−9 at κ=1; 5e−10 at κ=1+2i; 4.8e−8 (relative 1e−9) at κ=−2.6.
    - (4,3.2) at κ=1.1, which is 0.1 from the end of the strip: 2.6e−6 at 18 digits and 6.7e−7 at 24 digits. The difference keeps shrinking as the quadrature is refined.
  - This confirms Lemma 9.7 at large β. The κ-independent offsets were quadrature artifacts, as the hostile said: the constructor's −2.7e−3 at (3,2.9), and the hostile's own −3.8e−4 at (3,2.9) and −1.0e−6 at (2,1.8). A naive evaluation, with u−1 recomputed from u at 18 digits, reproduces offsets of order 1e−5.
- **(B) Lemma 9.1(c),(d) and Lemma 9.2 on grids**, for (d,s) = (2,1.2), (2,1.9), (3,2.5), (5,4.8). All checks return True:
  - φ ≤ −c₀u on (0,1);
  - both bounds of Lemma 9.1(c);
  - φ > 0 on (1,∞);
  - ρ^sφ(ρ)+φ(1/ρ) > 0, with minimum on the grid between 5.7 and 26;
  - φ(u)/u at u = 1e−4 agrees with −βω_{d−1}/d to relative 1e−8, the size of the O(u²) correction.
- **(C) Lemma 9.9 at κ=1.** This compares the direct sum Σ_λ(1) with (2/Λ)Σ_{n≥1} Re 𝓜(1+iξ_n), for (3,2.9,λ=2), (2,1.8,λ=3) and (4,3.2,λ=10).
  - The first script's relative differences (6.8e−3, 4.0e−5, 7.5e−8) come from the j=0 term φ(1). Its angular integrand behaves like t^{−β} at t=0, and the plain rule gives φ(1) = 33.4637 instead of 33.6708 at (3,2.9).
  - The supplement uses the exact value φ(1) = ω_{d−2}2^{d−2−s}B((d−s)/2,(d−1)/2), which a substituted quadrature confirms to 12 digits. It also uses a two-term fit of the Fourier tail.
  - With both, the two sides agree to relative 3.1e−7, 1.4e−7 and 1.1e−7, and all are positive.
  - Re 𝓜(1+iξ_n) > 0 for n < 60 in all three cases.
- **(D) Lemma 10.2(a)–(d)**, for β = 0.3 and 0.9:
  - Beta form vs product form: 1.5e−18.
  - Defining integral vs product form: 1.4e−5 and 1.4e−3 with the plain rule; 4.8e−19 and 7.1e−19 with the singularities at 0, 1 and ∞ removed.
  - At 40 digits, (z−β)𝓑(z) − 1 is 3.24e−6 at z = β+1e−6 and 3.24e−12 at z = β+1e−12 for β=0.3. For β=0.9 the values are 3.2e−7 and 3.2e−13. So the residue is 1.
  - 𝓑(β/2) = 0 and |𝓑(1+β/2)| < 1e−18.
  - Re 𝓑 > 0 at all 390 points of a 39×10 grid of the open strip.
  - |𝓑(x+iy)|·y^{1−β} ≤ 3.0 for y ∈ [10, 10⁵].
- **(E) Lemma 10.3**, for (β,κ) = (0.5,0.9) and (0.8,1.4):
  - the even-part formula holds to 3e−17;
  - 𝓖̂(1.7) = 𝓑(κ+1.7i) holds to 1e−10 and 1e−8 respectively, the second limited by quadrature of the |u|^{−β} singularity.

None of these checks contradicts the paper. Every remaining difference is a quadrature or truncation error, and each one shrinks when the corresponding singularity or tail is handled more carefully.

### 8. Formalities

- **Clean build.** I copied `main.tex` alone to `/tmp/audit1_v3_build` and ran four `pdflatex` passes (TeX Live 2023). Every pass returned rc = 0. The log has 0 warnings, no undefined references and no overfull or underfull boxes.
- **PDF metadata.** 42 pages. pdfinfo Title "Reflectionless measures for Riesz transforms of codimension smaller than one: product measures and concentric spheres"; Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
- **Comparison with the working tree.** The build is byte-identical to the working-tree `main.pdf` after masking CreationDate, ModDate and /ID, and the extracted text is identical.
- **Author line and acknowledgment.** The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and pdfauthor matches. The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
- **No company names** in `main.tex`, the PDF text, or the new scripts and outputs, apart from the mandated acknowledgment. The companion references [RG] and [SM] use the curator line.

## Confirmation round (version 3, revision 1)

Checked: commit 2cfab2e8; `main.tex` md5 `38e02480a8f836736aee69e4205e9193` (the working tree equals the commit); working-tree `main.pdf` md5 `ef982c08fb0c937740525d6f2c2234aa`; 42 pp. I compared it with the audited `main.tex` (b1c0ab58) by `git diff`. I checked audit 2's fixes against the diff, the list in STATUS.md and the theorem statements, without reading `AUDIT_paper_2_v3.md`. I made no git writes and did not edit `main.tex`.

### Verdict: PASS

No fixes remain. The diff changes exactly six lines (l. 53, 317, 320, 1112, 1628, 1629), one for each fix location, and nothing else. The list in STATUS.md matches the diff.

### 1. Required fixes of this report

| Fix | Location | Status |
|---|---|---|
| F1 | Abstract (l. 53) | Applied verbatim: "under a local integrability condition when the growth exponent is at least $\beta$, …, which settles, for these measures, the growth conjecture of the second version of this paper and the stronger bound asked there;" |
| F2 | §9, first paragraph (l. 1112) | Applied, merged with audit 2's wording: "for $n\ge1$ (so that $\omega_0=2$)". This says the same as my "(so $\omega_0=2$)". The convention now covers every use: ω_{d−1} and ω_{d−2} for d ≥ 2 in Lemma 9.1, and ω_{d−1} = σ(S^{d−1}) in §11.3(l). |
| F3 | §11.3(n) (l. 1629) | Applied verbatim: "computed from the same two Fourier modes rather than by quadrature,". |
| F4 | §1.6 (l. 317) | Applied verbatim: "the Poisson summation argument for $\Sigma_\lambda(1)>0$ (which we justify by Fej\'er's theorem)". It is now consistent with the same paragraph's sentence on Fejér's theorem and with the verification paragraph. |

None of the four old texts remains in `main.tex`.

### 2. Merged fixes of audit 2, and the optional S2

None of them introduces an error, and the scope statements are now accurate.
- **ω_{n−1} for n ≥ 1.** Correct; see F2 above.
- **Abstract, last sentence.** "that are not self-similar" is deleted from the open question on growth rates. This makes the sentence accurate.
  - The old wording suggested that the growth rates of self-similar half-space measures are settled. They are not.
    - Theorem S excludes κ < 1+β/2 only under (H1) when κ ≥ β.
    - Which exponents occur is not determined. For the examples ν_{λ,κ} of Theorem L(ii), the uniqueness of the exponent, its monotonicity in λ and its limit as λ→1 are known only numerically (§11, after Conjecture 1).
  - The (H1) qualifier for κ ≥ β is in the abstract, as "when the growth exponent is at least $\beta$". For a λ-self-similar ν of exponent κ, ν([0,R]) is comparable to R^κ, so the growth exponent is κ.
- **§1.7 Scope (l. 320).** The new sentence reads "Theorem S gives the lower bound $cR^{1+\beta/2}$ for self-similar measures, under (H1) if the exponent of self-similarity is at least $\beta$". It matches the statement of Theorem S (l. 302–304: κ ≥ 1+β/2, and ν([0,R]) ≥ cR^{1+β/2} for all R ≥ 1, with (H1) assumed only for κ ≥ β). It also matches l. 273 and §11, which says that Conjecture 1 and the stronger question remain open for measures that are not self-similar and for self-similar measures of exponent κ ≥ β that violate (H1). The deletion of "and not self-similar" from the open question is consistent with this.
- **§11.3(m) (l. 1628), with S2.** The new text reads "a $61\times111$ grid of the closed strip $\beta\le\Re z\le1+\frac\beta2$ with $\Im z\in[-10^5,-10^{-6}]$, which also covers $\Im z\in[10^{-6},10^5]$ since $\cB(\bar z)=\overline{\cB(z)}$".
  - This is what `check_halfline_symbol.py` computes. Its grid includes both edge lines and evaluates at κ − iξ.
  - The symmetry holds because 𝓑 is real on the real axis, by its product form with real parameters.
  - My rerun of that script found no nonpositive value on this grid.

### 3. Build and formalities

- **Clean build.** I copied `main.tex` alone to `/tmp/audit1_v3r1_build` and ran four `pdflatex` passes. Every pass returned rc = 0.
  - The log has no warnings. Its only line containing "warning" is the banner of the `infwarerr` package.
  - There are no undefined references or citations, and no overfull or underfull boxes.
  - 42 pages.
- **Comparison with the working tree.** After masking CreationDate, ModDate and /ID, the build is byte-identical to the working-tree `main.pdf` (695000 bytes each). The pdftotext output is identical.
- **pdfinfo.** Title "Reflectionless measures for Riesz transforms of codimension smaller than one: product measures and concentric spheres"; Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
- **Author line and acknowledgment.** The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and `pdfauthor={Curated by Paata Ivanisvili}`. The acknowledgment (l. 1633) is exactly "This work was done with Grok Bot and Cursor agents."
- **No company names.** "an AI assistant" and "an AI assistant" occur once each in `main.tex` and in the PDF text, both in the acknowledgment. No other company or product names occur.

My optional suggestions S1 and S3–S6 were not applied. They are optional and do not affect the verdict.
