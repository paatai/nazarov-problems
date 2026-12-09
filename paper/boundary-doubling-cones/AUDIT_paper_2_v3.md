# Paper audit 2, version 3: `paper/boundary-doubling-cones/` (N099)

## Object audited

- Source commit eab4d9cc. `main.tex` md5 fe31f3e69612028c5349f563ff288290 (1430 lines). `main.pdf` md5 14866729d981a63339559e433531c35d (working tree, 35 pp.). Both md5s were checked before the audit began.
- I worked independently. I read none of the other auditors' reports (`AUDIT_paper_1*.md`, `AUDIT_paper_2.md`, `AUDIT_paper_2_v2.md`, `code_audit1*/`).
- I read Section 10 first, on its own, and derived the key steps before reading each proof. Only then did I compare it with the following:
  - `targets/boundary-doubling-lipschitz/AUDIT.md` (third pass and verdict);
  - `constructor_C.md`, `audit_hostile_C.md`, `blind_statements_C.md` and `blind_reconstruction_C.md`;
  - `STATUS.md` ("V3 flagged items").
- My scratch scripts and outputs are in `code_audit2_v3/` (listed at the end).

## Verdict: **PASS WITH FIXES**

The mathematics of Section 10 is correct; I found no gap in any proof. The computer-assisted certificate is rigorous and reproduces exactly. The numerical statements are labelled as such. The abstract, introduction and scope match the theorems, and all the formalities pass.

There are two required fixes, both textual. First, §1.6 misdescribes the history of Lemma 10.11. Second, the bibliography entry [Ke] is never cited.

---

## Required fixes

### F1. §1.6 (Verification), line 239: the history of Lemma 10.11

§1.6 says that the proof of Lemma 10.11 "replaces an incomplete argument of the original write-up". This is not accurate.

- **The original argument is complete.** `constructor_C.md` (md5 f0b7f92601ec40f70af9422ca5b3f128; the file has a single version in git, 3e8252ae) proves Lemma 3.2 by a compactness argument on a torus, at lines 212–216.
  - If the window integrals along \(s_n\) tend to 0, pass to a subsequence with \(e^{i\nu_k s_n}\to e^{i\theta_k}\).
  - Then \(Q(s_n-\cdot)\to\tilde Q\) uniformly on \([0,1]\), so \(\tilde Q\equiv0\), and linear independence of distinct exponentials gives \(q_k=0\).
  - This proof is complete and correct.
- **The adversarial audit and the blind reconstruction both accepted it.**
  - `audit_hostile_C.md` rates the lemma "VALID — Compactness of the torus and linear independence".
  - The blind reconstruction (R2) proves \(c_Q>0\) by the same torus argument.
- **The quoted argument does not exist.** The argument quoted in `STATUS.md` (flagged item 1), "a positive almost periodic function has a positive infimum", appears nowhere in `constructor_C.md`. The phrase "almost periodic" occurs in the targets folder only at `audit_hostile_C.md` l. 90 and `blind_reconstruction_C.md` l. 143, and both refer to the limit profile \(\Pi\), not to \(c_Q>0\).
- **What is new is only the method and the constant.** The Gram-matrix proof and the explicit constant \(g_0\) are new and were written for this paper. Theorem Y uses only \(c_Q>0\): see lines 1037, 1047–1055 and 1064; \(g_0\) is used nowhere else.

Old text (occurs exactly once in `main.tex`):

```
the proof of Lemma~\ref{lem:trig}, which replaces an incomplete argument of the original write-up,
```

New text:

```
the proof of Lemma~\ref{lem:trig} through the Gram matrix, with the explicit constant $g_0$ (the positivity of $c_Q$, which is all that Theorem~\ref{thm:Y} uses, was proved in the original write-up by a compactness argument on a torus and confirmed by both checks),
```

`STATUS.md` flagged item 1 should be corrected in the same way. That file is not part of the paper.

### F2. §1.4 (Method and relation to earlier work), line 227: cite [Ke]

The bibliography contains `\bibitem[Ke]{Ke}` (Keldysh, Dokl. Akad. Nauk SSSR 77 (1951), 11–14), but it is never cited. In the scratch build, Ke is the only key out of 25 with zero `\cite`s. The paper credits Keldysh's completeness theorem only through [Ma].

Old text (occurs exactly once):

