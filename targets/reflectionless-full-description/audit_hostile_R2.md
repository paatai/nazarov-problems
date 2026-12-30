Curated by Paata Ivanisvili

# N060, part R2: hostile audit of `targets/reflectionless-full-description/constructor_R2.md` (md5 647f2c4747d90e7fb970f57f770516ec)

Started 29 December 2026, 23:47; finished 30 December 2026, 00:01 (Pacific time). Rules: `briefs/CHECK_BRIEF.md`, part "Hostile auditor". Repository: branch `cursor/nazarov-48h-hunt-3ca5`, commit 9d196bcca (detached, not changed). Not opened: any file `n060_R2_blind_*`.

## Verdict table

| claim | verdict |
|---|---|
| **Theorem B** (a), (b): for every type and every mass structure S exactly one k-reflectionless measure up to increasing affine maps, 0<beta<1 | **VALID** |
| Theorem C, the two inequalities (constants depend on beta only) | VALID |
| Theorem C, last sentence (limits for S_n -> S) | VALID WITH FIXES (I1: the statement is more general than the proof; not used for Theorem B in that generality) |
| Corollaries 1 and 2, Corollary 4 | VALID |
| Lemma 1, Lemma 2(a),(b),(c), Lemma 3 | VALID; all constants depend on beta only |
| Proposition 5 (compactness, no loss of mass, no merging, accumulating atoms) | VALID (I3 cosmetic) |
| Lemma 6, Lemma 7 (relaxation of the exterior, wall force) | VALID |
| Lemma 8, Lemma 9, Proposition 10 (type R) | VALID (I5 cosmetic) |
| Proposition 11, Theorem 12 (type Z) | VALID |
| Quoted statements: paper (F1)-(F7), sheet items (30)-(32) | quoted correctly; each covers accumulating atoms and non-atomic parts where this is used |
| Proposed sheet text | VALID WITH FIXES (I2, I8: numbering, sentences that become outdated) |

No fatal issue. Two issues to be fixed (I1, I2), the others are cosmetic.

## Step table (my own derivations)

### Section 3: quoted facts

| fact | source looked up | result |
|---|---|---|
| (F1) | paper, Theorem F (`thm:F`) | quoted correctly; all finite k-reflectionless measures |
| (F2) | Corollary `cor:H1all` | correct; no hypothesis on atoms: "every k-reflectionless measure" |
| (F3) | Lemma `lem:pointwise` | correct; needs (H1) and restricted growth, both stated |
| (F4) | Lemma `lem:vague` | correct |
| (F5) | `thm:IPs`, `thm:noSC`, `cor:Ms`, `thm:Ts`(iii) | correct; none of them assumes locally finite supports, atoms may accumulate |
| (F6) | Lemma `lem:goodwindow`(a),(b) | correct |
| (F7) | Proposition `prop:windowdiscrete`(a),(c) | correct; the paper needs the sum over j<=n of (cell length - w_j) -> 0; here the first n atoms are cells exactly, so the sum is 0. Atoms in any order type and a non-atomic part are allowed there |
| (F8) | [A3], Theorem 3 (sheet item (32)) | correct; every family S of disjoint bounded intervals, no condition at the left end |
| (F9) | [A], Lemma 3 | correct |
| Lemma 6 | [A3], Lemma 2 states only the comparison with the first gap; the chain (8) of [A], Prop. 8, gives the monotone ratios | see Section 6 below |
| [A2], Lemma 1 | hypotheses: Q_{il}<=Q_{i+1,l} (l>=i+2), Q_{il}>=Q_{i+1,l} (l<=i-1), Lambda_i nonincreasing, R_i nondecreasing, Lambda_i,R_i>=0, Lambda_i+R_i>0 | quoted correctly |

### Section 4

