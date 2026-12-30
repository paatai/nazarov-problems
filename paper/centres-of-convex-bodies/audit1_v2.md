Curated by Paata Ivanisvili

# Paper audit 1: "Sharp bounds for the distances between five centres of a convex body", version 2, new parts (N121)

Audited file: `paper/centres-of-convex-bodies/main.tex`, version 2, md5 4f5184e4a55226280d63d6ad270c8d49 (checked on my checkout; three pdflatex runs give 32 pages without warnings or bad boxes).
Scope: all text that differs from version 1 (md5 a17707275490ab1e39f966c4a76a98ae; I made the diff from the git history: title page, abstract, Table 1 with caption and the paragraph after it, Section 1.6, two places of Sections 1.7 and 1.8, Section 9, the item on the Steiner point in Section 10, two references). Nothing else was changed.
Auditor: first of two independent paper auditors. Not read: any audit, blind reconstruction, AUDIT.md, or the other auditor's report.
Finished: 29 December 2026, 17:16 PT.

## Verdict: ACCEPT WITH FIXES (credit and wording only)

Fatal 0, major 0, minor 1 (a credit in old text), cosmetic 6. Theorems 6 and 7, Lemmas 9.1 and 9.3, Remarks 9.2 and 9.4 and the new entries of Table 1 are correct as stated. I derived every step again. Both programs were run again, read line by line and tested with falsified inequalities. No statement, constant or formula has to be changed.

## Table: place - what was checked - result

| Place | What was checked | Result |
|---|---|---|
| Abstract, new sentences | Against Theorems 6, 7; normalisation of V_1 = mean width/gamma_d; "three of the proofs" | Correct; sharpness of the first statement not said (issue 2) |
| Table 1, four new entries, caption, paragraph on equality | Against Theorems 6, 7; consistency with the width column and with the list in Section 10 | Correct |
| 1.6 Theorem 6, text after it (1/12 of the perimeter; same constants as for g, b) | (d-1)/(2(d+1)gamma_d) = pi/12 for d = 2, 2D_2 = 1/3 | Correct |
| 1.6 Theorem 7, numbers | alpha_0 = 0.2937714, kappa = 0.1945121, q(0) = 0.1944923 (own computation) | Correct |
| 1.7 McMullen | Abstract of the article (Mathematika 31, 76-82): same statement | Correct; (b) of Theorem 5 with <= |
| 1.8 | Description of Section 9 | Correct |
| 9.1 Lemma 9.1 | Gaussian identities, phi even and convex, psi bounded, convex, nonincreasing, Chebyshev, strictness, use of d >= 2 | Correct |
| 9.2 | Minkowski-Radon in all directions, factor (d-1)/(d+1), sharpness for cones, d = 2 | Correct |
| Remark 9.2(a), (b) | (a) no circular use of Theorem 5(b); (b) factor (2d-2)/(2d), limit of b for cones | Correct |
| 9.3 bodies K_alpha, kappa | Support function, its integral, height of s, q; bounds 0.1945, 0.17, 0.2072 | Correct |
| 9.3 Step 1 | Derivative (9.3), sign of Q, integration by parts, sign of Q'(alpha_0), (9.4), reduction to pairs and triples | Correct |
| 9.3 Step 2 | Distributional equation for J, both formulas, a < pi/2, c > 0 without value of alpha_0 | Correct |
| 9.3 Step 3 | Arc A, first and second derivative, bisector leaving N, end points, second move | Correct (issue 5: one more word) |
| 9.3 equality, uniqueness of alpha_0 | All cases | Correct |
| 9.4 (9.5), case D >= 3 | Heights by normals; s_2 <= 1/2 + T/2; g_2 >= T/2 | Correct |
| 9.4 case D < 3 | N(f) >= 0 with equality case, area bound S(D), reduction to (9.7) | Correct |
| Lemma 9.3(b), (c) | (9.8)-(9.10), the set X and its extreme functions, convexity in xi, function G | Correct |
| Lemma 9.3(a), hand part | t <= 1/2; t >= 0.9; V >= 0.9; V <= 0.05 | Correct |
| 9.5 reduction to (9.11), (9.12) | Both cases of Lemma 9.3(c); m = 0; D = 1 | Correct, no range is missing |
| 9.5 hand parts | V >= 60; V >= 10; corner in all sub-cases; all numbers | Correct |
| 9.5 programs | Logic, ranges against the text, outputs, falsified versions | Correct (issue 4: assumption on library functions) |
| Remark 9.4 | Rate of the parameters, probability, Maurey's lemma, number of means e^{o(n)}, volume comparison | Correct |
| Section 10, Steiner point | List of open entries against Table 1; 1.1153 (d = 3), formula 1+z-z^2-z^3+z^4, value (405+51 sqrt 17)/512; Durocher, Theorem 4.22 (text of the thesis) | Correct |