```
as in Keldysh's completeness theorem (see \cite{Ma})
```

New text:

```
as in Keldysh's completeness theorem \cite{Ke} (see also \cite{Ma})
```

---

## What was checked

### 1. Lemma 10.11 (trigonometric windows) and its use in Theorem Y

**My proof of Lemma 10.11, written before reading the paper's.**
- With \(c_k=e^{i\nu_k(s-1)}q_k\), the window integral is \(\int_{s-1}^s\|Q\|^2=\int_0^1\|\sum_k e^{i\nu_k u}c_k\|^2du=\sum_{k,l}G_{kl}\langle c_k,c_l\rangle\).
- Expanding the \(c_k\) in an orthonormal basis \((e_j)\) gives \(\sum_j\sum_{k,l}G_{kl}a^{(j)}_k\overline{a^{(j)}_l}\ge g_0\sum_k\|c_k\|^2\), where \(G\) is positive definite because distinct exponentials are linearly independent on \((0,1)\).
- The bound is uniform in \(s\) because \(\|c_k\|=\|q_k\|\). This is exactly the paper's proof, and it is correct for vector coefficients in \(L^2\).

**Numerical check** (`check_lemma_trig_and_constants.py`):
- In 266 random well-conditioned cases (up to 6 frequencies, coefficients in \(\mathbb C^n\) with \(n\le5\), 2 501 windows each, \(|s|\le10^4\)), the minimum of (window integral)/(\(g_0\sum\|q_k\|^2\)) is 1.000000.
- A near-singular case computed in 60-digit arithmetic also satisfies the bound.
- The constant is attained (ratio 0.999999999996), so \(g_0\) is sharp.
- The Gram identity agrees with quadrature to \(7\cdot10^{-12}\).

**Use in Theorem Y.** It is correct.
- The upper bound uses \(C_Q\). The lower bound applies Minkowski on \([s-1,s]\) with \(|s|\le|t|\le|s|+1\), giving \(c_Q^{1/2}-2^{n-1}C_2/|s|\).
- \(G\ge e^{-(2+2a)}c_Q\) follows from the part \(\tau\in[0,1]\) of the integral.
- The other constants check: the \(s_*\) choices, \((1+|s|)/|s|\le2\), and \(64e=173.97<174\) in Lemma 10.3.
- My numerical check confirms the closed form of \(G\) against quadrature (\(4\cdot10^{-11}\)).

### 2. Theorem U

**Order bounds.** All checked.
- Lemma 10.13 (\(\nu_k\ge l(l+1)+\frac14\ge(\sqrt k-\frac12)^2\ge k/4\)): verified for \(k\le2\cdot10^5\).
- Linearization and \(\det_3\) (Lemmas 10.14–10.15):
  - \(\log|(1+z)e^{-z+z^2/2}|\le9|z|^q\) for \(2\le q\le3\). My grid gives a supremum of the ratio of 1.000 at \(q=2\), decreasing to 0.579 at \(q=3\); the paper's constant 9 is generous and correct.
  - The Weyl inequality step and the rank-one formula for \(\mathcal D_{x,y}\) are correct.
- Lemma 10.16 (Hadamard–Borel quotient): correct.

**Lemma 10.17 (Phragmén–Lindelöf, written for this paper).**
- Order 2 against opening \(\pi/\alpha\) with \(\alpha=\pi/(2\theta_0)>2\) requires \(\theta_0<\pi/4\). The function \(f=(1+\mu)^2e^{-c\mu}G\) is bounded on the rays, and \(\frac1{2\pi}\int d\tau/(A^2+\tau^2)^2=1/(4A^3)\le1\).
- The Paley–Wiener/Plancherel support argument is correct.

**Where \(|\beta|m_X<1\) enters.** Only through the choice \(\theta_0\in(\theta_*,\pi/4)\), as the paper says.
- In Step 1, \(M=s_0^{-2}(1+\gamma_1^{-1})^2\|F\|\|\varphi\|\), using \((1+|\mu|)\le(1+\gamma_1^{-1})\max(|\mu|,\gamma_1)\), which was checked.
- In Theorem U′ the factor is \(e^{(1+2\|g\|_\infty)\operatorname{Re}\mu}\), and \((1+|\mu|)^2\le8(|\mu|^2+\frac14)\) was checked.

### 3. Theorems S and X

