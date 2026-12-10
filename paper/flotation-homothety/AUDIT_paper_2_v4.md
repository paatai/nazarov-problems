# Paper audit 2, version 4 — paper/flotation-homothety (N123)

Auditor: paper auditor 2 (version 4), 2026-12-10, 11:42–12:06 UTC by the system clock.

Audited: `main.tex` md5 21a9479bf3dfbb3d61e4827e45dfe361 (commit 2b3f58b0, 1557 lines); working-tree `main.pdf` md5
fcd99a9bac240cb8d342745ec52d3221 (734 022 bytes, 36 pp.); `STATUS.md` (section "Version 4"); `code/`.
Read for reference only: `targets/ROLES.md`; in `targets/flotation-homothety/`: the fourth-pass parts of `AUDIT.md`
(lines 101–126), `audit_hostile_D.md`, `blind_statements_D.md` and `blind_reconstruction_D.md`; the version-3 `main.tex`
(commit fc9b2420), for the diff.
Not opened: `AUDIT_paper_1_v4.md`, `code_audit1_v4/`, `constructor_E.md`, `code_E/`, and the fifth-pass part of `AUDIT.md`.
No git write command was run. Written: this report and `code_audit2_v4/` (three scripts and their outputs, 52 kB in
total). At most two CPUs were used (`taskset`, one thread per process).

## Verdict: PASS WITH FIXES

The mathematics of Section 6 is correct as far as I checked it (Section 2 below). Every computer-assisted constant I
recomputed with my own interval arithmetic is below its printed bound. The five new scripts reproduce their outputs
byte for byte, the build is clean and byte-reproducible, and the writing rule is met. The paper describes Theorem 1.8 as
incremental everywhere, consistent with the coordinator's verdict.

There are seven required fixes. All are minor wording changes, and none changes a statement, a constant or a proof:

- In three places (abstract, introduction, §1.8) the paper says that a uniform C³ neighbourhood would follow from the
  tame estimate alone. Remark 7.7 also needs (T1) and (T2b), which, as the remark itself says, were only sketched
  (R1–R3).
- In two places (introduction, opening of Section 6) the paper states as shown a conclusion that §6.4 labels
  "Heuristic interpretation (not proved)" (R4, R5).
- Two rounding statements are incomplete: the bound ξ₃′ ≤ 27.9884 and the bound C′_A ≤ 100.75 (Table 2) also hold only
  from unrounded values (R6, R7).

There is no fatal or serious issue.

## Required fixes

All Old strings were checked by `code_audit2_v4/fixes_check.py`: each occurs exactly once in `main.tex` (md5 21a9479b…),
and the seven do not overlap. With all seven applied, the file builds in four pdflatex passes with 0 errors, 0 warnings,
no undefined references and no "??"; it has 37 pages instead of 36.

**R1 (minor; abstract; claims more than is proved).** Remark 7.7 derives uniform C³ rigidity from three hypotheses:
(T1), (T2a), which is Problem 7.6, and (T2b). It says itself that "its hypotheses (T1) and (T2b) were only sketched". The
same is recorded in STATUS (flagged item 6) and in the hostile audit, §7: "(T1) is [conditional; sketch]",
"(T2b) is [conditional; standard, not written]". The abstract makes the open tame estimate the only missing step.

Old:
```
A $C^3$ neighbourhood that does not shrink would follow from a tame estimate for the third derivative of the nonlinear remainder, which remains open.
```
New:
```
A $C^3$ neighbourhood that does not shrink would follow from an open tame estimate for the third derivative of the nonlinear remainder together with two further estimates that were only sketched.
```

**R2 (minor; §1.4, paragraph after Theorem 1.8; same issue as R1).**

Old:
```
which we could not prove (Problem~\ref{prob:tame} and Remark~\ref{rem:conditional}).
```
New:
```
which we could not prove, together with two further estimates that were only sketched (Problem~\ref{prob:tame} and Remark~\ref{rem:conditional}).
```

