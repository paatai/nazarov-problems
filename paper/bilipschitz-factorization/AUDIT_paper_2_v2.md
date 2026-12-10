# Paper audit 2 of version 2: `paper/bilipschitz-factorization/` (N082)

Version 2 title: "The quasiconformal factorization of Nazarov–Polterovich–Sodin is not uniformly Lipschitz".

- **Files audited.**
  - `main.tex`: md5 `1747e5d02915d454606c7013f72b28a9`, commit `b7d631c3`.
  - `main.pdf`: md5 `06328fe93cf4e38238aa1f54df8db511`, 20 pages.
  - `STATUS.md`: the section "Version 2".
  - `code/`.
- **Sources.**
  - In `targets/bilipschitz-factorization/`: `constructor_B.md`, `audit_hostile_B.md`, `blind_statements_B.md`,
    `blind_reconstruction_B.md`, `AUDIT.md`, `code_B/`, `code_hostile_B/`, `code_blind_B/`.
  - Version 1 of the paper (commit `95558b34`), used for comparison.
- **Focus.** Consistency, credits, literature and code, within a full audit.
- **What this audit wrote.** No git write command was run. Only this file and `code_audit2_v2/` were written. All builds
  and reruns were done in fresh `/tmp` directories.

## Verdict: PASS WITH FIXES

No mathematical error was found. The build is clean, and every script rerun reproduces its stored output. Three minor
fixes are required, all in the verification record or the numerics section and none in a proof:

- **R1.** Two maxima printed in §10(e) do not match the script output.
- **R2.** The new (†) list leaves out Theorem D(i)(b),(ii), which only the hostile audit of the first pass checked.
- **R3.** The paper does not state that Lemma 8.4 is new.

These are six Old/New pairs in all.

- Each Old string occurs exactly once in `main.tex`, and no New string occurs in it.
- A copy with all six pairs applied builds cleanly: four pdflatex passes, 0 errors, 0 warnings, no undefined references,
  no overfull or underfull boxes, no `??`, 20 pages.
- The check is `code_audit2_v2/check_fixes.py`; its output is in `code_audit2_v2/out_check_fixes.txt`.

## Required fixes

### R1. §10(e): two maxima do not match the script output

The paper's §10(e) reports two quantities from the proof of Lemma 8.4, \(|\eta|/(\delta/r+r)\) and \(Q\). The stored
output `code/out_lemmaC_indep.txt` gives these maxima over \(\lambda\in\{1,-1,3\}\) and all \(N\); my rerun reproduced
the file exactly.

| Range | max \(\lvert\eta\rvert/(\delta/r+r)\) | max \(Q\) |
|---|---|---|
| Lemma range \(C_1\delta\le r\le r_1\) | 0.847 (\(\lambda=3\), \(N=2\)) | **0.951** (\(\lambda=-1\), \(N=2\)) |
| Wide range \(2\delta\le r\le\frac14\), \(\delta=10^{-3}\) | 1.992 (\(\lambda=1\), \(N=20\)) | **1.153** (\(\lambda=-1\), \(N=100\)) |

The hostile audit's own table (`audit_hostile_B.md`, lines 88–90) also gives \(Q\le0.95\) and \(Q\le1.15\). The paper
prints 0.96 and 1.16, which match neither source. Nor are they a consistent upward rounding, since 1.992 is printed as
1.99.

**R1a.**
- Old: `the maxima are $0.85$ and $0.96$`
- New: `the maxima are $0.85$ and $0.95$`

**R1b.**
- Old: `they are $1.99$ and $1.16$`
- New: `they are $1.99$ and $1.15$`

### R2. The (†) list omits Theorem D(i)(b) and (ii)

The record shows that the blind reconstruction of the first pass did not check these parts:

- `AUDIT.md`, lines 22–24, says the first-pass blind statement H1 "as phrased in the task is nearly a tautology", and that
  "The substantive content of Theorem 1 (the constraint on c) was left to the hostile audit."
- Version 1's `STATUS.md` (lines 392–394, item 1 of "Not covered by both pre-paper audits") accordingly says: "The
  constraint (b) and the converse (ii) were checked by the hostile audit only, and later by both paper audits."