| step | what I checked | result |
|---|---|---|
| centers | a point of the support that is not a center has nu((o-e,o])=0 or nu([o,o+e))=0, so it is no atom and is an end point of a gap; countably many | correct |
| Lemma 1 | the four parts t in A, B, between, outside, with k odd; absolute convergence from (F2) and restricted growth | correct, all four integrands >= 0 |
| Lemma 2(a) | int_0^y Phi, int_0^y Psi <= y^{1-beta}N^+(y)/(1-beta); intervals of length y/8, so Psi(u),Phi(v)<=8N^+y^{-beta}/(1-beta). Left side of (1) = avg_B int_{[0,v)}(x-t)^{-beta} + avg_A int_{(u,y]}(t-x)^{-beta} <= Phi(v)+Psi(u): only t in [0,y] occurs. Points t in [-y,0) lie to the left of A and stand on the RIGHT side with the integrand avg_A(x-t)^{-beta}-avg_B(x-t)^{-beta} >= 0; dropping them is allowed because the right side is bounded from below. Right side >= beta(v-u)2^{-1-beta}a(y), v-u>=y/8 | correct, C_1=2^{8+beta}/(beta(1-beta)) confirmed; depends on beta only |
| Lemma 2(b) | y_1 is chosen from int_y^{2y}dy_1 int_{(y_1,8y]}(t-y_1)^{-beta}dnu<=(8y)^{1-beta}nu((y,8y])/(1-beta), nu((y,8y])<=(8y)^{1+beta}a(y); so <=64y a(y)/(1-beta). The choice does not involve the cut: for every partition the integrand for t>y_1 is at most (t-y_1)^{-beta}, for t>8y at most beta(y_1+y_2)(3t/4)^{-1-beta} | correct; one pair (y_1,y_2) serves all cuts |
| Lemma 2(c) | cut at 0; both parts have positive measure because 0 is a center; diameter <=4y; case y=d without mass in [-d,d] outside 0 by right-continuity | correct, c_2=4^{-beta}/C_2 |
| Lemma 3 | Tonelli; R Lam'=(1+beta)(Lam-N); (2); kappa=(1+beta)c_2/(1+c_2); (c) from Lemma 2(a),(c) with |x|>=d | correct |
| Corollary 4 | | correct |

### Section 5 (Theorem C, Proposition 5)

