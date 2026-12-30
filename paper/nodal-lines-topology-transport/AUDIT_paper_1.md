Curated by Paata Ivanisvili

# N091: paper audit 1 of paper/nodal-lines-topology-transport (draft, commit cf9640b52)

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 3, cosmetic 2. All theorems are true as printed; the fixes concern one parameter in the proof of Theorem 1.6, the abstract, and references.
main.tex md5 fdd6c982f7b9a8cad367ef88ef68e3bb. Started 30 December 2026, 11:43 AM PT, finished 12:02 PM PT. The report of the other auditor was not opened.

## 1. Statements

| statement | verdict |
|---|---|
| Theorems 1.1, 1.3, Corollary 1.2, Lemma 2.1 | **VALID** (1.3 given [NDB, Theorem 1(b)]) |
| Theorem 1.4, Corollary 1.5, Lemmas 3.1 to 3.4 | **VALID** (given [MRV23, Theorem 1.3]) |
| Theorem 1.6, Lemmas 4.1 to 4.5 | **VALID** |
| Lemma 4.6 | **VALID WITH FIX** (C1: theta must be bounded, e.g. theta <= 1) |
| Theorem 1.7, Lemmas 5.1, 5.2, 5.3 | **VALID** (n >= 11 odd; Lemma 5.3 for all n >= 10) |
| Theorem 1.8(a), (b), Lemmas 6.1 to 6.4 | **VALID**; no gap found in Section 6.3 (attack point 1) |
| Corollary 1.9 | **VALID** |
| Remarks 2.2, 3.5, 4.7, 5.4, Section 7 | **VALID** |
| sheet N091, (13), (16), model case, credits | agree with the paper ((13) has n >= 13, the paper proves n >= 11); N088, N096, N225 contain nothing that contradicts it |

## 2. Necessary corrections (exact old text, new text)
Every old text occurs exactly once; `n091_paper_audit_TT_1_code/apply_fixes.py` applies all of them. The corrected copy builds without warnings (18 pages); no number of a theorem, lemma or equation changes (paper II quotes Lemma 3.1 and Theorem 1.6 of this paper).

**C1 (minor; Section 4.3, first line).** theta is only bounded by (beta-5)/4. For beta > 53 one may take theta > 12, and then the contribution C L^-5 in part (i) of the proof of Lemma 4.6 is larger than the claimed L^(-2-theta/4).
Old: `Let $0<\theta\le\frac{\beta-5}4$, $\lambda=\log L$ and`
New: `Let $0<\theta\le\min\{1,\frac{\beta-5}4\}$, $\lambda=\log L$ and`

**C2 (minor; abstract, (4)).** Theorem 1.7 is proved for n >= 11 only, and the bound n^(-6-delta) for large n only; the abstract says "Let n be odd".
(a) Old: `(4)~Let $n$ be odd. Almost every four-dimensional space`
New: `(4)~Let $n\ge11$ be odd. Almost every four-dimensional space`
(b) Old: `For the random spherical harmonic of degree $n$ this gives four arms to the distance $c_\delta$ with probability at least $n^{-6-\delta}$.`
New: `For the random spherical harmonic of large degree $n$ this gives four arms to the distance $c_\delta$ with probability at least $n^{-6-\delta}$.`

**C3 (minor; Sections 1.1, 1.4, references).** "What is proved is that ... constants ... that are not explicit" is out of date: the companion paper II of the same commit has explicit exponents. (To be applied together with paper II; numbers there: Theorems 1.1, 1.3.)
(a) Old: `with absolute constants $c,C>0$ that are not explicit \cite[Theorem~1.1]{FPP}. The usual tools`
New: `with absolute constants $c,C>0$ that are not explicit \cite[Theorem~1.1]{FPP}. In \cite[Theorem~1.1]{FPP2} the lower bound is proved with every exponent $C>7$ and a constant that depends on $C$. The usual tools`
(b) After the display (1.2) insert: `The numbers $C_2$ and $c_2$ are not explicit there. By \cite[Theorem~1.3]{FPP2} for every $\delta>0$ we have $\pi_4^{(n)}(r)\ge c_\delta r^{-5-\delta}$ if $n\ge n_\delta$ and $1\le r^{5/2+\delta}\le n$.`
(c) Before `\bibitem{MN17}` insert:
```latex
\bibitem{FPP2}
Curated by Paata Ivanisvili, \emph{Four-arm saddles of random spherical harmonics and large nodal components, II}, companion paper, 2026.
```

