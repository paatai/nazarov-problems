Curated by Paata Ivanisvili

# Hostile audit, part S4, of n054_C2_audit_version/constructor_2.md (N054): Section 4 (balance points, (0.3), (0.4), Theorem 5 (c), (d), example 4.4), Section 5, first page

Started: 30 Dec 2026 12:42 PST.

## 0. Verdicts

| Statement | Verdict |
|---|---|
| Transformation law a_j(L o Z) = L(a_j(Z)), (0.3), (0.4), number of the points a: Theorem 5 (c), 4.1 | **VALID** |
| 4.2 (what the balance point is) | **VALID WITH FIXES** (F2: the closed geodesics become circles, not the loops of Definition 5) |
| 4.3 (unique embedding if the support lies in a closed connected set of locally finite length) | **VALID WITH FIXES** (F4: one clause on the radii; a shorter argument is offered) |
| Example 4.4, second half of Theorem 5 (d) | **VALID**; the black box [D7] is replaced by a complete direct proof (Step 5 (a), F5) |
| First half of Theorem 5 (d), 3.6 | **VALID** |
| Section 5 (5.1, 5.2, 5.3-5.5) | **VALID** (wording of 5.1: F8) |
| First page | **VALID WITH FIXES**; one sentence **WRONG** as worded: "can be turned into a solution by a Moebius map if and only if there is a point a": counterexample in Step 3 (F1). Theorem 5 (c) itself has the right condition |
| "The complex solutions are exactly the items with (S), (P), (N_e), (0.2)" | **VALID WITH FIXES** (F3: up to a rotation e^{i theta}; the other atoms belong to (0.2)) |
| "Is it a solution of the problem of the sheet?" | without atoms: yes, as a description (Corollary F7), if all checks end positively; with atoms: only up to one equation at every atom, and the label must say so (three sentences in Step 7) |

No fatal point; no ALARM file. Checked by re-derivation after reading the text, by one reader. Used as stated and not checked here: Theorem 5 (a), (b), Lemmas 10 to 13, Sections 2 and 3 except 3.6, Theorems 1 to 4 of [1]. Own examples (Step 3, Step 2 (1)), the direct proof in Step 5 (a) and the Corollary F7 have been checked by nobody else.

## 1. Log of the audit (appended step by step)

### Step 1. What was read; first observations

Target md5 b62dbb134cd60395c3675406ce3101e9 (agrees). Read completely: first page, Section 0, Sections 1 to 5 (Sections 1 to 3 only for what Section 4 uses; other readers), [D7] Section 5 (black box of 4.4).

Points to be settled:
- First page: "an embedding Z can be turned into a solution by a Moebius map IF AND ONLY IF there is a point a ...": Theorem 5 (c) proves "if" only when the sharp limit (0.2) exists. Is there a counterexample?
- 4.2: "the loops of the end become large circles". The loops of Definition 5 consist of a piece of psi and a piece of phi; for generic theta a_0 is not 0, and then they are not circles.
- Last sentence of Theorem 5: "the integral is an integral of 1/(x_j-Z) over the jumps of eps": the other atoms are missing.
- 4.4: the black box [D7], 5.1-5.3 rests on other unpublished texts ([B2], [6]); a direct proof is wanted.
- 12:46: step 1 saved

### Step 2. The transformation law, (0.3), (0.4): 4.1 line by line

