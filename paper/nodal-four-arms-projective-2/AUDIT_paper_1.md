Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES** (paper: fatal 0, major 0, minor 3, cosmetic 5; sheets: 1 credit sentence on N091, 1 label on N225). No statement changes.
Paper: `paper/nodal-four-arms-projective-2/main.tex`, md5 29fcedcea6bd87a6be84d552b11f6be7, version 1.0 (draft), 24 pages. Sheets: N091, N088, N096, N225 (state of the branch, 30 December 2026).
Paper audit 1 of N091 (second paper), 30 December 2026, begun 11:43 PT, finished 12:15 PT. The report of the other auditor was not opened.

# "Four-arm saddles of random spherical harmonics and large nodal components, II": paper audit 1

## Statements

"VALID" means: I derived the proof again, line by line, and found no error; results of the companion papers and of the literature are used as quoted. All pinpoint citations of [NFA], [FPP], [LNC], [NLT], [NDB] were compared with the sources (numbers in the PDFs). The companion papers themselves were not audited again.

| Statement | Result | Remark |
|---|---|---|
| Theorem 1.1(a), (b) (E N_R >= c n^2 R^(-7-delta), sphere, plane) | VALID | given Theorem 1.3; Section 9 |
| Corollary 1.2(a), (b) | VALID | (b): the bound of [FPP] holds for R^7 <= n with another constant |
| Theorem 1.3 (four arms, exponent 5 + delta) | VALID WITH FIX | issues 1, 2, 3; no change of the statement |
| Theorem 1.4, lower and upper bound for L_n | VALID | |
| Theorem 1.5(a) (variance, sphere) | VALID | |
| **Theorem 1.5(b) (variance, plane; no separate check before)** | **VALID** | Section 5.2 compared line by line with [NFA, Section 11] |
| Theorem 1.6(i)-(iii) (conditional on (X)) | VALID | |
| Lemmas 2.1, 2.2; 3.1, 3.3; Prop. 3.2; Prop. 4.1; Lemma 5.1 | VALID | citation: issue 5 |
| Lemma 6.1(a); 6.3, 6.4, 6.5 | VALID | (a) also tested numerically |
| Lemma 6.1(b), Lemma 6.2 | VALID WITH FIX | issue 1 |
| Lemma 7.1(a), 7.2, 7.3, 7.4; Prop. 7.5 | VALID | |
| Lemma 7.1(b) | VALID WITH FIX | issue 2 |
| Lemma 8.1 | VALID WITH FIX | issue 3 |
| Lemmas 9.1-9.9, choice of the noise level (9.4), (9.5) | VALID | cosmetic: issues 4, 6; Lemma 9.1 also tested on random examples |

**Not checked:** the books [AT07], [AW09], [Jan97], [Cha14] and the papers [KKL88], [Tal94], [RY97], [Fre97] were not opened (the theorem of [KKL88] was read as quoted in [KMS12]; for [RY97] I used my own short derivation of the bound that is needed); the "second proofs" of Remarks 8.2(b) and 9.10; the simulation of L_n. Opened: [KMS12] (Theorem 1.4 is quoted correctly), [Riv21], [MRV23], [GV20], [NS10] (Question 6.2).

## Issues

(Classes: fatal / major / minor / cosmetic. Line numbers of main.tex with the md5 above.)

**1 (minor). Lemma 6.1(b), line 529, and Lemma 6.2, line 549: the ranges do not fit.** For n close to R_1 the disc B(o,10R_1) is larger than the injectivity radius pi N, so "n >= R_1" is not enough. Lemma 6.2 allows points in a disc of radius 100R_1, but its proof for the sphere uses Lemma 6.1(b), which speaks only about B(o,10R_1). All applications have n >= R^2 and points in discs of radius 10R_1. Replacements:
* line 529: `\textup{(b)} If $n\ge R_1$, then` -> `\textup{(b)} If $n\ge20R_1$, then`
* line 549: `in a disc of radius $100R_1$` -> `in a disc of radius $10R_1$`

**2 (minor). Lemma 7.1(b), line 609: "So E N_y^2 <= C" needs more than "negligible".** N_y can be as large as R^C with C of the order J = 130/delta. The exceptional event in Lemma 6.3 is only called negligible, that is O(R^(-60)) (line 515); this does not control its contribution to E N_y^2. In fact this event (a derivative larger than lambda = log R) has probability at most exp(-c lambda^2). Replacements:
* line 519: `We use this without mention.` -> `We use this without mention. The exceptional event here, and with it the one in Lemma~\ref{lem:clusters}, has a probability of at most $R^{-K}$ for every $K$, if $R\ge R_0(k,K)$.`
* line 609: `is at most $R^{-\delta q'/2}$ for $J\le q'\le Q_0$, where` -> `is at most $R^{-\delta q'/2}+R^{-K}$ for $J\le q'\le Q_0$ and every $K$, where`

