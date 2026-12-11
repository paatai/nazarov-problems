# Paper audit 2, version 5: uncentered-maximal-dimension (N029)

Audited: `main.tex` (md5 `16b788f4cf3856ce2dfe29ea3a601f54`, 1403 lines) and `main.pdf` (md5 `ddfa566fb26355ec3307e23dda62707b`,
42 pages), both as committed in `41e0c1f9`; `STATUS.md` (md5 `4d6876a43189e03cbb75adee007c4716`), section "Version 5" (lines 1–177);
`code/` at `41e0c1f9` (211 files). The md5 sums of `main.tex` and `main.pdf` match STATUS.md. Version 5 was compared with the final
version 4 (`main.tex` md5 `421f239b68ff08be1600b5727804b26c`, 1070 lines, commit `a5faad62`, extracted read-only with `git show`).

Record read, in `targets/uncentered-maximal-dimension/`: `AUDIT.md` (md5 `7f4b0786d32cf36bc7d7252533a1830c`: the coordinator's
sixth-pass verdict and the precision note after it), `constructor_F.md` (`1e9cbb1608bedfae15aef397704314db`), `audit_hostile_F.md`
(`1552366ec68cbe81e33c87c0de266d45`), `blind_statements_F.md` (`61a97d4fc17946990725b5b9a603f581`), `blind_reconstruction_F.md`
(`4b5407f651ac1207ff277fb7cc069f3a`) and `NOTE.md` (`ccda7e8e822df70c5c412a9ac8f5a1c9`); also `targets/ROLES.md`. Source:
`data/src/P107/main.tex` (md5 `74a8593051b2bff86a07d090f2fbb388`). To check one citation, Ball's lecture notes were downloaded to
`/tmp` only; nothing third-party was saved in the repository.

Not opened: auditor 1's report and the folder `code_audit1_v5/`, and the untracked files in the target folder that are not part of
the audited material.

Audit script: `code_audit2_v5/apply_fixes_v5.py` (one file, 4.4 KB). It runs only if `main.tex` has the audited md5. It checks that
every Old string below occurs exactly once, on the stated line. It then writes two patched copies to a `/tmp` directory: one with the
required fixes, and one with the required and the optional fixes O1–O6. It never modifies `main.tex`. For the reproductions I ran
fresh `/tmp` copies of the stored scripts and computed nothing new, following the owner directive.

## Verdict: PASS WITH FIXES

Section 8 is correct as a self-contained argument. I re-derived every step and found no mathematical error and no wrong constant.
This covers the chain of Theorem 8.2 (rays, lines, the one-dimensional lemma, Rademacher, caps), the measurability and Tonelli steps,
the three cap estimates, Theorem 8.11 and its integration in t, and the choice of n₀(p,λ) in Theorem 8.15.

The abstract, §1.3 (Theorem F and the paragraphs around it) and open problem 5 state the results for fixed λ < 1 correctly:

- Euclidean balls and cross-polytopes: a positive lower bound independent of n at every λ ∈ (0,1] and every p > 1, explicit except
  in finitely many dimensions, which rest on [IJN, Theorem 1].
- Every body: such a bound when λ is close to 1, with a threshold that depends on p (1 − λ_F(p) ∼ 1/(6(p−1))).
- Cubes: open for p ≥ max{1+λ, p_F(λ)} (Problem 8.23 isolates the missing estimate).

The markers follow the sixth-pass verdict and its precision note, and §1.4 describes the passes accurately. A clean rebuild
reproduces `main.pdf` byte for byte, and the formalities are satisfied.

The four required fixes are wording-level and local:

- R1: §8.4 quotes a Monte Carlo value below a proved lower bound without saying that it is within the Monte Carlo error.
- R2: a sentence after Problem 8.23 claims more about proof routes than Proposition 8.21 proves.
- R3: §8.3 calls the cube question at fixed λ < 1 "question (a)", which §1.1 defines only at λ = 1.
- R4: the proof of Theorem 8.11 uses a strict inequality that is false when ω = 0, a case the theorem allows.

With the four required fixes, and also with the optional fixes O1–O6 added, `main.tex` builds cleanly. Four pdflatex passes give
0 errors, 0 warnings, 0 undefined references, no overfull or underfull boxes, no "??" and 42 pages.

## Required fixes

### R1 (line 1201, §8.4, first paragraph): qualify the value 0.497

