# Paper audit 1: `paper/uncentered-maximal-dimension/` (N029), version 3

Paper Auditor 1, working independently. Date: 2026-12-10.

**Audited files (md5 checked before starting; both match the values given in the task):**

| file | md5 | notes |
|---|---|---|
| `main.tex` | `80966d435276be390624359e7b24b48b` | 847 lines; commit `a3b57fd2` |
| `main.pdf` (working tree) | `26c995c263f7e15592ac9642d08de468` | 25 pages; its text is identical to that of my fresh build |

Version 2 for comparison: `main.tex` of commit `6e0ffdaa` (final version 2, 20 pages).

**Read:** `STATUS.md` (section "Version 3"); `main.tex` in full, and a word-level comparison with version 2; in
`targets/uncentered-maximal-dimension/`: `AUDIT.md` ("Coordinator's verdict, third pass"), `constructor_C.md`,
`audit_hostile_C.md` (fixes F1a, F1b, F2), `blind_statements_C.md` (R1–R5) and `blind_reconstruction_C.md`; the stored
outputs in `code/` that the new numerical subsection quotes (`constants_and_ray_lemma.txt`, `rho_rays.txt`,
`cover_2d.txt`, `whitney_check.txt`, `run_rho.txt`, `consistency.txt`), and the header of `code/whitney_check.py`.

**Scratch folder:** `code_audit1_v3/` (independent checks, fix checker, outputs; file list at the end). Builds were done
in fresh directories under `/tmp`. I ran only read-only version-control commands (`git show`, `git diff --no-index`),
did not edit `main.tex`, `main.pdf`, `STATUS.md` or `code/`, and did not read the other auditor's report or folder.

## Verdict: PASS WITH FIXES

All the new mathematics is correct: Lemma 6.1, the polar formula (6.2), Lemma 6.3, (1.3), Theorem 6.4 for general
\(K\) and \(\lambda\), Corollary 6.5, Theorem 6.6, Corollary 6.7 and Proposition 6.9 with the fixes F1a and F1b. Theorem D
states exactly what Section 6 proves. Nothing that remains depends on the dropped parts of the old Theorem D. The renames
are consistent, the title is accurate, the markers match the sources, and the build and formalities are clean.

The seven required fixes are about statements, not about proofs:

* **F1, Theorem 6.6.** The strict inequality \(t|U|/\gamma_n(\lambda)<\frac{1+\lambda}\lambda t|U|\) is false for
  \(U=\emptyset\), which the theorem allows and the proof treats.
* **F2–F4.** The abstract, §1.2 and the paragraph after Theorem G claim bounds *independent of \(n\)* on the closed range
  \(1<p\le1+\lambda\). At \(p=1+\lambda\) the bound \(\gamma_n(\lambda)\frac p{p-1}\) exceeds 1 for each \(n\) but
  tends to 1 as \(n\to\infty\), because \(\gamma_n(\lambda)\downarrow\frac\lambda{1+\lambda}\). The values are
  1.0050, 1.0005 and 1.00005 at \(n=10^2,10^3,10^4\) for \(\lambda=1\). The bound that is independent of \(n\),
  \(\frac{\lambda p}{(1+\lambda)(p-1)}\), exceeds 1 only for \(p<1+\lambda\). For \(\lambda=1\), §1.2 even contradicts
  itself ("\(1<p<2\), and when \(1<p\le1+\lambda\) in general"). Corollary 6.7(a), Theorem D(c) and Remark 9.1 say
  "exceeds 1", which depends on \(n\), and are correct with the closed range.
* **F5, F6.** Two sentences say a quantity "does not depend on \(n\)": the coverage \(\kappa_n\) after Theorem 6.4, and
  the bound of Corollary 6.7(a) in Remark 6.8. Both depend on \(n\). What is true is a lower bound that is uniform in
  \(n\).
* **F7, the remark after Proposition 6.9.** When \(r=m\), which the proposition allows, every hole touches the outer
  boundary. Filling three holes then leaves a set whose interior is homeomorphic to a disc, not an annulus, so
  Trotter's Theorem 1 is the one that applies. The conclusion, mass \(|V|+3\), is unchanged.

Every Old string occurs exactly once in `main.tex`, and a copy with all seven fixes builds cleanly (25 pages; 0 errors,
0 warnings, 0 undefined references, no "??", 0 overfull or underfull boxes); see `code_audit1_v3/check_fixes_output.txt`.

## 1. Mathematics of Section 6 and Theorem D

### 1.1 Lemma 6.1 (C0)

