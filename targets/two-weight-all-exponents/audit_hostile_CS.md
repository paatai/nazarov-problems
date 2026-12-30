Curated by Paata Ivanisvili

# Hostile audit of n017_CS_audit_version.md (N017, no analogue of the Cotlar-Sadosky condition for n >= 2)

Started: 30 Dec 2026 09:47 PST. Target md5 f95d4be2857daac9ea8d5b975650037e.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| C1 (one real operator, n >= 2: all local annihilators, certificates) | **VALID** (also true for complex operators, F3) |
| C2 (vector of Riesz transforms) | **VALID** (exact list of the annihilators and a shorter proof: Step 4, F5) |
| C3 (finite analytic systems, n = 2) | **VALID** |
| C4 (individual Haar multipliers) | **VALID** |
| C5 (existence of a certificate for F = (f,Tf) is not equivalent to boundedness) | **VALID** for the operators of C1-C4 |
| Reformulation of the source condition as (a), (b) in CS.0 | **VALID WITH FIXES**: signs and factors right; the class of h is wrong on the line (with h in the usual H^1(R) only v = 0 is possible), and only one direction is shown (F1) |
| Title and "in dimension n >= 2 there is no criterion of this kind; the reason is that S^{n-1} is connected" | **NOT JUSTIFIED as worded, must be restricted** (F2, F4): for T = (R_jR_k) in R^3 there are nontrivial certificates, e.g. for u = v = |x|^{-1/2} |

No step of the proofs of C1-C5 has to be changed. Main issue: the headline. The text says of larger systems in n >= 3 "we do not know whether they are of any use for weights"; an explicit example (Step 5) shows that they are.
On the other hand certificates do not characterize boundedness for that system either (Step 8, my own supplement, not yet checked by anybody else).
Checked by re-derivation after reading the text, by one reader. Numerics (Step 7) are evidence only. Not checked: the quoted weighted theorems (Coifman-Fefferman, martingale transforms on dyadic A_2 weights), the theorem of Cotlar and Sadosky itself, and three papers that were not accessible (Step 9).

## 1. Log of the audit (appended step by step)

### Step 1. The reformulation of the source condition as (a), (b) (attack point 6)

*Signs and factors: correct.* (Hf)^ = -i sgn(xi) f^; f_+ = (f+iHf)/2 has spectrum in xi > 0. For real f: conj(f_-) = f_+, so f_+ conj(f_-) = f_+^2 = (f^2-(Hf)^2+2i f Hf)/4 and
2Re(h f_+ conj(f_-)) = (1/2)Re h (f^2-(Hf)^2) - Im h f Hf. The matrix of the source is >= 0 iff |Cu+v-h| <= Cu-v. With a = Re h/2, b = Im h/2 this is a^2+b^2 <= a(Cu+v)-Cuv, and this is exactly
diag(Cu,-v)+N >= 0 for N = (-a, b; b, a) (the determinant is (Cu-a)(a-v)-b^2). So (b) is right, with the N of the text.
*(a) <=> h analytic, n = 1.* The text proves only one direction. The other one from (2), n = 1, N = (A,B;B,D): xi and xi+eta of the same sign gives (A+D)^ = 0 everywhere (also near eta = 0), so D = -A;
eta > 0, -eta < xi < 0 gives A^ - D^ + 2iB^ = 0, so (A+iB)^ = 0 for eta > 0, i.e. h := -2(A-iB) has spectrum in [0,infinity). So for n = 1 the N with (a) are exactly those of the text, h in L^1((1+|x|)^{-L}dx) with spectrum in [0,infinity).

