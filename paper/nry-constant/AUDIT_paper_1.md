# Audit of `paper/nry-constant` (Paper Auditor #1)

## Verdict: PASS WITH MINOR REVISIONS

The main theorem is correct and fully proved. κ = 0.0902865829580702808890… is the unique positive root of S(k) = 360k⁶+1992k⁵+3876k⁴−1890k³+129k²+34k−3. It is the best constant in the Nazarov–Ryabogin–Yaskin (NRY) inequality (\*\*), c_p(0)−c_a(0) ≤ 1/6, in exactly NRY's setting. The constant is not attained, and Gal(S) = S₆.

What I did:

- Checked every lemma by hand.
- Re-ran all seven programs. Every output was reproduced; the two branch-and-bound outputs differ only in their timing lines.
- Confirmed that the main certificate is rigorous: exact rational arithmetic, κ enclosed to 10⁻⁴⁸, and full coverage of the domain.
- Re-derived every displayed formula with my own code, and checked the geometry numerically to 60 digits.
- Verified the references and the writing rules.
- Compiled a temporary copy; it builds cleanly.

**No mathematical error was found.** The required changes concern three passages where the text claims more than the paper proves or the code checks.

Files audited: `main.tex` (sha256 `fe95ca7c9195d95b…`, 575 lines), `main.pdf` (`65a9a3dabd49e6ad…`), and `code/*.py`. All runs used copies under `/tmp/audit1/`; nothing in the repository was modified except this file.

---

## 1. Required changes

**R1. An unproved general claim about all near-extremal bodies.** This is in §1.3 (lines 105–109) and the caption of Figure 1(a) (line 146).

- *Problem.* The text says: "The near-extremal bodies are tall. After the vertical rescaling y ↦ y/ℓ … their left parts approach the pentagon …". This is a stability statement: every sequence of bodies with c_p−c_a → κ would have ℓ → ∞ and would converge, after rescaling, to the pentagon.
- *What the paper actually proves.*
  - The maximizer of J on F is unique (Lemma 5.2).
  - One explicit family, H_{ℓ,δ} in §6.3, approaches κ.
- *Why that is not enough.* Uniqueness in the reduced problem does not give convergence of shapes. That would need a stability version of each step in the chain J₀(w,h) ≤ Ψ(n′) ≤ Ψ(n\*), plus a compactness argument. None of this is in the paper.
- *Fix.* Write "Our near-extremal bodies (Section 6.3) are tall. After the vertical rescaling …, their left parts approach the pentagon …". In the caption write "(a) The limit shape of the left parts of the near-extremal bodies of Section 6.3 …". Alternatively, prove the stability statement.

**R2. The shear argument is only sketched, but it is presented as an independent confirmation.** This is in the abstract (line 46), §1.3 (line 150) and §5.3(b) (line 426).

- *Problem.* Remark 8.3 itself says "We sketch it". The following steps are not written out:
  - the proof of (8.2) ("an integration by parts that uses only the monotonicity of U′ and L′");
  - the "duality argument over the generators";
  - the "elementary reduction" to P(z) ≥ 0;
  - the claim that (8.2) is strict "for all sufficiently steep shears".
- *What the code covers.* `shear_algebra.py` checks identities, and `shear_certificate.py` certifies only P/(z−z₀)² > 0. Neither checks the reduction itself.
- *A small gap in the sketch.* (8.2) is stated for m ∈ (−½, 0), but it is applied with m = c_a(Q)+κ. The paper never notes that c_a(Q) ∈ [−½, −⅓], which is what makes this legitimate.
- *Effect.* Three statements overstate the status of this argument: "confirmed by two independent certificates based on different methods" (abstract), "confirmed by two independent methods" (§1.3), and "gives c_p(Q)−c_a(Q) < κ on 𝒬" (§5.3(b)).
- *Fix.* Either write the argument out in full (an appendix is enough), or describe it consistently as a sketch. Suggested wording:
  - Abstract: "The computer-assisted step is confirmed independently by a three-dimensional branch-and-bound in ball arithmetic, and we sketch a second proof of the upper bound by averaging over shears."
  - §5.3(b): "The alternative argument sketched in Remark 8.3 …".

**R3. The description of what `certificate.py` checks is slightly inaccurate.** This is §5.3, item 1 (line 413).

- *Problem.* The text says the program "checks the formulas in the proof of Lemma 5.2".
  - It does assert (5.3) and the stated formulas for a(t), b(t) and β.
  - It does not check the expanded form of D(t) displayed at line 380. It simply defines `D = 96*k*a2 - a1**2` (`certificate.py`, line 24) and never compares it with the display.
  - The Step 1 identities are checked by `algebra.py` (lines 26–28), not by `certificate.py`.
- The displayed D is correct; I verified it independently (§4).
- *Fix.* Add this line after line 24 of `certificate.py`:

  ```python
  assert sp.expand(D - (-144*k**2*(1 + t**2)**2 + 96*k*(t**5 - 3*t**4 + t**3 - t**2 + 2) - 16*(1 - t**3)**2)) == 0
  ```

  The appendix listing comes from `\lstinputlisting`, so it updates automatically, and the program's output does not change. Alternatively, reword item 1 to "checks (5.3) and the stated formulas for a, b and β".

