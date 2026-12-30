Curated by Paata Ivanisvili

# N027, hostile audit of constructor_E.md, Sections 1 to 5 (nondegeneracy, conversion lemma, finite certificate, bounds for C(3/2), C(2), C(3))

Started: Wed Dec 30 01:00:25 AM PST 2026.

## Verdict (finished 2026-12-30 02:05 Pacific)

| claim | verdict |
|---|---|
| Theorem 1 (nondegeneracy, (1.1)) | **VALID** |
| Theorem 2 with (K0)-(K6), and Section 3 (finiteness of (K6)) | **VALID WITH FIXES**: the numbers of the certificate must be defined in the text (issue 1); cosmetic: issues 4, 5 |
| Lemma 3 and (4.2) | **VALID WITH FIXES**: C(Q)<infinity is used silently; a proof without it is given (issue 2) |
| C(3/2)<=3.251067, C(2)<=4.612177, C(3)<=7.711651 | **VALID**: confirmed by my own checker (another method, ball arithmetic, 0 failures) and by the constructor's program in rational arithmetic |
| C(2)>=4.571677 (constructor F) | **VALID** by reading; the sentence about the exact check must be made precise (issue 3) |

No fatal issue. No number changes. All fixes concern the text and are written out below.

## Plan
1 text and claims; 2 every condition derived again; 3 own exact checker, from the text alone; 4 runs for Q = 2 (fine), Q = 3/2; 5 lower bound of F (reading only); 6 verdicts.

## Log
- 01:01 PT: md5 of constructor_E.md 54617a4c045d660a0a830b0d9a871d81 confirmed, copied to n027_E2_audit_version.md. Text read completely.

### Derivation by hand, Sections 1 to 4 (saved 01:05 PT)
- Theorem 1: (F1)-(F4) from Lemma "First properties"; Step 1: a_1 = 2c-b, ratio |x|/(b-c), K = c_3/b; Step 2: the node before e has both coordinates > c_2, so max > c_2 at e; Step 3: shift by c_2, factor C/H, start (C,C), values w_e - K m_e|x_e|; Step 4: -Σ_J is absorbed because h_2/c_2 <= 1 <= Q; choice H = √C h_1 gives 2(1+√C)^2/(C-c): correct. (|ε_J| <= 1 is needed for concavity on y = const; for d = 1 the ±1 class has the same function.)
- Theorem 2, Step 1: slopes in the diagonal cell (1-t)(C-D_j)+t(D_{j+1}-O_j) and (1-t)(O_j-D_j)+t(D_{j+1}-C); contact of slopes at x_j, x_{j+1}, a = b; e(a) = f(bB/a)-(a-b-B)/2-bB/(2a), e'' = 2bB(μ-1/2)/a^3, e'(B+) = -(b/B)f'(b-)-(B-b)/(2B); (K3) at both ends of each strip, i = 0 gives 0, last strip gives C <= 2D_n - O_{n-1}: correct. On the line b = B one needs D_n >= O_{n-1}; it follows from O <= C <= 2D_n - O.
- Step 2: weights sum to 1; F(z,s)+q(Q-s) <= Φ(z;q): correct. Step 3: concave f with f(s) <= (s/Q)f(Q) has f(s)/s nondecreasing: correct in all four cases. Step 4: affine in w, both ends: correct; (K6) is needed only for z in (0,B]^2. Step 5: (1-t)^2d_j+t^2d_{j+1}-2t(1-t)min >= min(1-2t)^2: correct.
- Section 3.1 (i)-(iv): correct; the extension of Φ by g for q <= 0 is convex because Φ is nondecreasing; ĝ is concave also at a = B in the last strip. 3.2: error in a (len^2/8)·2|μ|x_qB/a_0^3, error in b <= length/4 · drop: correct. 3.3 Lemma 1, its consequence (√R_0+√R_1 >= √E) and the formula for E_T: correct. 3.4 Contact: correct.
- Lemma 3: correct; it uses C(Q) < ∞, which is known (Lerner-Ombrosi-Pérez; Osękowski), and should be said. Finite form of the hypothesis: θ <= 1-2Q/c_1 for a <= 0, diagonal cell (β-α)O_k: correct.
- GAP IN THE TEXT (not in the mathematics): the numbers W_k(i,j), C_k(j) are not defined in the text; it refers to "the head of the program" for the rule and for the file format.