*The class of h: NOT right as written (to be fixed; the source footnote has the same flaw if read on the line).* From |Cu+v-h| <= Cu-v one gets Re h >= 2v >= 0. If h is in the usual H^1(R), then int h dx = 0, hence Re h = 0 and v = 0.
So with h in H^1(R) the condition holds only for v = 0; for example it fails for u = v = 1 (where h = 2 works). H^1 must be read as H^1 of the disc: on the circle u, v in L^1(T), h in H^1(T); on the line the class of the h with h(x)(x+i)^{-2} in H^1(R)
(for int u(1+x^2)^{-1}dx < infinity; then |h| <= 2Cu gives the integrability). Exact text: see the list of fixes, F1.
- 09:54: step 1 saved

### Step 2. Section CS.1 and Theorem C1 (attack points 1, 2)

| Step | What I checked | Result |
|---|---|---|
| polarization, complex extension | a complex f with f^ in C_c^inf(R^n minus 0) is f_1+if_2 with f_1, f_2 in S_0 | correct |
| (2) | tensor products f^(xi) conj(g^(xi+eta)) span a dense subspace of C_c^inf{xi != 0, xi+eta != 0}; N^(eta) times a smooth function is defined there; the domain CONTAINS eta = 0 | correct |
| Lemma 1 | choice of xi_i with an invertible matrix, supports away from 0 and -eta_0, M(eta) continuous | correct; gives supp N^ in {0}, so N is a polynomial, nothing more |
| Lemma 2, 3 | translations, dilations; symbol of a constant N is real and even | correct |
| eta = 0 | polynomials are treated separately: top part and derivatives; a LINEAR annihilator l(x)N^0 is excluded through c.grad m = 0 | correct; so every polynomial of positive degree is excluded for one operator |
| C1, first half | (5) for complex A, B, D: real and imaginary part are real multiples of the equation of one circle/line, because two different ones meet in at most 2 points and Gamma is infinite; E(z,w) = 0 on it only for z = w; then m(xi) = m(xi+k eta_0) | correct |
| (iii), linear part | mu = (m-s)/rho: i(c.grad mu)conj(mu) is real and even | correct |
| (ii), linear part | real part -(1/2) int (c.grad q)|f^|^2, c.grad q even | correct |
| certificates | (iii): v < b if s != 0, Cu >= b rho^2 | correct (only necessity is claimed) |
| growth | only "N is a tempered distribution" is used. The growth condition is no restriction: if int |N||f|^2 < infinity for all f in S_0, then f -> (int |N|f^2)^{1/2} is a finite lower semicontinuous seminorm on the Frechet space {supp f^ in K}, hence continuous (Baire); apply it to the translates of one f and integrate over the translation: int |N|(1+|x|)^{-L}dx < infinity | fine; one sentence could be added |

*Second proof of C1 (my own, as a control).* Test with f = chi(x)cos(lambda x.omega), chi^ in C_c^inf, lambda -> infinity: A(x)+2B(x)Re m(omega)+D(x)|m(omega)|^2 = 0 for a.e. x and all omega. So N(x) = b(x)N^0 with a FUNCTION b (or N = 0).
Then int b(|(T-s)f|^2-rho^2 f^2) = 0 (resp. int b f(T-s)f = 0) says that multiplication by b commutes with T, i.e. b^(eta)(m(xi)-m(xi+eta)) = 0; so b^ lives at 0, and [l,T] has the symbol i c.grad m != 0. Hence b is constant. Same result.
So for one operator the rigidity is: a pointwise linear-algebra condition plus "only constants commute with T". The true reason is that (Re m, |m|^2) takes more than one value; for the Hilbert transform it is the single point (0,1).
- 10:09: step 2 saved

### Step 3. Complex operators, circles (attack point 3)