The paper says that for the cube in the cube the ratio Out_λ(U)/((1−λ)|U|) lies "between 0.497 and 0.519 for λ = 0.99, against the
bounds ½ of Proposition 8.8 and 1+2λ of Corollary 8.7(a)". The value 0.497 (n = 1 and n = 200 in
`check_F1_outside_mass_output.txt`) is below the proved lower bound ½. This is Monte Carlo noise. The "±0.0003" printed with
Out/|U| = 0.0050 is two standard errors for 2·10⁵ samples, so the standard error of the ratio is √(0.005·0.995/(2·10⁵))/0.01 ≈ 0.016.
The paper says "within the Monte Carlo error" only in the next paragraph, about the hostile audit's runs. STATUS.md (discrepancy 11)
says that the paper says it here.

Old:
```
and between $0.497$ and $0.519$ for $\lambda=0.99$, against the bounds $\frac12$ of Proposition~\ref{prop:cubeout} and $1+2\lambda$ of Corollary~\ref{cor:out}(a).
```
New:
```
and between $0.497$ and $0.519$ for $\lambda=0.99$, against the bounds $\frac12$ of Proposition~\ref{prop:cubeout} and $1+2\lambda$ of Corollary~\ref{cor:out}(a), within the Monte Carlo error (at $\lambda=0.99$ the standard error of the ratio is about $0.016$).
```

### R2 (line 1194, after Problem 8.23): drop the unproved conclusion

The paragraph ends: "its strengthening to a single lower level fails (Proposition 8.21), so a proof must use all levels below t".
Proposition 8.21 proves less. For each fixed α ∈ (0,1) and C < ∞ it gives an f for which the one-level terms plus C t D(αt) fail
to bound Ψ(t) on a set of levels of positive measure. It does not exclude a proof that uses several lower levels, a lower level that
depends on f, or an argument that is not level by level; Problem 8.23 is itself an integrated estimate. So "a proof must use all
levels below t" is not proved.

The discussion after Theorem F (line 196) states the proved content correctly: the outside mass at a level t "cannot in general be
paid by a single lower level αt". The clause comes from fact (iii) in §5.2 of the constructor's write-up. The hostile audit called
facts (ii) and (iii) correct without discussing this clause, and its fix X6 weakened a similar conclusion about proof routes in
Remark 8.24 ("It does not show that every use of the level-set inequality fails").

Old:
```
and its strengthening to a single lower level fails (Proposition~\ref{prop:tla}), so a proof must use all levels below $t$.
```
New:
```
and its strengthening to a single lower level fails (Proposition~\ref{prop:tla}).
```

### R3 (line 1138, end of the paragraph after Lemma 8.18): "question (a)" at λ < 1

§1.1 (line 79) defines question (a) as "the order of ε*(n,p,1) as n → ∞ for fixed p", as NOTE.md does. Line 182 and open problem 2
(line 1301) say that it has a positive answer. Line 1138 nevertheless calls the cube question at fixed λ < 1 "the open part of
question (a)".

Old:
```
whether it is positive for larger $p$ is the open part of question (a) for cubes and fixed $\lambda<1$.
```
New:
```
whether it is positive for larger $p$ is open; this is the analogue of question (a) for cubes and fixed $\lambda<1$.
```

Alternative: the coordinator may prefer the broader usage of the record, since the sixth-pass verdict speaks of question (a) "at
every λ ∈ (0,1]". In that case, instead of R3, broaden question (a) at line 79:

- Old: `the order of $\eps^*(n,p,1)$ as $n\to\infty$ for fixed $p$`
- New: `the order of $\eps^*(n,p,\lambda)$ as $n\to\infty$ for fixed $p$ and $\lambda$, above all for $\lambda=1$`

The source asks about every λ (the quotation in §1.1 shows this), and with this change lines 182, 1138 and 1301 read correctly as
they stand. Apply one of the two changes, not both. The script applies the line-1138 version.

### R4 (line 1071, proof of Theorem 8.11): "<" should be "≤"

Theorem 8.11 allows ω = 0 (it says "with ε/(2ω) = ∞ if ω = 0"), and the remark after the proof uses ω = 0 at λ = 1. For ω = 0,
"ωX < ω + ωη" reads 0 < 0. The contradiction with (8.12) still follows, because the inequality just before it,
A√(X(X−1)) < A√(2η), is strict (A ≥ 1 and 1 ≤ X < 1+η ≤ 2).