## 2. Recommended changes (not blocking)

- **C1. Tests that are described but not shipped (line 421).** The mutation tests and the comparison at "121,500 random points" are not in `code/`. I reproduced equivalent tests (§3.4–3.5) and they behave as the paper says. Either ship the script or describe these as informal checks outside the supplied code.
- **C2. Running times** (lines 150, 421 and 425, the table at lines 525–531, and the `certificate.py` docstring). On this VM (8 vCPU) I measured:
  - `certificate.py`: 2.8 s wall-clock, of which 0.9 s is the SymPy import;
  - `shear_certificate.py`: 4.7 s;
  - `branch_bound_1/2`: 29 s and 27 s of CPU time.

  Say "a few seconds", or name the hardware.
- **C3. Line 445.** "Exact computation (example.py) gives" should read "Rigorous enclosures computed by example.py give". The program uses rational enclosures of square roots and rational approximations of (s\*, t\*), so the result is not exact.
- **C4. Line 406.** "All the inequalities checked numerically are strict" should read "checked by the computation (in exact rational arithmetic)".
- **C5. Line 150.** "positivity of three explicit polynomials in two variables" is inaccurate. The certified polynomials are b, D and D″ (in t only) and β and 12α−β² (in s and t). Say "a few explicit polynomials in one or two variables".
- **C6. Abstract, line 46.** "approached by tall, sheared pentagons and hexagons". The pentagons P_ℓ lie in 𝒬 but are not left parts of admissible polygons, as §6.3 itself says. Suggested: "approached by the left parts (hexagons) of tall, sheared admissible heptagons".
- **C7. Remark 8.1, line 481.** "the largest h allowed by the condition that w+h be nonincreasing" holds only among h that vanish on (−1, −t\*). For any c > 0, h = c + s\*·1₍₋ₜ\*,₀₎ is also allowed. Add that qualifier.
- **C8. Definition 3.1, line 208.** "w is nonincreasing" follows from "h nondecreasing and w+h nonincreasing". It is harmless and may be dropped.
- **C9. §5.3(a), line 425.** `branch_bound_1.py` uses m = s(1−t). The face {t = 1} of F, which is unbounded in s, collapses in these coordinates to {m = 0, t = 1}. So on that face Φ ≥ 0 follows only because F ∩ {t < 1} is dense in F and Φ is continuous, or alternatively from J(s,1,c) ≤ (2−√3)/3. One sentence would close this.
- **C10. Line 66.** In NRY's source, `**` is only a `\label` key. NRY's arXiv version (amsart with global equation numbering) numbers this inequality (1), and its Section 5 is titled "Proof of inequality (1)". I did not check the numbering in the journal version. Suggested: "establishes the inequality (1) of [NRY, arXiv version], which we denote by (\*\*)", or simply "which we denote by (\*\*)".
- **C11. Optional.** Adding `\pdfsuppressptexinfo=-1` removes the `/PTEX.Fullbanner` string ("… TeX Live 2023/Debian") from the PDF metadata. It is not a company name. The Author field is "Paata Ivanisvili", and Creator and Producer are empty.

---

## 3. Certificate programs (checklist item 2)

### 3.1 Re-runs

Each program ran in a temporary copy (`/tmp/audit1/paper/code`) with Python 3.12.3, SymPy 1.14.0, python-flint 0.9.0 and mpmath 1.3.0.

| program | output compared with stored `*_output.txt` | time here | paper |
|---|---|---|---|
| `certificate.py` | byte-identical | 2.8 s | 1 s |
| `algebra.py` | byte-identical | 1.9 s | 2 s |
| `example.py` | byte-identical | 0.1 s | 1 s |
| `shear_algebra.py` | byte-identical | 1.8 s | 1 s |
| `shear_certificate.py` | byte-identical | 4.7 s | 3 s |
| `branch_bound_1.py` | identical except the timing line; exit 0 | 29 s CPU (88 s wall, run concurrently) | 40 s |
| `branch_bound_2.py` | identical except the timing line; exit 0 | 27 s CPU (80 s wall, run concurrently) | 30 s |

Branch-and-bound statistics:

- `branch_bound_1`: 113,105 "rest" boxes and 1,929 "slab" boxes (≈115,000, as the paper says); 32 boxes in the small box B; maximum depth 40; smallest certified lower bound of Φ on a rest box 4.9046·10⁻¹⁰.
- `branch_bound_2`: 143,665 certified boxes and 2,532 boxes discarded because they lie certainly outside F′ = F ∩ {st ≤ 8} (≈146,000 in total, as the paper says); 64 boxes in B; maximum depth 46.

### 3.2 Rigor of `certificate.py`

**Exact algebra.**
- (4.4) is recomputed from the moment formulas (4.1).
- (5.3), a, b and β are asserted, and D is derived from a and b.
- In ℚ[T]/(p₆), with k = q(T), the following all reduce to 0: Φ(σ(T),T,0), D, D′ and S(q(T)).
- A Sturm count shows that S has exactly one positive root.