**Theorem S.**
- The numerical-range factorization \(\ell_\mu(\varphi,\varphi)=(\mu-i\beta\kappa)^2-\rho^2\) holds, with \(\rho\ge\gamma_1\) and \(|\beta\kappa|\le|\beta|m_X\rho\).
- The angle argument gives \(|\ell_\mu|\ge s_0^2\max(|\mu|,\gamma_1)^2\) on \(\Gamma_{\theta_0}\), and the gradient bound \(\frac{s_0^2}{2}\|\nabla\varphi\|^2\) holds.
- Lemma 10.8 applies [RS, Thm VI.14] correctly: the alternative with the nonzero solution at points of \(\mathfrak S\), and the adjoint \(L(-\bar\mu)\).

**Theorem X.**
- The Laplace transform, the orientation of the contour shift, Parseval with real \(\chi_0\), and the residues \(e^{\mu_jt}P_j(t)\) with \(\deg P_j\le m_j-1\) are all correct. The Lipschitz cross-sections are handled correctly.

### 4. Gauges, Proposition 10.20, Corollaries 10.22–10.23, and the certificate

**Gauge results.**
- Lemma 10.19: the frame identity \(1+\tau_g^2=(1+\beta^2|X|^2)\mathfrak a\) holds, and the \(q\)-form and the bound for \(|V\cdot\xi|^2\) are correct.
- Theorem U′: correct. It contains \(\mathfrak S\subset\{|\operatorname{Im}\mu|\le\tan\theta_g|\operatorname{Re}\mu|\}\), which Remark 10.28 uses legitimately.

**Proposition 10.20 (orbits) and Corollaries 10.21–10.22.**
- Proposition 10.20 (\(\tan\theta_g\ge|\beta|x\)) is correct. The thresholds check: 1.2806 for \(\psi=0.3+0.5\cos2x\), and 1.2207 and 1.6401 for \(\psi=1+0.3\cos2x\).
- This is the real limit of the method: it can never reach \(|\beta|\ge(1+((\max\psi)_+)^2)^{1/2}\).
- Proposition 10.21 (\(\varepsilon<2|\beta|x_0^2/(1+\beta^2)^2\)) and Corollary 10.22 (upper semicontinuity on a closed set) are correct.

**Corollary 10.23, mathematics.**
- The chart formula (10.24) is correct.
- The containment step is correct. The derivative \(-(1+c^2)+\beta c\psi'<-(1-|c|)^2\) gives star-shapedness along rays, and the two Lipschitz constants for the gap covering are correct (\(|\partial_rF|\le2r+2|\psi|+2|\beta||\psi'|\), \(|\partial_\theta F|/r\le2|\psi'|\), \(|\partial_\beta F|\le2r|\psi'||\ell|\)).
- The degree argument for the tiling is correct.

**Corollary 10.23, code review of `certify_gauge.py`.**
- `tau2_upper` encloses (10.24) soundly.
  - `isq`, `imul` and the unimodal enclosure of \(4r/(1+r)^2\) are correct.
  - \(f\) is decreasing in \(r^2\) and in \(\beta\), and \(\beta>0\) on every interval.
  - Every chain of operations is followed by a relative padding of \(10^{-12}\), and the chains involve nonnegative quantities or sums whose error is relative to the result.
  - The one unpadded operation, \(G\pm10^{-10}\), is absorbed by the gap between the \(10^{-10}\) padding and the exact gradient error \(\le1.2\cdot10^{-15}\).
- The sub-boxes cover each triangle: \(m^2=256\) up- and down-subtriangles, barycentric coordinates exact for \(m=16\), and padding \(10^{-12}(1+|lo|+|hi|)\).
- The tiling check is exact and also checks orientation. Triangles are positively oriented, and the remaining edges equal the counterclockwise polygon edges.
- The right end \(\beta_+=\) `nextafter(1.15, 2)` covers the real number 1.15.

**Reruns.** Each script ran on one thread at `nice -n 10`, with the three running in parallel.

