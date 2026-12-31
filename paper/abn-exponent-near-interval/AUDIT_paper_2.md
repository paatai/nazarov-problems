Curated by Paata Ivanisvili

# Paper audit 2: "The exponent in the Amrein-Berthier-Nazarov inequality if one of the two sets is close to an interval", version 0.2

**Verdict for version 0.2: ACCEPT WITH FIXES. Verdict for version 1.0 (Section 8): ACCEPT, nothing has to be changed.**

**FINAL, 05:57 PT, 31 December 2026**

- md5 of the main.tex that I read: b0adb38e5dfeb59d186fffa5177ec68e (1201 lines, 27 pages).
- Fatal: 0. Major: 0. Minor: 3. Cosmetic: 7.
- Theorems 1.1, 1.3, 1.4 and Corollary 1.2 are correct as printed. The written proofs are complete, up to one small mismatch between Lemma 7.3 and its use (issue 1). The proof of Lemma 7.3 gives what is needed, so only the statement and one sentence have to be changed.
- I read in the order Section 8, 7, 6 (backwards), 5, 4, 3, 2, then the abstract, Section 1 and Section 9. I derived every step again and recomputed every constant. Sections 2, 3, 8.3 with the quotations and Sections 4, 5, 6.1, 6.3 had in addition an independent second reader each. I checked every finding of these two readers myself.
- Sections 1 to 7 of this report are about version 0.2. They were finished before I read any other report on this paper. Section 8 is the check of version 1.0.

## 1. Table of the statements

| statement | verdict | remark |
|---|---|---|
| Theorem 1.1 | VALID | |
| Corollary 1.2 | VALID | |
| Theorem 1.3 | VALID | its proof needs fix 1 |
| Theorem 1.4 | VALID | all constants recomputed |
| (X1) to (X5), Lemmas 2.1, 2.2, 2.3, 2.4 | VALID | |
| (M1) to (M3), Lemma 2.5, Lemma 2.6 | VALID | every number of Lemma 2.6 recomputed |
| Lemma 3.1, Proposition 3.2 | VALID | |
| Lemma 4.1, Lemma 4.2, Proposition 4.3 | VALID | |
| Lemmas 5.1, 5.2, 5.3(a),(b), 5.4(a),(b),(c), 5.5 | VALID | the constant in 5.4(a) is sharp |
| Lemma 6.1 (gluing) | VALID WITH FIX | wording of the hypotheses, issue 5 |
| paragraph "Step functions" | VALID WITH FIX | wording, issue 4 |
| Proposition 6.2 | VALID | |
| Lemma 6.3, Lemma 6.4, Lemma 6.5 | VALID | the constant 2e_+ is the right one |
| Lemma 7.1, Lemma 7.2 | VALID | |
| Lemma 7.3 | VALID WITH FIX | true, but weaker than what is used later, issue 1 |
| Section 7.3 (order of the constants), Section 7.4 | VALID WITH FIX | issue 1; no circle in the constants |
| Proposition 8.1, Sections 8.2 and 8.3 | VALID | |
| Remark 9.1, Question 9.3 | VALID | |
| Remark 9.2 | VALID WITH FIX | wording, issue 8 |
| Question 9.4 | VALID WITH FIX | the test case is partly settled, issue 2 |

## 2. Issues

Every old text below occurs exactly once in main.tex. A program made all changes together; the paper then compiles with 27 pages, without undefined references and without overfull boxes.

### Issue 1 (minor). Lemma 7.3 (lines 970, 971, 1000) and Section 7.4, Step 3 (lines 1045 and 1055)

In Step 3 the chains for S_f and for T_f are counted separately, and n(i) is the total number of chains for both sets. The text uses n(nu_0) <= nu_0. This is needed for the choice of i with n(i) = n(i+1): there are only nu_0 steps.
Lemma 7.3 says only that the components of S **and** of T lie in the union of at most nu_0 intervals. One such interval may contain components of both sets. Then it is used for S_f and for T_f, and it is counted twice. So from the statement of the lemma one gets only n(nu_0) <= 2 nu_0, and an index i < nu_0 with n(i) = n(i+1) need not exist.
Example (program chains.py): nu_0 = 3, vartheta_0 = 1, so vartheta_i = 24^(-i). Let I_1, I_2, I_3 be three intervals of length 18c with a tiny c, dist(I_1,I_2) = 0.0005 and dist(I_2,I_3) = 0.0415. Let S_f have components in all three and T_f in I_1 and I_3. Then n(0), n(1), n(2), n(3) = 2, 3, 4, 5. No two neighbouring numbers are equal, and the choice of vartheta in Step 3 is not possible.
The proof of Lemma 7.3 gives more. N_2 counts the selected components of type 2 of both sets together, and a component of S lies near a selected component of S. So the numbers of the intervals for S and for T have a sum <= nu_0. This is what Step 3 needs. Only the statement and the sentence in Step 3 must say it.