| step | what I checked | result |
|---|---|---|
| the function n(s) | N^+(Q(s))=w'+sup{t: Q(t)=Q(s)}, N^-(|Q(s)|)=w''-inf{t: Q(t)=Q(s)}; the only danger is a label s that is the LEFT end point of an element (s,s'] with Q(s)=Q(s'); then n(s) would be wrong. It cannot occur, because EVERY atom (not only the one at 0) is isolated (F5) | correct; the text mentions only the atom at 0: cosmetic, see issue C1 |
| Q(s) in supp nu | F(Q(s)-e)<s<=F(Q(s)) | correct |
| (3) | Lemma 3(c) at x=Q_n(s) | correct |
| (a) | Lemma 3(b) with R=1>=d_n, resp. R=|Q_n(s)|>=d_n | correct; constants depend on beta, w_0, n(s_1) only |
| (b) no loss of mass | h_n=R^{-1-beta}Lam_n decreases by the factor 2^{-c} on each [Q_n(s_j),2Q_n(s_j)], c=(1+beta)2^{-1-beta}/C_3; the labels s_j are chosen from S alone, Q_n(s_{j+1})>=2Q_n(s_j) from Lemma 3(a) and (3); so the tail is <=2^{-cK}C_3n(s_1) beyond 2C_0n(s_K)^{1/kappa} for ALL n | correct; uniform in n |
| (c) limit | Helly; {|Q_n|<=A} lies in a bounded set of labels by n(s)<=C_3n(s_1)max(1,|Q_n(s)|)^{1+beta}; vague convergence; (F4) | correct; no mass is lost at finite distance or at infinity |
| (c) no merging | s_0 not interior to an element, so the labels with Q_n<=Q_n(s_0) are exactly those <=s_0 (again isolatedness of all atoms of nu_n); the cut at Q_n(s_0) separates (s_-,s_0] and (s_0,s_+), I(A,B)>=(s_0-s_-)(s_+-s_0)r_n^{-beta}, against Lemma 2(b), whose y_1,y_2 do not depend on the cut. Two adjacent elements with the same limit are covered (their common end point is s_0) | correct, also if atoms accumulate at s_0 from one or both sides |
| inequalities of Theorem C; existence for type Z | (F8) on (-m_n,infinity) after a shift; -m_n is not interior to an element, so every element is inside or outside | correct |

### Section 6

| step | what I checked | result |
|---|---|---|
| derivative of F_{i+1}-F_i | derived again for particles on both sides, for a mass on the right (z_n fixed) and for the moving left exterior: with u=z_0-t, u'=u: p'=g_iA_i[sum_{l<i}g_l(phi_l-phi_i)+u(1-phi_i)]-beta p phi_i | (5) is correct |
| Lemma 6 | with theta: sum Q_{il}(rho_i-rho_l)+(kappa_i+(1+beta)theta)rho_i=-1; [A], Lemma 7, gives d log g_i/dtheta nondecreasing in i; so log(g_{i+1}/g_i) is nondecreasing in theta; limit theta->infinity is the 1-equilibrium | correct for every right exterior at positive distance (atoms accumulating in rho and non-atomic rho allowed) |
| Lemma 7, (6) | for i=0: -beta e=-g_0{...}-beta e phi_0, hence L'_0=L_0+beta e/g_0 on both sides; L'_i nonincreasing because e_0>=0; R_i>0 because rho!=0 | correct; the sign of e_0 is the one that occurs in Proposition 11 (f_1<=c, so F_1-F_0=c-f_1>=0) |
| [A2], Lemma 1 | proof re-derived (N1=Lambda+R, equations for d_i=f_i-f_{i+1}) | correct |
| integrals near z_0 | A_0(t)(z_0-t)<=C(z_0-t)^{-beta}, integrable by lam((z_0-h,z_0))<=Mh; Q_{il} with l<i contains A_i with i>=1 only, bounded near z_0 | correct |
| limit sigma->infinity | gaps bounded by the force of rho, successively from the right; lam_sigma contributes ->0 (dominated by u^{-beta} for u<=1, Cu^{-1-beta} for u>1) | correct |

### Section 7 (half-lines)

| step | what I checked | result |
|---|---|---|
| Lemma 8 | c=-int_{(u,1]}t^{-beta}dnu-E(u) by averaging over [0,u]; e_0>0 gives re_0/2<=2r(1-beta)^{-1}int_{(0,2r]}t^{-beta}dnu+Cr^2int_{t>2r}t^{-1-beta}dnu=o(r) | correct, e_0=0; also if atoms accumulate at 0 |
| Lemma 9, (7), (8) | sum of w_i(F_i-F_0) over i<=l: internal forces cancel, -k(-z_j) gives M_lP_l plus the terms j>l | correct |
| Lemma 9, signs | phi(z_i)=G_i convex, phi(0)=0, phi(z_l)=z_l, so phi<=x on [0,z_l], phi>=x beyond; f is nondecreasing in x and nonincreasing in t, so f(z_i,z_j)>=f(G_i,G_j) for i<=l<j; the exterior term has the sign + on the left | correct; (a), (b), (c) follow |
| good levels | Case 1: b just to the right of an isolated atom; Case 2: no atoms beyond Q(s_2), absolutely continuous, so nu-almost every point is good and Q is strictly increasing there | correct; common levels exist for finitely many measures |
| Prop. 10, Step 1 | if q_1<-2h: for u in (h,2h) the largest particle q_i<-u has f_i<=c, hence int_{(-u,-h/2)}(t+u)^{-beta}dmu_n>=kap; integration in u gives h kap<=Ch^{1-beta}mu_n((-2h,-h/2))->0 | correct; no particle, however light, stays to the left |
| Step 2 | total sum -> P(M), Fatou beyond s, hence limsup of the part up to s is <=P(s) | correct |
| Step 3 | (9) contains s, Q, P, s_* only, not M; Chebyshev with the measure Q^{-1-beta}ds on (D,s) | correct; s is not in the last cell, because s is not interior to an element |
| Step 4 | labels: G^{-beta}-zh^{-beta}>=0 with integral <=theta_k; then f(zh,zh')-f(G,G')->0 a.e.; G(s')>=zh(s')->x(s')>x(s), so every limit point t of G(s') satisfies f(x(s),t)=f(x(s),x(s')) and t=x(s') (t=infinity is excluded, f(x,infinity)=0) | correct |
| Step 5 | G depends on S, l_0, M, n, s_* only | correct |

### Section 8 (Proposition 11)

| step | what I checked | result |
|---|---|---|
| hypotheses of Lemma 7 | f_i=c_nu for 2<=i<=K-1, f_1<=c_nu (F7), so e_0=c_nu-f_1>=0; lam=nu on (-infinity,a) has bounded upper density at a; rho contains the last particle | correct |
| weights | block y: cells 1,...,K-1 of P_n(M); G^{n,M}: the same cells | correct |
| theta_k | belongs to G^{n_k,M_k} normalized by G_0=0, G_l=1; by Proposition 10(a) for nu' it tends to 0; nu is not used | correct |
| limit of yh | s<s_*: G^{-beta}-yh^{-beta}->0 and G->x'>0; s'>s_*: 1<=yh(s')<=G(s'), f(x'(s),t)=f(x'(s),x'(s')) for limit points t | correct |
| (10) | (11) says that z->y is concave; labels in one cell give 0>=0 | correct |

### Section 9 (Theorem 12)

| step | what I checked | result |
|---|---|---|
| Step 0 | T is well defined at Q(s) and Q(s+): if Q is continuous at s and Qt jumps, (12) with s_1=s, s_2->s+ gives 0>=(Q(s_3)-x)(Qt(s+)-Qt(s)); if Qt is continuous and Q jumps, T is not injective, and convexity makes T constant on a left half-line, impossible. T_#nu=nut, (13); lam nondecreasing, all slopes in [r_-,r_+] | correct |
| Step 1 | support points with z_*<|x|<u: none on the left (minimality of u, z_*>=z), none on the right (maximality of z_*) | correct |
| Step 2 | Lam(u)>=u^{1+beta}a(z_*) because every |t|>z_* in the support has |t|>=u; chain with C_3 for nu and nut (0 is a center of both); case A by Lemma 3(a), case B by Lemma 3(b) at R=|T(-u)|>=dt and z_*/u<=1, kappa<1+beta | correct, both cases; c_5=(c/C_3^2)^{1/kappa} works |
| (14) | shorter: for x>=0, x'>=X convexity gives slope[x,x']>=slope[0,x']=lam(x')>=lam(X)>=1-eps | correct (stronger than needed); the points near 0 are no problem |
| (R) | in R_0 one point of each pair is >=min(u,v)>y/8>=X/eps; Rt_0<=(1-2eps)^{-beta}R_0; Et_+>=(1-2eps)E_+; for t<-y<=-X_1: |T(t)|<=th'|t|; bracket =(1+beta)int_{th'|t|}^{|t|}(p+r)^{-2-beta}dr; so (1-2eps)(R_0+D)<=(1-2eps)^{-beta}R_0 | correct; D<=C eps R_0, and R_0<=16(1-beta)^{-1}N^+(y)y^{-beta} |
| (L) | the mirror computation: slope[x',x]<=lam(x')<=lam(-X)<=1+eps for x'<x<=0, x'<=-X; Et_+<=(1+3eps)(E_+-D) | correct |
| Step 4 | order of the constants: C_3, c_2 (beta only), then eta, then Y(eta), then a transition with z_*>=Y. N^-(u)<=N^-(z_*)+u^{1+beta}a^-(z_*) | correct: c_2/2<=eta(C_3+eta) is false for small eta |

