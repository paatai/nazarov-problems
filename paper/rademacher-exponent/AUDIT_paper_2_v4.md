# Paper audit 2 — `paper/rademacher-exponent/`, version 4 (problem N080)

Audited: source commit f5a82066; `main.tex` md5 476d5ab6102ef45c30eaa61ea6ff078d; `main.pdf` md5
207eeea86794658c910d9226ebb2711d (working tree, 47 pp.). Version 3 (33 pp.) is final and was not re-audited.
I worked independently and did not read any other auditor's report on the paper. §11 was read first on its own,
deriving the key steps before reading each proof; then I compared with `targets/rademacher-exponent/AUDIT.md`
(fourth pass and verdict), `constructor_D.md`, `audit_hostile_D.md`, `blind_reconstruction_D.md` and `STATUS.md`.
No git writes; `main.tex` was not edited. Scratch code and outputs are in `code_audit2_v4/`.

## Verdict: PASS WITH FIXES

The mathematics of §11 is correct. That covers Theorem 1.7 (D13) with the writer's constants, Theorem 11.5,
Proposition 11.8, Remark 11.9(ii), Theorem 11.13, Lemma 11.14, Theorem 11.15, Proposition 11.16, Propositions
11.19–11.21 and Corollary 11.22. The conditional Proposition 13.7 is also correct. Scope, credit, † marks,
author line, acknowledgment and the build are in order. Three wording fixes are required. One citation
attributes to [FPS] an example that [FPS] does not contain. Two numerical descriptions in §12 overstate what
the code found.

## Required fixes

### F1. §11.7, after Proposition 11.21: the [FPS] citation

[FPS] (checked in the arXiv text, arXiv:1710.03745) never mentions projective planes or incidence graphs. Its
graphs of bounded VC dimension without large homogeneous bipartite pairs come from a random construction (its
Theorem 1.6, §4). The sentence cites [FPS] for the projective-plane example.

Old (unique):

```latex
Point-line incidence graphs of projective planes are the standard example of graphs of bounded VC dimension without large bicliques, see for example \cite{FPS}.
```

New:

```latex
Point-line incidence graphs of projective planes are a standard example of graphs of bounded VC dimension without large bicliques; for a random construction of graphs of bounded VC dimension without large complete or empty bipartite subgraphs, see \cite{FPS}.
```

### F2. §12, "Arbitrary sets": description of the sets found

I replayed `code_D/general_search2.py` with the same seeds (`code_audit2_v4/winner_structure*.py`,
`winner_extent.py`). The replay reproduces every reported log ratio (3.69, …, 44.67). It also shows three things
the sentence gets wrong:

- **The coefficients are not proportional to binom(k, j).** The largest relative deviation of |a_j| from
  proportionality is 10.6% at μ = 2⁻⁴ (0.247, 0.662 against 0.224, 0.671). At μ = 2⁻⁵, …, 2⁻¹⁰ it is 2.7%,
  3.8%, 0.9%, 1.2%, 0.3%, 0.9%. The coefficients a_j with j > k are exactly 0. The constructor wrote "≈".
- **The extra pieces occur at μ = 2⁻⁵ as well as at 2⁻⁴.** At μ = 2⁻⁵ the set also has two extra pieces,
  each a single cell at 0 or ½. They carry the events {ξ₁=ξ₀, ξ₂=ξ₃=−ξ₀} and {ξ₁=ξ₂=−ξ₀, ξ₃=ξ₀}. The
  sentence mentions extra pieces only for 2⁻⁴, although it then says that the sections take 5 values at 2⁻⁵.
- **At μ = 2⁻⁹ and 2⁻¹⁰ the sections over X± are not arcs.**
  - At 2⁻⁹ the X₋ section has 15 cells in 3 runs.
  - At 2⁻¹⁰ the X₊ section has 17 cells in 5 runs and the X₋ section has 15 cells in 9 runs.
  - All of them lie within 12 cells of ½ and of 0.
- At 2⁻⁶ and 2⁻⁸ the common arc I is offset by 4 cells from centred. This is harmless up to a rotation of θ,
  which the new text says.

Old (unique):

