# Paper audit 2 (version 2): poincare-cube-lp (N205)

**Verdict: PASS WITH FIXES.** I found no mathematical error, no wrong citation and no code discrepancy. The two
required fixes are minor. R1 gives the full definition of δ₁ in the proof of Proposition 8.11 (the ‡ local theorem).
R2 corrects an ambiguous phrase in the Marks paragraph, which can be read as saying that Lemmas 8.7 and 8.9 and
Proposition 8.8 are given in a blind reconstruction's version; they are given in the write-up's version.

Focus of this audit: consistency, credits, literature and code, with a full read of Section 8.

## 0. Scope

- `main.tex` md5 `51b522e5ea50951a5e7803cbff53dd40` (version 2, as committed).
- `main.pdf` in the working tree: md5 `bf09a363d666d5043f3d1e5b1885d115`, written before this audit started. Its
  extracted text is identical to that of a fresh build of `main.tex`. The commit holds the PDF back, so `HEAD` still
  contains the version-1 PDF.
- Compared with version 1 of `main.tex` (md5 `94955758…`, read from history, read-only).
- Sources: `targets/poincare-cube-lp/AUDIT.md`, `audit_hostile_B.md`, `blind_statements_B.md`,
  `blind_reconstruction_B.md`, `blind_reconstruction_B2.md`, `constructor_B.md`, `STATUS.md`, `targets/ROLES.md`.
- Written by this audit: only this file and `code_audit2_v2/check_fixes.py` (6.3 kB). I ran no git write command
  and edited nothing else.

## 1. Consistency after the change

- **The old Gaussian problem is answered.** Version 1 asked (Problem `prob:gauss`) whether κ^G_p ≥ 1 for p close
  to 2. That label is gone, and §1.5 says that the first version asked this and that Theorem G and Corollary H
  answer it. No superseded statement survives: I checked the abstract, §1.2, §1.5, §1.6, the Marks paragraph, §9 and
  §10, and diffed them against version 1.
- **Problem 9.1** asks for p_G = inf{p₀ : κ^G_p ≥ 1 on [p₀, 2)} and whether p_G = p_* ≈ 1.1156. The surrounding claims
  are correct:
  - p_G > 1, because the sharp constant √(2/π) < 1 at p = 1 is approached by mean-zero functions, and the ratio of a
    fixed test function is continuous in p.
  - p_G ≤ 2 − δ₀, by Corollary H.
  - Every p₀ as in Problem 1.10 satisfies p₀ ≥ p_G, since κ_p ≤ κ^G_p.
- **The cube problem stays open.** Problem 1.10 is kept. §1.6 and Remark 8.16 (‡, explicitly not a proved statement)
  say that the transfer to the cube would need a mixed cube–Gaussian Pólya–Szegő principle.
- **Numbering** (from `main.aux`) matches STATUS: Problem 1.10, (1.9) = `eq:gaussH`, Theorem 8.1, Lemmas 8.3–8.7,
  Proposition 8.8, Lemmas 8.9–8.10, Proposition 8.11, (8.12), Proposition 8.13, Remarks 8.14–8.16, Problem 9.1. All
  internal references use `\ref`. The only hard-coded numbers are citations of external works and the INV17
  quotation. The build has no undefined references and no "??".
- **The Marks sentence** "Of the marked statements only Proposition 8.11 … is used in the proofs" is correct.
  Proposition 8.11 (‡) is used in Proposition 8.13 and Theorem G. The explicit bound of Proposition 8.8 (†),
  Remark 8.14 (†), Remark 8.15 [numerical] and Remark 8.16 (‡) are not used anywhere.

## 2. Credits and markers against `AUDIT.md`