C1 assumes m(-xi) = conj m(xi), that is, T maps real functions to real functions. The Beurling-Ahlfors transform (m = exp(-2it) in the plane) is NOT covered by C1 as stated; it is covered only by C3 (n = 2, M = 2, symbols cos 2t, sin 2t), and the text does not say so.
A complex certificate (Hermitian N for (f,Sf), f complex) gives a real 3x3 certificate for (f, Re Sf, Im Sf), f real; so C3 does exclude it. For complex operators and n >= 3 the text says nothing.
*C1 holds for all complex symbols, with the same proof (checked):* fix eta_0; (3) becomes z_00+z_01 m(xi)+z_10 conj m(xi+eta_0)+z_11 m(xi)conj m(xi+eta_0) = 0 with four independent numbers; for xi -> infinity z_00+z_01 z+z_10 conj z+z_11|z|^2 = 0 on Gamma.
The space of these vectors is invariant under conjugation, so it is spanned by equations of real circles and lines; Gamma is infinite, so it has dimension <= 1, and the vector is lambda(alpha, beta, conj beta, delta) for the one circle |z-s| = rho, s complex, or line Re(beta z) = -alpha/2 that contains Gamma.
On the circle E = (z-s)conj(w-s)-rho^2, on the line E = i(Im beta z - Im beta w); both vanish on it only for z = w. The linear part: i(c.grad mu)conj mu = 0, resp. c.grad q = 0 (now |f^|^2 is arbitrary, no parity is needed). Text: fix F3.
For Beurling-Ahlfors: s = 0, rho = 1: a certificate exists if and only if v <= b <= Cu for a constant b. Numerically (below) also the real 3x3 system has only N = (c_0+a.x)diag(1,-1,-1).
- 10:09: step 3 saved

### Step 4. Theorem C2 (vector of Riesz transforms, all n >= 2)