## Issues, with the complete replacement text

**1. (minor, credit; old text of Section 1.7, first paragraph).** "they treat the width and the diameter, and the other two entries are immediate consequences". For d = 2 this is not complete: Nazarov, Ryabogin and Yaskin state also the bound by the perimeter, 1/12 of the length of the boundary, and that it cannot be improved (abstract of arXiv:2305.15646). This is the entry for the mean width in the plane, and the new Section 1.6 compares with it. Replace by
```latex
they treat the width and the diameter, and for $d=2$ also the perimeter, which gives the entry for the mean width; the other entries are immediate consequences (Section~\ref{ss:thin}; see also \cite{Iva})
```
and in Section 1.6 replace "is less than $\frac1{12}$ of the perimeter." by
```latex
is less than $\frac1{12}$ of the perimeter; for $g$ and $b$ this bound is in \cite{NRY}.
```

**2. (cosmetic) Abstract.** The sharpness of the first new result is not mentioned, although the next sentence begins with "In the plane we also find the sharp constants". Replace "for every $d\ge2$. In the plane" by
```latex
for every $d\ge2$, and that this constant is best possible. In the plane
```

**3. (cosmetic) Section 9.2.** Replace "Let $s\ne0$ and $e=s/|s|$." by
```latex
If $s=0$, there is nothing to prove. Let $s\ne0$ and $e=s/|s|$.
```

**4. (cosmetic) Section 9.5, description of the second program.** Its rigour depends on the accuracy of the library functions atan and asin (the program moves their values outward by two units in the last place). This is standard, and the first program does not need it, but it should be said. Replace "It uses intervals with outward rounding, and the variable" by
```latex
It uses intervals with outward rounding, where the values of the library functions $\arctan$ and $\arcsin$ are moved outward by two units in the last place (the first program needs no assumption of this kind), and the variable
```

**5. (cosmetic) Section 9.3, Step 3.** Replace "it is an arc." by "it is an arc, because the first arc is shorter than $\pi$.", and replace "So $J(P)$ is a strictly concave function of $\varphi_3$ on $\mathcal A$, and" by
```latex
So the continuous function $\frac{dJ}{d\varphi_3}$ has a negative derivative except for at most two values of $\varphi_3$, at which a bisector enters or leaves $N$. Hence $J(P)$ is a strictly concave function of $\varphi_3$ on $\mathcal A$, and
```

**6. (cosmetic) Remark 9.4, last sentence.** The conclusion is not written. Add
```latex
Hence $|s-g|\to1$, while $\diam K\to1$ and $R\to\frac12$.
```

**7. (cosmetic, optional) Section 10, last item.** Add at the end
```latex
Durocher conjectures that this number is the supremum of $|s(L)-x|/R(L)$ for three-dimensional bodies $L$ \cite[Conjecture~4.23]{Dur}.
```

## Own derivation of the decisive steps