**Enclosure of κ.**
- 160 exact bisections of p₆ on [0,1]. p₆′ has positive coefficients, so p₆ is increasing there. p₆ has no rational root, so no midpoint can be an exact zero.
- q has positive coefficients, hence is increasing on [0,∞). So K_L < κ < K_H, and K_H − K_L < 10⁻⁴⁸.

**Range bound.**
- Each polynomial is expanded exactly about the box centre.
- Each coefficient d_ij(k) is enclosed over [K_L, K_H] monomial by monomial; each monomial is monotone for k > 0.
- The returned value d̲₀₀ − Σ max(|d̲_ij|, |d̄_ij|) r_sⁱ r_tʲ is therefore a valid lower bound.
- All decisions are made in `fractions.Fraction`; no floating-point number enters any decision.

**Coverage.** I extracted every leaf with an instrumented copy.
- Step 2: the leaves cover [0, 0.212] ∪ I\* ∪ [0.234, 1] = [0,1], with 15 leaves outside I\* and 64 on I\*. The enclosure t_L < t\* < t_H lies inside I\*.
- Step 3: 203 leaves (11 of type C0, 65 of type C1, 127 of type C2) with total area exactly 16 = |[0,16]×[0,1]|. So the leaves tile the rectangle.

**Smallest certified lower bounds** (these match §5.3(4)):

| polynomial | where | smallest bound |
|---|---|---|
| D″ | on I\* | 15.7238 |
| D | off I\* | 2.9778·10⁻⁴ |
| b | off I\* | 0.3346 |
| β | C1 leaves | 5.9408·10⁻⁴ |
| 12α−β² | C2 leaves | 7.7250·10⁻⁶ |

**Logic at the tangency.** At t\* the argument combines two facts about the same κ:
- the exact identities D(t\*) = D′(t\*) = 0 with κ = q(t\*);
- D″ > 0 for every k ∈ [K_L, K_H], an interval that contains κ.

This is sound.

### 3.3 Rigor of `branch_bound_1/2.py`

- Computations use arb balls with dyadic box endpoints. κ is a certified ball computed from p₆ and q.
- Only certain ball comparisons are used for decisions. Bounds come from centred (mean-value) forms with ball gradients.
- On the small box B around p\* = (s\*, t\*, 0), two conditions are certified: the Hessian of Φ(·,·,0) is positive definite, and ∂_cΦ > 0. Together with the exact facts Φ(p\*) = 0 and ∇Φ(·,·,0)(p\*) = 0, these imply Φ ≥ 0 on B:
  - Φ(·,·,0) is convex on the box with a critical point at p\*, so it is nonnegative there;
  - Φ is increasing in c, so the bound extends to c > 0.
- `branch_bound_2` works with Φ/12, using Den = 24A(1+H), and handles st ≥ 8 by Step 1.
- `branch_bound_1` covers the face t = 1 only through the density argument of C9.
- **Verdict:** a rigorous independent certificate of Lemma 5.2.

`shear_certificate.py` is also rigorous:
- it computes z₀ ∈ ℚ(κ) from the first subresultant and checks that the subresultant does not vanish at κ;
- it checks P(z₀) = P′(z₀) = 0 exactly modulo S, and again with balls;
- it certifies P/(z−z₀)² > 0 on [2κ/(1−2κ) − 10⁻⁶, ½], with minimum about 0.0328.

What is missing for that argument is the mathematical reduction to P ≥ 0, not the computation (R2).

### 3.4 Mutation tests (instrumented copies)

The three mutations named in the paper each make the certificate fail, as the paper says:
- κ − 10⁻⁴ fails at t ≈ 0.1767;
- D − 10⁻³ fails at t ≈ 0.2118;
- β − 1/20 fails at (s, t) ≈ (1.025, 0.25).

Control mutations that leave the certified statements true pass, as they should: κ + 10⁻⁴ and β − 1/100.

One observation needs no change. κ − 10⁻⁶ also passes. Near p\*, the certificate relies on the exact tangency at the true κ rather than on the interval [K_L, K_H]. That is sound for the real program, but it means the κ-mutation is only a coarse sanity check.

### 3.5 Validation of the range bounds

I evaluated each polynomial exactly on all 271 certified boxes and intervals: at 40 random points per box plus every corner, with k drawn at random from [K_L, K_H]. That is 13,008 evaluations, with 0 violations. The smallest ratio of value to certified bound was 1.00000006.

---

## 4. Independent cross-checks (my own code, in `/tmp/audit1/work`)

