Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N155, Conjecture 7.1 of arXiv:0903.3652)

File audited: `targets/bernstein-extremal-structure/constructor_A.md`, md5 `bf0dca89d0b198dcc3c003b458c41ac4` (checked), 503 lines. The auditor had not seen the work before.
Started 13:38 PT, Monday 21 December 2026. No `blind_*` file and no `AUDIT.md` was read. Scripts and outputs: `code_audit_A/`.

## 1. Verdict

| Item | Verdict |
|---|---|
| Theorem 1(a): mu(p) = A(p), unique extremal F, convergence of the scaled polynomials | **VALID** (known result, new self-contained proof) |
| Theorem 1(b): F = z^p + (-1)^{[p/2]} mu(p) cos phi, psi univalent | **VALID** |
| Theorem 1(c): equation with right-hand side sgn(x)\|x\|^p, L = mu(p)/\|sin(pi p/2)\|, the curve and the region above it | **VALID** |
| Theorem 1(d): v increases strictly from 0 to pi, shape of the region, u' > 0 where v >= pi/2 | **VALID** |
| Theorem 1(e): decay of pi - v, expansion at infinity uniform in the closed half-plane | **VALID** (misprint F1 in the notation of Section 8) |
| Theorem 2: uniqueness under v -> pi, no symmetry or univalence assumed | **VALID** |
| Theorem 3: no solution for L < L_0, exactly one for each L >= L_0, v -> 0 for L > L_0 | **VALID** |
| Theorem 4: the printed right-hand side x is impossible for p != 1 | **VALID** |
| Corollary 5: Lubinsky's alternation conditions do not characterize the extremal function | **VALID WITH FIXES** (F2, F3: attribution only; the last sentence is a theorem of Akhiezer) |
| Corollary 6: phi concave, gaps increase to pi, asymptotics of x_k | **VALID** |

No fatal error and no gap was found. All proofs of Sections 3-13 were re-derived; the only correction inside a proof is a misprint (F1). Conjecture 7.1 is proved for p = 1 as printed and, for every p > 0 that is not an even
integer, with the right-hand side sgn(x)|x|^p.

## 2. Fixes

- **F1 (misprint, Section 8, second line).** "If f = lim n^{p-2k} r_k along the subsequence" must read "f_k = lim n^{p-2k} r_k^{(m)} along the subsequence, where R_m(t) = sum_k r_k^{(m)} t^k". (This is what 5.3 gives, since
  F_m(z) = n^p R_m(z^2/n^2), and it is what 8.1, Section 9 and Section 10 use.)