| Step | What I checked | Result |
|---|---|---|
| (6), D = -A | sign -iB.(omega-omega'), omega^T D omega' ; complex symmetric D | correct |
| all pairs 0 < phi' < phi < pi | xi = r omega, r > 0 free, |eta_0| fixed: the direction of r omega+|eta_0|e takes every value between 0 and phi | correct, also for n = 2 (nu is unique up to sign) |
| A sin(delta) = i(-(B.e)sin tau+(B.nu)cos tau) | left side depends only on delta, right side only on tau | correct; Z = 0 |
| form of N | constants: D = -A 1, B free; hence N = alpha diag(1,-1,..,-1)+beta | correct |
| certificate: q = -alpha is constant | top degree part is even and >= 0; averaging over O(n), R(f o g) = g^{-1}(Rf) o g; g = -1 kills beta because the degree is even; radial f^: L_1^e = L_0^e fails because of the term e(n-1)r^{-2}(-1)^{e-1}d_r^{2e-2} | correct for all n >= 2 |
| converse | N = b diag(-1,1,..,1) | correct |

*Exact result, shorter proof (own derivation).* The local annihilators are EXACTLY N = (c_0+a.x)diag(1,-1,...,-1)+Sum_k (c+Omega x)_k(E_{0k}+E_{k0}) with Omega antisymmetric: a space of dimension (n+1)(n+2)/2, the Killing fields of R^{n+1} on the boundary (this makes the remark after the proof precise).
Degree 1: alpha = a.x is free since Sum omega_k d_j omega_k = 0. For beta = Mx the form is a multiple of int Sum M_{kl}(delta_{kl}-omega_k omega_l)|f^|^2 dxi/|xi|, so tr M = omega^T M omega for all omega, sym M = (tr M)1, tr M = n tr M, hence sym M = 0.
Degree 2: the first derivatives of beta are Omega^{(j)}x with Omega^{(j)}_{kl} symmetric in j,l and antisymmetric in k,l, so beta = 0; for alpha = x^T Q x the form is a multiple of int (tr Q-omega^T Q omega)|f^|^2 dxi/|xi|^2, so Q = (tr Q)1 and Q = 0 (n >= 2).
Degree >= 3: all derivatives of order (degree-2) vanish. For a certificate q = -alpha is affine and >= 0, so constant: the averaging argument is not needed.
The same computation shows that for a proper subset of the R_j a certificate exists only if v = 0 (extend N by zero; the missing diagonal entry gives alpha = 0).
- 10:10: step 4 saved

### Step 5. Theorem C3 and the difference between n = 2 and n >= 3 (attack point 4)

C3: the pairs (phi,phi') fill an open set; the function is real-analytic on R^2, so it vanishes identically; linear independence of the m_j (over R or C is the same because m_j(-xi) = conj m_j(xi)) gives Z = 0. Correct. It gives more than is said: with the weight 0 for auxiliary operators, diag(Cu,-v,0,..,0)+N >= 0 still gives v <= N_11.
So in the PLANE also auxiliary operators with analytic symbols do not help.

**For n >= 3 the picture is different, and this contradicts the headline.** CS.6 (2) says of the larger systems: "We do not know whether they are of any use for weights." They are. n = 3, f = -Laplace g, G = D^2 g, so R_jR_k f = G_jk. The cofactor matrix of a Hessian is divergence free, so for EVERY vector field w (locally W^{1,1}, polynomial growth)
   int E : cof(D^2 g) dx = 0, E = sym grad w.   (*)
Take w = x|x|^{-a}, E = |x|^{-a}(1-a e e^T), e = x/|x|. For trace-free G: -E:cof G = |x|^{-a}( (1-a)|G|^2/2 + a|Ge|^2 ), which is >= c|x|^{-a}|G|^2 with c > 0 if and only if -3 < a < 1 (|Ge|^2 <= (2/3)|G|^2). Hence for suitable M, C (Cauchy-Schwarz for the trace part)
   C|x|^{-a}(tr G)^2 - |x|^{-a}|G|^2 - M E:cof G >= 0 for all symmetric G.
So for T = (R_jR_k)_{j<=k} in R^3 (with f = -tr G: use the independent entries, or add a multiple of (f+tr G)^2) there IS a certificate for u = v = |x|^{-a}, -3 < a < 1, in particular for the weights |x|^{-1/2} that are not locally bounded. It also is a certificate with auxiliary operators for the single operator R_1R_2.
(For n > 3 the same works for small a > 0 with the polarized third elementary symmetric function of (grad w, D^2 g, D^2 g).) So "in dimension n >= 2 there is no criterion of this kind; the reason is that S^{n-1} is connected" is not justified, and as a statement on the size of the set of the N with (a) it is false for such systems.
- 10:10: step 5 saved

### Step 6. Theorem C4 (Haar multipliers) and Corollary C5 (attack point 5)

| Step | What I checked | Result |
|---|---|---|
| (8)-(10) | disjoint I, J trivial; h_I^2 = 1_I/|I|; h_I constant on J | correct |
| B = 0, D = -A | J with strict ancestors of both signs: (10) with eps_I = eps_J, plus (9) on J, gives the relation with eps_J on both halves J'; (9) on J' gives it with eps_{J'}; if eps_{J'} != eps_J both means vanish; infinitely many such J' at a.e. x; Lebesgue along dyadic intervals (N integrable) | correct |
| form of A | (1-eps_I eps_J)<A,h_J> = 0; for J in K in script K there is always a strict ancestor of the opposite sign ([0,1) or K); for J not inside a K nothing is required | correct, "exactly" is right |
| converse | N = A diag(1,-1), A constant on each K: all conditions (8) hold | correct |
| certificate | v <= A <= Cu | correct |
| C5, C1-C3 | |x|^{-a} in A_2 for 0 < a < n; not locally bounded; C1: v = 0 or v <= b; C2: v <= b; C3: v <= N_11 | correct |
| C5, C4 | u_0 = x^{-1/2}/2: means 1 and 4/3; every dyadic I not inside a K is up to a null set a union of K's, product 4/3; for I inside K the product of u_0 | correct |

Remark: f runs through finite Haar sums, so constants are excluded; with constants the class of annihilators would only be smaller. The hypothesis "infinitely many sign changes a.e." is needed (on a part where the sign is constant T is +-I).

### Step 7. Numerical control (evidence only)

`polynomial_annihilators.py`, `polynomial_annihilators_3d.py`: dimension of the space of polynomial N of degree <= d with (a), from the null space of the matrix of the integrals for many random wave packets.
| operator | expected | found |
|---|---|---|
| Hilbert transform, n = 1, d = 1, 2, 3 (calibration) | 2(d+1) | 4, 6, 8 |
| R_1; R_1R_2; generic m (n = 2, d = 1, 2, 3) | 1; 0; 0 | 1; 0; 0 for each d |
| unimodular m; circle with s != 0 (n = 2, d = 1, 2, 3) | 1; 1 | 1; 1 for each d |
| Riesz vector n = 2, d = 1, 2, 3 | 6, 6, 6 | 6, 6, 6 |
| Riesz vector n = 3, d = 0, 1, 2 | 4, 10, 10 | 4, 10, 10 |
| Beurling-Ahlfors as a real system, n = 2, d = 1, 2, 3 | 3 | 3, 3, 3 |
| all R_jR_k, n = 3, d = 0, 1, 2 | 6, 24, 54 (number of fields sym grad w) | 6, 24, 54 |
Honest note: my first run gave wrong dimensions (H: 2, 3, 4; R_1: 0; Riesz n = 2: 4), because I had normalized columns that vanish identically (int f R_1 f = 0) by their rounding error; after normalization by the integrals of the absolute values all numbers agree. The gap between "zero" and "nonzero" singular values is about six orders of magnitude or more in every case (threshold 1e-7 relative to the largest one).
`second_order_certificate.py`: the certificate of Step 5 exists pointwise for a = 0.25, 0.5, 0.9, -1, -2.5 and was not found for a = 1.1; `second_order_convergence.py`: the integral (*) tends to 0 with the expected quadrature order 3-a (a = 0.5: 2.51; a = 0.9: 2.11).
- 10:12: steps 6, 7 saved

### Step 8. Supplement (own derivation, not in the text; needs its own check before it is used): second order Riesz transforms in R^3

**S1.** n = 3, F = (f,R_jR_kf), f = -Laplace g, G = D^2 g. The local annihilators are, modulo forms that vanish on f = -tr G, exactly N ~ A(x):cof G with A = sym grad W', W' an arbitrary field.
*Proof.* Wave packets give q_x(omega omega^T) = 0 for a.e. x and all omega, q_x the form of N(x) on {(-tr G,G)}. Quadratic forms on Sym_3 (dimension 21) that vanish on all omega omega^T are the A:cof G (dimension 21-15 = 6). Polarized: cof(xi xi^T+zeta zeta^T) = (xi x zeta)(xi x zeta)^T,
so (a) says Sum A^_{ij}(eta)(xi x eta)_i(xi x eta)_j = 0, a polynomial in xi: curl curl A = 0 on R^3, hence A = sym grad W' (Saint-Venant).
**S2.** If diag(Cu,-v,..,-v)+N >= 0, then W = -W' satisfies v|r|^2 <= r^T(sym grad W)r <= 4Cu|r|^2 a.e. for all r. (Insert G = pp^T-qq^T, where tr G = 0, cof G = -rr^T, and G = pp^T+qq^T, where cof G = rr^T; p, q, r orthonormal.)
So W is monotone, therefore locally bounded, and |x-y| int_{[x,y]} v ds <= <W(x)-W(y),x-y> (mollify first): *the integrals of v over segments are locally bounded.*
**S3.** Hence for u = v = |x|^{-a} there is a certificate for -3 < a < 1 (Step 5), and none for 1 <= a < 3, although |x|^{-a} is an A_2 weight for -3 < a < 3. For the single operator R_1R_2 with all R_jR_k as auxiliary operators the same argument (G = e_1e_2^T+e_2e_1^T, r = e_3) bounds the integrals of v over segments parallel to e_3; again no certificate for 1 <= a < 3.
*Meaning.* For these operators certificates are far from trivial: the condition "there is a vector field W with ..." is a true analogue of the Cotlar-Sadosky condition as a SUFFICIENT condition (sym grad W in place of h in H^1), but it is not necessary. So the negative conclusion of C5 survives here, for another reason than rigidity.

### Step 9. Literature (short search, 30 December 2026)

- C. Sadosky, MSRI Publ. 33 (1998): Theorem 1.4 there is the theorem of Cotlar and Sadosky, on the circle, with h in H^1(T). Extensions in that survey: scattering systems, product of tori (Theorem 3.5: H_xH_y), symplectic spaces. The word "Riesz transform" does not occur in it.
- Cotlar-Sadosky, Studia Math. 53 (1975), last remark: "the most important question is to extend the above considerations to L^p and R^n". Cruz-Uribe, Martell, Perez (Adv. Math. 2007), introduction: their condition "does not readily extend to higher dimensions and general singular integrals". Both should be quoted; they show that the question was asked (the first one for one measure, by moment theory).
- Cotlar-Sadosky, Lecture Notes in Math. 908 (1982): abstract says one-dimensional periodic case. Arocena-Cotlar-Sadosky (Adv. Math. Suppl. Stud. 7A, 1981), Arocena-Cotlar (LNM 908) and Dominguez (1990) were NOT accessible; they should be looked at before a claim of novelty.
- Null Lagrangians: Tartar's condition is (4); constant coefficients only: Guerra-Raita, Arch. Ration. Mech. Anal. 2022 (they mention, but do not treat, null Lagrangians with lower order terms). Killing fields and quadratic conservation laws of the Laplace equation (Noether, Olver): the exact form of C2 (Step 4) is the boundary version of that classification. For one operator the rigidity is "only constants commute with T", which is elementary (see the second proof in Step 2).
- No paper with the statements C1-C5 was found. I would call them new observations with short proofs, not deep theorems.
- 10:12: steps 8, 9 saved

### Step 10. Fixes, with exact text

**F1 (to be fixed; class of h).** In CS.0 after the quotation of the footnote: "This is meant on the circle: u, v in L^1(T), h in H^1(T) (Cotlar and Sadosky; Theorem 1.4 in Sadosky's survey, MSRI Publ. 33). On the line, if int (u+v)(1+x^2)^{-1}dx < infinity, H^1 has to be read as the class of the h with h(x)(x+i)^{-2} in H^1(R) (conformal map).
With the usual H^1(R) the condition would imply Re h >= 2v >= 0 and int h dx = 0, hence v = 0." And after formula (1): "Conversely, for n = 1 every N with (a) is of this form: by (2) below N_11 = -N_00, and h := -2(N_00-iN_01) has its spectrum in [0,infinity). So (1) is equivalent to the original condition, with this class of h."

**F2 (to be fixed; headline).** Title: "Part CS: certificates of Cotlar-Sadosky type for one homogeneous Calderon-Zygmund operator, for the vector of Riesz transforms in R^n, n >= 2, and for individual Haar multipliers are trivial". Replace "So in dimension n >= 2 there is no criterion of this kind. The reason is that S^0 = {-1,1} is not connected, while S^{n-1} is." by:
"So for one operator, for the vector of Riesz transforms (n >= 2) and for finite systems with analytic symbols in the plane the existence of a certificate is not equivalent to boundedness. The reason, for one operator: for the Hilbert transform (Re m, |m|^2) is the single point (0,1); on the connected sphere S^{n-1} it takes infinitely many values, so (a) forces N(x) pointwise to be a multiple of one matrix, and only constants commute with T.
For larger systems in R^n, n >= 3, this rigidity fails and certificates for unbounded weights exist, see CS.6 (2)." In the ledger: "Corollary C5 (existence of a certificate is not equivalent to boundedness)" instead of "(no criterion of this kind)".

**F3 (to be added; complex operators).** After Theorem C1: "*Complex operators.* Let m in C^inf(S^{n-1}) be complex-valued, not constant, without the symmetry m(-xi) = conj m(xi); let f be complex and N Hermitian. Then the same holds: N = 0 is the only local annihilator, except if Gamma lies on a circle |z-s| = rho, s complex (then <NF,F> = b(|(T-s)f|^2-rho^2|f|^2)), or on a line Re(beta z) = c (then <NF,F> = b(2Re(beta conj(f)Tf)-2c|f|^2)), b real and constant.
A certificate exists only if v = 0, respectively v <= b <= C rho^{-2}u. For the Beurling-Ahlfors transform (s = 0, rho = 1) it exists if and only if v <= b <= Cu a.e. for a constant b. *Proof.* In (3) the four entries of Z are now independent. The space of the Z with (5) is invariant under Z -> Z^*, so it is spanned by Hermitian Z, that is by equations of circles and lines; it has dimension <= 1 because Gamma is infinite.
As before E(z,w) = 0 on the curve only for z = w. For linear b one gets (c.grad mu)conj(mu) = 0, respectively c.grad Im(beta m) = 0, since |f^|^2 is arbitrary."

**F4 (to be fixed; CS.6 (2)).** Replace "We do not know whether they are of any use for weights." by: "They are of use. Let n = 3, f = -Laplace g, G = D^2g = (R_jR_kf). Since the cofactor matrix of D^2g is divergence free, int (sym grad w):cof G dx = 0 for every vector field w. For w = x|x|^{-a}, -3 < a < 1, and trace-free G one has -(sym grad w):cof G = |x|^{-a}((1-a)|G|^2/2+a|Gx|^2|x|^{-2}) >= c|x|^{-a}|G|^2,
and this gives a certificate for T = (R_jR_k) and u = v = |x|^{-a}, also for unbounded weights. So for such systems (and for one operator R_1R_2, if auxiliary operators are admitted) nontrivial certificates exist; C1-C3 do not say anything about them."

**F5 (recommended; shorter and sharper C2).** Replace the statement by "the local annihilators are exactly N = (c_0+a.x)diag(1,-1,...,-1)+Sum_k(c+Omega x)_k(E_{0k}+E_{k0}), Omega antisymmetric (the Killing fields of R^{n+1} on the boundary)" and the paragraph "q is constant" by the computation in degree 1 and 2 of Step 4; then q = -alpha is affine and nonnegative, hence constant. The averaging over O(n) and the operators L_0, L_1 can be deleted (they are correct).

**F6 (recommended; C3).** Add: "The same bound v <= N_11 holds if only T_1 carries a weight and T_2, ..., T_M are auxiliary operators (weight 0). For the Beurling-Ahlfors transform take m_1 = cos 2t, m_2 = sin 2t (up to sign); a complex certificate for (f,Sf) gives a real one for (f, Re Sf, Im Sf), f real."

**F7 (cosmetic; growth).** Add to the definition: "The growth condition is no restriction: if int |N||f|^2dx < infinity for all f in S_0, it holds for some L (Baire's theorem for {f in S_0: supp f^ in K} and translations of one f)."

**F8 (literature).** Replace the last sentences by: "Cotlar and Sadosky (Studia Math. 53 (1975), last remark) call the extension to L^p and R^n "the most important question"; Cruz-Uribe, Martell and Perez (Adv. Math. 216 (2007)) write that the condition does not readily extend to higher dimensions. Condition (4) is Tartar's condition of compensated compactness. C2 is the boundary version of the classification of the quadratic conservation laws of Laplace's equation by Killing fields (Noether). C1 can also be deduced from (4), applied at almost every point x, and the fact that only constant functions commute with T. We did not find C1-C5 in the literature; Arocena, Cotlar and Sadosky (1981), Arocena and Cotlar (1982) and Dominguez (1990) were not accessible."
- 10:13: step 10 saved

- 10:14: audit finished; programs and outputs in `n017_CS_audit_hostile_code/`.