**C4 (cosmetic; Section 1.4, example after (1.3)).** A smooth spectral density is not enough: the kernel is the inverse Fourier transform of its square root, and the square root of a smooth nonnegative function need not be smooth, so the decay with beta > 5 can fail.
Old: `An example is a field with a smooth spectral density that is carried by a thin annulus $\{1-\eps<|\om|<1+\eps\}$ and invariant under $\vr$, a random wave with a smoothed spectrum.`
New: `An example is a field for which the Fourier transform $\hat q$ is a smooth real function that is carried by a thin annulus $\{1-\eps<|\om|<1+\eps\}$ and invariant under $\vr$, a random wave with a smoothed spectrum.`

**C5 (cosmetic; Section 1.3, after Corollary 1.5).** The quoted corollary bounds the probability of a saddle in a disc, not the mean number; the bound for the mean number is in its proof.
Old: `$\chi(r,\ell_0)\le C/r$ for $r\ge1$ \cite[Corollary~4.3]{MRV23}.`
New: `$\chi(r,\ell_0)\le C/r$ for $r\ge1$ \cite[Proposition~4.2 and the proof of Corollary~4.3]{MRV23}.`

## 3. Optional improvements

**O1 (after Corollary 1.9; explicit exponents, only if [FPP2, Theorem 1.3] stays).** Proof: let r^(5/2+delta) > n. For even n, pi_4 >= n^-2 >= r^(-5-2 delta); for odd n, pi_4 >= n^(-6-delta) >= r^(-(6+delta)(5/2+delta)). For r^(5/2+delta) <= n use r^(-5-delta). Text: `With \cite[Theorem~1.3]{FPP2} in place of the second bound in \eqref{eq:even} the same proof gives Corollary~\ref{cor:allscales} for even $n$ with every exponent $C>5$ and for odd $n$ with every exponent $C>15$, with constants $c$ and $n_0$ that depend on $C$.`

**O2 (Remark 3.5).** At the end add: `(These fields also satisfy (G1) and (G2), by (Q2) and (Q3).)` It is needed for Corollary 1.5 and follows from the non-degeneracy in [MRV23, Assumption 1.1].

**O3 (Section 1.4).** Mention the known upper bound, e.g. after the sentence on critical percolation: `In the other direction $\pi_4^F(r)\le Cr^{-a}$ with a small $a>0$` with a reference to the companion paper nodal-four-arms (Theorem 1.1 there).

**O4 (sheet N091, (13)).** `Let $n\ge13$ be odd.` can be replaced by `Let $n\ge11$ be odd.`; Lemma 5.3 and Section 5.4 were derived again for n >= 11.

