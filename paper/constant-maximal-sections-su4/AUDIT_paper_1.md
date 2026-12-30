Curated by Paata Ivanisvili

# N110: paper audit 1 of paper/constant-maximal-sections-su4 (frozen draft, EX/integration/n110v2)

**Verdict: ACCEPT WITH FIXES** (one minor, two cosmetic; no mathematical error found, all theorems stay as they are).
main.tex md5 47dbb2680d9e5c6b8767df95b68f2486. Started 30 December 2026, 10:21 AM PT, finished 10:37 AM PT. The report of the other auditor was not opened.

## 1. Statements

| statement | verdict |
|---|---|
| Theorem 1.1, Corollary 1.2 | **VALID** (every step derived again; no smoothness, no closeness to a ball, no computer) |
| Theorem 1.3, Corollary 1.4 | **VALID**, given the quoted results: [Sym] Theorems 1.1, 1.2, Corollary 1.3; [N110] Theorem 39 for Sp(3), F_4; Dadok; the classification. The list (1)-(6) is complete, the smallest dimension is 9 |
| Lemmas 2.4, 2.5, 2.7, 2.8 | **VALID** |
| Lemmas 3.2, 3.3, Proposition 3.4 (concavity by hand), Lemma 3.9 (J = 64/63 - 26 sqrt2/105) | **VALID** |
| Lemma 4.1 with (4.2) (constant 6/5) | **VALID** |
| Section 7 (1) (2/5 <= gamma <= 4) | **VALID** |
| Section 7 (2), local form = (S1) of the hostile report on A16 | **VALID**, given Sections 3 to 5 of A16 (not derived again here; they have the hostile audit) |
| new Step 4 of A16, version 2 | **VALID** |
| sharp constant (S2) = item (xvii) of the sheet | **VALID** |
| sheet: (xvi), (xvii), all changed paragraphs | **VALID**, no correction needed |
| `code/check_identities.py` | runs in 3 seconds, output identical to the stored file |

## 2. Necessary corrections (old text, new text)
Every old text occurs exactly once; `n110_paper_audit_su4_1_code/apply_fixes.py` applies all three. The corrected copy builds without warnings (10 pages).

**C1 (cosmetic; Section 6, "Dimensions").** SO(7) in (1) also has dimension (7-1)(7+2)/2 = 27.
Old: `$25$ in (4) and $27$ for $Sp(4)$.`
New: `$25$ in (4), and $27$ for $SO(7)$ in (1) and for $Sp(4)$.`

**C2 (minor; reference [N110]).** The proof for Sp(3) and F_4 is not complete in `constructor_A9.md`: it uses formulas of a second folder, which the companion paper names and this one does not.
Old: `$Sp(3)$ and $F_4$ in \texttt{constructor\_A9.md}, the other proof`
New: `$Sp(3)$ and $F_4$ in \texttt{constructor\_A9.md}, which uses the formulas of the folder \texttt{targets/maximal-sections-cartan}, the other proof`

**C3 (cosmetic; `code/check_identities.py` and `.out`).** The output file has no first line "Curated by Paata Ivanisvili".
Old: `X, Y, Z, s, S, gam, p = sp.symbols('X Y Z s S gamma p')`
New: the line `print('Curated by Paata Ivanisvili')` before it; then run the program again and store the output.

## 3. Optional improvements

**O1 (Section 1.1, status of the question).** The companion paper [Sym] quotes a newer source than 2013. After `are incompatible for $c_1<c_2$'' \cite[p.~2]{NRZ13}.` add: `According to the update of Gardner's book from September 2026, parts (ii) and (iii) of its Problem~8.9 ``appear to be open'' \cite[p.~37]{Gar26}; part~(ii) is Bonnesen's question \cite[Section~4]{GRYZ12}.` and copy the two entries [Gar26], [GRYZ12] from [Sym].

**O2 (Section 7 (1)).** The bound 2/5 is sharp for this decomposition (the determinant of the moment matrix is gamma(5 gamma-2)(5 gamma-1)/432). Old: `For $\gamma\ge\frac25$ this is a sum of fourth powers of linear forms with nonnegative coefficients` New: `For $\gamma\ge\frac25$, and for no smaller $\gamma$, this is a sum of fourth powers of linear forms with nonnegative coefficients`

**O3 (sheet, "How (xvi) and (xvii) were checked").** The three points seen by fewer readers have now been derived again. After `were found by the first reader and checked by the third one.` add: `All three points were derived again by a fourth reader (30~December 2026).`

*For the merge (records, not errors):* the remarks that the paper is a draft with pending audits, on the sheet (paper entry) and in STATUS.md.