| Claim in the paper | Source | Status |
|---|---|---|
| Theorem 8.1 known; credited to Ehrhard [Ehr83, Ehr84] and Carlen–Kerce [CK01]; "Theorem 8.1 is known" | AUDIT.md (KNOWN), hostile required fix | correct |
| Sketch of Theorem 8.1 via Bobkov, coarea, extra Gaussian coordinate u + εy | blind_reconstruction_B.md | correct |
| Hostile audit: line by line, constants recomputed in interval arithmetic, no fatal or serious error | audit_hostile_B.md | correct |
| Five hostile fixes incorporated: the credit; 0.0228δ → 0.022797δ at p = 1.9 and 0.044δ by splitting at \|a\| = 1; 0.916 → 0.9161; the cube paragraph becomes a remark; the push estimate is dropped | audit_hostile_B.md, Lemma 8.7, Remarks 8.14 and 8.16 | correct |
| Level-1 blind reconstruction: dimension reduction, Proposition 8.8 in a stronger form, Lemma 8.7 with 0.205δ, Corollary H given Theorem G; Theorem G not reconstructed | blind_reconstruction_B.md (stronger form: Ent_p ≤ 0.886 E\|ψ′\|^p on [1.769, 2], the same range as Proposition 8.8) | correct |
| Level-2 blind reconstruction: hint = statement of Theorem G and the write-up's strategy, no proofs; Theorem G proved by global compactness, δ₀ not explicit, c = 1/40 | blind_reconstruction_B2.md | correct; the hint is disclosed |
| † items: p₀ = 2 − 10⁻⁶ and gain 0.00285δ (Remark 8.14 only); explicit bound of Proposition 8.8 | AUDIT.md (one pass) | correct |
| ‡ Proposition 8.11: the second blind reconstruction's local theorem with the write-up's constants c₁ = 0.044, C₄ = 451 | constructor_B.md, blind_reconstruction_B2.md | correct |
| "Results added in version 2" paragraph; novelty "new as far as we can tell", with the search described; Lemma 8.7 and Proposition 8.8 "elementary" | AUDIT.md verdict | correct |

