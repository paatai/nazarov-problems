# Paper audit 2, version 4: uncentered-maximal-dimension (N029)

Audited: `main.tex` (md5 `0282c9e2fd1a67803bc5fb89f45503fd`, 1070 lines, as committed in `e1dc2e5b`) and the working-tree
`main.pdf` (md5 `ac87ba2f910dd145b1fbc2a43b6c9687`, 32 pages). Both md5 sums match STATUS.md. Version 4 was compared with version 3
(`main.tex` at the parent of `e1dc2e5b`). The committed `main.pdf` is still version 3 (md5 `8a4b7e91…`, 26 pages), as the commit
message says: the PDF is held back until both audits pass. Sources read: `targets/uncentered-maximal-dimension/`
`AUDIT.md` (fourth pass), `constructor_D.md`, `audit_hostile_D.md`, `blind_statements_D.md`, `blind_reconstruction_D.md`, and
`targets/ROLES.md`. Audit scripts: `code_audit2_v4/` (three files, each below 6 KB).

## Verdict: PASS WITH FIXES

Section 7 is mathematically correct: I re-derived every proof and found no gap. The 14 required fixes are all local:

- two sentences claim more than the paper proves or credits (R1, R3);
- one cross-reference is imprecise (R2);
- two proofs need a quantifier or "a.e." precision (R6, R7);
- one formula is typographically ambiguous (R8);
- three descriptions of numerical evidence do not match the stored outputs exactly (R4, R5, R14);
- five bibliography entries need corrections (R9 to R13).

`code_audit2_v4/apply_fixes_v4.py` checks that every Old string occurs exactly once in `main.tex`. It then applies all 14 fixes to a
copy in a fresh `/tmp` directory and runs pdflatex four times. The fixed copy builds with exit code 0 on every pass, and its log has
0 errors, 0 warnings, 0 overfull or underfull boxes and 0 undefined references. Its text has no "??" and is 32 pages long.

## 1. Consistency after the change

Checked, with no problem found:

- **Title, PDF metadata and abstract** agree with Theorem E and Corollary 7.7: the constants `64` and `66`, every `p>1`, and the
  `1<p<2` bound `kappa_n p/(p-1)`.
- **Theorem letters.** The new theorem (label `thmAll`) is Theorem E, and the old E to G are now F to H (labels `thmNat`, `thmBall`,
  `thmLam`). Every letter in the text comes from `\ref`, and there are no hard-coded letters. In the rebuilt PDF, the credits say
  "First pass (Theorems A, B and F–H)", and the third pass says "Theorems A, C and H(b)". Both refer to the same results as in
  version 3.