Old text (1a):
```
then the components of $S$ and of $T$ that have distances $\ge\varrho$ from $K$ and contents $>\alpha c$ are contained in the union of at most $\nu_0$ intervals of length $18c$.
```
New text (1a):
```
then there are integers $\nu_S,\nu_T\ge0$ with $\nu_S+\nu_T\le\nu_0$ such that the components of $S$ that have distances $\ge\varrho$ from $K$ and contents $>\alpha c$ are contained in the union of $\nu_S$ intervals of length $18c$, and the components of $T$ with these two properties are contained in the union of $\nu_T$ intervals of length $18c$.
```
Old text (1b):
```
Every component as in the lemma has its midpoint at a distance $<8c$ from the midpoint of a selected component of type~2 with a content $>\alpha c$, and its length is at most $2c$. So we can take
```
New text (1b):
```
Every component as in the lemma has its midpoint at a distance $<8c$ from the midpoint of a selected component of type~2 of the same set with a content $>\alpha c$, and its length is at most $2c$. As $N_2$ counts the selected components of both sets, we can take
```
Old text (1c):
```
By Lemma~\ref{l:heavy} the components of $S^h$ and $T^h$ at a distance $\ge\varrho$ from $K$ lie in at most $\nu_0$ intervals of length $18c$. We take only intervals that contain such a component.
```
New text (1c):
```
By Lemma~\ref{l:heavy} the components of $S^h$ at a distance $\ge\varrho$ from $K$ lie in $\nu_S$ intervals of length $18c$, and those of $T^h$ lie in $\nu_T$ intervals of this length, where $\nu_S+\nu_T\le\nu_0$. We take only intervals that contain such a component; an interval that is used for both sets is counted twice.
```

### Issue 2 (minor). Question 9.4 (line 1181)

The "first test case" contains settled cases. By [PS], theorem "one special set against every set", part (b), the exponent pi is known for every measurable E if every component of Sigma has at least a quarter of the measure of Sigma, at any distances. So three intervals of equal or nearly equal lengths are settled. The list of open cases in [PS] says the same.

Old text:
```
A first test case are two sets that consist of three intervals of comparable lengths at comparable distances.
```
New text:
```
A first test case are two sets that consist of three intervals of comparable lengths at comparable distances, where in each set one interval is shorter than a quarter of the set. (If all components of one of the sets have at least a quarter of its measure, then the answer is yes; see \cite{PS}.)
```

### Issue 3 (minor, credits). Section 1.1 (line 59)

The paper says only that [PS] "lists further cases". But [PS] lists the results of this paper as proved, with sketches: part (ii) of the theorem "special pairs, and parts far away" is Theorem 1.1; the first sentence of (iii) there is a weaker form of Theorem 1.4 (factor 1 - d/5 and the condition d(E) <= c d^3/log(2/d)); a sentence after the theorem "fixed shapes" is Corollary 1.2. A reader of [PS] must know that the complete proofs are here. The paper [TwI] has such a sentence.

Old text:
```
The problem sheet \cite{PS} lists further cases.
```
New text:
```
The problem sheet \cite{PS} lists further cases. (Theorem~\ref{t:main}, Corollary~\ref{c:meas} and a weaker form of Theorem~\ref{t:diff} are also listed there, with sketches of proofs.)
```

### Issue 4 (cosmetic). Section 6.1, paragraph "Step functions" (line 662)

"Linear functions of Im z in the half-planes" is not the right class. A function that is linear in each half-plane separately, for example X_+|Im z| below and X_-|Im z| above, is not superharmonic across I. Lemma 6.1 needs a superharmonic H. The later use is correct: H contains one real multiple of Im z in the whole plane. In the same sentence P_3 is not covered literally, because its boundary values are the continuous function h plus a step function.