**One problem (R2).** The Marks paragraph says that where the two passes differ (list ending "the lemmas of Section 8
named above"), the version given is a blind reconstruction's. The paragraph above it names Lemmas 8.7 and 8.9 and
Proposition 8.8 as well, and for these the version given is the write-up's. So the phrase can be read as
misattributing them.

**Lemma 8.9 can stay unmarked.** Its explicit constants 13 and 45.1 were checked by the hostile audit. The second
blind reconstruction (its Lemma 4.1) proved the bound for the case used in Proposition 8.11 (Lipschitz g with
E g = E g′ = 0) with the smaller constant C_L = 11.51. R2 states which version is given; it adds no new number.

## 3. Bibliography: the seven new entries

I checked each entry against DOI metadata and zbMATH Open. All authors, titles, journals, volumes, years and pages
are correct, and **no correction is required**. The only gap is that the issue numbers are omitted, whereas the older
entries give them (optional suggestion O5).

| Key | Verified data |
|---|---|
| Bob97 | S. G. Bobkov, Ann. Probab. 25 (1997), no. 1, 206–214; doi:10.1214/aop/1024404285; Zbl 0883.60031 |
| Bor75 | C. Borell, Invent. Math. 30 (1975), no. 2, 207–216; doi:10.1007/BF01425510; Zbl 0292.60004 |
| CK01 | E. A. Carlen, C. Kerce, Calc. Var. Partial Differential Equations 13 (2001), no. 1, 1–18; doi:10.1007/PL00009921; Zbl 1009.49029 |
| Ehr83 | A. Ehrhard, Math. Scand. 53 (1983), 281–301; doi:10.7146/math.scand.a-12035; Zbl 0542.60003 |
| Ehr84 | A. Ehrhard, Ann. Sci. École Norm. Sup. (4) 17 (1984), no. 2, 317–332; doi:10.24033/asens.1474; Zbl 0546.49020 |
| Pis86 | G. Pisier, in: Probability and Analysis (Varenna, 1985), Lecture Notes in Math. 1206 (1986), 167–241; doi:10.1007/BFb0076302; Zbl 0606.60008 |
| ST74 | V. N. Sudakov, B. S. Tsirel'son, Zap. Nauchn. Sem. LOMI 41 (1974), 14–24, Zbl 0351.28015; English translation J. Soviet Math. 9 (1978), no. 1, 9–18, doi:10.1007/BF01086099, Zbl 0395.28007 |

The citations are used correctly:
- Bobkov's functional inequality I(∫f) ≤ ∫(I(f)² + |∇f|²)^{1/2}, and its equivalence with the isoperimetric
  inequality of Sudakov–Tsirel'son and Borell.
- Ehrhard's symmetrization and Gaussian Pólya–Szegő principle, with Carlen–Kerce as a further reference.
- Pisier for the Maurey–Pisier inequality with constant π/2.

## 4. Section 8: the mathematics, at referee level

I checked every step against the write-up, the hostile audit and the second blind reconstruction:

- **Theorem 8.1.** The sketch covers smooth functions, functions with critical points (via the extra coordinate) and
  general u ∈ W^{1,p} by density, using a.e. convergence of the rearrangements and lower semicontinuity.
- **Lemma 8.3.** Hölder continuity of F with constant 2^δ; 𝓡 ≤ 2^δ|h|^p; the lower bounds for 𝓠 with ¼ and 7/16;
  and E|g′|^p ≤ 2(4ε)^{p/2}.
- **Lemma 8.4.** Integration by parts; the Hermite gap; Maurey–Pisier with π/2; the tail bound 10C/(M−1); the Hardy
  bound (q/M)^q; density.
- **Lemmas 8.5 and 8.6.** Compactness, and the spike bound 5η_k^q + 4(2/M)^{3/2}C_V.
- **Lemma 8.7.** 1.9 · 0.397496 / 2^{4.1} = 0.04404 ≥ 0.044, for δ ≤ 0.1.
- **Proposition 8.8.** Riesz–Thorin with C⊥_q = ½(8√(π/2))^{2−q}; the threshold log 2 / log(16√(π/2)) = 0.231174.
- **Lemma 8.9.** ‖1 + Z²‖_{p′} ≤ 1 + 15^{1/3} = 3.4662, so the constant is at most 45.06.
- **Lemma 8.10.** The blow-up argument with the factor ¾.
- **Proposition 8.11.**
  - 2^{1/2}(π/2)² · 2 = 6.98 ≤ 7 and ε₂ = c₁/224.
  - ‖g‖_p ≤ 5ε^{1/2} uses δ ≤ 0.1 (2^{1/1.9} · π = 4.52).
  - C₄ = 10 · 45.1, and the regimes ε ≤ ε₂δ and ε₂δ ≤ ε ≤ ε_B cover all ε ≤ ε₀.
- **Proposition 8.13.** L_k = exp(δ_k^{−1/2}), Steps 1–5 and c = c₁/4.
- **Theorem G and Corollary H.** Theorem G by density; Corollary H from Theorem 8.1 and Theorem G.

**One incompleteness (R1).** Proposition 8.11 also needs δ ≤ 0.1 (Lemma 8.7), δ ≤ δ_B (Lemma 8.10 only gives
δ_B ≤ ½) and δ ≤ c₁/(2C₄²). The closing sentence, however, defines δ₁ only through the two conditions "for small δ".

## 5. Code

- **Sizes and checksums.** `code/` has 87 files, 881,709 bytes in total, none over 1 MB. The md5 sums and sizes of
  the eight new files match STATUS:
  - `check_constants.py`: `8901c051…`, 9261 bytes; its output: `5ba319f3…`, 13655 bytes.
  - `explore_HL2.py`: `1b1b2536…`, 1209 bytes; its output: `9e70c4bc…`, 310 bytes.
  - `r5_affine_scan.py`: `469e94e3…`, 1373 bytes; its output: `32d9e804…`, 884 bytes.
  - `gauss1d_ratio.py`: `e8c0a0b9…`, 4290 bytes; its output: `85afedb1…`, 765 bytes.
- **Reruns.** The four scripts were run in sequence in a /tmp copy, with one thread
  (`OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1`) and a 300 s timeout. All four exited with code 0 and empty stderr, and
  each stdout is **byte-identical** (`cmp`) to the stored output. Wall times: 0.1 s, 0.5 s, 45.6 s and 95.8 s.
  Nothing was skipped.
- **The grids match §10:** m step 0.05 on [−6, 6] with u = ±x; a step 1/40 on [0, 10] at 30 digits; 240 cells on
  [−6, 6] with 23 starts.
- **`check_constants` output.** 43 PASS and 2 FAIL. The two FAILs are exactly the two corrections the paper states,
  0.022797 at p = 1.9 and 0.916029 > 0.916.
- **Every printed number is traceable:**

| Numbers in the paper | Source |
|---|---|
| 0.0440416 (Lemma 8.7); 0.231174 / p ≥ 1.7689 (Proposition 8.8); 45.06 ≤ 45.1 (Lemma 8.9); 1.00602; 1.00001 e^{−5999.99}; 0.0016001; 0.0034δ; 0.79; 399; C₂ ≤ 127.5624 (from which 1.177·10⁻⁶ follows); κ₀ = 0.3974961 | `check_constants_output.txt` |
| 0.3468, 0.3557, 0.3630, 0.3646 (after Lemma 8.7); 0.3648185773 (§10) | `r5_affine_scan_output.txt` |
| 1.000855 and 1.009958 at m = −0.25 (Remark 8.15) | `explore_HL2_output.txt` |
| 1.121589, 1.034878, 1.017861, 1.003634; (min − 1)/δ = 0.243, 0.349, 0.357, 0.363 (§9) | `gauss1d_ratio_output.txt` |
| 0.00285 = c_A/8 | proof in the write-up |

## 6. Build and formalities

- **Build.** A fresh /tmp directory, four pdflatex passes (TeX Live 2023). Result: 0 errors, 0 warnings, 0 overfull
  boxes, 0 undefined references, no "??" in the extracted text, 21 pages. There are 8 underfull hboxes, all in the
  `sloppypar` file list of §10; they are harmless.
- **Formalities.**
  - `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}` are present,
    and the PDF metadata agrees.
  - The prescribed acknowledgment sentence occurs exactly once.
  - No other company name, e-mail, affiliation or URL appears.

## 7. Required fixes

Checked by `code_audit2_v2/check_fixes.py`. Each Old occurs exactly once in `main.tex` and each New does not occur.
Two patched copies, one with R1 and R2 and one with R1, R2 and all optional suggestions, each built in a fresh /tmp
directory with four passes: 0 errors, 0 warnings, 0 overfull boxes, 0 undefined references, no "??", 21 pages.

**R1 (Proposition 8.11, proof: complete definition of δ₁).**

Old:
```latex
The conditions ``for small $\delta$'' depend only on $c_1$, $C_4$ and $\eps_2$, which gives $\delta_1$.
```
New:
```latex
So the proposition holds with $\delta_1=\min\{0.1,\delta_B,c_1/(2C_4^2),\delta_2\}$, where $\delta_2>0$ depends only on $c_1$, $C_4$ and $\eps_2$ and is such that the two conditions ``for small $\delta$'' hold for $\delta\le\delta_2$.
```

**R2 (Marks paragraph: which version of each Section 8 statement is given).**

Old:
```latex
Remark~\ref{rem:boolean}(c), the lemmas of Section~\ref{sec:gauss} named above), the version given here is a blind reconstruction's.
```
New:
```latex
Remark~\ref{rem:boolean}(c), Theorem~\ref{thm:ehrhard}, Lemmas~\ref{lem:G-pointwise}--\ref{lem:G-spikes} and~\ref{lem:G-blowup}, Proposition~\ref{prop:G-global}), the version given here is a blind reconstruction's; Lemmas~\ref{lem:G-affine} and~\ref{lem:G-linear} and Proposition~\ref{prop:G-meanzero} are the write-up's, and the blind reconstructions proved versions of them with other constants.
```

## 8. Optional suggestions

Each Old below occurs exactly once, and the paper builds cleanly with all of them applied.

**O1.** The Organization paragraph does not mention Problem 9.1.

Old:
```latex
Section~\ref{sec:open} discusses Problem~\ref{prob:main} and the numerical evidence,
```
New:
```latex
Section~\ref{sec:open} discusses Problem~\ref{prob:main}, the numerical evidence and Problem~\ref{prob:threshold},
```

**O2.** In §1.5, the bound for the linear term (Lemma 8.9) is as quantitative an input as Lemma 8.7.

Old:
```latex
The two inputs that are not soft are a bound for the affine functions $a+x$ (Lemma~\ref{lem:G-affine}) and a Gaussian Hardy inequality,
```
New:
```latex
The inputs that are not soft are bounds for the affine functions $a+x$ and for the linear term (Lemmas~\ref{lem:G-affine} and~\ref{lem:G-linear}) and a Gaussian Hardy inequality,
```

**O3.** p_* is defined only numerically, in §9, so the problem could recall what it is.

Old:
```latex
Is $p_G=p_*$?
```
New:
```latex
Is $p_G=p_*$, the crossover near $1.1156$ seen in the numerics?
```

**O4.** In the proof of Lemma 8.3, σ is reused as a local variable, but it is the constant of Proposition D.

Old:
```latex
For $s=-\sigma\le-1$ and $u=1/\sigma$, $\mathcal Q(s)=\sigma^p[(1-u)^p-u^p+pu^{p-1}]$,
```
New:
```latex
For $s=-r\le-1$ and $u=1/r$, $\mathcal Q(s)=r^p[(1-u)^p-u^p+pu^{p-1}]$,
```

**O5.** Add the issue numbers to the new entries, for consistency with the older ones:

| Entry | Old | New |
|---|---|---|
| Bob97 | `Ann. Probab. \textbf{25} (1997), 206--214.` | `Ann. Probab. \textbf{25} (1997), no.~1, 206--214.` |
| Bor75 | `Invent. Math. \textbf{30} (1975), 207--216.` | `Invent. Math. \textbf{30} (1975), no.~2, 207--216.` |
| CK01 | `Calc. Var. Partial Differential Equations \textbf{13} (2001), 1--18.` | `Calc. Var. Partial Differential Equations \textbf{13} (2001), no.~1, 1--18.` |
| Ehr84 | `Ann. Sci. \'Ecole Norm. Sup. (4) \textbf{17} (1984), 317--332.` | `Ann. Sci. \'Ecole Norm. Sup. (4) \textbf{17} (1984), no.~2, 317--332.` |
| ST74 | `J. Soviet Math. \textbf{9} (1978), 9--18.` | `J. Soviet Math. \textbf{9} (1978), no.~1, 9--18.` |

## Confirmation of revision 1

**Result: PASS.** Revision 1 (commit `4ee0a89f`) is confirmed.

- **Files checked.** `main.tex` md5 `84c5f4da5ee824143f629105b27450b4`, identical to commit `4ee0a89f`. Working-tree
  `main.pdf` md5 `f57def337adc8da869577bb51309edc4`, 21 pages, author metadata "Curated by Paata Ivanisvili".
  I compared against the audited source `6f9cd44f`.
- **(a) My fixes are in place.**
  - R1 is applied verbatim: its New string occurs once and its Old string no longer occurs.
  - R2 is in place in substance. The ambiguous phrase "the lemmas of Section 8 named above" is gone. The Marks
    sentence now says that Theorem 8.1 and the proof of Theorem G follow a blind reconstruction, and that Lemmas
    8.3–8.6, 8.10 and Proposition 8.13 are steps of the second blind reconstruction's proof. It also says that Lemma
    8.7, Proposition 8.8 and Lemma 8.9 are the write-up's versions, checked by the hostile audit (Lemma 8.7 as
    corrected), and that the blind reconstructions proved versions of them with other constants. All of this
    matches the credits paragraph and the sources.