Old:
```
$\omega X<\omega+\omega\eta\le\omega+\frac\eps2$
```
New:
```
$\omega X\le\omega+\omega\eta\le\omega+\frac\eps2$
```

## Optional suggestions

These are exact replacements, each unique in `main.tex`, and all are included in the script's second patched copy.

- **O1 (line 256): the hostile audit's ratings.** The hostile audit rated Lemma F1b (Lemma 8.4) "VALID WITH FIXES", because the
  write-up's equality example was wrong for λ < ¼; every other item was VALID. The paragraph lists that fix two sentences later, so
  the text is accurate in substance.
  - Old: `found no fatal or serious error, and rated all results valid. It checked the statement and the proof of`
  - New: `found no fatal or serious error, and rated all results valid, Lemma~\ref{lem:oned} with a fix to its equality example. It checked the statement and the proof of`
- **O2 (line 256): the blind reconstruction's files.** The list of files given to the second blind reconstruction omits the role
  instructions, which it also read.
  - Old: `the five statements it was given, version~4 of this paper,`
  - New: `the five statements it was given, its role instructions, version~4 of this paper,`
- **O3 (line 191): where n₀ is defined.** Theorem F(c) uses n₀(p,λ) before it is defined.
  - Old: `The bound is explicit for $m\ge n_0(p,\lambda)$;`
  - New: `The bound is explicit for $m\ge n_0(p,\lambda)$ (Theorem~\ref{thm:ballslambda});`
- **O4 (line 184): exclude U = ∅.** The empty set gives the ratio 0/0.
  - Old: `Let $\omega_K(\lambda)$ be the supremum of $\Out_\lambda(U)/|U|$ over all such $U$`
  - New: `Let $\omega_K(\lambda)$ be the supremum of $\Out_\lambda(U)/|U|$ over all such non-empty $U$`
- **O5 (line 1138): the null set ∂Q.** For f = 1_Q and (1+λ)/2 ≤ t < 1 we have E_t = Q and U_t = int Q, so "E_t ⊂ U_t" and "f ≤ G
  on Z_t" fail on ∂Q. That set is null, and the proof of (8.13) goes through.
  - Old: `the proof of \eqref{eq:onelevel} applies,`
  - New: `the proof of \eqref{eq:onelevel} applies (the null set $\partial Q$, where $f=1>M_\lambda f$, does not matter),`
- **O6 (line 1112, Remark 8.16): credit for the misprint.** The blind reconstruction also found the misprint in the source
  (`blind_reconstruction_F.md`, line 274: "IJN put it in the denominator").
  - Old: `Both points are routine to repair, the blind reconstruction supplied a repair of the second,`
  - New: `Both points are routine to repair; the blind reconstruction found the first independently and supplied a repair of the second,`

STATUS.md (not part of the paper):

- **O7 (line 9, and lines 502, 600 and 880 in older sections).** STATUS.md quotes the prescribed acknowledgment sentence verbatim.
  ROLES.md permits that sentence only in the paper's Acknowledgments subsection, besides the README intro sentence. Replace each
  quotation, including its quotation marks, by the words "the prescribed acknowledgment sentence".
- **O8 (line 21).** The md5 given for `AUDIT.md`, `82ee75527cf86069b5b97efa6a215591`, is that of the version before the precision
  note. The note (five appended lines) was committed together with version 5 in `41e0c1f9`; `AUDIT.md` is now
  `7f4b0786d32cf36bc7d7252533a1830c`. A read-only `git diff de491ead 41e0c1f9` shows that the note is the only change.
- **O9 (line 121, discrepancy 11).** "The paper says 'within the Monte Carlo error'" becomes true only once R1 is applied.

## Checks performed

### 1. Version 4 → version 5

A word diff shows that the changes outside Section 8 are the following:

- the macros `\cE` and `\Out`, subject class 52A20 and the keywords;
- the abstract and the last sentence of §1.2;
- in §1.3: Theorem F with the paragraphs around it, the renaming of Theorems F, G, H to G, H, I (labels unchanged) and the paragraph
  after Theorem I;
- in §1.4: the credits, novelty and search sentences, "six verification passes" and the new paragraph on the fifth and sixth passes;
- the organization paragraph (§1.5), Remark 7.8(1), Remark 11.1 and the end of Section 11;
- open problem 5;
- in Section 13: the rerun sentence, the renaming note and three new items;
- the bibitems [Ba97] and [Ga02].