| Script | Time (paper / rerun) | Result |
|---|---|---|
| `certify_gauge.py` | 157 s / 167 s | Output byte-identical to `code/certify_gauge_output.txt`. Bounds 0.9035, 0.9377, 0.9717, 0.9972; containment margins \(\le-1.32\cdot10^{-2}\); gradient errors \(\le1.17\cdot10^{-15}\); 144/144 edges; [1.15, 1.17] fails at 1.0141. |
| `independent_certificate_check.py` | 139 s / 140 s | Byte-identical. Bounds 0.8903, 0.9235, 0.9565, 0.9811. |
| `spiral_pencil_fem.py` | 10 s / 11 s | All summary lines identical; differences only in round-off columns. \(\gamma_1\approx2.020\), \(\mu_1\approx2.108\), \(3.405\pm0.641i\), ratio 0.615, \(|\arg\mu|\) up to 52.15° at \(\beta=2\). |

From the quoted values (\(a=3.405\), \(\nu=0.641\), ratio 0.615) I recomputed the oscillation range of \(N\) in Proposition P as \([5.459,\,6.755]\), against the paper's "about 5.46 and 6.75".

**Detail.** The independent check's last interval ends at the double 1.15, which is \(\approx10^{-16}\) below the real 1.15. This is harmless, since the main certificate covers \(\beta_+\) and the paper presents the independent run only as a re-certification.

### 5. Proposition P and Remark 11.1

**Proposition P.** Correct.
- \(H=\frac12e^{(2+2a)s}(A+\operatorname{Re}(Ce^{2i\nu s}))\), with \(|C|<A\) for \(\nu\ne0\) and \(A+\operatorname{Re}C=\|\operatorname{Re}\varphi\|^2/(1+a)\) for \(\nu=0\).
- The criterion for constancy (\(\nu=0\), \(c=0\) or \(\nu\log2\in\pi\mathbb Z\)) is correct.

**Lemma 10.27.** Correct: [GT, Thm 8.12] → [GT, Thm 9.15] → uniqueness by [GT, Lemma 9.17].

