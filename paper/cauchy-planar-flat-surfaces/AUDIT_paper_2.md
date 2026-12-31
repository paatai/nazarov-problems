Curated by Paata Ivanisvili

# N054, Paper I "Complex measures with vanishing Cauchy transform and planar flat surfaces": paper audit number 2

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue. 10 minor issues (1 to 5, 9, 10, 12, 13, 16), 7 cosmetic ones (6, 7, 8, 11, 14, 15, 17). All theorems, propositions and lemmas are true as printed; one remark (12.3) is false as printed, because a hypothesis is missing. All fixes are written out below.

main.tex md5 4ddee485b9c42e20d076bf1998c74278 (frozen copy in EX/n054_paperI_audit_version/), 50 pages, main.pdf md5 6072bbcfc82230ce0e8de976d0e5a332. Started 15:13 PT, finished 15:42 PT, 30 December 2026. The report of the other auditor was not opened. I was the auditor of part R3 of the constructor texts; the fixes N1 and N2 of my delta check are in Lemma 9.5 (b), (c) and Lemma 9.4 of the paper, so for these two places the other auditor is the independent reader.

## Table of statements

| statement | verdict | remarks |
|---|---|---|
| Def. 2.1 to 2.6 | ok | (S), (P), (N), ends: signs of the residues checked on m/z |
| Lemma 2.7 (a), (b), (c) | VALID | new pairs (psi_b x, phi_a x) in (c) checked |
| (2.2), Lemmas 2.8, 2.9, 2.10 | VALID | |
| Lemma 6.1, 6.2 (with Cartan's lemma) | VALID | constants recomputed; W_j = 1 on {W_j > 0} for the second function needs L >= 2: ok |
| Lemma 6.3 | VALID | signs checked on [-1,1] |
| Lemma 6.4 | VALID WITH FIX | issue 6 (notation in the proof of (c)) |
| (D1) to (D3), Lemma 6.5 | VALID | signs of the flux checked |
| Lemma 9.1, 9.2 | VALID | 4 pi l Lambda recomputed |
| Lemma 9.4 (i), (ii), (iii) | VALID | strip for 3r in (ii): ok |
| 9.4 (S2), (S3) first part; 9.5 (S4) | VALID | |
| Lemma 9.5 (a), (b), (c) | VALID | |
| 9.7 (S1), (S3) second part; Prop. 9.3 | VALID WITH FIX | issue 1 (order of the subsequences) |
| 9.8 embedding, branch | VALID | |
| Lemma 10.1 | VALID | |
| sets A_j, flux t_j, disjoint | VALID | |
| Prop. 10.2 | VALID WITH FIX | issues 2 to 5, all small |
| (N) in 10.3 | VALID | 2/i, 16/i, 32/i and 4 int\|F\| recomputed |
| (7.1), 7.1 good points, (7.2) | VALID | F^+ = -2 pi i g/tau on the circles recomputed |
| 7.2 boxes, (7.3); 7.3 bridges, (7.4); Lemma 7.1 | VALID | kappa, theta_0, 5 theta_0 recomputed |
| 7.4 bundles | VALID | 3\|B\| classes, at most 5 pieces each |
| Prop. 7.2, alpha_j, (7.6), (7.7) | VALID | weak* limits: Fatou with s < S, then S to infinity |
| Lemma 8.1 (a), (b); (8.1); Lemma 8.2 | VALID | sign of lambda_v checked on both sides |
| Prop. 8.3 | VALID | (pi/2) e_j <= 2 e_j; the form dp_1 ^ dp_2 recomputed |
| Prop. 11.1, Steps 1 to 5 | VALID | Step 4: order eta, a_1, l_1, j, k, x_0, r, n is right; issue 8 (cosmetic) |
| 11.2 uniqueness | VALID | |
| Prop. 11.2 (no closed orbits) | VALID | 16 omega P <= 0.4 p_0 recomputed; issue 7 (cosmetic) |
| Prop. 11.3 (planar); 11.5 | VALID | uses Lemma 9.5 (c) for the pairs (x_i,x_i) |
| Prop. 3.1 (a), (b), (c); Z_phi not 0 | VALID | Delta Y = -2 Y_s x Y_t recomputed; issue 11 (cosmetic: orientation) |
| Prop. 3.2 (a), (b), (c), (3.4), (3.5) | VALID | |
| (4.1), Lemma 4.1 (end points) | VALID | sides of the loop checked for both signs of a' |
| Lemma 4.2, (4.2) | VALID | kernel identity recomputed, also at w = a and w = infinity |
| 4.3: F = C nu, m_j' = m_j, nu_c without atoms, (4.4) | VALID | signs of m(c) checked for a' > 0, a' < 0, forward, backward |
| Lemma 4.3 (mass near a jump) | VALID | r/8, r/20, r/5 recomputed; closed discs ok |
| 4.5 principal value, Steps 1 to 4 | VALID | 4 R^{3/2}, 2/pi, -conj(w) recomputed |
| Lemma 4.4 ((N) does not depend on Z) | VALID | connectedness is used and is assumed in Thm 1.3 (b) |
| 12.1 (branch), Ex. 12.1 | VALID | residue -m_j for iota A_j checked |
| 12.2 (embedding) | VALID | |
| 12.3 (uniqueness on Gamma) | VALID | all o(rho) terms (i) to (v) checked |
| 12.4: polygons, nu(gamma) = -(e+e')/2 pi i, regular m-gon | VALID | orders at 0, infinity, roots of unity recomputed |
| Prop. 12.2 (rational squares) | VALID | cases k odd, k >= 4, k = 2, infinity checked |
| Remark 12.3 (three arcs, genus 2) | **FALSE as printed**, VALID WITH FIX | issue 9 |
| Ex. 12.4 (Cantor set) | VALID | |
| Prop. 12.5 (real measures) | VALID | dp_1 ^ dU = -1_Y\|F\|^2 dx ^ dy recomputed |
| Remark 12.6 (positive measures) | VALID WITH FIX | issue 10 |
| 13.1 (13.1), (13.2), Thm 1.4 (a), (b) | VALID | |
| Ex. 13.1 (i), (ii) | VALID | (2\|m\|/pi) 2^l recomputed; the shift rho_l^2/2 against the thickness rho_l 8^{-l}: ok for suitable radii |
| Prop. 13.2 | VALID | -b/m on both ways |
| Ex. 13.3 to 13.6 | VALID | 13.5: a_1, a_2, a_3 and m_1^2+m_1m_2+m_2^2 = 0; 13.6: 3/4, 7/4, 4/7, 5/2 recomputed |
| 13.5 Steps 1, 2; Thm 1.4 (c) | VALID | total mass 1, a_1(Z_1), p^2 = 2 eta recomputed |
| (5.1), (T1), (T2), (5.3), Lemmas 5.2, 5.3 | VALID | algebra of (b) and exponents 20/11, 4, 5/4 recomputed |
| Lemma 5.4 (one step), Prop. 5.1, Remark 5.5 | VALID | 3 eps, 4 eps, 8 eps + eps + 4 eps + eps = 14 eps; 14/16 < 1 |
| Theorem 2.11 (a) to (d), quoted | agrees with the sources | S, Thm 2; Z, Thm 1 (h = 0); At, Thm 1.1 (b) opened |
| Theorems 1.1 to 1.4 | VALID | they are what Sections 2 to 13 prove |
| Introduction | VALID WITH FIXES | issues 9, 12, 13 |

## Issues (classes: fatal / major / minor / cosmetic; lines of main.tex)

**1. minor. Section 9.7, l. 1199 (and 9.4, l. 1162): order of the subsequences.** T and Sigma are built in 9.4 with indices n that depend on x_0. In 9.7 a further subsequence is taken (Lemma 9.5 (b)), and the proof of (S1) and of (S3) needs infinitely many n that belong to both. As printed, the indices of x_0 may all be lost. *Fix:* insert at the beginning of 9.7, before "\emph{\textup{(S1)}.}":
```latex
The conclusions of Lemma~\ref{lem:crossconv} do not refer to the sets $T$ and $\Sigma$. We now pass once and for all to a subsequence for which this lemma, with the two applications of part (b) below, holds, and for every typical $x_0$ we construct $T$ and $\Sigma$ again as in Section~\ref{ss:flat} with indices $n$ from this subsequence. (S2) and the first part of (S3) hold for the new sets by the same proof, and (S4) does not depend on them.
```

**2. minor. Prop. 10.2, l. 1249.** "an orbit that stays in B on the sheet 1 tends to x_j" is false if nu_n has other atoms in B. *Fix:* replace "because by (D1) ... tends to $x_j$." by
```latex
because by (D1) and the theorem of Poincar\'e and Bendixson almost every orbit that stays in $B$ on the sheet $1$ tends to $x_j$ or to another atom of $\nu_n$ in $B$, and the latter orbits have a flux $\le2\pi|\nu_n|(B\setminus\{x_j\})$. Here and below these atoms are counted as charges, and an orbit that tends to such an atom is said to meet it.
```

**3. minor. Prop. 10.2, l. 1251.** For a general curve e' the closed curve need not be simple (e' may leave B or end at a charge, and k_s may cross it several times); then Cauchy's theorem gives winding numbers without a bound. Only two cases are used: e' in the family L, and the point where k_s leaves B. *Fix:* replace "let $k_s(t)$ lie on a curve $e'$ that comes from $c$ in $B$, $k_s(t)=e'(s')$." by
```latex
let $k_s(t)=e'(s')$ with $e'\in\mathcal L$, or let $k_s(t)$ be the first point of $k_s$ on $c$ and suppose that an orbit of $\phi^n$ enters $B$ there; in the second case let $e'$ be this point and $s'=0$. As $e'\in\mathcal L$ divides $B^\circ\setminus(e\cup\{x_j\})$ into two parts and $k_s$ crosses it in one direction only, the following closed curve is simple.
```
and "So $s'>0$. Hence" by "So the second case is impossible, that is,".

**4. minor. Prop. 10.2, l. 1257.** "is on the sheet 1 and over B since then" does not follow from the convergence of the orbits (short excursions of small flux are possible). It is not needed: the next step proves it. *Fix:* write "has entered $B$ on the sheet $1$ through $c$ between $C_1$ and $K+1$ units of time ago, and satisfies" and delete the clause.

**5. minor. Prop. 10.2, l. 1263.** Definition 2.5 wants that the half-orbits *in A_j* meet the piece; the crossings found here lie on the curves of L, and A_j contains only a later part of some orbits (the cut at the distance lambda). *Fix:* after "except for a flux $C\mathfrak d$ meet $\mathcal K_x$." insert
```latex
(The crossing points are in $A_j$ if $S$ is large: by the estimate $|s-s'|<C_1$ above, the crossing with the half-orbit of $y$ takes place at least $S-C_1-C(x)-C(y)$ units of time after the beginning of this half-orbit in $A_j$, with finite numbers $C(x)$, $C(y)$ that depend only on the last entrances into $B$ and not on $S$.)
```

**6. cosmetic. Lemma 6.4 (c), l. 832.** |nu|(Omega n union_{j>N} B_j) is 0 by the definition of Omega. *Fix:* "the length of ... and $|\nu|\bigl(\bigcup_{j>N}B_j\bigr)$ tend to $0$". The bound ||nu|| + 2 sum|m_j| needs r_* <= 1; add "(we may assume $r_*\le1$)".

**7. cosmetic. 11.3, l. 1336 ff.** "the limit is always the same, by Section 11.2": Section 11.2 speaks of items, and an item is planar; planarity is proved only later, with the help of 11.3. What is used is Prop. 11.1, which needs only (S) and (E1) to (E3). *Fix:* write "by Proposition~\ref{prop:sameflows}" for "by Section~\ref{ss:uniqueitem}".

**8. cosmetic. 11.1 Step 4, l. 1322.** "the set of the pairs $(x,a)\in B\times(0,a_1)$" must be "$(x,a)\in(B\cap M_i)\times(0,a_1)$" (outside of M_i nothing is known; at least 99 percent of B is in M_i, so the conclusion is right).

**9. minor (statement false as printed). Remark 12.3, l. 1480 ff., and introduction, l. 149.** The hypothesis $\nu(\C)=0$ is missing. For $\nu(\C)\ne0$ the polynomial P has degree 2, M has two half-infinite cylinders over infinity, and it is not a compact translation surface; the paper gives the example itself: Example 13.3 with m = 3. *Fix:* in the remark replace "Let $(\cC\nu)^2$ be rational and let $\supp\nu$ be" by
```latex
Let $\nu$ be as in Proposition~\ref{prop:rational}, and let $\supp\nu$ be
```
and in l. 149 replace "The solutions with a rational square on three disjoint arcs belong to" by
```latex
Those of them that live on three disjoint arcs belong to
```

**10. minor. Remark 12.6, l. 1528.** "a second description of the same measures, by a flat surface with one end" is right only for measures without atoms; the sentence before includes atoms. *Fix:* replace "by a flat surface with one end" by "by a flat surface whose ends are $\infty$ and the atoms of $\nu$".

**11. cosmetic. Prop. 3.1, Step 2, l. 394.** "the vector product with the point is the complex structure of the unit sphere" depends on the identification of the sphere with the extended plane (for the usual stereographic projection from the north pole it is minus the vector product). *Fix:* add "for a suitable orientation of the identification". The proof is the same for both signs.

**12. minor. Section 1.5, l. 152: the proof is not described correctly.** (a) "Z_phi^{-2} ... has an approximate limit at Z(b)" is not proved in Section 4; by (4.6) only c_rho^{-2} F^2 has one, with a factor c_rho that varies slowly. (b) "By a criterion from [At] ..., C(nu) = 0 at almost every jump": Section 4.5 does not use [At]; it uses a blow-up (Steps 1 to 4) and Theorem 2.11 (a), (b), that is, [S] and [Z]. ([At] is used only in Lemma 4.2.) *Fix:* replace "So $Z_\phi^{-2}$, which is ..., has an approximate limit at $Z(b)$, while the function itself has none." by
```latex
So $Z_\phi^{-2}$, which is the square of the function in \eqref{eq:dictionary}, is close to a constant near $Z(b)$ on every small scale, after a normalization that varies slowly with the scale, while the function itself takes two opposite values.
```
and the last sentence by
```latex
A blow-up then shows that $C_r\nu$ is small in comparison with $|\nu|(B(\cdot,r))/r$ at almost every jump, and with the structure theorem of \cite{S} and the theorem of \cite{Z} we get $C(\nu)=0$ there.
```

**13. minor. Section 1.1, l. 71: the quotation.** In [JN] "measure" means non-negative measure (their Section 2), and "them" are the finite non-negative measures. Here the sentence stands after the definition of complex solutions. The words are quoted correctly, and the place (end of Section 1.2) is right. *Fix:* "write Jaye and Nazarov about the non-negative solutions \cite[Section~1.2]{JN}".

**14. cosmetic. Bibliography.** [Glue] and [Ran] are not cited in the text. Delete them, or cite [Ran] in Lemma 6.1 (sweeping, polar sets).

**15. cosmetic. Section 12.3, l. 1397.** "because $\Gamma$ is connected" needs that Gamma has more than one point (for one point the lower bound for the length is false, but then nothing is to be proved in this step). *Fix:* add "(if $\Gamma$ is one point, then $\cH(S_f)=0$ is clear)".

**16. minor. Section 12.3, l. 1403 and l. 1409 (i).** The bound for the flux of the orbits through the circles c_{j,i} in P_rho by |nu^dOmega|(P_rho) is known for the flows of Section 9. Here (M, iota, eps, Z_1) is any item, also for an exceptional direction, and the circles are chosen freely. *Fix:* in l. 1403, after "$\cH(\Gamma\cap c_{j,i})=0$", insert
```latex
, and such that the flux of $\phi$ and of $\psi$ through every Borel set $G\subset c_{j,i}$ is at most $2\int_G|F||dz|$; by Banach's formula for the functions $|Z_1(\phi_sx)-x_j|$ and $|Z_1(\psi_tx)-x_j|$ this is true for almost all radii
```

**17. cosmetic. Abstract, l. 58.** For one end the map has to send the end to infinity; otherwise the measure has an atom (Theorem 1.1 says it correctly). *Fix:* "and if it is mapped into the sphere, with the end at $\infty$, by a map that is conformal and injective in a weak sense".

## Points that decide the validity, checked with own derivations

1. *Ends (Section 10).* With F = m/z: psi_{t'} = phi_{a'} means it'-a' = 2 pi i k m, so t' = 2 pi |Re m| and a' = -2 pi Im m for Re m < 0, a' = 2 pi Im m for Re m > 0; this agrees with Prop. 10.2 and with the residues in Def. 2.5. The three flux estimates (orbits that leave B, orbits that meet a charge, the part c' of the circle) are all <= C d with a constant that depends on m_j only. The new argument "no double points" is correct: a period p of psi in (0,t') would give a crossing at the time t'-p <= C d, which the first return in S_n excludes.
2. *(N) by the chain rule.* It needs that W is given by a potential at every point; Lemma 6.2 says this. The bound at the circles does not depend on i. So (N) holds with C_j = C|m_j|.
3. *Uniqueness (11.1 Step 4).* The order of the choices is right: k may depend on j, and v_0 is chosen after j and k; the exceptional sets are small in comparison with |G|.
4. *Covering (Prop. 8.3).* dp_1 ^ dp_2 = |F|^2 sin(theta_1-theta_2) dx ^ dy on Y_1 n Y_2 and 0 elsewhere; for real measures dU takes the place of dp_2 (Prop. 12.5), so theta = 0 is allowed there for phi.
5. *No equation is hidden.* For measures without atoms the conditions (S), (P), (N), (E1) to (E3) do not contain nu; the converse direction (Section 4) uses none of the results on the approximation. So Theorem 1.1 is not circular.

## Quoted results

Opened and compared: S (Theorems 2, 4), Z (Theorem 1), At (Theorem 1.1, Corollary 1.5), Co (Lemma 10.4), Paper II (Theorems 1.1 to 1.3, Example 6.4; it quotes the definitions and Propositions 3.1, 3.2 of this paper correctly), Jaye-Nazarov and Melnikov-Poltoratski-Volberg (both quotations are verbatim, places right; see issue 13), Thurston Prop. 3.1 (stated for cone points of positive curvature only; the paper cites its proof, and Masur-Smillie for the general case). Not opened: AFP, AK, CMM, Fal, Fe, Fu, GT1, GT2, He, Hel, MM, MS, ON, Str, To, TV; the statements used from them are standard, but the place in MS (Section 4) should be looked up before publication. The proofs of the companion papers were not checked here.

## Formal points

First page and pdfauthor "Curated by Paata Ivanisvili": ok. Acknowledgments sentence: ok, and no other mention of such names. No e-mail addresses. No undefined references, no text outside of the margins, three figures are correct. A new version of the sheet N054 was not given to me; the present sheet still says that complex measures without atoms are known only by a test.

## Numerical tests

Three intervals with a quadratic P: rational square, principal value 0 up to 3e-9, total mass 1 (issue 9). Example 13.6: a_1 = 0.571428..., a_2 = 2.5. The law (13.2) for random point masses with mass at infinity: error 4e-15. The formula for a_1(Z_1) in 13.5: agreement in 14 digits. Regular star, m = 4: |nu| of a ray is 0.41731 = 2.62206/2 pi, in agreement with nu(gamma) = -(e+e')/2 pi i for a square with the side 2.62206.

## Optional improvements

1. 9.3 (ii): for the strip of width 3r use the indices of X_{n,m-2} in the place of X_{n,m}. 2. 9.5: the chosen points on the orbits can be taken typical, because almost every translate of a cross-section is. 3. 7.5: say that T(v) is in K(k) for the v that are good for infinitely many n; so T has values in V^-. 4. The letters k and m have several meanings (level and index in (N); mass and index in 9.3, 11.3). 5. 12.1: say that the number of the jumps of eps' on a loop is estimated by (4.1) with f = n_phi(eps')+n_psi(eps').

## Log
- 15:13 PT: skeleton; frozen copy made (there was none).
- 15:21 PT: Sections 2, 6, 9, 10 checked and saved (the frozen copy was made by another reader at the same minute; same md5).
- 15:25 PT: Sections 7, 8, 11 checked and saved.
- 15:32 PT: Sections 3, 4, 12, 13 checked and saved.
- 15:38 PT: Section 5, introduction, quoted sources and compiled PDF checked and saved.
- 15:41 PT: second pass over Sections 9, 10, 12.3; closing part written.
- 15:42 PT: citation of part (A) of the sheet checked; report closed.