No superseded claim of version 4 survives. Every statement that something is open for λ < 1 (lines 57, 196, 245, 1138 and 1311)
agrees with the new results.

### 2. Section 8, line by line

- **Preamble.** (8.1) is Lemma 6.1 with g = 1_Z, and Out_λ(U) ≤ ∫ρ = |U|. Out₁ = 0, since S₁(c)∖U lies in the null set
  c + δ(c)∂K.
- **Lemma 8.3.** (i) b_θ is lower semicontinuous: the proof projects along the compact factor [0,R], and the fix r ∈ (0,R] (X5) is
  in. Also b_θ ≥ δ. (ii) The polar formula gives the fraction 1 − (λb/δ)ⁿ ≤ 1 − λⁿ. (iii) Tonelli applies on a Borel set.
- **Lemma 8.4.** With q = (λ−μ)/(1−μ) ∈ (0,1), the bound |P_s| ≥ q(β−s) and the argument at s* are correct. The general equality
  example on [β−ℓ/q, β] gives |O| = |P|/q. At μ = 2λ−1 we have q = ½: the example is [β−2ℓ, β], with g(β−2ℓ) = 2λℓ ≥ 0 (fix X1).
- **a_θ and Lemma 8.5.** a_θ is Borel. Fubini along θ, the components (α_k, β_k), b_θ = β_k − s and a_θ = −g′ are correct.
- **Theorem 8.2.** δ is 1-Lipschitz for ‖·‖_K, so by Rademacher's theorem it is differentiable a.e. with h_K(−∇δ) ≤ 1. The fast
  directions form a cap of v = −∇δ(y). The Tonelli step gives the factor (1−λⁿ)(1−μ)/(λ−μ)τ_K(μ).
- **Lemma 8.6.**
  - (a) κ = (u+u′)/(2u′) ∈ (½,1] gives the convex-combination identity. Brunn–Minkowski in ℝⁿ⁻¹ shows that the section function is
    non-increasing, and the mean of a non-increasing function gives (h − s₀μ)/(2h) ≤ (1 − s₀μ)/2 for h ≤ 1.
  - (b) r² − 2μ²r + μ² is convex in r with endpoint values μ² and 1−μ², so it is at most 1−μ² when μ² ≤ ½. This is the argument of
    Ball's Lemma 2.2, checked in the notes themselves.
  - (c) The exponential representation of the cone measure is correct, E e^{s v r ξ} = 1/(1−s²v²) ≤ e^{2s²v²} for s ≤ ½, and s = μ/8
    gives e^{−nμ²/32}. Also P(T < n/2) ≤ e^{n/2}2^{−n} = (√e/2)ⁿ.
  - (d) The facet masses 1/(2n) give the formula, which is at least (1−μ)/2.
- **Corollary 8.7.**
  - (a) μ = 2λ−1 gives the factor 2, and s₀ = λ makes 1 − λⁿ cancel. The bound is (1−λ)(1+2λ) ≤ 3(1−λ), and for λ < ½ it is trivial
    since ω = 1 ≤ 2(1−λ).
  - (b), (c) μ = λ/2 gives the factor (2−λ)/λ. μ = λ/2 ≤ 1/√2, and the exponents nλ²/8 and nλ²/128 are correct.
- **Proposition 8.8.** Beyond the nearest facet the body has relative volume (1−λ)/2.
- **Remark 8.9.** It matches the blind reconstruction: (8/λ)τ_K(λ/4), and 6(1−λⁿ)τ_K(β) with β = 1 − 4(1−λ)/λ for λ > 4/5.
- **Lemma 8.10** is correct.
- **Theorem 8.11.**
  - The reduction to C_c⁺ (‡) uses the continuity of Lemma 2.1.
  - At one level: ⟨f⟩_{S_λ(c)} ≤ G(z_c) ≤ t, ρ ≥ γ on U_t and (t−f)_+ ≤ t on Z_t give (8.13).
  - Over all levels: the Cauchy–Schwarz inequality in t and the Tonelli bound (‖G‖_p^p − ‖f‖_p^p)/p give (8.12).
  - The gain: the root y₀ and the bound (√2A + √(2A²+4ωε))² ≤ 16A² + 8ωε give the first η; the second η holds up to R4.
  - At λ = 1, (8.12) is X(X−1) ≥ τ with s = 2 (‡).