- **(b) The merged wording and the other auditor's R1 are correct.** I checked the disclosure against
  `blind_reconstruction_B2.md`, Lemma 4.1.
  - Its affine approximations are those of Lemma 8.9: a + z for |a| ≤ 2, and F(a) + F′(a)z for |a| > 2.
  - The false step is log(3|z|) + log(2|z|) ≤ 2 log(3 + |z|), which is equivalent to 6z² ≤ (3 + |z|)². It fails
    exactly for |z| > 3/(√6 − 1) = 2.0697.
  - The preceding bound δ(8 + |z| log(3|z|) + |z| log(2|z|)) is valid. It is at most δΛ₂(z) because of the term
    z²/2: the inequality reduces to log(6z²/(3 + |z|)²) ≤ |z|/2, which holds for all z.
  - max(Λ₁, Λ₂) ≤ 8.2(1 + z²) ≤ 13(1 + z²), so B2's final pointwise bound gives the first inequality of Lemma 8.9.
  - Numerical check on a grid (δ from 10⁻⁴ to 0.5, |a| ≤ 60, |z| ≤ 1000): |F(a+z) − ℓ_a(z)| ≤ 0.35 δ max(Λ₁, Λ₂).
    This agrees with the other auditor's `locate_B2_max_output.txt`, whose maximum ratio of 0.949 uses the
    case-specific bound Λ₁ at a = −2, z = −12.
  - So the disclosure is accurate, and the claims "that reconstruction also covers Lemma 8.9" and "its proof of
    Theorem G is not affected" are correct. The two-pass claim stands.
- **(c) Nothing else changed.** `main.tex` differs from `6f9cd44f` in exactly three lines: 222 (one sentence
  inserted in the credits, nothing deleted), 224 (the Marks sentence) and 743 (R1). Both versions have 904 lines.
  `code/` is unchanged. The other changes in this directory are only the audit reports, the audit scripts and the
  new STATUS section, whose description of the three replacements is accurate.
- **(d) Build.** Four pdflatex passes in the fresh directory `/tmp/a2v2-rev1-bJh5` give 21 pages, 0 errors,
  0 warnings, 0 overfull boxes, 0 undefined references, no rerun request and no "??". The 8 underfull hboxes in the
  §10 file list are the same as before. The extracted text is identical to that of the working-tree `main.pdf`,
  and both revised passages render correctly.