**3 (minor). Lemma 8.1, lines 694-704: discs about x != q are not the same in the two spaces.** The fields are compared in normal coordinates about q. The property A_rho(x), x in B(q,1), is defined with the disc B(x,rho) of the first space; to call q harmful for G one needs the disc of the second space. The distances from x differ by about r/(6N^2) (program 2), so a shift of rho by 1 is enough. Replacements:
* line 695: `\ge c\,\pi_4^{\mathbb F}(\rho)-R^{-20}$` -> `\ge c\,\pi_4^{\mathbb F}(\rho+1)-R^{-20}$`
* line 699, after `up to a negligible event.` (first occurrence): add ` In these coordinates the distances from a point $x\in B(q,1)$ in the two spaces differ on $B(q,5R_1)$ by at most $CR_1^3N^{-2}<1$, where $N$ belongs to a field on a sphere. So a function with the property $A_{\rho+1}(x)$ in the first space has the property $A_\rho(x)$ in the second one.`
* line 699: `has the property $A_\rho(x)$ is at least $c\,a|Q|\,\pi_4^{\mathbb F}(\rho)-e^{-R}$` -> `has the property $A_{\rho+1}(x)$ is at least $c\,a|Q|\,\pi_4^{\mathbb F}(\rho+1)-e^{-R}$`; in the same line `$c\,a|Q|\,\pi_4^{\mathbb F}(\rho)-O(R^{-28})$` -> `$c\,a|Q|\,\pi_4^{\mathbb F}(\rho+1)-O(R^{-28})$`
* line 701: `c\,a\,\pi_4^{\mathbb F}(\rho)-O(R^{-27})` -> `c\,a\,\pi_4^{\mathbb F}(\rho+1)-O(R^{-27})`
* line 711: `\ge c\,\pi_4^F(R/\eta)-R^{-20}` -> `\ge c\,\pi_4^F(R/\eta+1)-R^{-20}`. (Line 709 does not change, because [FPP, Theorem 1.3] holds for every radius.)

**4 (cosmetic). Line 795: "is at most 5".** A net for the centre with mesh t_c/lambda in a disc of radius CR has about lambda^2 R^(6+2 eps) points. The conclusion O(R^(-60)) does not change (R^(7-80)). Replacement: `is at most $5$` -> `is at most $7$`.

**5 (cosmetic). Line 256: the variance bound is in the proof, not in the statement, of [LNC, Lemma 2.2].** The lemma itself bounds a probability. Replacement: `By \cite[Lemma~2.2]{LNC}, in the units of $X$,` -> `By \cite[Lemma~2.2(b) and the proof of~(d)]{LNC}, in the units of $X$,`

**6 (cosmetic). Line 735: open and closed discs.** The annulus {R_i < d <= R_(i+1)} and the open disc B(x_j, R_i) leave out the points at distance exactly R_i. Addition after `The \emph{clusters} are the sets $\mathfrak c=\mathcal C\cap B(x_j,R_{i(x_j)})$.`: ` (In this construction the discs $B(\pm x_j,R_{i(x_j)})$ are closed.)`

**7 (cosmetic). Lines 99, 715, 926: references to internal records.** A reader of the paper has no access to them. (The values for n = 16 and 32 come from one program only, that of the constructor.) Replacements:
* line 99: `In simulations of two readers of this project $L_n$ was about` -> `In simulations, which are not used in the proofs, $L_n$ was about`
* line 715: `(b) In the audit records of this project there is a second proof of Theorem~\ref{thm:arms}. It moves` -> `(b) There is a second proof of Theorem~\ref{thm:arms}, which is not given here. It moves`
* line 926: `The audit records of this project contain a second proof of Theorem~\ref{thm:explicit}, which stays closer to \cite{FPP}:` -> `There is a second proof of Theorem~\ref{thm:explicit}, which is not given here and stays closer to \cite{FPP}:`