- **F2 (attribution: Proposition 9.3, last sentence of Corollary 5, Sections 16 and 18).** The criterion "alternation points with limsup (x_k - pi(k-1)) < pi/2 imply that the function is the unique best approximant" is a case of a known theorem that the file does
  not cite: N. I. Akhiezer, *Extremal properties of entire functions of exponential type*, Teor. Funktsii Funktsional. Anal. i Prilozhen. 1 (1965), 111-135, English transl. Amer. Math. Soc. Transl. (2) 86 (1970), 1-30, **Theorem 1**
  (optimality alone already in Dokl. Akad. Nauk SSSR 94 (1954), 983-986, and, for weight 1, in his paper Mat. Sb. 31 (1952), 415 ff., quoted there). I read the 1954 and 1965 texts. With weight 1 the theorem says: if f - g attains +-sup|f - g| with alternating signs at the zeros of a
  real entire function Omega of exponential type, and y e^{sigma y}/Omega(iy) -> 0 as y -> +infinity, then every other G of exponential type <= sigma has a strictly larger deviation. For Omega(z) = z prod_{k>=1}(1 - z^2/x_k^2) and x_k <= pi(k-1) + h', k >= K, comparison with
  prod_{j>=1}(1 + y^2/(pi j + h')^2) = |Gamma(1+h'/pi)/Gamma(1+h'/pi+iy/pi)|^2 gives |Omega(iy)| >= c y^{2-2h'/pi} e^y, so the condition holds exactly in the range h' < pi/2 of Proposition 9.3. The proof by Jensen's formula in the file is correct, independent and shorter; it should be
  presented as a proof of this case of Akhiezer's theorem. Insert before Proposition 9.3: "This is a case of a theorem of Akhiezer (1965, Theorem 1; Engl. transl. 1970); the proof below is independent." In Section 16 the verdict for the last sentence of Corollary 5 becomes KNOWN. The negative part of Corollary 5 is not affected.
- **F3 (which text of Lubinsky).** The quotation is from the author's version dated 14 November 2005; the printed version was not available to the constructor or to me, and the sheet should say so. The same belief is stated a second time after Theorem 3.2(IV) ("We believe the
  conditions in (IV) characterize H and 'almost' have a proof"), and is refuted in the same way. Moreover Remark (a) there says about Akhiezer's condition: "This limit apparently fails in our case." By Theorem 1 it **holds**: x_k = pi(k-1) + O(1/k), x_0 = 0, so
  |Omega(iy)| ~ C y^2 e^y. This gives a second proof of the uniqueness of F, and it deserves a sentence. For the functions F_L, L > L_0, one has y_j = pi j + O(1/j), |Omega(iy)| ~ C e^y, and the condition fails, as it must.
- **F4 (sheet text, Section 18).** Item (3) of the theorem must state the class completely (analytic H -> H, continuous up to R, symmetric, psi(0) = 0, psi(z)/z -> 1 in the *closed* half-plane). The field "Literature status" of the sheets records the literature, so it stays STILL OPEN; the
  solution goes into "Our progress". The disclosure sentence required by the protocol and the new references (Lubinsky 2007, Akhiezer 1965, Peherstorfer-Yuditskii 2006) are missing. All this is done in `code_audit_A/n155_sheet.diff`.
- **F5 (numbers, Section 14; evidence only).** In the row p = 3 the last digits are not correct: polynomials of degree up to 64 with extrapolation give mu(3) = 0.5911069586 (table: 0.5911069650 and 0.5911069475); for p = 3/2, mu = 0.1783603317 (table: ...3302, ...3315). The rows p = 1/2 and p = 1 are right.

## 3. Statements against the sources

**Conjecture 7.1 and (7.1)-(7.7)** (compared with the TeX source of arXiv:0903.3652).
- *phi versus psi.* (7.1) is F(z) = z^p + (-1)^{[p/2]} E cos phi(z), used for Re z > 0; then "z = -i lambda and phi = -i psi" gives (7.2), and "psi(lambda) is the conformal map of the upper half-plane". The conjecture then says that F "is of the form (7.1), where phi is the conformal map of the upper half
  plane". The constructor's reading psi(lambda) = i phi(-i lambda) is the right one, and it is forced: if phi in (7.1) were itself a map of H with (7.6), then for x > 0 the reality of F(x) - x^p would give sin u(x) sinh v(x) = 0; as sin v(x) != 0 by (7.6), sinh v != 0, so u(x) would be a
  constant in pi Z and L sin v sinh u would be bounded, which contradicts (7.6).
- *Right-hand side.* (7.5) reads 0 = -sin(pi p/2) lambda^p + (-1)^{[p/2]} (E/2){...}, where the brace is 2 sinh u sin v; so the source itself gives E sin v sinh u = |sin(pi p/2)| lambda^p, lambda > 0, and (5.3) has |sin(pi p/2)| y^p. The correction is right, and L = mu(p)/|sin(pi p/2)| is right.
  Origin of the printed "x": formula (7.2) of arXiv:math/0608253 is L sin u(y) sinh v(y) = y, for |x| only. In addition the TeX source of that preprint contains, commented out under the heading "Special addition", the text of the later conjecture and of (7.6)-(7.7) almost word for word; so it was
  written for p = 1 and carried over.
- *Kernel.* (1/pi) int_0^inf [1/(x-z) - 1/(x+z)] pi dx = i pi for Im z > 0, and the remaining part is -(1/pi) int_R rho(|t|) dt/(t-z). The source prints int_0^inf rho dx/(x-z). The constructor's correction is right. With rho~ defined by (1/pi) int_R rho/(t-z) = -rho~ + i rho, u = x + rho~ and v = pi - rho.
- *v -> pi* is stated by the authors after the conjecture ("The curve has the asymptote v -> pi"), not in it. So Theorem 3 does not contradict them; it shows that this remark is a necessary part of the statement.

**Lubinsky, Theorem 1.2(b)** (author's version): (1.6) 0 = y_0 < y_1 < ..., (1.7) y_j in [(j-1)pi, j pi], j >= 1, (1.8) |y_j|^alpha - H*(+-y_j) = (-1)^{j + a} || |x|^alpha - H* ||, a the least integer exceeding alpha/2; Remark (b): "... did not prove that the alternation conditions characterize H*. We believe
that together with the condition || |x|^alpha - H* || < infinity they do." For alpha = p not an even integer a = [p/2]+1, and the sign in Corollary 5 is (-1)^{j+[p/2]+1}: the same. F_L satisfies every one of these conditions and has deviation L|s| > mu(p). So Corollary 5 does contradict the expectation.

## 4. What was checked, section by section

**Section 3.** 3.1: the induction and Rolle with multiplicities are right (h' is not 0 because a_i(b_i - b) != 0). 3.2: N(w) = index, constant +-1 inside, >= 0, so +1; correct also with infinity as a boundary point. 3.3: covering, deck group w -> w + 2 pi k; boundary continuity through the small components of
cos^{-1}(disc). 3.4: value i/(1+t^2) of the kernel at i; |dw|/sin(Im w) is the hyperbolic metric that matches |dz|/Im z; e^d <= 2 cosh d = 2 + |z-i|^2/Im z. 3.5: Phragmen-Lindelof in quadrants (order 1 < 2) and then in H; q log r + int_0^r (n-q)dt/t >= int_1^r n dt/t; valid for negative N (needed in Section 12 with
N = -3). 3.6: sub-mean value over B(z,1).

**Section 4.** *Lemma 4.1.* On the upper side t = y e^{i pi} one has Im g = -s y^alpha, of sign -sigma, so no zero on the slit; at 0 the value sigma e(1 - sigma c) != 0, so no indentation. The four cases (start direction at y = R_0, end direction at 0, open half-plane in which the value moves):
sigma = 1, M = m+1: from -1 to +1 in Im < 0, change +pi; sigma = -1, M = m+1: from +1 to -1 in Im > 0, change +pi; sigma = 1, M = m: +1 to +1, change 0; sigma = -1, M = m: -1 to -1, change 0. The path -R_0 -> 0 on the upper side and 0 -> -R_0 on the lower side is the positive orientation, and the two sides contribute equally.
Total 2 pi m + 2 pi or 2 pi m. Correct. *Lemma 4.2.* m+2 terms and m+1 zeros force full alternation; g' has at most m zeros, so 0 and 1 are alternation points; g(0) = r_0 has the sign sigma. Correct. *Lemma 4.3.* d is continuous, d(0) = E_{2m-2} < e, d -> infinity, so c with d(c) = e exists on the half-line
sigma(-1)^m c > 0. V >= m by Chebyshev (dimension m), V = m+1 is impossible because b_{m+1} has the sign -sigma, so there is exactly one defect in (b_i); it lies strictly between the indices [alpha]+1 (sign sigma) and m+1 (sign -sigma); a vanishing term at an end is impossible. Hence b_0, b_1 have the sign sigma, g' has at most m-1 zeros, and
the alternation set has exactly m+1 points with 0 and 1 included. Correct. The hypothesis e > E_{2m-2} is really needed (in runs with e < E_{2m-2} the interpolation problem has a solution with r_m of the other sign, which is not of type m and has m+1 zeros in the slit plane; one such run is kept at the end of `output.txt`).

**Section 5.** The Fourier coefficient (for p = 1, k = 1 it gives 4/(3 pi)), |a_{2k}| = O(k^{-p-1}). Lemma 5.2: |h|^2 = 1 + 2n cos^2 th + x^2 on |q| = 1, Re h >= 1 outside, |q|^n <= e^{|z|}. (5.4): identity theorem and continuity across the negative axis. (5.5): Hurwitz for every fixed c in [-1,1]; the exceptional case G = c is excluded by (5.4). Correct.

**Section 6.** (i) d Re phi/dx = d Im phi/dy >= 0, not identically 0. (ii) sin a sinh b > 0 and a(0) = 0 keep a in (0,pi). (iii) h = f(f - f_0) -> 0 uniformly by the two-constants theorem, connectedness of the arc gives f_0 = 0; f is injective on the boundary, since phi is real there exactly on [0,infinity). V in Q by the argument with Sigma. 6.2:
psi(x) = i conj phi(ix) = b + ia; the boundary of psi(H) is gamma; two components on the sphere. psi' != 0 off 0 because (sinh u sin v)' = p x^{p-1}/L. Correct.

**Section 7.** Boundary values of B: Re Theta in [0,pi] on the slit, 0 on [1,infinity) since Re Theta = pi M = 2M (pi/2). Near infinity e^{-i Theta} = (2 sigma r_m/e) t^m (1+o(1)), so Re Theta is bounded. Reflection across (0,1): both functions are real there. The exceptional boundary point infinity is polar. *Second derivation.* The slit domain is mapped by
w = arcsin sqrt t onto the strip 0 < Re w < pi/2, so for 0 < a < pi/2

  Theta(sin^2 a) - 2Ma = (1/pi) int_R v_m(n sinh s) sin 2a/(cosh 2s - cos 2a) ds,

which gives 0 <= B <= pi at once, and (7.2) in the limit. I tested this identity: both sides agree to 15 digits for p = 1/2, 1, 5/2, 3, 9/2, for both types. Step 3 (identification of the limit near 0 through U_d) and Step 4 are correct.

**Section 8.** Lemma 8.1: |F(-iz)| >= E sinh|Re psi(z)| - r^p on each ray and |psi(z) - z| = O(log r) there give liminf log S(r)/r >= cos th for every th > 0, hence >= 1; then positivity of the tail transfers this to the axis, and (8.1) gives the sign of cos v. Correct. Lemma 8.2: expansion 1/(t-z) = -1/z - t/z^2 - t^2/z^3 + t^3/(z^3(t-z)); the
bound of J for 0 < Im z < 1/2 uses |delta'| = O(e^{2 eta x}), which follows from Cauchy's estimate for Phi and |sinh psi| >= sinh u; the splitting at tau = e^{-|x|/8}/2 is right. Uniform up to the real axis by continuity. Correct.

**Section 9.** Lemma 9.1: the term k = 1 gives 2 log r, Stirling loses log J, the h_k lose (2h/pi) log J, the majorant has eta log J. So the coefficient is 1 - 2h/pi - eta > 0. Correct. Lemma 9.2: parity count. Proposition 9.3: complex-valued competitors are handled by G_r, G_i. Proof of Theorem 1: epsilon = -1 in 8.1 by the signs of Lemma 4.2; phi(x) = x + pi - c_1/x + O(x^{-3}); sin rho = (2/L)x^p e^{-x}(1+O(1/x)). Correct.
Remark 9.4 is correct (not used).

**Section 10.** cosh psi conj(sinh psi) = (sinh 2u - i sin 2v)/2; (10.2) and (10.3) re-derived; N >= p because f_0 = sigma E exactly and all other terms are >= 0. At finite degree the relations are exact as well; checked numerically to 35 digits. Corollary 6: kernel arctan(t/x), derivative t/(x^2+t^2) in x, strictly decreasing. Correct.

**Section 11.** 11.1: A = 1 because the Poisson integral of v is bounded. 11.2: Im(-ix)^p = -s x^p for x > 0 and s|x|^p for x < 0, both cancelled by sigma E' sinh u sin v; growth by 3.4 and 3.6. 11.3: the bracket has a constant sign for y >= 1 and integral -log y, so U = o(log y) (w -> 0 is used here); V(pi(k-1)+eta) = pi k + eta + o(1), so
limsup (y_k - pi(k-1)) <= 0; D(+-y_k) = 0; 9.1 applies with h = 0. 11.4: sinh U sin V = 0 with real-analytic factors, V not constant. Correct.

**Section 12.** Existence: n^p E_{2m-2} -> mu(p) < E, so Lemma 4.3 applies for large m; if j_m -> infinity, all tail signs are those of the extremal case, v -> pi, and Theorem 2 gives L = L_0: contradiction. So j_m is constant along a subsequence, epsilon = +1, v -> 0. Uniqueness: (12.3) from 9.2. *d_1 > d_2:* pi(k-1) < y_k, and on [pi(k-1), y_k] one has
pi(k-1) < phi_2 < phi_1 <= pi k, so K != 0 there, and the 2k zeros are in |x| < pi(k-1); the sequence y_1 < ... < y_{k_0-1} < pi(k_0-1) < pi k_0 < ... is increasing, since y_k < pi k; 9.1 with h = 0. *d_1 = d_2:* |K| = O(|x|^{-3}), 3.5 with N = -3: 2J - log J - 2 <= 2J - 3 log J + O(1), impossible. Correct.

**Section 13.** Correct; it is the imaginary part of (7.1) at z = -ix, i.e. (7.5).

## 5. Numerics (own code, `code_audit_A/`, outputs in `output.txt`; evidence only)

1. `poly_structure.py` (60 digits): for p = 1/2, 1, 5/2, 3, 9/2 and both types, sign patterns of Lemmas 4.2 and 4.3, the number of zeros in the slit plane counted from all roots of a polynomial in t^{1/q} (Lemma 4.1), and the identity of Section 7.
2. `limit_family.py`: extrapolation in m. mu(1) = 0.2801694990238691, mu(1/2) = 0.3486482327, mu(3/2) = 0.1783603317, mu(5/2) = 0.2749659751, mu(3) = 0.5911069586.
3. `second_branch.py`: an independent solution of the equation in the class v -> 0 with *prescribed* L (Newton's method). For p = 1, L = 1/2 it gives y_k/pi = 0.6440386, 1.7429972, 2.8146650, 3.8570034, 4.8840683, 5.9026817, 6.9162136; the polynomials of Lemma 4.3, extrapolated from m = 12,...,32, give
   0.6440385, 1.7429972, 2.8146649, 3.8570034, 4.8840683, 5.9026817, 6.9162136. For p = 3, L = 1.2: 0.7319751, 1.6887548, 2.7161024, 3.7542215, 4.7880059 by both methods. So the second family exists, y_j is in ((j-1)pi, j pi), and the maximal deviation is L|s| > mu(p).
4. Close to L_0 (p = 1, L = 0.29): for m = 40,...,70 the defect of the sign sequence stays at k = 30 (j_m is constant, as the proof says), and y_1/pi, y_2/pi = 0.39647, 1.23292 are near the extremal values 0.38303, 1.19119.
5. `monotonicity_check.py`: (10.1)-(10.3), v' > 0, and 0 <= B <= pi at random points, for p = 1/2, 1, 3, 9/2.
6. The constructor's scripts `solve_curve.py`, `remez_check.py`, `second_family.py`, `check_alternation.py` were run again from a copy in /tmp and reproduce the saved values.
7. Akhiezer's product (p = 1, points of item 2 continued by the asymptotics of Corollary 6 and of (12.2)): |Omega(iy)|/(y^2 e^y) = 0.223, 0.192, 0.180, 0.177 at y = 10, 30, 100, 300 for the extremal function; |Omega(iy)|/e^y = 1.60, 2.11, 2.38, 2.47 for L = 1/2. Both converge to constants, as stated in F3.

## 6. Literature

| Item | Verdict |
|---|---|
| Theorem 1(a) | KNOWN: S. N. Bernstein (1914, 1938) for mu(p) = A(p); D. S. Lubinsky, Constr. Approx. 25 (2007), 303-366, Theorems 1.1 and 1.2, for uniqueness and convergence |
| Theorem 1(b),(c) (a = 0) | NEW AS FAR AS WE CAN TELL (the statement is the conjecture of NPVY; the method for a > 0 is their Theorem 5.1) |
| Theorem 1(d),(e), Theorems 2, 3 | NEW AS FAR AS WE CAN TELL |
| Theorem 4 | immediate from (7.5) of the source; not stated anywhere |
| Corollary 5, negative part | NEW AS FAR AS WE CAN TELL (the opposite is expected in Lubinsky's paper) |
| Corollary 5, last sentence, and Proposition 9.3 | **KNOWN**: Akhiezer 1965 (transl. 1970), Theorem 1; see F2 |
| Corollary 6 | NEW AS FAR AS WE CAN TELL (known before: y_j in [(j-1)pi, j pi], Lubinsky, Theorem 1.2(b)) |

Searches of 21 December 2026: OpenAlex lists of citing works of NPVY (6), Lubinsky 2007 (24) and Lubinsky 2017 (8 of 9 are listed), all titles; arXiv listing queries ("Bernstein constant(s)", "best uniform approximation" with |x|, "Bernstein problem", Yuditskii with "approximation", "alternation" with "exponential type"); eight web searches (text of the conjecture, the constant
together with "conformal map" and "Hilbert transform", the characterization by alternation, Akhiezer's theorem together with |x|^alpha, monotone gaps). Full texts searched for "Yuditskii", "Nazarov", "conformal", "alternation", "characterize": arXiv:1801.05008, 2103.09376, 2607.02669, 2610.31546, 2612.21879, Lubinsky 2005/2007, 2006 and 2017, Ganzburg-Lubinsky. Two unrefereed 2026 deposits on the
constants (an interval enclosure of mu(1); unimodality of a ratio of constants) were seen in abstract or summary only; they contain no structure theorem. No proof or refutation of Conjecture 7.1 was found. Not accessible: the printed version of Lubinsky 2007.

## 7. Optional remarks (no action required)

- R1. The strip identity of Section 4 (under "Section 7") could replace Step 1 of Lemma 7.1; it also gives phi(x) = x + (x/pi) int_R v dt/(t^2+x^2) directly in the limit.
- R2. The uniqueness in Theorem 1(a) also follows from x_k - pi(k-1) -> 0 and Akhiezer's theorem (F2, F3).
- R3. The uniqueness in Theorem 3(iii) uses the normalization in the closed half-plane (it gives u(x)/x -> 1). Whether psi(iy)/(iy) -> 1 is enough for L > L_0 is not discussed in the file; it is not claimed.
- R4. "Word for word" in the status paragraph should be read up to the notation phi/psi (Section 3 above).

## 8. The patch for the sheet

`code_audit_A/n155_sheet.diff` (against the current sheet, `patch -p1` from the repository root): header line, corrected "Precise restatement" with a list of the corrections to the printed text, one item on Lubinsky 2007 under "Previous results", the section "Our progress" (theorem, proof in brief, alternation points, credit, what remains, disclosure sentence exactly once), three new
bibliography entries. Tested in /tmp on a copy of the current sheet: it applies, and the result compiles with pdflatex (5 pages) without undefined references and without overfull boxes.