**(E1) Lemma 9.1.** Let W(x) = w_K(x) (even, sublinear, positive for x != 0), G = te + G' Gaussian, m = E|t|, m^2 = 2/pi. Polar coordinates turn (9.1) into E[W(G)|t|] m < E W(G). Condition on t: phi(tau) = E W(tau e + G') is even and convex, omega|tau| <= phi(tau) <= omega|tau| + phi(0) with omega = W(e) (Jensen; subadditivity). So psi = phi - omega tau >= 0 is convex and bounded on [0,oo), hence nonincreasing. Then E[W|t|] = omega E t^2 + E[psi|t|] <= omega + m E psi (Chebyshev), and E W = omega m + E psi. The difference is E W - m E[W|t|] >= (1 - m^2) E psi = (1 - 2/pi) E psi > 0, because psi(0) = E W(G') > 0 for d >= 2. Correct. Equality would need E psi = 0, that is a segment in the direction e.

**(E2) Theorem 6(a).** For g = 0 Lemma 2.1(b) with p in the opposite supporting plane gives h(-u) <= d h(u) for every u, so |h(u) - h(-u)| <= (d-1)/(d+1) w(u). Then |s| = d int over {<theta,e> > 0} of (h(theta)-h(-theta))<theta,e> <= (d-1)/(d+1) (d/2) int w|<theta,e>| < (d-1)/(2(d+1)gamma_d) mean width. Cones over a small ball: g -> d/(d+1), s -> 1/2, mean width -> gamma_d, diameter -> 1, R -> 1/2. Correct for every d >= 2.

**(E3) Theorem 7.** F(K) = int h w, w = sin - kappa. The quantity is linear in h, and it is maximal for h = 1 where w > 0 and h small where w < 0. On [alpha_0/2, alpha_0], where w changes its sign, the bound h <= 1 and h'' + h >= 0 are combined with the solution Q of Q'' + Q = w, Q = Q' = 0 at alpha_0/2. Q(alpha_0) = 0 is exactly the stationarity of q at alpha_0; Q < 0 inside (if Q had a first zero theta_2 with w > 0 after it, then Q(alpha_0) = Q'(theta_2) sin(alpha_0-theta_2) + positive > 0). So int h w <= Q'(alpha_0) there, and F(K) <= J(P_0) - J(P). For antipodal pairs J(phi) - J(0) = (1-cos phi)(phi cot(phi/2) - a), a = cos^2 delta + 2 kappa sin delta < 1.09 < pi/2, and near pi/2 J = 4 kappa + c sin phi with c > 0.93. For a triple the second derivative in the position of one point in the lower half circle is the sum of two terms -(kappa sin delta - delta sin phi_3)/2 < 0 (or an integral of -cos |w| if the bisector is outside of N). I computed the first term again: (1/2) sin D |w(phi+D)| - int_0^D cos t |w(phi+t)| dt with int_0^D cos t sin(phi+t) dt = (sin(phi+D) sin D + D sin phi)/2 gives exactly this value. So the minimum over triples is reached at sets with an antipodal pair. Correct. Numerical control: `theorem7_steps.py` (closed forms of J to 1e-8; J'' in three cases; 60000 random triples, J(P) - J(P_0) > 0).

**(E4) Theorem 6(b), reduction.** Heights in [0,1], direction of s-g vertical. The support point with the outer normal of angle theta in (-pi/2, pi/2) has the height y with theta = -A(x_R'(y)); so int y d theta = pi/2 + int_0^1 A(x_R') dy, which gives (9.5), also with flat parts and corners. With r = x_R - x_0 - my, l = x_L + x_0 + my (concave, >= 0) one has 2 pi(s_2-g_2) = pi/3 + F_R + F_L - (pi/(3|K|))(N(r)+N(l)). Here N(r), N(l) >= 0, and |K| <= S(D) because (K-K)/2 has at least the area of K (Brunn-Minkowski), lies in the disc of radius D/2 and in a strip of width 1. So (9.7) suffices.

Lemma 9.3. With k = (1-y)(1+3y), f_1 = mu + f', integration by parts gives mu + N(f) = f(0) + int f_1 k. Split f_1 at its zero T. On [0,T] the mean of k over [0,tau] is 1 + tau - tau^2 >= 1, so int_0^T f_1 k >= int_0^T f_1 (f_1 is a mixture of indicators of [0,tau]); Jensen for A. On [T,1] f_1 = -xi with xi nondecreasing and int xi = V - mu - f(1) <= V - mu. Since xi -> lambda int xi k - int A(xi) is convex, only xi = 0 and the one-step functions xi_t have to be considered: values as in (9.10), because int_t^1 k = (1-t)^2(1+t). This gives (c). For (b) one needs Psi(V,t) <= Psi(V-mu,1-t) + A(t^2V + (1-t^2)mu) for 0 <= mu <= V; the right side is concave in mu, at mu = V it is A(V), at mu = 0 it is (a). All steps are correct, also for T = 0, T = 1, V = mu and unbounded f'.

**(E5) The last step, complete list of cases.** D >= 3: by hand, s_2 - g_2 < 1/2. 1.2 <= D < 3: V <= 60 programs, V >= 60 by hand (left side <= 1/60 + pi t - 60 lambda t^2 <= 0.1323 < 0.2094). 1 < D <= 1.2: lambda > 1, so Phi(m) = A(m) - lambda m, reduction to (9.12); V <= 10 outside of the corner: program; V >= 10 by hand (3.05t - 10t^2 - 0.88 has the discriminant 9.3 - 35.2 < 0); corner by hand (t >= 1/2; 0.13 <= t <= 1/2; t < 0.13 with t >= 0.671W; t < 0.671W with V >= m or V < m). D = 1: by hand. Nothing is missing. My own maximisation (`margins.py`) gives for left side minus right side: (9.11) at most -0.0999 (at D = 1.2, m = 0.663, t = 0.49, V = 0.63), for all V; (9.12) outside of the corner at most -1.28e-4 (m = 1/64, t and V near 0); in the corner at most -0.52 m^2; Lambda >= 0.0117 on the range of the programs.