## 4. Checks, section by section (saved as I go)
- **Section 1 (first reading):** the "so" after Theorems 1.1, 1.3, 1.4 (integral infinite => lower bound along a sequence) OK; exponent -4 against -2 in Section 1.5 (area^2 <= C diam^4, area <= C diam^2) OK; Corollary 1.9 from (1.2) and Theorem 1.8(b) OK.
- **Section 2 (Theorems 1.1, 1.3, Corollary 1.2): VALID.** Lemma 2.1: (a) the set E is compact and open; (b) strictly increasing interiors. Transport over Z^2 with low(Gamma), isodiametric inequality, (2.1), nu(0) finite by (G2) (at the lowest point d_1 G = 0). For Gaussian fields: (G2) by Kac-Rice, det = -d_2 G d_11 G at a zero. Corollary: |z| <= T-K-2, about pi T^2 such z; sphere: marks 1/|Gamma^1|, R < R'' < R' < 2R < K, local limit, Fatou, transport; (pi/4)(log 2R)^(-1-eps/2) > (log R)^(-1-eps) OK. Half-plane: U_Gamma, V_Gamma relatively open, D outside all ovals, increasing arcs, transport of length, lambda(0) finite OK.
- **Section 3 (Theorem 1.4, Corollary 1.5): VALID** (given [MRV23, Theorem 1.3]). Lemma 3.1 (Morse coordinates, simple arc outside V, y is a boundary point of both sides). (F1) 5 equations, 4 parameters; 4 equations, 3 parameters; (F3) short proof by transport OK; (F4) ergodic, F ~ -F. Lemma 3.2: a component inside zeta has diameter <= 2r. Lemma 3.3: I = (0,v), nested continua, the closures of the components are open in K unless there is a merging saddle, K = closure of C^1 u C^2. Lemma 3.4: S(D) bounded and open, |D|/|S(D)| infinite. Constants: |L| <= (pi/2)d^2, pi, 4 pi OK. Remark 3.5: Corollary 1.5 also needs (G1), (G2); they follow from [MRV23, Assumption 1.1], see O2.
- **Section 4 (Theorem 1.6): VALID WITH FIX (C1).** Lemma 4.1 OK. Lemma 4.2: block 4 x 4, (X-1)^2(X-z)^2 OK. Lemma 4.3: a bridge between sectors that are joined in an embedded disc adds the class 0 OK. Lemma 4.4: max P <= 1/2, so 1 - sum P^2 >= 1/2; (1/2)/((pi/2) L^2 (2/pi)^(1/2) sigma) = (2 pi)^(-1/2)/(sigma L^2) OK. Coupling: |x-u-v| >= |v|/4, variance L^(2-2 beta), L^(1-beta) <= L^(-4-4 theta) OK. Lemma 4.5: eigenvalues >= s_0/(2 lambda), speeds 1/3 and |y|, L = 4r+12 OK. Lemma 4.6: density h^-5 (determinant of the change of variables), -(1/12) d_e^3 f, contributions L^-5, lambda L^(-2-theta), lambda^4 L^(-2-3 theta), lambda^8 L^(-2-2 theta); **L^-5 <= L^(-2-theta/4) needs theta <= 12**, but theta is only bounded by (beta-5)/4: C1.
- **Section 5.1:** tree, no fixed vertex, exactly one inverted edge, (5.1) OK. **Lemma 5.1:** G = Diff(RP^2) (the antipodal map reverses the orientation, so one lift); stabilizer of a hemisphere ~ SO(2); bundles G_p, G_{p,p'}, S_p, S_{p,p'}; transitivity on J_p, J_{p,p'}; quotient of weakly contractible or weakly equivalent groups OK.
- **Lemma 5.2:** both cases (the odd line passes the saddle or not) OK: gamma_1 lies in a disc without antipodal points; gamma_2 = -gamma_1 is impossible (different discs); gamma_2 meets the disc E u U_0 only in one arc; the side is carried along.
- **Lemma 5.3:** isotropic vectors, discriminant 4, no common roots, independence of q_i and a.beta, divisibility of the Wronskian, degree (k-1)2n-(k-1)(k-2), so 2n <= (k-1)(k+2) <= 18 OK (n >= 10, also even n).
- **Section 5.4:** (a) 12 equations, 11 parameters; (b) regular edges (det = d_s g * det Hess); (c) compactness; six discs of radius 0.52: 6(1-cos 0.52) = 0.7931 < 0.8; p_sigma, symmetric choice, p_sigma' != -p_sigma; extension over triangles and tetrahedra; w^3 = 0 against RP^3 OK. **Theorem 1.7: VALID.** Remark 5.4: arccos(5/6) = 0.5857 OK.
- **Section 6.1 (Theorem 1.8(a)):** net of J <= C rho^-3 points, Cauchy-Schwarz factor 2, 1/2 <= J P OK. **VALID.**
- **Lemma 6.1:** clusters at bounded and unbounded distances, sign (-1)^n for antipodal points, limit relation OK. **Lemma 6.2** (scales kappa_l; read before by one reader and the integrator): order of choices c_l' -> Lambda_l -> kappa_l -> eta is not circular; K+1 numbers of components in {1,...,K}, so two consecutive graphs agree; 3-1-1 = 1 OK.
- **Lemma 6.3:** n^2 w^-2 * l^3 w^4 = l^3 n^(-delta/8), (K+1) delta/8 > 8 OK.
- **Lemma 6.4 (attack point 1): VALID.** Step 0: 2 eps l <= w^2/32. Step 1: 4K rho + 16K eta <= N/8; the point -x_i is not in B(y,s) (d(x_i,-x_i) = pi N). Step 2: continuation of length <= w/2, k >= w^2/4 - 3w^2/64. Step 3: u' = q + chi mu |q|; every point is in a disc B(x_i,4 eta) or outside B(x_i,3 eta), so u cannot reach 0; p_1, p_3 fixed. Step 4 and 6: difference >= eps on the discs. Step 5: r(-2 eps) = 3/2 varpi; (5a), (5b) with both cases (detour in the positive set; Jordan curve in the negative set, first and last contact with U are on a_1); distances stay in zeta u V. No gap found.
- **Section 6.4 (Theorem 1.8(b)): VALID.** eps^3 = n^(-6-3 delta/4) >> n^-7; d(x_i,-x_j) >= pi N - (N-2); measurability: dist(.,S) is continuous for every set S; t = tan phi, |phi| < 2 eps; Kac-Rice factor 4 eps * 4 pi N^2; exponent 4+delta/2+2 OK.

## 5. Known and new, quotations, sheets N091, N088, N096, N225, formal points
- **Companion papers, opened and compared (numbers from their aux files):** [FPP] Theorems 1.1, 1.3, 1.4, Lemmas 1.6, 2.1, 2.2, 2.3, 7.4 and Section 1.5 (Q3): exactly as used (7.4 with r = N/2: y is the only critical zero in B(y,N/2)). [NDB] Theorem 1(b) (all rays), Theorem 3(a), Theorem 4: as used; lambda(r) <= C r^-c follows from 3(a) by Cauchy-Schwarz.
- **External sources, opened:** [MRV23] Theorem 1.3 (D4-symmetric fields, every l > 0), Conjecture 1.11, Definition 4.1, Proposition 4.2, Corollary 4.3 (the corollary bounds a probability, its proof the mean number: C2); [NS10] Question 6.2; [NS16] Section 1.1.3 and Appendix B; [Riv21] Lemma 4.2 (part 2) and abstract; [EJN07] Section 1; [BMM20] four-arm saddles; [BG17b] version 3 (June 2026); [BMR20]; [MK25]: correct.
- **Russo 1978:** not opened; his Proposition 1 is quoted in the same form by Holroyd and Li (arXiv:1510.03943). Bibliography data of 13 entries compared with Crossref: correct.
- **Sheets:** N091 (13), (16) and the model case say what the paper proves (n >= 13 in place of 11, weaker, not wrong); the sentence on fixed R agrees with Corollary 1.2. N225 refers to item (16) correctly. N088 and N096 quote only the companion papers.
- **Novelty:** two short searches (30 December 2026) and the sources above: no lower bound of this kind for nodal lines or four arms without positive association, and no use of Borsuk-Ulam for saddles with long arms. "As far as we know" is right.
- **Own programs:** `check_jets.py` (Lemma 5.3 with the exact covariance: for four points at distance >= 0.5 the smallest eigenvalue, minimised numerically, is 1.2e-4, 3.0e-3, 1.0e-3 for n = 10, 11, 13; for n = 6, 7, 8 there are degenerate configurations, and for n = 9 the minimum is 7e-6, so the bound n >= 10 is close to sharp), `apply_fixes.py`.
- **Formal points:** three pdflatex runs without warnings, 18 pages, text equal to main.pdf page by page; author, pdfauthor, acknowledgments sentence correct; no other product name, no e-mail address; all 24 references cited.
- **Not opened:** [Rus78], [HPS99], [BLPS99], [Hag97], [Gra73], [Sma59], [Gut09], [MN17], [Ale96], [AT07], [AW09], [BS07], [SW01]. The theorems of Smale and Gramain, the Kac-Rice formula and Borell's inequality are used in their standard form.