**8 (cosmetic). Line 526: what the older estimate gives.** The proof of [FPP, Lemma 4.1] gives R^4 n^(-2) for each angular mode; the sum over about 30R modes is larger, and the lemma itself has n^(-2+7c_1). The sentence is only a comparison and is not used. Replacement: `A direct estimate as in \cite[Lemma~4.1]{FPP} gives only $R_1^4n^{-2}$.` -> `A direct estimate as in the proof of \cite[Lemma~4.1]{FPP} gives only $R_1^4n^{-2}$ for each term of the sum.`

All replacements of issues 1-8 were applied to a copy: each old text occurs exactly once (issue 3, `up to a negligible event.`: first occurrence after `Fix a point $q$ in both spaces`), three runs of pdflatex, no warnings, 24 pages.

## Comparison with the sheets and with the first paper

* **N091** (11), (12), (14), (15), head, summary, "What remains open": the same statements as Theorems 1.3, 1.1, 1.2(b), 1.4, 1.6; 5/7, 2/7, 13/4 and 5/13 are right. **S1 (minor, credit).** Lines 320-321: the theorem of Kahn, Kalai and Linial has the order log n (largest influence >= c t(1-t) log n / n), not (log n)^(1/2). The paper is right (Section 1.5). Replacement (in the source there is a line break after `product measures; the`): `The order $(\log n)^{1/2}$ in (14) is that of the theorem of Kahn, Kalai and Linial for product measures; the Gaussian version is due to Keller, Mossel and Sen \cite{KMS12}.` -> `The argument for the lower bound in (14) is that of Kahn, Kalai and Linial, whose theorem for the discrete cube has the order $\log n$; the order $(\log n)^{1/2}$ is that of the Gaussian version, which is due to Keller, Mossel and Sen \cite{KMS12}.`
* **N096**, Theorem 7: the same as Theorem 1.5(a). **N088**: one sentence, right.
* **N225**, addition after (12): the same as Theorem 1.5(b). **S2.** From my side the label can go. If the second audit agrees, lines 825-826: `it is written out in the draft paper named below, and it has not been checked separately (label: claimed, audit pending).` -> `it is written out in the paper named below (Theorem~1.5(b)) and was checked in the paper audits.`; adapt line 992 (`the version of C1 for the plane is not checked separately`) in the same way.
* **First paper** `nodal-four-arms-projective`: problem (5) of its Section 9 is the question that is quoted in Section 1.2; its note of 30 December 2026 (L_n; exponents 7 and 5; gamma < 2/7) and the note in `nodal-four-arms` agree with the theorems here.

## Optional improvements

1. Theorem 1.1(b): the proof gives an explicit T_0(R). `\item[(b)] $\E N_R(T;F)\ge c_\delta\,T^2R^{-7-\delta}$ for all $R\ge1$ and $T\ge C_\delta R^{7+\delta}$.`
2. Section 1.5, credit: the result of [Riv21] is about a non-contractible loop on the torus, so it is the closest predecessor of the lower bound in Theorem 1.4. `... was used in this way by Rivera \cite{Riv21}, for the level at which a loop that is not contractible appears on a torus, and by Muirhead, Rivera and Vanneuville \cite{MRV23}, for crossing events; they bound the variance of the level at which the event occurs, see also Chatterjee \cite{Cha14}.`
3. Section 9.2, after "Almost surely 0 is a regular value of g^+-": `(where $\chi_{\mathfrak c}=1$, because $h$ has almost surely no critical value $\pm\tau$; elsewhere by (P))`. The function chi_c depends on h, so a reason is useful.
4. Lemma 9.9, second item: `By (Q4)` -> `By Borell's inequality, since the variance is at most $1$,`. The exponent a_0^2/10 needs the sharp constant.
5. Lemma 9.2, proof: `in a neighbourhood of its closure` -> `on its closure`. This is what is true and what is needed.

## Sections (log)

### 11:56 PT. Section 5 (Theorem 1.5; part (b) had no separate check before)

(An entry of 11:52 PT was written before the comparison was finished; this one replaces it.)