**R3 (minor; end of §1.8; same issue as R1).**

Old:
```
Uniform $C^3$ rigidity remains conditional on the tame estimate of Problem~\ref{prob:tame} (Remark~\ref{rem:conditional}).
```
New:
```
Uniform $C^3$ rigidity remains conditional on the tame estimate of Problem~\ref{prob:tame} and on the hypotheses (T1) and (T2b) of Remark~\ref{rem:conditional}, which were only sketched.
```

**R4 (minor; §1.4, paragraph after Theorem 1.8; heuristic stated as shown).** Proposition 6.10 is a computation at the
quadratic level. The conclusion about frequencies |k| ≳ 1/λ appears only in the paragraph "Heuristic interpretation
(not proved)" after it. The hostile audit's fix m5 asked for this label, and §1.8 says the interpretation "is labelled
heuristic", but the introduction still says "shows".

Old:
```
Section~\ref{ss:obstruction} shows that such a result must use the equation at frequencies $|k|\gtrsim1/\lambda$.
```
New:
```
Section~\ref{ss:obstruction} gives an obstruction at the quadratic level which indicates, heuristically, that such a result must use the equation at frequencies $|k|\gtrsim1/\lambda$.
```

**R5 (minor; opening paragraph of Section 6; same issue as R4).** "Cannot be obtained" is the heuristic conclusion
("such an argument cannot give a contraction uniformly in λ"), not something Proposition 6.10 proves.

Old:
```
computes the quadratic part of $\Phi_\lambda$ at the disc and shows that a uniform $C^3$ result cannot be obtained by estimating the remainder through the output of the expansion step alone.
```
New:
```
computes the quadratic part of $\Phi_\lambda$ at the disc and gives an obstruction, at the quadratic level, to obtaining a uniform $C^3$ result by estimating the remainder through the output of the expansion step alone.
```

**R6 (minor; proof of Lemma 6.4, "Computer-assisted part"; writer's flagged item 2).** The formula is
ξ₃′ = sup|∂_P g| + sup|∂_{P₁} g| + sup|∂_α g|/S₋. Computed from the printed rounded suprema, it gives 15.92953 for
λ₀ = 2/5 and 27.98858 for λ₀ = ½. Both exceed the stated bounds 15.9295 and 27.9884. My unrounded enclosures give
15.92943 and 27.98839, so both bounds are correct. However, the parenthetical "(computed from the unrounded
enclosures)" is attached only to the first, which suggests that the second can be recomputed from the printed entries.

Old:
```
and $\xi_3'\le15.9295$ (computed from the unrounded enclosures); for $\lambda_0=\frac12$ it gives $7.0782$, $1.9090$, $16.2878$ and $\xi_3'\le27.9884$.
```
New:
```
and $\xi_3'\le15.9295$; for $\lambda_0=\frac12$ it gives $7.0782$, $1.9090$, $16.2878$ and $\xi_3'\le27.9884$. Both bounds for $\xi_3'$ are computed from the unrounded enclosures.
```

**R7 (minor; caption of Table 2; same issue as R6, for Proposition 6.7).** C′_A = C_S A₄′, with C_S ≤ 7.8273 (line 782)
and A₄′ ≤ 12.8717 (Table 2). From these printed values C′_A comes out at 100.7507, and the chain of Proposition 6.7 run
from the printed C′_E3 = 1.6348 and C′_E4 = 1.7023 gives 100.7514. Both exceed the stated C′_A ≤ 100.75. The bound is
correct: the unrounded chain gives 100.74961 (my computation), and the hostile audit's enclosure is 100.0446. A reader
checking Proposition 6.7 from the tables cannot confirm it, though.

