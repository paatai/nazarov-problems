# Paper audit 2: `paper/bergman-angular-mass/`, version 1

Auditor 2, independent: no other auditor's report was read. Audited object: source commit b5344ff4, `main.tex` md5 02c691f885a5d55a5686025119477126 and `main.pdf` md5 38d55cea17ec615648d58c1496de1b90 (both checksums verified), 11 pages. I read the paper first as a referee, deriving the key estimates before reading each proof, and only then compared it with `targets/bergman-angular-mass/AUDIT.md`, `constructor_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md` and `STATUS.md`. My scratch code and outputs are in `code_audit2/`.

## Verdict: PASS WITH FIXES

The mathematics is correct. I re-derived the following by hand before reading their proofs: Theorem 1(a), Theorem 2 and its sharpness (Remark 3.1), Propositions 3, 4, 5 and 7.1 (half-plane), and the Ortel–Smith comparison. I checked Theorem 1(b) in two independent ways: an Arb (ball-arithmetic) re-implementation of its certificate, written from scratch, and a floating-point quadrature of the true column norm. Every constant, threshold and table entry is right and correctly rounded. Every numerical claim is labelled as numerical. All 19 short scripts in `code/` reproduce their stored outputs byte for byte. The build is clean, and the author line, PDF metadata and acknowledgment are exactly as required.

There are four required fixes. The first is a missing novelty caveat about Huang 1993, whose proof the authors have not seen. The other three are statements that are false or overstated by a small margin: the abstract's summary of the numerics, the open range stated in §7, and a crossover angle in the caption of Table 1. With all four applied together, a scratch copy (`/tmp/audit2_fixbuild`) builds cleanly and stays at 11 pages, with only the two pre-existing underfull boxes.

## Required fixes

Each old string below occurs exactly once in `main.tex` (checked by counting).

**R1. §1.4 (Credits, novelty and verification), line 159: novelty relative to Huang.**

Theorem 2's threshold \(\arccos\frac1{2C-1}\) is exactly Huang's \(\frac\pi2-\arcsin\frac1{2C-1}\). Hu94 announces that threshold, and its proof is in Hu93, which the authors state they have not seen. Huang's proof may therefore already contain the sharpened Ortel–Smith argument, so the claim that the sharp form is the paper's contribution needs a caveat.

Old:
```latex
Our contribution is the sharp (linear-programming) form, whose threshold is Huang's, together with explicit constants.
```
New:
```latex
Our contribution is the sharp (linear-programming) form, whose threshold is Huang's (his proof \cite{Hu93}, which we have not seen, may contain the same argument), together with explicit constants.
```

**R2. Abstract, line 48: the abstract contradicts §8.**

§8 says that at \(30^\circ\) "a decay like \((\log n)^{-q}\) fits about as well as a positive limit". In the stored `extrap.txt`, the decay to 0 has rms residual 6.4e-4 against 3.9e-4 for the positive-limit fit. The fit \(d+a/\log n\) even gives \(d=0.003\). "Show no sign that δ(ε) vanishes" therefore overstates what the numerics show.

Old:
```latex
Numerical experiments, which are evidence only, show no sign that $\delta(\eps)$ vanishes.
```
New:
```latex
Numerical experiments, which are evidence only, do not decide whether $\delta(\eps)$ vanishes.
```

**R3. §7, line 340: the open range is overstated.**

Theorem 2 with \(C=g(\alpha_*)\), which Theorem 1(a) allows, proves \(\delta(\eps)>0\) for every \(\eps>83.6968975\ldots^\circ\). So the Question is settled, not open, on \((83.6969^\circ,83.70^\circ]\).

Old:
```latex
The Question remains open for $\eps\le83.70^\circ$.
```
New:
```latex
The Question remains open for $\eps\le83.6968975\ldots^\circ$, the threshold of Theorem~\ref{thm2} with $C=g(\alpha_*)$.
```