### Section 10

| step | what I checked | result |
|---|---|---|
| S empty, type Z | no atoms, so no bounded gaps (F5), support unbounded on both sides, so supp nu=R, nu=bm_1 | correct |
| type Z, uniqueness | good labels -m_j are not interior to elements, so Proposition 5 applies to nu'_j; the subsequence does not depend on r; the limit of (10) is (12) with Q=Q^*, Qt=Q^r | correct |
| Corollary 1 | Theorem A and Remark `rem:reduction`(b),(c) | correct |
| Corollary 2 | b=1 because |Q|->infinity at both ends; p>0 because Q is not constant on a half-line | correct |

## Issues

**I1 (to be fixed: the claim says more than the proof). Section 1, last sentence of Theorem C.** "Limits ... with mass structures S_n -> S" is not what Proposition 5 proves: there S_n is the part of ONE family S in (-m_n,infinity). Theorem B uses only this case, so nothing else changes. Replace the sentence by:
"If S is of type Z and nu_n are k-reflectionless with the label intervals (-m_n,infinity), m_n -> infinity, and the mass structures {J in S : J contained in (-m_n,infinity)}, suitably normalized, then a subsequence converges to a k-reflectionless measure with the mass structure S (Proposition 5)."
*Alternative, a general statement that is true (my proof).* Let Q_n be the quantile functions of k-reflectionless nu_n with mass structures S_n on I_n, let I_n -> I, and assume: (i) every (s,s'] in S is the limit of elements (s_n,s_n'] of S_n (the end points converge); (ii) every label of I that is not interior to an element of S is the limit of labels that are not interior to elements of S_n; (iii) Q_n=0 on the elements J_0^n -> J_0, Q_n(s_1)=1. Then a subsequence of Q_n converges almost everywhere to the quantile function of a k-reflectionless measure with the mass structure S. Proof: let n^{(n)} be the function n(s) of S_n. n^{(n)}(s)>=|s|, and n^{(n)}(s)<=C(s) for all n, because by (ii) there are labels beyond s that are not interior to elements of S_n and stay bounded. So (3) gives (a) with C(s); in (b) choose s_{j+1}>=2^{1+beta}C_3C(s_j); in (c) cut at the labels s_0^n -> s_0 of (ii). The rest is unchanged.
*By-product: a second proof of (F8).* For S of type R, S not empty, let S_n consist of all cells of a locally finite partition of (0,infinity) that contains the first n elements of S and otherwise only cells of length <=1/n. [A], Theorem 1(a), gives nu_n, (i)-(iii) hold, and the limit has the mass structure S. For S empty take t_+^{beta/2}dt. So existence for type R needs only the discrete case (sheet item (30)).

