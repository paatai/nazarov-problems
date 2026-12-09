# Paper audit 2: `paper/central-section-perimeters/`, version 1 (N114, N115)

Audited files: `main.tex` (md5 `99972c417b1427ade4aaac8e8865890e`), `main.pdf` (md5 `e4a21aaf065c30bdd6e6fb81703d3461`, 18 pp., working tree), source commit `10a8a06e`.
This audit is independent. I did not open any other auditor's report on the paper, nor `code_audit1/`. I read the paper first and re-derived the key steps. Only then did I compare with `targets/central-section-perimeters/{AUDIT.md, constructor_A.md, audit_hostile_A.md, blind_reconstruction_A.md}` and `STATUS.md`.
Scratch code and outputs are in `code_audit2/`. I made no git writes and did not edit `main.tex`.

## Verdict: PASS WITH FIXES

The mathematics is correct. Theorems A, B, B′ and C, Corollaries A.1, A.2, B.1(a) and 4.3, and the ‡ items (new in the paper) all check, with every constant re-derived or recomputed independently. **Both 0.2743 and 0.2772 are proved.** The paper's own weight bound, δ² ≤ 0.0429, gives 0.274237 ≤ 0.2743. The blind reconstruction's δ² ≤ 0.045356 gives 0.277169 ≤ 0.2772.

The required fixes are all local and none affects a proof:

- a missing hypothesis in Corollary B.1(b);
- two imprecise or overclaiming sentences in the abstract;
- the stated constant of Theorem A contradicts §1.5;
- one wrong digit;
- two misleading remarks about Theorem C;
- a numerical overstatement in §8.1;
- one outdated bibliography entry.

All 13 old strings below occur exactly once in `main.tex`. With all fixes applied (variant (a) of F3), the scratch copy `/tmp/csp_audit2_fixed/` builds with no warnings, no overfull boxes and no undefined references, at 18 pp. The two underfull boxes are in the code list and are also in the original build. See `code_audit2/a2_fix_check.py` and `a2_fix_check.txt`.

## Required fixes

### F1. Corollary B.1(b) and §1.2: the hypothesis "origin-symmetric" is missing

Corollary B.1(b) is deduced from Theorem B, which assumes an origin-symmetric body. The reduction to the one-variable function \(P(s)=4\int_0^s\dots\) (Lemma 5.1) uses evenness of \(R\). The paper has no global convention that star bodies are symmetric: Theorems B, B′ and C all say "origin-symmetric" explicitly. Without symmetry the statement is not proved; the odd part of \(\rho\) is invisible to the linearised perimeter map. The same omission occurs where §1.2 reports the HNRZ result, which is in Gardner's symmetric setting.

Old (Corollary B.1(b)):
```tex
\item[(b)] A star body of revolution whose radial function is $C^1$ on $\Sp$ minus the two poles, and all of whose central sections have the same perimeter, is a ball.
```
New:
```tex
\item[(b)] An origin-symmetric star body of revolution whose radial function is $C^1$ on $\Sp$ minus the two poles, and all of whose central sections have the same perimeter, is a ball.
```
Old (§1.2, "Bodies of revolution"):
```tex
Comparing with a ball, a $C^1$ star body of revolution with constant section perimeters is a ball.
```
New:
```tex
Comparing with a ball, an origin-symmetric $C^1$ star body of revolution with constant section perimeters is a ball.
```

### F2. Abstract: the \(C^2\) hypothesis must be relative, as in Corollary A.1

"Within 0.09 of a constant in \(C^2\)" reads as an absolute condition \(\|\rho-r\|_{C^2}\le0.09\). That condition is not scale-invariant, and for small \(r\) it does not imply the hypotheses of Theorem A. Corollary A.1 states the correct condition, \(\|\rho/r-1\|_{C^2}\le0.09\).

Old:
```tex
Consequently a body whose radial function is within $0.09$ of a constant in $C^2$ and whose central sections have equal perimeters $c$ is the ball of radius $c/2\pi$
```
New:
```tex
Consequently a body whose radial function $\rho$ satisfies $\|\rho/r-1\|_{C^2}\le0.09$ for some constant $r>0$ and whose central sections have equal perimeters $c$ is the ball of radius $c/2\pi$
```