The joint Borel measurability holds. \(\delta\) is 1-Lipschitz, and
\(\{(c,y):\|y-c\|\le\delta(c)/\lambda\}\) is closed in \(U\times\mathbb R^n\). The integrand
\(\mathbf 1_U(c)\mathbf 1_{S_\lambda(c)}(y)|S_\lambda(c)|^{-1}\) is a product of Borel functions, with
\(|S_\lambda(c)|=\lambda^{-n}\delta(c)^n|K|>0\) on \(U\). Tonelli then gives that \(\rho\) is Borel and that
\(\int\rho=|U|\). The Fubini step in Theorem 6.6 needs \(f\) Borel; any Borel representative will do, since the
averages do not depend on the representative (optional suggestion O7).

### 1.2 The polar formula (6.2), Lemma 6.3, (1.3) and Theorem 6.4 (C1, C3)

* **(6.2).** The map \((s,\theta)\mapsto y+s\theta\) is a homeomorphism from \((0,\infty)\times\partial K\) onto
  \(\mathbb R^n\setminus\{y\}\). The two sides agree on the π-system \(\{a<s\le b,\ \theta\in A\}\), by the definition
  of \(\sigma_K\) and homogeneity, and both are σ-finite. They therefore agree on all Borel sets, and the formula
  follows for nonnegative Borel integrands. \(\sigma_K(\partial K)=1\) is consistent with the volume of \(K\).
* **Lemma 6.3.**
  * The first exit \(s^*\) is well defined, and \(g(s^*)=\lambda s^*\) when \(s^*<\infty\).
  * The 1-Lipschitz bound \(g(s)\le g(s^*)+(s^*-s)\) gives inequality (L) on \([0,s^*]\). After the substitution the
    integral over \([0,s^*]\) is at least \(\gamma_n(\lambda)\). For \(\lambda<1\) the proof uses only \([0,s^*]\), as
    it should: the set \(A\) can have further components, which only add.
  * If \(s^*=\infty\), the integral over \([0,\infty)\) diverges or is at least the same bound. I checked the
    limiting argument.
  * Equality cases. For \(\lambda=1\) the stated characterisation is necessary and sufficient. For \(\lambda<1\) (†) it
    matches the hostile audit's O1: \(g(s)=g(0)-s\) up to \(g(0)/(1+\lambda)\), and \(g(s)<\lambda s\) afterwards.
* **(1.3).**
  * Lower bound (†): \(\kappa_n=\frac12+\int_0^1u^n(1+u)^{-2}du\) with \((1+u)^{-2}\ge\frac14\).
  * Upper bound (∗): convexity of \((1+u)^{-2}\) on \([0,1]\).
  * Bounds for \(\gamma_n(\lambda)\): \(\frac\lambda{1+\lambda}<\gamma_n(\lambda)<1\), since \(\frac\lambda{\lambda+u}\)
    lies in \([\frac\lambda{1+\lambda},1]\) and is not constant.
  * Change of variables: \(u=\lambda t/(1+\lambda-t)\) maps \([0,1]\) onto \([0,1]\), and
    \(\gamma_n(\lambda)=n\lambda^n\int_0^1t^{n-1}(1+\lambda-t)^{-n}dt\).
* **Theorem 6.4.**
  * The distance is attained at a point \(z_c\notin U\), because \(U^c\) is closed and nonempty.
  * On a ray from \(y\), \(g_\theta(s)=\delta(y+s\theta)\) is 1-Lipschitz with \(g_\theta(0)=\delta(y)>0\).
  * \(y\in S_\lambda(c)\) if and only if \(\lambda s\le g_\theta(s)\). Hence \(\rho(y)\) is the integral over
    \(\partial K\) of the ray integrals of Lemma 6.3, and \(\rho\ge\gamma_n(\lambda)\) on \(U\).
  * Equality for \(U=y+r\operatorname{int}K\) (†): \(g_\theta(s)=r-s\). Checked analytically, and numerically for the
    square and the Euclidean disc at \(\lambda=\frac12,\frac14\) (§7).
  * Infinite coverage on a half-space (∗): correct, since \(s^*=\infty\) on half of the rays.

### 1.3 Corollary 6.5 (C2; the blind reconstruction's Whitney discretisation)

* **Dyadic cubes.** A dyadic \(P\) is admissible iff \(h_P\le\varepsilon\inf_P\delta\). Such cubes lie in \(U\) with a
  margin. Every \(y\in U\) lies in a largest one, because the admissible cubes on the dyadic chain through \(y\) have
  side at most \(\varepsilon\delta(y)<\infty\) (here \(|U|<\infty\) gives \(U\ne\mathbb R^n\)).
* **(i) Containment.** For \(c\in P\), \(\delta(c)\le\delta(c_P)+\frac{h_P}2\) and \(|c-c_P|_\infty\le\frac{h_P}2\),
  so \(B(c)\subset Q_P\).
* **(ii) Mass.** \(|Q_P|\le(1+\frac{3\varepsilon}2)^n|B(c)|\), from \(\delta(c_P)+h_P\le\delta(c)+\frac32h_P\) and
  \(h_P\le\varepsilon\delta(c)\).