Old text:
```
of linear functions of $\im z$ in the half-planes, and of harmonic functions whose boundary values are step functions.
```
New text:
```
of a real multiple of $\im z$, and of harmonic functions whose boundary values are sums of a continuous function and of a step function.
```

### Issue 5 (cosmetic). Hypotheses of Lemma 6.1 (line 638) and its use in Lemma 6.3 (line 724)

(a) If two intervals of I had a common end point, then this point would be a slit of one point. It is not a regular boundary point, and the sentence "because z_* is a regular boundary point" would be false. In both uses the closures are disjoint. (b) "Finitely many analytic arcs" does not exclude infinitely many crossings near the boundary; the set of the components must be finite. In both uses the arcs are parts of circles and ellipses. (c) The sets V_i must be subsets of Omega.

Old text (5a):
```
$I$ is a finite union of open intervals with $\overline I\subset(z_0-R,z_0+R)$.
```
New text (5a):
```
$I$ is a finite union of open intervals with disjoint closures and with $\overline I\subset(z_0-R,z_0+R)$.
```
Old text (5b):
```
whose boundaries $\partial V_l$ in $\Omega$ consist of finitely many analytic arcs, and let
```
New text (5b):
```
whose boundaries $\partial V_l$ in $\Omega$ consist of finitely many arcs that are analytic up to their end points, and let
```
Old text (5c):
```
and $V_i=\{\abs z\ge\varrho_i\}$, $0\le i\le i_1$.
```
New text (5c):
```
and $V_i=\{z\in\Omega:\abs z\ge\varrho_i\}$, $0\le i\le i_1$.
```

### Issue 6 (cosmetic). Section 8.3 (line 1141)

The proof is not "the one of" [SI, Theorem 1.3(c)]. There the compactness argument (part (b) of that theorem) is used after the reduction to finitely many cells. Here it is replaced by [SI, Lemma 6.1] and a finite family of sets. The proof here is complete.

Old text:
```
The proof is the one of \cite[Theorem~1.3(c)]{SI}, with Theorem~\ref{t:main} in the place of the assumption there.
```
New text:
```
We follow the proof of \cite[Theorem~1.3(c)]{SI}, with Theorem~\ref{t:main} in the place of the assumption there. Since $\Sigma$ is fixed, the compactness argument is replaced by a finite family of sets.
```

### Issue 7 (cosmetic, credits). Section 1.1 (line 59)

For one interval the bound (1.2) is also the first main theorem of [Iv], with explicit constants. [TwI] quotes it at this place. Here it is missing.

Old text:
```
The bound \eqref{pi} is known if $\Sigma$ is an interval (\cite{AS}, \cite{SI}; for the stability
```
New text:
```
The bound \eqref{pi} is known if $\Sigma$ is an interval (\cite{AS}, \cite{Iv}, \cite{SI}; for the stability
```

### Issue 8 (cosmetic). Remark 9.2 (line 1173)

The number M_T comes in also through mu, through Lemma 5.4(b) and through the error terms with eps'. Only the main term uses nothing but Lemma 5.4(a). And 4m(S)m(T) = |S||T| for two intervals.

Old text (8a):
```
In the main estimate the measure of $T_n\setminus K$ comes in only through the inequality
```
New text (8a):
```
In the main term of the main estimate the measure of $T_n\setminus K$ comes in only through the inequality
```
Old text (8b):
```
this is smaller than $\abs S\abs T$.
```
New text (8b):
```
this is at most $\abs S\abs T$, with equality only for two intervals.
```

### Issue 9 (cosmetic). Section 7.3, item 3 (line 1008)

The letter K_1 is the interval [-1/2+3r, 1/2-3r] in Sections 6.5 and 6.6, and a large number in Section 7.

Old text:
```
\item[3.] $K_1\ge2$ with
```
New text:
```
\item[3.] A number $K_1\ge2$ (not the interval $K_1$ of Section~\ref{s:max}) with
```

### Issue 10 (cosmetic). Section 8.1, Steps 1 and 2 (lines 1103 and 1116)

Lemma 2.6 has the hypothesis q >= 200 G. It is satisfied both times (log(1/delta) >= 5 delta^3, and C_5 log(1/G) >= 10), but it is not mentioned.

