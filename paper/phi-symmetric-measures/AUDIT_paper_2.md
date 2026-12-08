# Paper audit 2 — paper/phi-symmetric-measures

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Audited version: `main.tex` md5 29fba21cf8adfce82f96af9c45eb93b1 (852 lines), `main.pdf` md5 d978f08a513a018e6c2db1852d7faf05 (19 pp.).
Started 2026-12-08 14:33 UTC. Scratch: `code_audit2/`.

Status: COMPLETE (finished 15:05 UTC). No file other than this report and `code_audit2/` was written; no git command
that writes was used.

## Verdict
**PASS WITH FIXES.** I found no mathematical error. Theorems A–E, Corollary F (as the conditional statement it is), the
counterexamples and §7 are correct; the expectation of [JNT, §4] is quoted verbatim and genuinely refuted for every
admissible phi; the credits are accurate; the build, metadata, author line and acknowledgment are as required. Three short
text fixes are required: a false clause in the abstract, an attribution to [Ma2] stated as fact although the paper says
[Ma2] was not consulted, and an incomplete justification at line 97.

## Required fixes
Each target string occurs exactly once in `main.tex` (checked with grep).

1. Abstract (line 51). The clause "its support is not symmetric about each of its points" is false for part of the family it
   describes: if all three weights are positive the support is the whole lattice A#, which is symmetric about each of its
   points (the failure is in the weights), and for exceptional weights the measure is even in J_2 up to translation
   (Proposition 5.6). The body (line 119) states it correctly. Replace
   `is $\varphi$-symmetric for every $\varphi$, but its support is not symmetric about each of its points; the reason is a rotation by $2\pi/3$ about every point of the support.`
   by
   `is $\varphi$-symmetric for every $\varphi$, because the rotation by $2\pi/3$ about any point of the support preserves it; but, unless the three weights are equal or two of them vanish, it is not invariant under the point reflection about each point of its support, and for the hexagonal tiling the support itself is not symmetric about each of its points.`
   (The new claims are Lemma 5.1(b), Lemma 5.4 and the remark after Proposition 5.2.)

2. §1.5, line 153. Line 144 says "we have not consulted \cite{Ma2}", but line 153 asserts as a fact that Theorem A for
   symmetric measures "is obtained in the proof of \cite[Lemma~3.6]{Ma2}"; the only source is a commented-out passage of the
   JNT source (TeX lines 912–923, here line 915). Replace
   `and it is obtained in the proof of \cite[Lemma~3.6]{Ma2}.`
   by
   `and a passage that is commented out in the \TeX{} source of arXiv:1612.04754v1 (lines 912--923) says that it can be obtained by repeating the proof of \cite[Lemma~3.6]{Ma2}.`
   (If someone checks [Ma2, Lemma 3.6] directly, the original wording may stay and line 144 should be adjusted instead.)

3. §1.2, line 97. Membership of admissible phi in F needs phi = 0 on (b_phi, oo), which is not stated, and positivity on
   [0, b_phi) is attributed to monotonicity although it holds by the definition of b_phi as an infimum. Replace
   `and $\varphi>0$ on $[0,b_\varphi)$ by monotonicity.`
   by
   `$\varphi>0$ on $[0,b_\varphi)$ by the definition of $b_\varphi$, and $\varphi=0$ on $(b_\varphi,\infty)$ because $\varphi$ is non-negative and non-increasing.`

After the fixes: recompile (four passes), check that the log is still clean and update the md5 sums and, if it changes, the
page count in STATUS.md. Test: the three replacements applied to a copy in `/tmp/audit2_fixtest/` compile in four passes with
no warning, undefined reference or bad box (the only match for "warning" in the log is the banner of the infwarerr package, as
in the original build); still 19 pages; Title and Author metadata unchanged.

## Optional suggestions (not required)
- O1 (line 631, clarity). "only [JNT, Lemma 4.1] ... assumes power growth" could be read as a statement about all of JNT §4,
  where Lemma 4.6 also assumes power growth (as line 150 says). Replace
  `only \cite[Lemma~4.1]{JNT}, which is not used, assumes power growth.`
  by
  `of \cite[Lemmas~4.1--4.4]{JNT}, only \cite[Lemma~4.1]{JNT}, which is not used, assumes power growth.`
- O2 (line 144). Mattila's own survey restates the planar description in §10.3 ("Every non-discrete symmetric measure is
  either ..."), which also covers the dichotomy used in Corollary F. One could replace
  `we use his result in the form in which it is stated in \cite[p.~283]{Ma1} and \cite[\S1]{Vi}, and we have not consulted \cite{Ma2}.`
  by
  `we use his result in the form in which it is stated in \cite[p.~283]{Ma1} and \cite[\S1]{Vi} (see also \cite[\S10.3]{Ma3}), and we have not consulted \cite{Ma2}.`