## 4. Checks, section by section (derived again; saved as I go)
- **Section 1.2:** symmetric <=> tr u^3 = 0 OK. Corollary 1.2 OK. **Section 1.4:** (1.1) and the sign argument OK; the remark on functions that are concave on all of E OK.
- **Section 2.1:** coordinates orthonormal, all six differences, Pi, W = D_3, chamber X > Y > |Z|, symmetric <=> Z = 0 in the closed chamber OK. **Section 2.2:** Weyl's formula in polar coordinates (15 = 3+12), 0 in int L, normals in t at regular points, Lemma 2.4 (density rho^14/<nu,theta>, the same normal in E and in t), Lemma 2.5 (factor 1!2!3! = 12, polynomials of degree <= 5) OK.
- **Section 2.3:** (2.6) OK; Lemma 2.7 (even part of mu = (c_2/kappa_14) sigma, mu <= 2 (c_2/kappa_14) sigma, so nu_x is regular almost everywhere) OK; Lemma 2.8 OK. No smoothness of K is used.
- **Section 3 (new proof by hand, read before only by the integrator):** Lemma 3.2 (C^1, bounded second derivatives, jump on the diagonals; div V = Pi Delta U*) OK; Lemma 3.3 (perspective of a strictly convex function, equality) OK; Prop. 3.4: Step 1 (terms with X^3, Y^3, the rest), (3.6), (3.7), (3.8), Step 3 (g is even in Z, C^1 across Z = 0), Step 4 (every single term is affine; the term with Y^4 has four forms that are positive also for Z = 0) OK; Lemma 3.9: Jacobian, 143/672, -32/672, J = 187 sqrt2/315 - (53 sqrt2/63 - 64/63) = 0.6657 OK. Own program `check_g.py`: (3.6)-(3.8) and J exactly; tangent inequality for 2000 random pairs in the chamber; mean value of g over S(E) = 0.6863 by quadrature and by Monte Carlo on Hermitian matrices.
- **Section 4, Lemma 4.1:** Step 1 (sixth derivative of |t|^5/240, 24 equal integrals, 12*24/240 = 6/5, continuity of A_K(u,.) at 0) OK; Step 2 (A_B(u,0) = kappa_14, u_theta symmetric, r^6) OK; Step 3 (period pi from (X,Y,Z) -> (-X,-Y,Z) in W; jump 240; (1-k^2)(9-k^2)(25-k^2) a_k = 240/pi for even k) OK. Own test `check_42.py` of (4.2) without Harish-Chandra's formula on the left side: three directions u, weights exp(-|x|^2/2) times 1, tr x^4, (tr x^3)^2 in place of 1_K; ratio of both sides 1.0000 for the radial weight and 1 within the Monte Carlo error (at most 0.0009) for the others.
- **Section 5, Step 1:** the normal lies in the same chamber; equality only for nu_x = x/|x| OK. **Step 2:** left side by Lemma 2.7 with phi = g; right side by Lemma 2.4 with V bounded; divergence theorem for the Lipschitz field V on K_y cap t (no terms on the walls); cyclic permutations; Lemma 4.1 OK, also for F != {0}. **Step 3:** <x,V> = Pi^2 g on the sphere OK. **Step 4** OK. **Theorem 1.1 and Corollary 1.2: VALID.**
- **Section 6:** product structure, dim E_1 >= 2, -1 in W, restricted roots of type A_r (AI, AII, type IV, EIV), D_r (SO_0(n,n), type IV), E_6 (EI, type IV), multiplicities, all dimensions ((n-1)(n+2)/2, n^2-1, (n-1)(2n+1), n^2, n(2n-1), 6+36m) OK. (The quoted results: see section 5.)
- **Section 7 (1):** p(X,0) = 0 after subtraction of a multiple of |X|^7-|Y|^7; g(X,Y,0) = X - Y^3/X^2 agrees with (3.6); gamma: the quartic gamma*Q - (Y^4+Z^4)/6 is a sum of fourth powers of forms with nonnegative coefficients exactly for gamma >= 2/5 (moment matrix: 5 gamma - 2 >= 0); mean value zero at gamma = 4.829 OK. (Own program `check_gamma.py`: det of the moment matrix = gamma(5 gamma-2)(5 gamma-1)/432; mean value 0.8656 - 0.1792 gamma.)