Old text (10a):
```
Let $q=40\,\delta\log\frac1\delta$.
```
New text (10a):
```
Let $q=40\,\delta\log\frac1\delta$; so $q\ge200\,G$.
```
Old text (10b):
```
Let $q=20\,C_5G\log\frac1G$.
```
New text (10b):
```
Let $q=20\,C_5G\log\frac1G$; so $q\ge200\,G$, because $C_5\ge10$.
```

## 3. Optional improvements (not needed)

1. (X5): [SI, Theorem 1.5(b)] is stated for the inner points of the first set. The end points follow by continuity. One could say this.
2. Section 7.4, Step 3, case n(0) = 0: one could add "so we use Proposition 6.2 with c = 0", because (G3) asks for c = 0 if there are no far parts.
3. Section 6.5: P_1 could have the maximum of the b_j in the place of their sum. This changes nothing later.
4. Section 6.3, "Conclusion on the circle |z| = R": the function H[p] tends to 2N there; the text claims only N - delta. This is true but looks like a misprint.
5. Section 1.1: in [PS] the defect is divided by the measure. If the sentence of issue 3 is added, one could mention this.

## 4. What I checked, one line per step

**Section 8.**
- 8.1, beginning: a gap gives d > 0 by Lemma 2.6 with G = min{g, q/200}; delta = 0 gives two intervals. Correct.
- 8.1, Step 1: q/G = 40 delta^(-3) log(1/delta) < delta^(-4); q/(10 log(q/G)) > q/(40 log(1/delta)) = delta. Factor 80 = 2*40. Theorem 1.3 for the scaled sets; (1+2G)^2 - 1 <= 5G gives (8.2). Correct.
- 8.1, Step 2: scaling of Lemma 2.6 with |S#|; q/G < 1/G for small G; bound 2C_5 G against C_5 G. |J| <= 1+4G. x_1 lies in J_S, J_S lies in J, every component of S is inside J or disjoint from J. Correct.
- 8.1, Step 3: Proposition 3.2 with eta = s: c_1 eta^2 s = c_1 s^3 = mu. Hypotheses s <= 1, |J| <= 2, |S|,|T| <= 1 are satisfied. delta <= 4s+4G+2mu, s of the order delta^(4/3) log^(1/3): contradiction. Correct. The case d(S) = delta is symmetric, because S# and T# play the same role.
- 8.2: both cases; the scaling d(aE) = a d(E); Theorem 1.4 needs d(Sigma) > 0, which holds. Correct.
- 8.3: normalization, T <= 1, [SI, Lemma 2.2] with m = N, b = T; [SI, Lemma 6.1] with M = Q, eps = h, |E_*| <= 2; |E_2| <= |E_1|+2Q h_1; finite family; upper limit against all T >= 1; order eps_1, Q, h, D, R, h_1. Correct.