**`indep_algebra.py`** (SymPy). Everything is derived from the moment definitions, not from the paper's programs. All 39 checks pass:
- (4.3), (4.4), Den = 24A(1+H) and (5.1);
- ∂_sJ = (1−t)e₁/N and ∂_tJ = s e₂/N;
- Res_s(e₁, e₂) = 576t²(t−1)²(t+1)(2t+1)(t²+1)⁴p₆;
- p₆: irreducible, increasing on [0,1], sign change;
- σ and q: e₁ ≡ e₂ ≡ 0 mod p₆; the numerator of J(σ,T,0) − q is divisible by p₆ and the denominator is not;
- the second root of e₁(·, t\*) is s ≈ 8.693, where e₂ ≈ −158 ≠ 0;
- S(q) ≡ 0; S is irreducible and primitive, with exactly 2 real roots, one of them positive; S(1/12) = −7031/41472 and S(1/11) = 25418/1771561;
- (5.3), the **expanded D**, and D(t\*) = D′(t\*) = 0;
- both Step 1 identities;
- ∂_cJ(p\*) = −β/Den = −0.0013500056;
- J(1, 1/5, 0) = 23/255;
- J(0,t,c) and its maximum (2−√3)/3;
- the minimal polynomials of s\* and ρ\* (irreducible);
- disc S = 2¹²·3⁵·31⁴·160621³, with 160621 prime;
- the factor degrees of S mod 13 are (1,2,3) and mod 23 are (1,5), both squarefree;
- S has no rational root (every candidate checked);
- disc_z P = 2¹⁵·3⁶k⁸S(k) as an identity in k.

The values t\* = 0.2228210516304186383938152, s\* = 1.050015107362527279784604 and κ = 0.09028658295807028088901409 agree with Lemma 5.1(c).

**Double root of P** (mpmath, 50 digits). z₀ = 0.4043397887087515896934704 = 1 + 2·lim c_p, to all 25 digits shown. The minimum of P/(z−z₀)² on [2κ/(1−2κ), ½] is 0.03281.

**`indep_geometry.py`** (exact rationals and mpmath at 60 digits):
- *Q₁.* Area 679/10; c_a = −79301/203700; c_p = −0.30055574796725979723918098…; c_p − c_a = 0.08874714844903868091496727…. This exceeds 1/12 + 0.0054 by 1.38·10⁻⁵.
- *Ω₁* is admissible by brute force: convex, no vertical side, unique leftmost point. Its maximal chord is 100, attained on [−1/5, 0], and slope 100 is the support slope.
- *The variant* has a unique longest chord, support slopes [199/2, 100], and c_p − c_a = 0.08865074788771634368…, as stated.
- *Lifting identity* (Lemma 3.2). On 400 random polygons in 𝒬, c_p − c_a computed from the vertices agrees with J₀(w,h) to within 1.9·10⁻⁶¹.
- *Near-extremal gaps.* ℓ·gap is 0.14085, 0.14359, 0.14386, 0.14389 for the hexagons and 0.09875 for the pentagons, matching §6.3.

**`global_J.py`**. A 161³ grid plus 3000 Nelder–Mead multistarts on F give max J = κ (to 10⁻¹⁶) at (1.0500151, 0.2228210, 0). The best other local maximum is (2−√3)/3, on {t = 0} with s + c = 2 − 2/√3, consistent with Remark 8.2. On the face t = 1, sup J = (2−√3)/3.

---

## 5. Mathematics, line by line (checklist item 1)

**The setting (§1.2, §2).**
- The quoted setting (lines 61–65) is verbatim from NRY's `Paper.tex`, lines 145–150. The quoted suspicion "1/12" (lines 72–74) is verbatim from line 179.
- (\*\*) is c_p(0) − c_a(0) ≤ 1/6, with E₀ counted in ∂Ω₀, as NRY specify ("the right vertical side E_t of Ω_t is included into P(t)").
- Definition 2.1 encodes exactly NRY's setting: a polygon, no vertical sides, projection [−1, ω] with ω > 0, and ℓ(0) = max ℓ.
- The 1/12 quadrilaterals are admissible, and their limit is 1/12 (c_a = −1/3, c_p → −1/4).
- Lemma 2.3:
  - (i)⇔(iii) via the supporting slopes;
  - (ii)⇔(iii) via concavity of U − L;
  - the slope interval [L′₋(0), U′₋(0)].
- Lemma 2.4(b):
  - the extended U is concave because (y_p − U(0))/ω < k ≤ U′₋(0);
  - no vertical sides, because a vertical side would lie on a vertical support line, x = −1 or x = ω, and Ω meets each of these in a single point;
  - ℓ(x) ≤ ℓ(0) for all x.

**Lemma 3.2 (lifting).**
- U (concave) and L (convex) are continuous on the closed interval, with monotone, integrable one-sided derivatives, so both are absolutely continuous.
- W = 1 − ∫ₓ⁰w, and w ≥ 0 because U′₋(0) ≥ L′₋(0).
- h is nondecreasing, since g₋ is decreasing and g₊ is increasing.
- The exact identities w + h = ½(g₊(u) + g₋(λ)) and w + 2h = √(ε²+u²) + √(ε²+λ²).
- length(∂Q)/ℓ = W(−1) + 1 + ∫(w + 2h) = 2 + 2H.
- The first moment of ∂Q is −W(−1) + ∫xw + 2X = −A + 2X, and c_a = M/A.