**Labelling.**
- Remark 10.28 is labelled numerical, and the paper states that no explicit \(\psi\) is proved to have a non-constant mode.
- In Remark 11.1 only the pointwise bound at 0 is claimed as proved. I rechecked \(E_f(w')=-|w'|\,\mathbf a'(|w'|)\cdot w'\) and the \(\log\log\) example. \(S(h)<\infty\) is stated as "expected", and the rotating-tilt limit \(5\log2\) is called heuristic.

### 6. Scope, credit and verification

**Abstract and introduction.**
- The abstract matches Proposition D, Theorem Y, Corollary U.1 (via Lemma 10.2), and Corollaries 10.22–10.23 (\(|\beta|\le1.15\), computer-assisted).
- The introduction's log-spiral paragraph matches the theorems, including Proposition 10.20 as the limit of the method. §1.5 states that large twist reduces to Lemma M and that log-periodic vertices are open; §11 states Lemma M.

**Credit.** Agmon–Nirenberg and Kondrat'ev are credited and cited. Keldysh is credited, but [Ke] is not cited (fix F2). The bibliographic data for [AN], [Ko], [Ke], [La], [Ma] and [KMR] are correct.

**§1.6.**
- The account of passes 1 and 2 agrees with `AUDIT.md`.
  - Pass 1: Lemma 4.6 (`lem:flat`) and Proposition D were checked only by the adversarial audit, then by the two v1 paper audits.
  - Pass 2: the blind reconstruction covered Theorem F only.
- The account of pass 3 also agrees: the blind reconstruction proved R1–R4 and R6, and checked R5 (Corollary 10.23) only in double precision.
- The one inaccuracy is the history of Lemma 10.11 (fix F1).

**Book numbers.** I checked these against the sources.

| Citation | Finding | Source |
|---|---|---|
| [RS, Thm VI.14] | Analytic Fredholm theorem, as used | Secondary sources quoting it verbatim |
| [Ti, §5.61] | Phragmén–Lindelöf in a sector of opening \(\pi/\alpha\) with growth \(O(e^{r^\beta})\), \(\beta<\alpha\) | Scan of the 2nd ed., p. 177 |
| [Ti, §§8.22–8.24] | Convergence exponent \(\le\rho\), canonical products, Hadamard's factorization theorem | Scan, pp. 249–250 |
| [GT, Thm 8.12, Thm 9.15, Lemma 9.17] | Global \(H^2\) and \(W^{2,p}\) Dirichlet theory, as used | Secondary sources |
| [Si, Ch. 1] | Eigenvalue inequalities (Weyl) | Table of contents |
| [Si, Ch. 9] | Regularized determinants | Table of contents |
| [GGK, Ch. IX] | "Regularized Determinants"; the higher-order determinants needed for \(\det_3\) are in Ch. XI (see O1) | Table of contents and chapter abstracts |

### 7. Formalities

**Build.** A clean build in `/tmp/bdc_v3_audit2` (three `pdflatex` passes at `nice -n 10`) gives 35 pages, with no undefined or multiply defined references or citations. There is one overfull box (2.5 pt, lines 1291–1292) and one underfull vbox.

**Output matches the committed PDF.** The text of the build is identical to that of the committed `main.pdf`; only the dates differ.

**Metadata and wording.**
- `pdfinfo`: Author "Curated by Paata Ivanisvili", with empty Creator, Producer, Subject and Keywords.
- The author line is exactly "Curated by Paata Ivanisvili", in `\author` and in `pdfauthor`.
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
- There are no other company names in the PDF text or in `main.tex`.

**Numbering** (from `main.aux`): Lemma 10.11 is `lem:trig`, 10.16 `lem:quotient`, 10.17 `lem:PL`, 10.19 `lem:gauge`, 10.20 `prop:orbits`, 10.22 `cor:beyond`, 10.23 `cor:explicit`, (10.24) `eq:chart`, Remarks 10.25, 10.26 and 10.28, Lemma 10.27 `lem:regular`, and Remark 11.1 `rem:C1`.

---

## Optional suggestions (not required)

**O1. Line 1072, the chapter of GGK for \(\det_3\).** GGK Ch. XI is "Regularized Determinants of Higher Order"; the Springer chapter abstracts suggest Ch. IX treats the second-order case.
- Old: `\cite[Ch.~IX]{GGK}`
- New: `\cite[Chs.~IX and~XI]{GGK}`

**O2. The \(\beta=2\) statements are already proved by Proposition 10.20,** since \(2>1.2806\). The numerics add only that the spectrum itself leaves the \(\pi/4\) sector.
- Remark 10.28, line 1299.
  - Old: `For $\beta=2$ the computed eigenvalues reach $|\arg\mu|\approx52^\circ$, so by Theorem~\ref{thm:Uprime} no gauge would then have $\theta_g<\pi/4$.`
  - New: `For $\beta=2$ the computed eigenvalues reach $|\arg\mu|\approx52^\circ$, so the spectrum itself leaves the sector of half-angle $\pi/4$; that no gauge has $\theta_g<\pi/4$ there is proved by Proposition~\ref{prop:orbits}.`
- §11, line 1328.
  - Old: `Numerically, for $\psi=0.3+0.5\cos2x$ and $\beta=2$ the pencil has eigenvalues with $|\arg\mu|\approx52^\circ$ (Remark~\ref{rem:modesnum}), so that no gauge works there.`
  - New: `For $\psi=0.3+0.5\cos2x$ and $\beta=2$ no gauge works, by Proposition~\ref{prop:orbits}; numerically, the pencil itself then has eigenvalues with $|\arg\mu|\approx52^\circ$ (Remark~\ref{rem:modesnum}).`

**O3. Remark 10.25, line 1263.** The blind double-precision run (R5) covered \(\beta\in[0.99,1.15]\). The current text is true but understates it.
- Old: `for all $\beta\in[1,1.15]$; this is evidence only.`
- New: `for all $\beta\in[0.99,1.15]$; this is evidence only.`

**O4. Corollary 10.23(a), line 1249.** The edge-cancellation check alone does not imply that each interior edge lies in exactly two triangles (an edge could occur twice in each orientation). That fact follows only afterwards, and the covering argument does not need it.
- Old: `Hence every interior edge occurs in exactly two triangles, with opposite orientations, and for a point`
- New: `Hence, for a point`

**O5. Corollary 10.23(d), line 1255.** This states precisely what the code does.
- Old: `interval arithmetic in which every operation is rounded outward by the relative amount $10^{-12}$`
- New: `interval arithmetic in which every operation, or short chain of operations on nonnegative quantities, is rounded outward by the relative amount $10^{-12}$`

**O6. Introduction, line 212.** Theorem S(c) bounds the resolvent on \(\Gamma_{\theta_0}\), outside every larger double sector, not outside \(\mathcal S_*\) itself.
- Old: `with resolvent bounds outside it (Theorem~\ref{thm:S})`
- New: `with resolvent bounds outside every larger double sector (Theorem~\ref{thm:S})`

**O7. Cosmetic.** There is a 2.5 pt overfull line in the proof of Proposition P (lines 1291–1292).

---

## Scratch files (`code_audit2_v3/`)

- `check_lemma_trig_and_constants.py` with output `.txt`. It checks:
  - the Lemma 10.11 bound (random cases, a 60-digit near-singular case, sharpness);
  - the scalar inequality of Lemma 10.15;
  - Lemma 10.13;
  - the small constants of Lemma 10.3, Theorem U, Theorem U′ and Lemma 10.17;
  - the thresholds of Proposition 10.20 and Theorem U;
  - the oscillation range of \(N\) in Remark 10.28;
  - the closed form of \(G\) in Theorem Y.
- `rerun_certify_gauge.{txt,time,start,done}`, `rerun_independent_check.{…}` and `rerun_spiral_pencil_fem.{…}`: the reruns of the scripts in `code/`.
- `rerun_summary.txt`: comparison with the committed outputs, and timings.
- `build_check_v3.txt`: the clean build log check, `pdfinfo`, the text comparison with the committed PDF, numbering, the company-name scan, and citation counts.

---

## Confirmation round (version 3, revision 1)

### Object audited

- Commit 0536f9b0. `main.tex` md5 71dd587d97faa833618625687d5992a8 (the same at the commit and in the working tree). `main.pdf` md5 332149adbfa11a0df22000cf8d10813e (working tree, 36 pp.).
- I diffed `main.tex` against revision 0 (eab4d9cc). There are 17 changed hunks, all listed in the fix table of `STATUS.md`. I checked every hunk.
- I did not read `AUDIT_paper_1_v3.md`. I assessed audit 1's fixes from the diff, the fix table and the verification records.

### Verdict: **PASS**

No fix remains.

### 1. My two required fixes are applied

- **F1 (§1.6, line 239).** My replacement text is in verbatim: "the proof of Lemma~\ref{lem:trig} through the Gram matrix, with the explicit constant $g_0$ (the positivity of $c_Q$, which is all that Theorem~\ref{thm:Y} uses, was proved in the original write-up by a compactness argument on a torus and confirmed by both checks)". The sentence now begins "are covered only by the two audits of its present version", which is accurate: both v3 audits checked Lemma 10.11, Lemma 10.17 and Remark 11.1. `STATUS.md` flagged item 1 is also corrected.
- **F2 (§1.4, line 227).** The text reads "as in Keldysh's completeness theorem \cite{Ke} (see also \cite{Ma})". All 25 bibliography keys are now cited, [Ke] once.

### 2. Audit 1's fixes and the other changes introduce no new error

- **Remark 11.1, Euler defect.** With the paper's convention \(E_F(w')=F(w')-w'\cdot\nabla F(w')\) (line 118), take \(f=\phi(r)\,r\,\psi(\theta-\beta\log r)\). Then \(r\partial_rf=r^2\phi'\psi+r\phi\psi-\beta r\phi\psi'\), so \(E_f=\beta\phi(|y'|)|y'|\psi'(\cdot)-|y'|^2\phi'(|y'|)\psi(\cdot)\), exactly as printed. `check_v3r1.py` confirms this symbolically, with difference 0, and by a numerical spot check.
- **Remark 11.1, the qualifying claims.** They hold for \(\beta\ne0\), nonconstant \(\psi\) and \(\phi=1/\log\log(1/r)\).
  - The first term divided by \(|y'|\) equals \(\beta\psi'\phi\to0\). It is positive at some angles and not Dini, since \(\int\phi\,dr/r=\infty\).
  - The second term divided by \(|y'|\) is \(r\phi'\psi\), with \(r\phi'=(\log(1/r)(\log\log(1/r))^2)^{-1}\) Dini (\(\int=1\)), so it cannot cancel the first.
  - So the defect is "small but not Dini small", and Corollary 9.5 (`cor:iterE`) indeed does not apply in these coordinates.
  - Section 10 does not apply, since the domain is not spiral-invariant.
  - The added conditions "\(4t<r_0\)" and "\(4\rho_0<r_0\)" are the right ones, since \(f\) is given by the formula only for \(|y'|<r_0\).
- **Corollary 10.23, opening sentence and part (a).** The new account matches `certify_gauge.py`.
  - Exact arithmetic: the orientations and the edge chain in (a), and the gradients in (d).
  - Outward-rounded interval arithmetic: the bound in (d).
  - Double precision: the cross products in (a) and the values of \(F_\beta\) in (b).
  - Rebuilding the four meshes as the script does, the minimum consecutive cross products are \(1.0493, 1.0498, 1.0493, 1.0491\times10^{-2}\). Double precision differs from exact arithmetic by at most \(5.2\times10^{-17}\), and the angular gaps are uniform at 0.0436 rad, summing to \(2\pi\). So "these cross products exceed \(10^{-2}\)" is correct.
  - The winding-number deduction now no longer contains the unjustified "exactly two triangles" step.
- **Proof of Proposition 10.20.** The new ε-band argument is correct. Circles with \(|\vartheta_1'-\vartheta_1|<\delta\) lie in \(\Sigma\), and on almost every one \(\tau_g\ge|\beta|\sin\vartheta_1'\ge|\beta|\sin\vartheta_1-\varepsilon\) on a subset of positive length. Fubini then gives a set of positive area.
- **§1.6, pass 1.** The new claim about Remark 4.9 matches `AUDIT.md`, l. 25–27: the equivalence of "uniformly Dini-flat" with \(C^{1,\mathrm{Dini}}\) was "proved in the audit", and the level-1 blind list (H1–H5) did not contain it. Remark 4.9 was already in the first version of the paper (commit 29dad358).
- **§1.6, pass 2.** The new sentence on blind reconstruction B matches `AUDIT.md`, l. 64–71. Its H2 is a Dini-sequence pointwise bound, a version of Corollary F.1. Its H3 gives qualitative bounds for \(C^{1,\mathrm{Dini}}\) images of polyhedral cones (Corollary G.3) and for cones over curvilinear polygons (Corollary G.4).
- **§1.6, the other new wording.** "re-certified the bounds … with a sampled check of the containment" is accurate. So is "Each version of this paper was checked by two further audits".
- **Other changes.** All are correct:
  - [GGK, Chs. IX and XI];
  - the displayed identity in the proof of Proposition P (same formula; the overfull box is gone);
  - "real" \(\chi_0\) in Lemma 10.10;
  - "If \(f\equiv0\) there is nothing to prove" in Lemma 10.16;
  - "\(\psi\in C^2\)" and "in general not under dilations" in the abstract and §1.1;
  - "with real, possibly incommensurable, frequencies" and "outside every larger double sector" in the introduction;
  - \([0.99,1.15]\) in Remark 10.25;
  - the \(\beta=2\) sentences in Remark 10.28 and §11, now attributed to Proposition 10.20.
- **Certified content.** Nothing certified changed. The statements, intervals and bounds of Corollary 10.23 are as in revision 0, and `code/` is unchanged.

### 3. Build and formalities

- **Build.** A clean build in `/tmp/bdc_v3r1_audit2` (four `pdflatex` passes at `nice -n 10`, each with exit 0) gives 36 pages. There are no undefined or multiply defined references or citations, no LaTeX warnings and no overfull boxes. The only message is the underfull vbox on p. 6 that was already in revision 0; it is cosmetic.
- **Output matches the committed PDF.** The `pdftotext` output is identical to that of the working-tree `main.pdf`.
- **Metadata.** `pdfinfo` shows Author "Curated by Paata Ivanisvili", with empty Creator, Producer, Subject and Keywords.
- **Author and acknowledgment.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}` are exact. The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." The only company names in the PDF text or in `main.tex` are those in the acknowledgment.
- **Numbering.** Section 10 is unchanged: 10.11 `lem:trig`, 10.17 `lem:PL`, 10.20 `prop:orbits`, 10.23 `cor:explicit`, 10.25, 10.28, and 11.1 `rem:C1`. Also, Remark 4.9 is `rem:equiv`, and G.3/G.4 are `cor:polypert`/`cor:curvi`.

### Scratch files added

- `code_audit2_v3/check_v3r1.py` with output `.txt`: the Euler-defect identities of Remark 11.1 and the Dini claims, plus the cross products of Corollary 10.23(a) in double and exact arithmetic.
- `code_audit2_v3/build_check_v3r1.txt`: the log check of the build, `pdfinfo`, the text comparison, the company-name scan, numbering and citations.