- **Corollary 8.14.**
  - (a) The continuity argument is correct.
  - (b) λ(2λ²+λ−2) > 0 gives the threshold (√17−1)/4 = 0.78077…, so "0.7807…" is a correct truncation. p_F(0.8, 0.9, 0.95, 0.99)
    = 1.8547, 2.6917, 4.3599, 17.6942 agrees with `caps_highdim.txt`. λ_F(p) is well defined, the interval (λ_F(p),1) is open
    (fix X4), and the asymptotics are 1/(6(p−1)).
  - (c) 174 = 29·6 and 288 = 8·36; ε > 1/(6(p−1)) ≥ ω gives ε/(2ω) ≥ ½.
- **Theorem 8.15.**
  - n₀ is correct, including the log₊ case x < 1.
  - ω = (2−λ)λ/(4(1+λ)(p−1)) ≤ ε_B and ε ≥ 2ε_B − ε_B = ε_B. With the monotonicity of the first η this gives
    min{1, ε_B²/(4A₀²+2ε_B²)}.
  - The blind's thresholds are valid even when the logarithm is negative. For the cross-polytope, λ²/512 < 0.19.
  - (c) uses Theorem 8.2 at μ = λ/2.
  - [IJN, Theorem 1] is used only for finitely many dimensions (bodies). Positivity there plus the uniform bound for n ≥ n₀ gives
    inf ε* > 0.
- **Remarks 8.16 and 8.17.** The order λ²/(A₀²(p−1)²) and the range λ ≳ √(log n / n) are correct.
- **Section 8.3.**
  - Lemma 8.18 (a) and (b), including U_t = int Q (‡) and E_t = Q (fix X2).
  - The limit paragraph: ∫₀^{(1+λ)/2} t^{p−2}Φ ≤ p((1+λ)/2)^{p−1}J.
  - Lemma 8.19.
  - Remark 8.20: |Q| + D(t) ≤ (1 + 2/(1+λ))D(αt) for αt ≤ (1+λ)/4, and γ/(γ−α).
  - Proposition 8.21: every step, the order of the parameters (ε₁, R, the interval of levels, then ν → 0), and the uniformity of the
    o(1) terms.
  - Problem 8.23 implies min{1, γ²/(32A₀²(p−1)²), γ/(4Cp(p−1))}, and the estimate holds for p ≤ 1 + γ/(2ω) with C = ω/p.
  - Remark 8.24: the ratio α^{1−p}/γ > 1.

### 3. The answer for fixed λ < 1, as stated

I checked the abstract (line 57), §1.2 (line 86), Theorem F (lines 186–194), the paragraph after it (line 196), the paragraph after
Theorem I (line 245) and open problem 5 (line 1311). All say the same thing:

- balls and cross-polytopes at every λ ∈ (0,1] and every p > 1, explicit for n ≥ n₀(p,λ), with n₀(p,λ) → ∞ as λ → 0, so nothing
  is claimed for question (b) at a fixed n;
- every body for λ ∈ [λ_p, 1], or explicitly λ ∈ (λ_F(p), 1), with 1 − λ_F(p) ∼ 1/(6(p−1)), and p < p_F(λ) at a given λ ≥ ½;
- cubes open for p ≥ max{1+λ, p_F(λ)}, with the obstruction ω ≥ ½(1−λ) and the missing estimate Problem 8.23.

The thresholds' dependence on p and λ is stated correctly everywhere. The only wording issue is R3.

### 4. The source

- [IJN, Theorem 1] (`\label{mth}`) reads: for p ∈ (1,∞), n ≥ 1 and λ ∈ (0,1], there is A > 1 with ‖M_λ f‖_p ≥ A‖f‖_p for all
  0 ≤ f ∈ L^p. The body is any fixed centrally symmetric convex body (source §1.1). §1.1 of the paper, Theorem 8.15 and Remark 8.16
  use it exactly so, for one body at a time.
- "Lemma 1" is `\label{either}`, the first lemma under a global counter.
- The quotation in §1.1 (line 71) is verbatim.
- In the final computation for λ < 1, λ^{−n(p−1)} indeed stands in a denominator. The joint measurability of ψ(x,t) is not addressed
  in the source.

### 5. Markers (the definitions at line 258)