**Lemma 4.1.**
- The right-continuous modification, and ν_w ≥ ν_h.
- w(x) = μ_w((1+x, 1]) and h(x) = μ_h([0, 1+x]).
- The Tonelli identities, using ∫₋₁^{r−1}(1+y)dy = r²/2 and ∫₋₁^{r−1}(1−y²)dy = r² − r³/3.
- A ≥ ½ and μ_f ≥ 0.
- m₂(n′) = ∫r²dμ_w. Since 3 − r ≥ 2, M_{n′} ≤ M; since r² ≤ r, m₁(n′) ≤ ∫w ≤ 1.
- H and X are unchanged; the atom of μ_h at 0 is counted correctly.

**Lemma 4.2 (Markov–Krein reduction).** Its hypotheses are exactly what Lemma 4.1 produces.
- The degenerate case is handled.
- t ∈ (0, 1] because m₂ ≤ m₁; c ≥ 0 by Cauchy–Schwarz.
- Moments 0, 1 and 2 agree, and (s, t, c) ∈ F.
- The comparison cubic p(r) = (r−1+t)²(r−1) is ≤ 0 on [0,1] with zero set {1−t, 1}, and p − r³ has degree ≤ 2. Hence m₃(n′) ≤ m₃(n\*), with equality exactly when n′ is supported on {1−t, 1}.
- Ψ increases with m₃.

**Proposition 4.3.**
- P_ℓ ∈ 𝒬, since the upper slope (s+c)ℓ ≥ the lower right slope sℓ.
- w = c + s·1₍₋₁,₋ₜ₎ does not depend on ℓ, and μ_w = sδ₁₋ₜ + cδ₁.
- 0 < h ≤ ε on (−1, −t), and s ≤ h ≤ s + ε on (−t, 0).
- H → st and X → −st²/2.
- The edge cases t ∈ {0, 1} and ρ = 0 (vertices merge) are fine.

**§5 (the final inequality).**
- Lemma 5.1 is as in §4.
- a(t) > 0 on [0, 1), since 12κ < 2.
- Step 1: ½ ≤ A ≤ 1; c_a ≥ −½; J ≤ 3/(4(1+st)) ≤ 1/12 when st ≥ 8; and st < 8 implies s < 9.
- Step 2:
  - b > 0 gives α ≥ 24κ, and D > 0 gives α > 0;
  - on I\*, D″ > 0 together with the exact tangency gives D ≥ 0, with equality only at t\*;
  - so α(·, t\*) = a(t\*)(s − s\*)².
- Step 3: the cases C0, C1 and C2 are each correct. C1 uses Step 2; C2 completes the square.
- The combination of the three steps and the equality case are correct.
- Den > 0 on F.

**§6 (proof of the theorem).**
- *Upper bound:* valid on all of 𝒬.
- *Non-attainment:* the chain of equalities forces (s, t, c) = (s\*, t\*, 0). Then n′ is supported on {1−t\*, 1}, and equal m₀ and m₁ give n′ = n\*, so τ = 0 and μ_h = s\*δ₁₋ₜ\*. Hence h = 0 almost everywhere on (−1, −t\*), contradicting h > 0.
- *§6.3:*
  - the slopes of H_{ℓ,δ} are as stated, so it is convex, lies in 𝒬, and touches x = −1 at a single point;
  - p lies strictly between the support lines, so Lemma 2.4(b) yields an admissible heptagon;
  - h ≤ ε on (−1, −t) and h = √(ε²+s²) on (−t, 0); |ΔA|, |ΔM| ≤ δ.
- *§6.4:* see §6 of this audit.

**§7 (the explicit example).**
- Ω₁ = Ω_{100, 1/100} with (s, t) = (1, 1/5) and p = (1, 170).
- The side table is correct.
- The three squaring bounds hold.
- Using upper bounds in the numerator and lower bounds in the denominator correctly gives a lower bound, because every x̄ᵢ ≤ 0.
- −289490439009/963183833396 > −0.30055575, and the margin 0.0054138 > 0.0054.
- J(1, 1/5, 0) = 23/255 = 1/12 + 7/1020.

**§8 (remarks).**
- *Remark 8.1:*
  - A/ℓ → 0.682891700684 and length/ℓ → 2.46793094090;
  - c_a → −0.388116688604 and c_p → −0.297830105646;
  - ρ\* = 0.183950363088;
  - minimal polynomials as stated.
  - See C7.
- *Remark 8.2:*
  - the maximum (2−√3)/3, attained at c = 2 − 2/√3;
  - trapezoid side (2/√3 − 1)ℓ;
  - κ − (2−√3)/3 = 0.000970.
- *Remark 8.3:*
  - the Crofton identity and (8.1) hold;
  - the discriminant identity and z₀ − 1 = 2·lim c_p hold;
  - the steps that are only sketched are listed in R2.

## 6. The main theorem against what is proved (checklist item 3)

**The theorem matches the proof.**
- (i) The strict inequality for every admissible polygon is proved, in fact on all of 𝒬 (§6.1–6.2).
- (ii) Admissible heptagons approaching κ are constructed (§6.3).
- (iii) S is irreducible, Gal(S) = S₆, and κ is not expressible by radicals (§6.4).
- "κ_NRY = κ, not attained" follows.
- Nothing in the theorem is stronger than what is proved; the overstatements are only in the exposition (R1, R2).