### F3. The stability constant of Theorem A: the statement, the proof and §1.5 disagree

The abstract and Theorem A state 0.2772. The last display of the proof gives 0.2743. §1.5 says the improved weight bound "gives the constant 0.2743 in Theorem A". I verified both numbers: 0.274237 with δ² = 0.0429 and 0.277169 with δ² = 0.045356, both using \(\mathcal K\le1.103\) (`a2_weight_closing.txt`). Either resolution is acceptable.

**(a) Recommended: state 0.2743.**

Old (abstract):
```tex
$\|\rho_1-\rho_2\|_{L^2}\le0.2772\,\|\per_{\rho_1}-\per_{\rho_2}\|_{H^{1/2}}$
```
New:
```tex
$\|\rho_1-\rho_2\|_{L^2}\le0.2743\,\|\per_{\rho_1}-\per_{\rho_2}\|_{H^{1/2}}$
```
Old (Theorem A):
```tex
\|\rho_1-\rho_2\|_{L^2(\sigb)}\le0.2772\,\|\per_{\rho_1}-\per_{\rho_2}\|_{H^{1/2}(\Sp)} .
```
New:
```tex
\|\rho_1-\rho_2\|_{L^2(\sigb)}\le0.2743\,\|\per_{\rho_1}-\per_{\rho_2}\|_{H^{1/2}(\Sp)} .
```
Old (end of the proof of Theorem A):
```tex
With the blind reconstruction's bound $\delta^2\le0.045356$ the same computation gives $0.27717\ldots\le0.2772$. \qed
```
New:
```tex
With the blind reconstruction's cruder bound $\delta^2\le0.045356$ the same computation gives $0.27717\ldots$. \qed
```
Old (§1.5):
```tex
which gives the constant $0.2743$ in Theorem~\ref{thmA}.
```
New:
```tex
which improves the constant $0.2772$ of the blind reconstruction to the constant $0.2743$ of Theorem~\ref{thmA}.
```

**(b) Alternative: keep 0.2772 in the statement.** Replace only the §1.5 string, with the same old text as in (a):
```tex
which improves the constant $0.2772$ of Theorem~\ref{thmA} to $0.2743$ (see its proof).
```

### F4. Proof of Lemma 3.5: wrong seventh digit

\(B(201)=\coth\frac\pi2+\frac{2+\ln403}{201.5\,\pi}=1.10296734\ldots\) (mpmath, `a2_constants.txt`). The code list in §9 already says 1.1029673. The inequality \(<1.103\) is unaffected.

Old:
```tex
so $B(l)\le B(201)=1.1029674\ldots<1.103$ for $l\ge201$.
```
New:
```tex
so $B(l)\le B(201)=1.1029673\ldots<1.103$ for $l\ge201$.
```

### F5. §1.3: the stated reason for "no conflict with Theorem A" is false near a = 1

The ratio \(2\sqrt{1-a^2}/a\) tends to 0 as \(a\to1\): it equals 0.09 at \(a=0.999\), and I measured 0.98 at \(a=0.9\) (`a2_fold_general_a.txt`). The real reason is that the radial functions are not \(C^1\). By Theorem C(i)–(ii), the slope jumps from 0 to about \(-2/a\) at \(|\theta_3|=a\).

Old:
```tex
The bodies of Theorem~\ref{thmC} have $\|\nabla\rho\|_\infty/\min\rho\approx2\sqrt{1-a^2}/a$, which is not small, so there is no conflict with Theorem~\ref{thmA}.
```
New:
```tex
The radial functions of Theorem~\ref{thmC} are not $C^1$: the slope of the profile jumps from $0$ to about $-2/a$ at $|\theta_3|=a$, so they violate the $C^2$ hypotheses of Theorem~\ref{thmA} and there is no conflict with it.
```

### F6. Remark 6.4: the range of the proof is misstated