Old:
```
with $\eta_0=\frac1{100}$; upper bounds are rounded up.
```
New:
```
with $\eta_0=\frac1{100}$; upper bounds are rounded up from enclosures computed with unrounded intermediate values, so a product of rounded entries can slightly exceed the entry it bounds (for instance $C_SA_4'$ for $\lambda_0=\frac25$).
```

## Optional suggestions

Each Old string below also occurs exactly once, and the file with R1–R7 and O1–O5 applied builds cleanly (37 pp.).

- **O1 (line 154).** The marker (‡) is first used in §1.5, but this sentence announces only (†) and [numerical].
  Old: `The markers \onepass\ and \numerical\ are explained in Section~\ref{ss:verification}.`
  New: `The markers \onepass, \newinpaper\ and \numerical\ are explained in Section~\ref{ss:verification}.`
- **O2 (after Lemma 6.9; factor 2).** 𝔟_{j,l} → i^j + i^l + i^k jl is the symbol of the full bilinear form
  B₀[f,g] = f g(·+π/2) + g f(·+π/2) − f′(·+π/2)g′(·+π/2). Its diagonal B₀[f,f] is twice the quadratic part of
  Φ₀(1+f). I checked the quadratic part independently: ρ = 1 + f − ½f′² + O(f³). Proposition 6.10(ii) and the paragraph
  after Problem 7.6 correctly use ½𝔅_λ and ½𝔟.
  Old: `its diagonal part $f\,f(\cdot+\frac\pi2)-\frac12f'(\cdot+\frac\pi2)^2$ is the quadratic part of $\Phi_0(1+f)$.`
  New: `half of its diagonal part, $f\,f(\cdot+\frac\pi2)-\frac12f'(\cdot+\frac\pi2)^2$, is the quadratic part of $\Phi_0(1+f)$.`
- **O3 (§1.8, list of hostile fixes).** "The λ-average in Problem 7.6" is cryptic, since Problem 7.6 has no explicit
  average.
  Old: `so the reason for the $\lambda$-average in Problem~\ref{prob:tame} is tameness and not regularity;`
  New: `so the reason for working with $\Phi_\lambda$ rather than $\Phi_0$ in Problem~\ref{prob:tame} is tameness and not regularity;`
- **O4 (§1.8, blind bullet).** The blind statements (`blind_statements_D.md`, R2 and R3) also contained the claim
  "The order λ cannot be improved to λ²" and the normalised form of Proposition 6.8 with Γ₃ = 2.58·10⁻⁴. The credit
  given is correct either way, since Proposition 6.6 is marked (†); this only makes clear what the blind knew.
  Old: `which saw the statements of Theorem~\ref{thm:local3}(a)--(b), of Lemma~\ref{lem:E3} with the constants $1.635$ and $1.703$, and of the fact`
  New: `which saw the statements of Theorem~\ref{thm:local3}(a)--(b) (with the normalised form of Proposition~\ref{prop:rig3} for $\lambda_0=\frac25$), of Lemma~\ref{lem:E3} with the constants $1.635$ and $1.703$ and the claim that the order $\lambda$ cannot be improved, and of the fact`
- **O5 (§1.6).** The numerical evidence is in the paragraph after Problem 7.6, not in the problem itself.
  Old: `Proposition~\ref{prop:obstruction}(iv) and Problem~\ref{prob:tame} are evidence only`
  New: `Proposition~\ref{prop:obstruction}(iv) and after Problem~\ref{prob:tame} are evidence only`
- **O6 (no Old/New).** The abstract sentence "Two families of constants are certified by interval arithmetic" is
  unchanged from version 3 and refers to the C⁴ result. The constants of Theorem 1.8 are also certified, and the
  abstract could say so.

## What I verified independently

### 1. Whole-paper consistency
- I read the full version-3 to version-4 diff. All cross-references resolve (no undefined references in the log, no "??"
  in the PDF text). Theorem, lemma and table numbering is consistent with the text, and STATUS refers to items by the
  same numbers.