* **Quotations.** [NFA] = `paper/nodal-four-arms` read: Sections 8-11, Lemma 2.2, 2.6; numbers compared with its PDF. (5.1) = Lemma 8.3 + Prop. 8.2; (5.2) = Lemma 9.1 + first display of Section 9.5 (the o(1) is uniform in n for delta -> 0); (5.3) = Lemma 9.3; (5.4) = Lemma 9.4 with L := r and D_1 := L, 2L, difference of the two. All right. The hypotheses there are only m >= 5 odd, delta log n <= 1, n >= n_0(m), so delta down to n^(-2) is allowed. Unit 1/n against 1/N: radii change by the factor 1 + 1/(2n), the maximum M by a bounded factor.
* **Lemma 5.1.** Derived again. The proof of [NFA, Lemma 2.2] does not use the number of points. The joint covariance of the jets of u at q_i and of f at x is alpha Gamma + (1 - alpha)(block diagonal) >= c Id. Replacing q by -q changes no term (m - 1 is even). Isolated simple point: conditional mean theta^(m-1) H_(m-1)(a/theta), total C n^(4k) l^(-(m-1)/2) <= n^(-k). Other tuples: b <= k clusters, delta^s (L^2)^b (l^2)^(s-b), times L^(-k). Correct. (The lower bound delta >= n^(-2) is not needed.)
* **5.1, sphere.** All exponents recomputed by hand and with exact fractions for eps = 0.01, ..., 0.99 (program 1 in the appendix): no failure. r <= kappa_0 n and L >= C r hold for large n. **Theorem 1.5(a): VALID** (given [NFA]).
* **5.2, plane.** Compared with [NFA, Section 11]: jump eps_x^R, |eps_x^R - eps_x^(<=r)| <= 1_(A_r) if r <= d = R - |x|; boundary term C delta R (delta R)^(1/2); no factor 2 at the point next to x. The restriction |q| < R/2 does no harm in (5.3), (5.4), Lemma 5.1, because absolute values are summed over q. Strip d <= Y: R^(3/2+theta). Scales with L R^(-theta/20) > d: split at r = d, and the integral over d gives R^(2-1.45 theta) + R^(3/2+0.55 theta). **Theorem 1.5(b): VALID** (given [NFA]).

### 12:02 PT. Section 9 (Theorem 1.1, Corollary 1.2; the integrator's form, one reader before)