The (†) scheme is new in version 2. It carries over every other entry of that list: Theorem B, Proposition F,
Proposition 9.1 (formerly 8.1), Lemma 7.5 and the second proof of Theorem A. Theorem D is the only entry left out. As
the paper stands, an unmarked Theorem D reads as checked by both passes.

The coordinator's "VERIFIED (hostile audit + blind reconstruction)" line in `AUDIT.md` lists Theorem 1 under both
passes, but `AUDIT.md` itself qualifies that in lines 22–24.

**R2a** (marker paragraph, §1.5).
- Old: `Theorem~\ref{thm:B} and Propositions~\ref{prop:F} and~\ref{prop:lip} by the hostile audit of the first pass;`
- New: `Theorem~\ref{thm:B}, Propositions~\ref{prop:F} and~\ref{prop:lip}, and parts (i)(b) and (ii) of Theorem~\ref{thm:D} by the hostile audit of the first pass (the blind reconstruction of the first pass checked only the form~(c) of $\mu_h$);`

**R2b** (statement of Theorem D).
- Old: `\item[(b)] $c\,\overline{u_z}\in L^2_{\rm loc}(\D)$`
- New: `\item[(b)] \onepass{} $c\,\overline{u_z}\in L^2_{\rm loc}(\D)$`

**R2c** (statement of Theorem D).
- Old: `\item[(ii)] Conversely, for every measurable $c$ with (a) and (b)`
- New: `\item[(ii)] \onepass{} Conversely, for every measurable $c$ with (a) and (b)`

### R3. Credits: Lemma 8.4 is not said to be new

`AUDIT.md`, line 87, gives the second-pass novelty verdict: "Lemma C, Theorems 1–2, Corollary 3 NEW AS FAR AS WE CAN
TELL". Line 71 agrees. Lemma C is Lemma 8.4 of the paper. §1.5 says "new as far as we can tell" for Theorems G and H
and Corollary 9.2, but says only that Lemma 8.4 "is elementary".

**R3.**
- Old: `Lemma~\ref{lem:coeff} is elementary; the point is that its constants do not depend on $N$.`
- New: `Lemma~\ref{lem:coeff} is elementary and new as far as we can tell; the point is that its constants do not depend on $N$.`

### Check of the fixes (`code_audit2_v2/out_check_fixes.txt`)

```
main.tex md5 1747e5d02915d454606c7013f72b28a9 (matches audited 1747e5d02915d454606c7013f72b28a9)
R1a: Old occurs 1 time(s), New occurs 0 time(s)
R1b: Old occurs 1 time(s), New occurs 0 time(s)
R2a: Old occurs 1 time(s), New occurs 0 time(s)
R2b: Old occurs 1 time(s), New occurs 0 time(s)
R2c: Old occurs 1 time(s), New occurs 0 time(s)
R3: Old occurs 1 time(s), New occurs 0 time(s)
pdflatex pass 1..4: exit 0
log counts: {'errors': 0, 'warnings': 0, 'undefined': 0, 'overfull': 0, 'underfull': 0, '??': 0} | pages: 20
acknowledgment sentence occurs 1 time(s)
ALL CHECKS PASS
```

The rendered PDF was also inspected: "(b) (†) c ū_z ∈ L²_loc …", "(ii) (†) Conversely, …", and the extended marker
paragraph all set correctly.

## Optional suggestions (not required)

- **O1. Remark 7.6.** The remark says the proofs use only that \(\mu_F=m\,\overline{u_z}/u_z\) with \(m\) continuous,
  "so does the proof of Theorem H". The proof of Theorem H uses more: through Theorem G and Lemma 8.4 it also needs the
  bound \(\Lambda_\varphi=\max|\nabla\varphi|/\varphi\) near \(z^*\), so \(m\) must be Lipschitz there. Consider
  "so does the proof of Theorem H, which also uses the bound \(\Lambda_\varphi\) of Section 8".