### Own checker: design (saved 01:07 PT)
- What I saw of the constructor's program before writing mine: lines 1-70 of verify.cpp, each cut after 240 characters. That is the head, the reading of the file, and parts of the checks of (K1)-(K5) and of the outer error; NOT the check of (K6), `split()`. From it I use only the file format and the rule that defines the numbers (raw doubles; contact if r_k < 1e-13; convex hull in p; shift ηξ-ε).
- Discrepancy: Section 3.5 says η = 2^-20; the commands in Section 5 use sh = 24, that is η = 2^-24, for Q = 3/2 and Q = 2 (sh = 20 only for Q = 3).
- My method for (K6). In place of Lemma 1: Φ(z;q) is convex and piecewise affine in q, so Φ = max_k ℓ_k, and R = min_k R_k with R_k = g(z) - g(z+)/2 - ℓ_k(z-;g(z+)/Q)/2. On every t-interval on which z stays in one cell, R_k is a polynomial of degree <= 4 in t; it is >= 0 if its Bernstein coefficients are, otherwise the interval is halved. Contact (3.4) is used only for whole cells or edges and at t = 0, 1. Outer region: tangent majorants W_k(a,b) <= A_m+μ_m bB/a-(a-b)/2 in place of the interpolation error of 3.2.
- Arithmetic, first plan: 113-bit floating point with the a priori estimate 64·2000·2^-113 < 2e-29 for the error and the margin 1e-25. This estimate was too optimistic, because it ignores divisions by small numbers. It is replaced by ball arithmetic, see "Arithmetic" below.

## Results of my own checker (saved 2026-12-30 01:14 Pacific)

Program: n027_E2_audit_code/chk.cpp with chk2.h, option -DBALL; every strict inequality is required with the margin 1e-22; signs of polynomials by Bernstein coefficients and bisection. The numbers in the table are those of the final version.

| data | d0, sh | (K1)-(K4) failures | smallest slack K1 / K3 / K4 | (K6) inside: pairs / by contact / polynomials / smallest end value | (K6) outside: boxes / polynomials / smallest end value | failures | bound obtained | text |
|---|---|---|---|---|---|---|---|---|
| Q=2 coarse | 2^-12, 24 | 0 | 2.80e-11 / 8.39e-9 / 7.38e-7 | 264544 / 113184 / 299736 / 4.256e-9 | 45549 / 223381 / 5.854e-5 | 0 | 4.679338006 | 4.679339 |
| Q=2 fine | 2^-14, 24 | 0 | 1.29e-11 / 8.08e-9 / 7.39e-7 | 1762854 / 780008 / 1494283 / 3.335e-9 | 161523 / 600336 / 1.610e-5 | 0 | 4.612176480 | 4.612177 |
| Q=3/2 | 2^-14, 24 | 0 | 2.44e-11 / 9.36e-7 / 6.44e-7 | 847700 / 303066 / 922254 / 2.054e-9 | 75945 / 299172 / 1.490e-4 | 0 | 3.251066003 | 3.251067 |
| Q=3 | 2^-13, 20 | 0 | 1.95e-10 / 8.55e-8 / 1.39e-5 | 935367 / 449722 / 849842 / 9.766e-8 | 136161 / 597715 / 7.963e-5 | 0 | 7.711650870 | 7.711651 |

Honest record of the way there. The first version of my checker reported 1083 failures on the coarse data. All of them came from my own code: 375 messages "C >= O" with slack exactly -1e-16 (my own safety shift in the hull, at places where C = O holds by definition), and 708 boxes in the outer strip next to b=0, where the splitting defect is identically 0 at b=0 (there g and all Phi_k are equal to Q-eps-(a-b)/2) and I had not told the sign test about this exact zero. After these two repairs there are no failures. No data were changed.