The phrase "beyond the range of the proof", attached to η = 0.1, suggests that η = 0.05, 0.01 and 0.002 lie within that range. In fact, for \(a=\frac12\) (\(P=5\), \(c_a=1900\)) the conditions (6.2) are equivalent to \(\eta\le1/(256c_a)=1/486400\approx2.06\cdot10^{-6}\); the other three conditions allow about \(3.3\cdot10^{-5}\) or more. For general \(a\), \(\eta_0(a)\) from (6.2) is \(2.0\cdot10^{-7}\), \(2.1\cdot10^{-6}\), \(7.0\cdot10^{-6}\) and \(1.2\cdot10^{-5}\) at \(a=0.25, 0.5, 0.75, 0.9\).

Old:
```tex
The profiles exist up to the pole even for $\eta=0.1$ ($\sup|R-1|=0.35$), beyond the range of the proof.
```
New:
```tex
The profiles exist up to the pole even for $\eta=0.1$ ($\sup|R-1|=0.35$). All these values of $\eta$ lie far outside the range of the proof: for $a=\frac12$ the conditions \eqref{eq:etaconds} require $\eta\le1/(256c_a)\approx2.1\cdot10^{-6}$.
```

### F7. Abstract, last sentence: the scope of (ML)

By §1.3 and §8.1, the a priori curvature estimate (ML), together with Corollary A.1, settles only the *existence* question in a Hausdorff neighbourhood of the ball. Hausdorff-local *uniqueness* would need the separate inequality (ML-X). "The Hausdorff-local question" overstates the scope.

Old:
```tex
We isolate the a priori curvature estimate that would settle the Hausdorff-local question for convex bodies.
```
New:
```tex
We isolate an a priori curvature estimate for convex near-solutions that, together with (A), would settle the existence question for convex bodies in a Hausdorff neighbourhood of the ball.
```

### F8. Bibliography: GN17 is published

Goncharov and Novikov appeared in J. Geom. Anal. **28** (2018), 3807–3828 (DOI 10.1007/s12220-018-0001-y). The citation key stays `GN17`, so `\cite{GN17}` is unaffected and only the printed label changes.

Old:
```tex
\bibitem[GN17]{GN17} F.~Goncharov and R.~Novikov, \emph{An example of non-uniqueness for Radon transforms with continuous positive rotation invariant weights}, preprint, arXiv:1709.09954.
```
New:
```tex
\bibitem[GN18]{GN17} F.~O.~Goncharov and R.~G.~Novikov, \emph{An example of non-uniqueness for Radon transforms with continuous positive rotation invariant weights}, J. Geom. Anal. \textbf{28} (2018), 3807--3828; arXiv:1709.09954.
```

### F9. §8.1: the numerical evidence for (ML-X) is overstated

In `code/weighted_injectivity.txt`, the minimum of \(s_{\min}(T_K)/s_{\min}(R)\) is **0.6093** (\(k=4\), degree 16, dev = 0.99), which is not "above 0.61". My rerun at both degrees, 8 and 16, reproduces the stored file exactly.

Old:
```tex
functions of degree at most $16$ stays above $0.61$ times that of $R$
```
New:
```tex
functions of degree at most $16$ stays above $0.6$ times that of $R$ (the minimum over the runs is $0.609$, for $k=4$)
```

## Optional suggestions (not required)