- Notation (λ₀ ∈ {2/5, ½}, η₀ = 1/100, sum norms d_j, (SA), Γ₃, C′_A, ε = 1/9 ⇔ D > 7/18, ε = 0.152 ⇔ D > 0.348) and
  every constant are the same wherever they occur. This covers 3.3·10⁻⁶, 1.37·10⁻³, 5.3·10⁻⁶, 1.5·10⁻³, 1.59·10⁻⁶,
  1.14·10⁻³, 2.58·10⁻⁴, 3.5·10⁻⁴, 1.244·10⁻⁴, 100.75, 174.59, 72.33, 123.18, 46.50, 122.24, 41.384 and 102.772, in the
  abstract, Theorem 1.8, §1.4–§1.8, Section 6, Table 2 and §6.5.
- The incremental framing is the same in the abstract, §1.4, §1.5 ("Theorem 1.8 is an incremental result"), the end
  of §1.8 and the §7 summary. It matches the coordinator's fourth-pass verdict and the hostile audit's novelty
  assessment. Qualitative local rigidity at fixed D is attributed to [ANRSY, Theorem 1.1] each time.
- Uniform C² and C³ rigidity is stated open in the abstract, §1.4, §1.6, Problems 7.4 and 7.6, Remark 7.7 and the last
  paragraph of §7. Problem 7.6 and Remark 7.7 are themselves carefully worded: the problem is open, (T1) and (T2b) were
  sketched only, the coefficient-wise (†) bound does not give the supremum-norm bound, and the slaving test is
  [numerical] with 35 of 40 cases controlled. Only R1–R5 deviate from this.

### 2. Mathematics of Section 6
By hand: I followed every proof in Section 6.
- Lemma 6.1 (i)–(v), the (‡) midpoint paragraph, and the (†) claim F ∈ C³. The latter holds because the boundary is a
  C³ curve when h ∈ C³; the hostile audit's fix m1 is applied only in part, and correctly so, as below.
- Lemma 6.2 (a)–(d), including the sign and the weight (λh − s)/(2λ) in R, and the oddness of ∂_θ𝒢 in u.
- Lemma 6.3; Lemma 6.4 with the derivatives of g; Lemma 6.5 (a)–(c).
- Proposition 6.6: real analyticity, the limit ratios, the choice of k, and the bounds 0.1215 and 0.0139. The
  asymptotic ratios 1/π and 2(π²/6 − 1)/π³ are version-3 material (Remark 7.5 of version 3), so leaving them unmarked is
  right.
- Proposition 6.7 (the chain A₁′, E₁′, A₂′, A₃′, A₄′, with λ² ≤ λ₀λ and d₃² ≤ η₀d₃) and Proposition 6.8.
- The proof of Theorem 1.8: the choice of η*, Γ′ = C_Mγε^{4−M}, R/r increasing in Γ′, and both cases M = 2, 3.
- Lemma 6.9: the symbol 𝔟_{j,l}, 𝔟_{2,2} = m₄, the factor 1/8 in the ellipse-family check, the λ → 0 limit, and the size
  bound. Proposition 6.10 (i)–(iii).

Symbolically and numerically (`code_audit2_v4/identities_D.py`, sympy and mpmath, not using `code/`):
- Lemma 6.2(a) Y + 1 = −U/(PS³), Lemma 6.2(b) ∂³_u b and W (with W = 0 at the disc), Lemma 6.5 ∂_uZ, ∂_θZ and ∂²_θZ, and
  the partial derivatives of g in Lemma 6.4. All follow symbolically from the derivative rules.
- On a test body (h = 1 + 0.004(cos 4θ + 0.6 sin 6θ − 0.3 cos(8θ+1))), the chord identities (i)–(iii) hold to residuals
  of at most 2.4·10⁻¹⁷, the formula for Φ_λ′ to 1.9·10⁻¹⁷, and the formula of Lemma 6.2(d) for M′ to a relative
  1.3·10⁻⁹, which is the finite-difference error.