**Arithmetic (added 2026-12-30 02:04 Pacific).** Every number is a ball: a 113-bit midpoint and a radius that is propagated through all operations. The program prints the largest radius that enters any comparison: 8.8e-27 (Q=2 coarse), 5.7e-26 (Q=2 fine), 1.1e-27 (Q=3/2), 1.5e-25 (Q=3). All are far below the margin 1e-22, so every accepted inequality is true for the exact numbers. My first version had plain 113-bit numbers and the margin 1e-25; for Q=3 the balls show that this margin was too small to be a proof (radius 1.5e-25), so I raised it. The results did not change: 0 failures, the same bounds, the same smallest slacks. At the same time I made the choice of cells in the outer contact test conservative (tolerance 1e-27; the abscissas used there have radii below 1e-32).

### Two consistency tests of the checker itself (saved 2026-12-30 01:34 Pacific)

1. *Contact end points.* The checker accepts an end point t=0 or t=1 on the strength of argument (3.4). It now also evaluates R there: in all four data sets no accepted end point has a value below -1e-22. So (3.4) and the computed numbers agree.
2. *Pointwise random test* (program n027_E2_audit_code/sample.cpp): g, Phi and F are evaluated from the definitions (a)-(d) at random points, without cells of pairs, contact or polynomials; z- and z+ may lie outside the box, points cluster at nodes, at the diagonal and at small distances. Tested: (K6), the main inequality of Step 4 with random weights and minima, the monotonicity of F(z,s)/s (Step 3), the obstacle.

| data | triples for (K6) (with a- > B) | smallest R | main inequality: tests / smallest | F/s: smallest increment | obstacle: smallest | violations |
|---|---|---|---|---|---|---|
| Q=2 fine | 14423624 (2116360) | -3.3e-19 | 2151904 / -4.3e-19 | 2.2e-12 | 2.7e-7 | 0 |
| Q=3/2 | 13082455 (1883661) | -3.3e-19 | 2125362 / -2.2e-19 | 2.2e-12 | 2.2e-7 | 0 |
| Q=3 | 14042156 (2083355) | -5.4e-19 | 2168467 / -8.7e-19 | 2.1e-11 | 4.8e-6 | 0 |

(The tiny negative numbers are rounding at points of exact contact, where the true value is 0; this program uses 64-bit mantissas.)

### Does my checker reject wrong data? (saved 2026-12-30 01:38 Pacific; coarse data for Q=2, d0=2^-12)

| change | failures by condition |
|---|---|
| none | 0 |
| W_k(40,60)+1e-6 for all k | K1: 137 |
| W_k(40,60)-1e-6 for all k | K6 inside: 4, K1: 72 |
| W_k(50,50)+1e-6 / -1e-6 (diagonal) | K1: 56 / K1: 38, K2: 76, K4: 5 |
| W_k(30,70)-2e-5 for k>=5 only | order of the levels: 2, K1: 123 |
| W_k(60,n)-3e-5 (line b=B) | K1: 85, K3: 17 |
| Phi_k-g multiplied by 1.0002 / 1.002 / 0.98 | K6 inside: 575, K1: 82875 / K6 inside: 1459, K1: 83506 / K4: 9942 |
| W_k(n,j)+3e-4 for j>=20 (line a=B) | K6 inside: 184, K6 outside: 2, K4: 39, K1: 7257, sign of g at a=B: 1 |
| header Q replaced by Q(1+1e-5) | K6 inside: 9354, K1: 1989, K2: 168 |
| rule error: |x|-term outside the box multiplied by 1-1e-4 / 1-1e-3 / 1-1e-2 | K6 outside: 125 / 1070 / 4865 |
| rule error: C_k(j) larger by 3e-6 than the bounds in (K2) | K2: 6132 |
| shift eta*xi removed (sh=70) | K1: 292340, K2: 3190 |
| d0=2^-22 instead of 2^-12 | K4: 11020 |