**I2 (to be fixed: numbering and outdated sentences). Section 15.** The sheet has items (34) (two orthogonal hyperplanes) and (35) (infinite Wolff energy) since 29 December. Replace "\item[(34)]" by "\item[(36)]". The following sentences of the sheet must be changed at the same time:
- item (31), "For two-sided sequences that are not light uniqueness is open." -> "For two-sided sequences that are not light uniqueness holds as well, by (36).";
- item (32), "(its uniqueness up to affine maps is open in general)" -> "(it is unique up to an increasing affine map, by (36))";
- "Still open": delete "uniqueness, up to affine maps, of the measures of (30) for two-sided sequences ... (for periodic measures see (20) and (23));" and replace "in the classes of (30) and (32) the ordered masses are complete parameters" by "by (36) the ordered masses are complete parameters for all of them".

**I3 (cosmetic, one clause of the proof). Section 5, first paragraph.** N^*(Q(s))=n(s) is needed also for a label s that is the left end point of an element, and there it uses that the atom of THIS element is isolated. Replace "(and since the atom at 0 is isolated, (F5))" by "(and since all atoms are isolated points of the support, (F5): if s is the left end point of an element (s,s'] of S, then Q(s) < Q(s'))".
**I4 (cosmetic). Section 1, definition of S(nu).** For a measure whose atom x is a limit of mass from the left, {Q=x} is the closed interval [s,s'], so "maximal intervals (s,s'] on which Q is constant" is ambiguous. Replace that sentence by: "The *mass structure* S(nu) is the family of the intervals (s,s'], one for each atom x, where [s,s'] is the closure of {Q = x}; s'-s is the mass of the atom."

**I5 (cosmetic). Section 7, Normalization.** Lemma 9 needs 1<=l<n. After "Let l be the index of the cell that contains s_*." add: "We use only M and n so large that the first cell ends before s_* and at least one cell lies between the cell of s_* and the last cell; then 1 <= l <= K-3."

**I6 (cosmetic). Section 1.** "main.tex, version 17" -> "main.tex, version 18" (labels unchanged; I checked the quoted statements in version 18).

**I7 (credit). Section 13.** Add: "A. Ferudun, *Equilibria of inverse-square repulsion on the line are arithmetic progressions*, unrefereed note, October 2026: equal particles, forces |x|^{-s} with 1 < s <= 2 (summable, unlike here). For equal weights and 0 < beta < 1 the analogous statement is contained in Corollary 2 (one atom per period)."

**I8 (sheet, summary (a), (b)).** If item (36) is added, (a) "and they determine the positions in the same sense if, for instance, they are bounded above and below" -> "and they determine the positions in the same sense"; (b) "Half-line measures nu in general. ... behind two isolated atoms they determine nu up to a translation and a dilation." -> "All product measures. The ordered masses (atoms, which may accumulate, and a non-atomic part) can be prescribed arbitrarily, with infinite total mass, and they determine nu up to a translation and a dilation (item (36))."