* **(iii) Not contained in \(U\).** \(Q_P\not\subset U\), because \(Q_P\supset B(c)\ni z_c\).
* **Coverage and mass.** The weights \(\lambda_P=\kappa_n^{-1}\int_P|B(c)|^{-1}dc\) give coverage
  \(\ge\rho_U/\kappa_n\ge1\) on \(U\), and total mass \(\le(1+\frac{3\varepsilon}2)^n|U|/\kappa_n\).
* **Admissibility.** The cubes are closed, axis-parallel, countably many, with positive weights and not contained in
  \(\operatorname{int}V\), so they are admissible in Definition 1.2.
* **Unbounded \(U\)** (∗): the argument does not use boundedness.
* **Literal construction in code.** `cover_2d.py` and the hostile audit's `whitney_check.py` both use exactly this
  family (same admissibility condition, same \(Q_P\), same weights). The paper's phrase "was built literally" is
  therefore accurate.
* **Remark.** The pushed-forward measure is admissible in Lemma 4.3 (∗): coverage \(\ge1\), mass \(|U|/\kappa_n\),
  and it is concentrated on cubes not contained in \(\operatorname{int}V\).

### 1.4 Theorem 6.6 (C3)

* \(S_\lambda(c)\) is admissible for \(z_c\): \(\lambda S_\lambda(c)=c+\delta(c)K\ni z_c\), and \(z_c\notin U\), so
  \(\langle f\rangle_{S_\lambda(c)}\le t\).
* Integrating over \(U\) and applying Tonelli gives
  \(\int f\rho\le t|U|\). Since \(\rho\ge\gamma_n(\lambda)\) on \(U\), this yields \(\int_Uf\le t|U|/\gamma_n(\lambda)\).
* The hypotheses suffice: \(f\in L^1_{\rm loc}\) makes the averages finite, and \(|U|<\infty\) gives
  \(U\ne\mathbb R^n\).
* The trailing strict inequality fails for \(U=\emptyset\) (**F1**). If \(U\ne\emptyset\), \(U\) is open with
  \(|U|>0\), and the strict inequality holds.

### 1.5 Corollary 6.7 (C4) and the indicator bounds

* **Hypotheses of Lemma 2.2.**
  * \(M_\lambda f\ge f\) a.e., by Lebesgue differentiation over the centred bodies \(x+rK\), which are admissible for
    every \(\lambda\).
  * \(|\{M_\lambda f>t\}|<\infty\) for \(f\in L^p\): \(M_\lambda f\le M_1f\le C_{n,K}M^{\rm HL}f\), which is of weak
    type \((p,p)\).
* **The layer-cake chain.** It gives \(c_K(n,p,\lambda)\ge\gamma_n(\lambda)\frac p{p-1}\).
* **\(\lambda=1\).** \(\varepsilon^*_K(n,p,1)\ge(\kappa_n\frac p{p-1})^{1/p}-1>(\frac p{2(p-1)})^{1/p}-1>0\) for
  \(1<p<2\).
* **\(p=2\)** (†). \(\sqrt{2\kappa_n}-1\ge\frac1{5(n+1)}\) follows from (1.3) and
  \(\sqrt{1+y}\ge1+\frac y2-\frac{y^2}8\), and holds for every \(n\ge1\). Checked numerically for \(n\le5000\); the
  ratio tends to \(\frac14\).
* **(b), indicators.** Theorem 6.6 applied to \(f=\mathbf 1_E\), with \(E\subset U\) up to a null set for \(t<1\),
  gives \(|U|\ge\gamma_n(\lambda)|E|/t\). Remark 2.3 then gives \(1+\gamma^p/(p-1)\); the formula is checked in §7.
* **Theorem D(c), (d).** Both are word for word the statements of Corollary 6.7.

### 1.6 Proposition 6.9 (C5) with F1a and F1b

* **F1b.** Applied: \(V\) is the union of the closed cells other than the \(2n\) holes, so \(V\) is a voxel set and
  \(\operatorname{int}V=(0,L)^n\setminus\bigcup H\).
* **The distance.** With \(d=r-\frac12\), \(\delta(y)=d\) is attained at the inner faces of the holes, which are
  nearer than the outer boundary (distance \(m+\frac12\ge d\)).
* **F1a.** Applied. On the ray through \(c\), choose \(i\) with \(|c_i-y_i|=s\) and the hole on that side.
  * If \(s\le d/2\), the outer boundary and the other holes are farther away, so \(\delta(c)=d-s\).
  * If \(s>d/2\), the hole gives \(\delta(c)\le d-s<s\).
  * So the admissible centres stop exactly at \(s=d/2\). This is the equality case of Lemma 6.3, and
    \(\rho(y)=\kappa_n\).