- **S1 (Remark 6.3).** "Convexity, i.e. \(zR'\ge-R\)" claims an equivalence, but the condition is only necessary for convexity. Suggested replacement for the unique string `Convexity, i.e. $zR'\ge-R$, excludes $\Phi_-$`: `Convexity, which implies $zR'\ge-R$ almost everywhere, excludes $\Phi_-$`.
- **S2 (Lemma 5.1).** The last expression \(4\int_0^s\dots\) is valid only for \(s>0\): at \(s=0\) it is 0, while \(P(0)=2\pi R(0)\). Append `\quad(s>0)` after the string `=4\int_0^s\sqrt{\frac{R(z)^2}{s^2-z^2}+R'(z)^2}\dd z`.
- **S3 (Theorem C).** Add \(\eta_0<1-a\). As \(a\to1\), \(\eta_0(a)\) from (6.2) tends to \(1/(256\cdot252)\approx1.55\cdot10^{-5}\), so for \(a>1-1.55\cdot10^{-5}\) the fold \((a,a+\eta)\) can pass the pole. The proof survives if intervals are intersected with \([0,1]\), but the statement (i) then needs reading. Unique string: `There is $\eta_0=\eta_0(a)>0$ such that for every $\eta\in(0,\eta_0)$`; replace `>0` by `\in(0,1-a)`.
- **S4 (Lemma 3.5 and Remark 4.2).** Say in one sentence what depends on the exact computation of \(T_l\) for \(l\le200\). I reproduced that computation in exact rationals up to \(l\le400\); the maximum for \(l\le200\) is \(T_{200}=1.0903246\). It is needed only for the numerical constants (\(C_X\le6.5989\) and 0.2743). Without it, \(T_l\le B(l)\le B(0)=2.3636\) for all \(l\) gives the stability constant 0.3319, and uniqueness also follows from \(C_X'=14.5725\) (Remark 4.2: \(4.5393<5.0133\)).
- **S5 (ANRY23 locator).** The bibitem is the published chapter (pp. 445–468), but the text cites "p. 22 of the authors' preprint". Citing `\cite[\S7, Problems~3 and~4]{ANRY23}` avoids mixing the two versions.
- **S6 (DLMF).** Drop `\S14.5(i)` from the bibitem, since the locator 14.5.1 is already in the citation, and add the release number used.
- **S7 (Gro96).** The reproducing property of \((2l+1)P_l(\langle x,y\rangle)\) follows from Funk–Hecke (§3.4, "Some Integral Transformations and the Funk–Hecke Theorem", p. 97). The addition theorem is in §3.3. `\cite[\S\S3.3--3.4]{Gro96}` at the second use would be more precise.
- **S8.** The Remark 6.4 statistics come from the paper's programs. My independent implementation, on a different grid, gives \(\sup|R-1|=0.188\) and 0.0396, \(\min(zR)'=-1.12\) and \(-1.04\), and deviations of \(6.8\cdot10^{-7}\) and \(2.1\cdot10^{-7}\) (80+800 cells). These agree with the paper, and the deviations fall by the factor 4 per mesh halving that the paper states.

## What I checked

**1. Theorem A.**

- I re-derived \(\per_{\rho_1}-\per_{\rho_2}=Rg+I[Vg]\), with \(V=W-1\), \(W=\int_0^1\Phi(\rho_s,\nabla\rho_s(\tau),\nabla^2\rho_s(\tau,\tau))\,ds\) and \(\Phi=\rho/L-(\rho_t/L)_t\). I checked the formula for \(\partial_\psi k_s\) symbolically, and checked it by finite differences on an actual non-revolution \(\rho\); the discrepancy, \(2\cdot10^{-5}\), is the finite-difference error.
- The weight bounds hold: \(|W-1|\le0.1049\) and \(|\partial_\psi W|\le0.2065\le0.2066\). The chain bound gives \(\delta^2\le0.0428836\le0.0429\) (‡ item ✓); the true maximum, found numerically, is 0.041477.
- Lemma X (the half-derivative gain on \(SO(3)\)): the multipliers are \(|\langle f_k,e_0\rangle|^2=w_aw_b=d^l_{k0}(\pi/2)^2\). I checked them against \(J_x\) eigenvectors (error \(1.1\cdot10^{-15}\)) and by brute-force Haar quadrature on \(SO(3)\). On the 165-dimensional space of polynomials of degree ≤ 4 in the entries of \(g\), the eigenvalues are \(4\pi^2T_l\) with multiplicity \(2l+1\), to \(2.4\cdot10^{-14}\).
- \(\coth\frac\pi2\le\mathcal K\le1.103\) ✓.
- Funk inverse: \(s_a=\sqrt{4a^2+2a+1}\,w_a^2\ge2/\pi\). I proved it symbolically and checked it in 40-digit arithmetic for \(a\le10^5\), with \(\min a^2(s_a-2/\pi)=0.0248\). The quadrature confirms the eigenvalues \(4\pi^2s_a\). \(C_F=1/(2\sqrt{2\pi})\) ✓.
- Closing: \(\sqrt{1.103\cdot0.0429}=0.21753<\sqrt{2/\pi}=0.79788\). Remark 4.2 ✓: 4.5393 < 5.0133, 0.984740, 13.9, and the threshold \(\lambda\approx0.367\).