Raw counts in `main.tex`, including the three macro definitions, are † 56, ∗ 31 and ‡ 13, against 33, 21 and 10 in version 4. These
match STATUS.md. Section 8 has 19 † and 9 ∗. The three new ‡ are the continuity reduction (line 1053), the remark at λ = 1
(line 1074) and U_t = int Q (line 1135); each is new in the write-up and correct.

The placement agrees with the verdict and the precision note:

- **Marked † (hostile audit only):** Theorem 8.2 and Lemmas 8.3–8.6 as stated; C = 3; p_F(λ) and the write-up's thresholds and
  gains; the first η; Theorem 8.15(c), since the two-pass item R4 covers only balls and cross-polytopes; all of §8.3, with Problem
  8.23 marked † for the implication.
- **Marked ∗ (blind reconstruction only):** C = 29, the blind's thresholds and the second η, and Corollary 8.14(c).
- **Unmarked (both passes):** the existence of an absolute C in Corollary 8.7(a), which is R1; the exponential decay for balls and
  cross-polytopes (R2, which the blind proved with explicit exponential bounds); Proposition 8.8; Lemma 8.10; Theorem 8.11 and
  (8.12) (R3); inf ε* > 0 in Theorem 8.15 (R4); Corollary 8.14(a) (R5).

Lemma 8.6(b) and (c) carry † although the blind reconstruction proved the same bounds for closed caps: (b) in the weaker form
e^{−nμ²/2}, and (c) exactly, since (√e/2)ⁿ = e^{−n(log 2 − ½)}. It also noted the facet mass 1/(2n) behind (d). Marking them † is
conservative and follows the precision note, so no change is needed. Theorem F's markers agree with those of Section 8.

### 6. §1.4

- The fifth write-up is described as unaudited and unused; only the statements on cubes, which were re-proved in the sixth write-up,
  appear. This agrees with `README_code_F.md`, which notes that a formula in section 6 of `caps_highdim.py` comes from the fifth pass
  and is not used.
- The first sixth-pass blind reconstruction timed out (commit `16d270af`).
- The second blind reconstruction had a clean, isolated packet; its list of files is correct except for the omission in O2. It used
  its own flow route (Remark 8.9) and proved R1–R5 with no extra hypothesis.
- The eight hostile fixes, X8 optional, are described correctly and are all incorporated: X1 in Lemma 8.4, X2 in Lemma 8.18 and the
  limit paragraph, X3 in Theorem 8.15 and Remark 8.16, X4 in Corollary 8.14(b), X5 in Lemma 8.3, X6 and X7 in Remark 8.24 and the
  preamble of §8.3, and X8 in Remark 8.16.
- The novelty and search sentences match §6 of the hostile audit and name no services.
- "Rated all results valid": see O1.

### 7. Numerics (§8.4)

Every number in §8.4 agrees with the stored outputs:

- The write-up's file gives 0.599–0.669, 0.542–0.573, 0.520–0.536 and 0.497–0.519 (see R1). For the ball, 0.292, 0.182, 0.0148 and
  0.0000, then 0.0258, 0.0020 and 0.0000. For the cube norm with U a ball, 0.218, 0.0782, 0.0008 and 0.0000. The maximum over cubes
  with holes is 0.667, and the Lemma 8.4 test gives 0.866 with μ = 2λ−1.
- The hostile audit's files give: 225 cases with 4·10⁴ points; the maxima 0.776, 0.654, 0.560, 0.531 and 0.522 for the square
  norm; a rerun with 25 × 80000 = 2·10⁶ points, with excesses of 1.4% to 8.7%; 30 pairs and 2¹⁴ profiles, with the largest ratio
  1.0000; g < 0 for λ < ¼; caps for n ≤ 1000; frames, boxes and unions at most 0.677 ≤ 0.68; the algebra of Theorem 8.11 with smallest
  ratio 1.4002 (at least 1 is required) and the grid of thresholds with 0 violations; 75 polytopes (n = 2 to 6, 15 each) with largest
  z-score 1.18; the unsymmetrised excess 0.0067; and "consistent: True" in every case.
- The blind reconstruction's files give 0.630 over 96000 profiles and 0.536 over 48000; 4·10⁴ samples; 0.294, 0.078, 0.0001,
  0.0000 and 0.0000; 0.326, 0.166, 0.0067, 0.0000 and 0.0000; and the cube between 0.327 and 0.334.