- **Updated passages, each compared with the version-3 text:** Section 1.2 (Bourgain, [DGM18], [St82, SS83], [Bo14], "Theorem E
  below uses the case p = 2"), the discussion after Theorem D ("every p, by Theorem E below"), Remark 4.1, Remark 6.8, Remark 10.1
  (new sentence marked ‡), the end of Section 10, open problem 2, and the new open problem 5.
- **No superseded version-3 claim survives.** In particular, nothing still says that `p ≥ 2` is open for `lambda = 1`, and nothing
  still says "three verification passes". The section map "Sections 7–11 of version 3 → Sections 8–12" is correct.

Findings:

- **R1 (line 229).** "Theorem E does not extend to λ<1." reads as a negative result. What the paper shows is that the *proof* does
  not extend (Remark 7.8(1)). For fixed λ∈(0,1) and p ≥ 1+λ, a dimension-free bound is open problem 5, which this sentence
  currently contradicts.
- **R2 (Remark 6.8).** Theorem 7.6 alone gives a bound in terms of `A_K` and `kappa_n`. The bound independent of `n` is
  Corollary 7.7, which adds Theorem 7.2.
- **R8 (line 831, new in version 4).** `$\pp^{1/p}-1$` renders as a fraction with exponent `1/p` and no parentheses. Everywhere else
  the paper writes `(\frac p{p-1})^{1/p}`.

## 2. Credits and markers

Checked against `AUDIT.md` (fourth pass) and the four source reports, with no problem found:

- **Fourth-pass paragraph (lines 236–238).** It covers what the fourth write-up proved, and the hostile audit: no fatal or serious
  error, all results rated valid, and findings F1, F4 and F5 applied while F2 and F3 were adopted. It covers the blind
  reconstruction, which was given four statements only and proved all four. It credits the blind reconstruction with the second
  proof and its factors 1 and 2, marked ∗, with the independent check of Bourgain's theorem and with its own numerics. It also
  records the Bourgain citation check against the abstract and [DGM, Theorem 5.1].
- **Boman credit** [Bj88, Al18] appears after Lemma 7.1, in the discussion of Theorem E and in the credits. This is finding F1 of
  the hostile audit.
- **Novelty.** "Theorems D(c) and E are, as far as we can tell, new" agrees with `AUDIT.md`.
- **Markers.** † (hostile audit only) on Lemma 7.5 and Proposition 7.10, which are not in `blind_statements_D.md`, and on "below 140"
  for [DGM]. ∗ (blind reconstruction only) on the factors 1 and 2, the second proof, the remark "ρ=0 a.e. off U_t" and
  `c_K ≥ 1+1/(1+4A_0^2(p-1)^2)`. ‡ (new in the write-up) on the new sentence of Remark 10.1. The unmarked bound for ε* in
  Corollary 7.7 is justified in the credits paragraph.

Finding:

- **R3 (line 238).** "Both inequalities of Proposition 7.4 occur in its proof" is not accurate. The blind reconstruction's Lemma L
  (`blind_reconstruction_D.md`, §2) is the chain `kappa_n∫(f-λ)_+ ≤ ∫_U(f-λ)_+ρ ≤ ∫_U(λ-f)_+ρ ≤ A|U|^{1/s'}(…)^{1/s}`. Neither the
  form `∫_{U\E}ρ` nor the truncation at `Λ` appears in it. Leaving Proposition 7.4 unmarked is still justified, because both
  inequalities follow in one line from Lemma L and from the tail bound of Lemma 7.1, which the blind reconstruction proved (its R1).
  The fix states this.

## 3. Bibliography: the nine new entries

Each entry was checked against Crossref (by DOI and by bibliographic query), OpenAlex, the zbMATH Open API, arXiv abstract pages
and the publisher records reached through Crossref DOIs.

| Entry | Record found | Action |
|---|---|---|
| [Al18] | Published: J. Math. Anal. Appl. 467 (2018), no. 1, 585–600, DOI 10.1016/j.jmaa.2018.07.027; Corrigendum 475 (2019), no. 1, 641, DOI 10.1016/j.jmaa.2019.02.060; arXiv:1812.01876 | R9 (not a preprint) |
| [Bj88] | Complex Analysis Joensuu 1987, LNM 1351 (1988), pp. 52–68, DOI 10.1007/BFb0081242 (the next chapter, BFb0081243, starts on p. 69) | R10 (pages, DOI) |
| [Bo86a] | Amer. J. Math. 108 (1986), no. 6, 1467–1476, DOI 10.2307/2374532: matches; the title on the publisher record and in zbMATH has no hyphen ("high dimensional") | R13 |
| [Bo86b] | Israel J. Math. 54 (1986), no. 3, 257–265 (DOI 10.1007/BF02764955) | correct |
| [Bo14] | Israel J. Math. 203 (2014), no. 1, 275–293 (DOI 10.1007/s11856-014-1059-2) | correct |
| [Ca86] | Bull. Amer. Math. Soc. (N.S.) 14 (1986), no. 2, 269–273 (DOI 10.1090/S0273-0979-1986-15436-4) | correct |
| [DGM18] | Ann. Fac. Sci. Toulouse Math. (6) 27 (2018), no. 1, 1–198, DOI 10.5802/afst.1567, arXiv:1602.02015 | R11 (pages) |
| [SS83] | Ark. Mat. 21 (1983), 259–269, DOI 10.1007/BF02384314; the publisher record gives issue "1–2", and zbMATH gives no issue | R12 (drop "no. 2") |
| [St82] | Bull. Amer. Math. Soc. (N.S.) 7 (1982), no. 2, 359–376 (DOI 10.1090/S0273-0979-1982-15040-6) | correct |

Authors, titles (apart from R13), volumes and years are correct in all nine entries. Theorem 7.2 is correctly attributed to [Bo86a],
and its stated hypotheses are those of Bourgain's abstract. The `GL(n)` remark is correct:
`M_0^{TK}g = (M_0^K(g∘T))∘T^{-1}`, so the two operators have the same norm.

## 4. Section 7 mathematics (referee level)

- **Lemma 7.1.** Correct. The truncation `ρ_N` makes `∫ρ_N^q` finite. `g=ρ_N^{q-1}` lies in `L^{q'}`, because `(q-1)q'=q`, and
  `ρ_N^q ≤ gρ`. `M_0g` is lower semicontinuous, hence Borel. Hölder's inequality on `U` and the cancellation are valid, and the
  tail bound follows from `(ρ-Λ)_+ ≤ ρ(ρ/Λ)^{q-1}`.
- **Proposition 7.4.** Correct. Each `S(c)` contains `z_c ∉ U_t`, so `⟨f⟩_{S(c)} ≤ t`. Both sides of `∫(f-t)_±ρ` are finite, so
  `∞-∞` cannot occur. With `ρ=0` off `Ū` and `|∂U|=0`, the right side is at most `t∫_{U\E}ρ`. The left side is at least
  `κ_nΦ` because `ρ ≥ κ_n` on `U`. The second inequality comes from `ρ ≤ Λ+(ρ-Λ)_+` and Lemma 7.1 with `q=2`. The ∗ remark that
  `|∂U_t|=0` can be dropped is also correct.
- **Lemma 7.5.** Correct: layer cake, `∫_0^T h t^{p-2}Φ = ‖f‖_p^p/p = (p-1)J`, and Markov's inequality.
- **Theorem 7.6, first proof.** Correct. With `ε=κ_n/(4(p-1))`, `Λ=A_K^2/ε` and `η=1/(2(p-1))`, every good level gives
  `D ≥ κ_nΦ/(2t(Λ+ε))`. The arithmetic `4(p-1)(Λ+ε)=16(p-1)^2A_K^2/κ_n+κ_n` is right. In part (b), the choice
  `Λ=(4(p-1)A^{s'}/κ_n)^{s-1}` gives `A^{s'}Λ^{1-s'}=ε` and `4(p-1)Λ=(4(p-1)A)^sκ_n^{1-s}`.
- **Theorem 7.6, second proof (∗).** Correct. `ρ=0` a.e. off `U` follows from the transport identity with `g=1_{U^c}`, because
  `S(c)\U ⊂ c+δ(c)∂K`. The exponents split as `(p-1)/s' + (p-1-s)/s = p-2`. Tonelli's theorem and `(t-a)^s ≤ t^s` give
  `∫t^{p-1-s}I ≤ (‖Mf‖_p^p-‖f‖_p^p)/p`, hence `X^{s-1}(X-1) ≥ τ`. The case analysis gives `X-1 ≥ τ/(τ+2^{s-1})`, and for `s=2`,
  `X ≥ 1+τ/(1+τ)`, since `τ(1+2τ)/(1+τ)^2 ≤ τ`.
- **Corollary 7.7.** Correct: `(1+x)^{1/p} ≥ 1+x/(p(1+x))` and `2+64A_0^2(p-1)^2 ≤ 66A_0^2p^2` because `A_0 ≥ 1`. The
  family bound is right: `x=2^{-s} < κ_n^s`, `y=(4(p-1)A)^s ≥ x`, and `x/(x+y) ≥ x/(2y) = ½(8(p-1)A)^{-s}`. The restriction
  `p ≥ 2` is used only for `y ≥ x`. The paragraph after the corollary is correct: the orders `p^{-2}` and `(p-1)^{-1-δ}`, the upper
  bound `1/(p-1)` for cubes, and monotone convergence of `ε*_cube`.
- **Remark 7.8.** Correct: `z_c` lies in the interior of `S_λ(c)` when `λ<1`.
- **Proposition 7.9.** The formula is correct. I re-derived it: the constraint on `c_1` is `c_1 ≥ y_1/2` when `c_1 ≤ ½` and
  `c_1 ≤ (1+y_1)/2` when `c_1 > ½`, and `∫_0^1(½log(1/(u(1-u))))^2 = ¼(8-π²/3) = 2-π²/12`. The "if and only if" claim is stated
  with `c` existentially bound ("for some c∈U") but used and proved for each fixed `c` (**R6**).
- **Proposition 7.10 (†).** The proof is correct. However, the paragraph after it claims that a two-sided coverage with
  `1 ≤ ψ ≤ β` *a.e.* on `U` satisfies (i)–(v). That needs (iii) only almost everywhere, and the proof uses only
  `∫_E(f-t) ≤ ∫_E(f-t)ψ`, which holds under "a.e." (**R7**). The remaining claims of that paragraph are correct: the average of
  Section 4 satisfies (i), (ii), (iii) and (v), and `∫ψ^2 ≤ (A_K/κ_n)^2|U|`.

## 5. Code

- **STATUS.md table.** All 22 code md5 sums in the version-4 table match `code/`: the 15 new files and the 7 `v4_rerun_*` files.
  The 6 source md5 sums match the files in `targets/`.
- **Provenance.** The 15 new files are byte-identical to `targets/…/code_D`, `code_hostile_D` and `code_blind_D`; the blind
  reconstruction's `.out` files were renamed `.txt`.
- **Sizes.** `code/` has 185 files, the largest is 147,737 bytes, none is 1 MB or more, and there is no `__pycache__`.
- **Reruns.** I reran the seven fourth-pass scripts twice, one after another, on one thread (`*_NUM_THREADS=1`, `nice`,
  `timeout 300`), in fresh `/tmp` directories (`code_audit2_v4/rerun_v4.sh`). All runs exited with code 0 and wrote nothing to
  stderr. No run came close to 5 minutes, so nothing was skipped. Wall times of the second run: check_scalar_steps 1.6 s,
  check_D2_1d 1.8 s, check_r4_slab 14.1 s, check_chain_1d 1.1 s, lemma_D3_markov 9.4 s, chain_2d 31.6 s, cube_coverage 48.2 s.
  - The first four outputs are byte-identical to the stored ones in both runs.
  - `cube_coverage` is byte-identical in the first run. In the second run it differs only in its printed per-row timings.
  - `lemma_D3_markov` gives md5 `d1e13855…`, the same as the writer's `v4_rerun` file. It differs from the stored output only by
    the appended `time` lines.
  - `chain_2d` differs only in its elapsed-time stamps, the "total time" line and the appended `time` lines.

  After masking timings (`code_audit2_v4/check_status_md5.py`), all seven outputs are identical to the stored ones in both runs.
  This confirms the claim in Section 12.
- **Traceability of Section 7.6.** Every number is in a stored output:

  | Paper says | Stored output | Status |
  |---|---|---|
  | κ_n at the centre to 10 digits | computed for n ∈ {1,2,3,5,10,20,40} only | **R4** ("n ≤ 40" overstates) |
  | ∫ρ²/\|U\| between 1.159 and 1.184 | 1.1595 to 1.1833 | matches |
  | tails between 0.015 and 0.020 | 0.01567 to 0.01949 | matches |
  | 478 levels, smallest ratio 2.46 | check_D2_1d | matches |
  | smallest ∫_G/J = 0.79 | 0.7906 | matches |
  | 112×112 grid, 5 functions, 26 levels, coverage ≥ 0.6178 > κ_2 = 0.6137, ∫ρ²/\|U\| ≤ 1.257 | chain_2d | matches |
  | ratio in the first inequality of Prop. 7.4 "at least 4.35" | minimum 4.346 | **R14** (a lower bound rounded up) |
  | ‖M_1f‖_p^p/‖f‖_p^p between 1.42 and 6.16 | 1.4218 to 6.1579 | matches |
  | check_r4_slab: 6·10⁻⁴ and 6·10⁻⁵ in the region, 0.02 to 0.045 outside | n=2: ≤ 5.7·10⁻⁴; n=3 ≤ 5.2·10⁻⁵ only on the adaptive grid, while the same script's uniform n=3 grid is off by up to 2.55·10⁻² inside the region | **R5** |

- **chain_2d transport violation.** The paper's description is accurate. Of the 26 levels, two have positive excesses: +0.0015
  (s.e. 0.0004; trial 1, t/max 0.95, |U| = 44 cells) and +0.0012 (s.e. 0.0007; trial 4, t/max 0.85, |U| = 30 cells). The largest
  excess is 4.07 standard errors, so these are not Monte Carlo noise. Attributing them to the grid model (squares aligned to the
  grid) is the hostile audit's judgement, and the paper reports it as such. Four smaller top levels (|U| = 15, 6, 26 and 12 cells)
  were skipped by design. Optional: mention the 4 s.e. (O1).

## 6. Build and formalities

- **Build of the unmodified `main.tex`.** Four pdflatex passes in a fresh `/tmp` directory all exit with code 0. The log has 0
  warnings, 0 overfull or underfull boxes and no undefined references, and the PDF is 32 pages. The pdftotext output of the rebuilt
  PDF is identical to that of the committed `main.pdf`, and it contains no "??".
- **Front matter.** `\author` reads exactly "Curated by Paata Ivanisvili". The PDF Author and Title metadata match the paper.
- **Names.** The acknowledgment sentence occurs exactly once, in `main.tex` and in the PDF. There are no other company or product
  names, e-mail addresses or URLs in `main.tex` or in the 22 new code files.

## 7. Required fixes

Every Old string occurs exactly once in `main.tex`, checked by `code_audit2_v4/apply_fixes_v4.py`. A copy with all 14 fixes applied
builds cleanly, as described in the verdict.

**R1** (line 229, consistency with Remark 7.8 and open problem 5)
```tex
Theorem~\ref{thmAll} does not extend to $\lambda<1$.
```
```tex
The proof of Theorem~\ref{thmAll} does not extend to $\lambda<1$ (Remark~\ref{rem:limits}); for fixed $\lambda\in(0,1)$ and $p\ge1+\lambda$ we do not know a bound independent of $n$ (Section~\ref{sec:open}).
```

**R2** (Remark 6.8: the bound independent of n is Corollary 7.7)
```tex
and there Theorem~\ref{thm:everyp} gives a bound independent of $n$.
```
```tex
and there Corollary~\ref{cor:everyp} gives a bound independent of $n$.
```

**R3** (credits, line 238)
```tex
Both inequalities of Proposition~\ref{prop:gain} occur in its proof.
```
```tex
Both inequalities of Proposition~\ref{prop:gain} follow at once from results it proved: the inequality $\kappa_n\Phi(t)\le\int_U(t-f)_+\rho$ in its proof of Theorem~\ref{thm:everyp}, and the bound for $\int_U(\rho-\Lambda)_+$ in Lemma~\ref{lem:L2cov}.
```

**R4** (Section 7.6: cube_coverage computes only these dimensions)
```tex
At the centre it equals $\kappa_n$ to $10$ digits for $n\le40$;
```
```tex
At the centre it equals $\kappa_n$ to $10$ digits for $n\in\{1,2,3,5,10,20,40\}$;
```

**R5** (Section 7.6: check_r4_slab)
```tex
the values agree with the formula to $6\cdot10^{-4}$ and $6\cdot10^{-5}$ in the stated region
```
```tex
the values agree with the formula to $6\cdot10^{-4}$ and, for $n=3$ on a grid adapted to the integrand, to $6\cdot10^{-5}$ in the stated region (the uniform grid of the same script is accurate only to about $3\cdot10^{-2}$ for $n=3$)
```

**R6** (proof of Proposition 7.9: quantifier)
```tex
We claim that $y\in B(c)$ for some $c\in U$ if and only if
```
```tex
We claim that a point $c$ satisfies $c\in U$ and $y\in B(c)$ if and only if
```

**R7** (Proposition 7.10(iii), so that the two-sided coverage with `1 ≤ ψ` a.e. satisfies (i)–(v) as claimed)
```tex
\item[(iii)] $\psi\ge1$ on $E$;
```
```tex
\item[(iii)] $\psi\ge1$ a.e.\ on $E$;
```

**R8** (line 831: missing parentheses)
```tex
to a limit between this number and $\pp^{1/p}-1$.
```
```tex
to a limit between this number and $(\frac p{p-1})^{1/p}-1$.
```

**R9** ([Al18] is published)
```tex
\emph{Variations on the Boman covering lemma}, preprint (2018), arXiv:1812.01876.
```
```tex
\emph{Variations on the Boman covering lemma}, J. Math. Anal. Appl. \textbf{467} (2018), no.~1, 585--600; DOI 10.1016/j.jmaa.2018.07.027; Corrigendum, ibid. \textbf{475} (2019), no.~1, 641; arXiv:1812.01876.
```

**R10** ([Bj88]: pages and DOI)
```tex
in: Complex Analysis (Joensuu, 1987), Lecture Notes in Math. \textbf{1351} (1988).
```
```tex
in: Complex Analysis (Joensuu, 1987), Lecture Notes in Math. \textbf{1351} (1988), 52--68; DOI 10.1007/BFb0081242.
```

**R11** ([DGM18]: pages)
```tex
Ann. Fac. Sci. Toulouse Math. (6) \textbf{27} (2018), no.~1; DOI 10.5802/afst.1567
```
```tex
Ann. Fac. Sci. Toulouse Math. (6) \textbf{27} (2018), no.~1, 1--198; DOI 10.5802/afst.1567
```

**R12** ([SS83]: the issue number is not supported by the publisher record)
```tex
Ark. Mat. \textbf{21} (1983), no.~2, 259--269.
```
```tex
Ark. Mat. \textbf{21} (1983), 259--269; DOI 10.1007/BF02384314.
```

**R13** ([Bo86a]: published title)
```tex
\emph{On high-dimensional maximal functions associated to convex bodies}
```
```tex
\emph{On high dimensional maximal functions associated to convex bodies}
```

**R14** (Section 7.6: the stored minimum is 4.346)
```tex
the ratio in the first inequality of Proposition~\ref{prop:gain} was at least $4.35$.
```
```tex
the ratio in the first inequality of Proposition~\ref{prop:gain} was at least $4.34$.
```

## 8. Optional suggestions

- **O1.** In the chain_2d sentence, after "excesses of about $10^{-3}$", add "(up to $4.1$ standard errors)". That makes clear the
  excesses are not sampling noise.
- **O2.** Section 12: `cube_coverage.py` also prints per-row timings, so a reader's rerun can differ from the stored output there too.
- **O3.** For uniformity with [Bo86a] and [DGM18], add DOIs: [Bo86b] 10.1007/BF02764955, [Bo14] 10.1007/s11856-014-1059-2,
  [Ca86] 10.1090/S0273-0979-1986-15436-4, [St82] 10.1090/S0273-0979-1982-15040-6.
- **O4.** The sentence after Proposition 7.9 mentions the tiling of the slab. The box `U` of the proposition is also tiled when
  `2R` is an integer, which ties the remark to the set actually used.
- **O5.** Open problem 2 states the gain inequality "for all f ≥ 0 and all t", while Proposition 7.10 delivers it for
  `f ∈ C_c^+` and almost every `t`. For the resulting `L^p` bounds the difference is immaterial by Lemma 2.1 (density), and a
  short parenthesis would say so.
- **O6.** Boman's original 1982 report could be cited directly, as it is in [Al18], next to [Bj88, Al18].

## 9. Reproduction

```bash
cd paper/uncentered-maximal-dimension/code_audit2_v4
W=$(mktemp -d); cp ../code/*.py "$W"; bash rerun_v4.sh "$W"   # seven reruns, one thread, diffs against code/
python3 check_status_md5.py "$W"                               # STATUS.md md5s, sizes, masked comparison of reruns
python3 apply_fixes_v4.py                                      # uniqueness of every Old string; fixed copy built 4 times
```

## Confirmation of revision 1

**Verdict: FAIL, because one follow-up fix (C1) is needed. Everything else in revision 1 passes.**

Checked: revision 1 at commit `43a7709c`, with `main.tex` md5 `64708b39340e64ae2c0a954125f362c0` and working-tree `main.pdf` md5
`dbb4bbfd27203ff420d66f277665b438` (32 pages). It was compared with the audited source `e1dc2e5b` using
`code_audit2_v4/confirm_rev1.py`, which only reads the repository and builds in `/tmp`.

**(a) My fixes.** The script applied the 18 replacements listed in STATUS.md to the audited `main.tex`: my R2–R14 verbatim, and the
other audit's R1–R4 and R6. Each Old string occurred exactly once. The result is byte-identical to the new `main.tex`, so R2–R14 are
in place exactly.

The replacement wording for my R1 keeps its substance in two respects:

- it says that the *proof* of Theorem E does not extend (Remark 7.8);
- it points to the open problem (Section 11).

However, it says "for fixed λ<1", and the paper defines `λ∈[0,1]` (line 62), so this includes the centred case λ=0. That case is not
open for balls: Section 1.2 records `ε*_ball(n,p,0)=0` for `p>n/(n-2)`. So for every fixed `p>1`, the ball constant at λ=0 is not
bounded below independently of `n`. Open problem 5 and my R1 both say `λ∈(0,1)`. Fix C1 below restores this.

**(b) The other changes are correct.**

- **Daggers.** The † marks on the explicit bound `ε*_K(n,p,1) ≥ 1/(66A_0^2p^3)` (Theorem E(b) and Corollary 7.7) and on the
  statement for classes ("every p≥2") follow the paper's convention. The hostile audit checked both (`audit_hostile_D.md` §2.4 with
  F4, and §2.5). The blind reconstruction was given only the qualitative ε* statement in its R2, and Theorem 7.6(b) without the class
  statement as its R3 (`blind_statements_D.md`).