- O3. Huovinen and Kirchheim–Preiss are not cited, so there is nothing to describe inaccurately. Neither is needed for any
  claim. Huovinen's classification concerns the kernels z^k/|z|^{k+1}, k odd (recalled in [Vi, §1]); it contains continuous
  three-direction configurations but, as far as I could see, no connection between the honeycomb vertex set and symmetric
  measures in Mattila's sense, so the novelty sentence of §1.5 stands.
- O4 (STATUS.md, not the paper). Correct "Lemma 4.1 (the only lemma of §4 that assumes power growth)": Lemma 4.6 also does.

## 1. Build, metadata, author line, acknowledgment, bibliography keys

- Fresh copy of `main.tex` in `/tmp/audit2_phi/`, four `pdflatex` passes: exit 0 each time; the log has no warning, no undefined
  reference or citation, no over- or underfull box. 19 pages, file size 497852 bytes (same as the committed PDF).
- The rebuilt PDF and the committed `main.pdf` differ in 68 bytes, all inside `/CreationDate`, `/ModDate` and `/ID`; the extracted
  texts (`pdftotext -layout`) are identical. So the committed PDF is the compilation of the audited `main.tex`, as STATUS.md says.
- PDF metadata: Title "On the structure of phi-symmetric measures: the line, the honeycomb, and growth in the plane", Author
  "Curated by Paata Ivanisvili", Creator and Producer empty, no XMP stream. `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
  (line 46) and `pdfauthor={Curated by Paata Ivanisvili}` (line 5); the rendered title page and running heads read
  "Curated by Paata Ivanisvili" (not capitalized). No affiliation, address or e-mail.
- Acknowledgment: unnumbered subsection before the bibliography (lines 811–812); the line is character-for-character the required
  one (whole-line string match, 1 hit). A case-insensitive scan of `main.tex`, the PDF text, `STATUS.md` and `code/` for
  company, lab and product names, e-mail signs and the words "bot"/"agent" finds only that line (and, in STATUS.md, a sentence
  that refers to it without naming anything). PASS.
- Bibliography: 11 items; every `\bibitem` key is cited and every cited key has an item.

## 2. Reproducibility of `code/` and independent numerics

Paper's scripts. `code/` is 32 KB on disk (`du`), six files; the md5 sums of the three scripts and three outputs agree with
STATUS.md. Copied to `/tmp/audit2_code/` and re-run: `check_exact.py` 0.4 s, `mellin_single_point.py` 0.1 s,
`check_honeycomb.py` 42.1 s, exit 0, empty stderr, and each output is byte-identical to the committed output file. Every number
in Appendix A agrees with these outputs (weight vectors, 25–57 centres, 1775–10830 shells, radius sqrt(2000)/3 with box 60, which
avoids truncation since |dm| <= 51.6 and |m| <= 6; control worst 6; D_3^+ with four centres from both cosets and radius sqrt(50);
max ratio 1.05e-12 <= 1.1e-12; controls 0.354, 0.5, 0.5 and 8.8e-17; |H| <= 6.3e-30 < 1e-29 and 0.0225, 0.0815, -1.47, -23.6).
The windows in `check_honeycomb.py` stay inside the truncation (6 + 1.8 * 8 = 20.4 < 40).

Independent script `code_audit2/audit2_numerics.py` (output `code_audit2/audit2_numerics_output.txt`, about 45 s); written
from the paper's definitions, not from the paper's code. Results:

1. Floating-point H_mu(x,t) on the patch B(0,36), all support points with |x| < 5, 37 log-uniform random scales chosen so
   that the windows stay inside the patch, weights (1,1,0), (2,1,0), (3,1,7), (1,0,0), (4,4,4), for three kernels: an
   admissible cut-off different from the paper's (1 on [0,1], 0 on [1.37,oo), transition built from exp(-1/x^2)); a
   non-monotone discontinuous member of F (b = 2.5); a signed oscillating bounded Borel function supported in [0,3.1].
   Worst relative size |H| / sum |x-y||phi| w: 2.3e-12 (admissible), 2.8e-15 (F), 2.4e-14 (signed). Controls (honeycomb
   minus the atom at v; A# with one weight doubled): 0.5 and 0.143 for each kernel. Product nu_1 = mu_(1,1,0) x Z in R^3:
   1.7e-13. (A first run with geometric scales whose end point gave r/t exactly equal to a jump of the discontinuous kernels
   produced 1e-3: rounding split one shell across the jump. This was an artefact of my test, not of the paper.)
2. Exact integer shell sums (coordinates (m,n), m = n mod 3, 9|x-y|^2 integral; patch |m|,|n| <= 60, radius <= 12) for the
   unequal weights (1,1,0), (2,5,0), (3,1,7), (11,2,5): 41–57 centres, 5289–7353 shells, no non-zero shell sum. Lemma 5.4
   pairs: 2v - 0 lies in C_2 and 4v - 0 in C_1, as used in the proof.
3. D_n^+ in doubled coordinates: n = 3, six centres from both cosets, 234 shells of radius <= sqrt(40), all balanced;
   n = 5, four centres, radius <= sqrt(6), all balanced; 2q - 0 is not in D_3^+ and not in D_5^+; for n = 4, 2q is in D_4.
4. Remark 4.6 by direct 30-digit quadrature (substitution r = e^s, not the closed form): H_mu(0,t) between 6e-36 and 1.4e-27
   for t in {0.0123, 0.37, 1, 2.9, 11.3, 57}, while the ball integrals are -1.89e-5, 0.0225, 0.0815, -1.47, -23.6, -71.6.
5. Identity (6.8) for a four-atom measure in R^2, x = (0.2, 0.1), lambda = 1.7, admissible cut-off: the direct value of
   u_lambda(x) and the tau-integral of H(x,tau) - H(x,tau/2) agree to all printed digits (-0.03876697, 0.09353676).
6. Growth constant of Proposition 5.2: max #(A# cap B(x,R)) / R^2 over 4000 random (x, R in [1,12]) is 12.7 <= 48.

## 3. Literature, quotation and credits

- Quotation. Lines 62–73 of `main.tex` agree word for word with TeX lines 832–842 of arXiv:1612.04754v1
  (`data/src/P110/main.tex`) and with p. 15 of the PDF, apart from the adapted citation labels, as the paper says (line 74).
  The commented-out earlier version of the question is at TeX lines 865–871, as stated. The admissible class is [JNT, §1.3]
  (TeX line 229), "measure" and open balls are [JNT, §2.1], (4.1) is TeX line 889, and Lemmas 4.1 (power growth), 4.2, 4.3,
  4.4 (no growth hypothesis in statement or proof), 4.6 (power growth) are as cited.
- The expectation is genuinely refuted: Question 1.2 is the quoted expectation with the quoted class, for every admissible
  phi, and the counterexamples of Theorem B satisfy H = 0 for every bounded Borel phi with bounded support (Lemma 2.3 with the
  rotation group), have power growth (4.1), and contain 0 in their support. Since they work for every phi, no reading of
  "reasonably non-degenerate" rescues the expectation (line 101 says this). The positive answer on the line holds for every
  phi in F (Corollary 3.6).
- [Ma1]: "Exercise 2 of Chapter 20" for the line, p. 283 (no description of discrete symmetric measures in the plane or of
  non-atomic ones in R^n), Theorem 20.9, Lemma 20.6, Exercises 3, 4, Theorems 2.12, 6.9 and Lemma 2.13: consistent with the
  verbatim extracts in `targets/phi-symmetric-measures/NOTE.md` (K9, K14). I had no copy of the book.
- [Vi, §1] (arXiv:1906.10866v2, downloaded to /tmp): "Mattila showed that any symmetric locally finite Borel measure on C is
  either discrete or continuous. In the latter case, it is either the 2-dimensional Lebesgue measure (up to a multiplicative
  constant) or a countable sum of 1-dimensional Hausdorff measures restricted to equidistant affine lines." Corollary F uses
  exactly this dichotomy (with "discrete" read as purely atomic, which is the weaker reading) and the list of [Ma1, p. 283]
  (which has the two weights a, b that Villa's sentence omits). The paper states both inputs as assumptions in the statement
  of Corollary F and in §1.6; it does not claim more. Villa's paper is described accurately (measures in the plane symmetric
  for more general kernels).
- [CS] (arXiv:1802.02072v1, downloaded to /tmp): §6 defines D_n^+ = D_n u (1/2 + D_n) and says it is a lattice iff n is even;
  Aut_0 D_n^+ is W(D_n) (permutations and even numbers of sign changes); Proposition 6.1: every shell Lambda_x(r) is a spherical
  3-design; Theorem 4.3: f_c-critical for all c iff (1) all shells Lambda_x(r) are balanced and (2) the shells Lambda(r) are
  weighted 2-designs. Remark 5.8 and §1.5 cite these correctly. The diamond identification is elementary and correct (D_3 is
  the fcc lattice with cubic cell [0,2]^3, q a quarter of the cell diagonal).
- [Ma3, §11] (arXiv:2112.00540v3): the section "Principal values" exists; the paraphrase at line 77 is fair.
- [JN, Proposition 9.1 and the remark after it]: checked in `data/pdf/P108.txt`; title of arXiv:1604.02014 as printed.
- Huovinen and Kirchheim–Preiss are not cited. The paper does not need them: Huovinen's kernels z^k/|z|^{k+1} are different
  kernels (STATUS X4 records that his description was not verified and is not used); [KP] in the bibliography is
  Krantz–Parks, cited only for the real-analytic implicit function theorem. Optional remark (not required): the honeycomb is
  a uniformly distributed measure, since its symmetry group acts transitively on the vertices.
- DOIs. All ten DOIs resolve on Crossref to the stated works, volumes, issues and pages (CS 15(3) 489–516; JNT 339, 60–112;
  Ma2 115(1) 1–34; MP 52(3) 482–496; Ti s2-25, 283–302; Vi 37(5) 1669–1715; Hö, KP, Ma1, Ma3 books). [Ma3] is registered
  online 2022-12-19, print 2023; fine.
- [Ma2] itself: open access only through the publisher's site, which refuses scripted access; not checked by me either.
  The paper says so at line 144 ("we have not consulted [Ma2]"), but line 153 nevertheless asserts that Theorem A for
  symmetric measures "is obtained in the proof of [Ma2, Lemma 3.6]". The only basis is a commented-out passage of the JNT
  source (TeX line 915: "by repeating of the proof of Lemma 3.6 of [Mat2], one infers that the symmetric measures supported in
  a line take one of three forms"). See required fix 2.
- The book itself. An online scan of [Ma1] (found by a web search, read outside the repository) confirms: p. 283, "Obvious
  examples of symmetric measures in R^2 are ... c L^2, c H^1 L L for any line L, and sum_m (a H^1 L (L+2mv) + b H^1 L (L+(2m+1)v))
  for any line L, any vector v != 0 orthogonal to L, and any positive numbers a and b. It was shown by Mattila [16] that in R^2
  there are no other continuous ... symmetric measures. The corresponding result in R^n is not known, nor is the
  characterization of discrete symmetric measures in R^2 (in R^1 this is an exercise)." This is exactly what Corollary F and its
  proof use (including v orthogonal to L and a, b > 0). Chapter 20, Exercise 2 is the classification on the line (c L^1,
  c delta_x, or the two-weight progression), Exercise 3 is the global half-space statement, Exercise 4 says a smooth curve
  carrying a symmetric H^1 is a line: the credits in §1.5 match. Theorem 6.9(1) (mu(A) <= 2^s lambda H^s(A)) is used
  correctly in Corollary 6.6; Theorem 2.12 and Lemma 20.6 are as described.
- [Ma3] also restates the planar description (§10.3: "Every non-discrete symmetric measure is either a constant multiple of
  the two-dimensional Lebesgue measure, or ... on a line, or a countable sum of constant multiples of the one-dimensional
  Lebesgue measures on parallel lines"); citing it would give a third, first-author statement of the input of Corollary F
  (optional suggestion O2).
- Unprinted question (JNT TeX 865–871, inside a comment environment): it asks whether every symmetric measure is
  sum f(x) H^k|(V+x) with E uniformly discrete and symmetric about its points and f symmetric (no E cap V = {0}, no 0 in supp).
  Proposition 5.6 excludes every translate of the honeycomb from such representations without assuming uniform discreteness or
  E cap V = {0}, so "the unprinted version ... has a negative answer as well" is correct.

## 4. Analytic core (independent re-derivation)

Every proof in §§2–7 was re-derived line by line. Verdicts:

- Lemma 2.1 (shell measures). (a) image of a finite signed measure; (b) uniform approximation by simple functions; (c) the
  Jordan parts agree on the pi-system {(0,r)}, which contains (0, eps) and generates its Borel sets; (d) closed balls via
  {(0,r]}. Correct. Lemma 2.2, 2.3 correct (J = TJ for the linear parts fixing x).
- Lemma 2.4. (a) sigma_y sigma_x z = z + 2(y-x); distinct planes from 2(e-e') in E cap V. (b) 2Lambda in E is uniformly
  discrete, so Lambda is discrete, E is a finite union of cosets of 2Lambda, f takes finitely many values, the minimal positive
  value m > 0 gives mu(B(z,2r)) >= N m omega_k r^k (distinct parallel planes are disjoint; also fine for k = 0), so the union
  is locally finite and closed. (c) correct. Lemma 2.5 (farthest point from q, one large t) correct. Lemma 2.6 correct
  (oddness in v - v_0, substitution v = v_0 + tz, ball formula for the support, phi~ > 0 on [0,b)).
- Theorem A. Lemma 3.1 and Corollary 3.2 (first contact; r_+ = r_- when one is positive) correct; Proposition 3.3
  (propagation of a gap; weights from l < bt < 2l) correct; Proposition 3.4 (S = R) correct: g = chi * mu is C^1,
  K_t * g = 0 by Fubini, the mean value theorem gives 0 = -2 g'(x) t^3 I + E_t with |E_t| <= 2 omega(bt) t^3 I (uses
  phi >= 0 and I > 0), then translation invariance and Riesz uniqueness. No growth hypothesis anywhere. Converse correct.
  Lemma 3.5, Corollary 3.6 (with "0 in the support" on both sides), the remark on 0, sum_{odd} delta_n and delta_1, and
  Corollary 3.7 are correct. Remark 3.8 correct, including the last sentence (the intervals (x - bt, x) increase with t, so
  t >= T suffices in Corollary 3.2(i)).
- Theorem C. Theorem 4.1 is the theorem of supports. Lemma 4.2: min supp v = s_0 (otherwise g would vanish on [0, s_0 + eta));
  u * v is the bounded function tau -> int f(tau - s) dv(s), which vanishes on (-oo, T], contradicting min supp(u*v) = s_0 < T.
  Proposition 4.3: f(sigma) = phi(b e^{-sigma}) vanishes on (-oo,0) and is positive on (0,oo); with t = (eps/b) e^tau and
  r = eps e^s, phi(r/t) = f(tau - s); the atom of rho_x at r = eps is included in [eps, oo). Correct. Corollaries 4.4, 4.5
  correct (the elementary argument for (a) => (d) is also right). Remark 4.6: the closed form and the ball integral are right
  ((1 + 2^{i gamma})/(2 + i gamma) = 0 since 2^{i gamma} = -1), the measure is non-negative and locally finite, 0 is in its
  support, and the remark correctly limits the claim to general phi in F (phi_* is not admissible) and to the pointwise
  Proposition 4.3; confirmed by direct quadrature (§2, item 4). Whether the eps-hypothesis can be dropped for admissible phi
  is not claimed either way.
- §5. Lemma 5.1 (R w_1 = w_2 - w_1, R w_2 = -w_1, Rv = v - w_1; Theta_p(C_j) = C_j) correct. Proposition 5.2 correct;
  growth constant: (2 sqrt3 + 1)^2 < 20 <= 48. Lemma 5.3, Lemma 5.4 (2j - i = k mod 3 when {i,j,k} = {0,1,2}; the
  three-weight case gives w_2 = w_1 and w_2 = w_0), Lemma 5.5, Proposition 5.6 correct. Proposition 5.7: (a) the isometry
  (Theta_{x'}, 2x'' - .) has linear part R + (-I_n) without fixed vector; (b) nu_1 part correct; nu_2 part correct
  (pi(V+e) connected in a discrete set, k < n impossible because nu(V+e) >= f(e) H^k(V+e) > 0 while V+e is H^n-null in one
  n-plane, pi injective on E from E cap V = {0}, then evaluation on (B + p') x (p'' + [0,1]^n)). Theorem B follows. Remark 5.8:
  g(D_n) = D_n and g(q) - q in D_n (an even number of -1 entries), both cosets handled, W has no fixed vector, (1,...,1) not in
  D_n^+ for odd n, lattice for even n. Correct.
- Lemma 6.1 (open pieces). G, Psi_t, Step 1 (chain rule for the Lipschitz G_t composed with h, including the points with
  h' = 0 and the single zero of h), Step 2 (scaling), Step 3 (Lebesgue–Besicovitch, layer cake with {Psi > lambda} a ball of
  radius <= b, domination by M_x b^d, singular part excluded because c(t) has a finite limit). Consequences (a), (b) correct.
- Lemma 6.3 correct. Lemma 6.4 correct, with delta/2: Step 1 is first contact; in Step 2 the induction gives l_j <= alpha_j
  and alpha_{j+1} <= alpha_j - l_j with gaps >= l_0, and alpha_j = 0 is excluded because 0 is an accumulation point of S';
  Step 3 is Lemma 6.1 in d = 1; Step 4 needs the global Proposition 4.3, as the paper says.
- Theorem D. JNT Lemma 4.4 (TeX 1003–1028) has no growth hypothesis and uses only Lemmas 4.2, 4.3 at doubling radii; with
  I_mu(B(0,R)) <= mu(B(0,2R)) the displayed inequality is right and contradicts the liminf hypothesis. Correct; sharp by the
  honeycomb. Corollary 6.6 correct ([JNT, Lemma 4.6] applies under the power growth implied by the hypothesis; H^s(S) = 0
  for s > k-1; upper density <= 2^{-s} C and [Ma1, Theorem 6.9(1)]; s >= 0 is automatic).
- Theorem E. psi >= 0, continuous, supported in [1/2, 2], not identically 0 (telescoping); w entire, (6.7) correct
  (Re(z.z) = |xi|^2 - |eta|^2, t in [1/2, 2]); u_lambda converges locally uniformly on |Im zeta| < 1 for
  lambda_0 > max(1, 8A/pi) (|xi - y|^2 >= |y|^2/2 - |xi|^2); identity (6.8) by tau = rt and Fubini with the majorant
  1_{[r/2,2r]}(tau) (also checked numerically). Lemma 6.9: grad W = -z w(z), F_kappa constant, far part by
  e^{-pi lambda_0 r^2/8} with pi lambda_0/8 > A, near part by layer cake with the majorant
  max(M_x, s_0^{-2} mu(B(x,1))) rho(eta)^2 and int rho^2 = ||W||_1/pi, the D(x) = oo case by W(1); then mu_s = 0 and
  f constant. This dilation argument correctly replaces the Fourier step (no temperedness needed). Lemma 6.10 correct
  (dominated convergence off the countably many radii with mu(dB) > 0, left continuity). Stratification: at a zero of U take
  alpha of minimal length; M_alpha lies in the regular part {D^{alpha'}U = 0, d_i D^{alpha'}U != 0}, hence locally in a
  real-analytic graph [KP, Thm 2.3.5]; the M_{alpha,m} are closed. Baire in the locally compact set G = S \ Sym(mu); the
  point y has S cap B(y,delta) inside one graph, so singular points ("stars") of Z(U) never need to be analysed. Conclusion:
  y is not isolated; if g'' = 0 Lemma 6.4 applies; otherwise a point q with g''(s_1) != 0 has a strict supporting
  half-plane (Taylor with g''(xi_s) of the sign of g''(s_1)), Lemma 6.3 makes q isolated, Corollary 4.4 makes it symmetric,
  contradiction; the remaining zeros of g'' are isolated, so y is isolated, contradiction. Correct.
- Corollary F. Uses exactly [Ma1, p. 283] (non-atomic list) and [Vi, §1] (discrete or continuous), stated as assumptions in
  the statement; the J_2 representations (E = Z v, f alternating a, b after moving 0 onto L) are right; the atomic case uses
  rho_x({r}) = 0. Correct as an implication. Converse paragraph correct (rho_x purely atomic). Corollary 6.11 correct.
- §7. Definition 7.1, Question 7.2 and Proposition 7.3(a)–(e) correct (in (b) pi(E_+) is locally finite by the proof of
  Lemma 2.4(b) and sigma_x permutes the atoms; (e) uses Corollary F, conditional as stated). Problems 1–4 are open as far as
  I know and are formulated accurately; the remarks after them are correct (Lemma 2.3 for a single non-trivial rotation about
  each point; a saddle point of a surface has no local supporting half-space).
- Scope statements (abstract, §1.6, §7) are accurate, except the abstract sentence of required fix 1.

## 5. The 13 items flagged in STATUS.md

1. Lemma 2.1(c)–(d): correct (§4).
2. Lemma 2.4(a)–(b): correct, including the finite-union-of-cosets argument and closedness (§4).
3. Corollary 3.7: correct; Theorem A applies to the tilde-phi of Lemma 2.6 because tilde-phi is in F.
4. Remark 3.8, last sentence: correct.
5. Remark 4.6: correct; closed form re-derived and confirmed by independent quadrature at six scales.
6. Proposition 5.7(b), nu_2: correct (§4).
7. Remark 5.8: correct; the W(D_n) argument works for both cosets; [CS, §6] does say that D_n^+ is a lattice iff n is even;
   the diamond identification is correct.
8. Corollary F inputs: both secondary statements checked (Villa §1 verbatim; [Ma1, p. 283] verbatim in an online scan), and
   [Ma3, §10.3] agrees. The phrase "obtained in the proof of [Ma2, Lemma 3.6]" is not supported by anything the paper's
   authors read except a commented-out JNT passage, while line 144 says [Ma2] was not consulted: required fix 2.
9. Converse paragraph after Corollary F: correct.
10. §7 formalization, Problem 2's rotation question, Problem 3's remark: correct and consistent with the examples.
11. Lemma 6.4 with delta/2 and its Step 2: correct.
12. [Hö, Thm 4.3.3] is the theorem of supports as quoted; [KP, Thm 2.3.5] is the real-analytic implicit function theorem
    (standard citation; not checked in the book); [Ma1, Lemma 20.6] as described (its condition (3) is truncated in the scan
    too, but conditions (1)–(2) and the role are clear); [JN] has no published version on Crossref, and is used only for
    context, accurately (Proposition 9.1 plus the remark after it give both directions, for odd compactly supported Lipschitz
    functions, without E cap V = {0}). The folklore sentence needs no citation.
13. Lemma 2.6, Corollary 6.6, Corollary 6.11, Remark 3.8: correct (§4).

STATUS.md itself (not part of the paper): its line "Lemma 4.1 (the only lemma of §4 that assumes power growth)" is
inaccurate, since [JNT, Lemma 4.6] (TeX 1082) also assumes power growth, as the paper itself says at line 150. Its other
factual claims (build, md5 sums, page count, 32 KB, outputs, timings, bibliography checks) are confirmed.

## Log
- 14:33 Read `targets/ROLES.md`, STATUS.md, the paper in full, the target notes (NOTE, AUDIT, constructor A, hostile audit,
  blind reconstructions A and B) and JNT §4 in the TeX source. Build in `/tmp/audit2_phi/`; §1 saved.
- 14:45–14:53 Independent numerics written and run (three bugs of my own fixed: a scale exactly at a kernel jump, a patch
  too small for the shell radius, a centre outside D_3^+); re-run of the paper's scripts in `/tmp/audit2_code/`.
- 14:50–15:00 Literature: Crossref for all DOIs; arXiv copies of [Vi], [CS], [Ma3] in `/tmp/audit2_lit/`; [JN] in
  `data/pdf/P108.txt`; an online scan of [Ma1]; [Ma2] not reachable (publisher site refuses scripted access). §§2–3 saved.
- 15:00–15:05 Analytic core, STATUS items, fixes and verdict saved. Equation numbers (6.7) (bound on w) and (6.8) (identity
  for u_lambda) checked against the compiled PDF.

## Re-review of revision 1
Re-reviewed 2026-12-08, finished 15:19 UTC. Revision checked: `main.tex` md5 355c4ff94fc30e29380e39d0b9c1c8b1 (852 lines),
`main.pdf` md5 f6c8b613a0da35884c1d008c6409812e (19 pp.), against the audited copy in commit d63dcc8 (`main.tex`
29fba21cf8adfce82f96af9c45eb93b1, `main.pdf` d978f08a513a018e6c2db1852d7faf05). Read: `REVISIONS.md`, `STATUS.md`, the
diff and the JNT TeX source; `AUDIT_paper_1.md` not read. Nothing was written except this section (build in
`/tmp/audit2_rev1/`); no git command that writes was used.

**Verdict: PASS.** The three required fixes of this audit are correctly applied (two verbatim; the [Ma2] credit with audit
1's text, which is accurate). The four other changes are correct and introduce no error, nothing else in `main.tex`
changed, the PDF is a clean build of the revised `main.tex`, and the md5 values in STATUS.md match.

### Diff
`git diff d63dcc8 -- paper/phi-symmetric-measures/main.tex` replaces seven lines (52, 95, 153, 162, 631, 638, 795): 7
insertions, 7 deletions. The word diff contains only the edits below. No other statement, constant, equation, label or
citation changed, and the preamble, the author line, the acknowledgment line and the bibliography are untouched.

### This audit's required fixes
1. Abstract, line 52 (my report said line 51; the target string was unique): my replacement text, verbatim.
2. §1.5, line 153: audit 1's text was chosen: "it is Exercise 2 of Chapter 20 of Mattila's book [Ma1]; a commented-out
   passage of the TeX source of arXiv:1612.04754v1 (lines 912--923) states that it also follows by repeating the proof of
   [Ma2, Lemma 3.6], which we have not consulted." Checked in `data/src/P110/main.tex` (arXiv v1): every non-empty line in
   912–923 begins with `%`; the lines are the proof of the commented-out lemma "Doubling at infinity" (907–910); line 915
   says "by repeating of the proof of Lemma 3.6 of \cite{Mat2}, one infers that the symmetric measures supported in a line
   take one of three forms", and lines 917–921 list cH^1|L, a single Dirac mass, and
   sum_n (a_1 delta_{x+2nl} + a_2 delta_{x+(2n-1)l}) with a_1, a_2 >= 0, which is Theorem A for phi = 1_[0,1) (a vanishing
   a_i gives a progression of step 2l with constant weights). JNT's [Mat2] is Mattila, Adv. Math. 115 (1995), the paper's
   [Ma2]. The sentence now reports what that passage states, asserts nothing about [Ma2] itself and agrees with line 144.
   Correct; it settles fix 2 in substance.
3. §1.2, line 95 (my report said line 97; the target string was unique): my replacement text, verbatim.

### The other changes
- Line 162 (§1.6 Scope) adds "and, on the line, whether the condition at the large scales t >= T alone suffices for the
  conclusion of Theorem A (Problem 4)" to the open questions. This agrees with Problem 4 and Remark 3.8 (small scales alone do
  not suffice; Corollary 3.2(i) survives with large scales only). The sentence is grammatical, and the reference compiles to
  "Problem 4".
- Line 631 (§6.3): "of [JNT, Lemmas 4.1--4.4], only Lemma 4.1, which is not used, assumes power growth." True in the TeX
  source, where section 4 numbers Lemmas 4.1–4.6 at lines 892, 927, 974, 1003, 1034, 1082 and Proposition 4.7 at 1133
  (equations have their own counter). Lemma 4.1 assumes power growth and Lemmas 4.2–4.4 do not. Lemma 4.6, which does, is
  outside the range and is described correctly at line 150. "Lemma 4.1" cannot be confused with a result of the paper,
  whose 4.1 is Theorem 4.1, and the paper uses no result of JNT §4 besides Lemma 4.4 (with Lemmas 4.2 and 4.3 inside its
  proof) and, at line 150, Lemma 4.6. This is my optional O1 in substance.
- Line 638 (proof of Theorem D): after "Translating, we may assume x_0 = 0", mu is the translated measure. Theorem A applies
  to it on L, and since the list of Theorem A is invariant under translations, the original measure is in that list on
  L + x_0. If 0 is in the original support, then 0 is in L + x_0, so L + x_0 = L passes through 0. Lemma 3.5 (the members of
  J_1 with 0 in their support are exactly the measures of Theorem A with 0 in their support) then applies on it, and a member
  of J_1 on a line through 0 is a member of J_d with the same V, E and f. Correct; it removes the earlier slip, where
  "0 in S" is automatic after the translation. The case k = 0 (c delta_{x_0}, in J_d exactly when x_0 = 0) is left to the
  reader as before, and is trivial.
- Line 795 (Problem 4): "non-zero" added. Correct: the zero measure satisfies the condition vacuously and is not in the list
  of Theorem A.

### Build and PDF
Fresh copy of the revised `main.tex` in `/tmp/audit2_rev1/`, four `pdflatex` passes: exit 0 each time. The log has no
warning, no undefined reference or citation and no over- or underfull box. The PDF has 19 pages, Title "On the structure of
phi-symmetric measures: the line, the honeycomb, and growth in the plane", Author "Curated by Paata Ivanisvili", and empty
Creator and Producer. It has the size of the committed `main.pdf` (498837 bytes) and differs from it in 64 bytes, all inside
/CreationDate, /ModDate and /ID; the `pdftotext` outputs are identical. In the compiled text the seven changed passages read
as in `main.tex`, with every reference resolved.

### STATUS.md and other files
- The md5 values match: revision `main.tex` 355c4ff94fc30e29380e39d0b9c1c8b1 (852 lines) and `main.pdf`
  f6c8b613a0da35884c1d008c6409812e, 19 pp.; audited `main.tex` 29fba21cf8adfce82f96af9c45eb93b1 and `main.pdf`
  d978f08a513a018e6c2db1852d7faf05 (recomputed from commit d63dcc8); this report defb9081764e71d0fbbe71e19fb96c56 (before
  this section). I did not check the md5 given for `AUDIT_paper_1.md`, since I do not open that file.
- The revision's edits of STATUS.md are accurate. [JNT] Lemma 4.6 (TeX 1082) and Proposition 4.7 (TeX 1133) assume power
  growth (my O4). The Credits paragraph and item 8 quote the first version's wording at line 153 exactly and describe the
  new one correctly. The list of the seven changes and their places (§1.2 after Definition 1.1, §1.5, §1.6, §6.3, the proof
  of Theorem D, Problem 4) matches the diff.
- Since d63dcc8 the revision changed only `main.tex`, `main.pdf`, `STATUS.md` and `REVISIONS.md` in this folder. `code/` is
  unchanged, and this report and `code_audit2/` are identical to the versions committed in fb64978.

### Non-blocking remarks
- History: the revised `main.tex`, `main.pdf`, `STATUS.md` and `REVISIONS.md` are in commit c3b6484, whose message is
  "packing-cantor-sums: paper drafted (14 pp.)". Commit 74c130a, whose message announces this revision, changes only files
  of two other projects. The content at HEAD is the revision checked here; only the commit messages are mixed up.
- STATUS.md, lines 18–21: the sentence "Corrected in revision 1 (audit 1 F6, audit 2 O4): ..." was inserted before the last
  item of the list "Also taken from arXiv v1 and checked in the TeX source" ("the commented-out lines 912–923 ..."), which
  now reads as part of the correction. Moving the sentence after that item restores the list.
- My optional O2 (also cite [Ma3, §10.3]) was not applied, for the reason given in REVISIONS.md; it does not affect the
  verdict.