| Step | What I checked | Result |
|---|---|---|
| (4.1) | L = 1/(z-a): both sides are (x-a)(w-a)/(w-x); w = oo, w = a (both 0); affine L | correct |
| integral for L_*nu^ at L(x) | = (1/L'(x))[P(N'_sig)-kap nu^(N'_sig)], because nu^(S^2) = 0 and an atom at oo contributes 0 on both sides, also if a is an atom | correct |
| means | N'_sig and N_rho, sig = |L'(x)|rho, differ in {||w-x|-rho| <= C rho^2}; Fubini: (1/r)int(2/rho)|nu|(...)drho <= C|nu|(B(x,3r) minus {x}) -> 0; a mean over sig in (r',2r') is a mean over rho in (r,2r) | correct |
| c'_j = (c_j-kap m_j)/L'(x_j), a_j(L o Z) = L(a_j(Z)) | 1/(L(a_j)-L(x_j)) = (c_j/m_j-kap)/L'(x_j) = c'_j/m_j; the mass is the same m_j | correct |
| x_j = oo | well defined by the law; if int|w|d|nu| < oo, then a_j = int w dnu/nu(C) (centre of mass) | correct |
| (0.4) necessary | (0.2) at all L(x_j) not oo gives c'_j = 0 | correct |
| (0.4) sufficient | only if the SHARP limit in (0.2) exists; o(r) condition: |P(N_rho)-P(N_rho')| <= (1/r)|nu|(B(x,2r) minus B(x,r)) | correct; for x_j = oo the condition o(r) is meant in the coordinate 1/z (one clause to add) |
| number of the points a | different ends have different end points (Lemma 10); a, a' both good => all x_j in {a,a'}; one end: x_1 and a_1(Z) (not x_1, as m_1 is not 0 and c_1 is finite) | correct |

*Not said in the text:* for two ends there are 0, 1 or 2 points a, and 2 only if a_1 = x_2 and a_2 = x_1 (for example Z_0 in 4.4, or the infinite cylinder in 5.2 (iii)).
*Other embeddings.* For an embedding f o Z with f holomorphic and injective near x_j the same estimate shows that (0.3) exists for f o Z if and only if it exists for Z [1/(f(x)-f(w)) = (1/f'(x))(1/(x-w)+f''(x)/2f'(x)+O(|w-x|)) near x]; for isolated ends it always exists. In general nothing is known, and nothing is claimed (5.5). Good.

*Tests* (`n054_C2_S4_audit_hostile_code/balance_tests.py`).
(1) Exact example with three ends: x = 0, 1, oo with the masses t, 1, t^2, t = e^{2 pi i/3}. Then a_1 = -m_1/m_2 = -t, a_2 = 1+m_2/m_1 = -t, a_3 = m_2/(m_1+m_2) = -t: one common balance point, not an end. L(z) = 1/(z+t) gives the solution t del_{t^2}+del_{-t}+t^2 del_0 (three point masses in equilibrium, total mass 0). For masses m_1, m_2 at 0, 1 with m_1/m_2 not e^{+-2 pi i/3} and all three masses not 0 there is no point a.
(2) One end: F = 1/((z-x_1)(z^2-1)^{1/2}), cut [-1,1], nu(C) = 0: a_1 = 1/x_1; L(z) = 1/(z-1/x_1) puts the atom at the midpoint of the ends of the arc, C(nu')(L(x_1)) = 0 (error 2e-12). This confirms 5.2 (ii).
- 12:51: step 2 saved

### Step 3. The first page: "if and only if" is false; sharp radii against means

First page: "an embedding Z can be turned into a solution by a Moebius map if and only if there is a point a of the sphere such that a_j = a for all ends whose end point is not a itself". Theorem 5 (c) says "if" only under the condition that the limits in (0.2) exist. **The condition cannot be dropped.**
*Counterexample.* Let nu_0 = t del_{t^2}+del_{-t}+t^2 del_0, t = e^{2 pi i/3} (Step 2 (1)), F = Cc nu_0; near 0 F = t^2/z+O(z). Let rho_l = 16^{-l}, al_l = 8^{-l}, G_l = {rho_l < |z| < rho_l(1+al_l), |arg z| < al_l}, l >= 1, sig = -1 on the G_l and 1 elsewhere, nu = dbar(sig F)/pi.
- nu is finite: the mass on the boundary of G_l is (1/pi)int|F||dz| <= C al_l. sig F = Cc nu. On the (locally finite, off 0) arcs of the boundaries the two limits are F and -F; so nu is a solution off its atoms, with three ends.
- The part nu_l on the boundary of G_l has the transform -2F 1_{G_l}. So at the atoms t^2, -t nothing changes, C(nu) = 0. At 0: C_r(nu_l)(0) = 0 for r < rho_l and for r >= rho_l(1+al_l), and for rho_l <= r < rho_l(1+al_l) it is (2/pi)al_l/rho_l(1+o(1)) = (2/pi)2^l in modulus (Cauchy's theorem in G_l; numerically 1.2, 2.5, 5.1, 10.2, 20.4 for l = 1..5).
- So the limit in (0.2) does not exist at 0. The means (0.3): (1/r)int_r^{2r}|C_rho(nu)(0)-C_rho(nu_0)(0)|drho <= C al_l^2/rho_l = C 4^{-l} -> 0. So a_j = oo for all three ends, a = oo is the only point with (0.4), only affine maps L are allowed, and none of them gives a solution. QED
*The bracket in 4.1 "[For single radii this is not true in general.]" is right:* take the odd function F = 1/(z+1)+1/(z-1)-1/(2z) and change the sign in G_l and in -G_l. Then C_r(nu)(0) = 0 for all r by symmetry, so nu is a solution; for L(w) = w/(1-w/2) the disc {|L(w)| <= sig} is not centred at 0, for suitable sig it cuts G_l and not -G_l, and C_sig(L_*nu)(0) is about 2^l/pi (numerically 1.3, 2.5, 5.1, 10.2 for l = 2..5). So the existence of the sharp limit is not invariant, the existence of (0.3) is. The text has no example for this remark; this one could be added.
- 12:51: step 3 saved

### Step 4. 4.2 and 4.3

*4.2.* F = -m/z+b/z^2+O(z^{-3}), q = e^{W/m}: 1/q = const(z+b/m+O(1/z)), z = const/q-b/m+O(q): correct. For L = 1/z: -z^2F = m/w-b+O(w), c = -b, a_j = L^{-1}(-m/b) = -b/m: correct.
**But "the loops of the end become large circles" is wrong for the loops of Definition 5.** A del-loop consists of a piece of an orbit of psi and a piece of an orbit of phi. If a_0 is not 0 (this is the case for all theta that are used in Theorem 5 (b), because Im e^{i theta}m_j is not 0), the piece of psi is a piece of a logarithmic spiral: for m = |m|e^{ib} |z| changes along it by the factor e^{pi|sin 2b|} (23 for b = 45 degrees). The circles |q| = const are the closed geodesics around the cylinder. So one has to say "the closed geodesics of the cylinder" (F2). The same word is used on the first page.

*4.3.* Read against [1], 5.3 (which I audited as R5):
| Step | What I checked | Result |
|---|---|---|
| limits q^+-, G_0 empty, f in SBV_loc, no jump where g != 0 | atoms are singular to length, so sum_{x_j in B(x,rho)}|m_j| = o(rho) at H^1-a.e. x; C(nu) exists H^1-a.e. on Gam also with atoms | correct |
| radii with H^1(Gam n B_{j,i}) <= 2^{-i-j} | Borel-Cantelli: H^1-a.e. x is in Omega_i for large i | correct |
| |kap|(B(x,rho)) = o(rho) | needs H^1(Gam n c_{j,i}) = 0; true for all but countably many radii, not said | one clause to add (F4) |
| "a.e. orbit leaves P up to a flux o(rho)" | the argument with (N_e) and the C_j is right: C_j = C|m_j|, and only atoms in the closure of P count for k -> oo | correct |

*A shorter argument for the last point* (it also replaces my fix F2 (iii) in the audit R5): only orbits that stay in Y = {x : Z(x) in P n Omega_i, W(Z(x)) > 0} matter, and mu(Y) <= 2 int_{W>0}|F^Om|^2dA < oo. Let H be the set of the points phi_s x, 0 < s < 1, where x runs through the points at which orbits enter P by the first side and then stay in Y for ever. The sets phi_nH, n = 0, 1, 2, ..., are in Y; they are disjoint, since an orbit that stays in P does not enter it again; and they have the same measure. So mu(H) = 0.
With this neither (N) nor (N_e) is needed in 5.3 and 4.3.
The conclusions of 4.3 ("if (0.4) has a solution a for one embedding, it has one for all"; uniqueness up to z -> az+b for given a) follow from the transformation law: correct. *Example:* three half-cylinders (F = m_1/(z-x_1)+m_2/(z-x_2)): there is a balanced embedding if and only if the three residues are proportional to 1, t, t^2.
- 12:51: step 4 saved

### Step 5. Example 4.4

**(a) The black box: a direct proof** (it uses only Riemann's mapping theorem, a capacity and Plemelj's formula; it replaces [D7], 5.1-5.3, which rests on Theorem B2' of [B2]).
*Data.* 0 < l < pi, A_1 = (-l/2,l/2), A_2 = A_1+pi; C^+ in [l/2,pi-l/2] closed, with both end points, of length 0 and positive logarithmic capacity (a scaled Cantor set); C = C^+ u (C^+ +pi); I_k the components of the complement of A_1 u A_2 u C in R/2piZ, c_k their centres.
*Surface.* X^: the half-cylinder {u >= 0} x R/2piZ without the points (0,v), v in C, with (0,v) = (0,2c_k-v) for v in I_k, and a point P at u = +oo; the half-cylinder {u <= 0} x R/2lZ, whose boundary circle consists of A_1, A_2 (without the two points between them), glued along A_1, A_2, and a point Q at u = -oo. W = u+iv is a local coordinate off the folded intervals; across them W goes into -W+const.
s: v -> v+pi (above), v -> v+l (below) is a conformal involution with the fixed points P, Q. Y = X^/s.
*Y is simply connected:* without the folded intervals it consists of two discs glued along one open arc of their boundaries; a compact set in Y meets only finitely many folded intervals; adding one of them means adding a disc that meets the rest in a half-disc (van Kampen).
*Y is not C:* Y is not compact. Let phi be a Lipschitz function with compact support in Y, phi = 1 for u >= 1. On {0 <= u <= 1} it is a function of (u,v), v mod pi, that is 1 for u = 1 and 0 near C^+; reflected at u = 0 it is admissible for the condenser with the plates {|u| = 1} and C^+. So its Dirichlet integral is >= c > 0 for all phi; in C the infimum would be 0.
*Maps.* So there is a conformal map psi of Y onto {|zeta| > 1} u {oo} with psi(P) = oo. Let g = psi-psi(Q); it maps Y onto the complement of the closed disc N of radius 1 about -psi(Q), and 0 is not in N, as |psi(Q)| > 1; g(P) = oo, g(Q) = 0. X^ -> Y is the double cover of the simply connected Y branched exactly at P, Q; so there is f on X^ with f^2 = g o pr; f o s = -f, f is injective, f(Q) = 0, f(P) = oo.
f(X^) = S^2 minus (N^+ u N^-), {w : w^2 in N} = N^+ u N^-, two disjoint closed Jordan domains with analytic boundaries, N^- = -N^+.
*Measure.* F = dW/dz on f(X^), F = 0 on N^+ u N^-; nu_N = (l/pi)del_0+the image of dv/2pi on union I_k under v -> f(0,v). For a test function phi, (dbar phi)(f)|f_W|^2/f_W = (1/2)(d_u+i d_v)(phi o f). Integrate over both half-cylinders: d_v gives 0; since C has length 0, f is continuous at (0,v) for a.e. v; so
 -int F dbar phi dA = (1/2)int_{S}phi(f(0,v))dv-(1/2)int_{A_1 u A_2}[phi(f(0,v))-phi(0)]dv = (1/2)int_{union I_k}phi(f(0,v))dv+l phi(0) = pi int phi dnu_N. [int|grad(phi o f)| < oo on bounded u by the area of the image; f decays exponentially at Q.]
So dbar F = pi nu_N, and F = 1/z+O(z^{-2}) at oo; hence F = Cc nu_N, nu_N >= 0, nu_N(C) = 1.
*Solution.* A point f(0,v), v in I_k, v not c_k, has a neighbourhood in f(X^) in which nu_N is a real analytic density on one analytic arc, and F has opposite boundary values on the two sides (W -> -W+const). By Plemelj C(nu_N) = 0 there. f(0,v+pi) = -f(0,v), so nu_N is invariant under z -> -z and C_r(nu_N)(0) = 0 for all r. QED
So the domain N^+ u N^- with F = 0 exists as claimed, 0 is an isolated atom, and F is not 0 a.e. outside.

**(b) The two embeddings.** By Theorem 5 (b) e^{i theta}nu_N has an item (M,iota,eps,Z_0) with (S), (P), (N_e), Z_0(M) = {F not 0} = f(X^) up to null sets, end points 0, oo.
| Step | What I checked | Result |
|---|---|---|
| h injective on S^2 minus N^+ | |z-p| >= d there, so |(z-p)(w-p)| >= d^2 > |eta| | correct |
| Z_1 = h o Z_0 is an embedding | orbits stay in the closure of f(X^), where h is smooth; (E2) by injectivity | correct |
| (S), (P), branch, (N_e) | (S), (P) and the variation of eps are conditions on M; (N_e) with h(V_{k,j}) (or 5.1) | the same for both |
| a_1(Z_0) = oo, a_2(Z_0) = 0 | (0.2) at 0; L = -z maps nu^ to itself, a_2 is not x_2 = oo; also: centre of mass | correct |
| a_2(Z_1) = 0 | F_1(zeta) = F(z)/h'(z) = 1/zeta+O(zeta^{-3}) | correct |
| a_1(Z_1) = -eta/p+(p^3/eta)(1-eta/p^2)^2 | constant term -m h''(0)/2h'(0)^2, h''(0) = -2eta/p^3 | correct; numerically for two pairs (p,eta), error < 2e-12 |
| no a with (0.4) | a = oo: a_1 finite; a = h(0): 0 = -eta/p; other a: (p^2-eta)^2 = eta^2, so p^2 = 2eta or p = 0 | correct |
**Verdict: VALID.** The example proves the second half of Theorem 5 (d).
- 12:53: step 5 saved

### Step 6. Theorem 5 (d), first half (3.6), and Section 5

| Statement | What I checked | Result |
|---|---|---|
| Theorem 3 with ends | [1], Section 4 uses k_0 in L^1 with total mass 1 (sigma-finite), orbits with int k_0 < oo and periodic orbits are both treated in 4.1; Z has finite energy; {Z = z} invariant | correct |
| Theorem 4 (a) for solutions off atoms | choose L with L^{-1}(oo) no atom of either measure; F^2 fixes nu(C) up to the sign; same flows by 3.5 | correct |
| converse, ends for eps' | (1.1) with n_phi(eps')+n_psi(eps'); a.e. half-orbit in A_j has finitely many jumps; small loops without jumps meet almost all half-orbits, so eps' is one constant deep in A_j; if it is -1, iota A_j is an end of the other kind with the same t_0, a_0 and the residue -m_j | correct |
| Theorem 4 (b), (c) | (b) is local; (c) = 4.3, Step 4 | correct |
| second half | Step 5 | correct |
| 5.1: {Z_1 in D_1} = {Z_2 in D_2} | M' is invariant and has positive measure; a chain of typical orbits meets c u iota c exactly when its image meets J_i (1.3); the crossings are transversal, Z_psi = iZ_phi for both, D_i is right of J_i for forward ends (left for backward ends) | correct |
| 5.1: (N_e) for one embedding => for all | for fixed j the V_{k,j} lie in the disc of any given small loop for large k; the discs for Z_2 shrink, too (Lemma 10) | correct; "a condition on (M,iota) and its ends" should read "(M,iota,eps)", since ends are sets in M_+ |
| 5.2 (i) | P/rho ~ c/z, two points over oo, exchanged by iota | correct |
| 5.2 (ii) | isolated end: (0.3) and (0.2) exist for all L; a = a_1(Z); test (2) in Step 2 | correct |
| 5.2 (iii) | F = m/(z-x_1)-m/(z-x_2): c_1 = -m/(x_1-x_2), a_1 = x_2, a_2 = x_1; result m del_x | correct |
| 5.2 (iv), (v) | for nu >= 0 F = 2dU/dz, U -> -oo at atoms of positive mass, +oo at negative ones | correct as remarks |
| 5.3 | [D7], 5.1-5.3 quotes Theorem B2' of [B2] and more; not in the list | superfluous after Step 5 (a) |
| 5.4 (9) | true, example in Step 3 | correct |
| 5.5, "not claimed" | agrees with what is proved | correct |
- 12:53: step 6 saved

### Step 7. The first page; the description; the sheet

| Sentence (first page) | Result |
|---|---|
| atoms and total mass are the same thing on the sphere; no equation at oo | correct (Lemma 11, re-derived) |
| "Every surface with ends, a branch and an embedding Z gives a measure with C(nu) = 0 off its atoms" | (N_e) is missing (F6) |
| "the loops of the cylinder become large, almost round circles", centre a_j; for oo the centre of mass | true for the closed geodesics, not for the loops of Definition 5 (F2) |
| "The equation says that a_j = oo" | (0.2) implies it; the converse needs the existence of the sharp limit (F1) |
| a_j(L o Z) = L(a_j(Z)) | correct |
| "can be turned into a solution by a Moebius map if and only if there is a point a ..." | **WRONG as worded** (Step 3, F1) |
| one end: always possible; three or more ends: at most one way | correct (up to z -> az+b) |
| same surface, same branch, one embedding balanced and the other not | correct (4.4) |
| "its ends have a common balance point" | not exact: an end that is sent to oo is excepted (for the infinite cylinder a_1 = x_2, a_2 = x_1, and there are solutions) (F6) |
| "What is free, what is not given: as in [1]" | incomplete: with atoms the surface is restricted further. Example: for three half-cylinders without jumps only residues proportional to 1, t, t^2 occur (F6) |
| nu(C) not 0, no atoms: one end, no equation | correct |

**"The finite complex measures with C(nu) = 0 |nu|-a.e. are exactly the items with (S), (P), (N_e) that satisfy (0.2)."** *VALID WITH FIXES.* (i) Theorem 5 (b) gives an item for e^{i theta}nu, theta outside of a countable set, not for nu itself; so: "nu is a solution if and only if for some theta (then for all but countably many) e^{i theta}nu is given by such an item". (ii) (0.2) is not only "an integral of 1/(x_j-Z) over the jumps of eps": the other atoms contribute sum m_l/(x_j-x_l) (F3). With this it follows from (a) and (b) [checked by other readers].

**Is it honest to call this a solution of the problem of sheet N054?** The sheet asks: "Characterize the finite (positive or complex) measures nu on C such that C(nu)(z) exists and equals 0 for |nu|-almost every z. In particular, under which conditions on nu does this force nu = 0?"; its reading of a full answer is a list of objects that one can choose, with a rule that makes measures from them.
1. *Without atoms* (the class of Melnikov, Poltoratski and Volberg) yes, as a description: exactly the surfaces with at most one end, sent to oo, a branch and an embedding occur, and no equation remains; this is an answer of the same kind as Theorem 1 for positive measures, provided that all checks of both texts end positively.
2. *With atoms* it is a reduction and not a solution: at every atom the equation C(nu)(x_j) = 0 itself is left, for purely atomic measures the theorem adds nothing to the definition, and by 4.4 this rest cannot be read off from the surface; so the label has to say "with atoms: up to one equation at every atom", as it does for positive measures.
3. In both cases it is a parametrization and not a test: the embedding contains the measure and is not described when it is not unique, it is not known which surfaces have a branch of finite variation (or, with atoms, a balanced embedding), and the second question of the problem is answered on the sheet by (4) and (I)(d), not by Theorem 5.
- 12:54: step 7 saved

### Step 8. Fixes, with exact text

**F1 (first page, to be fixed).** Replace "The equation says that a_j = oo." by "The equation says that a_j = oo and that the limit in (0.2) exists." Replace the sentence "So an embedding Z can be turned ... has to be sent to oo (...)" by: "So an embedding Z can be turned into a solution by a Moebius map if and only if there is a point a of the sphere such that a_j = a for all ends whose end point is not a itself, and the limits in (0.2) exist after a has been sent to oo (if a is an end point, this end becomes the total mass of nu). The limits exist if the atoms are isolated, or if |nu|(B(x_j,r)\{x_j}) = o(r); in general this is a condition of its own (example in 4.1)."
In 4.1 after "[For single radii this is not true in general.]" add the two examples of Step 3.

**F2 (4.2 and first page, to be fixed).** 4.2: "*If x_j is sent to oo by a Moebius map, the closed geodesics around the cylinder become large circles, up to o(1), and a_j becomes their centre.*" and in the proof "The flat metric is |m||dq/q|, so the closed geodesics are the circles |q| = const (the loops of Definition 5 are not closed geodesics if a_0 is not 0), and their images are circles about -b/m up to O(q)." First page: "then the closed geodesics around the cylinder become large, almost round circles".

**F3 (last sentence of Theorem 5, to be fixed).** "So a finite complex measure nu, not 0, satisfies C(nu) = 0 |nu|-a.e. if and only if for some theta, and then for all theta outside of a countable set, e^{i theta}nu is given by an item with (S), (P), (N_e) that satisfies (0.2). (0.2) is a condition on Z: the integral is the sum of the m_l/(x_j-x_l) over the other atoms with |x_l-x_j| > r and of the integral of 1/(x_j-Z) over the jumps of eps with |Z-x_j| > r."

**F4 (4.3).** After "<= 2^{-i-j}" insert: "and H^1(Gam n c_{j,i}) = 0 (this excludes countably many radii)". Recommended: replace the argument "A.e. orbit leaves P, up to a flux o(rho)" by the shorter one in Step 4; it also works in [1], 5.3 in place of the argument with (N).

**F5 (4.4 and 5.3, recommended).** Replace "We use [D7] ..., N^- = -N^+ with analytic boundaries, the lines of nu_N cover ... Cc nu_N = 0 on N^{+-}" by the text of Step 5 (a), and delete [D7] in 5.3. Then Theorem 5 (d) depends on Theorem 5 (b) and on classical facts only.

**F6 (first page).** (i) "Every surface with ends and with no other flux at infinity (condition (N_e)), a branch and an embedding Z give a measure ...". (ii) "it is a condition on the surface: apart from an end that is sent to oo, its ends have a common balance point (and the limits in (0.2) exist)". (iii) "*What is free, what is not given:* as in [1]; in addition, with two or more ends the surface is not free: for three half-cylinders without jumps, F = m_1/(z-x_1)+m_2/(z-x_2), there is a balanced embedding if and only if the residues m_1, m_2, -m_1-m_2 are proportional to 1, t, t^2, t = e^{2 pi i/3}, in some order."

**F7 (recommended: the clean statement).** After Theorem 5: "*Corollary (measures without atoms).* A finite complex measure nu without atoms, not 0, satisfies C(nu) = 0 |nu|-a.e. if and only if for some theta, and then for all theta outside of a countable set, e^{i theta}nu is given by an item with (S), (P), (N_e) that has no end, or exactly one end, with the end point oo. No equation remains. If (M,iota) is connected and satisfies (S), (P), and eps is a branch for which (N_e) holds with at most one end, then embeddings exist, and every embedding becomes such an item after a Moebius map (one that sends the end point to oo)." [Theorem 5 (a), (b), (d).]

**F8 (cosmetic).** c_j is a circle in Sections 2, 3, the limit (0.3) in Theorem 5, and c(x) a loop: rename (0.3). "unique up to z -> az+b" uses a again: write z -> alpha z+beta. "|nu|(B(x_j,r)\{x_j}) = o(r) for all j": for x_j = oo in the coordinate 1/z. "centre of mass of nu": if int|w|d|nu| < oo. 5.1: "a condition on (M,iota,eps)". For two ends say: "at most two points a, and two only if a_1 = x_2 and a_2 = x_1".
- 12:54: step 8 saved

- 12:55: audit finished; program and output in `n054_C2_S4_audit_hostile_code/`.