**The polynomial and its root.** S is written identically in the abstract, in (1.2) and in all the programs. κ = 0.09028658295807028088… is its unique positive root, with 1/12 < κ < 1/11; the other real root is −0.13041….

**The Galois argument** (§6.4) is correct.
- 13 and 23 divide neither 360 nor disc S.
- Mod 23, a 5-cycle makes G doubly transitive.
- Mod 13, an element of cycle type (2,3) has a transposition as its cube.
- A doubly transitive group containing a transposition is S₆.
- [La, Ch. VII §2] states Dedekind's theorem for monic polynomials. The paper notes that the leading coefficient 360 is a unit mod 13 and mod 23, which justifies the reduction.
- ℚ(κ) = ℚ(t\*), so both fields have the same Galois closure, and Gal(p₆) = S₆ too.
- `algebra.py` reproduces all the data.

## 7. References (checklist item 4)

All references exist with the stated data, and each supports the claim it is cited for.

| key | status |
|---|---|
| [CFG] | Croft–Falconer–Guy, *Unsolved Problems in Geometry* (1991). Problem A25 is cited the same way by NRY and by MRTY. |
| [NRY] | Discrete Comput. Geom. **73** (2025), no. 4, 1016–1036, and arXiv:2305.15646. Confirmed by the authors' publication pages, by researchr (73(4):1016–1036), by DOI 10.1007/s00454-024-00650-0, and by MRTY's bibliography. Quotations are verbatim, and "Section 3" is NRY's "Outline of the proof of the upper bound". |
| [MTY] | Math. Ann. **390** (2024), no. 1, 1155–1169 (DOI 10.1007/s00208-023-02783-8, arXiv:2212.14456). Confirmed on Yaskin's and Tatarko's publication pages. |
| [MRTY] | arXiv:2611.11635 (2026). Title and authors confirmed. Its Theorem 1.1 proves \|⟨c(∂K)−c(K),u⟩\| ≤ D_n·w_K(u) and \|c(∂K)−c(K)\| ≤ D_n·diam K for all n, with D_n optimal and equal to the MTY constant. This is exactly the claim at line 57. It does not treat (\*\*). |
| [Jo] | IEEE Trans. Comput. **66** (2017), no. 8, 1281–1292: the standard Arb reference. |
| [KS], [KN] | Standard monographs on Tchebycheff systems and the Markov moment problem. Lemma 4.2 is proved in full, so these citations are only for attribution. |
| [La] | Lang, *Algebra*, revised 3rd edition, GTM 211 (2002), Ch. VII §2: Galois groups under reduction mod p. |
| [Sa] | Santaló (1976): Cauchy–Crofton formulas. |

## 8. Writing rules (checklist item 5)

- **Author.** The author line (line 40) and `pdfauthor` are "Paata Ivanisvili" only. There are no other `\author`, `\address`, `\email` or `\thanks` entries.
- **Company names.**
  - The only company names in `main.tex`, the PDF text and `code/` are on the permitted line 515: "This work was done with Grok Bot and Cursor agents."
  - Publisher names are omitted from the bibliography. "American Mathematical Society" ([KN]) and "IEEE" ([Jo]) are learned societies, not companies.
  - The PDF metadata is clean (C11 is optional).

## 9. Compilation (checklist item 6)

I copied the paper with `cp -r` to `/tmp/audit1/compile` and ran `latexmk -pdf` (Latexmk 4.83, pdfTeX TeX Live 2023).

- Exit code 0; 13 pages.
- No warnings: no undefined references, citations or labels, and no overfull or underfull boxes.
- `pdftotext` of the rebuilt PDF is identical to that of the shipped `main.pdf`. The files differ only in 68 bytes of timestamps and ID.
- The appendix listing is pulled from `code/certificate.py` by `\lstinputlisting`, and the output block printed there is identical to the program's output.
- The numbering of lemmas and sections matches the references in the code docstrings.

---

## Re-review of revised version

### Final verdict: PASS

The revision resolves all three required changes (R1–R3) and applies all eleven recommended ones (C1–C11). It also fixes the floating-point defect in Step 2 of `certificate.py` that the second report found. I found no new error.

In a fresh copy, all eight programs reproduce their stored outputs. The main certificate is now exact, as the paper says. The paper compiles cleanly to 14 pages.

What I re-reviewed:
- `main.tex` (sha256 `dea771f38fb28678…`, 572 lines) and `main.pdf` (`cc583163862998ac…`, 14 pages);
- `code/`, including `certificate.py` (`fe5467b87835241a…`) and the new `certificate_tests.py` (`64b30a4dc349af64…`);
- `REVISIONS.md`.

I diffed every file against the version of my first report and read every changed passage. I did not read `AUDIT_paper_2.md`. All runs used copies under `/tmp/audit1r/`.

### Correction to my first report

My first report was wrong about Step 2 of the old `certificate.py`. In §3.2 I wrote "All decisions are made in `fractions.Fraction`; no floating-point number enters any decision", and the summary called the certificate "exact rational arithmetic".