* **Quotations, read in the sources.** [FPP] Lemma 7.2 (used with d = 2R <= n/4), Lemma 7.4 (used for B_c in B(y, 4R_i), 4R_i < rho_*), Section 7.3 (law of h_y, Hessian shift -nu v/2), (7.9), Section 8.3, Theorem 1.1(a), Lemma 2.2; [LNC] Theorem 4(a) (lambda a large constant, r = R/n). Hypotheses hold in each case.
* **9.1, (P).** At most k discs of radius r_0 meet at most 2(k-1) of the 2k+1 annuli. Discs B(x_j, 3R_i) disjoint, C in B_c is c, distance to the circle >= 4R. That 0 is a regular value of g^+- although chi_c depends on h: inside {chi = 1} it says that h has no critical value -+tau, elsewhere it is (P). Correct.
* **Lemma 9.1.** Cover relations in the lattice of non-crossing partitions join two blocks with a common negative neighbour, so every step is one bridge. Both cases of the step (same domain / different domains) checked on the sphere; n_- - n_+ grows by 1 each time. A domain without merging block keeps its arcs. **VALID.**
* **Lemma 9.2, 9.3.** VALID. (In 9.3: g^- <= w_2, since h <= h_y + tau/4 and 3/4 tau chi <= tau chi.)
* **(9.3), Lemma 9.4.** k eps/2 >= 100; 80 circles: with a net of mesh t_c/lambda the position of the centre costs R^(6+2 eps), not R^5, see issue below; total R^(-74), enough. gamma_* <= C p^(1/2) and tau^2 p^(1/2) << p hold because p >= R^(-5-eps). **VALID.**
* **(9.4), (9.5).** theta-bar for j+1 is tau for j. Growth between the two bounds is at most R^(10+4 eps) < R^12. The number of steps depends only on eps, so tau >= R^(-2-2 eps) needs eps > 3e, true. **VALID.**
* **Lemma 9.5.** Radii 7k r_0, 20k^2 r_0 lie in [R^(-2e), R^(-e/2)] (Lemma 6.5). Pairs / T_0 gives V/10. **VALID.**
* **Lemma 9.6 (odd n).** g^-(-x) = -g^+(x), so w_1 and -w_2 are disjoint; the loops can meet only on the short segments. Pair count: M(M-1)/2 <= M C_1 lambda. **VALID.**
* **Lemma 9.7.** Projection to the convex hull; for odd n no cancellation because of kappa_1. **VALID.**
* **Lemma 9.8.** h + u <= U checked outside the spots and in the three kinds of spots. The isotopy keeps the circles, so w-hat stays in O_w. If D_w = D_w', then x_(Y_0') lies in w and in w'. **VALID.**
* **Lemma 9.9.** Shift costs R^(-32 a_0^2 |phi|^2 + o(1)). Item (b): Borell with variance <= 1 gives R^(-a_0^2/8 + o(1)), and 2a_1 = a_0^2/50. Antipodes of non-essential clusters are non-essential (for odd n: #P + #N = m + 1). **VALID.**
* **9.7.** All four subtractions checked; 7 + 4 eps < 10. Order of constants consistent (k, e, A_0, T_0, C_*, a_0, A_1, a_1, R_0: each depends only on earlier ones). Plane: [FPP, 8.3] with E N_(R') <= C n^2/R' and R' = C_8 R^K. **Theorem 1.1(a), (b) and Corollary 1.2(a), (b): VALID**, given Theorem 1.3 and the quoted results.

### 12:07 PT. Sections 6, 7, 8 (Theorem 1.3; second pass, every step derived again)

* **Lemma 6.1.** (a) Recurrences with beta_k, beta_(n+1) = 0, antisymmetric matrices, Duhamel, mean of s^2 sin^2 + s^4 cos^4 = s^2/2 + 3s^4/8. Numerical test (program 2): |Q - J| N^2/(r + r^3) <= 0.105 for n = 20, 60, 200, 500 and 0 < r < pi N, and about 0.042-0.045 for 1 << r << N: the order r^3/N^2 is exact, as the paper says. **VALID.** (b) VALID WITH FIX (issue 1).
* **Lemma 6.2.** q^2 gaps, at most q(q-1)/2 distances; van der Corput between groups; second fact from [RY97]. The disc of radius 100 R_1 does not fit Lemma 6.1(b) (issue 1). **VALID WITH FIX.**
* **Lemmas 6.3, 6.4, 6.5.** VALID. (6.5: exponent 112.5 >= 110; 30 e^(1/2) + 4e < 10 for e < 1/10, so the net of mesh R^(-10) is fine enough.)
* **Lemma 7.1.** (a) types, equivalence relation, |z_j - z_l| >= s_i - r_0/5. VALID. (b) VALID WITH FIX (issue 2).
* **Lemma 7.2.** Way at most 15 e_0/b_+ = 0.15 r_1; all three cases at the end of the motion. **VALID.**
* **Lemma 7.3.** Free annulus; 2 e_0 bound for the glued family; b_1, b_2 do not move because they are at distance >= w + 1/2 from B(x, r); a maximum or minimum does not change the connection of b_1, b_2, so y is a saddle; w/2 - 1 >= eta rho since 16J + 8 < 20J. **VALID.**
* **Prop. 7.5.** Kac-Rice in (y, s), Cameron-Martin with |s kappa_Sigma| <= R^(-1), averaging over q because the net is not invariant, E_(mu_y)[1_A N_y] <= C pi_4 + R^(-28). **VALID.**
* **Lemma 8.1.** Exponents: R^(3+3 delta-5-10 delta) = R^(-2-7 delta) < a = R^(-2-6 delta) <= b_-. Division by a costs R^(2+6 delta), still O(R^(-20)). VALID WITH FIX (issue 3: discs about x != q in the two metrics).
* **Theorem 1.3.** (n')^(-2) >= R^(-5-10 delta)/4, rho = R/eta <= R^(1+delta). **VALID** after the fixes. 8.1 (order of constants): no circle.
* Program 3: random test of (9.2) and Lemma 9.1 on a triangulated sphere (2562 vertices, up to 14 discs, 1500 colourings, sum of the e_c = 6009): no violation.

### 12:10 PT. Sections 2, 3, 4 (Theorems 1.4, 1.6; second pass)

* **Quotations.** [FPP] Section 3.1 (sign T), Lemmas 3.1, 3.2, (3.2) (non-degenerate for y != +-x, even and odd n), Lemma 7.4; [LNC] Lemma 2.2(b) gives (3.1) of P2 with the constant 8/(pi rho) after the change of units; the variance bound e^(-2k) stands in the proof of Lemma 2.2(d) (issue 5). Independent check: |Q_j(r)| <= (r/2)^j/j!.
* **Section 2.** Lemma 2.1: jump 2 sgn v(x), two zeros +-x. (2.1): eigenvalue 4 pi N^2/(2n+1) = 2 pi N, then 8 pi^2 N^3. (2.2): (2 pi)^(-3/2). Lemma 2.2: p = 1.1, theta = 29/33, exponent -17/33 + 58/264 = -0.2955 <= -1/4. 2.3: 0.0984 > 0.09. **Lower bound in Theorem 1.4: VALID.**
* **Lemma 3.1.** Lambda^(-1) - I = -E + E^2 Lambda^(-1); bounds for the trace, the compression and the determinant; Phi even and zero at t_j = 0, so divisible by t_j^2; maximum principle on the polydisc. Constants depend only on p and dim zeta_0. **VALID.**
* **(3.2), Lemma 3.3, Prop. 3.2.** Hypothesis of Lemma 3.1 in all three cases of (i, j); (3.9) with the map to the nearest point: cycles of length >= 3 are impossible (i^2 would decrease the index), cycles of length 2 give M^2; exponents with p = 1 + eps_0/4, (1 + eps_0)/p > 1 + eps_0/2, k eps_0/2 >= 1, A^(2k) <= C M^(eps_0/4). **VALID.**
* **4.1.** (4.1) (derivative in u at 0, continuous by Cameron-Martin); Pi <= C M^(-1/2 + eps_0). **Upper bound in Theorem 1.4: VALID.**
* **Prop. 4.1.** Jumps: j in {-1, 0, 1}; joined in B(x, d(x)) implies j = 0 (cases x inside / outside B(o, R/2)); j <= 0 on B(o, R/2). Tangencies on both circles: every case changes X_R by at most 1; term R: C tau M^(3/2). No factor 2, since -x is not in U. **VALID.**
* **Theorem 1.6.** (i) induction over beta; (ii) also for n/20 <= L <= kappa_0 n by monotonicity; (iii) q_z + 1 regions, one component each. **VALID.**

## Appendix: programs

(Python 3; numpy, scipy, mpmath. They are tests, no proof uses them.)

**Program 1: exponents of Section 5.** Output: failures: none for eps = 0.01, ..., 0.99.

```python
# Curated by Paata Ivanisvili
# Exponent arithmetic of Section 5 (exact fractions). Powers of n (resp. R).
from fractions import Fraction as F
import math
bad=[]
def chk(name,cond):
    if not cond: bad.append(name)
for num in range(1,100):
    eps=F(num,100); th=eps/6; k=math.ceil(F(10)/th); th0=th/40
    m=math.ceil(1+F(120)/th); m+= (m%2==0)
    chk('4theta<eps',4*th<eps); chk('delta>=n^-2',-4*th-1>=-2)
    chk('near points',-4*th+F(3,2)*th==-F(5,2)*th)
    chk('(5.4) term',F(3,2)-th/20*F(m-1,2)<=-1)
    # delta*L > n^-theta  =>  L^{-1/2} < n^{(theta-4theta)/2}
    chk('L^-1/2',(th-4*th)/2==-F(3,2)*th)
    chk('pi(dL)^1/2',(th/20-4*th)/2==th/40-2*th)
    chk('pi^-1/2k',F(10,2*k)<=th/2)
    a=th/2+2*th0+th/40-2*th; b=th/2+2*th0-F(3,2)*th
    chk('a=-1.425',a==-F(1425,1000)*th); chk('b=-0.95',b==-F(95,100)*th)
    chk('both<=-theta/2',max(a,b)<=-th/2)
    chk('pi<n^-10',-10*(1-F(1,2*k))+2*th0+F(1,2)<=-1)
    # plane, strip s<=L R^{-theta/20}, L<=2R (exponent 1)
    pref=1+th/2+2*th0
    chk('0.55',pref==1+F(55,100)*th)
    t1=pref-2*th+1; t2=pref+F(1,2)
    chk('t1',t1==2-F(145,100)*th and t1<2); chk('t2',t2<=F(3,2)+th and t2<2)
    chk('strip d<=Y',1+th+F(1,2)<2)
    chk('final',2-4*th>2-eps)
print('failures:',sorted(set(bad)) or 'none','for eps=0.01..0.99')
```

**Program 2: Lemma 6.1(a), distances in Lemma 8.1.** Output: largest ratio 0.1045; distances differ by r/(6N^2) for |x| = 1.

```python
# Curated by Paata Ivanisvili
# (A) Lemma 6.1(a): |Q(r)-J(r)|_{l2(Z)} * N^2/(r+r^3) must stay bounded for 0<r<pi N.
# (B) Lemma 8.1: geodesic distance on the sphere of radius N against the Euclidean one in
#     normal coordinates about q, for |x|<=1, |z|=r (discs about x != q).
import numpy as np
from scipy.special import jv
def Q(n,theta):
    # normalized: Q_k = sqrt((n-k)!/(n+k)!) P_n^k(cos theta), positive near 0; downward-stable via ODE-free recurrence in degree
    x=np.cos(theta); s=np.sin(theta); out=np.zeros(n+1)
    logc=0.0
    for k in range(n+1):
        if k>0: logc+=0.5*np.log((2*k-1)/(2.0*k))
        # start: P_k^k normalized = prod sqrt((2j-1)/(2j)) s^k
        lp=logc+(k*np.log(s) if k>0 else 0.0)
        if lp<-600: out[k]=0.0; continue
        p0=np.exp(lp); pm=0.0
        for m in range(k,n):
            a=(2*m+1)/np.sqrt((m+1)**2-k*k); b=np.sqrt(m*m-k*k)/np.sqrt((m+1)**2-k*k)
            p0,pm=a*x*p0-b*pm,p0
        out[k]=p0
    return out
print('(A) n, r, |Q|^2 (must be 1), ratio |Q-J| N^2/(r+r^3)')
worst=0
for n in (20,60,200,500):
    N=n+0.5
    for r in (0.5,2,5,10,0.25*N,0.5*N,1.0*N,2.0*N,3.0*N):
        if r>=np.pi*N: continue
        q=Q(n,r/N); ks=np.arange(0,n+1); w=np.where(ks==0,1,2)
        K=int(max(n,r)+60); kk=np.arange(0,K+1); J=jv(kk,r); qq=np.zeros(K+1); qq[:n+1]=q
        ww=np.where(kk==0,1,2); d=np.sqrt((ww*(qq-J)**2).sum()); ratio=d*N*N/(r+r**3); worst=max(worst,ratio)
        print(n,round(r,2),round((w*q*q).sum(),9),round(ratio,5))
print('largest ratio',round(worst,4))
print('(B) max over angle of |d_X(x,z)-|x-z||, |x|=1, against r/N^2')
for N in (1e3,1e4):
    for r in (3,30,0.1*N):
        om=np.linspace(0,2*np.pi,721); a=1/N; b=r/N
        import mpmath as mp
        mp.mp.dps=40; m=0
        for o in om[::12]:
            c=mp.cos(a)*mp.cos(b)+mp.sin(a)*mp.sin(b)*mp.cos(o)
            dx=N*mp.acos(c); de=mp.sqrt(1+mp.mpf(r)**2-2*r*mp.cos(o)); m=max(m,abs(dx-de))
        print(int(N),r,mp.nstr(m,4),'ratio to r/N^2:',mp.nstr(m*N*N/r,4))
```

**Program 3: (9.2) and Lemma 9.1 on a triangulated sphere.** Output: 1500 trials, sum of e_c = 6009, 0 violations of (9.2) or of #W >= sum e_c, 1183 strict cases.

```python
# Curated by Paata Ivanisvili
# Random test of (9.2) and Lemma 9.1 on a triangulated sphere (site colouring of an icosphere).
# g^- <= g^+ differ only inside disjoint discs, at distance >= 1 from their boundary cycles.
import random, itertools, sys
from collections import deque
def icosphere(k):
    t=(1+5**.5)/2
    V=[(-1,t,0),(1,t,0),(-1,-t,0),(1,-t,0),(0,-1,t),(0,1,t),(0,-1,-t),(0,1,-t),(t,0,-1),(t,0,1),(-t,0,-1),(-t,0,1)]
    F=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    nrm=lambda p:tuple(c/sum(x*x for x in p)**.5 for c in p); V=[nrm(p) for p in V]
    for _ in range(k):
        mid={}; G=[]
        def m(a,b):
            e=(min(a,b),max(a,b))
            if e not in mid: V.append(nrm(tuple((V[a][i]+V[b][i])/2 for i in range(3)))); mid[e]=len(V)-1
            return mid[e]
        for a,b,c in F:
            x,y,z=m(a,b),m(b,c),m(c,a); G+=[(a,x,z),(b,y,x),(c,z,y),(x,y,z)]
        F=G
    A=[set() for _ in V]
    for a,b,c in F: A[a]|={b,c};A[b]|={a,c};A[c]|={a,b}
    return A
A=icosphere(4); n=len(A); print('vertices',n)
def dist(s,R):
    d={s:0};q=deque([s])
    while q:
        v=q.popleft()
        if d[v]==R: continue
        for w in A[v]:
            if w not in d: d[w]=d[v]+1;q.append(w)
    return d
def comps(S):
    S=set(S);lab={};c=0
    for v in S:
        if v in lab: continue
        lab[v]=c;q=[v]
        while q:
            a=q.pop()
            for w in A[a]:
                if w in S and w not in lab: lab[w]=c;q.append(w)
        c+=1
    return lab
random.seed(7); bad=0; tot=0; esum=0; strict=0; wmin=None
for trial in range(1500):
    R=random.choice([3,4,5]); cent=[];used=set()
    order=list(range(n));random.shuffle(order)
    for v in order[:400]:
        D=dist(v,R)
        if used & set(D): continue
        cent.append(D); used|=set(w for u in D for w in A[u])|set(D)
        if len(cent)>=random.randint(1,14): break
    # correlated background colouring + sparse changes inside the discs
    base=[random.gauss(0,1) for _ in range(n)]
    for _ in range(random.choice([0,1,2,4])): base=[(base[v]+sum(base[w] for w in A[v]))/(1+len(A[v])) for v in range(n)]
    gm=[x>0 for x in base]; gp=gm[:]
    for D in cent:
        inner=[v for v in D if D[v]<=R-1]; r=random.choice([.05,.2,.5,1.])
        hub=random.choice(inner)
        for v in inner:
            if random.random()<r and (v==hub or random.random()<.5 or v in A[hub]): gm[v]=False; gp[v]=True
    bd=set(v for D in cent for v in D if D[v]==R)
    def count(g,sg):
        lab=comps([v for v in range(n) if g[v]==sg]); return lab,{lab[v] for v in bd if g[v]==sg}
    Pm,npm=count(gm,True);Pp,npp=count(gp,True);Nm,nnm=count(gm,False);Np,nnp=count(gp,False)
    E=0;Wp=set();Wm=set()
    for D in cent:
        B=[v for v in D]; c=[v for v in D if D[v]==R]
        def part(g,sg):
            lab=comps([v for v in B if g[v]==sg]); d={}
            for v in c:
                if g[v]==sg: d.setdefault(lab[v],set()).add(v)
            return {frozenset(s) for s in d.values()}
        a,b=part(gm,True),part(gp,True); E+=len(a)-len(b)
        for blk in a-b: Wp.add(Pm[next(iter(blk))])
        a2,b2=part(gp,False),part(gm,False)
        for blk in a2-b2: Wm.add(Np[next(iter(blk))])
    lhs=(len(npm)-len(npp))+(len(nnp)-len(nnm)); tot+=1; esum+=E
    if lhs!=E or len(Wp)+len(Wm)<E: bad+=1
    if len(Wp)+len(Wm)>E: strict+=1
print('trials',tot,'sum of e_c',esum,'violations of (9.2) or #W>=sum e:',bad,'strict cases',strict)
```

**Program 4: variance bound in Section 3.3.** Output: bound e^(-300) for k = 60, needed e^(-120); 0 violations of |Q_j(r)| <= (r/2)^j/j!.

```python
# Curated by Paata Ivanisvili
# Section 3.3: variance of f - Pi_{y,k} f at distance r<=4, k>=60, i.e. 2*sum_{j>k} Q_j(r)^2 <= exp(-2k)?
# |Q_j(r)| <= (r/2)^j/j! (Gegenbauer polynomials are maximal at 1; prod (N^2-(i-1/2)^2) <= N^(2j)).
from mpmath import mp, mpf, factorial, exp, legenp, cos, sqrt, log
mp.dps=60
worst=0
for k in (60,61,80,120):
    s=2*sum((mpf(2)**j/factorial(j))**2 for j in range(k+1,k+60))
    print('k',k,'log of bound',mp.nstr(log(s),6),'needed',-2*k)
# check of the pointwise bound for some n,j,r
bad=0
for n in (10,40,150):
    N=n+mpf(1)/2
    for j in (1,2,5,9):
        for r in (mpf(1)/2,2,4):
            th=r/N; x=cos(th)
            # P_n^j via explicit Gegenbauer sum
            v=abs(legenp(n,j,x,type=2))*sqrt(factorial(n-j)/factorial(n+j))
            if v>(mpf(r)/2)**j/factorial(j)*(1+mpf(10)**-20): bad+=1
print('violations of |Q_j(r)|<=(r/2)^j/j!:',bad)
```