- I reran `consistency_F4_Hb.py` and `check_F1_outside_mass.py` from a fresh `/tmp` copy, single-threaded under `nice`. Both exited
  with status 0 and empty stderr, in about 1 s and 22 s, and both outputs are byte-identical to the stored ones (md5
  `c5d9a4de…` and `99f2ca1c…`).
- For all eight `v5_rerun_*.txt` files, the diff against the stored output is empty once the `EXIT 0` line is removed; four stored
  outputs have that line. This is what §13 says, and "about 260 seconds" agrees with STATUS.md's 256 s.

### 8. Code

- All 26 new files have the md5 sums listed in STATUS.md.
- The copies are byte-identical to the originals in `code_F/`, `code_hostile_F/` and `code_blind_F/`, apart from the stated renames.
- `code/` has 211 files, none larger than 1 MB.
- `README_code_F.md` is accurate.

### 9. Build

I copied `main.tex` to a fresh `/tmp` directory and ran four passes of `pdflatex -interaction=nonstopmode -halt-on-error` with
`SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`. All passes exited with status 0.

- The PDF is byte-identical to the committed `main.pdf` (md5 `ddfa566fb26355ec3307e23dda62707b`, 42 pages, 784640 bytes).
- The final log has 0 errors, 0 warnings (the only match of "warning" is the package name `infwarerr`), 0 undefined references and
  0 overfull or underfull boxes. Passes 3 and 4 printed no warnings.
- The PDF text has no "??".
- `pdfinfo` gives the title of the paper and the author "Curated by Paata Ivanisvili", with Creator and Producer empty. There is no
  XMP metadata.
- Cross-references: the PDF numbering is Theorem 8.2, Lemmas 8.3–8.6, Corollary 8.7, Proposition 8.8, Remark 8.9, Lemma 8.10,
  Theorem 8.11, (8.12), (8.13), Corollary 8.14, Theorem 8.15, Remarks 8.16 and 8.17, Lemmas 8.18 and 8.19, Remark 8.20,
  Proposition 8.21, (8.22), Problem 8.23 and Remark 8.24. This matches the numbering map in STATUS.md.

### 10. Formalities