- **Credits sentence.** The new sentence is accurate.
- **Rendering.** In the PDF text, (†) appears after both ε* bounds and after "every p ≥ 2".

**(c) Nothing else changed.** The byte-exact reproduction in (a) rules out any other change to `main.tex`. Between `e1dc2e5b` and
`43a7709c`, `code/` is unchanged and STATUS.md gained only the revision-1 section. `main.pdf` is held back, not committed.

**(d) Fresh build.** Four pdflatex passes in a new `/tmp` directory:

- all passes exit with code 0;
- the log has 0 errors, 0 warnings, 0 undefined references and 0 overfull or underfull boxes;
- the PDF has 32 pages and no "??";
- its pdftotext output is identical to that of the working-tree `main.pdf`;
- the author line and the single acknowledgment sentence are unchanged.

**Follow-up fix C1** (sentence after Theorem H). The Old string occurs exactly once. A copy with C1 applied builds with four passes,
all exiting 0, with 0 errors, warnings, undefined references, overfull or underfull boxes, no "??", and 32 pages.
```tex
for fixed $\lambda<1$ and $p\ge1+\lambda$ is open
```
```tex
for fixed $\lambda\in(0,1)$ and $p\ge1+\lambda$ is open
```
With C1 applied, revision 1 passes. To reproduce: `python3 -B code_audit2_v4/confirm_rev1.py`.

## Confirmation of revision 2

**Verdict: PASS.**

Checked: revision 2 at commit `a5faad62`, with `main.tex` md5 `421f239b68ff08be1600b5727804b26c` (the same in the working tree)
and working-tree `main.pdf` md5 `d4542fce2e09b3e8b628a1c97562e606`.

- **The change.** `git diff 43a7709c a5faad62` changes one line of `main.tex` and nothing in `code/`. The word diff is the single
  token `$\lambda<1$` → `$\lambda\in(0,1)$`. Applying C1 to the revision-1 `main.tex` reproduces the new `main.tex` byte for byte;
  the Old string occurred exactly once.
- **Fresh build.** Four pdflatex passes in a new `/tmp` directory all exit with code 0. The log has 0 errors, 0 warnings,
  0 undefined references and 0 overfull or underfull boxes. The PDF has 32 pages and no "??". Its pdftotext output is identical to
  that of the working-tree `main.pdf`, which also has 32 pages, and the corrected sentence appears once. The author line is unchanged.

With revision 2, all of this audit's required fixes (R1 in substance, R2–R14, C1) are in place.