**2. Corollaries.**

- A.1 ✓: the ball \(\frac c{2\pi}B\), using \(c\ge2\pi\min\rho\), and \(|c/(2\pi r)-1|\le0.09\).
- A.2 ✓: open and closed in \(I\).
- 4.3 ✓: Taylor constants \(5M^{2/(2+\alpha)}\varepsilon^{\alpha/(2+\alpha)}\) and \(2M^{1/(2+\alpha)}\varepsilon^{(1+\alpha)/(2+\alpha)}\).

**3. Theorem B.**

- Lemma 5.1, the Abel identity and the key formula \(R(y)=R(0)-\frac y\pi\int_0^yR'^2\Theta\) ✓.
- Case (i) (\(C^1\), including \(C^1\) only away from the poles) ✓.
- Case (ii) (\(zR'\ge-(2-c_0)R\) a.e.) ✓. "Locally Lipschitz" is needed and suffices; the double-cone example is correct.
- Corollary B.1(a) (the height argument) ✓.
- Theorem B′ ✓.
- Remark 5.10, the zone-local part (‡) ✓: on \(C_u\) one has \(|\theta_3|\le s(u)\); Proposition 5.6 and the covering by circles through \(\theta\) with horizontal normal give \(s(u)=|\theta_3|<s_1\).
- The credit to HNRZ is accurate and hedged ("unpublished and we have not seen it"). Gardner's update (Version 3.0, problem 7.6) lists [124] HNRZ as "Preprint" and reports \(C^1\) star bodies of revolution.

**4. Theorem C.**

- Steps 1–3 hold for general \(a\) (‡ existence step ✓): the invariant set, the contraction in the weighted norm, the bounds (ii) and (iv), and non-convexity.
- I wrote an independent Picard solver (`a2_fold_general_a.py`) and ran it for \((a,\eta)=(0.25,0.01)\), \((0.5,0.01)\), \((0.75,0.01)\), \((0.9,0.005)\) and \((0.5,0.05)\).
  - The iteration converges to \(10^{-15}\) in 8–16 steps.
  - \(\max_s|P(s)-2\pi|\), recomputed without the Abel reduction, ranges from \(4.5\cdot10^{-6}\) down to \(4\cdot10^{-10}\) and falls by a factor 4.0 per mesh halving.
  - On 6 random 3D central sections, inscribed polygons give perimeters within \(6\cdot10^{-5}\).
  - \(|R'+2/a|\le0.48\) on the fold, \(R\le1\), and \(\min(zR)'<0\).
  - Scaling the steep slope by 1.5 gives deviations from \(1.6\cdot10^{-2}\) to 2.6. In the case \(a=0.5\), \(\eta=0.05\), the perturbed profile is not even defined in 407 of 440 cells (complex roots, `a2_fold_nan_check.txt`). The main solves raise no invalid operations.

**5. New items.**

- Remark 5.10 ✓ (see 3).
- Lemma 3.5 ✓: the exact computation is done (reproduced in exact rationals up to \(l\le400\)), but it is needed only for the constant (S4). One digit is wrong (F4).
- Lemma 3.7 identities ✓ and sharpness ✓.

**6. Scope.**

- (E) and (U) are stated as open, both near the ball and globally; the missing lemma is stated as missing, and Remark 7.1 (polytopes) is labelled conditional. Its reading of Yaskin's §2 Case 1 matches the source.
- The numerical experiments are labelled as evidence.
- The rating "N114 PARTIAL, N115 PARTIAL" in `AUDIT.md` is consistent with the paper.
- Overclaims: only the abstract wording fixed by F2 and F7, and the §8.1 figure fixed by F9.

**7. Bibliography.** Every entry was checked against a source:

- Yaskin, JMAA 371 (2010) 447–453: the §1 quote is verbatim; "Prob. 7.5, p. 258 (or Prob. 7.6, p. 289 in the 2006 edition)"; "[1, Corollary 7.2.7]"; §2 Case 1 and Lemmas 2.1–2.2.
- RY13 and RYZ: checked.
- Gardner 2006: Problem 7.6 on p. 289, and Corollary 7.2.7 is Funk's section theorem (as also cited in GRYZ, JDG 91 (2012)).
- Gar26: Version 3.0, September 14, 2026, which reports HNRZ and contains "[244, Theorem 2.4]".
- ANRY23: eds. Koldobsky and Volberg, Adv. Anal. Geom. 9, De Gruyter 2023, pp. 445–468, §7 on p. 22 of the preprint.
- Boman, J. Anal. Math. 61 (1993) 395–401, title ✓.
- GN17: published, see F8.
- Rusu, USC thesis 2008: Theorem 7 matches the paper's description.
- Strichartz ✓, Bröcker–tom Dieck (GTM 98, Chapters II–III) ✓, and Groemer (EMA 61, §3.4 Funk–Hecke) ✓, with S7.
- DLMF 14.5.1, \(P^\mu_\nu(0)\) ✓, with S6.

**8. Scripts.** I reran every script in `code/` in a copy under `/tmp/csp_audit2/run/`, except the long `harmonic_search.py`.

- All exit with status 0.
- All outputs are byte-identical to the stored ones, except `fold_3d_check.txt`, whose stored file has one extra header comment, and `h3_fold_independent.txt`, where only the script path in the warnings differs.
- `revolution_branches.py` was rerun for all 7 parameter sets and `fold_3d_check.py` for \(M=4\cdot10^5\) and \(1.6\cdot10^6\).
- `weighted_injectivity.py` was rerun at degrees 8 and 16 for \(k=4,8,12\) and dev = 0.3, 0.6, 0.9, 0.99. The output is identical to the stored file (about 4 minutes); this run is the source of F9.

**9. Formalities.**

- The author line reads exactly "Curated by Paata Ivanisvili" on the title page and in the running heads, and in pdfauthor.
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
- No company names appear outside the acknowledgment, and there are no URLs or emails.
- Clean build in `/tmp/csp_audit2/`: 3 passes, 0 warnings, 0 overfull boxes, 18 pp.

**Comparison with the target files.**

- My derivations agree with `audit_hostile_A.md` (whose fixes m1–m9 are incorporated, as `STATUS.md` says), with `blind_reconstruction_A.md` (\(\mathcal K\), \(C_F\), \(\delta^2=0.045356\), 0.27717) and with `constructor_A.md` (\(C_X'=14.57\), 0.984740).
- The blind's tail bound "\(\mathcal K\le1.102967\)" is not an upper bound, since \(B(201)=1.10296734\). The paper's §1.5 correction to 1.1029674 is right; F4 fixes the related digit in the proof.
- `STATUS.md` lists the choice of 0.2772 against 0.2743 as a statement choice; F3 makes it consistent.

## Scratch files (`code_audit2/`)

| Script | Output | Content |
|---|---|---|
| `a2_constants.py` | `a2_constants.txt` | exact \(T_l\) for \(l\le400\), \(B(l)\), Wallis, Lemma 3.7, \(s_a\ge2/\pi\), Lemma 3.4 via \(J_x\), \(C_X'\) |
| `a2_weight_closing.py` | `a2_weight_closing.txt` | \(\partial_\psi k\) and \(\Phi\) symbolically and by finite differences, the δ² chain, the maximum of the weight, closing constants, Remark 4.2 |
| `a2_lemmaX_quadrature.py` | `a2_lemmaX_quadrature.txt` | Haar quadrature on \(SO(3)\): spectrum of Lemma X and of the Funk transform |
| `a2_fold_general_a.py` | `a2_fold_general_a.txt` | independent construction of Theorem C for 5 values of \((a,\eta)\), \(\eta_0(a)\) |
| `a2_fold_nan_check.py` | `a2_fold_nan_check.txt` | source of the RuntimeWarning (the control run only) |
| `a2_fix_check.py` | `a2_fix_check.txt` | uniqueness of all old strings, application of the fixes, rebuild |

## Confirmation round (revision 1)

Audited: source commit `ef0281a4`, `main.tex` md5 `3df6f5019e1f845581e63ec0bb321f58`, and `main.pdf` md5 `1cc0446c9695ddcbee30814584d711ec` (18 pp., working tree). I read `REVISIONS.md` ("Version 1, revision 1"), but not `AUDIT_paper_1.md` or `code_audit1/`.

### Verdict: PASS

**1. My fixes are resolved.** I applied the 13 replacements of F1–F9 from `code_audit2/a2_fix_check.py`, with F3 in option (a), to the original source at `10a8a06e`. Each new text occurs exactly once in the revision, and no old text remains.

**2. The other changes introduce no error.** After my replacements, the diff from the result to the revision has exactly 13 token-level differences. All of them are the changes listed in `REVISIONS.md`:

- **Abstract.** "the same holds for origin-symmetric star bodies of revolution with \(C^1\) radial functions" is consistent with Corollary B.1(b) (F1).
- **§1.1.** The new text says that Gardner's book asks whether "origin-symmetric bodies in \(\R^3\)" are determined by these perimeters, that Yaskin and the authors quoted below state the problem for convex bodies, and that Gardner also stated it for origin-symmetric star bodies [Gar17, Problem 2]. Each part checks against its source:
  - Yaskin, §1: "Let P and Q be origin-symmetric convex bodies in R³".
  - RY13, Question 1.1: "Let \(K\) and \(L\) be origin-symmetric convex bodies in \(\mathbb R^3\)".
  - ANRY23, Problems 3 and 4: both are stated for origin-symmetric convex bodies.
  - Gardner's slides, dated 4/30/2017: "Problem 2. (R.J.G., 1995; G, Problem 7.6.) If K and L are o-symmetric star bodies in R3 whose sections by every plane through o have equal perimeters, is K = L? Unsolved."
- **Remark 6.4.** In `code/r5_construct.py`, phase 1 is the fold (steep root) and phase 2 is \((a+\eta,1]\) (small root). The control multiplies the phase-2 slope by 1.5, and the stored output is \(2.375\cdot10^{-2}\). So the new text, "the slope on \((a+\eta,1]\)", and "order \(10^{-2}\)" are both correct.
- **Remark 6.5(b).** The body \(K\) of Theorem C has a positive Lipschitz radial function, so it is a star body in Gardner's sense. \(K\) and \(B\) have equal section perimeters \(2\pi\), and \(K\ne B\). So [Gar17, Problem 2] is indeed answered negatively, and the convex formulation of [Yas10, RY13, ANRY23] is not affected.
- **§8.2.** "presumably have analogues …; we have not pursued this" is correctly hedged.
- **New entry [Gar17].** The title and date match the slides, and the entry sits in alphabetical order between [Gar06] and [Gar26].

**3. Nothing else changed in `main.tex`.** The 13 differences above are the whole diff after my replacements. Outside `main.tex`, the commit changes only the audit reports, `REVISIONS.md`, one line of `STATUS.md`, and the `code_audit1/` and `code_audit2/` folders; `code/` is unchanged.

**4. Rebuild.** I rebuilt in `/tmp/csp_conf/build/` from the committed `main.tex` (md5 checked), with 3 pdflatex passes.

- The build has no warnings, no overfull boxes, no undefined references or citations, and 18 pp.
- pdfauthor is "Curated by Paata Ivanisvili", and the acknowledgment is exact. There are no company names.
- The `pdftotext` output is identical to that of the working-tree `main.pdf`.
- There is one new underfull vbox (badness 2884) during page output. It is cosmetic.

**Optional, not required.** The abstract still opens with "Gardner asked whether an origin-symmetric convex body in \(\R^3\) is determined by the perimeters of its central sections". This attribution is the one used by [Yas10] and by [ANRY23, Problem 4] ("(Gardner [Ga, Problem 7.6]). Let K1 and K2 be two origin-symmetric convex bodies …"), so it is not an error. However, given the revised §1.1 and [Gar17], wording such as "Gardner asked whether origin-symmetric bodies in \(\R^3\) are determined …" would match the paper's own account better.