* **Brute-force check.** My Cartesian grid computation (§7) confirms both facts for \(n=2\), \((r,m)=(1,1),(2,2),(3,5)\),
  and for \(n=3\), \((r,m)=(1,1),(2,3)\). Here \(\delta\) is computed from the geometry, not from a formula. The
  admissible set equals the cube \(|c-y|_\infty\le d/2\) on the whole grid, and the grid value of \(\rho(y)\) agrees with
  \(\kappa_n\) to within the grid error.
* **Upper semicontinuity** (∗). Correct: the integrand vanishes unless \(\delta(c)\ge\frac38\delta(y)\), and it is
  dominated by \((\frac34\delta(y))^{-n}\mathbf 1_U\). The reverse Fatou lemma then applies.
* **Trotter remark.** For \(r<m\) the remaining hole is interior, so the interior is an annulus and Theorem 2 applies.
  For \(r=m\) all holes touch \(\partial[0,L]^2\), so the interior is a disc and Theorem 1 applies (**F7**). In both
  cases the tiles are not contained in \(\operatorname{int}V\subset\operatorname{int}V'\), and the mass is
  \(|V'|=|V|+3\).

### 1.7 Proposition 6.10, Lemma 6.11 and Remark 6.12

* **Proposition 6.10 and Lemma 6.11.** These are the old Theorem D(a) and the version 2 stopping-time material,
  renumbered and otherwise unchanged. They use only Lemma 6.11 and Theorem B(ii), not the dropped parts.
* **Remark 6.12** (†). Translate each cube \(c+\delta(c)[-1,1]^n\) minimally into \(Q_0\). It contains the corner iff
  \(\max_ic_i\le a/2\). The corner coverage is then
  \(\int_{[0,a/2]^n}(2(a-\max c_i))^{-n}dc=2^{-n}\kappa_n\). Checked analytically and on a grid (§7).

### 1.8 The introduction

* **Theorem D (a)–(d)** match Corollary 6.5, Theorem 6.6 and Corollary 6.7, with the values
  \(1/\kappa_2=1.6294\ldots\) and \(1/\kappa_3=1.7258\ldots\).
* **The comparison with [IJN]** (†) is correct: the threshold is \(p<(1-B(n)^{-1})/(1-\kappa_n)\), and with
  \(B(n)\ge2^n\) it includes \(p=2\) for \(n\ge3\). It does not include \(p=2\) for \(n=2\), where the threshold is
  1.9415, and the paper does not claim that.
* **The improvement over \(2^{n/2}\)** holds, since \(1/\kappa_n<2\le2^{n/2}\) for \(n\ge2\).
* **Problem 1.4** and the paragraph on \(\sup_nC^{\rm cov}_n<2\) are correct: \(\frac C{C-1}>2\) when \(C<2\).

## 2. Dropped material and superseded statements

* **The constant \(2^{n/2}\).** Every remaining use refers to Proposition 6.10(a), (b), to Lemma 6.11, or to
  consequences of these through Theorem B(ii): lines 158, 160, 221, 315, 621, 652–670 and 781. The old Theorem D(b),
  (c), the level-set constant and the \(L^p\) bound with \(2^{n/2}\), are not used anywhere.
* **Superseded statements of version 2 are all revised.**
  * Open problem 1 is now answered, with the history noted at line 779.
  * The IJN comparisons are updated, in the paragraph after Theorem D and in Remark 6.8.
  * §1.2 now reads "no lower bound … was known", in the past tense, followed by the new sentence.
  * Remark 3.x (Besicovitch), the sentence on Theorem B(ii) and \(2\) in the plane, Remark 9.1 and the end of §9 are
    revised.
  * Open problem 2 now says "for \(p>2\) … no lower bound independent of \(n\)".
* **"Dimension-free" is claimed only for \(1<p<2\)** in the title, in Theorem D(c), at line 158 and in open problem 2.
  The remaining defects are the closed endpoint \(p=1+\lambda\) in claims of independence of \(n\) (F2–F4), and the two
  "does not depend on \(n\)" sentences (F5, F6).
* **§8.** The statement that for balls not even \(c_\ball\le\frac p{p-1}\) is known, and the obstruction paragraph,
  are still correct. The new bound does not touch Conjecture 1.x.

## 3. Notation

* **\(\vartheta_n(\lambda)\)** is used throughout Theorem G, §9, the credits and §11. There is no remaining
  `\kappa_n(` or `\kappa(`.
* **\(\zeta\)** appears only in the proof of Theorem C(e), in all four places.
* **\(\Theta(V)\)** is defined at line 335 and used at line 779.
* **Labels.** `thmCov` is gone, and every `\ref`/`\eqref` resolves: no undefined references in the log, no "??" in the
  PDF.
* **Clashes.** There is no clash with \(\kappa_n\) or \(\gamma_n(\lambda)\), apart from three mild overloads (optional
  suggestions O1 and O4):
  * line 160 uses a bare \(\gamma\) for the best indicator constant;
  * §6.5 uses \(U\) for a relatively open set, \(\lambda\) for Lerner's level, and \(\delta\) for a small length in the
    proof of 6.10(b), against the "Throughout this section" convention of line 511;
  * \(\rho\) and \(\delta\) have local meanings in §§3–5, 7 and 9, which is harmless.

## 4. Title

"Lower bounds for uncentered maximal functions over cubes and balls: dimension-free bounds for \(1<p<2\) and fractional
covers touching the boundary" is accurate and not overstated:

* the dimension-free bounds are proved for every symmetric body, cubes and balls included, at \(\lambda=1\) and only for
  \(1<p<2\);
* "fractional covers touching the boundary" describes Theorems B and C and Theorem D(a).

The `pdftitle` matches the title.

## 5. Markers

The macros give † for the hostile audit only, ∗ for the blind reconstruction only and ‡ for new in this write-up. I
checked every marker in the new material against the sources:

* **Marked †:** the lower bound in (1.3), the \(p=2\) bound in Theorem D(c) and Corollary 6.7(a), the comparison after
  Theorem D, the equality case for \(\lambda<1\) in Lemma 6.3 and Theorem 6.4, Remark 6.8, the Trotter sentence, Remark
  6.12, and the limit \(6.9\cdot10^4\) in open problem 2.
* **Marked ∗:** the upper bound in (1.3), unbounded \(U\) in D(a) and 6.5, \(\rho=\infty\) on a half-space, the
  pushed-forward measure, upper semicontinuity, and the consistency check at the end of §9.
* **Unmarked statements** were established by both passes.
* **No new ‡.**
* **"(numerical)"** appears where it belongs: the thresholds 2.08 and 2.10, and the evidence subsection.

Two conditional statements in the open problems are hostile-only and unmarked (O2, O3). These are the constructor's M1
and M2, each "found no error" by the hostile audit only.

## 6. Build and formalities

* **Build.** Four `pdflatex -interaction=nonstopmode -halt-on-error` passes in a fresh `/tmp` directory: 25 pages,
  0 errors, 0 warnings, 0 undefined references or citations, 0 overfull and 0 underfull boxes, no "??" in the PDF
  text. The built PDF's text is identical to that of the working-tree `main.pdf`.
* **The copy with F1–F7 applied** gives the same result, 25 pages (`check_fixes_output.txt`).
* **Formalities.**
  * `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` at line 49, and `pdfauthor={Curated by Paata Ivanisvili}`,
    which `pdfinfo` confirms.
  * "This work was done with Grok Bot and Cursor agents." occurs exactly once.
  * There are no e-mails, affiliations, company names other than in that sentence, URLs or `\url`; the bibliography
    has no DOIs, which is allowed.

## 7. Numerical checks

**The paper's numbers against the stored outputs.** Every number quoted in "Numerical evidence" matches:

* the ray lemma: minimum ratio 1.000000000 over 400 profiles × 15 pairs;
* \(\rho\) by rays: \(\kappa_n\) to \(10^{-16}\) in the configurations listed;
* planar minima 1.0820, 1.0856 and 1.0358, and minima in \(\mathbb R^3\) of 1.1885 and 1.1559;
* `run_rho`: \(\ell^\infty\) deviations at most \(1.43\cdot10^{-14}\) (paper: "\(1.5\cdot10^{-14}\)"), Euclidean
  deviations at most \(3.6\cdot10^{-6}\) (paper: "\(4\cdot10^{-6}\)");
* `cover_2d`: 454336 squares, mass 1.85142, bound 2.15494, minimum coverage 1.17239;
* `whitney_check`: 18510 and 36984 squares, minimum coverage 1.6908 and 1.3445;
* Remark 6.8's thresholds: 2.0806 at \(n=3\) and 2.1027 at \(n=10\).

**My own checks** (`code_audit1_v3/audit1_v3_checks.py`, written from the statements, output in
`audit1_v3_checks_output.txt`):

* **\(\kappa_n\).** Closed forms for \(n=1,2,3\) exact to \(10^{-40}\). The bounds (1.3) hold for every
  \(n\le5000\), and \(n(2\kappa_n-1)\to\frac12\).
* **\(\gamma_n(\lambda)\).**
  * The two formulas agree to \(10^{-41}\).
  * \(\frac\lambda{1+\lambda}<\gamma_n<1\), \(\gamma_n(1)=\kappa_n\), and \(\gamma_n\le\frac{\lambda n}{n-1}\).
  * \(\gamma_n\) increases in \(\lambda\) and decreases in \(n\).
  * \(\gamma_2(\frac12)=1-\frac{\ln3}2\).
  * At \(p=1+\lambda\), \(\gamma_n(\lambda)\frac{1+\lambda}\lambda\to1\) (the basis of F2–F4).
* **\(p=2\) and the remarks.** \(\sqrt{2\kappa_n}-1\ge\frac1{5(n+1)}\) for \(n\le5000\);
  \(2\kappa_3-1=0.158883\); \(2\kappa_n-1\ge\frac1{2(n+1)}>2^{-n}\) for \(4\le n\le300\); the Remark 2.3 formula to
  \(7\cdot10^{-9}\); Remark 6.12 exact.
* **Lemma 6.3.** 300 random 1-Lipschitz profiles for each of 7 pairs \((n,\lambda)\), plus a local minimisation.
  No ratio to \(\gamma_n(\lambda)\) is below \(1-10^{-15}\), and \(g=g(0)-s\) attains 1.
* **Proposition 6.9 (Cartesian brute force).**
  * The admissible set equals the cube of radius \(d/2\) with no mismatches, and \(\delta(c)=d-|c-y|_\infty\) exactly in
    the cube.
  * \(\rho(y)=0.6137054\) against \(\kappa_2=0.6137056\), and \(0.57936\) against \(\kappa_3=0.57944\) on a coarser
    grid.
  * At other points of \(U\), \(\rho/\kappa_2\in\{1.149,1.313,1.405,2.52,3.07\}\), all \(\ge1\).
* **Equality case for \(\lambda<1\), \(n=2\).** At \(\lambda=\frac12\), the square gives 0.4506935 and the disc
  0.4507204, against \(\gamma_2=0.4506939\). At \(\lambda=\frac14\), the square gives 0.2988197 and the disc 0.2988235,
  against 0.2988203.

## Required fixes

Each Old string occurs exactly once in `main.tex` (md5 `80966d43…`), and the copy with all fixes builds cleanly
(`code_audit1_v3/check_fixes.py`).

### F1. Line 596 (Theorem 6.6): the strict inequality fails for \(U=\emptyset\)

The theorem allows \(U=\emptyset\), and the proof treats it ("If \(U=\emptyset\) there is nothing to prove"). Then
both sides are 0, and "\(<\)" is false.

Old:
```latex
\int_Uf\le\frac{t\,|U|}{\gamma_n(\lambda)}<\frac{1+\lambda}\lambda\,t\,|U| .
```
New:
```latex
\int_Uf\le\frac{t\,|U|}{\gamma_n(\lambda)}\le\frac{1+\lambda}\lambda\,t\,|U| .
```

### F2. Line 55 (abstract): bounds independent of \(n\) only for \(p<1+\lambda\)

At \(p=1+\lambda\), the bound \(\gamma_n(\lambda)\frac p{p-1}\) tends to 1 as \(n\to\infty\).

Old:
```latex
which gives explicit bounds independent of $n$ for $1<p\le1+\lambda$, and for indicators for every $p$.
```
New:
```latex
which gives explicit bounds independent of $n$ for $1<p<1+\lambda$, and for indicators for every $p$.
```

### F3. Line 84 (§1.2): the same endpoint

For \(\lambda=1\) the sentence also contradicts its own "\(1<p<2\)".

Old:
```latex
and when $1<p\le1+\lambda$ in general.
```
New:
```latex
and when $1<p<1+\lambda$ in general.
```

### F4. Line 209 (after Theorem G): which bounds are independent of \(n\)

For \(1+\lambda\le p<1/(1-\gamma_n(\lambda))\) the bound exceeds 1, but not uniformly in \(n\).

Old:
```latex
Theorem~\ref{thmDF}(c) gives explicit bounds independent of $n$ for every $\lambda>0$, but only for $p<1/(1-\gamma_n(\lambda))$, a range that shrinks to $p=1$ as $\lambda\to0$;
```
New:
```latex
Theorem~\ref{thmDF}(c) gives explicit bounds for every $\lambda>0$, but only for $p<1/(1-\gamma_n(\lambda))$, a range that shrinks to $p=1$ as $\lambda\to0$, and bounds independent of $n$ only for $p<1+\lambda$;
```

### F5. Line 569 (after Theorem 6.4): the coverage depends on \(n\)

The sentence itself says the coverage is \(\log2\) on the line, and \(\kappa_n\to\frac12\). What is uniform is
\(\kappa_n>\frac12\).

Old:
```latex
the average is not optimal, but its coverage does not depend on $n$.
```
New:
```latex
the average is not optimal, but its coverage exceeds $\frac12$ in every dimension.
```

### F6. Line 621 (Remark 6.8): the bound of Corollary 6.7(a) depends on \(n\)

\(\gamma_n(\lambda)\frac p{p-1}\) depends on \(n\). The bound that is independent of \(n\),
\(\frac{\lambda p}{(1+\lambda)(p-1)}\), exceeds 1 only for \(p<1+\lambda\).

Old:
```latex
Corollary~\ref{cor:Lp}(a) does not depend on $n$, but it applies only for $p<1/(1-\gamma_n(\lambda))$.
```
New:
```latex
Corollary~\ref{cor:Lp}(a) gives the bound $\frac{\lambda p}{(1+\lambda)(p-1)}$ in every dimension, which exceeds $1$ only for $p<1+\lambda$; the bound $\gamma_n(\lambda)\pp$ exceeds $1$ only for $p<1/(1-\gamma_n(\lambda))$.
```

### F7. Line 638 (after Proposition 6.9): a disc, not an annulus, when \(r=m\)

Proposition 6.9 allows \(m\ge r\). When \(r=m\) every hole touches \(\partial[0,L]^2\), so the interior is
homeomorphic to a disc, and Trotter's Theorem 1 applies, as listed at line 327. The mass \(|V|+3\) is unchanged.

Old:
```latex
filling three of the four holes gives a set whose interior is homeomorphic to an annulus, and its tiling by squares touching the boundary (Trotter's Theorem~2, Section~\ref{sec:trotter})
```
New:
```latex
filling three of the four holes gives a set whose interior is homeomorphic to an annulus, or to a disc if $r=m$, and its tiling by squares touching the boundary (Trotter's Theorems~1 and~2, Section~\ref{sec:trotter})
```

## Optional suggestions

* **O1. Line 160: a bare \(\gamma\).** The best indicator constant is called \(\gamma\), next to \(\gamma_n(\lambda)\)
  and to Corollary 6.7's \(\gamma=\gamma_n(\lambda)\). For example, replace
  `the best constant $\gamma$ in $|\{M_\cube\one_E>t\}|\ge\gamma|E|/t$ lies in` (unique) by
  `the best constant $c$ in $|\{M_\cube\one_E>t\}|\ge c|E|/t$ lies in`.
* **O2. Open problem 1 (line 779): "with Lemma 6.1 and the discretisation of Corollary 6.5 this would give
  \(C^{\rm cov}_n\le1/\kappa\)".**
  * The implication is true, but it needs a discretisation of the space of cubes, not the dyadic Whitney partition of
    \(U\). For example, use cells in centre and \(\log\)(side) of relative size \(\varepsilon\), each replaced by one
    enclosing cube, with a factor \((1+2\varepsilon)^n\).
  * It also needs \(c\mapsto\nu_c\) to be measurable.
  * It is the constructor's M1, checked by the hostile audit only. Suggested wording: "and a discretisation of the
    cubes as in Corollary 6.5 (for a measurable family \(\nu_c\))", plus †.
* **O3. Open problem 2 (line 780): "It would give \(c_K(n,p)\ge1+\frac c{p-1}\) for every \(p\)".** This is correct
  by the layer cake with \(M f\ge f\), but it is hostile-only (M2) and unmarked. Add † or the two-line argument.
  The restatements of the † bound \(\frac1{5(n+1)}\) at lines 158 and 780 carry no marker; that is harmless.
* **O4. Line 511, "Throughout this section … \(U\subsetneq\mathbb R^n\) is open. Put \(\delta(c)=\dots\)".** §6.5
  (Proposition 6.10, Lemma 6.11, Remark 6.12) uses \(U\) relatively open in \(Q_0\), \(\lambda\) as Lerner's level,
  and, in the proof of 6.10(b), \(\delta\) as a small length. Restrict the convention to §§6.1–6.4, or rename that
  \(\delta\).
* **O5. Remark 2.3 (line 254).** "\(C=1/\gamma_n(\lambda)\) for \(M_\lambda\), so that
  \(R_p(\mathbf 1_E)\ge1+\frac{\kappa_n^p}{p-1}\)": \(R_p\) is defined with \(M_1\), so "and, for \(\lambda=1\),"
  would make the step explicit.
* **O6. Line 638, "Hence for every \(\kappa>\kappa_n\) the coverage is less than \(\kappa\) near \(y\) …".** This
  rests on the ∗ upper semicontinuity. A ∗ would be consistent.
* **O7. Lemma 6.1.** Say that a Borel representative of \(f\) is used. The averages do not depend on the choice.

## Files in `code_audit1_v3/`

| file | content |
|---|---|
| `audit1_v3_checks.py` | independent checks of \(\kappa_n\), \(\gamma_n(\lambda)\), (1.3), the \(p=2\) bound, Remarks 2.3, 6.8 and 6.12, Lemma 6.3 (random and minimised profiles), Proposition 6.9 by Cartesian brute force, and the equality case of Theorem 6.4 |
| `audit1_v3_checks_output.txt` | its output (run time about 2.5 minutes) |
| `check_fixes.py` | uniqueness of the Old strings of F1–F7, application to a copy in `/tmp`, four pdflatex passes, log and PDF checks |
| `check_fixes_output.txt` | its output |
| `confirm_r1.py`, `confirm_r1_output.txt` | confirmation of revision 1 (below): F1–F7 against the revised `main.tex`, the new citations, and the fresh build |

## Confirmation of revision 1

Date: 2026-12-10.

**Files.** Source commit `9040152d`. `main.tex` md5 `5e61daf2dacc1af292ab447aa34b8d91` matches the value given and is
identical to the committed file. Working-tree `main.pdf` md5 `8a4b7e91407de63f52fb294a2f2fed89`, 26 pages.

**Read.** `STATUS.md` (section "Version 3, revision 1"); the word-level and line-level diffs
`a3b57fd2..9040152d` of `main.tex`; and the checks in `code/consistency.py` and `code/constants_and_ray_lemma.py`.

I made no version-control writes and edited only this report. I added `confirm_r1.py` and its output in
`code_audit1_v3/`.

### Result: PASS

**(a) My fixes are in place.** `confirm_r1_output.txt` shows that none of the seven Old strings remains.

* F1, F2, F3, F5 and F6 appear verbatim, each exactly once.
* **F4 is in substance in place**, with the other audit's wording (line 209). It says what F4 asked: the bounds are
  explicit for \(p<1/(1-\gamma_n(\lambda))\), and independent of \(n\) only for \(p<1+\lambda\).
  * "\(\lambda\in(0,1]\)" is the range of Theorem D.
  * "Both ranges shrink to \(p=1\) as \(\lambda\to0\)" is correct, since \(\gamma_n(\lambda)\to0\) for fixed \(n\):
    \(\gamma_n(\lambda)\le\frac{\lambda n}{n-1}\) for \(n\ge2\), and \(\gamma_1(\lambda)=\lambda\log(1+\frac1\lambda)\).
* **F7 is in substance in place**, with the other audit's wording (line 638): an annulus if \(m>r\), a disc if \(m=r\),
  and Trotter's Theorem 2, or Theorem 1 if \(m=r\). This is correct.
  * Proposition 6.9 assumes \(m\ge r\).
  * All four holes are interior exactly when \(m>r\), and all four touch \(\partial[0,L]^2\) when \(m=r\).
  * Line 327 quotes Theorems 1 and 2 for discs and annuli.

**(b) The other changes are correct.**

* **§6.6 (line 684).** The new attribution is accurate.
  * `consistency.py` (hostile audit, `mp.dps = 30`) checks the closed forms for \(n\le5\) and the lower bound of
    (1.3). Its upper bound is only the weaker \(\frac12+\frac1{n+1}\). It also checks the thresholds of Remark 6.8, and
    Theorem G(b) on a grid of \((n,\lambda)\).
  * `constants_and_ray_lemma.py` (blind reconstruction, `mp.dps = 30`) asserts
    \(\frac12<\kappa_n\le\frac12+\frac1{2(n+1)}\) for \(n\le30\) and \(n=50,100,200,1000\). It also asserts
    \(\gamma_n(\lambda)>\frac\lambda{1+\lambda}\) for the values \(n\le60\) in that list and six values of \(\lambda\).
* **Credits (line 212).** "Three papers on best constants in maximal inequalities" describes the three works better
  than the old "dimension dependence": the papers of Melas and of Grafakos and Kinnunen are about sharp constants.
* **The three new references.** I checked their data against the publishers' records:
  * Melas, Ann. of Math. (2) 157 (2003), no. 2, 647–688;
  * Aldaz, Ann. of Math. (2) 173 (2011), no. 2, 1013–1023;
  * Grafakos and Kinnunen, Proc. Roy. Soc. Edinburgh Sect. A 128 (1998), no. 4, 717–723.

  Titles and authors are right. Each is cited once and resolves, and the bibliography stays alphabetical (Al11 first,
  GK98 after FL94, Me03 after Le26).

**(c) Nothing else changed.** The line diff has exactly 9 modified lines (55, 84, 209, 212, 569, 596, 621, 638 and 684)
and 3 inserted bibitems. These are the 12 replacements listed in `STATUS.md`.

**(d) Build.** Four `pdflatex -interaction=nonstopmode -halt-on-error` passes of the committed source, in the fresh
directory `/tmp/umd-audit1-v3-rev1-build`:

* all passes exit 0;
* 26 pages;
* 0 errors, 0 warnings, 0 undefined references or citations, 0 overfull and 0 underfull boxes;
* no "??";
* the `pdftotext` output is identical to that of the working-tree `main.pdf`.

The formalities still hold:

* `pdfinfo` gives the author "Curated by Paata Ivanisvili";
* the acknowledgment sentence occurs exactly once;
* the new bibitems add no URL, e-mail or affiliation.

The optional suggestions O1–O7 were not applied. None of them is needed for a PASS.