```latex
Every set found is a \emph{$k$-fold zero twisted set}: for $\mu(E)=2^{-4},\dots,2^{-10}$ and $k=3,3,4,4,5,5,6$, the coefficients of $f$ satisfy $|a_j|\propto\binom kj$, so that on the events $X_\pm=\{\xi_j=\xi_0(\pm1)^j,\ 1\le j\le k\}$ the function $f(\omega,\cdot)$ is $\xi_0$ times a multiple of $(1\pm e(\theta))^k$, and $E=(X_+\times(\frac12+I))\cup(X_-\times I)$ with a centred arc $I$, for $\mu(E)=2^{-4}$ together with two arcs of $5$ cells on which a larger event is included. Its sections take $3$ values in each variable ($5$ for $\mu(E)=2^{-4}$ and $2^{-5}$), so Theorem~\ref{thm:onepoly}(a) applies to it.
```

New:

```latex
Every set found is, up to a rotation of $\theta$, close to a \emph{$k$-fold zero twisted set}: for $\mu(E)=2^{-4},\dots,2^{-10}$ and $k=3,3,4,4,5,5,6$, the coefficients of $f$ vanish for $j>k$ and satisfy $|a_j|\approx c\binom kj$ for $j\le k$ (within $11\%$ for $\mu(E)=2^{-4}$ and within $4\%$ for the other measures), so that on the events $X_\pm=\{\xi_j=\xi_0(\pm1)^j,\ 1\le j\le k\}$ the function $f(\omega,\cdot)$ is close to $\xi_0$ times a multiple of $(1\pm e(\theta))^k$. For $\mu(E)=2^{-4},\dots,2^{-8}$ the set is $E=(X_+\times(\frac12+I))\cup(X_-\times I)$ with a centred arc $I$, for $\mu(E)=2^{-4}$ and $2^{-5}$ together with two arcs of $5$ cells and of $1$ cell, respectively, on which a larger event is included; for $\mu(E)=2^{-9}$ and $2^{-10}$ the sections over $X_\pm$ are not arcs but unions of up to $9$ runs of cells within $12$ cells of $\frac12$ and of $0$. The sections take $3$ values in each variable ($5$ for $\mu(E)=2^{-4}$ and $2^{-5}$), so Theorem~\ref{thm:onepoly}(a) applies to every set found.
```

### F3. §12, "Twisted products over atoms": the count of 44

There are 44 rows with s ∈ {2,3,4}: 20 in `twist_search_out.txt` (B) and 24 in `twist_search2_out.txt` (D′).
They cover only 32 distinct triples (s, N, g), because 12 triples were run in both files:
s = 2 with N ∈ {4,6,10} and s = 4 with N ∈ {6,8,10}, each for both values of g. Twisted equals untwisted in all
44 rows. "44 cases" reads as 44 distinct configurations.

Old (unique):

```latex
in all $44$ cases tested;
```

New:

```latex
in all $44$ runs, which cover $32$ distinct triples $(s,N,g)$ with $g\in\{\frac14,\frac1{16}\}$;
```

I applied F1–F3 together with O1–O4 to a scratch copy (`/tmp/audit2v4_fixcheck`). It compiles in three passes
to 47 pages with no new warnings, and the new text appears in the PDF.

## Optional suggestions (not required)

- **O1 (intro, credit paragraph).** For the same reason as F1, take FPS out of the projective-plane citation group.
  Old (unique): `no large bicliques \cite{Hae,DSV,FPS}.` New: `no large bicliques \cite{Hae,DSV}; for graphs of bounded VC dimension in general see \cite{FPS}.`
- **O2 (§12, lacunary paragraph).** State the range of j used in the code (M = 4, d ∈ {3,5}).
  Old (unique): `For the spectrum $\{0\}\cup\{4^j\}$ and $g=\frac1{16}$`.
  New: `For the spectrum $\{0\}\cup\{4^j:1\le j\le d\}$, $d\in\{3,5\}$, and $g=\frac1{16}$`.