The programs. `cert_N121_diam.py`: (a1) uses only monotonicity (Psi increasing in both variables, S increasing, lambda decreasing, Phi decreasing in m and in lambda); the second criterion is used only if m >= crit(lower bound of lambda), where Phi(m) = A(m) - lambda m on the whole box. (b) uses in addition the mean value theorem with enclosures of the three partial derivatives (signs and monotonicity checked); at s = 0 the bound pi/2 for the derivative in s is used only as an upper bound. The end points are exact binary numbers; 1.2 is rounded down, and lambda > 1 is checked at a point above 1.2. `check_A3_laststep.cpp`: natural interval extension of (9.11) in (D, m, t, V/(1+V)) and mean value form with the envelope theorem for Phi; dS/dD = D arcsin(1/D) is right; the restriction m^2 <= D^2-1 and the corner are treated conservatively. Both programs fail if the right side is lowered by slightly more than the true margin, and the second one still succeeds if it is lowered by slightly less (`canary_tests.txt`).

**(E6) Remark 9.4.** The first coordinate of s is exactly the probability that t + r max|G'_i| > rho|G'|. Divided by M: t/M -> 0, (r/M) max|G'_i| = 2 max|G'_i|/sqrt(2 log n) -> 2, rho|G'|/M = |G'|/sqrt n -> 1. So it tends to 1. Section at the height y: (1-y) rho B^n + y r C; r C is covered by N balls of radius r k^{-1/2} <= sqrt2 eta rho (Maurey), log N <= k log(e(2n+k)/k) = O(n log log n/log n) = o(n). So |K_y| <= e^{o(n)} (1 - y(1 - sqrt2 eta))^n |K_0| with sqrt2 eta < 1, while |K| >= |K_0|/(n+1). So the first coordinate of g tends to 0. Correct; the parameters exist (for example M = (log n)^{1/4}).

**(E7) Section 10, the number 1.2017.** Body: cap of angular radius psi of the unit sphere of R^3 and the opposite pole x. A normal at the angle beta from the axis has the support point theta itself (beta <= psi), a rim point of height cos psi (psi < beta < (pi+psi)/2) or the pole. With z = sin(psi/2): 2|s-x| - 2 = (1/2) sin^2 psi + cos psi (cos psi + z) - (1 - z) = 2z - 2z^2 - 2z^3 + 2z^4. The derivative 1 - 2z - 3z^2 + 4z^3 = (z-1)(4z^2+z-1) vanishes at z = (sqrt17-1)/8, value (405+51 sqrt17)/512 = 1.20172. R = 1, because the body contains two opposite points of the sphere. It agrees with Durocher, Theorem 4.22 (same body, same number).

## The points of STATUS.md

"Not in the audited texts": Remark 9.2(a), (b) correct; kappa < 0.2072, a < pi/2, c > 0 correct (E3); g_2 >= T/2 correct (the length of the sections does not decrease on [0,T], and y >= T above T); N(f) >= 0 with the equality case correct (f - f_0 is concave, 0 at 1/3 and >= 0 at 1); the formula in Section 10 correct (E7).
"What to attack first": 1. Lemma 9.1 (E1). 2. Section 9.3, Step 3: A is an arc because an arc shorter than pi cannot contain an open half circle; when a bisector leaves N, the first derivative stays continuous and the second one stays negative. 3. Equality: complete; it also gives the uniqueness of alpha_0. 4. Lemma 9.3 (E4). 5. Section 9.5 (E5). 6. Remark 9.4 (E6). No error found.

## Does the new part answer the question of the source? Novelty and credit

The question (Croft-Falconer-Guy A25, extended by Nazarov, Ryabogin and Yaskin to other centres and sizes) is answered for four more entries of the table: s, g relative to the mean width (every d), the diameter and R (d = 2), and s, o relative to the mean width (d = 2). The dashes of Table 1 remain open, and the paper says so. A search on 29 December 2026 (Steiner point, curvature centroid, distance to centroid or circumcentre, mean width, perimeter) found no earlier result for these entries. McMullen's theorem is credited correctly; it gives the constant 1/(2 gamma_d) for every point of K, which is larger than the new constant for g. Durocher's thesis is quoted correctly.

## Numerical attacks (evidence only; programs in `n100_n121_code_audit1/`)

`attack_plane.py`: hill climbing over polygons with 3 to 8 vertices: |s-g|/diam up to 0.166665 (bound 0.166667), |s-g|/mean width up to 0.261796 (bound pi/12 = 0.261799), |s-o|/mean width up to 0.19231 (bound 0.194512). No violation.

## Not checked

The full text of McMullen's article (only its abstract), the parts of the paper that were final in version 1, and the companion preprint [Iva]. The programs of Sections 6 and 7 were not run again.