**R4. Table 1 caption, line 125: wrong crossover angle.**

With \(C=5.0543\), the two terms in Theorem 2(ii) cross at \(\pi-\eps_C=96.3030001^\circ\). On \([96.30^\circ,96.3030^\circ)\) the \(C\)-dependent term \(1/(2C)\) is the larger one, so the caption's claim is false there. The replacement "96.31°" is true and the same length. The exact form "\(\pi-\eps_C=96.3030\ldots^\circ\)" adds a caption line, which pushes the bibliography onto a 12th page.

Old:
```latex
For $\eps\ge96.30^\circ$ the term $|c|/(1+|c|)$ in Theorem~\ref{thm2}\textup{(ii)} dominates
```
New:
```latex
For $\eps\ge96.31^\circ$ the term $|c|/(1+|c|)$ in Theorem~\ref{thm2}\textup{(ii)} dominates
```

## What was checked, by focus item

**1. The bounds \(C_{00}\le5.0543\) and \(C_0<5.0543\).**

- **Theorem 1(a), derived by hand.** Let \(f(0)=0\). The weighted reproducing formula, together with the conjugate formula \(\int\overline{f}\,K_\alpha\,dA_\alpha=\overline{f(0)}=0\), gives \(f=\int 2\,\mathrm{Re}f(w)K_\alpha(\cdot,w)\,dA_\alpha(w)\). The column norm is \((\alpha+1)G_\alpha(|w|^2)\) by Euler's transformation. It increases to \((\alpha+1)G_\alpha(1)\), which Gauss's theorem evaluates, so \(C_{00}\le g(\alpha)\).
- **Theorem 1(a) constants, in Arb at 256 bits** (`a2_constants.txt`):
  - \(g(1)=16/\pi\).
  - \(g(1.14)=5.05422741311206\pm2\cdot10^{-15}<5.0543\).
  - The zero of \((\log g)'\) is enclosed at \(\alpha_*=1.14078006059074\), with its sign certified on \([0.45,\alpha_*)\) and \((\alpha_*,2.45]\).
  - \(g(\alpha_*)=5.05422633173228<5.0542264\), and \(\inf g\in[5.0542262499,5.0542263318]\).
  - The formula for \(g(\alpha+2)/g(\alpha)\) and the a priori bound for \(\alpha<0.45\) also check out.
- **Theorem 1(b), own certificate** (`a2_c0_certificate.py`, Arb at 128 bits, written independently of `code/`):
  - For \(\alpha=1.14\), \(\beta=3.1\), \(x_2=0.95\): the Cauchy–Schwarz bound \(B_{\alpha,\beta}\) stays below \(2G_\alpha(1)=2.3617885\) on \([0,0.95]\). An adaptive cover of 133 balls certifies this; a uniform cover of 4000 balls has largest upper end 2.3351876.
  - The tail condition holds: \((1-x_2)^{\alpha-1}=0.6574395\le2G'(x_2)=0.7959047\). Hence \(C_0\le g(1.14)<5.0543\).
  - The same holds for \(\alpha=1\), \(\beta=2.9\) (giving \(C_0\le16/\pi\)) and for \(\alpha_*\).
  - The certificate is robust: \(\beta=3.0\), \(\beta=3.2\) and \(x_2=0.97\) also work, while \(x_2=0.90\) fails the tail condition.
  - The tail lemma is genuinely needed, because \(B(1^-)=2.3635327>2G(1)\). I re-derived it.
- **Theorem 1(b), quadrature check.** A nested quadrature of the true column norm \(\Phi\), centred at the origin (`a2_phi_quadrature.txt`), gives \(\Phi(0.5,0.9,0.95,0.99)=2.0580893, 2.2905738, 2.3177155, 2.3489071\). These match the paper's 2.05809, 2.29057, 2.31772, 2.34891, and each is at most \(B\) and below \(2G(1)\). The four \({}_2F_1\) forms of the Cauchy–Schwarz integrals agree with quadrature to 9 digits.

**2. The definition of \(\delta(\eps)\) and the 83.70° threshold.**

- \(\Sigma_\eps=\{|\arg w|<\eps\}\) has half-angle \(\eps\), as in MS99, Theorem 1.1. MS99 states the strict form "\(>\delta\|f\|\)" and the paper uses an infimum; the two are equivalent for the question.
- I derived bound (i) from (L1) and (L2). Its threshold is \(\eps_C=\arccos\frac1{2C-1}\): \(83.69699993^\circ\) for \(C=5.0543\) and \(83.6968975651^\circ\) for \(C=g(\alpha_*)\).
- The four-atom measure of Remark 3.1 is admissible and attains (i). In ball arithmetic its balance is 0 and \(\int|\cos|\,d\nu=1/C\) at 84°, 85° and 88°, so (i) is the exact optimum for these inputs.
- "\(\delta>0\) for \(\eps>83.70^\circ\)" is correct and slightly weaker than what is proved. The converse statement in §7 is R3.

**3. The Ortel–Smith comparison.**

- The second alternative of OS88 Lemma 1 (p. 501) gives (OS), with threshold \(\frac\pi2-\arctan\frac1{2C}\). This is \(85.9143832^\circ\) for \(C=7\) and \(84.3503586^\circ\) for \(C=5.0543\), so the sharp form gains \(0.6534^\circ\).
- Huang's threshold combined with the MS99 duality and \(C_0<7\) gives \(\arccos\frac1{13}=85.5882742^\circ\).
- The paper correctly says that both numbers are its own derivations, and that OS88 quotes \(C_0<7\) from Axler. The attribution is fair.
- The sign identity (\(t-1+1/C\)) checks out for \(0<\eps<\pi/2\); see S7.

**4. Table 1 and Theorem 2.**

- Every entry was recomputed in Arb, and each is at most the exact value and correctly rounded down. The exact values are 0.0052907901, 0.02233882, 0.03877468, 0.06991876, 0.09892567, 0.14795590, 1/3, 0.46410162 and 0.49996192.
- The (OS) row is 0.01143700, 0.02899886, 0.06400490 and 0.09892567. (OS) at 84° is −0.0061786, negative as the caption says.
- With \(C=g(\alpha_*)\) the entries increase by at most \(1.78\cdot10^{-6}<2\cdot10^{-6}\).
- \(\delta(\pi/2)\ge1/(2g(\alpha_*))=0.09892711>0.098927\).
- The caption's crossover angle is R4.

**5. The numerical witness \(C_{00}\ge2.1457\).**

- It is labelled numerical (§8, "evidence only") and no proof uses it.
- My own evaluator (`a2_witnesses.py`: refined crossings of \(\mathrm{Re}\,p=0\) on circles, Gauss–Legendre in \(r\)) gives 2.1457728 and 2.1457727 for the stored degree-16 polynomial on two grids. This matches the paper's 2.145773 and 2.145772.
- Other stored witnesses re-evaluated, each within its claim:

  | Witness | Re-evaluated ratio | Claim |
  |---|---|---|
  | 30°, n=96 | 0.034271 | ≤ 0.0343 |
  | 45°, n=128 | 0.077310 | ≤ 0.0774 |
  | 60°, n=32 (converged, `a2_witness_convergence.txt`) | 0.1689889 | ≤ 0.1690 |
  | 90°, n=24 (converged) | 0.3842859 | ≤ 0.3843 |
  | real coefficients, 45°, n=32 | 0.091859 | ≤ 0.0921 |
  | half-plane, degree 21 | 0.178882 | ≤ 0.1789 |

- All 30 entries of Table 3 reproduce from the stored JSON logs as running minima rounded up (`a2_table3.txt`). The disk value 0.0989 at 45° and degree 21, quoted next to the half-plane result, also checks out (0.098893).

**6. The LP thresholds and the counterexample searches are labelled numerical.**

- The labels are in place: "The linear program (numerical)", the captions of Tables 2 and 3, and "evidence only" throughout §8, including the families and locally uniform checks.
- My own symmetric LP (`a2_lp.txt`, with atoms and directions every 0.05°) reproduces every entry of Table 2.
- Both threshold statements can in fact be made rigorous; see S5. Using two atom pairs at rational degrees, exact balance repair and a ball-arithmetic minimum over \(\beta\), I get \(M(70.7^\circ)\ge0.46890105>1/2.135\) and \(M(83.65^\circ)\ge0.19795235>1/5.0543\).

**7. "Linear-moment arguments cannot reach ε ≤ 30°" is proved, not merely claimed.**

- Proposition 4(a) follows by averaging over \(\beta\).
- For Proposition 4(b), I checked the three-arc measure in ball arithmetic: it has mass 1, it is balanced, and \(\int|\cos(\phi+\beta)|\,d\nu=2/\pi\) for every \(\beta\).
- Together with \(C_{00}\ge\pi/2\) (take \(f=z\)), the inputs (L1) and (L2) give nothing for \(\eps\le30^\circ\). The abstract's sentence matches Proposition 4.

**8. No proved statement depends on Huang or Axler, and the citations are precise.**

- No proved statement uses Hu93 or Ax88.
- \(C_0<7\) enters only the comparison ranges 85.91° and 85.59°, and the hedged remark on how Axler's bound was probably obtained.
- Remark 6.1 is explicitly conditional on (H).
- The citations I could check against the stored notes are precise: MS99 (Thm 1.1, the quote on p. 94, the constant \(C_0\) on p. 95, pp. 95–96, p. 96, Example 4.3), OS88 (§2 Lemma 1, §3), NS04 (§1 and Thm 1.5), NPS05 (Thm 2.2) and Hu94 (Thm 3).
- I could not check Liu15. "[Ax88, Theorem 1.21]" is copied from OS88's citation; see S6.

**9. Scope.**

- The Question is stated as in MS99 and NS04, and the paper calls its results "modest and incremental" without claiming to settle the Question.
- The abstract and introduction match the theorems, apart from R2 and R3. The novelty caveat is R1.

**10. Reruns** (`rerun_summary.txt`).

- 19 scripts were rerun in a scratch copy, and all reproduced their stored outputs byte for byte. These include the seeded `c00_lower.py` and `c00_lower_deg16.py`, and `extrap.py` with its JSON arguments.
- The long multi-start optimizations were not rerun: `sector_min*`, `real_min`, `halfplane_min`, `families`, `locuni_*` and `analyse_opt`. Their stored witnesses were re-evaluated instead (item 5).

**11. Formalities.**

- `\author` and `pdfauthor` are exactly "Curated by Paata Ivanisvili", and `pdfcreator` and `pdfproducer` are empty.
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
- There are no company names. The only proper names are publishers in the bibliography, NIST/DLMF, OpenAlex and open-source software, besides the required acknowledgment.
- The clean build in `/tmp/audit2_build` ran pdflatex three times with exit 0. It gave 11 pages, no warnings and no undefined references, and its text is identical to the stored PDF. The only messages are two underfull hboxes (badness 1082 and 1264, lines 407–408).

**Marked statements.**

- **Theorem 1(b)** is marked as checked by the blind reconstruction only. This audit checked it independently (item 1).
- **Statements marked † (hostile audit only):**
  - Re-derived: the (OS) row, the real-coefficient case of Proposition 3, Proposition 4, Remark 3.1 on the LP, and Proposition 7.1 (half-plane).
  - Checked numerically: the numbers in Remark 2.6 (5.58677…, 5.61132…, and \(5.358\) at \(\alpha=0.786\), attained at \(x=0\)), and the first-order expansion \((\pi/2)(1+t/5)\) in Remark 2.12.
- **Statements marked ‡ (new, awaiting audit):** all checked. They are the sign identity, Table 1, the 83.697° threshold (in §1 and Remark 6.1), the cross-check quadrature, and the degree-16 witness.

## Optional suggestions

**S1. Theorem 2: replace "that is" with "and indeed".**

"for every \(\eps>83.70^\circ\), that is, for every sector of opening larger than \(167.394^\circ\)" equates two statements that are not equivalent. An opening above \(167.394^\circ\) means \(\eps>83.697^\circ\), which is stronger, although also proved.

Old: `Hence $\delta(\eps)>0$ for every $\eps>83.70^\circ$, that is, for every sector of opening larger than $167.394^\circ$.`

New: `Hence $\delta(\eps)>0$ for every $\eps>83.70^\circ$, and indeed for every sector of opening larger than $167.394^\circ$.`

**S2. §8: say that the degree-16 value 2.1354 is superseded.**

The stored witness at the same degree gives 2.145773, so 2.1354 is no longer the best value found. The paper also uses 2.135 (§4 and the caption of Table 2) alongside 2.1457; both are valid lower bounds, but one value would read better. The docstring of `c00_lower_deg16.py` still says "C00 >= 2.135".

**S3. §9: list which optimizations are long.**

"The long optimizations of §8 were not rerun" is imprecise, because `extrap.py` takes 2 s and reruns identically. Naming the long scripts would fix this.

**S4. §8: define "optimizer noise".**

"(residuals 4–7 times the optimizer noise)" uses a term that is not defined. In the stored fits, the rms residual of the power-law decay to 0 is 4.0 times (at 30°) and 7.8 times (at 45°) that of the best fit with a positive limit. Suggested wording: "(rms residuals 4 and 8 times those of the best fit with a positive limit)".

**S5. §4: upgrade the LP statements to computer-assisted proofs.**

"exact rational atoms would make them rigorous" is not quite right. What is needed is exact balance, which a tiny correcting atom at π or ±ε restores, and a rigorous minimum over \(\beta\). The objective is piecewise concave in \(\beta\), so checking the breakpoints suffices; `a2_lp.py` does this with two atom pairs. The 70.7° statement would still depend on the numerical bound \(C_{00}\ge2.135\).

**S6. Citation of Axler.**

Since Ax88 was not accessed, write "[Ax88, Theorem 1.21] (as cited in [OS88])".

**S7. After Theorem 2: restrict the sign identity.**

"their difference has the sign of \(t-1+\frac1C\)" holds for \(0<\eps<\pi/2\). The difference equals \(\cos\eps\cdot\frac{(1+t^2)C}{t^2}(t-1+\frac1C)/(2C)\), which vanishes at \(\eps=\pi/2\).

**S8. Table 3: thin margins.**

At 60° and \(n=32\), the stored optimizer-grid value is 0.168934, but the converged value is 0.168989, only \(1.1\cdot10^{-5}\) below the entry 0.1690; a coarser grid gives 0.169007. At 90° and \(n=24\), the converged value is 0.384286 against 0.3843. The rounding is correct, but the paper could state the quadrature tolerance, or round these evidence-only entries more generously.

**S9. §8: the unstored run.**

"an unstored run reached 0.0958 at 45° with deg h = 7" cannot be checked. Drop it, or store the run.

**S10. Abstract: mention Huang's range.**

The abstract could also mention the 85.59° range from Huang's theorem plus duality, which the introduction gives. This would make it clear that most of the gain comes from the constant.

**S11. Cosmetic.**

There are two underfull hboxes in the file list of §9 (lines 407–408).

## Files in `code_audit2/`

| Script and output | What it checks |
|---|---|
| `a2_constants.py`, `.txt` | Theorem 1(a) constants, the zero \(\alpha_*\), all thresholds, Table 1, \(\delta(\pi/2)\), and the numbers in Remark 2.6, in Arb. |
| `a2_c0_certificate.py`, `.txt` | Independent Arb certificate for Theorem 1(b), with robustness checks and \(B(1^-)\). |
| `a2_phi_quadrature.py`, `.txt` | Independent quadrature of \(\Phi\), and the \({}_2F_1\) forms of the Cauchy–Schwarz integrals. |
| `a2_lp.py`, `.txt` | The LP behind Table 2, rigorous certificates at 70.7° and 83.65°, Remark 3.1, and Proposition 4(b). |
| `a2_witnesses.py`, `.txt`; `a2_witness_convergence.py`, `.txt` | Re-evaluation of the stored JSON witnesses. |
| `a2_table3.py`, `.txt` | Table 3 against the stored logs. |
| `a2_misc.py`, `.txt` | The bound 5.358 at \(\alpha=0.786\), the crossing of the crude bound, and the expansion in Remark 2.12. |
| `rerun_summary.txt` | Reruns of the scripts in `code/`. |

## Confirmation round (revision 1)

Audited object: commit 732a99b2, `main.tex` md5 d374b9de67ecdb06faa28a6a0439b1d4 and `main.pdf` md5 c2e3342360a4ca893b180534670ad5cb (both checksums verified). I compared the revision with version 1 (b5344ff4) word by word. It makes 39 word-level changes in 16 paragraphs (16 lines of `main.tex`). The only code change is in `code/table_thm2.py` and its output.

### Verdict: PASS

All four of my required fixes are applied. The changes merged from audit 1 introduce no mathematical error, and the §7 deviation is correct; in fact it is slightly sharper than the text I proposed. The scratch build is clean and the formalities hold. One optional wording point remains in §9.

### 1. My required fixes

| Fix | Location | Status |
|---|---|---|
| R1, the Huang caveat | §1.4, line 159 | Applied verbatim. |
| R2, "do not decide whether \(\delta(\eps)\) vanishes" | abstract, line 48 | Applied verbatim. |
| R3, the open range | §7, line 340 | Applied in a different form; see item 3. |
| R4, 96.31° | Table 1 caption, line 125 | Applied verbatim. `table_thm2.py` now certifies the crossover \(180^\circ-\eps_C=96.3030000656^\circ\), and my own check agrees (`a2r1_checks.txt`). |

None of the old strings occurs any more, and no remaining statement says the Question is open on \((83.6969^\circ,83.70^\circ]\). The optional suggestions S1, S2 (first part), S4, S5 (wording only), S7 and S9 are applied correctly. S3 was also applied; see the wording point below.

### 2. Changes merged from audit 1

Each change below is correct.

- **Abstract, univalent constant.** The univalent constant is now written \(\delta_{\mathrm u}(\eps)\), and \(\delta(\eps)\) is defined as the best constant over all \(f\in L^1_a\) with \(f(0)=0\). This matches the definition in the paper.
- **Abstract, open range.** "The question remains open for every \(\eps\le83.69^\circ\)" is true. It rounds the open range down, just as "\(\eps>83.70^\circ\)" rounds the proved range up.
- **§1.1.** "where their (1.1) is this inequality" is correct.
- **§1.3, exactness.** \(g(\alpha)\) is the exact norm for the operator of part (a), and a lower bound for the operator of part (b). The lower bound follows for every \(\alpha\) from the crude bound \(\Phi_\alpha\ge2G_\alpha-(1-x)^\alpha\): letting \(x\to1\), the norm \((\alpha+1)\sup\Phi_\alpha\) is at least \(2(\alpha+1)G_\alpha(1)=g(\alpha)\). Remark 2.11 gives equality for the three certified values of \(\alpha\). So "nothing below \(\inf g\)" holds.
- **§3, real coefficients.** "Symmetry gives the linear program … nothing beyond Theorem 2" is correct. The extremal measure of Remark 3.1, with mass \(m_1\) at 0, equal masses at \(\pm\eps\) and \(1/(2C)\) at \(\pi\), is symmetric.
- **Proof of Remark 6.1.** \(n_0=0\) is now defined.
- **§8, "none for \(\eps\le83.6968975\ldots^\circ\)".** This is consistent with §7.
- **§8, "gave, before the rerun described below".** Correct.
- **§8, "level with polynomials of degree about 20–25".** The stored logs give degree 19 at 45° (0.1018) and degree 25 at 30° (0.0452).

**Optional wording point (§9, line 393).** The new sentence says "The optimization scripts of §8 … were not rerun for this paper". But the preceding sentence says `c00_lower.py` was rerun, and §8 describes `c00_lower_deg16.py` as run for this paper; both are optimization scripts whose results §8 reports. The correct information is in the same paragraph, and no claim depends on it, so this is optional. The suggested text below builds cleanly and stays at 11 pages.

Old:
```latex
The optimization scripts of \S\ref{sec:numerics} and \texttt{locuni\_check.py}, \texttt{extrap.py} and \texttt{analyse\_opt.py} were not rerun for this paper; their stored logs are included.
```
New:
```latex
The other scripts in the last item of the list below were not rerun for this paper; their stored logs are included.
```

### 3. The §7 deviation (\(C=\inf_\alpha g\) instead of \(g(\alpha_*)\))

The deviation is correct, and better than my text.

- **Why it is the exact open range.** Theorem 1(a) gives \(C_{00}\le g(\alpha)\) for every \(\alpha\), hence \(C_{00}\le\inf g\). Theorem 2 then applies with \(C=\inf g\). So the Question is open exactly for \(\eps\le\eps_{\inf g}\). My R3 text used \(g(\alpha_*)\) and overstated the open range by \(\eps_{g(\alpha_*)}-\eps_{\inf g}\).
- **Rerun of `table_thm2.py`.** The script and its output match the md5s in `STATUS.md`, and the rerun output is byte-identical (0.18 s). Its new certificate has three parts:
  - the sign of \((\log g)'\) is certified on \([0.45,1.1407800605907]\) (negative, 1445 pieces) and on \([1.1407800605908,2.45]\) (positive, 1495 pieces);
  - this gives \(\inf g\ge5.0542263317320342792\), hence \(\eps_{\inf g}\in[83.6968975650665^\circ,83.6968975650668^\circ]\);
  - the reduction from \((0,\infty)\) to \([0.45,2.45]\) is the one I verified in round 1 (`a2_constants.txt`).
- **Independent check** (`a2r1_checks.py`, a separate root enclosure). I get \(\inf g=5.05422633173227963\ldots\) and \(\eps_{\inf g}=83.6968975650668022\ldots^\circ\), inside the writer's enclosure. The difference \(\eps_{g(\alpha_*)}-\eps_{\inf g}\) is below \(4.2\cdot10^{-19}\) degrees, consistent with the writer's "under \(10^{-18}\)". So "agrees … in all digits shown" (83.6968975…) is right.

### 4. Build and formalities

- **Build.** I built a scratch copy in `/tmp/audit2_r1/build`, running pdflatex three times. Every pass exited 0, and the result has 11 pages. There are no warnings, no undefined references and no overfull boxes. The only messages are the same two cosmetic underfull hboxes (lines 407–408). The rebuilt PDF's text is identical to the stored `main.pdf`.
- **Author.** The `\author` line is `\NoCaseChange{Curated by Paata Ivanisvili}`, and `pdfauthor` is "Curated by Paata Ivanisvili". The PDF's Creator and Producer fields are empty.
- **Acknowledgment.** It is exactly "This work was done with Grok Bot and Cursor agents." (line 413).
- **No company names.** "an AI assistant" and "an AI assistant" occur only in the acknowledgment, and the revision adds no new proper names.

New files: `code_audit2/a2r1_checks.py` and `a2r1_checks.txt`.