Hostile fix m1, applied in part (writer's flagged item 1): justified. My own expansion gives
ρ = 1 + f − ½f′² + O(f³), so L₀f = f + f(·+π/2), as the paper says. The audit's suggested L₀f = f + (f+f″)(·+π/2) is
wrong. The quadratic part f f(·+π/2) − ½f′(·+π/2)² has a third derivative containing (f′f⁗)(·+π/2), so the paper's
sentence after Problem 7.6 is right.

### 3. Own interval arithmetic (`code_audit2_v4/recompute_D.py`; mpmath `iv`, outward rounding; 63 checks, 0 failed; 6 s)
The script was written from the formulas in the paper and imports nothing from `code/` or the target folders. It
implements: the Table-1 constants it needs; w₀; the three suprema on 400 cells of I_α (widened by 10⁻¹²), plus a finer
2000×4×4 subdivision; C′_E3 and C′_E4; the chain of Proposition 6.7; the constants of Lemma 6.5 and their chain;
C_M(η*) by eq. (normconst), with the Bell-polynomial recurrence and Cauchy estimates; and every threshold of the proof
of Theorem 1.8, using exact rational arithmetic for the decimal products C₂γ.

| Quantity | Paper | Own upper bound |
|---|---|---|
| w₀ (λ₀ = 2/5; ½) | 2.6058; 3.0451 | 2.605717; 3.045097 |
| suprema in ξ₃′ (2/5) | 4.2245, 1.5011, 9.2884 | 4.224456, 1.501068, 9.288376 |
| suprema in ξ₃′ (½) | 7.0782, 1.9090, 16.2878 | 7.078199, 1.908911, 16.287710 |
| ξ₃′ (2/5; ½), 400 cells | 15.9295; 27.9884 | 15.929427; 27.988390 (finer cells: 15.7086; 27.5853) |
| C′_E3, C′_E4 (2/5) | 1.6348, 1.7023 | 1.634731, 1.702257 |
| C′_E3, C′_E4 (½) | 2.0027, 3.1634 | 2.002639, 3.163399 |
| A₁′, E₁′, A₂′, A₃′, A₄′ (2/5) | 10.2369, 1.7842, 5.2792, 8.8036, 12.8717 | 10.23689, 1.78420, 5.27915, 8.80350, 12.87164 |
| A₁′, E₁′, A₂′, A₃′, A₄′ (½) | 19.0321, 2.1954, 8.0328, 15.4217, 22.3043 | 19.03205, 2.19536, 8.03273, 15.42168, 22.30422 |
| C′_A (2/5; ½) | 100.75; 174.59 | 100.74961; 174.58083 |
| Lemma 6.5: max c̃, max ẽ (2/5) | 0.6357, 0.9770 | 0.635647, 0.976930 |
| C′_A with Lemma 6.5 (2/5; ½) | 72.33; 123.18 | 72.3223; 123.1714 |
| C₂(0.01), C₃(0.01) | 46.50, 122.24 | 46.49254, 122.23718 |
| C₂(1.9·10⁻⁵), C₃(6·10⁻⁷) | 41.384, 102.772 | 41.38348, 102.77188 |
| Proposition 6.6 | 0.1215, 1.3331, 0.0139 | 0.121557, 1.333182, 0.013917 (lower bounds) |

- Proposition 6.8: 100.75·2.58·10⁻⁴ < 0.026, 72.33·3.5·10⁻⁴ < 0.026 and 174.59·1.244·10⁻⁴ < 0.02173 hold. The blind's
  λ₀ = ½ constant gives c₀′/C′_A ≥ 1.7642·10⁻⁴, so it implies Γ₃ = 1.244·10⁻⁴.
- Proof of Theorem 1.8 (writer's flagged item 3): all six cases hold with the printed numbers, and R/r is evaluated at the
  printed bound for Γ′, as the text says. My values match the writer's recomputed values to every printed digit:
  (a) 0.3491285, 4.0519267·10⁻⁴; (a,†) 0.3491524, 3.4684745·10⁻⁴; (b) 0.3501664, 6.3749794·10⁻²; (b,†) 0.3501706,
  0.02531796; (c, C³) 0.4775786, 1.9538393·10⁻⁴; (c, C²) 0.4798773, 5.3091625·10⁻². The six loosened bounds are valid.
  The exact Γ′ values (4.48·10⁻⁵, 6.05·10⁻⁵, 7.86·10⁻⁴, 7.66·10⁻⁴, 2.95·10⁻⁵, 1.22·10⁻³) are below the printed ones.
  The checks C_M(η) ≤ C_M(0.01) at η = 5·10⁻³, 10⁻³, 10⁻⁵ and 10⁻⁸ also pass.
- The only discrepancies are the rounding ones of R6 and R7.

### 4. Markers and attribution
- The (†), (‡) and [numerical] markers agree with the STATUS table of version-4 items and with the hostile and blind
  records:
  - Hostile only, (†): Lemmas 6.1, 6.2 and 6.3; F ∈ C³; Lemma 6.9 and the remarks after it; Proposition 6.10;
    Theorem 1.8(c); the λ₀ = ½ entries Γ₃, γ₃, γ₂ of Table 2; the coefficient-wise bound after Problem 7.6; Remark 7.7.
  - Blind only, (†): Lemma 6.5; Proposition 6.6; the remark that 𝓔 − Ψ₂ need not be C²; the better constants.
  - Checked by both, unmarked: Lemma 6.4 (the blind proved it by its own route, with better constants); Propositions 6.7
    and 6.8 for λ₀ = 2/5 with Γ₃ = 2.58·10⁻⁴; Theorem 1.8(a)–(b) with 3.3·10⁻⁶ and 1.37·10⁻³; C₂(0.01) and C₃(0.01).
  - Written for the paper and checked by neither, (‡): the midpoint paragraph and the description of [Sh].
- The blind's better constants (C′_A ≤ 72.33, Γ₃ = 3.5·10⁻⁴, 5.3·10⁻⁶, 1.5·10⁻³) are credited to it in Theorem 1.8,
  Propositions 6.7 and 6.8, Table 2 and §1.8.
- Counting Proposition 6.8 at λ₀ = ½ as hostile-only (writer's flagged item 4) is correct and conservative: the blind
  write-up gives C′_A ≤ 123.18 but does not state Γ₃.
- The hostile fixes m2–m8 are applied as §1.8 says. The [Sh] correction (fix m8: a recorded lecture, not a thesis) is
  right; see Section 7 below.

### 5. Code
- The five new scripts were rerun twice from fresh /tmp copies of `code/` on one CPU, with every thread variable set to
  1. All exit 0 with empty stderr, and each written output is byte-identical to the recorded one.
- Times: 0.33 s, 5.99 s, 0.73 s, 0.30 s and 28.5 s, matching the paper's 0.3, 6.2, 0.8, 0.3 and 29 s.
- `constants_interval_output.txt` has 23 [OK] lines and `intervals_D_output.txt` has 37 OK lines, with no failure.
- The md5s and sizes of all twelve files listed in STATUS (including `README.md` and `nb.py`) match. No file in the paper
  folder exceeds 1 MB.

### 6. Build and writing rule
- Four pdflatex passes on a fresh /tmp copy: exit 0 each time, with no error, warning, undefined reference or citation,
  overfull or underfull box, or rerun request. There is no "??" in the text and the PDF has 36 pages.
- With `SOURCE_DATE_EPOCH=1796902620 FORCE_SOURCE_DATE=1`, the built PDF is byte-identical to the working-tree
  `main.pdf` (fcd99a9b…).
- The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, the PDF Author field is exactly "Curated by
  Paata Ivanisvili", and there is no `\thanks`, `\address`, `\email` or `\date`.
- "This work was done with Grok Bot and Cursor agents." occurs exactly once, in `main.tex` and in the PDF text. No other
  company or product name, e-mail address or affiliation appears in the paper; the only URLs are the seven DOI links in
  the bibliography. "Concordia University" appears only as part of the repository name in [RMS], which is a
  bibliographic datum, not an affiliation. `code/` contains no company names.

### 7. Bibliography (new or changed items)
- **[Sh].** DataCite record for DOI 10.14288/1.0452427: "On the Homothety Conjecture for the Body of Buoyancy in the
  Euclidean Plane", creator Shaw, Vincent, 2026, publisher Banff International Research Station, resource type
  Audiovisual (a recorded lecture). The paper's entry ("V. Shaw, …, recorded lecture (2026), doi:10.14288/1.0452427") is
  correct. The (‡) sentence in §1.5 paraphrases the record's abstract accurately: ε = ε(δ) for δ ∈ (0, |K|/2), and
  (1−ε)B ⊂ K ⊂ (1+ε)B with a homothetic body of buoyancy implies an ellipse.
- **[RMS].** The Concordia Spectrum OAI record for eprint 997132: "On Certain Infinitesimal Homothetic Conditions in
  Affine Geometry", Rodriguez Marcondes, Joao and Stancu, Alina, 2026-02-11, Article, NonPeerReviewed (Unpublished). The
  entry is correct.

## For the coordinator
1. R1–R7 change wording only. After they are applied, the paper has 37 pages, not the 36 in STATUS, and the md5s of
   `main.tex` and `main.pdf` change.
2. `git HEAD` still holds the version-3 `main.pdf` (dda3b16f…, 27 pp.). The version-4 PDF (fcd99a9b…) exists only in
   the working tree and is byte-reproducible with `SOURCE_DATE_EPOCH=1796902620 FORCE_SOURCE_DATE=1`.
3. `targets/flotation-homothety/AUDIT.md` now has md5 cf1b41a0…, while STATUS records 0708457c…. Commit b6242927
   appended a fifth-pass section; its commit message reads "constructor E (uniform C³ rigidity claimed; unaudited)". I
   did not read it or `constructor_E.md`. During this audit, untracked fifth-pass files also appeared, written by
   other processes: `audit_hostile_E.md`, `blind_reconstruction_E.md`, `code_hostile_E/` and `code_blind_E/` in
   `targets/flotation-homothety/`. I did not open them. Version 4's statement that uniform C³ rigidity is open is
   correct for the audited record. If the fifth pass is verified, the abstract, §1.4, §1.6, §1.8, Problem 7.6, Remark 7.7 and §7 will
   need revising.
4. §1.7 says "The first three versions of this paper were also read by two independent auditors each." This should be
   updated once the version-4 audits are complete (STATUS item 9).
5. Writer's flagged items 1–8 are all resolved as the writer says: m1 and m8 are corrected rightly, the six loosened
   bounds are valid, and λ₀ = ½ in Proposition 6.8 is properly counted as hostile-only. The exceptions are the two
   rounding remarks, which need R6 and R7.
6. No statement depends on unverified material. The (‡) items are elementary and correct: the midpoint paragraph by my
   own check, and [Sh] against its DataCite record.

## Files in `code_audit2_v4/`
- `recompute_D.py`, `recompute_D_output.txt`: own interval recomputation (Section 3 above).
- `identities_D.py`, `identities_D_output.txt`: symbolic and numerical checks of Lemmas 6.1, 6.2 and 6.5 (Section 2).
- `fixes_check.py`, `fixes_check_output.txt`: checks that each Old string occurs exactly once and that R1–R7 do not
  overlap; writes the patched copies to /tmp only.

## Confirmation of revision 1

2026-12-10, 12:09–12:20 UTC. Checked: `main.tex` md5 a78f135889d70d07a6a28940eb13450e (commit 7dad4c74), against the
audited 21a9479bf3dfbb3d61e4827e45dfe361 (commit 2b3f58b0); working-tree `main.pdf` md5 27c3f5808cfad4a59069230fea7f9b96
(37 pp.). I restricted the diff to `main.tex` and read only the top section of `STATUS.md`; I did not open
`AUDIT_paper_1_v4.md` or `code_audit1_v4/`. No git write was run, no script was added, and only this section was written.

**Result: PASS.**

**(a) R1–R7 are resolved.**
- R1–R5: each of my New strings occurs exactly once in the revised `main.tex`, and none of my Old strings remains.
- R6, in the other auditor's wording: the sentence after the λ₀ = ½ values now reads "Both bounds for ξ₃′ are computed from
  the unrounded enclosures; computed from the rounded bounds, they would exceed the printed values in the last digit."
  This is correct: the rounded suprema give 15.92953 and 27.98858, against the printed 15.9295 and 27.9884.
- R7, in the other auditor's wording: the Table 2 caption is correct. 100.7514 is exactly what my recomputation gives
  from the printed C′_E3 = 1.6348 and C′_E4 = 1.7023 (C_S·A₄′ from the printed values gives 100.7507).
  Since 100.7514·2.58·10⁻⁴ = 0.025994 < 0.026, Γ₃ stands. γ₃ and γ₂ do not depend on C′_A. For λ₀ = ½ the same
  recomputation gives 174.5812 < 174.59.

**(b) The other changes are correct and introduce no error.**
- §1.8 bullet: it now matches `blind_statements_D.md`. Statement R2 there includes "The order λ cannot be improved to λ²",
  and the normalised form in R3 is Proposition 6.8 for λ₀ = 2/5 with Γ₃ = 2.58·10⁻⁴. The blind proved both
  (sharpness with 0.1215 and 0.0139, and Γ₃ = 3.5·10⁻⁴), so "proved all of them" remains true. This covers my
  optional O4.
- Markers after Problem 7.6: the mid-sentence (†) is gone. (†) now begins two sentences:
  - "For Φ₀ in place of Φ_λ …": the corrected m1 material, checked by the hostile audit only. I had also confirmed
    it (ρ = 1 + f − ½f′² + O(f³)).
  - "At λ > 0 the symbol …": the coefficient-wise bound, hostile-only according to STATUS.
  
  This follows the paper's rule that a marker applies to the sentence it begins. Before the revision the first sentence
  was unmarked, which under that rule meant "checked by both". The TeX spacing (`\onepass\ `) is correct.

**(c) Nothing else changed.** Applying my R1–R5 to the audited file and comparing the result with the revised file
leaves exactly seven character-level differences. They form the six other replacements: the bullet, Lemma 6.4 (one
deletion and one insertion), the caption, and three marker edits. That makes 5 + 6 = 11 replacements, and the number of
lines is unchanged.

**(d) Build.** I built a fresh copy in /tmp with four pdflatex passes:
- every pass exits 0;
- the log has no error, warning, overfull or underfull box, undefined reference or citation, or rerun request;
- the PDF has 37 pages and no "??";
- the Author field is "Curated by Paata Ivanisvili", and the acknowledgment sentence occurs once.

With `SOURCE_DATE_EPOCH=1796791200` (2026-12-09 04:40:00 UTC, the CreationDate of the working-tree PDF) and
`FORCE_SOURCE_DATE=1`, the PDF is byte-identical to the working-tree `main.pdf` (27c3f580…), and the `pdftotext`
outputs are identical.

**Remaining optional points (not required):** O1 (the sentence at line 154 announces only (†) and [numerical], not (‡)),
O2 (factor ½ after Lemma 6.9), O3 and O5 were not adopted; they remain optional. The PDF can be committed.