## The three points that decide the validity

1. *Lemma 2(a).* In (1) with A=[0,u], B=[v,y] the mass in [-y,0) enters only on the side of the compression and with the sign +. So a(y)y^{1+beta}<=C_1N^+(y), although nothing is assumed about N^-(y). With (c), N<=c_2^{-1}a(y)y^{1+beta}, this gives the balance N^-<=C_3N^+ at right points of the support. The constants come from Fubini's theorem on two intervals of length y/8 and from the mean value theorem; they do not see the measure.
2. *Lemma 9 with Proposition 10.* M_l[P_l(G)-P_l(z)]+sum w_iw_j[f(z_i,z_j)-f(G_i,G_j)]+(exterior)=theta sum_{i<=l}w_iG_i. Convexity makes every term on the left >=0, so the distance of z and G is controlled by theta alone, and theta->0 follows from restricted growth (Chebyshev). G does not depend on nu.
3. *Theorem 12, Steps 3 and 4.* If the slopes at the two ends differ, the force balance of [y/8,y/4] and [3y/8,y] for nu and for nut can agree up to C eps R_0 only if the left far mass is negligible; so a^-(y)<=eta N^+(y)y^{-1-beta} on the right and a^+(y)<=eta N^-(y)y^{-1-beta} on the left. At a transition (z_*,-u) both cannot hold, because a^+(u)=a^+(z_*)>=(c_2/2)N^+(z_*)z_*^{-1-beta} while N^-(u)u^{-1-beta}<=(C_3+eta)N^+(z_*)z_*^{-1-beta}.

## Numerical attempts to refute (`n060_R2_audit_code/audit_tests.py`, own code, floating point)

- Lemma 2(a) needs the constant field on the block only: 2507 pairs (block, point y) with random masses anywhere outside; the largest value of a(y)y^{1+beta}/N^+(y) was 0.8% of C_1.
- Lemma 7 (with and without wall force), Lemma 6 and Lemma 9(a),(b),(c): 646 random blocks (3-8 particles, beta in {0.1,...,0.9}, very unequal weights): no violation. (1754 cases were discarded because a solver did not converge.)
- Two-sided uniqueness: 5 to 60 random weights on each side of a central one, three extreme choices of the outside (one-sided mass 100 times the total): the spread of the logarithm of the central gap ratio falls in all 8 runs, for instance from 0.68 to 0.056 and from 4.0 to 0.48.

## Two closing remarks

**(1) Does it answer the question of the sheet?** The source asks for a full description of all reflectionless measures of the s-Riesz transform, d-1<s<d. Theorem B is a complete parametrization of those that are invariant under the translations parallel to a hyperplane: data = type and ordered masses, every datum occurs, the only freedom is an increasing affine map. It closes the uniqueness and existence questions that the sheet lists as open for product measures. It is not the full description: measures that are not products (concentric spheres, two orthogonal hyperplanes, others) are not covered, as the text says. The positions are given only as limits of finite convex problems, and no simpler proof of the theorem of the source is derived. The status should stay "partial".

**(2) Novelty and credit.** Two web searches on 29 December 2026 (unequal charges on a line with forces |x|^{-s} and prescribed masses; reflectionless measures of codimension smaller than one) found nothing close to Theorem B. Related: Georgakopoulos-Kolountzakis 2017 and the note in I7 (equal particles, summable forces), and work on flatness of reflectionless measures for integer s, which is a different question. The tools quoted from [A], [A2], [A3] and the paper are credited. Lemma 2 (balance of the two sides), Lemma 9 (monotone momentum balance) and Theorem 12 are new as far as I can tell.

*Not checked again line by line:* the proofs in the paper of (F1)-(F7), [A], Theorem 1(a), and [A3], Theorem 3. I compared the statements with their use, re-derived [A], Lemma 6, and [A2], Lemma 1, and read the proofs of `thm:windowmin`, `prop:windowdiscrete`, `lem:vague`, of [A], Lemmas 1-5, 7 and Proposition 8, and of [A3], Theorem 3, without finding a gap; for (F8) see also the second proof in I1.