**Section 7.**
- Lemma 7.1: left continuity of q(G), q(G_+) >= D G_+, monotonicity of x/log x, both inequalities, case G_+ = 0. Correct.
- Lemma 7.2: 60C_0/varrho < 61C_0/varrho; cover (3+2eps)(1+N); C_* = 13 C(varrho). Correct.
- Lemma 7.3: c <= h/8; lengths <= 2c; type 1: 3.75c+0.267h < h/2+h/3; cover 4.25h <= 5h; type 2: 0.5+18C_0/varrho < 19C_0/varrho; 6+38C_0/varrho <= 40C_0/varrho; at most 5R selected components near K; condition 5hP >= 8; masses 140(5C_0+40C_0^2/varrho) <= 6300C_0^2/varrho; result 0.9 alpha c. 2P = 300C_0 h^(-3/2). Correct. The statement: issue 1.
- 7.3: every constant depends only on constants that were chosen before. varrho comes after k_0 and K_1; C_* after varrho; alpha, eps_1 after C_*; nu_0 after alpha; the vartheta_i after nu_0; eta at the end, for finitely many r and vartheta. No circle.
- 7.4, Step 1: |K| <= 1+2eta_*; the old inequality follows after multiplication by |K||K'|, because |K|,|K'| >= 1; the components counted in g have distances >= varrho/4 afterwards; g_* <= 4(1+2theta) d(S_0) <= 5 d(S_0). The order (7.6) may be assumed after the normalization. Correct.
- 7.4, Step 2: cost 2c+2c = 4c <= 2l/7, or 4 alpha c. The case without far components is in Case I with c = 0. Correct.
- 7.4, Step 3: a component meets at most two sets U_k; nu_0+1 numbers with distances >= 4 vartheta_0; every interval excludes at most one of them; r <= 3t_k/2 <= r_0; distance 2 vartheta_0 between far and near parts; hull of a chain <= vartheta/4; vartheta <= vartheta_2(eps', r, nu_0), because vartheta_2 is monotone in r; (G1) to (G4) for S^h, T^h, S_0^h with 2C_* eta. Correct with fix 1.
- 7.4, Step 4: d(S_0) <= a_0+b+l; lambda^2 = 1+1/(4p(1+p)); r^(1/2) lambda <= 1 for p >= r; (3/K_1)^(1/2)/2 <= K_1^(-1/2); sum .011+.013+.03+.0025+.01 = .0665 <= .1; -.9+.5+.1 <= -.2; .05*2+.02*5 = .2. Correct.

**Section 6.**
- 6.6: h(x_0), Harnack, integral of h, (6.15) with eps^3; (6.16) with the explicit density; (6.17): gamma <= 2 xi(1+2e_2), 1-gamma^(-2) <= lambda^(-2)(1+eps'/8), factor 1/2 from the symmetry, arcsin s <= pi s/2; choice eps, Lambda, r; the points |x| <= delta_0, delta_0 <= |x| <= .45, |x| > .45, x in S_f. C(eps') does not depend on nu, r, vartheta. Correct.
- 6.5: ellipses, coth = gamma; V_j is relatively closed; H >= u+X_+|Im z| below and u+X_-|Im z| above; (i) for y >= y_j and y < y_j, for tips inside and outside of Z; (ii) on Z, on both sides of the slits, on S_f, on the circle for y >= eps rho and y < eps rho; clusters with a_j = rho/2. Correct.
- 6.4: (6.7), identity (6.9), saddle point, path, loss s^2/(8rho), distance >= r from the slit on the main part, Re(1/b_0) = 2y+O(1/rho), 45/2 e_+^2 rho^3 <= 3 Lambda^(-2) e_+ rho, q(A sin(alpha/2)) = A^2, q(-sin alpha) >= 90/eps, part 4 with 32/(3pi) > 3, part 1 with 1-tan^2(alpha/2) >= eps. The other half-plane by reflection gives e_-. Correct.
- 6.3: classes, (6.3) with 1+2*sqrt(2) <= 4, (6.5), y_i <= .12 varrho_i, interval inside |x| >= .85 varrho_i, circle |z| = R, sum over the classes, last class, U. The second bound with (T,T,S) and the conjugate of g. Correct.
- 6.1: jumps, inner distance, tips, corners at the outer circle, harmonic measure < 1, final constant independent of t and F. Correct; wording: issues 4 and 5.

**Sections 5, 4, 3, 2.**
- 5.1: jump of the normal derivative; 5.2: 16+1; 5.3: kernel 32/pi, arctan(4/3)/pi < .3; 5.4(a) kernel at 0; 5.4(b) dyadic sum with log 4; 5.4(c) 11.6 <= 12; 5.5: (5.2), (5.3), density, integral pi/2, addition over the components. Correct.
- 4.1; 4.2; 4.3: growth (1+3r) lambda, choice of a (excluded measure <= r/4), 12e < 40, contour shift on both kinds of sides, identity for the new function, new pair, removal of the outer part with cost C c^2. Case c = 0 trivial. Correct.
- 3.1: blocks, factor 5, two blocks per element, factor 10. 3.2: 3.43 < 4, 24+1 <= 25, 3/7 < 1/2, 40000*10^(-6)+1/4 <= 1/2, 640, 16000. Theorem 1.4: q/60, .4d+.01d <= d/2. Correct.
- 2.1 to 2.6 and (X1) to (X5), (M1) to (M3): see the table; all numbers of Lemma 2.6 (0.5051, 0.88, 0.78, 14/3, 0.2025, 0.224, 0.727, 0.27, 1.08, 0.21, 5.29, 0.082, 4.84, value 1.65 > 1 at L = 5.29) are correct.

**Degenerate cases.** Two intervals; one interval; no far components; far components only in one set; c = 0; T_n = K; b_S = 0; components that touch after a shift; components that are cut by an interval; ellipse tips in Z; clusters with lambda larger than rho; empty T^w or S^w. No problem found.

**Abstract, introduction, formal points.** The abstract and Section 1 follow from the theorems. First page and pdf author are right. The sentence in the acknowledgments is as required. No e-mail address, no undefined or double label, every entry of the bibliography is cited.

## 5. Numerical tests (evidence, not proof)

The programs are in code_audit2.
- constants.py: about 50 inequalities between numbers in Sections 2, 3, 6, 7. All are true.
- test_dual.py: Lemma 6.4. Largest exponent on the path minus u_K(z), divided by 2e_+ y, for five directions of z: 0.998 to 1.007 (Lambda = 10), 1.000 to 1.002 (Lambda = 20), 1.000 (Lambda = 60). So 2e_+ is the exact constant, and the error decreases with Lambda. On the parts 3 and 4 of the path the exponent is below u_K(z).
- test_edge_outer.py: Lemma 5.4(a), quotient <= 0.45 for random sets (1 is reached in the limit of one component that touches K); Lemma 5.4(c), constant C <= 1.4; Lemma 4.2, quotient <= 0.37; Lemma 5.5, measure/(2d) <= 0.501.
- test_ellipse.py: Lemma 6.5(i) for 20000 random parameters: (u+P_2-b_j-2X_j y)/b_j >= 1.0 near the tips (0 is needed); the factor in (6.17) is <= 0.996 (1 is allowed).
- contents.py: contents of far components from eigenvalues at t = 16 and 24. For |Q| = .05 at 1.025: 0.023 to 0.031, the bound without the term C c^2 is 0.0286. For |Q| = .1 at .65: 0.069 to 0.082, bound 0.078. This agrees with Proposition 4.3.
- full_pairs.py: seven complete pairs, slopes between t = 16 and t = 24. Examples: near components in both sets: 2A = 1.010, 4m(S)m(T) = 1.008, |S||T| = 1.061; far components in both sets: 1.002, 1.002, 1.210; eight short components near the long ones: 1.008, 1.011, 1.166. So 2A is close to 4m(S)m(T), as Remark 9.2 says, and far below |S||T|.
- chains.py: the example of issue 1.
- test_seq.py, test_mass.py (written by the second reader of Sections 2 and 3, repeated by me): Lemma 3.1, random systems and linear programming, largest value v(1)/(sum of the masses) = 2.53 (10 is allowed); Lemma 2.6, largest quotient of the lower bound and d(S) = 0.038 (1 is allowed). The same reader tested Lemma 2.5 with 2300 random sets and found no violation.

## 6. Quotations and literature

- [SI]: Lemma 2.1, Lemma 2.2, Theorem 1.3(c), Theorem 1.5(a),(b), formula (5.1), Lemma 5.1(b), Lemma 6.1 and Section 6: I compared statement and hypotheses with every use. All agree.
- [Iv] (8 log 2, one interval), [TI] (two equal intervals), [TwI] (two intervals of any lengths, constant depending only on eps): the statements agree with the text here.
- [PS]: the sentence on finite unions (Section 1.1) is the theorem "finite unions are enough", (i). The statements (ii) and the first part of (iii) in the theorem "special pairs, and parts far away" agree with Theorem 1.1 and follow from Theorem 1.4. The defect is normalized there by the measure. The second part of (iii) (at most N components, strict inequality) is not claimed in this paper.
- [AS], [Zel]: I opened both preprints; title, authors, number and the content are described correctly. [Fuc]: the bibliographic data are correct.
- I compared the plan with the older second proof of this project (its parts on the sequences and on the components near the long ones). The plan is the same. The present text differs in the points that STATUS.md names; I checked these parts from the text alone.

## 7. What I did not check

- The original texts of Nazarov 1993, Fuchs 1964 and Ransford's book. I used them as quoted.
- The proofs inside [SI], [Iv], [TI], [TwI] and [PS]. I read only the statements, and the proofs of [SI, Lemmas 2.2, 5.1, 6.1, Theorem 1.5(b)] once.
- The size of d_*, eta_*, varrho_*. The numerical examples are far outside of the range of the constants.
- I read the report of the other auditor only for Section 8, after my own verdict was saved. I did not read the internal readings and the notes.

## 8. Check of version 1.0

**Verdict: ACCEPT.** md5 of the main.tex of version 1.0 that I checked: 28cb18742b1a8a206124075e38ffd1a1 (27 pages). I made my own comparison of the versions 0.2 and 1.0. There are 24 changed places. I read all of them. Nothing has to be changed.

**(1) Section 7.3, item 6, and Section 7.4, Step 3: complete.**
- There are now the scales vartheta_i for 0 <= i <= 2 nu_0. The numbers n(0) <= ... <= n(2 nu_0) are integers between 1 and 2 nu_0. If no two neighbours were equal, then n(2 nu_0) >= 1 + 2 nu_0. So there is an i < 2 nu_0 with n(i) = n(i+1).
- The number of chains of each single set is nondecreasing in i. So both numbers do not change from i to i+1, and the chains of both sets are the same for vartheta_i and vartheta_{i+1}.
- A chain belongs to one set and has at most nu_0 intervals. So its hull has at most the length nu_0(18c+vartheta_{i+1}) <= 2 nu_0 vartheta_{i+1} = vartheta/4. This needs 18c <= vartheta_{2 nu_0}, and eta is chosen after all vartheta_i. So (G2) and (G3) hold with nu = nu_0.
- The choice of r is not touched: there are at most nu_0 intervals for both sets together and nu_0 + 1 candidates.
- The new statement of Lemma 7.3 (every component is contained in one of the intervals) is what its proof gives: midpoint at a distance < 8c from a selected midpoint, length <= 2c, so it lies in the interval of length 18c around the selected midpoint.
- Case I and the case n(0) = 0 with nu = nu_0, c = 0 and vartheta = vartheta_0: correct, because vartheta_0 <= vartheta_2(eps', varrho, nu_0) <= vartheta_2(eps', r, nu_0), and (G2), (G3) are empty.
- Test (chains2.py): 20000 random systems with nu_0 <= 5. With 2 nu_0 + 1 scales an index always exists, and the hulls and distances are as claimed. With nu_0 + 1 scales it is sometimes missing.

**(2) New sentences.**
- Section 1.1, on [PS]: correct (parts (ii) and (iii) of the theorem there, and the sentence after the theorem "fixed shapes").
- Section 1.4, on [TwI]: correct. [TwI] says itself that its proof has a small computer-assisted part. The present paper cites [TwI] only in Sections 1.1, 1.4 and Question 9.4, never in a proof.
- Section 8.1, introduction: correct; the defects of the larger sets are small because of (8.2), and (8.2) uses 2A(S,T) > 1.
- Section 8.3: correct.
- Remark 9.2: correct. Equality 4m(S)m(T) = |S||T| needs d(S) = d(T) = 0, and a set with a gap has a positive defect (Lemma 2.6, see the beginning of the proof of Proposition 8.1).
- Question 9.4: correct, it agrees with part (b) of the theorem "one special set against every set" in [PS].

**(3) Other changes.**
- 4.3, Step 5 ("for large t"): correct; for bounded t (X1) is enough.
- Lemma 6.1 (closures disjoint, arcs analytic up to their end points), "Step functions", N_i = beta, V_i as a subset of Omega: correct.
- Lemma 7.2 (C_* = 13 C(varrho)): correct.
- 7.4, Step 1: |K| <= |S_0| + |K \ S_0| <= 1 + eta_* + 2 theta d(S_0), d(S_0) <= eta_*, 2 theta <= .01: correct.
- 8.1: |J_S|, |J_T| >= 1/2 and q >= 200 G (both times): correct.
- The number K_1 is now B_1 at all places of Section 7. The interval K_1 occurs only in Sections 6.5 and 6.6. The letter B_1 is not used for anything else.
- All ten issues of my report are settled. Issue 1 is repaired in another way than I proposed; this way is correct, too. No point is missing, and none was changed in a wrong way.
- The paper compiles without warnings and without overfull boxes, and the text of main.pdf is the text of main.tex.

Optional, not needed: in "Step functions" the function H of Section 6.5 contains a multiple (1+(X_+ + X_-)/2) of u_E. Old text (occurs once): `that are sums of $u_E$, of constants, of a real multiple of $\im z$,` New text: `that are sums of a positive multiple of $u_E$, of constants, of a real multiple of $\im z$,`