- **O2. §1.3.** "for the NPS-type maps \(A\circ h_F\) a one-sided bound can be forced by shrinking \(A\)" tacitly uses
  \(\operatorname{ess\,sup}_{\frac12\mathbb D}|Dh_F|<\infty\) for each fixed \(F\). This is true but not shown: \(u\) is
  smooth with finitely many critical points in \(\frac12\overline{\mathbb D}\), and near each of them \(\mu_F\) is a
  Lipschitz perturbation of the coefficient of a model map of Proposition E(a). A short parenthesis, or "can presumably
  be forced", would cover it.
- **O3. Remark 8.9 and §1.3.** "The proof never looks at the disc \(|z-z^*|<C_1\delta\) …; there only the bound \(K'\)
  for the dilatation is used". The two halves pull against each other. Suggest "In the disc … the proof uses only the
  bound \(K'\) for the dilatation". Likewise, §1.3's "it never looks at the scales below \(C_1\delta\)" could read "it
  uses only the dilatation bound at the scales below \(C_1\delta\)".
- **O4. Notation.**
  - The §8 preamble sets \(\zeta=z-z^*\) "throughout this section", but in §8.5 \(\zeta\) is the blow-up variable of
    \(\tilde H_i\).
  - \(\kappa\) is the amplitude in Theorem D and §§1, 3, and also the constant \(1+C_{K_\beta}/4\) in the proof of
    Theorem H.
  - Renaming one symbol in each pair would avoid the clash.
- **O5. §10(e).** `lemmaC_indep.py` samples random points and also the bottom of each range. The paper mentions only
  random points.
- **O6. §10(f).**
  - The cutoff \(\chi_R\) in `fft_scale.py` is a \(C^1\) cosine taper, not a smooth one.
  - "\(|\partial_z\Phi(1)|\) equals 0.744, …" holds only up to the variation with \(R\). Over \(R\in\{2,4,8,16\}\) the
    output gives 4.9768–4.9780 (\(N=16\)) and 7.4807–7.4825 (\(N=32\)) for \(b=-0.6\). "equals, to within \(10^{-3}\)
    for all four \(R\)," would be exact.
- **O7. Pinpoints.** No correction is needed, but pinpoints are available:
  - Teichmüller's modulus theorem (Remark 8.11): [LV, p. 56], as cited by Gutlyanskiĭ–Sugawa; [Ah, Ch. III, §A]
    ("Three extremal problems").
  - The composition rule (8.1): [Ah, Ch. I, §C] ("Composed mappings").
  - The analytic definition: [Ah, Ch. II, §B].

## What was verified

### 1. Consistency after the change

- **rem:missing.** It is removed: no label and no `\ref`. Version 1 and version 2 share 47 labels. The only label
  removed is `rem:missing`. The 16 new labels are those of Theorems G and H, display (1.7), §8 and Corollary 9.2.
- **Problem 2** (`prob:lip`) is headed "[answered negatively in Corollary 9.2]". Corollary 9.2 gives
  \(\sup_F\operatorname{ess\,sup}_{\frac12\mathbb D}|Dh_F|=\infty\) for the solution \(\varphi\) of [NPS, Lemma 3.3]
  with \(c_1|\lambda|<1\), or any positive solution with \(1-c_1|\lambda|\le\varphi\le1\).
- **Problem 1** (`prob:bl`) asks about (BL), (Lip) and (C¹) for maps other than the NPS map. The paragraph after it says
  the NPS map with fixed \(\varphi\) cannot give a positive answer. It ends "We do not know whether some amplitude in
  Theorem D gives maps that are uniformly bi-Lipschitz, or uniformly Lipschitz, on \(\frac12\mathbb D\)", so (Q2-int)
  is stated as open.
- **Abstract** ("The question itself remains open, because it allows \(h\) and \(\varphi\) to depend on \(F\); so does
  the question whether some admissible factorization satisfies the one-sided bound"), **introduction** (§1.1 last
  paragraph, §1.3, §1.4) and **Organization** all agree with this.
- The abstract's "for every positive solution \(\varphi\) bounded above and below" matches Theorem H. For
  \(\lambda\ne0\), \(\varphi\) cannot equal 1 on an open set, so a point \(z^*\) with \(\varphi(z^*)\ne1\) exists in the
  half disc.
- **No superseded version-1 statement remains.** "missing step" and "lower bound for \(\lambda_\delta\)" survive only in
  the historical sentence of "Verification". Nothing still says that Problem 2 is open or that the one-sided bound for
  the NPS map is undecided.
- **Numbering** matches STATUS.

  | Label | Number |
  |---|---|
  | lem:belinskii | 8.2 |
  | lem:coeff | 8.4 |
  | prop:dini | 8.6 |
  | rem:mechanism | 8.9 |
  | eq:Nchoice2 | 8.10 |
  | rem:blind | 8.11 |
  | prop:lip | 9.1 |
  | cor:lip | 9.2 |
  | prob:bl | 1 |
  | prob:lip | 2 |
  | eq:FNad | 1.7 |

  Comparing the `.aux` files of the two versions, the only numbers that moved are sec:role (8→9), prop:lip (8.1→9.1)
  and sec:numerics (9→10). §§1–7 are unchanged. No internal number is hard-coded: every hard-coded number in the text is
  a pinpoint in another work.

### 2. Credits and markers

Checked against `AUDIT.md`, `audit_hostile_B.md`, `blind_statements_B.md`, `blind_reconstruction_B.md` and
`constructor_B.md`.

- **Lemma 8.2** is the upper half of Belinskiĭ's inequality, marked KNOWN. Hostile §8 (line 329) cites "Belinskiĭ 1954;
  Lehto–Virtanen, 2nd ed., p. 222; Gutlyanskiĭ–Sugawa 2001". ✓
- **Proposition 8.6.** The paper says the method is classical and the combination "routine … we did not find in the
  literature", which matches the hostile verdict. It carries (†), hostile audit of the second pass only; the blind
  reconstruction used the same method inside its proof of Theorem G, as the paper says. ✓
- **Theorems G, H and Corollary 9.2** are "new as far as we can tell". ✓ Lemma 8.4: see R3.
- **Hostile audit of the second pass.** Each claim in the "Results added in version 2" paragraph matches the record:
  - It re-derived every step, checked cited results and reran the scripts.
  - It ran the 80-digit test with \(|m(z^*)|\in\{0.549,0.584\}\) ("between 0.54 and 0.59") and \(N\le2000\).
  - It checked the mechanism with the actual coefficients and its own solver (`scale_true_coeff.py`).
  - It found no fatal, serious or moderate error. The one minor fix, C3-a (\(c_1|\lambda|<1\)), is in Corollary 9.2.
  - Its correction S-a appears in Remark 8.9.
  - Its optional suggestions P-a and T2-a are adopted. ✓
- **Blind reconstruction of the second pass.** It was given Theorem G, Lemma C in qualitative form, and Theorem H with
  Corollary 3, plus version 1. It proved all of them with its own lemmas and constants: Theorem H in the "all small
  \(\delta\)" form, and the two Teichmüller steps written up as Remark 8.11 (i)–(ii), from its Steps 3 and 7. ✓
- **(†).**
  - The version-2 items (Proposition 8.6; Remark 8.11 for the blind of the second pass) are correct.
  - The version-1 items are correct but incomplete: see R2.
  - The statements say Theorem A does not depend on its second proof, and Theorem H does not depend on Remark 8.11. ✓
- **(‡)** appears once, at the contradiction hypothesis in the proof of Theorem H (`main.tex` line 650).
  - Compared with `constructor_B.md` §5 (lines 272–275, "for every \(\alpha\) there is \(\delta_\alpha>0\) with
    \(|Dh_\delta|\le L\) … for all \(0<\delta<\delta_\alpha\)"), steps (a)–(f) are otherwise the constructor's text.
  - The change is valid: steps (a)–(f) use only a sequence \(\delta_i\to0\) along which the bound holds, so failure
    follows for all small \(\delta\).
  - Theorem H in this stronger form was checked as a statement only by the blind reconstruction, with its own proof. The
    (‡) note and the "Results added in version 2" paragraph disclose this, so no (†) is needed.
- **[Numerical.]** markers sit on Remark 8.9 and on §10(a)–(f). No proof cites §10. ✓

### 3. Bibliography

The `thebibliography` environment is identical to version 1. The pinpoints that are new in version 2 are [LV, p. 222],
[LV, Ch. II], [LV, Chs. III and IV], [Ah, Ch. I], [Ah, Chs. I and II] and [Ah, Ch. III]. All are correct, and no
correction is needed.

**[LV]**
- The DOI `10.1007/978-3-642-65513-5` resolves. Crossref and OpenAlex both give "Quasiconformal Mappings in the Plane",
  O. Lehto and K. I. Virtanen, 1973, matching the entry (2nd ed., Grundlehren 126).
- zbMATH Zbl 0267.30016 is the English 2nd edition, translated by K. W. Lucas.

**[LV, p. 222]** (Belinskiĭ)
- Gutlyanskiĭ–Sugawa, *On Lipschitz continuity of quasiconformal mappings*, Report 83 of the Jyväskylä mathematics
  report series (2001), 91–108, cite "[14, p. 222]" for the same inequality.
- Their [14] is Lehto–Virtanen, 2nd ed., 1973.
- Page 222 lies in Ch. V (pp. 190–238, from the Crossref chapter records).

**[LV, Ch. II]** (Remark 8.11): Ch. II is pp. 52–108, the geometric and distortion chapter. Gutlyanskiĭ–Sugawa cite
Teichmüller's modulus theorem as "[14, p. 56]".

**[LV, Chs. III and IV]** (§8 standard facts): pp. 109–160 and 161–189, the real-variable and analytic
characterizations.

**[Ah]**
- The DOI `10.1090/ulect/038` resolves. Crossref and OpenAlex give "Lectures on Quasiconformal Mappings", L. V. Ahlfors,
  2006, University Lecture Series 38, matching the entry (2nd ed.).
- The table of contents gives:
  - Ch. I, "Differentiable quasiconformal mappings", with §C "Composed mappings", for (8.1).
  - Ch. II, "The general definition", with §B "The analytic definition".
  - Ch. III, "Extremal geometric properties", with §A "Three extremal problems" (Teichmüller's) and §C "Mori's
    theorem".

All other DOIs in the bibliography resolve with matching metadata. Publisher pages were behind script challenges, so
Crossref, zbMATH, OpenAlex and the Gutlyanskiĭ–Sugawa text were used instead.

### 4. Title

The title is accurate and not overstated.

- It is implied by Theorem H and Corollary 9.2. For the solution \(\varphi\) of [NPS, Lemma 3.3] and \(q\equiv\lambda\)
  with \(|\lambda|<\varepsilon_0\) and \(c_1|\lambda|<1\), \(\sup_F\operatorname{ess\,sup}_{\frac12\mathbb D}|Dh_F|=\infty\).
- It concerns the normalized NPS map \(h_F\), which is unique up to a rotation and is the map [NPS] construct.
- It claims nothing about NPS-type maps \(A\circ h_F\) (see §1.3) or about other factorizations; the abstract and
  Problem 1 say these stay open.
- It is stronger, and more accurate, than version 1's "bi-Lipschitz".
- The ASCII `pdftitle` matches the title.

### 5. Code

**Inventory.** All 17 files of `code/` match the md5s in STATUS:

| File | md5 |
|---|---|
| check_lemmaC.py | `ae20007c` |
| lemmaC_indep.py | `3288cbf0` |
| fft_scale.py | `14c39d4d` |
| run_fft_scan.sh | `fbcc90b7` |
| out_check_lemmaC.txt | `5b35378e` |
| out_lemmaC_indep.txt | `11fc6783` |
| out_fft_scale.txt | `6866823d` |
| residue_formula.py | `1b27c7c0` |
| residue_formula_output.txt | `dd520784` |
| pv_quadrature.py | `da7b86e3` |
| pv_quadrature_output.txt | `fcfa972e` |
| exact_models.py | `99af662a` |
| exact_models_output.txt | `095c203e` |
| beltrami_fft.py | `f5fb5074` |
| beltrami_fft_output.txt | `94f15794` |
| beltrami_fft_grid.py | `813e9788` |
| beltrami_fft_grid_output.txt | `cc8ce429` |

The largest file is 8.1 kB. Every file is under 1 MB, including `main.pdf` (515 309 bytes) and `main.tex`.

**Reruns.** Each script ran from a fresh `/tmp` copy, one at a time, pinned to one core with `taskset -c 0` and with
`OMP/OPENBLAS/MKL_NUM_THREADS=1`. `run_fft_scan.sh` asks for two FFT workers; pinning makes the run single-threaded in
effect, as the writer's rerun was.

| Script | §10 | Wall time | Result |
|---|---|---|---|
| `check_lemmaC.py` | (e) | ≈30 s | identical |
| `lemmaC_indep.py` | (e) | ≈29 s | identical |
| `run_fft_scan.sh` (`fft_scale.py`) | (f) | ≈355 s | identical except printed run times |
| `residue_formula.py` | (a) | 5 s | identical except the runtime line |
| `pv_quadrature.py` | (b) | 41 s | identical except the runtime line |
| `exact_models.py` | (c) | 2 s | identical |
| `beltrami_fft.py` | (d) | 104 s | identical except the runtime line |
| `beltrami_fft_grid.py` | (d), grid study | not rerun | — |

The FFT scan finished under the 6-minute limit. The grid study was skipped under the 6-minute rule: its stored output
reports 174.7 s + 190.0 s for its two halves, on grids up to 4096². The paper says it was not rerun for version 2, and
§10(d) is unchanged from version 1.

**Number tracing.**
- §10(e): every number traces to `out_lemmaC_indep.txt` or `out_check_lemmaC.txt`, except the two maxima of R1.
  - \(k_\varphi=0.6\).
  - \(|m(z^*)|\in\{0.549,0.584\}\).
  - \(N\in\{1,\dots,2000\}\).
  - \(a\ge10.5\) and \(A\ge42\) (10.54 and 42.42).
  - 0.85 (0.847) and 1.99 (1.992).
  - Finite differences within \(2\cdot10^{-9}\) (max \(1.53\cdot10^{-9}\)).
  - \(|m(z^*)|\le0.11\) (0.0125, 0.1084, 0.0763).
  - \(Q\le0.70\) (0.698).
- §10(f): every number traces to `out_fft_scale.txt`.
  - \(L(1)\in[1.359,1.538]\), changing by at most \(3\cdot10^{-4}\) with \(R\).
  - \(|\partial_z\Phi(0)|\in[0.977,1.218]\).
  - The six values of \(|\partial_z\Phi(1)|\) (see O6).
  - The pole factors 0.60/0.55/0.55 and 1.34/1.36/1.37, against \(2^{-\alpha}=0.552\) and 1.377.
  - Mesh halving changes values by under 1% (max 0.64% for the reported quantities). Enlarging the box changes them by
    under \(10^{-4}\) (max \(6.7\cdot10^{-5}\)).

### 6. Build and formalities

**Build.** Four pdflatex passes of the unmodified `main.tex` in a fresh `/tmp` directory:
- every pass exited 0;
- 0 errors, 0 warnings, 0 undefined references, 0 overfull and 0 underfull boxes;
- 20 pages, 515 309 bytes, no `??` in the extracted text.

The PDF equals the working-tree `main.pdf` (md5 `06328fe9…`, the audited file) apart from `/CreationDate`, `/ModDate`
and `/ID`, and the extracted text is identical.

The `main.pdf` in git (at `b7d631c3` and at HEAD) is still the version-1 PDF: md5 `1090230a…`, 14 pages. This is by
design; the commit message of `b7d631c3` says "PDF held back until both audits pass". After the fixes, the rebuilt PDF
should be committed with `main.tex`.

**Formalities.**
- The author line is exactly "Curated by Paata Ivanisvili", in `\author` and in `pdfauthor`.
- The PDF Creator and Producer fields are empty.
- The acknowledgment sentence occurs exactly once.
- There is no e-mail address and no affiliation (`\address`, `\email` and `\curraddr` are absent).
- No company name appears outside the acknowledgment. The only institution name is a report-series venue in the
  bibliography.
- Links are DOI links only.

### 7. Mathematics (spot checks)

The full proofs were re-derived by the second-pass hostile audit. I checked the following:

- the non-constancy of \(F_\delta/\varphi\) for every \(\delta\) in Lemma 8.4;
- Theorem H, steps (a)–(f), including the (‡) change;
- Corollary 9.2: \(c_1|\lambda|<1\) gives \(\inf\varphi\ge1-c_1|\lambda|>0\), and \(D(z^*,\frac14)\subset\frac12\mathbb D\);
- Remark 8.11 (i)–(ii) against the blind reconstruction's Steps 3 and 7;
- the hypotheses of Proposition 8.6 as used in the proof of Theorem G: \((1+|b|)C\delta<(1-|b|)r_1\) and the \(\frac12\)
  condition;
- the monotonicity in \(|b|\) of the factors of \(c_0\).

No error was found.

## Files written by this audit

- `AUDIT_paper_2_v2.md` (this file).
- `code_audit2_v2/check_fixes.py` (4.1 kB): checks that each Old occurs exactly once, applies the fixes to a `/tmp` copy,
  builds it with four passes, and checks the log and text.
- `code_audit2_v2/out_check_fixes.txt` (0.7 kB): its output.

## Confirmation of revision 1

**Result: PASS.** Revision 1 (commit `c2c50642`) is confirmed. No further fix is needed.

- **Files checked.**
  - `main.tex`: md5 `32bc6b4c55918e38a077b5c42eff19e0`, the same in the working tree and in `c2c50642`.
  - Working-tree `main.pdf`: md5 `13e9d8ab329c9b579292197e852f49b4`, 20 pages.
- **What this confirmation wrote.** No git write command was run. Only this section was added; the build was done in a
  fresh `/tmp` directory.

### (a) My fixes are in place

All six pairs were applied exactly: R1a, R1b, R2a, R2b, R2c and R3.

- Each Old string occurred once in `b7d631c3` and occurs nowhere in `c2c50642`.
- Each New string occurs exactly once in `c2c50642`.
- The rebuilt PDF shows all six changes:
  - "the maxima are 0.85 and 0.95" and "they are 1.99 and 1.15";
  - "(b) (†) …" and "(ii) (†) Conversely, …" in Theorem D;
  - "parts (i)(b) and (ii) of Theorem D" in the marker paragraph;
  - "elementary and new as far as we can tell" for Lemma 8.4.

### (b) The Remark 7.6 change is correct

- Old: `that is real and non-zero at $z^*$; so does the proof of Theorem~\ref{thm:H}.`
- New: `that is real and non-zero at $z^*$; so does the proof of Theorem~\ref{thm:H}, which uses in addition that $m$ is Lipschitz near $z^*$ (Lemma~\ref{lem:coeff}).`

The added claim is true. The proof of Theorem H goes through Theorem G, which uses Lemma 8.4. Step 5 of the proof of
Lemma 8.4 bounds \(|m(z)-m(z^*)|\le\Lambda_\varphi r\) on \(\overline{D(z^*,s/2)}\), using
\(|\nabla m|\le|\nabla\varphi|/\varphi\). Mere continuity of \(m\) would not give the \(O(r)\) term that Proposition 8.6
needs. This is the point of my optional suggestion O1.

The following "They do not apply to (BL)" still reads correctly.

### (c) Nothing else changed

- Applying the seven replacements (my six pairs and the Remark 7.6 pair) to the audited `main.tex` of `b7d631c3`
  reproduces the `main.tex` of `c2c50642` byte for byte.
- `git diff b7d631c3 c2c50642` changes no file in `code/`. Apart from `main.tex`, it touches only `STATUS.md` (the new
  'Version 2, revision 1' section, which lists the seven replacements correctly) and the two audit reports and their
  scripts.

### (d) Fresh build

Four pdflatex passes of the new `main.tex` in `/tmp/audit2v2_confirm_142623`:

- every pass exited 0;
- 0 errors, 0 warnings, 0 undefined references, 0 overfull and 0 underfull boxes;
- 20 pages, 516 487 bytes;
- no `??` in the extracted text.

The extracted text is identical to that of the working-tree `main.pdf`. The two PDFs are also byte-identical apart from
`/CreationDate`, `/ModDate` and `/ID`.

The metadata are unchanged: the ASCII title, `pdfauthor` "Curated by Paata Ivanisvili", and empty Creator and Producer
fields. The acknowledgment sentence occurs once.