So every condition that does not hold by definition reacts, (K6) inside and outside separately, and already to relative changes of size 1e-4 to 1e-6.

### Comparison with the constructor's program (saved 2026-12-30 01:41 Pacific; read only after my own checker was finished)

verify.cpp, md5 1ad925858d3e35853557c474e279a7dc, function split(), compared line by line with Section 3: list of vertices with the diagonal point (a=x_j at t=0, a=x_{j+1} at t=1), E for two positive ends, zero T and E_T, contact rule for boxes and for pairs, outer error (0, err/2, T err/2 in the strip j=0): all as in the text. Case "g(z+)<=0 at both ends but the diagonal bump may be positive": the program reports a failure there, so it is on the safe side.
*One shortcut is not in the text:* a strip is skipped if g<0 at all nodes of its two lines; on the diagonal g could be larger than at the nodes by at most (cc_0)^+/4. I computed this for the four data sets: skipped strips 50 / 87 / 95 / 60 (Q=2 coarse, Q=2 fine, 3/2, 3), and in none of them max(D_0,D_1)+(cc_0)^+/4 >= 0. So nothing is lost. My own checker has no such shortcut.
I ran the program in 80-bit arithmetic (Q=2 fine, 3/2, 3) and in exact rational arithmetic (all four files; 19 to 70 seconds each): 0 failures; C(2)<=4.612177, C(3/2)<=3.251067, C(3)<=7.711651. Smallest slack in (K6): 3.34e-9, 2.05e-9, 9.77e-8, the same numbers as in my checker, which uses another method (exact polynomials in t instead of Lemma 1, tangent majorants instead of the error term 3.2 outside the box).

## Task 3: the lower bound C(2) >= 4.571677 quoted from constructor F (saved 2026-12-30 01:45 Pacific)

Read: constructor_F.md (md5 f1662a559766170d818ee1737033aa76), Lemma 2, Theorem F2; code_F/check_F2.py, cert.py, lowcert.cpp.

1. *Theorem F2 is correct.* I followed the induction over i: F(t_i,c_i)=phi_i^2-(c_i-t_i)sigma_i because phi_i=q_i(c_i-t_i); g(t_i,.) is concave and lies above the affine function phi_i^2-(b-t_i)sigma_i at b=beta_i and b=c_i, hence between them; then concavity in a between (t_i,b) and (b,b), where g>=0. At the end g(a,c)>=0 for t_{n-1}<=a<c, which contradicts g(a,c)<=-(1-C/c)(c-a)/2 if C<c. Lemma 2 is correct too.
2. *check_F2.py is a correct test of the hypotheses.* With phi=sqrt(Q)p, sigma=Qs all quantities are rational; it tests t_i increasing, q_i not decreasing, p,s>0, q_n=s/p>=q_{n-1}, 0<=beta_i<=t_i+p_i/q_{i+1}=c_{i+1} and G_i>=Q(p_i^2-(beta_i-t_i)s_i), and returns c=t+p^2/s. (Equal neighbouring slopes are allowed; this is harmless.) I ran it: 4.571677 (104 anchors), 3.218190 (136), 7.503413 (91).
3. *But the numbers G_i<=g(t_i,beta_i) are an input of this test.* They come from lowcert.cpp, a program in double precision with downward rounding by 2e-13 per operation. I read it line by line. The five operations are admissible for X_q=max_s[U(.,s)+q(Q-s)]: (1) midpoint concavity with equal minima; (2) Q-s<=Q-1; (3) s=1 and U>=0 on the diagonal; (4) concavity of U on the segment from ((0,b),Q) to ((b,b),1); (5) if X_q'(z+)>=q'Q, then U(z+,s)>=q's for some s, so g(z+)>=q'Q because U(z,s)/s does not decrease; with the optimal s for z-, weight 2Q-s and minimum (2Q-s)/Q>=1 at z+, the main inequality gives g(z)>=q'Q/2+X_q'(z-)/2, and X_q>=g.
4. *Rounding.* The head of the program says "slopes <= 1" without proof. Needed is less. At the crossing point b2 (which lies below C) concavity gives |slope|<=(Q+B/2)/(B-C)=1.4 for Q=2, B=9.4, so the error e of the level is below 1e-14 and the loss e(Q-1/2) below DEL/4. At z- the slope is at most 70 (compare the last cell: X_q<=max(g,g/Q+q(Q-1)), g<=-(1-C/b)(b-a)/2, and the lower bound (4) at b=B; cell length 0.038), the rounding error of 2b-b2 is below 9e-16, so this costs less than 7e-14. Together with 8.6e-14 for the formula the total stays below DEL=2e-13.
5. *Cross-check with the upper certificates.* At all anchors the upper function g+delta*Q of constructor E is larger than G_i: difference between 2.3e-4 and 1.5e-3 (Q=2, 104 anchors), 1.6e-4 and 8.9e-4 (Q=3/2, 136), 8.8e-4 and 1.4e-2 (Q=3, 91). So the two computations do not contradict each other at any point.
6. *Repetition.* lowcert.cpp, run again with the parameters of code_F (Q=2, B=9.4, K=1000, 401 lattice points, 62 s): all 104 numbers G_i are reproduced exactly. All slopes of the final lattice function lie in [-0.5000, 0.2872].