- **The defect.** Step 2 called `lower()` with the integer s-interval `(0, 0)`, so the centre `sc = (0 + 0)/2` was the float `0.0`. Every Taylor coefficient and every bound of Step 2 was then a float.
- **Confirmation.** An instrumented copy of the old program shows that 118 of its 841 range bounds were floats, all of them in Step 2: 64 for D″ on I\*, 26 for D and 28 for b. The 723 bounds of Step 3 were exact.
- **Consequence.** The conclusions of the old Step 2 were true, because its margins (15.7, 3.0·10⁻⁴ and 0.33, now recomputed exactly) exceed double-precision rounding error by many orders of magnitude. But the old Step 2 was not the rigorous certificate the paper described. My point-evaluation checks in §3.5 could not reveal this.

The revision fixes it; see "Exactness of the revised `certificate.py`" below.

### Required changes

**R1 is resolved.**
- Line 106 now reads "Our near-extremal bodies (Section 6.3) are tall …".
- The caption of Figure 1(a), at line 147, now reads "… of the near-extremal bodies of Section 6.3 …".
- No other passage claims anything about all near-extremal bodies. The two other occurrences, at lines 110 and 508, refer to the paper's own family.

**R2 is resolved.**
- The abstract (line 47) and §1.3 (line 151) now name only the branch-and-bound as an independent confirmation, and they call the shear argument a sketch.
- §5.3 (line 426) says that "the reduction itself is only sketched, so we do not count this argument as a confirmation".
- Remark 8.3 is retitled "An alternative argument by averaging over shears". It opens with "We only sketch it: several steps below are stated without proof, and the argument is not used elsewhere in the paper". Line 508 adds that "the other steps of the reduction are not checked by computer".
- The gap about m is closed at line 500, and I checked the argument:
  - φ is nondecreasing, so c_a ≥ −½;
  - φ(−1) ≥ 0, so φ/(1+x) is nonincreasing, and Chebyshev's inequality gives c_a ≤ −⅓;
  - hence m = c_a + κ ∈ (−½, 0).
- `shear_algebra.py` does exactly what line 508 now says; I read it line by line.

**R3 is resolved.**
- Line 25 of `certificate.py` asserts the expanded form of D.
- §5.3 item 1 (line 413) now lists exactly what the program checks.
- Line 411 assigns the Step 1 identities to `algebra.py`, where they are at lines 26–29.
- Line 411 also says that "the program checks that every range bound it computes is a rational number". This is the new `assert isinstance(lb, Fr)` in `lower()`, at line 72.

### Recommended changes (all applied)

| item | where | change |
|---|---|---|
| C1 | line 422 | `certificate_tests.py` is now shipped and described. |
| C2 | line 520 and the table | Times are processor times and are called indicative. |
| C3 | line 445 | "Rigorous enclosures computed by `example.py`". |
| C4 | line 408 | "checked by the computation, in exact rational arithmetic". |
| C5 | line 151 | "a few explicit polynomials in one or two variables". |
| C6 | abstract | "the left parts (hexagons) of tall, sheared admissible heptagons". |
| C7 | line 480, Remark 8.1 | The qualifier was added. |
| C8 | line 209 | The remark was kept and is now marked as a consequence ("hence …"). |
| C9 | line 424 | "hence on F by continuity". |
| C10 | line 67 | "numbered (1) in the arXiv version of [NRY]". |
| C11 | line 8 | `\pdfsuppressptexinfo` was added; the PDF has no PTEX keys. |

### New material checked for errors

- **Line 448, the Galois group.** Applying Dedekind's theorem to the monic integer polynomial 360⁵S(k/360) is correct:
  - it has the same splitting field as S;
  - its discriminant is 360²⁰·disc(S), and 360 = 2³·3²·5 is prime to 13 and 23;
  - it has the same factorization patterns mod 13 and mod 23, because 360 is invertible modulo both primes.
- **Line 424, `branch_bound_1`.** The description matches the code, and the argument is sound:
  - (1−t)Φ vanishes on {m = 0, t = 1};
  - the decomposition (1−t)Φ = (1−t)Φ₁ + mΦ₂ is asserted in the code;
  - positivity of Φ₁ and Φ₂ for m ≤ 2⁻¹¹ gives Φ ≥ 0 on F ∩ {t < 1};
  - the gradient of (1−t)Φ in (m, t) vanishes at p\*, so the small-box argument applies to this polynomial.
- **Line 422, `certificate_tests.py`.** I read the code.
  - Each mutation is required to fail inside the subdivision, through the depth-limit assertion.
  - Each mutation makes a certified statement false:
    - lowering κ by 10⁻⁴: J(p\*) = κ;
    - lowering D by 10⁻³: at t = 0.212, an endpoint of an interval that Step 2 must certify, D = 9.66·10⁻⁴ < 10⁻³ and b = −4.18 < 0;
    - lowering β by 1/20: at p\*, α = 0 and β − 1/20 < 0, so Φ < 0 for small c > 0.
  - The range-bound test makes 841 × (8 corners + 150 random rational points, with random rational k in [K_L, K_H]) = 132,878 exact evaluations, as stated.
  - It is a test, not part of the proof, and the paper says so.