## 5. Known and new, quotations, sheet, formal points
- **[N110], Theorem 39 (constructor_A9.md), opened:** it is stated for G-invariant K in R^d, d >= dim E, with P_K = c_2 and M_K = c_1 on S(E), so F != {0} is included; (b) gives the ball. Hostile audit (audit_hostile_A9.md) and blind reconstruction (blind_reconstruction_A9_A10_A11.md): VALID / PROVED, given the formulas of the folder `maximal-sections-cartan`. The bibliography entry points to the right file.
- **[Sym], Theorems 1.1, 1.2, Corollary 1.3 (merged version, md5 4326a9e4), opened:** hypotheses dim E >= 2, polar, -x in Gx, P_K - M_K constant on S(E); SO(3), SU(3) near the orbit det u = 0; ball if both are constant on the sphere. All cases of Section 6 are covered.
- **Theorem 1.3, completeness of (1)-(6):** compared with the table of irreducible symmetric spaces (AI, AII, EIV, complex A; BDI with p = q, complex D; EI, complex E_6 are the only ones with restricted roots A_r, D_r, E_6; all others have B, C, BC, E_7, E_8, F_4, G_2, where -1 is in W). Complete; smallest dimension 9. In the list of the smallest dimensions SO(7) (dimension 27, as Sp(4)) is missing: C1.
- **New Step 4 of A16, version 2 (read before only by the integrator): VALID.** Derived again: l_0 of u -> f_0^(u)(x) is 24 sqrt2 F_0, F_0 = 3a+4b+3c = sum of the |x_i-x_j|; pi F_0 is divisible by abc, so Delta_E F_0 is in L^2_loc and the density argument of Step 2 applies; divergence theorem (F_0 Lipschitz, singular set of codimension 3); <grad F_0(x), N> = F_0(N) because x and N are in the same closed chamber; P_K constant on S(E) fixes the even part of mu = int S_{K_y} dy (cosine transform); normalization with the unit ball. The constants 1425/2, 120 sqrt2, 95/16 agree.
- **(S1), local form (audit_hostile_A16.md, Step 7; read before only by the integrator): VALID,** given Sections 3 to 5 of A16. Derived again: A_K in C^4 near (q,0) (Radon transform into H^7, five variables on the slice); t(u) in C^3, envelope formula, so M_K and P_K = g + M_K in C^4 near Gq; l_0(w) = 0 for w = P_K - A_K(.,0) by Lemma 53 (a) of A14 with slices (bounded integrand, limit 0 at regular points); t(u) - tau s = O(|xi|^3) because t is odd in s and invariant in Y; equality case: (x_z - x_w)(N_z - N_w) >= 0 for orthonormal z, w, sign change at p_0 = (x_i-x_j)/(x_i-x_k), so N = alpha x and K_y is a ball. The sentence in Section 7 (2) of the paper states exactly this.
- **(S2), sharp constant, and item (xvii) of the sheet (read before only by the integrator): VALID.** Derived again: ||g_k^|| <= C(L'/k)^k and |T_k(x)| <= (2|x|+1)^k give type <= 2 Lambda/e; E is real on the real line, |E|^2 = c'; Bernstein for <E,h>; angle <= sigma|x| < pi; mean value over beta is 0 on the left and c' J_0(sigma) > 0 on the right. Example: g_k/r = +-(2/k)J_k(tau) h_i, so Lambda = (e/2) tau exactly for tau = j_{0,1}; oddness and periodicity checked. V_phi(u_beta) = 2||Q(beta)||^2 (factor 2 checked).
- **Item (xvi) of the sheet, compared with the paper:** (a) = Theorem 1.1, (b) = (S1), list (1)-(6) = Theorem 1.3, all dimensions correct (9, 14, 20; 24, 35; 27, 44; 25, 49; 45, 91; 42, 78); the sentence that the theorem gives nothing new for d <= 4 is right (a factor of dimension <= 4 is transitive on its sphere, so there is a mirror hyperplane); the short proof of (a) agrees with Sections 2 to 5.
- **Dadok, Proposition 6, opened:** in substance it says that for every polar representation of a connected Lie group G on V there is a connected Lie group with a symmetric space representation on V that has the same orbits. This is what the paper uses (apply it to the complement of the fixed vectors E_0).
- **Classification:** compared with a published table of the restricted root systems (arXiv:2311.02731, Tables 1, 2): of type I only AI, AII, EIV (type A), BDI with p = q (type D), EI (type E_6); of type II the groups of type A, D, E_6. Multiplicities 1, 4, 8, 1, 1 and 2 agree with Section 6.
- **Constants of A16, Step 4:** own program `check_step4.py`, exact rational arithmetic at four random points: l_0(f_0) = 24 sqrt2 (3a+4b+3c) and l_0(f_0 - f_{tau s}) = sqrt2 Psi_tau for all powers of tau.
- **Quotations opened:** the question in the survey [ANRY23, Section 7, Problem 1] and the sentence of [NRZ13] are verbatim; the remark after Question 10 of [RYZ12] says what is quoted.
- **Changed paragraphs of the sheet** (all differences to the branch at 61d6877f3 read): summary (2), credits, how it was checked, still open, Lemma V, audit records, paper entry, four new references. Correct; the claims on the blind reader agree with the verdict table of blind_reconstruction_A16.md.
- **Novelty:** four short searches (30 December 2026); nothing on this question for bodies with symmetry, and no earlier use of a function that is concave on the chambers only. Two new papers on characterizations of the ball (arXiv:2612.37613, 2609.27192) have other hypotheses. The hedge "as far as we know ... our searches were short" is right.
- **Formal points:** three pdflatex runs without warnings, 10 pages; the text of the frozen PDF is equal to my build page by page; author and pdfauthor correct; acknowledgments sentence correct, no other product name, no e-mail address; all 17 references are cited and exist.
- **Not opened or not derived again:** the books [Hel78], [Bou68], [Sch14], [Gar06] and the papers [HC57], [IZ80], [Bon26] (the places cited there are not verified; Harish-Chandra's formula itself is confirmed by `check_42.py`); Sections 3 to 5 of A16; the proof of Theorem 39 (statement, structure and both audit records read).