- The source has `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 51) and `pdfauthor={Curated by Paata Ivanisvili}`
  (line 6).
- The prescribed acknowledgment sentence appears exactly once in `main.tex`, in the unnumbered Acknowledgments subsection
  (line 1339), and exactly once in the PDF text.
- I scanned `main.tex`, the PDF text and the 26 new code files for company, product and AI-tool names, e-mail addresses, URLs and
  affiliations. The only hits besides the acknowledgment are `@{}` in table specifications, `@` as matrix products in the new
  scripts, and the open-source software names that were already in version 4 (§5 and §13).

### 11. Bibliography

- [Ba97], K. Ball, "An elementary introduction to modern convex geometry", in Flavors of Geometry, MSRI Publ. 31, Cambridge Univ.
  Press, 1997, 1–58, is correct. Its Lemma 2.2 is the upper bound e^{−nε²/2} for spherical caps, which I read in the notes; the
  paper uses the argument of its proof.
- [Ga02], R. J. Gardner, "The Brunn–Minkowski inequality", Bull. Amer. Math. Soc. (N.S.) 39 (2002), no. 3, 355–405, is correct.
- The [IJN17] entry keeps the note "Numbering of the arXiv version", which is consistent with item 4.
- No other bibitem changed.

## Confirmation of revision 1

**PASS.**

Checked: `main.tex` md5 `9d112e00dc76fd77fce3e27e0910f575` and `main.pdf` md5 `1d5dfbd162c913a5a97c157ec35a8109` (42 pages), as committed
in `9340ecbe`, against the audited version in `41e0c1f9`; `STATUS.md` md5 `05efbc392457b5316e489f119213b543`, its new top section
"Version 5, revision 1" and the lines it changed. I did not open the other auditor's report or folder. A read-only `git diff`
shows 11 changed lines in `main.tex` (184, 191, 192, 256, 1071, 1095, 1112, 1138, 1194, 1201 and 1203). They carry exactly the 14
listed replacements and nothing else.

### (a) My required fixes

- **R1 (line 1201)** is applied in merged form: "…and $1+2\lambda$ of Corollary 8.7(a); at λ = 0.99 the standard error of the ratio
  is about 0.016, so the values below ½ are consistent with Proposition 8.8." This is correct. The only values below ½ are the two
  values 0.497 at λ = 0.99, which are 0.003 below the bound, against a standard error of 0.016.
- **R2 (line 1194)** is applied in the other form: the clause now reads "so a proof cannot rest on one lower level at a fixed ratio".
  This is acceptable and is not an overclaim. Read per level, as the preceding words "its strengthening to a single lower level
  fails" indicate, it restates Proposition 8.21: for every fixed α and C the per-level bound fails for some f on a set of levels of
  positive measure. It cannot sensibly be read as an integrated statement. Integrated over t, one lower level at a fixed ratio is
  the same as all levels, since ∫t^{p−1}D(αt)dt = α^{−p}∫s^{p−1}D(s)ds = α^{−p}(X−1)‖f‖_p^p/p, which is Problem 8.23's own form.
- **R3 (line 1138, the line-1138 version)** and **R4 (line 1071)** are applied verbatim.

### (b) The 14 changes

Each change is correct, and none introduces an error or overclaim.

- **O2, O3, O4, O5 and O6** are verbatim.
- **O1 in the other form** ("rated Lemma 8.4 valid with a fix of its equality example and all other results valid") matches the
  hostile audit's table: VALID WITH FIXES for Lemma F1b only, every other item VALID.
- **† after Corollary 8.14 (line 1095).** The explicit range p < p_F(λ) is hostile-only in the sixth-pass verdict, as in Corollary
  8.14(b) and Theorem F(d).
- **Theorem F(d).** p_F(λ) = 1 + λ/((1+λ)ω(λ)) is now defined for 0 < λ < 1, with ω(λ) = min{1,(1−λ)(1+2λ)} from line 184. It agrees
  with Corollary 8.14(b) on [½,1), and it makes max{1+λ, p_F(λ)} in lines 245 and 1138 and in open problem 5 well defined for every
  λ ∈ (0,1). The claim stays restricted to ½ ≤ λ < 1 and carries †.
- **§8.4, the chain at λ = 0.25.** I parsed all 225 rows of `irregular_2d.txt`.
  - The last link (Theorem 8.2 ≤ Corollary 8.7(a)) fails in exactly the 45 rows at λ = 0.25 and in no other row.
  - There the script evaluates Theorem 8.2 at μ = max(2λ−1, 0) = 0, which is inside the theorem's range [0, λ). That bound is at
    least 1.92, against the trivial bound 1 of Corollary 8.7(a), so the new wording is accurate.
  - The other links hold within the Monte Carlo error. The one row with Out above the Lemma 8.3(iii) bound (square norm, thin frame,
    λ = 0.97: 0.0157 against 0.0152) is resolved by the 2·10⁶-point rerun (0.01488 against 0.01524). The line form and the gradient
    form estimate the same integral, so their differences are noise.
- **"by 1 to 9 per cent"** is correct: the rerun excesses are 1.4% to 8.7%.

### (c) Build

I copied `main.tex` to a fresh `/tmp` directory and ran four passes of `pdflatex -interaction=nonstopmode -halt-on-error` with
`SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`.

- All passes exited with status 0, and the PDF is byte-identical to the committed `main.pdf` (42 pages, 785435 bytes).
- The final log has 0 errors, 0 warnings, 0 undefined references and 0 overfull or underfull boxes. Passes 3 and 4 printed no
  warnings.
- The PDF text has no "??", and all 14 passages render as intended.
- `pdfinfo` gives the author "Curated by Paata Ivanisvili", with Creator and Producer empty and no XMP metadata.
- The prescribed acknowledgment sentence occurs once in `main.tex` and once in the PDF text. No other company or product name occurs
  in either.

### STATUS.md (not part of the paper)

O7 and O8 are applied, and STATUS.md no longer contains any company name. The O7 replacement removed the sentence-final period
that was inside the old quotation in two places, which is cosmetic:

- line 516: "…the prescribed acknowledgment sentence It occurs…" should read "…the prescribed acknowledgment sentence. It occurs…";
- line 894: "…the prescribed acknowledgment sentence No other…" should read "…the prescribed acknowledgment sentence. No other…".

Optional, for the paper: line 1194 could say "so a level-by-level proof cannot rest on one lower level at a fixed ratio", which makes
the per-level reading explicit. It is not needed.