- **Lines 520–539, the appendix.**
  - The stated software versions match the environment of my re-runs.
  - The output listing is now `\lstinputlisting{code/certificate_output.txt}` inside a `minipage`, which replaces the earlier inline copy. The contents are identical.
  - The appendix lists the revised `certificate.py`.
- **Numbering.** The lemma and section numbers cited in all docstrings match the compiled `.aux`: Lemma 5.2, §5.3, §6.3, §7, Remark 8.3, and Steps 1–3.
- **Unchanged material.**
  - The theorem, lemmas and proofs are otherwise unchanged.
  - No mathematical constant in `main.tex` changed. I compared every number in the old and new source. The only removals are the inline output copy and "121,500". The only additions are software versions, test counts, and 360 in the Galois remark.
  - The stored outputs of `certificate.py`, `algebra.py`, `example.py` and `shear_algebra.py` are byte-identical to those of my first report.

### Re-runs

I ran the programs in `/tmp/audit1r/paper/code`, a copy of the revised `code/`, with Python 3.12.3, SymPy 1.14.0, mpmath 1.3.0 and python-flint 0.9.0. Times are user plus system CPU; the two branch-and-bound programs ran at the same time.

| program | exit | output compared with stored `*_output.txt` | CPU |
|---|---|---|---|
| `certificate.py` | 0 | identical | 0.9 s |
| `certificate_tests.py` | 0 | identical | 9.5 s |
| `algebra.py` | 0 | identical | 0.7 s |
| `example.py` | 0 | identical | <0.1 s |
| `shear_algebra.py` | 0 | identical | 0.7 s |
| `shear_certificate.py` | 0 | identical | 1.6 s |
| `branch_bound_1.py` | 0 | identical apart from the CPU-time figure | 28.4 s |
| `branch_bound_2.py` | 0 | identical apart from the CPU-time figure | 27.3 s |

- **Changes from the stored outputs of my first report.**
  - In `shear_certificate`, one line changed on purpose: "Descartes sign changes of S(k): 3" became "positive roots of S (Sturm count): 1". The new line is backed by an `assert`.
  - The branch-and-bound outputs differ only in their timing lines.
- **Box counts, unchanged.**
  - `branch_bound_1`: rest 113,105, slab 1,929 and inB 32, with B certified by 302 sub-boxes.
  - `branch_bound_2`: 143,665 certified, 2,532 discarded and 64 inB.
- **Times.** All times agree with the table in Appendix A (lines 521–533).

### Exactness of the revised `certificate.py`

- **What changed in the code.**
  - Step 2 uses `Fr(0)` endpoints (lines 80, 85 and 87).
  - `lower()` asserts `isinstance(lb, Fr)` (line 72).
  - D is checked against its display (line 25).
  - The program has no float literals and no `float(...)` calls. Its only import from `math` is `comb`, which works on integers.
- **Type checks.** My instrumented copy also asserts, on each of the 841 calls, that every box endpoint, centre, half-width, Taylor coefficient d_ij and interval bound inside `lower()` is a `Fraction`.
  - Every check passes, and all 841 results are `Fraction`s.
  - The same instrumentation applied to the old program finds 118 float results.
- **Smallest certified bounds.** All are exact positive rationals, and they match §5.3 item 4:

| polynomial | where | smallest bound | certifications |
|---|---|---|---|
| D″ | on I\* | 15.72 | 64 |
| D | off I\* | 2.978·10⁻⁴ | 13 |
| b | off I\* | 0.3346 | 2 |
| β | C1 leaves | 5.941·10⁻⁴ | 65 |
| 12α−β² | C2 leaves | 7.725·10⁻⁶ | 127 |

- **Coverage.**
  - Step 2: the 15 intervals and the 64 pieces of I\* tile [0,1], and t_L < t\* < t_H lies inside I\*.
  - Step 3: the 203 leaves have total area exactly 16, and each of the 11 empty-fibre leaves satisfies s₀(1−t₁) > 1.
- **κ and S.**
  - κ is enclosed by 160 exact bisections of p₆, which is increasing on [0,1] with p₆(0) = −4 and p₆(1) = 36.
  - K_H − K_L < 10⁻⁴⁸.
  - S has exactly one positive root, checked by a Sturm count at line 35.

The statement at line 411, "exact arithmetic only … no rounding occurs", is therefore now true. Lemma 5.2 is certified rigorously by `certificate.py`, and independently by both branch-and-bound programs.

### Compilation and writing rules

I copied the paper with `cp -r` to `/tmp/audit1r/compile` and ran `latexmk -pdf` (Latexmk 4.83, pdfTeX, TeX Live 2023).
- Exit code 0; 14 pages.
- No warnings, no undefined references, and no overfull or underfull boxes.
- `pdftotext` of the rebuilt PDF is identical to that of the shipped `main.pdf`.
- Metadata: Author "Paata Ivanisvili", Creator and Producer empty, no PTEX keys.

The writing rules are still satisfied:
- The only author is Paata Ivanisvili (line 41).
- The only company names in `main.tex`, the PDF text and `code/` are on the acknowledgment line, now line 514: "This work was done with Grok Bot and Cursor agents."

No further changes are required.