- **O3 (Remark 11.12(i)).** The identity D = 2N and the bound 16AN need N ≥ 1.
  Old (unique): `and the proof gives $\log\frac{16AN}\nu$ in place of $\log\frac{8A(2N+1)}\nu$, because then $D=2N$.`
  New: `and the proof gives $\log\frac{16AN}\nu$ in place of $\log\frac{8A(2N+1)}\nu$ for $N\ge1$, because then $D=2N$.`
- **O4 (§1.2, paragraph after Theorem 1.7).** "Spectral spread" is undefined there, and the consequence rests on
  the † Corollary 11.22.
  Old (unique): `spectral spread of at least $\exp(c\log^{\kappa-1}\frac2{\mu(E)})$ (Corollary~\ref{cor:shape2})`.
  New: `spectral spread of at least $\exp(c\log^{\kappa-1}\frac2{\mu(E)})$, in the sense that $0$ and its spectrum do not lie in that many consecutive integers (Corollary~\ref{cor:shape2}\auditonly)`.
- **O5 (§11.7, Haemers' bound).** DSV (their Theorem 3 and §1.1) derive q(q−√q+1)² from Haemers' thesis,
  Cor. 3.1.3, and from W. H. Haemers, *Interlacing eigenvalues and graphs*, Linear Algebra Appl. 226–228 (1995)
  593–616, p. 603. That LAA paper could be cited as the source, since [Hae] (2001) is about bicliques in
  general. The present wording "(see [DSV], and [Hae] for eigenvalue bounds for bicliques)" is accurate as it
  stands.
- **O6 (Theorem 1.7(b)).** Part (b) also holds when spec(f) ∪ {0} lies in an arithmetic progression of N terms.
  Write the progression with offset 0; then f − b is a function of dθ, and the distribution argument of (a)
  applies. A one-line remark would cover it.
- **O7 (`STATUS.md`, outside the paper).** "48 checks" should read "47 checks and one informational line"
  (`code/check_v4.txt`).
- **O8 (§12, μ = 2⁻¹⁰).** The cell energy of f on X± is a trigonometric polynomial of degree ≤ k = 6 in the cell
  position. Its sublevel sets therefore have at most 6 runs, but the X₋ section has 9. So that section is not
  an exact sublevel set, presumably because the double-precision energies are not resolved there. The reported
  ratio was computed in multiprecision for the set found, so 44.67 remains a valid value for that set. The paper
  could say so, or rerun that measure in extended precision.

## What was checked

### 1. Theorem 1.7 (D13): correct, with the stated constants

**Bathtub reduction (Lemma 11.1).** The bathtub principle is [LL] Theorem 1.14 (p. 28 of the 2nd edition). The
authors' errata require σ-finiteness, which holds here. With h = |f−b|², the set E* = {h<τ} ∪ (Z×[0,λ)), where Z
is the set of ω for which h(ω,·) ≡ τ, has μ(E*) = ν and ∫_{E*} h ≤ ∫_E h. Off Z each section has only finitely
many ties, so the section is {h(ω,·)<τ} up to a null set. On Z the section is the single arc [0,λ).

**Arcs per section (Lemmas 11.10, 11.11).**
- A real trigonometric polynomial R of degree ≤ D that is not identically 0 has at most 2D zeros, counted with
  multiplicity, because e(Dθ)R(θ) = p(e(θ)). The pair count 2r ≤ Σ multiplicities ≤ 2D gives at most D arcs
  in {R<0}.
- When spec(f) ∪ {0} lies in N consecutive integers, f(ω,·) − b(ω) is a trigonometric polynomial with
  frequencies in that window. So h(ω,·) − τ has degree ≤ N−1, and D = max{N−1,1} ≤ N; the N = 1 case is
  covered by Z.

**Product subset (Lemma 11.7).**
- With ℓ = ν/(4s) we get ∫P(X_t)dt ≥ ν − sℓ = 3ν/4. Some X_t × (t+I) ⊂ E* then has sides 3ν/4 and ν/(4D).
- Applying eq. (11.1) gives log(6/(3ν/4)) = log(8/ν) and log(2A·4D/ν) ≤ log(8AN/ν).
- The constant 3ν/4 is the exact value of the averaging argument: a uniformly rotated arc attains it
  (`audit2_v4_checks.txt`, Part B).
- The grid-pigeonhole alternative (constructor's and blind reconstruction's ν/2) gives only log(12/ν).

**AP version and random constants.**
- Part (a) for an arithmetic progression follows from the consecutive case. The map θ ↦ dθ preserves m, and
  the bathtub value depends only on the distribution of |f|².
- Part (b) needs 0 in the window (hostile M6). This also answers blind reconstruction's remark that R4 "does
  not extend to random constants".
- Remark 11.12(i) gives 16AN with D = 2N (O3).

**Spectral spread.** Corollary 11.22(c) follows from Theorem 1.7 with K_j = exp(cC_jL_j^{κ−1}), using
log(8/μ) ≤ 3L and log x ≤ log₂(x)·L.

**Numerical test.** In a finite model with random f, random b (‖b‖∞ < ‖f‖/20) and 0 in the window, I ran 315
tests of (set, ν) pairs (Part C). There were never more than max(N−1,1) arcs, and the rotation step always gave
P(X) ≥ 3μ(E*)/4, with minimum ratio 1.25.

### 2. The writer's own constants: all correct

- Theorem 1.7(b): 8AN (above).
- Lemma 11.7: 3ν/4 and log(8/ν).
- Remark 11.9(ii): log(8/ν) ≤ 3 log(2/ν) and log(8As/ν) ≤ log₂(8A) log(2/(ℓν)) for s ≤ 1/ℓ. This gives
  3C₁₁log₂(8A), in the form of Corollary 9.2. A grid check found a maximum excess of −8.3·10⁻³, so the
  inequality holds on the whole grid.
- Corollary 11.22: c = (10C₁₁log₂(16A))⁻¹ and C′ = 5C₁₁log₂(16A). Every case constant C″ (3.6log₂(4A),
  4.6log₂(8A), 4log₂(16A), 3log₂(8A)) is ≤ C′. Part (d) uses 2c·log₂(2A) ≤ ½.
- Remark 11.17: K = ⌈2/g₁⌉ ≤ 3/g₁, giving 18/(pg₁) and 6A/g₁.

### 3. The other new results: all correct

- **Lemma 11.1(b)** is correct for κ ≥ 1, including the converse constant and the paragraph on κ < 2 (hostile M1).
- **Theorem 11.5(a)–(d) (D2).**
  - Constants 12/ν & 4AK/ν, 12K/ν & 4A/ν, 12/ν & 4A/ν, and 24/ν & 8AK/ν.
  - Lemmas 11.2 and 11.4 are correct, with Definition 11.3; the cases c* = ±∞ are handled (M5).
  - Remark 11.6 is correct.
- **Proposition 11.8 (D12):** (a) 18/(qh) and 6A/h; (b) 8/ν and 8As/ν.
- **Theorem 11.13 (D11):** the inequality 0.59794·β ≥ γ, via conditional independence and Proposition 6.1.
- **Lemma 11.14 and Theorem 11.15 (D3, D4).**
  - Lemma 11.14: L_N, n, 10n < 147.7N², and e^{3.21}.
  - Theorem 11.15: 0.40125, C₁₄ = 8c₀⁻¹+3, 3.21 ≤ 1.292 log 12 and 3 ≤ 1.21 log 12.
- **Proposition 11.16 (D5)**, parts (a)–(d), including the asymptotics and 4π²/3072. Exact enumeration for
  M ∈ {4,8,16,32} and d ≤ 10 gives exactly d−1 eigenvalues below ½, and λ_max(d=10) = 8.823 (M=4) and 9.981 (M=32).
- **Proposition 11.19** (including the truncation) and **Proposition 11.20 (D6, Steinhaus)**.
- **Proposition 11.21 (D8).**
  - VC dimensions: 2 for the θ-sections; for the ω-sections, ≤ 3 in general, exactly 2 if μ₀ = 1 and exactly
    3 if μ₀ < 1 (hostile S1).
  - Biclique bounds: NNᵀ = qI+J, the biclique bound qn²/(q+1)², and μ₀q/(q+1)² ≤ μ(E)/q.
  - Haemers' bound q(q−√q+1)²: I derived it from the refined mixing lemma. It is DSV's Theorem 3 (any
    projective plane of order q; equality only for maximal arcs of degree √q), which DSV attribute to Haemers.
    So "our bound is weaker" is right.
  - Brute force for q = 2, 3, 4 (GF(4) built by hand) gives max |X||Y| = 4, 12, 36 against Haemers'
    5.03, 15.43, 36. The bound is attained at q = 4.
- **Corollary 11.22 (D2′):** correct (§2). Measurability in (b) is handled (M4).
- **Proposition 13.7 (D9):** correct as a conditional statement on the † Proposition 13.6, with A″ (M10). The
  remarks on π(E) are fine.

### 4. Numerics (§12)

- **`check_v4.py` rerun.** Run single-threaded under `nice -n 10`: 19.9 s, output byte-identical to
  `code/check_v4.txt`, 47 `ok` lines, one informational line, FAILURES: 0. Files: `check_v4_rerun.txt` and
  `check_v4_rerun_time.txt`.
- **Independent checks.** `audit2_v4_checks.py` has 34 checks and 0 failures. It recomputes the one-free-zero
  values 7.82 and 11.98, the untwisted atom ratios (5.08, 8.60, 12.30, 9.21, 15.57, 22.08), the product-set
  values 1.39, …, 35.26, the quotients 0.85, …, 0.77, the digit-alignment eigenvalues, and the count of atom
  rows (44 rows, 32 distinct triples).
- **Matching to `code_D` outputs.** Every other §12 number matches the `code_D` outputs. The rest of §12 is
  correct apart from F2 and F3: twisted products with p = 1, the random-start values, the lacunary values
  5.08 and 3.09, twisted bad dimension 2,2,3,3,4,4,5,6, the N-scan 11.10/21.01/33.87 (N = 4: 11.09/20.70/30.40,
  with 4/5/6 terms), and the 300-set check with worst ratio 2.706.
- **Labelling.** §12 opens with "numerical evidence; no result of this paper depends on them", every
  experimental statement says "found", and the limits are stated ("What the experiments cannot show",
  consistent with Remark 11.12(iii) and Corollary 11.22(c)).

### 5. Scope and credit

- **Novelty labels agree with AUDIT.md's fourth pass.** D1 is labelled known (Lemma 11.1, [LL]). D2(c), D6 and
  D8 are labelled known in substance. The rest are new as far as we can tell.
- **No overclaim.** There is no claim of (DI₃) or of the sharp κ*; N080 stays partial with 2 ≤ κ* ≤ 3.
- **† marks.** The marks in the body match the §1.6 list exactly (ex:holes, rem:atom, coarse(c), fewsigns(b),
  rem:productsharp, lem:bathtub, bandlimited(b), fewarcs(a), alignment(b)–(d), rem:longarcs, prop:worstequiv,
  cor:shape2, prop:shape, lem:scale, prop:reduction, prop:reduction2). The verification paragraph says "four
  passes".
- **Bibliography.** I checked DSV (EJC 19(4) P24, doi 10.37236/2831), FPS (DCG 61(4) 809–829,
  doi 10.1007/s00454-018-0046-5), Hae (JCTB 82(1) 56–66, doi 10.1006/jctb.2000.2020) and St (Fund. Math. 1,
  93–104) against Crossref. [LL] Theorem 1.14 is the bathtub principle. The only content problem is [FPS] (F1).

### 6. Formalities

- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; `pdfauthor` matches, and pdfinfo shows
  "Author: Curated by Paata Ivanisvili".
- **Acknowledgment.** Exactly "This work was done with Grok Bot and Cursor agents."
- **Company names.** None, apart from the mandated acknowledgment.
- **Scratch build.** In `/tmp/audit2v4_build`: three passes to 47 pages, with no errors, no undefined
  references and no overfull boxes. There is one cosmetic underfull hbox in the bibliography (source lines
  1882–1883). The PDF differs from the repository PDF only in its timestamps.

### 7. Comparison with the other documents

- **`AUDIT.md` (fourth pass).** I agree with every verdict there.
- **`STATUS.md`.** Its claims hold, except "48 checks" (O7). Its credit line "(Haemers; FPS)" for Proposition
  11.21 is where F1 originates.
- **`constructor_D.md` §6.**
  - Its "≈" binomial coefficients became "∝" in the paper (F2).
  - Its "60 cases" was corrected to 44, but that is a count of runs, not of cases (F3).
- **`audit_hostile_D.md`.** All findings (S1, M1–M10, N1, N2) are incorporated in v4.
- **`blind_reconstruction_D.md`.** R4's 8AN is consistent with the paper. The writer's 3ν/4 improves R4's
  log(12/ν) to log(8/ν). R4's random-constant caveat is answered by the hypothesis of Theorem 1.7(b).

## Scripts and outputs (`code_audit2_v4/`)

All were run single-threaded under `nice -n 10`.

- `check_v4_rerun.txt`, `check_v4_rerun_time.txt`: the rerun of `code/check_v4.py`.
- `audit2_v4_checks.py` → `audit2_v4_checks.txt`: independent checks, Parts A–E (14.8 s).
- `winner_structure.py`, `winner_structure2.py`, `winner_extent.py` → the corresponding `.txt` files: replay
  of `code_D/general_search2.py` with the same seeds (about 39 s each), with section classes, events, runs,
  extents and the coefficient deviations used in F2.

## Confirmation round (version 4, revision 1)

Checked: commit 226c04ae; `main.tex` md5 232e604bf36fbb851bd2d00c960f456e; `main.pdf` md5
9017d0848424b0975f32a36f3c125efb (working tree, 48 pp.). The diff against f5a82066 has 18 hunks, each a single
source line, as `STATUS.md` says. I read every hunk.

### Verdict: PASS

No fixes remain.

### 1. My required fixes

- **F1 ([FPS]).** [FPS] is now cited only for the general fact that its probabilistic construction proves
  (Theorem 1.6 of the arXiv version). That fact is that graphs of bounded VC dimension need not contain
  complete or empty bipartite subgraphs with parts of linear size. This holds in both places, line 204 (§1.5)
  and line 1671 (§11.7). The incidence-free bound is credited to [Hae, DSV]. The "standard example" sentence is
  gone. Using audit 1's R11(b) instead of my F1 is fine. The writer's point is correct: in the incidence graph
  the bicliques are trivially small, and the relevant pairs are the incidence-free ones.
- **F2 (§12, "Arbitrary sets").** The merged text (line 1719) agrees with `winner_structure.txt`,
  `winner_structure2.txt` and `winner_extent.txt` on every point:
  - The values of k are 1,2,3,3,4,4,5,5,6 for μ(E) = 2⁻²,…,2⁻¹⁰, and a_j = 0 exactly for j > k.
  - The relative errors are 0, 6.6, 10.6, 2.7, 3.8, 0.9, 1.2, 0.3 and 0.9%. So the bounds "11% at 2⁻⁴, 7% at
    2⁻³, 4% otherwise" hold. The largest "otherwise" value is 3.8%, at 2⁻⁶, computed in full precision.
  - Up to a rotation, the description (X₊ × (½+I)) ∪ (X₋ × I) holds for every μ ≥ 2⁻⁸, with equal arc
    lengths on X₊ and X₋.
    - At 2⁻⁴ and 2⁻⁵ there are extra centred pieces of 5 cells and 1 cell, over which the θ-section has 256
      of 1024 patterns, i.e. probability ¼.
    - At 2⁻⁹ the sections have 17 and 15 cells in 1 and 3 runs; at 2⁻¹⁰ they have 5 and 9 runs. All lie
      within 9, 9, 10 and 12 cells of ½ and 0.
  - "At most 3 values" is right, because at 2⁻² the ω-sections take 2 values.
- **F3.** "44 runs, which cover 32 distinct triples (s,N,g) with g ∈ {¼, 1/16}" is in line 1707, exactly as
  proposed.

### 2. The writer's departures from my text

- **Rotation.** The rotation is needed, and it is right to apply it to μ(E) ≥ 2⁻⁸ (audit 1's O4).
  - At 2⁻² the arcs over X₊ and X₋ are centred at cells 116 and 372, and at 2⁻³ at cells 128 and 384. So a
    rotation of 140 or 128 cells centres them at ½ and 0.
  - At 2⁻⁶ and 2⁻⁸ the offsets are −4 and +4 cells; at 2⁻⁴ and 2⁻⁵ they are ±½ cell.
- **X₊ at 2⁻⁹.** The section over X₊ is a single arc of 17 cells. My F2 wording ("the sections over X± are not
  arcs") was wrong there, and the run counts in the revision are correct.
- **The 4% bound.** It is correct (above).
- **The 9-run argument (from my O8).** It holds.
  - `alt()` returns the best iterate's bottom eigenvector together with the set selected from the previous
    iterate's f.
  - I recorded the selecting f directly (`code_audit2_v4/selecting_f.py` → `selecting_f.txt`, same seeds, same
    log ratios). At 2⁻¹⁰ the f that selected the final set has a_j = 0 exactly for j ≥ 7.
  - So its cell energy is a trigonometric polynomial of degree ≤ 6 in the cell position. By Lemma 11.10 an
    exact threshold selection has at most 6 runs, but the X₋ section has 9.
  - At 2⁻⁹ the selecting f has degree 5, and the sections have 1 and 3 runs.
  - The ratio 44.67 is the 50-digit value: `general_search2.py` sets `mp.mp.dps = 50` and recomputes
    eigenvalues below 10⁻¹¹.
- **O5 and O6 skipped.** Both were optional, and the present Haemers attribution is accurate.

### 3. Audit 1's fixes: no new error

- **R1–R3 (lines 185, 1599, 1864).** They now state the hypotheses of Proposition 11.20: G closed with empty
  interior, φ_*(P|_X) ≪ m, and product sets of positive measure. R3's "when b = 0" matches Proposition 11.19.
- **R4, R5 and the definition of spectral spread (lines 183, 199, 1734).** All match Corollary 11.22(c): "0 and
  the spectrum are not contained in K_j consecutive integers".
- **R6 (line 1625).** "The smallest value … found" is accurate.
- **R7 (lines 1703, 1723).**
  - The provenance agrees with `code_D` and with the verification paragraph, which only says that the
    numerical experiments are not proofs.
  - The 50-digit recomputation is in the code.
  - The hostile audit records byte-identical reruns of two `code_D` scripts.
- **R9 (line 1715).** I recounted the starts from `general_search2.py`: 10, 13, 15, 17, 19, 20, 21, 22 and 21
  per measure, plus 4 basin hops, which gives 14 to 26.
- **Audit 1's O1 (proof of Lemma 11.7, line 1404).** "Some J_i has length 1" gives Y_ω = T. Y is defined by
  m((I+t)∖F_ω) = 0, and an arc of length 1 fills T up to a null set.
- **Audit 1's O5 (line 1858).** The constant C₆′ ≥ 3C₁₁(a + log₂(8A)/log 2) is sufficient.
  - Take L = log(12/y) ≥ 2e and spec ∪ {0} inside e^{aL²} consecutive integers.
  - Theorem 1.7(b) bounds the logarithm of the new term by C₁₁·L·(aL² + (1 + log₂(8A))·L), using
    log(8/y) ≤ L, log(1/y) ≤ L and log(8A) ≤ log₂(8A)·L.
  - That is at most C₁₁(a + (1 + log₂(8A))/(2e))·L³ ≤ C₆′L(x)³, since L(y) ≤ L(x).
- **My optional O2 and O3 (lines 1709, 1466).** Both are applied as written.

### 4. Build and formalities

- **Build.** A fresh copy in `/tmp/audit2v4r1_build` ran four pdflatex passes to 48 pages, with no warnings,
  no undefined references and no overfull boxes. The only notice is one underfull hbox in the [Hae] entry
  (badness 5231), as before. There is no "??" in the text.
- **Repository PDF.** Its text, extracted with `pdftotext -layout`, is identical to that of the scratch build.
- **Author and metadata.** The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`;
  pdfauthor and the PDF Author field are the same, and Creator and Producer are empty.
- **Acknowledgment.** Exactly "This work was done with Grok Bot and Cursor agents." (line 1871).
- **Company names.** None, apart from that acknowledgment.
- No git writes; `main.tex` was not edited.
