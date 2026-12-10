# Paper audit 2, version 2 — paper/uncentered-maximal-dimension (N029)

## Header

- Audited files:
  - `main.tex`, md5 `d14b82cdc8ad0a9afdf3181d1fb3ec11` (686 lines; identical to the file in commit `52f3a58d`).
  - `main.pdf` (working tree, not committed), md5 `c5363898da4a3176d3250f59ec051263`, 20 pages.
- Both md5s were checked at the start of the audit, again before the build, and at the end. Each time they matched the values in the task and in `STATUS.md`.
- Date: 2026-12-10.
- Read: `main.tex` in full (and a line diff against version 1, `main.tex` of commit `9247108e`); `STATUS.md`; the version-1 audit `AUDIT_paper_2.md` (for the report format and the version-1 fixes) and `AUDIT_paper_1.md` (version-1 fixes only); in `targets/uncentered-maximal-dimension/`: `AUDIT.md` (second pass and coordinator's verdict), `constructor_B.md`, `audit_hostile_B.md` (m1–m10, §3), `blind_reconstruction_B.md`, `blind_statements_B.md`, `NOTE.md`; the certificate files and the relevant scripts and stored outputs in `code/` (enumeration loops of `exact_check.py` and `blind_check.py` were read only to reconcile family counts, after my own verifier had been written and run).
- Scratch folder: `paper/uncentered-maximal-dimension/code_audit2_v2/` (my code and outputs). Reruns of the paper's code and the build were done in fresh directories under `/tmp`; no build products were written into the repository.
- No git writes were made. `main.tex`, `main.pdf` and `STATUS.md` were not modified. The other auditor's version-2 report and scratch folder were not read.

## Verdict

**PASS WITH FIXES.**

I found no mathematical error that changes a theorem. Theorems C and D are proved as stated, together with Lemmas 5.2–5.6, the proof of Theorem C in every dimension \(n\ge2\) (including the restricted inequality for \(t\le\frac34\) and the bound on Lerner's \(C_n(\lambda)\)), Lemma 6.1, and the changed parts of Theorem B and of Remarks 4.1, 4.2 and 9.1. My own exact verifier, written from the statements of Definition 5.1 and Lemma 5.6 alone, confirms both certificates with zero violations, in about 30 s each: inside excess \(1509153/2^{19}=2.878480911255\), which matches \(2.8785\ldots\), and crossing excess \(249785/2^{20}=0.238213539124\). The paper's three exact checkers, rerun from `/tmp` copies, reproduce their stored outputs, and a Table 2 spot check reproduces the stored values bit for bit. The build is clean, and the formal requirements are met.

There are eight required fixes, all local changes of text:
- **F1** (lines 394, 399): the admissibility sentence of Lemma 5.6(b) is false for the inside class at \(\theta=0\). No program relies on it.
- **F2** (lines 415–416): "the largest value of \(\Phi\)" holds only over squares of side at least 1; the supremum over \(\mathcal A\) is \(0\).
- **F3** (line 418): the mutation and random-square tests are misdescribed (which programs were run, the size of the perturbation, which arithmetic each pass used, and what "one rounding unit" refers to).
- **F4** (line 150): for the restricted inequality of Theorem D(b), the paper proves only that the best constant is at least \(1/(1-9\cdot10^{-6})\), not \(1+1.454\cdot10^{-5}\).
- **F5** (line 202): the novelty label of the finite reduction (Lemma 5.6) should follow the record (m10): "new in this form; routine methods". This is the writer's flagged item 2.
- **F6** (line 622): the open range of the restricted inequality should start at \(2^{19}/698525=0.75056\ldots\), not at \(0.7506\).
- **F7** (line 423): \(L\) must be an integer, since Lemma 5.4 needs \(S\) to be a voxel set.
- **F8** (line 493): the cross-reference "Theorem C(d),(e)" should read "Theorem C(e)".

For the coordinator to decide:
- **F5:** keep "known in substance" only if a source for the vertex reduction can be cited; otherwise apply the replacement.
- **Software names in §11:** §11 names the programming language, two numerical libraries and the linear-programming solver used. Version 1 did the same, and both version-1 audits passed it. Decide whether these count as "tool names" under the formal rules (see §6).
- **F4 alternative:** instead of weakening line 150, line 150 can be kept by adding the limit argument of S1.

## 1. Mathematics

I read the version-2 `main.tex` line by line and diffed it against version 1. Everything new or changed was re-derived; unchanged material was re-read and spot-checked against the version-1 audits.

### 1.1 Checked and correct

- **Definition 1.1 and Theorem B** (lines 96–114, 280–298). \((\mathrm{FPL}_C)\) allows countably many cubes, and the remark on \(\eta=0\) is correct: \(\sum\lambda_i|Q_i|\le|V|\) forces \(\sum\lambda_i\mathbf 1_{Q_i}=\mathbf 1_V\) a.e., so each closed \(Q_i\) lies in \(V\). Proof of (i): the outer dyadic approximations \(V_j\) satisfy \(\overline U\subset\operatorname{int}V_j\), and a cube in \(\mathcal Q(V_j)\) contains a point \(y\notin U\), so its average is \(\le Mf(y)\le t\). The proof of (iii), which is new, is also correct: \(f_j\uparrow\mathbf 1_G\) with \(G\) open, the weak type \((1,1)\) with constant \(3^n\) passes to measurable \(E\), and then \(\delta\to0\) and \(t'\downarrow t\). \((\mathrm{FPL}_{1,1})\) holds by the interval argument.
- **Remark 4.1** (Besicovitch and other constants). \(\frac p{(p-1)2^{n/2}}>1+\frac1{(p-1)B(n)}\iff(p-1)(1-2^{-n/2})<2^{-n/2}-B(n)^{-1}\). This holds for \(1<p<1+2^{-n/2}\), because \(B(n)\ge2^n\), and it fails for \(p\ge\frac{2^{n/2}}{2^{n/2}-1}\). The analogous threshold against Lerner's bound is also correct, and so is the statement that his \(B_n\) is not a priori \(\ge2^n\) (m9). **Remark 4.2** (only weak duality is used) is correct.
- **§5.1–5.2.** The Trotter bullets agree with the record (the first-pass hostile audit and the version-1 audits). Filling one hole of \(V_*\) leaves an open set homeomorphic to an annulus. By Trotter's Theorem 2 it has an exact tiling by squares touching its boundary, and these squares lie in \(\mathcal Q(V_*)\). Hence \(\kappa(V_*)\le|V_*|+1\), and \(1/16382=6.1043\cdot10^{-5}<6.105\cdot10^{-5}\). The lower bound follows from Theorem C(b) and Lemma 5.2.
- **Definition 5.1, Lemma 5.2.** Since \(V\) is closed, a cube \(Q\subset V\) meets \(\partial V\) iff \(Q\not\subset\operatorname{int}V\). The measure \(\mu\) is \(\sigma\)-finite because \(\mu\{|Q|>1/k\}\le k\int|Q|\,d\mu\). Tonelli then gives \(\int|Q|\,d\mu\ge\int w\) (m2).
- **Lemma 5.3.** In (a), \(U=\{Mw>1\}\subset\operatorname{int}V\) and \(w\le1\) a.e. on \(V\setminus U\), so \(\int_Uw\ge\int w-|V|+|U|\), and \(\int_U w\ge|U|\int w/|V|\) because \(|U|\le|V|\). In (b), at a point at \(\ell^\infty\)-distance \(\ge\varepsilon\) from \(\operatorname{int}V\), every translate \(Q-h\) with \(|h|_\infty<\varepsilon\) lies in \(\mathcal Q(V)\). Hence \(Mf\le1\) there, \(\{Mf>1\}\subset V_\varepsilon\), and \(f\le Mf\) by continuity (m8).
- **Lemma 5.4** (slicing). For \(y\notin Y\), \(F(\cdot,y)\le1\). For \(y\in Y\), \(F(\cdot,y)=w\). If \(Q'\subset\operatorname{int}V\), then \(s<D\), so \(Q''\subset A\) and \(Q\subset\operatorname{int}V\times A\subset\operatorname{int}S\). The excess is \(|Y|(\int w-|V|)\).
- **Remark 5.5** (m1). \(2D(1+\delta)/\delta\) with \(D=128\) gives \(1.76054\cdot10^7\) for the crossing certificate (\(\delta=1.45412\cdot10^{-5}\)) and \(1.45720\cdot10^6\) for the inside certificate (\(\delta=1.75710\cdot10^{-4}\)). These agree with the stated bounds \(1.7606\cdot10^7k\) and \(1.4573\cdot10^6k\).
- **Lemma 5.6(a)** and the formula of 5.6(b). The function is bilinear on the faces of the arrangement, the admissibility conditions are closed half-planes bounded by lines of the arrangement, and the maximum is attained at a vertex of the face. My verifier compared \((\Sigma,\rho,c)\) with an independent evaluation for all \(78.7\) million families and found 0 mismatches. The paragraph after the lemma (line 404) is also correct: \(\mathcal A\) is closed under limits, the vertex test is exact, the ranges suffice, and squares of side \(\ge128\) are settled by \(\int f<128^2\). The only exception is finding A below.
- **§5.5 numbers.** All sums, excesses, maxima and their locations, family counts, interior-vertex counts and cell statistics were reproduced exactly (§2). The exceptions are findings B and C and the imprecise phrase "about \(0.99\)" (S4).
- **Proof of Theorem C.** (a), (b): \(1509153/2^{19}>2.878\), \(249785/2^{20}>0.2382\), and \(\int f/|V_*|=1+1.45412\cdot10^{-5}\). (c): \(\operatorname{dist}_\infty(Y,\mathbb R\setminus A)=128=D\); the excess is \(129\cdot249785/2^{20}=30.7295>30.72\); \(|S_*|=385\cdot16382+128^2=6323454\); \(30.72/6323454=4.858\cdot10^{-6}\); and \(S_*\) is a ball. The only gap is finding F. (d): correct. (e): every constant was rechecked:
  - \(\varepsilon\le t\kappa D_0/24\) gives \(16\varepsilon s\le\frac23t\kappa D_0s\le t\kappa s^2\) for \(s\ge D_0\);
  - the boundary layer is \(512r+2((1+2r)^2-1)\le522r\) for \(r\le\frac14\);
  - \(t(1-\kappa)(\int f-522\cdot10^{-4}W)=16382.15228\,t\);
  - \(16382/16382.152=1-9.28\cdot10^{-6}\);
  - the product step with \((1+2\ell/L)^{n-2}\) and the passage to the local quotient (1.2) are correct.
- **Lemma 6.1 and Theorem D.**
  - Inner and dense cubes are well defined, and maximal ones exist because both kinds have bounded measure, or because the chain ends at the top cube.
  - The cube \(N(P)\) of side \(\sqrt2\,\ell(P)\) satisfies \(|\widehat P\setminus N(P)|=(2^n-2^{n/2})\ell(P)^n<|\widehat P\setminus U|\), so \(N(P)\not\subset U\).
  - The sets \(R\cap U\) and the cubes \(P\) of type (ii) are pairwise disjoint.
  - The parts of Theorem D are correct: (a) uses \(U=\operatorname{int}V\) and \(|\partial V|=0\); in (b), \(U\) is open and of finite measure; (c) follows; in (d), \(U\) is relatively open, and the case \(|U|\ge2^{-n/2}|Q_0|\) is handled.
- **Remark 9.1** (new threshold, ‡) and **§10** (open problems): correct, except finding E.
- **Cross-references, labels and the "open" statements.** All `\ref`s resolve. The only remaining "is open" statements concern the sharp value, Trotter's own set, balls, and the history of version 1. Every version-1 statement that (FPL) is open has been replaced.

### 1.2 Findings

**A. Lemma 5.6(b), line 394 (required fix F1).** The lemma says "Whether \(Q_\theta\in\mathcal A\) depends only on which of the closed cells met by \(Q_\theta\) are cells of \(V\)". This is true for \(\mathcal A=\mathcal Q(V)\) but false for the inside class: whether a square lies in \(V\) depends on the open cells it meets (the proof of (b) says exactly this), and at \(\theta=0\) these differ from those met for \(\theta\in(0,1)\). Example on \(V_*\): \(P=(54,63)\), \(\sigma=(+,+)\), \(m=1\). Here \(Q_0=[54,55]\times[63,64]\) lies in \(V_*\) and touches the hole, so it is inside-admissible, while \(Q_\theta\) meets the open hole \((55,56)\times(63,64)\) for every \(\theta>0\). Yet the closed cells met (indices \(53..55\times62..64\)) are the same for \(\theta=0\) and \(\theta\in(0,1)\). The conclusion "membership is the same for all \(\theta\in(0,1)\)" is correct. The conditions after the lemma treat \(\theta=0\) separately, and so do the hostile checker and my verifier; the proof of (a) uses closed and open cells explicitly. So nothing depends on the faulty sentence, but as written it states something false.

**B. "The largest value of \(\Phi\)", lines 415–416 (F2).** Squares shrinking to a point inside a cell at \(\partial V_*\) have \(\Phi=(c-1)s^2\to0\). So the supremum of \(\Phi\) over \(\mathcal A\) is \(0\), and \(-865589/1051117748224\) and \(-24797/50385125376\) are the maxima over squares of side \(\ge1\). The stated values and locations are exactly those maxima (my verifier). The blind checker's category maxima exclude the degenerate endpoint and report \(c-1\) for \(m=0\), so they too are maxima over side \(\ge1\).

**C. Description of the tests, line 418 (F3).** According to `audit_hostile_B.md` §3.4 and `mutrand_*_L128.txt`:
- The mutation tests were run on the hostile audit's checker and on the construction's verifier, not on "both independent checkers": the blind checker was not mutation-tested.
- Each mutation adds whole units of \(2^{-20}\approx9.5\cdot10^{-7}\) to one cell. \(1.3\cdot10^{-7}\) is the size of the resulting violation, not of the perturbation.
- Random squares: the construction used floating point (`crosscheck_certificate.py`), the hostile audit used floating point and exact rationals, and the blind reconstruction used exact rationals only, for the inside class (`blind_check_offlattice.py`). "All three passes" is also inconsistent with §1.4, which defines two verification passes.
- "The tightest squares lie about one rounding unit below the bound" is the hostile audit's remark (i3) about the lattice maxima over squares of side \(\ge1\), which are \(0.86\) and \(0.52\) units of \(2^{-20}\). The best random squares lie within \(10^{-17}\)–\(10^{-11}\) of the bound, because small squares have \(\Phi\to0\).

**D. Restricted constant, line 150 (F4).** The claim is that "for \(n\ge2\) the best constants in (a) and (b) are at least \(1+1.454\cdot10^{-5}\)". This holds for (a), by Theorem C(c), and for the level-set inequality in (b), by Theorem C(d). For the restricted inequality \(|\{M\mathbf 1_E>t\}|\ge|E|/(Ct)\) in (b), the statement and proof of Theorem C(e) give only \(t|\{M\mathbf 1_E>t\}|/|E|\le1-9\cdot10^{-6}\), that is, \(C\ge1/(1-9\cdot10^{-6})\approx1+9.0\cdot10^{-6}\). The stronger bound is true: let \(\kappa,D_0\to0\) in the proof of (e) (S1). But it is not proved in the paper.

**E. Open problem 3, line 622 (F6).** The proof of Theorem C(e) covers \(t\le1/W=2^{19}/698525=0.750564\ldots\) (line 441). The stated open range \((0.7506,1)\) therefore omits \((0.750564\ldots,0.7506]\), which is not settled either.

**F. Proof of Theorem C(c), line 423 (F7).** \(S=V_*\times[0,L]^k\) with real \(L>256\) is a voxel set only for integer \(L\). Lemma 5.4 and the conclusion "\((\mathrm{FPL}_{n,C})\) fails" require a voxel set. The same applies to Remark 5.5, which is not needed for any theorem (S2).

**G. Line 493 (F8).** The sentence is about sets, and for indicators the level-set inequality is the restricted inequality. That is Theorem C(e), which also covers the local problem; Theorem C(d) concerns continuous functions and the global problem only.

## 2. Independent verification of the certificates

### 2.1 What has to be checked

For a closed axis-parallel square \(Q\) of side \(s\) put \(\Phi(Q)=\int_Qw-s^2\). By Definition 5.1, the files encode
- an **inside certificate** \(w\) for \(V_*\): \(\Phi(Q)\le0\) for every square \(Q\subset V_*\) that meets \(\partial V_*\);
- a **crossing certificate** \(f\) for \(V_*\): \(\Phi(Q)\le0\) for every square \(Q\not\subset\operatorname{int}V_*\);

with \(w,f\ge0\), zero off \(V_*\), constant on unit cells, and the excesses \(\int w-|V_*|\), \(\int f-|V_*|\) as claimed. Lemma 5.6(a) reduces each side \(s\) to squares with a vertex in \(\mathbb Z^2\); such a square is \(Q_\theta(P,\sigma,m)\) (vertex \(P\in\mathbb Z^2\), orientation \(\sigma\in\{\pm1\}^2\), side \(m+\theta\), \(\theta\in[0,1]\)), and \(\Phi(Q_\theta)\) is a quadratic in \(\theta\). The finite check is: for each family, if \(Q_\theta\) is admissible for \(\theta\in(0,1)\), then \(\max_{[0,1]}\Phi(Q_\theta)\le0\); if \(Q_0\) (resp. \(Q_1\)) is admissible, then \(\Phi(Q_0)\le0\) (resp. \(\Phi(Q_1)\le0\)). Finiteness: inside squares have \(P\in[0,128]^2\), \(m\le128\); for the crossing certificate, squares of side \(\ge128\) satisfy \(\Phi\le\int f-128^2<0\) (\(\sum w_{\rm int}=17178021817<128^2\cdot2^{20}=17179869184\)), squares that miss \(\operatorname{int}V_*\) have \(\Phi=-s^2\), and the remaining ones have \(P\in(-128,256)^2\), \(m\le127\). I re-derived Lemma 5.6(a) (bilinearity on the faces of the arrangement \(\{a,a+s,b,b+s\in\mathbb Z\}\), admissibility closed on faces) and the quadratic of 5.6(b); both are correct, except for one sentence of 5.6(b) on admissibility (§1.2, finding A; it does not affect any program).

### 2.2 My verifier (`code_audit2_v2/a2v2_verify.py`)

Written from the statements only, before reading any checker's code. It is organized differently from the three existing checkers:
- 2-D integer prefix sums \(S\) of \(w_{\rm int}\); the cumulative function \(W(x,y)=\int_{x'\le x,\,y'\le y}w_{\rm int}\) is the bilinear interpolation of \(S\), so \(4W\) is an integer at half-integer points.
- For each \((\sigma,m)\) and all vertices \(P\) at once (array slices of \(4W\) on the doubled grid), \(F(\theta)=\int_{Q_\theta}w_{\rm int}\) is evaluated in closed form at \(\theta=0,\frac12,1\), and the quadratic \(F=\alpha+\beta\theta+\gamma\theta^2\) is recovered by exact Lagrange interpolation. The paper's \(\Sigma,\rho,c\) are not used for the check; they are computed separately from the cells and compared with \((\alpha,\beta,\gamma)\) for every family (0 mismatches, which confirms the formula of Lemma 5.6(b)).
- Admissibility is decided twice and compared for every family: (G) from the explicit description of \(V_*\) in the paper (outer square, open holes \((55,56)\times(63,64)\), \((72,73)\times(63,64)\)); (M) from the mask in the file, via prefix sums of the non-\(V\) indicator over the closed and the open cells met by the square. Coordinates are scaled by 4 and admissibility is evaluated at \(\theta=0,\frac14,\frac12,\frac34,1\); the program checks that it is the same at \(\frac14,\frac12,\frac34\) and that admissibility on \((0,1)\) implies admissibility at \(\theta=0\) and \(\theta=1\).
- Decisive comparisons: endpoint values and the vertex test \(4AC-B^2\ge0\) (where \(A,B,C\) are the coefficients of \(2^{20}\Phi\), and the vertex lies in \((0,1)\) iff \(C<0<B<-2C\)) are integer comparisons in 64-bit integers with asserted magnitude bounds (\(|4AC|<2^{57}\)); the vertex test is repeated in arbitrary-precision integers; maxima are reported as exact fractions. No floating point enters any decision.
- Enumeration: \(P\in[-130,258]^2\), all four \(\sigma\), \(m\in[0,129]\) — \(78{,}686{,}920\) families per certificate, a superset of the finite set of §2.1. Header: \(w=w_{\rm int}\cdot2^E/(2^K T)=2^{-20}w_{\rm int}\) checked exactly; the mask equals \(V_*\); \(w_{\rm int}\ge0\) and \(w_{\rm int}=0\) on the holes.

Results (outputs `a2v2_verify_inside_out.txt`, `a2v2_verify_cross_out.txt`; one process, about 30 s each):

| | inside \(w\) | crossing \(f\) |
|---|---|---|
| \(\sum w_{\rm int}\) | \(17180790338\) | \(17178021817\) |
| excess (exact) | \(1509153/524288\) | \(249785/1048576\) |
| excess (decimal) | \(2.878480911255\) | \(0.238213539124\) |
| relative excess | \(1.7570998\cdot10^{-4}\) | \(1.4541176\cdot10^{-5}\) |
| families admissible on \((0,1)\) / at \(\theta=1\) / at \(\theta=0\), \(m\ge1\) | \(65528\) / \(130012\) / \(130012\) | \(76759328\) / \(76823812\) / \(76218528\) |
| interior vertices tested | \(7313\) | \(75351\) |
| violations | 0 | 0 |
| max \(\Phi\) over squares of side \(\ge1\) | \(-865589/1051117748224\approx-8.2349\cdot10^{-7}\), \(P=(72,64)\), \(\sigma=(+,+)\), \(m=1\), \(\theta^*=125365/501212\) | \(-24797/50385125376\approx-4.9215\cdot10^{-7}\), \(P=(55,64)\), \(\sigma=(-,-)\), \(m=1\), \(\theta^*=17600/48051\) |
| max \(\Phi\) at endpoints, side \(\ge1\) | \(-2^{-20}\) | \(-2^{-20}\) |
| squares of side \(<1\) (\(m=0\)) | \(\Phi=(c-1)\theta^2\), max \(c-1=-2^{-20}\) | same |
| run time | 30.0 s | 30.7 s |

So both certificates are valid, and the excesses match the paper (\(2.878480\ldots\), \(0.238213\ldots\)) exactly. The maxima and their locations coincide with those stated in §5.5(2). Note that the supremum of \(\Phi\) over all admissible squares is \(0\), approached by squares shrinking to a point (§1.2, finding B).

### 2.3 Further checks (my code)

- **Family counts under the other checkers' conventions** (`a2v2_counts.py`, output `a2v2_counts_out.txt`). With the hostile checker's crossing range (\(m\le127\), the \(\theta=1\) square meets the closed box \([0,128]^2\)) I get exactly its \(19869440\) families and \(17941848\) / \(18006332\) / \(17938732\) admissible. With the blind checker's range (\(m\le128\), the \(\theta=1\) square inside \([-129,257]^2\)) I get exactly its \(52288872 = 65528 + 835936 + 51387408\) (inside \(V_*\) / crossing a hole / leaving \([0,128]^2\)). The interior-vertex counts \(7313\) and \(75351\) do not depend on the range and agree. Both ranges cover the finite set of §2.1. The hostile checker's "\(64484\) at \(\theta=0\)" (inside) counts only families whose \(\theta=\frac12\) square lies in \(V_*\) (its loop over \(m\) stops when that square leaves \(V_*\)); every \(\theta=0\) square is the \(\theta=1\) square of the family with \(m-1\), so its coverage is complete. The number of all inside-admissible \(\theta=0\) squares with \(m\ge1\) is \(130012\).
- **Exact random squares, direct test of Lemma 5.6(a)** (`a2v2_random.py`, output `a2v2_random_out.txt`). Squares with rational corners (denominators \(8,\dots,1024\)) and non-integer sides, placed in edge and corner contact with the holes, at the outer boundary, through the holes and at random; admissibility decided exactly with fractions, \(\int_Q w\) computed exactly from cell overlaps. Inside: \(30000\) samples, \(11736\) admissible, \(8165\) of them without a vertex in \(\mathbb Z^2\). Crossing: \(30000\) samples, \(21189\) admissible, \(15801\) without a lattice vertex. No violation, and no admissible square has \(\Phi(Q)\) larger than the maximum of \(\Phi\) over the admissible lattice-vertex squares of the same side.
- **Mutation and unit tests of my verifier** (`a2v2_mutation.py`, output `a2v2_mutation_out.txt`; mutated copies written to `/tmp`). Inside, \(+1\) unit (\(2^{-20}\)) at cell \((72,64)\): exactly one violation, at the interior vertex of the family \(P=(72,64)\), \(\sigma=(+,+)\), \(m=1\), of size \(136835/1051117748224\approx1.3018\cdot10^{-7}\); \(+3\) units at \((73,65)\): valid (max \(-6.445\cdot10^{-7}\)); \(+2^{20}\) at \((0,0)\): 379 violations. Crossing, \(+1\) unit at \((56,63)\): two violations, both at interior vertices (max \(4.7517\cdot10^{-8}\)); \(+1\) unit at \((72,64)\): valid (\(-1.691\cdot10^{-7}\)). \(w\equiv1\) on \(V_*\): valid in both modes, max \(0\). These reproduce the hostile audit's mutation table (`audit_hostile_B.md` §3.4) with an independent program.
- **Cell statistics claimed in §5.5** (`a2v2_stats.py`, output `a2v2_stats_out.txt`), all exact: \(\max w=4913403/2^{20}=4.685786\); \(|w-1|\le0.02\) on \(7047\) cells, \(w<\frac12\) on \(450\), \(w>\frac32\) on \(332\); the 10 largest values of \(w\), and 36 of the 40 largest, lie on the lines through the holes (row \(j=63\), columns \(i=55,72\)), but only \(69\) of the \(332\) cells with \(w>\frac32\) do. \(161305/2^{18}=0.61533\le f\le698525/2^{19}=1.332331\) on \(V_*\); \(|f-1|\le0.02\) on \(12969\) cells; next to the holes \(f\in[0.9855,0.9940]\) on the four edge-neighbours of each hole and \(f\in[0.932,0.953]\) on the four diagonal neighbours. All \(524\) cells with a vertex on \(\partial V_*\) have \(w,f\le1-2^{-20}\). Mirror symmetry \(x_1\mapsto128-x_1\): median cell difference \(4\cdot10^{-4}\) (\(w\)) and \(3\cdot10^{-4}\) (\(f\)), maximum \(0.234\) and \(0.071\).

### 2.4 Reruns of the paper's exact checkers (copies in `/tmp`)

`code/` was copied to a fresh directory under `/tmp` (md5s of the two certificate files, `c07bf27255b91bdb29600939e0f7aef1` and `9c9bbc0744f1727c15418dadfee95192`, unchanged) and the three checkers were run there; outputs are in `code_audit2_v2/rerun_*_out.txt`.

| checker | run time | result |
|---|---|---|
| `verify_certificate.py` (with `certify_dual.py`) | 0.48 s (inside), 5.7 s (crossing), 0.36 s (\(V(96,12,1)\)) | all valid; identical to `v2_rerun_verify.txt`; \(V(96,12,1)\) margin \(603894075/2^{16}-9214=0.6923065\) |
| `exact_check.py` | 5.1 s (inside), 118.1 s (crossing) | valid, counts and maxima as in §2.2–2.3; identical to `v2_rerun_exact_check.txt`, and to `exact_inside_L128.txt`, `exact_cross_L128.txt` up to the file path and the run time |
| `blind_check.py` | 2.7 s | valid; identical to `v2_rerun_blind_check.txt`; the `blind_check_out.txt` it wrote in the `/tmp` copy is identical to the stored one |

All three agree with my verifier on \(\int w\), \(\int f\), the maxima, their locations and the interior-vertex counts.

### 2.5 Table 2 (lattice linear programs)

Table 2 is new in version 2 (version 1's Table 2 was the ball table, now Table 3). Every entry agrees with the stored logs: `twohole_scan_jsonl.txt` (19 runs), `twohole_runs_jsonl.txt` (\(L=256\)), and, for \((g,h,L)=(16,1,128)\), round 0 of `cg_L128_g16_h1_log.txt` (the same 32503-column lattice LP, excess \(3.50002\)), as `constructor_B.md` states. Entries reported as \(0\) have solver excess at most \(3.8\cdot10^{-5}\) cells. Spot check: from a `/tmp` copy of `run_twohole.py` and `fpl_diff_lp.py` (the dual dump redirected to the copy), \((80,12,1)\), \((96,16,1)\) and \((64,12,1)\) give \(0.2857339497\), \(0.7500137601\) and \(3.67\cdot10^{-7}\), bit-identical to the stored values (3.3 s, 5.9 s, 1.4 s; `rerun_twohole_out.txt`). The column-generation excesses quoted in §5.7 (\(2.8864\), \(0.2463\), \(0.6969\); \(V(80,12,1)\) about \(0\)) agree with the last rounds of the `cg*_log.txt` files. No theorem depends on Table 2.

### 2.6 The \(V(96,12,1)\) certificate of §5.7

§5.7 also states that rounding gave "an exact inside certificate for \(V(96,12,1)\) with excess \(603894075/2^{16}-9214=0.6923\), also in `code/`". In the record, only the construction's verifier has checked it. I therefore ran my verifier on it as well. The wrapper `a2v2_verify_L96.py` resets the square to side 96 and reads the holes, cells \((41,47)\) and \((54,47)\), from the file's mask; the output is in `a2v2_verify_L96_out.txt`, and the run took 12.6 s. The certificate is valid: 0 violations over \(33652808\) families (\(36856\) admissible on \((0,1)\), \(3741\) interior vertices). The excess is \(45371/65536=0.692306518555=603894075/2^{16}-9214\), and the maximum of \(\Phi\) over squares of side \(\ge1\) is \(-386159/1099511627776\), at \(P=(42,47)\), \(\sigma=(+,+)\), \(m=1\).

## 3. Claims versus the record

The record consists of `targets/uncentered-maximal-dimension/AUDIT.md` (the second-pass entry and the coordinator's verdict), `constructor_B.md`, `audit_hostile_B.md` and `blind_reconstruction_B.md`.

- **Abstract.** Every new claim matches the record:
  - the fractional version is false;
  - an exact integer certificate is checked by three independently written programs;
  - every cover by cubes not contained in \(\operatorname{int}V\) has mass at least \((1+1.45\cdot10^{-5})|V|\), from the crossing certificate (relative excess \(1.45412\cdot10^{-5}\));
  - the example extends to every \(n\ge2\) and to a polycube ball in \(\mathbb R^3\);
  - the level-set inequality fails, and so does the restricted inequality for every \(t\le\frac34\);
  - "The conjectured sharp value is not refuted, but this route to it is closed";
  - the covering constant \(2^{n/2}\) and the bound \(\frac p{(p-1)2^{n/2}}\), which is non-trivial in the plane for \(p<2\).

  The rest of the abstract is unchanged from version 1.
- **Theorems C and D** agree with the record (the summary table of `audit_hostile_B.md`):
  - B5 is C(a), and the crossing certificate of its §3.5 is C(b);
  - B6 and B7 (products, slicing, the polycube ball) are C(c);
  - B8 and B10 are C(d);
  - B11 is C(e), and B12 is Theorem D.

  The quantitative additions that are not in the record carry ‡:
  - the threshold \(4.85\cdot10^{-6}\) for \(S_*\);
  - the quantitative second half of C(d);
  - \(C_n(\lambda)\le(1-9\cdot10^{-6})/\lambda\).

  I checked their proofs (§1.1). D(d) correctly carries †: it is not among the blind reconstruction's statements (R6 of `blind_statements_B.md`), and the hostile audit checked it (B12).
- **Novelty labels.** These agree with the record and the coordinator's verdict, with the single exception of Lemma 5.6 (F5):
  - Theorems C and D are "new as far as we can tell";
  - Theorem D "may be folklore, but every source we found states the constant \(2^n\)";
  - the restricted inequality with constant 1 "was not found in the literature";
  - \(C_1(\lambda)=1/\lambda\) is known in substance.
- **§1.4 description of the second pass.** It matches the record: no fatal or serious error, ten minor items, six incorporated (m1, m2, m5, m8, m9, m10), and four not needed (m3, m4, m6, m7). There are two exceptions. The sentence "the novelty labels above" is accurate only after F5. The description of the tests at line 418 is inaccurate (F3).
- **"Sharp value not refuted."** This is stated in the abstract, after Theorem C (line 136) and in open problem 2. Nothing claims more.
- **Version 1's "(FPL) open".** It has been replaced everywhere. The remaining "open" statements are correct (§1.1, last item), and Remark 9.1 now conditions on the sharp value, not on (FPL).
- **Open problems.** Problem 1.3 and items 1 and 2 are correct; the bounds \(1+1.454\cdot10^{-5}\le C^{\rm cov}_n\le2^{n/2}\) and \(1+1.454\cdot10^{-5}\le\kappa(V_*)/|V_*|\le1+6.105\cdot10^{-5}\) are proved. In item 3, the range needs F6, and the bound \((1-9\cdot10^{-6})/\lambda\) agrees with Theorem C(e). Problem 10.1 is correct.

## 4. The writer's four flagged items

**(1) m3, m4, m6, m7 not applied; B1, B7, B9 replaced. Ruling: correct, and nothing relies on them.**
- B1, the compactness lemma (cubes that leave \(V\) are useless as \(\eta\to0\)), is not needed. Theorem C(a) is stated only for covers by squares in \(V_*\) that meet \(\partial V_*\). Every \((\mathrm{FPL})\) statement comes from the explicit crossing certificate, through Lemma 5.2, and through Lemma 5.4 for products.
- B7, the slicing of measure partitions, is replaced by Lemma 5.4, which slices certificates.
- B9, the existence of crossing certificates by duality, is not needed because the certificates are explicit. Remark 4.2 says that strong duality is not used.

I found no other use of these arguments in `main.tex`. For the applied items:
- m1: Remark 5.5; the numbers were rechecked.
- m2: Lemma 5.2, now stated for measures; correct.
- m5: Lemma 5.6(b) on the cells met. It is applied, but the new sentence is inaccurate (F1).
- m8: Lemma 5.3(b); correct.
- m9: Remark 4.1 and the paragraph after Theorem D (comparisons with [IJN17], [Le26] and [Zb21]); correct.
- m10: the labels. It is applied except for the finite reduction (F5).

**(2) Finite reduction: "known in substance" or, as m10 says, "new in this form"? Ruling: follow the record (F5).** m10's fix labels B3, the vertex reduction that is now Lemma 5.6, "new in this form; routine methods" (`audit_hostile_B.md`, m10 and the §5 table). The coordinator's verdict calls only the duality lemmas known in substance. Maximizing a separately affine function at vertices is standard. But I found no source that states the reduction for squares that touch the boundary of a voxel set or cross it, and the paper cites none. Moreover, line 204 says that the novelty labels of the audit are incorporated, which is true only after F5. If the writer has a source, the alternative is to keep "known in substance" and cite it.

**(3) The ‡, † and ∗ markers. Ruling: defined, used consistently, and in agreement with the record.** Line 204 defines them: † means checked by the hostile audit of the relevant pass only, ∗ by its blind reconstruction only, ‡ new in this write-up, and unmarked means checked by both. Second-pass uses that I checked:
- ‡ on C(c) (the threshold for \(S_*\)), on C(d) (the quantitative half) and on C(e) (\((1-9\cdot10^{-6})/\lambda\)). These are not in the record: the record has the polycube ball only qualitatively (`constructor_B.md`, `audit_hostile_B.md` line 101) and gives no threshold.
- † on D(d): hostile audit only, as noted in §3.
- † on Trotter's set with covers of mass \(|V|+\varepsilon^2\) (line 321): this is from the first-pass hostile audit (`audit_hostile_A.md`, "excess mass only \(\varepsilon^2\)").
- ‡ on the cover of \(V_*\) of mass \(|V_*|+1\) (line 321). The construction mentions it only as a conditional consistency remark (`constructor_B.md` §3: "conditional on Trotter Thm 2 applying to a square with one square hole"), and neither audit checked it, so ‡ is the right marker. I checked it (§1.1).
- † on Remark 5.5 (m1); ∗ on the argument for squares of side \(<1\) (line 418; `blind_reconstruction_B.md`, "524 cells … \(w\le1-2^{-20}\)"); † on the mutation tests (line 418; their description needs F3); ‡ on the new threshold of Remark 9.1.
- The threshold \(1/W=0.75056\) is unmarked, which is correct: it appears in both second-pass reports (`audit_hostile_B.md` line 240; `blind_reconstruction_B.md`, R5).

The first-pass markers are unchanged from version 1.

**(4) Table 2. Ruling: new in version 2, evidence only, and no statement depends on it.** Version 1's Table 2 was the ball table, which is now Table 3. The caption says "evidence only". Theorem C uses only the two certificates, and Table 2 is mentioned only in §5.7. Every entry traces to the stored logs, and the spot check is bit-identical (§2.5).

## 5. Literature and attribution

- **Lerner [Le26].** I read arXiv:2601.19272. The paper represents Lerner correctly:
  - his definition of \(C_n(\lambda)\), which is the paper's (1.2);
  - his statement that the only classical lower bound, implicit in Stein, is \(C_n(\lambda)\ge1/(2^n\lambda)\);
  - his Theorem 1.1, \(C_n(\lambda)\ge1+\frac{1-\lambda}{B_n\lambda}\), where \(B_n\) comes from the covering lemma of Mateu, Mattila, Nicolau and Orobitg, which rests on the Besicovitch covering theorem.

  This holds for lines 82, 150 and 301 and for Remark 4.1. The bibliographic data, Bull. London Math. Soc. 58 (2026), no. 6, e70419, and arXiv:2601.19272 (line 668), are correct.
- **Trotter [Tr85] and Bennett–Sharpley [BS79].** The statements of Trotter's Theorems 2, 3 and 6, and of the Bennett–Sharpley problem in his §4, agree with the record and with the version-1 audits, which read Trotter's paper (pp. 304–322). The bibliography is unchanged from version 1.
- **Version-1 attribution fixes.** All are preserved: the credits for Theorem A, Lemma 2.2, Theorem B (the reduction is credited to the Bennett–Sharpley problem and Trotter), Theorem E(a) (Renaud; Bergh, Burenkov and Persson) and Theorem G(a), and the references to [N24], [Zb21] and [KLS].
- **Searches.** I searched the web for fractional, linear-programming and approximate versions of the Bennett–Sharpley tiling problem, boundary-touching tilings, the rising sun lemma in higher dimensions, and level-set and reverse weak-type inequalities for uncentered maximal functions. Nothing I found anticipates Theorem C or the \(2^{n/2}\) covering lemma. One related, uncited work: A. Spillner, *Minimum boundary touching tilings of polyominoes*, Math. Logic Quarterly 52 (2006), no. 1, 29–36. It gives algorithms for boundary-touching tilings of simply connected polyominoes, with few squares (optional, S5).

## 6. Build and formalities

- **Build.** The md5s of `main.tex` and `main.pdf` were rechecked immediately before the build and were unchanged. `main.tex` needs no other input file: it has no `\input`, no included graphics and no external bibliography. I copied it alone into a fresh directory under `/tmp` and ran four compiler passes with `-interaction=nonstopmode -halt-on-error`. All four exit with status 0. The final log has no warnings, no undefined or multiply defined references, no rerun request and no overfull boxes. There is one underfull \vbox (badness 10000), reported while page 5 is shipped out. I rendered page 5 and saw no visible defect. The PDF has **20 pages**, and its extracted text is identical to that of the working-tree `main.pdf`. It contains no "??". A copy with all required fixes applied also builds cleanly, with 20 pages (§ Required fixes).
- **Author.** The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 47), and the Author field of the PDF metadata is exactly "Curated by Paata Ivanisvili", in both the rebuilt and the working-tree PDF.
- **Acknowledgment.** It is exactly "This work was done with Grok Bot and Cursor agents." (line 650; the same in the PDF text). These two names occur nowhere else in `main.tex`, the PDF text or `code/`.
- **Other names, e-mails, affiliations.** There are no company or AI-product names, no e-mail addresses and no affiliations in the PDF text, `main.tex` or `code/` (the "@" in `main.tex` is in table column specifications). §11 (line 634) names the programming language, two numerical libraries and the linear-programming solver used for the computations, and `code/` imports them. Version 1 did the same, and both version-1 audits passed it. Whether these count as "tool names" is for the coordinator (S11 gives neutral wording).
- **This audit's files.** My report and code name no company, AI product or software tool and contain no e-mail address. The only exception is the verbatim acknowledgment above; the code has the unavoidable import lines of a numerical library.

## Required fixes

Each fix gives the exact text to replace in `main.tex` (version 2, md5 `d14b82cdc8ad0a9afdf3181d1fb3ec11`). `code_audit2_v2/a2v2_fixes_check.py` contains the same pairs and confirmed the following (output `a2v2_fixes_check_out.txt`):
- each of the eleven old strings occurs exactly once, on the stated line, and none of the new strings occurs;
- a copy with all fixes applied, written to a fresh `/tmp` directory and built there with four passes, gives 20 pages, no warnings, no undefined references, no overfull or underfull boxes and no "??".

### F1. Lemma 5.6(b): which cells decide admissibility (lines 394, 399)

Problem: Finding A (§1.2). The sentence on admissibility is false for the inside class at \(\theta=0\); for example, take \(P=(54,63)\), \(\sigma=(+,+)\), \(m=1\). The replacement lists the open cells as well and keeps the correct conclusion. The last sentence of the proof of (b) is adjusted to match. No program and no other statement changes.

Line 394, replace
```latex
Whether $Q_\theta\in\mathcal A$ depends only on which of the closed cells met by $Q_\theta$ are cells of $V$. For $0\le\theta<1$ these are the $(m+2)^2$ cells with indices $i,j\in\{-1,0,\dots,m\}$; for $\theta=1$ the indices run over $\{-1,\dots,m+1\}$. In particular, membership in $\mathcal A$ is the same for all $\theta\in(0,1)$.
```
with
```latex
Whether $Q_\theta\in\mathcal A$ depends only on which of the closed cells and which of the open cells met by $Q_\theta$ are cells of $V$. The closed cells met by $Q_\theta$ have indices $i,j\in\{-1,0,\dots,m\}$ for $0\le\theta<1$ and $i,j\in\{-1,\dots,m+1\}$ for $\theta=1$; the open cells met by $Q_\theta$ have indices $i,j\in\{0,\dots,m-1\}$ for $\theta=0$ and $i,j\in\{0,\dots,m\}$ for $0<\theta\le1$. In particular, membership in $\mathcal A$ is the same for all $\theta\in(0,1)$; for $\mathcal A=\cQ(V)$ only the closed cells matter, and membership is the same for all $\theta\in[0,1)$.
```

Line 399, replace
```latex
The closed cells met by $Q_\theta$ are those listed, and the open cells met by $Q_\theta$ are among them.
```
with
```latex
The closed and the open cells met by $Q_\theta$ are those listed.
```

### F2. §5.5 (2), (3): range of the stated maxima (lines 415, 416)

Problem: Finding B (§1.2). The supremum of \(\Phi\) over \(\mathcal A\) is \(0\), approached by small squares at \(\partial V_*\). The stated values are the maxima over squares of side at least \(1\).

Line 415, replace
```latex
no violation; the largest value of $\Phi$ is $-865589/1051117748224\approx-8.23\cdot10^{-7}$
```
with
```latex
no violation; over squares of side at least $1$ the largest value of $\Phi$ is $-865589/1051117748224\approx-8.23\cdot10^{-7}$
```

Line 415, replace
```latex
no violation; the largest value is $-24797/50385125376\approx-4.92\cdot10^{-7}$
```
with
```latex
no violation; over squares of side at least $1$ the largest value is $-24797/50385125376\approx-4.92\cdot10^{-7}$
```

Line 416, replace
```latex
by category, the largest values of $\Phi$ are $-4.92\cdot10^{-7}$, $-2^{-18}$ and $-2^{-20}$.
```
with
```latex
by category, the largest values of $\Phi$ over squares of side at least $1$ are $-4.92\cdot10^{-7}$, $-2^{-18}$ and $-2^{-20}$.
```

### F3. §5.5: description of the mutation and random tests (line 418)

Problem: Finding C (§1.2). The mutation tests were run on the hostile audit's checker and on the construction's verifier. A mutation adds multiples of \(2^{-20}\); \(1.3\cdot10^{-7}\) is the size of the resulting violation. The construction and the hostile audit tested random squares in floating point; the hostile audit and the blind reconstruction (inside squares only) tested them in exact arithmetic. There are two verification passes, not three. The remark about one rounding unit refers to the maxima over squares of side \(\ge1\).

Line 418, replace
```latex
The hostile audit also ran unit tests and mutation tests: both independent checkers detect perturbations of a single cell value, including one of size $1.3\cdot10^{-7}$ that is visible only at an interior vertex \auditonly. Random squares with real and with rational corners, tested in floating point and in exact arithmetic by all three passes, gave no violation; the tightest squares lie about one rounding unit $2^{-20}$ below the bound.
```
with
```latex
The hostile audit also ran unit tests of its checker, and mutation tests of its checker and of the verifier of the construction: each mutation adds a multiple of $2^{-20}$ to a single cell value, and both programs detect every resulting violation, including one of size $1.3\cdot10^{-7}$ that is visible only at an interior vertex \auditonly. Random squares not restricted to lattice vertices gave no violation: with real corners in floating point (construction and hostile audit), and with rational corners in exact arithmetic (hostile audit, and the blind reconstruction for inside squares). Over squares of side at least $1$ the largest values of $\Phi$, $-8.23\cdot10^{-7}$ and $-4.92\cdot10^{-7}$, lie within one rounding unit $2^{-20}\approx9.54\cdot10^{-7}$ of the bound.
```

### F4. Best constant of the restricted inequality (line 150)

Problem: Finding D (§1.2). For the second inequality of Theorem D(b), the paper proves only that the best constant is at least \(1/(1-9\cdot10^{-6})\). Alternative: keep the sentence and add the limit argument of S1.

Line 150, replace
```latex
by Theorem~\ref{thmCE}, for $n\ge2$ the best constants in (a) and (b) are at least $1+1.454\cdot10^{-5}$.
```
with
```latex
by Theorem~\ref{thmCE}(c),(d), for $n\ge2$ the best constants in (a) and in the first inequality of (b) are at least $1+1.454\cdot10^{-5}$, and by the proof of Theorem~\ref{thmCE}(e) the best constant in the second inequality of (b) is at least $1/(1-9\cdot10^{-6})$.
```

### F5. Novelty label of the finite reduction (writer's flagged item 2) (line 202)

Problem: The record labels the vertex reduction (B3, now Lemma 5.6) "new in this form; routine methods" (m10 and the novelty table of `audit_hostile_B.md`). The coordinator calls only the duality lemmas known in substance, and line 204 says that the audit's novelty labels are incorporated. Keep "known in substance" only if a source can be cited.

Line 202, replace
```latex
In its proof, weak duality (Lemma~\ref{lem:duality}), the passage from a certificate to a failure of the level-set inequality (Lemma~\ref{lem:lsa}) and the finite reduction (Lemma~\ref{lem:finite}) are known in substance; the slicing of certificates (Lemma~\ref{lem:slicing}) uses routine methods and is new in this form.
```
with
```latex
In its proof, weak duality (Lemma~\ref{lem:duality}) and the passage from a certificate to a failure of the level-set inequality (Lemma~\ref{lem:lsa}) are known in substance; the finite reduction (Lemma~\ref{lem:finite}) and the slicing of certificates (Lemma~\ref{lem:slicing}) use routine methods and are new in this form.
```

### F6. Open problem 3: the open range (line 622)

Problem: Finding E (§1.2). The proof of Theorem C(e) covers \(t\le2^{19}/698525=0.750564\ldots\) (line 441). The stated range \((0.7506,1)\) leaves out \((0.750564\ldots,0.7506]\).

Line 622, replace
```latex
Does $|\{M_\cube\one_E>t\}|\ge|E|/t$ hold in the plane for $t\in(0.7506,1)$?
```
with
```latex
Does $|\{M_\cube\one_E>t\}|\ge|E|/t$ hold in the plane for $t\in(2^{19}/698525,1)$? For $t\le2^{19}/698525=0.75056\ldots$ it fails, by the proof of Theorem~\ref{thmCE}(e).
```

### F7. Proof of Theorem C(c): \(L\) must be an integer (line 423)

Problem: Finding F (§1.2). Lemma 5.4 requires \(S\) to be a voxel set. The replacement also states that the case \(n=2\) is part (b).

Line 423, replace
```latex
For $n\ge3$, $k=n-2$ and $L>256$, take
```
with
```latex
For $n=2$ the first statement of (c) is (b). For $n\ge3$, $k=n-2$ and an integer $L>256$, take
```

### F8. Wrong cross-reference (line 493)

Problem: Finding G (§1.2). For sets, the global and the local failure are Theorem C(e); Theorem C(d) concerns continuous functions and the global problem only.

Line 493, replace
```latex
for other sets it fails, globally and locally, by Theorem~\ref{thmCE}(d),(e).
```
with
```latex
for other sets it fails, globally and locally, by Theorem~\ref{thmCE}(e).
```

## Optional suggestions

Every old string below occurs exactly once in `main.tex`. I applied S1–S10 together on top of F1–F8 (S3 with `\gamma`) in a scratch copy under `/tmp`, and it also builds cleanly with 20 pages.

**S1. Strengthen instead of weakening (alternative to F4; line 441).** In the proof of Theorem C(e) the parameters \(\kappa\) and \(D_0\) can be sent to \(0\). For every choice, \(|\{M\mathbf 1_E>t\}|\le|V_*|\) and \(|E|\ge t(1-\kappa)(\int f-522(D_0+\varepsilon)W)\). Replace
```latex
The same construction works for $t\le1/W=0.75056$.
```
with
```latex
The same construction works for $t\le1/W=0.75056$. Letting $\kappa\to0$ and $D_0\to0$, with $\eps\le t\kappa D_0/24$, gives sets $E$ for which $t|\{M\one_E>t\}|/|E|$ is arbitrarily close to $|V_*|/\int f=(1+1.4541\cdot10^{-5})^{-1}$.
```
With the product step, this holds in every dimension \(n\ge2\). The best constant of the restricted inequality is then at least \(\int f/|V_*|>1+1.454\cdot10^{-5}\), so line 150 can stay as written, with "by Theorem C" replaced by "by Theorem C and the proof of C(e)". The ‡ bound in C(e) and in open problem 3 could also be improved to \((1-1.454\cdot10^{-5})/\lambda\). If S3 is applied, use the new letter in place of \(\kappa\).

**S2. Remark 5.5 (line 381).** Make \(L\) an integer, and state the equivalence. Replace
```latex
For $S=V\times[0,L]^k$, $A=(0,L)^k$ and $Y=[D,L-D]^k$, $L>2D$,
```
with
```latex
For an integer $L>2D$, $S=V\times[0,L]^k$, $A=(0,L)^k$ and $Y=[D,L-D]^k$,
```
and replace
```latex
exceeds $|S|=L^k|V|$ only if
```
with
```latex
exceeds $|S|=L^k|V|$ if and only if
```

**S3. The letter \(\kappa\) (lines 427, 429, 433, 439).** \(\kappa\) denotes three different things: the cover infimum \(\kappa(V)\) (lines 321, 323, 620), the constant \(10^{-6}\) in the proof of Theorem C(e), and \(\kappa_n(\lambda)\) in Theorem G. Replace all 11 occurrences of `\kappa` on lines 427, 429, 433 and 439 by `\gamma`, which the paper does not use.

**S4. Line 410.** Replace
```latex
and about $0.99$ on the cells next to the holes
```
with
```latex
and between $0.985$ and $0.995$ on the cells that share an edge with a hole (between $0.93$ and $0.96$ on those that meet a hole only at a corner)
```
The values are \(0.9855\)–\(0.9940\) on the edge neighbours and \(0.932\)–\(0.953\) on the diagonal neighbours (`a2v2_stats_out.txt`).

**S5. An optional citation (line 202 and the bibliography).** Replace
```latex
(exact boundary-touching tilings are the Bennett--Sharpley problem recorded in \cite[\S4]{Tr85})
```
with
```latex
(exact boundary-touching tilings are the Bennett--Sharpley problem recorded in \cite[\S4]{Tr85}; for minimum boundary-touching tilings of simply connected polyominoes see \cite{Sp06})
```
and insert before `\bibitem[Tr85]{Tr85}`:
```latex
\bibitem[Sp06]{Sp06} A.~Spillner, \emph{Minimum boundary touching tilings of polyominoes}, Math. Logic Quart. \textbf{52} (2006), 29--36.
```

**S6. The status of the computations (line 204).** Theorem C rests on exact computations, and the abstract and §5.5 say so; the global sentence could say it too. Replace
```latex
Numerical statements are evidence only.
```
with
```latex
Numerical statements are evidence only, except the exact integer checks of the two certificates (Section~\ref{sec:certificates}), on which the proof of Theorem~\ref{thmCE} rests.
```

**S7. The count 64484 (line 415).** Replace
```latex
and $64484$ at $\theta=0$
```
with
```latex
and $64484$ at $\theta=0$ among the families whose squares for $\theta\in(0,1)$ lie in $V_*$
```
There are \(130012\) inside-admissible squares at \(\theta=0\) with \(m\ge1\) in all. The others are \(\theta=1\) squares of the family with \(m-1\), so the hostile checker's coverage is complete (§2.3).

**S8. "Nearly symmetric" (line 412).** Replace
```latex
Both are nearly symmetric under $x_1\mapsto128-x_1$.
```
with
```latex
Both are nearly symmetric under $x_1\mapsto128-x_1$: the median difference between mirror cells is below $5\cdot10^{-4}$, and the largest is $0.234$ for $w$ and $0.071$ for $f$.
```

**S9. "A matter of scale" (line 452).** This is an interpretation: Table 2 also shows positive lattice excess with continuum excess about \(0\). Replace
```latex
and Theorem~\ref{thmCE} shows that this was a matter of scale (Table~\ref{tab:twohole}).
```
with
```latex
and Theorem~\ref{thmCE} and Table~\ref{tab:twohole} show that larger sets behave differently.
```

**S10. Table 2 caption (line 489).** Replace
```latex
minus $|V|$ (floating-point solver output, evidence only).}
```
with
```latex
minus $|V|$ (floating-point solver output, evidence only; the entries $0$ are below $4\cdot10^{-5}$).}
```

**S11. Software names in §11 (line 634).** Apply this only if the coordinator rules that software names count as tool names. Replace the parenthesis after "as text files", which begins "single-threaded runs at low priority;", by
```latex
(single-threaded runs at low priority; standard numerical libraries, and a standard solver for the linear and integer programs)
```

## Files in `code_audit2_v2/`

- `a2v2_verify.py`: the independent exact verifier of §2.2 (arguments: certificate file, `inside` or `cross`). Outputs: `a2v2_verify_inside_out.txt`, `a2v2_verify_cross_out.txt`.
- `a2v2_verify_L96.py`: the same verifier for the \(V(96,12,1)\) certificate (§2.6). Output: `a2v2_verify_L96_out.txt`.
- `a2v2_counts.py`: family counts under the hostile and blind checkers' conventions (§2.3). Output: `a2v2_counts_out.txt`.
- `a2v2_random.py`: exact random squares with rational corners (arguments: mode, number of samples, seed; run with \(30000\) samples and seeds 11 and 12). Output: `a2v2_random_out.txt`.
- `a2v2_mutation.py`: mutation and unit tests of my verifier, with the mutated copies written under `/tmp`. Output: `a2v2_mutation_out.txt`.
- `a2v2_stats.py`: the cell statistics claimed in §5.5. Output: `a2v2_stats_out.txt`.
- `a2v2_fixes_check.py`: the required fixes as old/new pairs, the uniqueness check, and a fixed copy written to `/tmp`. Output: `a2v2_fixes_check_out.txt`.
- `rerun_verify_certificate_out.txt`, `rerun_exact_check_out.txt`, `rerun_blind_check_out.txt`, `rerun_twohole_out.txt`: outputs of the paper's code, rerun from copies in `/tmp` (§2.4–2.5).

## Confirmation round (version 2, revision 1)

### Verdict: FAIL (one marker to correct)

All eight of my required fixes are applied correctly. F3–F8 are verbatim. F1 is merged with the other audit's F8, and F2 with the other audit's F3; both merges are equivalent to my texts. The other audit's fixes and the applied suggestions introduce no mathematical or numerical error, and I rechecked every new number exactly. The fresh build is clean and the formalities are in order.

One new error was introduced. The new sentence on the supremum of \(\Phi\) (line 418) carries the marker ‡, which the paper's legend (line 204) defines as "new in this write-up". But the second pass's blind reconstruction states and checks exactly this statement, and the hostile audit does not. By the same legend the marker must therefore be ∗. The fix is a one-macro change (R1 in C.7). I tested that it applies uniquely and that the copy builds cleanly at 20 pages. **With R1 applied, my verdict is PASS.**

### C.1 Files checked

- **`main.tex`:** md5 `e354fdc7669151708dfc4f93cdf39143`, 686 lines, identical to the file in commit `aee23b5f`. Against the audited version 2 (the file at commit `52f3a58d`, md5 `d14b82cdc8ad0a9afdf3181d1fb3ec11`), 32 lines differ, in 30 hunks. Every changed line corresponds to a row of the fix table in `STATUS.md`, and all other lines are identical. The writer worked from my report at md5 `783d200a17031f6d14a99704dccd950a`, which is its final first-round version.
- **`main.pdf` (working tree):** md5 `967bce901bc7c595017bb08ac63d57a9`, 20 pages, with Author field "Curated by Paata Ivanisvili" in the PDF metadata. For information: the PDF stored in commit `aee23b5f` is a different file (md5 `023a17b6922abe35f8f6ea74c6e34775`), so the revision-1 PDF exists only in the working tree.
- **Certificate files:** unchanged (md5 `c07bf27255b91bdb29600939e0f7aef1` and `9c9bbc0744f1727c15418dadfee95192`). My first-round exact verification (§2) therefore still applies, and no number in §5.5 that depends on the data has changed.

### C.2 My required fixes F1–F8

| Fix | Place | Status |
|---|---|---|
| F1 | Lemma 5.6(b), l. 394, and its proof, l. 399 | Applied, merged with the other audit's F8 (details below). Correct. The proof sentence is my F1b verbatim. |
| F2 | §5.5 items (2) and (3), ll. 415–416 | Applied at all three places. The paper reads "over the squares of side at least \(1\)" where my text had "over squares"; this is the only difference. |
| F3 | l. 418 | Applied verbatim. |
| F4 | l. 150 | Applied verbatim, in the weakened form of the ruling. |
| F5 | l. 202 | Applied verbatim. |
| F6 | l. 622 | Applied verbatim. It is followed by the other audit's bounds for \(C_n(\lambda)\), now with their two sources (see C.3). |
| F7 | l. 423 | Applied verbatim. |
| F8 | l. 493 | Applied verbatim. |

The merged F1 text states the following:

- the closed cells met by \(Q_\theta\) are the \((m+2)^2\) cells with indices \(-1,\dots,m\) for \(0\le\theta<1\), and those with indices \(-1,\dots,m+1\) for \(\theta=1\);
- the open cells met have indices \(0,\dots,m-1\) for \(\theta=0\), and \(0,\dots,m\) for \(0<\theta\le1\);
- membership is constant on \((0,1)\), and for \(\mathcal A=\mathcal Q(V)\) it is constant on \([0,1)\).

This is my F1 together with the other audit's count \((m+2)^2\), which is right: there are \(m+2\) indices in each coordinate.

### C.3 The other audit's fixes and the merged edits

No error is introduced.

- **Its F1 (line 150)** is merged with my F4, and my text is used.
- **Its F2 (Remark 5.5, l. 381).** "If and only if" is right, as dividing by \(L^k|V|\) shows. "This sufficient condition reads" correctly labels the Bernoulli thresholds. The merge with my S2 ("For an integer \(L>2D\)") reads correctly.
- **Its F3 (inside counts, l. 415).** I checked each part:
  - \(130012=4\cdot32503\). Each of the \(32503\) inside-admissible lattice squares of integer side is the square \(Q_1\) of exactly four families, one for each vertex.
  - \(64484=65528-1044\). Here \(1044\) is the number of pairs (cell of \(V_*\), vertex of that cell on \(\partial V_*\)): \(1020\) on the outer boundary and \(12\) for each hole (my script). These pairs are exactly the families with \(m=0\) that are admissible on \((0,1)\).
  - For \(m\ge1\), admissibility on \((0,1)\) implies admissibility of \(Q_0\), since \(Q_0\subset Q_\theta\) and the closed cells met are the same. The hostile checker reaches \(\theta=0\) only for families whose half-way square lies in \(V_*\). So "the \(64484\) families with \(m\ge1\) among the former are also tested at \(\theta=0\)" is exact.
  - "Every other admissible \(Q_0\) is the square \(Q_1\) of the family \(m-1\)" holds because \([0,m]^2\) is the \(\theta=1\) square of \((P,\sigma,m-1)\).
- **Its F4 (open problem 2, l. 621)** agrees with line 82 and Remark 4.1:
  - Line 82 cites the centered inequality for \(n=1,2\) and for \(p\) close to \(1\) in every dimension.
  - Since \(B(n)\ge2^n\), the gain in the bound of [IJN] is at most \(1/((p-1)2^n)\).
  - Theorem D(c) is non-trivial exactly for \(p<2^{n/2}/(2^{n/2}-1)\).
- **Its F5 (open problem 3, l. 622)** is merged with my F6:
  - The lower bound \(\max\{1/(2^{n/2}\lambda),\,1+\frac{1-\lambda}{B_n\lambda}\}\) is Theorem D(d) together with Lerner's bound as quoted at line 150, and the two sources are now named.
  - The upper bound \((1-9\cdot10^{-6})/\lambda\) for \(\lambda\le\frac34\) is Theorem C(e).
- **Its F6 (line 202)** is identical to my F5.
- **Its F7 (abstract, l. 53).** "The one-dimensional value" is defined earlier in the abstract, and the sentence agrees with line 136.
- **Its F8** is merged into F1 (C.2).

### C.4 The writer's flagged points

1. **The new sentence on the supremum of \(\Phi\) (l. 418).** The statement is correct:
   - Every certificate has \(\Phi\le0\) on its class.
   - Squares of side \(s\) inside a cell \(c\) that touch \(\partial V_*\) have \(\Phi=(w_c-1)s^2\to0\).
   - For inside squares, along any sequence with \(\Phi\to0\) the sides tend to \(0\) while the squares meet \(\partial V_*\). Indeed, the maximum over squares of side at least \(s_0>0\) is negative: it is \(-8.23\cdot10^{-7}\) for side at least \(1\), and at most \(-2^{-20}s_0^2\) for sides in \([s_0,1)\), by Lemma 5.6 and the bound on the boundary cells.

   The marker is wrong. The blind reconstruction has the statement in `blind_reconstruction_B.md`:
   - lines 87–88 (inside certificate): "The supremum 0 is approached only by squares shrinking to a point";
   - lines 184–185: "For both stored certificates the overall supremum over admissible squares is 0 and is not attained by any nondegenerate square", with its reasons (the boundary-cell bound and the maxima over side at least \(1\)).

   The hostile audit does not state it. Its note i3 only says that a value \(0\) in the construction's output comes from the degenerate square. By the legend of line 204, the marker must be ∗, which is required change R1.
2. **"Both certificates are at most \(1-2^{-20}\)" on the cells with a vertex on \(\partial V_*\).** Correct. All \(524\) such cells have value at most \(1048575/2^{20}\) for both certificates (`a2v2r1_checks_out.txt`). The blind reconstruction states it for both certificates (lines 87 and 106), and the hostile audit does not, so ∗ is right. It also settles the squares of side less than \(1\) in both classes. By Lemma 5.6 these reduce to the families with \(m=0\), which have \(\Phi=(c-1)\theta^2\). Here \(c\) is either the value on a cell having the vertex \(P\in\partial V_*\), or \(0\).
3. **The merged Lemma 5.6(b).** Correct (C.2).
4. **The labels of the three crossing counts in §5.5(2).** Correct. "\(17941848\) admissible for \(\theta\in(0,1)\), \(18006332\) at \(\theta=1\) and \(17938732\) at \(\theta=0\) with \(m\ge1\)" matches the hostile checker's three counters: the half-way test for \((0,1)\), the \(\theta=1\) test, and the \(\theta=0\) test, which that checker runs only for \(m\ge1\). It also matches my independent counts on the same range (\(m\le127\), with \(Q_1\) meeting the closed box \([0,128]^2\)), where \(\theta=0\) is counted only for \(m\ge1\) (`a2v2_counts_out.txt`).
5. **The renames.**
   - \(\gamma\) replaces \(\kappa\) at all \(11\) places in the proof of Theorem C(e) (ll. 427–439). No \(\kappa\) remains there, and \(\gamma\) is used nowhere else; \(\kappa\) now denotes only \(\kappa(V)\) and \(\kappa_n(\lambda)\).
   - In Lemma 5.3(b) the mollified function is \(g\) throughout the statement and the proof. The step \(\int g=\int w\) is used implicitly and is right.
   - The added sentence in the proof of Theorem C(d), "the function \(g=w*\varphi_\varepsilon\) has the required property", is correct. For \(C\ge1\), the choice of \(\varepsilon\) gives \(|V_\varepsilon|<\int w\), and then \(\int_{\{Mg>1\}}g>C|\{Mg>1\}|\ge|\{Mg>1\}|>0\). Smaller \(C\) follow from \(C=1\). See the optional O1 in C.8, which makes this explicit; the point was already present in version 2.
6. **Remark 4.2 (l. 305).** Correct. Theorem B(i) is stated for continuous compactly supported \(f\), so the violation comes from \(g=w*\varphi_\varepsilon\) of Lemma 5.3(b): since \(|V_\varepsilon|\downarrow|V|\) and \(\int w>C|V|\), for small \(\varepsilon\) we get \(\int_{\{Mg>1\}}g\ge\frac{\int w}{|V_\varepsilon|}|\{Mg>1\}|>C|\{Mg>1\}|\) with \(|\{Mg>1\}|>0\). Lemma 5.3(a) alone gives the same inequality for \(w\) itself, which is not in the class of (i). The remark cites the whole of Lemma 5.3, which is right. The fix table's "via Lemma 5.3(a)" is incomplete, but the paper's text is not.
7. **Line 150 and open problems 2 and 3.** Correct (C.2 and C.3).

### C.5 Applied suggestions

None of them changes the meaning wrongly. I checked every new number exactly (`a2v2r1_checks.py`):

- **l. 410.** The crossing certificate has values \(0.9855\)–\(0.9940\) on the cells that share an edge with a hole, and \(0.9323\)–\(0.9523\) on those that share only a vertex. These lie inside the stated ranges \([0.985,0.995]\) and \([0.93,0.96]\).
- **l. 412.** Over the \(16384\) cells, the mirror differences have mean \(2.449\cdot10^{-3}\) for \(w\) and \(1.197\cdot10^{-3}\) for \(f\), medians \(3.92\cdot10^{-4}\) and \(2.64\cdot10^{-4}\), and maxima \(0.2341\) and \(0.0708\). This matches "\(2.4\cdot10^{-3}\)", "\(1.2\cdot10^{-3}\)", "below \(5\cdot10^{-4}\)", "at most \(0.24\) and \(0.071\)".
- **l. 480.** The stored logs have \(L=56,64,72,80\) for \(g=10\), \(h=1\).
- **l. 489.** Table 2 has \(14\) entries \(0\); the largest raw value among them is \(3.76\cdot10^{-5}<4\cdot10^{-5}\).
- **l. 404.** A square that misses \(\operatorname{int}V_*\) has \(\int_Qf=0\), since \(f\) vanishes off \(V_*\); so \(\Phi=-s^2\).
- **l. 441.** "\(0.75056\ldots\)" is right, since \(2^{19}/698525=0.750564\ldots\).
- **l. 204, first addition.** The parts of Theorems C and D marked † or ‡ are C(c) for \(S_*\), the constant in C(d), the bound on \(C_n(\lambda)\) in C(e), and D(d). None of them is among the blind statements R1–R6 (`blind_statements_B.md`).
- **l. 204, second addition.** This is my S6.
- **l. 452.** The new sentence is weaker and accurate. "Some" is right, since Table 2 also has larger sets with excess \(0\).
- **Remark 5.5, renames, Remark 4.2.** See C.3 and C.4.

The new descriptive numbers at lines 410 and 412 come from the two paper audits and are unmarked. So are the other descriptive statistics of §5.5, which come from the construction record (`constructor_B.md`, lines 284 and 318). I do not count this as a marker error, because the paper consistently treats descriptive statistics of the data files as unmarked numerical evidence. The sentence of R1 is different: it is a mathematical statement with an explicit marker that contradicts the record.

### C.6 Build and formalities

- **Build.** I copied `main.tex` alone (it has no other inputs) to a fresh directory under `/tmp` and ran four compiler passes with `-interaction=nonstopmode -halt-on-error`. All four exited with code 0, and the PDF has 20 pages. The final log has:
  - no warnings;
  - no undefined references or citations, and no multiply defined labels;
  - no overfull or underfull boxes.
- **PDF text.** There is no "??", and the extracted text is identical to that of the working-tree `main.pdf`. Nothing was written into the repository.
- **Author.** The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. Both `pdfauthor` and the Author field of the PDF metadata read "Curated by Paata Ivanisvili".
- **Acknowledgment.** It is exactly "This work was done with Grok Bot and Cursor agents.", and it occurs once in `main.tex` and once in the PDF text.
- **No other names, e-mails or affiliations.**
  - There are no thanks, address, e-mail or affiliation commands.
  - Neither `main.tex` nor the PDF text contains an affiliation word, a URL or an e-mail address.
  - "@" occurs only in three table column specifications.
  - The software names are kept, per the ruling.
  - `code/` was not changed by this revision.

### C.7 Remaining required change

**R1. Line 418: the marker of the new sentence on the supremum of \(\Phi\).** The legend (line 204) uses ∗ for statements established by the blind reconstruction only, and ‡ for statements new in this write-up. The blind reconstruction establishes this statement for both certificates (`blind_reconstruction_B.md`, lines 87–88 and 184–185, quoted in C.4). The hostile audit does not. The old text occurs exactly once, on line 418, and the copy with the change builds cleanly at 20 pages, with no warnings and no boxes (`a2v2r1_fix_check.py`).

Replace
```latex
approached by squares that shrink to a point of $\partial V_*$ \newinpaper;
```
with
```latex
approached by squares that shrink to a point of $\partial V_*$ \blindonly;
```

After this change, the fix table's "the only new statement is the ‡ sentence" no longer applies, since revision 1 then adds no ‡ statement.

### C.8 Optional suggestion

**O1. Proof of Theorem C(d), line 425.** This is not an error, and the wording was already in version 2. With \(C<1\), the choice "\(\varepsilon\) so small that \(\int f/|(V_*)_\varepsilon|>C\)" does not by itself give the hypothesis \(|V_\varepsilon|<\int w\) of Lemma 5.3(b). Starting from \(C\ge1\) makes this automatic. Smaller \(C\) follow from \(C=1\), and \(C=1\) is the first statement of (d). The old text is unique, and the copy builds cleanly with R1 and O1.

Replace
```latex
Let $C<1+1.454\cdot10^{-5}$. If $n=2$
```
with
```latex
Let $1\le C<1+1.454\cdot10^{-5}$. If $n=2$
```

### C.9 Files added to `code_audit2_v2/` in this round

- `a2v2r1_checks.py`: exact checks of the new numbers of §5.5 and Table 2. It covers the mirror statistics, the ranges next to the holes, the boundary cells of both certificates, the identity \(1044=65528-64484\), the row \(g=10\), \(h=1\) of Table 2, and the entries \(0\). Arguments: the two certificate files, then the two two-hole log files. Output: `a2v2r1_checks_out.txt`.
- `a2v2r1_fix_check.py`: R1 and O1 as old/new pairs, with the uniqueness check; it writes a changed copy to `/tmp`. Output: `a2v2r1_fix_check_out.txt`.

## Confirmation round (version 2, revision 2)

### Verdict: PASS

Revision 2 makes exactly the four listed changes and nothing else, and all four are correct. The fresh build is clean and the formalities are in order. No change is still needed.

### D.1 Files checked

- **`main.tex`:** md5 `512dbe8c52cf0969084da84646d5708d`, 686 lines, identical to the file in commit `6e0ffdaa`.
- **`main.pdf` (working tree):** md5 `c9ec21589c64c185f46244be63cfee68`, 20 pages, with Author field "Curated by Paata Ivanisvili" in the PDF metadata. For information: the PDF stored in commit `6e0ffdaa` is still the older file (md5 `023a17b6922abe35f8f6ea74c6e34775`).
- **Against revision 1** (the file at commit `aee23b5f`, md5 `e354fdc7669151708dfc4f93cdf39143`): only lines 418 and 425 differ. I applied the four listed changes to revision 1 as five old/new pairs, since change (4) edits two places on line 425. Each old text occurs exactly once, on its line, and the result equals revision 2 byte for byte (`a2v2r2_change_check.py`). The "four lines" of `STATUS.md` are four changes on two lines.

### D.2 The four changes

1. **Line 418, the marker of the sentence on the supremum of \(\Phi\).** This is my R1, verbatim.
2. **Line 418, attribution of the random squares with rational corners in exact arithmetic.** The text now reads "(hostile audit and blind reconstruction)". This is correct; I checked it against the blind reconstruction's record and code:
   - The routine `brute` in `code_blind_B/blind_check_details.py` runs once in each mode.
   - Each run tests \(67048\) squares: \(27048\) on a \(\frac18\)-grid near the holes, the outer corners and the edges, and \(40000\) random squares whose corners and sides have odd denominators.
   - It decides admissibility from the definitions and computes \(\int_Qw-|Q|\) with exact rationals.
   - Inside mode: \(306\) admissible squares, none positive. Crossing mode: \(37393\) admissible squares, none positive, with maximum \(-9/2^{26}\). Sources: `blind_check_details_log.txt`, and `blind_reconstruction_B.md`, lines 90–91 and 106–107.

   My F3 text ("the blind reconstruction for inside squares") understated this, because I had counted only the inside-only off-lattice test. The new wording is accurate, and it agrees with the hostile audit's exact random test, which also ran in both modes.
3. **Line 425, "Let \(1\le C<1+1.454\cdot10^{-5}\)".** This is my O1, verbatim. The case \(C<1\) follows from \(C=1\), which is the first statement of (d).
4. **Line 425, the letter \(w\).** The text now reads "with \(f\), respectively \(F\), in place of \(w\), …; the function \(g=f*\varphi_\varepsilon\), respectively \(g=F*\varphi_\varepsilon\), has the required property". This is correct:
   - Lemma 5.3(b) applies to the crossing certificates \(f\) of \(V_*\) and \(F\) of \(S=V_*\times[0,L]^{n-2}\). Both have integral larger than the volume of their set.
   - Since \(C\ge1\), the condition \(\int f/|(V_*)_\varepsilon|>C\) gives the hypothesis \(|(V_*)_\varepsilon|<\int f\), and likewise for \(F\).
   - The lemma then gives \(g\in C_c^+\) with \(\int_{\{Mg>1\}}g>C|\{Mg>1\}|\ge|\{Mg>1\}|>0\).

   The letter \(w\) no longer denotes two things in this proof.

### D.3 Build and formalities

- **Build.** I copied `main.tex` alone to a fresh directory under `/tmp` and ran four compiler passes with `-interaction=nonstopmode -halt-on-error`. All four exited with code 0, and the PDF has 20 pages. The final log has:
  - no warnings;
  - no undefined references or citations, and no multiply defined labels;
  - no overfull or underfull boxes.
- **PDF text.** There is no "??", and the extracted text is identical to that of the working-tree `main.pdf`. Nothing was written into the repository.
- **Author.** The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor`, and the Author field of the PDF metadata all read "Curated by Paata Ivanisvili".
- **Acknowledgment.** It is exactly "This work was done with Grok Bot and Cursor agents.", and it occurs once in `main.tex` and once in the PDF text.
- **No other names, e-mails or affiliations.**
  - There are no thanks, address, e-mail or affiliation commands.
  - The PDF text contains no affiliation word, URL or e-mail address.
  - "@" occurs only in the three table column specifications.
  - The rest of `main.tex` is unchanged from revision 1, which I checked in the previous round.

### D.4 Remaining changes

None.

### D.5 File added to `code_audit2_v2/` in this round

- `a2v2r2_change_check.py`: it applies the four listed changes to revision 1, checks that each old text is unique, and compares the result with revision 2. Arguments: the revision-1 file, then the revision-2 file. Output: `a2v2r2_change_check_out.txt`.