**Result:** C(2) >= 4.571677 is confirmed by reading; the wording in constructor_E.md must be made precise (issue 3).

## Issues (saved 2026-12-30 01:49 Pacific)

**1. To be fixed (Section 3.5 or 5): the numbers of the certificate are not defined in the text.** So the certificate cannot be checked from the text alone. Insert at the end of 3.5:

> *Definition of the numbers.* A data file contains N, L, n (32-bit integers), Q, x_0,...,x_N, p_0 = 0 < ... < p_{L-1} = 1 and L matrices of size (N+1)x(N+1), row by row, all in double precision; the doubles are read as exact rational numbers. (So here the levels are k = 0,...,L-1.) Let delta_0 and sh be the second and the third argument of the program, eta = 2^-sh, eps = 2^(3-sh), delta = delta_0+eps. For 1 <= i <= j <= n let R_k be the entry (i,j) of the k-th matrix, r_k = R_k+p_k Q-R_0, and kappa(i,j) the largest k with r_k < 10^-13. Put d_k = 0 for k <= kappa; for k > kappa let d_k be the value at p_k of the largest convex function on [p_kappa,1] that is <= 0 at p_kappa and <= r_l at p_l for all l > kappa. Then Phi_k(i,j) = R_0+d_k+eta xi_ij-eps, where xi_ij is log(1+x_i)+log(1+x_j), rounded to a 64-bit mantissa; Phi_k(0,j) = Q-x_j/2-eps, kappa(0,j) = L-1; W_k = Phi_k-p_k Q.
> For 0 <= j < n let D = Phi_k(j,j), O = Phi_k(j,j+1), D' = Phi_k(j+1,j+1), let b_1, b_2 be the two upper bounds in (K2), written with Phi_k in place of W_k, and y_k = O+max{O, min(b_1,b_2,D+D'-O)}. Let kappa_j be the smallest of the numbers kappa at (j-1,j), (j,j), (j,j+1), (j+1,j+1), (j+1,j+2), as far as these nodes exist. Replace y_k by y_0 for k <= kappa_j, then y_k by min_{l>=k} y_l, then y by its lower convex hull as a function of p_k. The result is Y_k(j) = C_k(j)+O_k(j)+2p_k Q; this defines C_k(j).
> So (K0) and (K5) hold by definition: d_k = 0 for k <= kappa, and d_k > 0 is convex after that. Also O_k(j) <= C_k(j): the function 2Phi_k(j,j+1) is convex and nondecreasing in p_k and <= y_k, hence <= Y_k(j). The upper bounds in (K2) follow from Y_k(j) <= y_k, because O <= b_1 and O <= b_2 by (K1) (for j = n-1 the program tests D' > O).

**2. To be fixed (Lemma 3, last step): the proof uses C(Q) < infinity without saying so.** It is known, but it is not needed. Replace part (3) of the proof by:

> (3) V is the least supersolution, so V <= V' <= L in D. Put u(c) = U(c,c,Q). At z = (c,c), c > c_1, w = Q, m = 1 this says u(c) <= A u(nu(c-c_1)). Here nu = theta/A > 1. If c >= c_1/(1-A/theta), then nu(c-c_1) >= c, and u(c) <= A u(c), because u does not increase. Since 0 <= u <= Q and A < theta <= 1, u(c) = 0. So C(Q) <= c_1/(1-A/theta) = c_1/(1-eta/(Q theta)). QED

**3. To be fixed (Section 5, first line): the exact check of the lower bounds covers less than the text says.** Replace "Lower bounds: constructor F (Theorem F2 with exact rational check)." by:

> Lower bounds: constructor F, Theorem F2. Its hypotheses are checked in exact rational arithmetic (check_F2.py) from numbers G_i <= g(t_i,beta_i). These numbers are computed by lowcert.cpp in double precision; every operation is admissible and is rounded down by 2*10^-13, which is more than its error.

(Check for issue 1: my loader takes the end of the first run of levels with r_k < 10^-13, the program the largest such level. The two agree at every node of all four files, and no r_k lies within a factor 2 of the threshold. My xi is computed with 113 bits instead of 64. So my W_k differ from those of the program by less than 1e-24. This does not matter: my numbers are a certificate in their own right, and every condition was tested for them.)

**4. Cosmetic (3.5).** Replace "eta = 2^-20" by "eta = 2^-sh, with sh = 24 for Q = 3/2 and Q = 2 and sh = 20 for Q = 3".

**5. Cosmetic (program, function split()).** A strip is skipped if g < 0 at all nodes of its two lines. Add to 3.5: "A strip is skipped if g < 0 at its nodes and max(D_0(j),D_0(j+1))+(cc_0)^+/4 < 0." The second condition holds in all skipped strips of the four files, but the program does not test it; it should (one more comparison in the line that computes `any`).

**6. Cosmetic (Section 5, last paragraph, item (4)).** It can now read: "(4) A second reader compared Section 3 with split() and checked the four certificates with an independent program, which uses exact polynomials in t in place of Lemma 1 and tangents in place of 3.2."

## Table: step - what I checked - result (saved 2026-12-30 01:50 Pacific)

| step | what I checked | result |
|---|---|---|
| Theorem 1 | (F1)-(F4); (1.2) with a_1=2c-b; stopping rule, (1.3), (1.4); absorption of the leaves by h_2/c_2<=1<=Q; choice of h_1,h_2,H | correct |
| (K0)-(K2), Step 1 | slopes in the diagonal cell; jump C-O at a=b; both ends of the cell | correct |
| (K3), region a>B | e''=2bB(mu-1/2)/a^3; e'(B+); both ends of each strip; last strip with C<=2D_n-O_{n-1} | correct |
| (K5), Step 2; Step 3 | weights in the triangle; F(z,s)+q(Q-s)<=Phi(z;q); F(z,s)/s in the four cases | correct; random test 0 violations |
| (K6), Step 4 | affine in w, both ends | correct; random test 0 violations |
| (K4), Step 5 | obstacle on the diagonal; scaling for max(a,b)>B; induction | correct |
| 3.1 | reduction to a+>=0, a->=0, vertices, outer cells | correct; confirmed by the random test, which does not use it |
| 3.2-3.4 | error of the extension; Lemma 1; sqrt(R_0)+sqrt(R_1)>=sqrt(E); E_T; contact | correct; same smallest slack by my other method |
| Lemma 3, (4.2) | scaled copy L of V, supersolution V', finite form | correct; issue 2 |
| certificate Q=2 fine | own checker; constructor's program in 80-bit and in rational arithmetic | 0 failures, C(2)<=4.612177 |
| certificate Q=3/2 | the same | 0 failures, C(3/2)<=3.251067 |
| certificate Q=3 | the same | 0 failures, C(3)<=7.711651 |
| data and rule errors | 17 changes | all rejected; every condition that does not hold by definition reacts |
| lower bound of F | proof of Theorem F2, check_F2.py, lowcert.cpp; repetition for Q=2 | correct; issue 3 |

## The three decisive points, in my own words

**A. Why one table for s = Q is enough.** Let F=min_k(W_k+p_k s), and let z be split into z_1, z_2 with weights w_1>Q>=w_2, w=(w_1+w_2)/2. Since F(z,s)/s does not decrease, the first half gives at most w_1 q with q=g(z_1)/Q. For fixed k and w_2 the difference W_k(z)+p_k w-(w-w_2/2)q-F(z_2,w_2)/2 is affine in w. At the lower end w_1=Q it is >=0 by concavity. At w=Q it is >= g(z)-g(z_1)/2-[F(z_2,w_2)+q(Q-w_2)]/2 >= g(z)-g(z_1)/2-Phi(z_2;q)/2, and this is >=0 by (K6). (If q<=0, use F(z_2,.)<=g(z_2) and the concavity of g.) So (K6) at w=Q implies the main inequality for all w, all minima and all levels.

**B. Why (K6) is finite, and how I tested it differently.** For fixed b the defect R is concave in each of a+ and a- between consecutive points of {x_i} and a=b, so these points are enough. On b=x_j+t h_j we have Phi(z;q)=max_k l_k (convexity in q), so R=min_k R_k, and as long as z stays in one cell R_k is a polynomial in t of degree <=4. Its Bernstein coefficients decide the sign. As z+ tends to z the defect tends to 0; there only the exact equality Phi_k=g can help: if Phi_k(z)=g(z) and p_k Q>=g(z+), then g(z)>=(Phi_k(z+)+Phi_k(z-))/2>=(g(z+)+Phi(z-;g(z+)/Q))/2.

**C. Why an error delta near the free boundary is harmless.** For max(a,b)>=c_1 the certificate gives V<=Aw-theta m|x|, A=p_k+delta. The function L(z,w,m)=A V(nu(z-P),w,m), nu=theta/A, P=(c_1,c_1), satisfies the main inequality and equals Aw-theta m|x| as soon as one coordinate is <=c_1. So V may be replaced by min(V,L) in the quadrant a,b>c_1, hence V<=L there. On the diagonal this reads u(c)<=A u(nu(c-c_1)); for c>=c_1/(1-A/theta) the right side is <=A u(c), so u(c)=0.

## Two closing paragraphs (saved 2026-12-30 01:51 Pacific)

**1. Does it answer the question of the sheet?** No, and the text does not claim it. The sheet asks for the exact function B_Q and for C(Q). The text gives rigorous two-sided bounds for three values of Q, with relative gaps 1.02% (Q=3/2), 0.89% (Q=2), 2.78% (Q=3), and a finite method that can be tried for any Q (the text does not claim that it always succeeds). They hold for multipliers +-1 directly, and for |eps_J|<=1 by sheet N026 (verified in this project; I did not check it again here). Open: a formula or an equation for C(Q) without the Bellman function; smaller gaps (the loss is governed by delta/theta near the free boundary and by the first-order error of the grid); dimension d>=2. The logs folder also contains a run with a finer table, C(2)<=4.599202; its data are not in the folder, and it is not part of this audit.

**2. Novelty and credit.** Known: C(Q) has the order Q log Q (upper bound: Lerner, Ombrosi and Perez; lower bounds: Nazarov, Reznikov, Vasyunin and Volberg with (log Q)^(1/3), later the full logarithm: Ivanisvili and Volberg, Osekowski); without weights the exact function and the constant 2 are known (Burkholder; Nazarov, Reznikov, Vasyunin and Volberg; Osekowski). Two searches on 30 December 2026 found no numerical value or two-sided bound for C(Q) at a fixed Q>1. Supersolutions on a grid are a standard idea; what seems new is the combination of the levels p_k (one table for s=Q), the exact contact rule, and the scaled copy of V as a barrier at the free boundary (credited in the text to constructor A). The lower bounds belong to constructor F.
