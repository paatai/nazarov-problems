Curated by Paata Ivanisvili

# N121: second hostile audit of `paper/centres-of-convex-bodies/main.tex`, version 2 (only the new parts)

* Audited file: `main.tex` md5 4f5184e4a55226280d63d6ad270c8d49, 32 pages. My own build (three runs) gives 32 pages, no warnings, no undefined references, no overfull boxes.
* Scope: Section 1.6 (Theorems 6 and 7), Section 9, the new entries of Table 1, the abstract, the new sentences of Sections 1.7 and 1.8, the item on the Steiner point in Section 10. I compared version 2 with version 1 (md5 a17707275490ab1e39f966c4a76a98ae) line by line: only the parts that `REVISIONS.md` declares were changed.
* I did not read any file with the ending `_paper_1.md`, nor the audits and reconstructions of the target `centres-revolution-positivity`.
* Programs and a patch with all replacements: folder `EX/n100_n121_code_audit2/` (files `n121_*`, `n121_fixes.diff`).
* Time: 29 December 2026, 16:48 to 17:23 PT.

## Verdict: ACCEPT WITH FIXES

Fatal 0, major 0, minor 1, cosmetic 4. No statement and no proof of the new parts has an error. The minor point concerns only the sentence that says which results depend on a computation. All computer-assisted inequalities of Section 9.5 are proved again by an own program in pure integer arithmetic.

## Table: place, what was checked, result

| place | what was checked | result |
|---|---|---|
| Theorem 1, new entries of Table 1 | against Theorems 6 and 7: s, g: 1/6 and 1/3 (d = 2), (d-1)/(2(d+1)gamma_d) (all d); s, o: kappa (d = 2, attained, so "<=" is right); list of the cases of equality after the table | correct |
| Section 1.6, remarks after Theorem 6 | first intrinsic volume = wbar/gamma_d; d = 2: 1/12 of the perimeter; comparison with the row g, b: 1/6, pi/12, 1/3, and 1/6 against 1/2 for the width | correct |
| Lemma 9.1 | the three identities for the Gaussian vector, phi even and convex, Jensen, subadditivity, psi bounded and convex hence nonincreasing, Chebyshev, strictness; degenerate cases: equality for segments and for d = 1, so d >= 2 and interior points are really needed | correct |
| Section 9.2 | (9.2) from Lemma 2.1(b) with g = 0; opposite directions; limits for thin cones: g -> d/(d+1), s -> 1/2, wbar -> gamma_d, diam -> 1, R -> 1/2 | correct |
| Remark 9.2 | (a) factor 1; (b) h_K(-u) < (2d-1)h_K(u) from the end of Section 3.3, factor (d-1)/d; limit (d-2)/(2d gamma_d) | correct |
| 9.3, the bodies K_alpha, the number kappa | support function, integral 2+pi-2alpha+4sin(alpha/2), Steiner point; q(0), q(0.3), q(pi/2); numerator and denominator nonincreasing, so kappa <= 1/(2+2sqrt2) = 0.20711 < 0.2072; alpha_0 interior, hence (9.3) | correct; alpha_0 = 0.2937714295, kappa = 0.1945120954 |
| 9.3, Step 1 | Q''+Q = w, no zero of Q inside, Q'(alpha_0) >= 0, integration by parts with mu, sign of w on the four arcs, (9.4), all inequalities are equalities for K_{alpha_0} | correct |
| 9.3, Step 2 | point masses 2 at the zeros, which zeros lie in N, J(0), a < 1+2kappa^2 < pi/2, c > 1.36-0.43, symmetry about pi/2 | correct |
| 9.3, Step 3, equality | arc A, gaps <= pi, first and second derivative, the case where the bisector leaves N, second move, strictness; body recovered from h | correct; one reason is missing (issue 2) |
| 9.4, D >= 3 | A(a)+A(b) <= 2A((a+b)/2) also for a > 0 > b with a+b >= 0; s_2 <= 1/2+T/2, g_2 >= T/2; T = 0 | correct |
| 9.4, D < 3 | (9.5), N(f) >= 0 with equality case, g_2-1/3, |K| <= S(D), (9.7) | correct |
| Lemma 9.3(b), (c) | (9.8), choice of T, mean of k over [0,tau], Jensen, the set X as mixture of xi_t, (9.10), concavity of G, G(0) from (a) | correct |
| 9.5, hand computations | V >= 60, V >= 10, corner m <= 1/64, V <= 3/32, D = 1, Lemma 9.3(a) for t <= 1/2, t >= 0.9, V >= 0.9, V <= 0.05; every number recomputed | correct |
| 9.5, the two programs | read against the text (domains, monotonicity, rounding, mean value theorem); both run again: 24669, 7, 10994, 313 and 2803, 5967, 7, 53 boxes, as in the text and in the output files | correct |
| Remark 9.4 | s_1 -> 1, g_1 -> 0; number of means exp(O(n loglog n/log n)); r k^{-1/2} <= sqrt2 eta rho; exponent o(n); trivial upper bounds 1 and 2 | correct |
| Section 10, item on the Steiner point | list of open entries against Table 1; projection of theta; 1+z-z^2-z^3+z^4 derived again (below), maximum (405+51 sqrt17)/512 at z = (sqrt17-1)/8; R = 1 because both poles are in the body | correct |
| Credits | McMullen: abstract of Mathematika 31 (1984) says exactly this (mean width of a segment of length 2, Steiner point 0, then contained in the unit ball). Durocher's thesis, Theorem 4.22: same body, same number (seen in the text of the thesis). [DK]: 1.1153 sharp. Crossref records of [McM], [DK] | correct |

## Issues

The replacements below were put into a copy of the paper and compiled (patch: `n121_fixes.diff`): 32 pages, no warnings, all numbers of theorems, lemmas, sections and formulas unchanged.

**Issue 1 (minor). Abstract and Section 1.6: the bound |s-g| < R/3 also depends on the computation.** It is deduced from the bound by the diameter, whose last step is the computation of Section 9.5. The abstract lists only "diameter for s and g in the plane", and Section 1.6 does not mention a computation at all.
(a) In the abstract replace `diameter for $s$ and $g$ in the plane) the last step is a rigorous computation in ball arithmetic.` by
```latex
diameter and circumradius for $s$ and $g$ in the plane) the last step is a rigorous computation in ball arithmetic.
```
(b) In Section 1.6, directly after Theorem 6, before the sentence "The constant in (a) is the one of Theorem 3", insert
```latex
The proof of (a) is short and uses no computation. The last step in the proof of (b) is a rigorous computation (Section~\ref{ss:sgcomp}); this concerns also the bound by $R$, because it follows from the bound by the diameter.
```

**Issue 2 (cosmetic). Section 9.3, Step 3: one reason is missing.** The formula for the contribution of the part theta >= phi_3 needs that the whole arc from phi_3 to phi_3+delta_+ lies in N, not only its end points. This is true, because the complement of N is longer than pi/2. Replace `We differentiate once more. If $\varphi_3+\delta_+\in N$, the part $\theta\ge\varphi_3$ contributes` by
```latex
We differentiate once more. The complement of $N$ is an arc of length $\pi-\alpha_0>\frac\pi2\ge\delta_+$; so if $\varphi_3+\delta_+\in N$, then the whole arc from $\varphi_3$ to $\varphi_3+\delta_+$ belongs to $N$, and the part $\theta\ge\varphi_3$ contributes
```

**Issue 3 (cosmetic). Section 1.8 (organization): "the first one", "the second one".** After the sentence on the diameter it is not clear that "the second one" is Theorem 7. Replace three beginnings of sentences:
```latex
For Theorem~\ref{t:sg}(a) the inequality of Minkowski and Radon is used in all directions at once;
```
(in place of `For the first one the inequality of ... at once;`),
```latex
For Theorem~\ref{t:sg}(b) the two sides of $K$ are treated separately,
```
(in place of `For the diameter in the plane the two sides of $K$ are treated separately,`),
```latex
For Theorem~\ref{t:so} the support function is compared with the one of the extremal body,
```
(in place of `For the second one the support function is compared with the one of the extremal body,`).

**Issue 4 (cosmetic). Section 9.2: the case s = g.** Replace `Let $s\ne0$ and $e=s/|s|$. We combine` by
```latex
If $s=0$, there is nothing to prove. Let $s\ne0$ and $e=s/|s|$. We combine
```

**Issue 5 (cosmetic). Remark 9.2(b): for d = 2 the lower number is 0.** Replace `So the best constant for this pair lies between these two numbers.` by
```latex
So the best constant for this pair lies between these two numbers (for $d=2$ the lower one is $0$).
```
(In the plane my search over polygons found |s-b|/wbar = 0.0571..., so the best constant is positive; the upper number is pi/8 = 0.39.)

Remark on notation, no change required: in Section 9.4 the letters $l=x_L+x_0+my$ and $\ell=x_L+x_R$ look almost the same in print ("because $\ell=r+l$").

## Own derivations of the decisive steps

**D1. Lemma 9.1 (the function phi and Chebyshev's inequality).** Let W(x) = h_K(x)+h_K(-x), G = te+G' standard Gaussian. Since |G| and G/|G| are independent, E W(G) = E|G| wbar, E|t| = E|G| gamma_d, E[W(G)|t|] = E|G|^2 * int W|<.,e>| = d int W|<.,e>|. So (9.1) is equivalent to (*) E[W(G)|t|] E|t| < E W(G). Condition on t: E[W(G)|t|] = E[phi(t)|t|], phi(tau) = E W(tau e+G') (t and G' are independent). phi is even, because W is even and G' is symmetric. Put phi(tau) = omega|tau|+psi(|tau|), omega = W(e). Then 0 <= psi (Jensen, E G' = 0), psi <= phi(0) (subadditivity), psi convex on [0,inf). A convex function on [0,inf) with an increasing chord tends to +inf; so psi is nonincreasing. Hence Cov(psi(|t|),|t|) <= 0, and
E[phi(t)|t|] E|t| = omega E t^2 E|t| + E[psi|t|] E|t| <= omega E|t| + (E|t|)^2 E psi = omega E|t| + (2/pi) E psi, while E W(G) = omega E|t| + E psi. The difference is at least (1-2/pi) E psi > 0, because psi(0) = E W(G') > 0 for d >= 2. The proof uses nothing about K except that W is a norm. Test: for a box with the edges a, b, c in R^3 and e = e_1 the two sides of (9.1) are a+(2/pi)(b+c) and a+b+c; this shows the origin of the factor 2/pi.

**D2. Theorem 7.** (i) *Second derivative.* Let phi = phi_3, sin(phi) <= 0, and let the bisector phi+D (D = delta_+ <= pi/2, moving with speed 1/2) be in N. With |w| = kappa-sin,
d/dphi int_0^D sin(t)|w(phi+t)| dt (as a function of phi; the integrand at t = 0 is 0) = (1/2) sin D (kappa-sin(phi+D)) - int_0^D cos t (kappa-sin(phi+t)) dt. Since cos t sin(phi+t) = (1/2)(sin(phi+2t)+sin phi), the last integral is kappa sin D - (1/2)(sin(phi+D) sin D + D sin phi). The sum is -(1/2)(kappa sin D - D sin phi) < 0. If phi+D is not in N, the upper end is the fixed end point of N, and the derivative is -int cos(theta-phi)|w| < 0. The function dJ/dphi is continuous, so J is strictly concave on the arc A also across the points where a bisector enters or leaves N. (ii) *Ends of the arcs.* At an end of A either an antipodal pair is present, then J >= J(P_0) by Step 2 and monotonicity of J in P, or the moved point is (1,0) or (-1,0) and 0 is still inside. In the second case the other two points are strictly on different sides of the axis, and the second move ends at antipodal pairs. (iii) *Independent test.* I solved the linear program "maximize int h (sin-kappa) for h_P <= h <= 1, h''+h >= 0" on grids. For P_0 the maximum is 1.5e-5, 3.8e-6, 9.5e-7 for n = 720, 1440, 2880 directions (so 0 in the limit), and the maximizer has h = 1 from theta = 0.292 on (alpha_0 = 0.2938); for 7 other pairs and 250 triples it is negative (at most -0.0002).

**D3. Lemma 9.3.** Let f_1 = mu+f', k = (1-y)(1+3y). Integration by parts: int f'k = -f(0)+N(f), so mu+N(f) = f(0)+int f_1 k. On [0,T], f_1 is a superposition of indicator functions of [0,tau], tau <= T, and (1/tau) int_0^tau k = 1+tau-tau^2 >= 1. So M := mu+N(f) >= V-int xi k, and by Jensen int A(f_1) <= Psi(V-f(0),T)-int A(xi) <= Psi(V,T)-int A(xi). The condition f(1) >= 0 gives int xi <= V-mu. A nondecreasing xi with xi = 0 on [0,T] is int 1_{y>t} dnu(t), and the weights (1-t) dnu(t)/(V-mu) have the total mass int xi/(V-mu) <= 1, also if nu is infinite near t = 1. For fixed V and T both functionals of the proof are convex in xi, so an extreme function 0 or xi_t is the worst case. For (c) this gives the formula with lambda (V-(1-t^2)(V+m)) = lambda (t^2V-(1-t^2)m). For (b) the value at xi_t is Psi(V,T)-G(mu), and G is concave on [0,V] with G(V) = A(V) = Psi(V,1), G(0) = A(t^2V)+Psi(V,1-t). So (b) is true exactly because of (a). I tested (9.5), (9.7), (9.8), (b) and (c) (with the V and T of the proof) on 20000 random polygons: identities up to 1e-12, no violation.

**D4. Section 9.5: own reduction and own program.** Let W = V+m and Theta(m) = Phi(m)+lambda m = max_{M>=m}(A(M)-lambda(M-m)). The left side of (9.11) is
L = Theta(m)+Psi(V,t)-Psi(W,1-t)-lambda t^2 W,
and every term is nonincreasing in lambda. Since lambda decreases in D, on D in [D1,D2] it is enough to compare L for lambda = lambda(D2) with (pi/3)(D1-1). So D disappears, and a function of three variables with explicit partial derivatives remains:
F_m = min(lambda,1/(1+m^2))-q(W,1-t)-lambda t^2, F_V = q(V,t)-q(W,1-t)-lambda t^2, F_t = p(V,t)+p(W,1-t)-2 lambda t W, where q(V,s) = s^2/(s^2+V^2), p(V,s) = A(z)-z/(1+z^2), z = V/s.
On a box, a variable whose derivative has a constant sign is moved to the better end point; the others are treated with the mean value theorem about the midpoint.
*Large V by hand, with another cut:* for V >= 20, L <= pi/2+(pi/2)t-(1-t)(pi/2-A(1/20))-20 lambda t^2 <= 1/20+pi^2/(80 lambda), and this is less than (pi/3)(D-1) for all 1.2 <= D <= 3 (checked by the program; at D = 1.2 it is 0.173 < 0.209).
*Program* `n121_sec95_integer.py`: only Python integers (numbers are multiples of 2^-60, directed rounding), own arctangent (table k/16, series up to u^11, total error < 200 units, 1024 units are added), pi by Machin's formula; no floating point, no interval library, no library function. Result (less than one second):

| statement | boxes |
|---|---|
| lambda(1.2) >= 1.006009274962 > 1 | - |
| 2Phi(0) < (pi/3)(D-1), 1.2 <= D <= 3 | 4 |
| hand bound for V >= 20, 1.2 <= D <= 3 | 4 |
| Lemma 9.3(a): Lambda > 0, 1/2 <= t <= 0.9, 3/64 <= V <= 0.9 | 39 |
| (9.12), V <= 10, 0 <= m <= 85/128, without the corner (strict also for m = 0) | 1344 |
| (9.11), V <= 20, 1.2 <= D <= 3, 0 <= m <= sqrt(D^2-1) | 2702 |
| cross-check, not needed for the text: (9.11) in its original form for sqrt(1+m^2) <= D <= 1.2, V <= 20, without the corner (`n121_sec95_smallD.py`) | 4182 |

*Controls* (`n121_sec95_controls.py`): 60041 random points in accepted boxes, no violation; negative controls: the smallest margin of (9.11) is about 0.101 (at D = 1.2, m = 0.66, t = 0.51, V = 0.63); with a right side that is smaller by 0.09 the program still succeeds, with 0.11 it stops with FAILED; (9.12) with the wrong sign of the right side fails.
*Corner and D = 1.* With W <= 7/64: for t >= 1/2, S <= (1-t)[(1+t)W-A(W/(1-t))] <= 0; for t <= 1/2, S <= -(V-Psi(V,t))+W(W^2/(3(1-t)^2)-t^2), where 4W^2/3 <= 0.0160 < 0.13^2, 1/(3*0.87^2) = 0.4404 < 0.45 <= 0.671^2, A(0.745)/0.745 = 0.8595 < 0.86, 3.6V^2 <= 0.0317 < 0.14, 3.6m <= 0.0563 < 0.06. For D = 1 the left side of (9.7) is negative unless K is a segment. All as in the text.

**D5. Section 10, the number 1.2017.** Unit sphere in R^3, cap of angular radius psi about the north pole, x = south pole. A direction with the polar angle b has the support point of height cos b for b < psi, cos psi for psi < b < (pi+psi)/2 (because b-psi < pi-b), and -1 for larger b. With z = sin(psi/2): 2 s_3 = (1/2) sin^2 psi + cos psi (cos psi + z) - (1-z) = 2(z-z^2-z^3+z^4). So |s-x| = 1+z-z^2-z^3+z^4, the derivative is (1-z)(1-z-4z^2), the maximum is at z = (sqrt17-1)/8 and equals (405+51 sqrt17)/512 = 1.201715... Both poles belong to the body, so R = 1.

**D6. Remark 9.4.** With rho = M n^{-1/2}, r = 2M (2 log n)^{-1/2}: the support point in the direction (t,G') has height 1 if t+r max|G'_i| > rho|G'|; divided by M the two sides tend to 2 and 1 in probability. For the centroid: k = ceil(n/(eta^2 log n)) gives log binom(2n+k-1,k) <= k log(e(2n+k)/k) = O(n loglog n/log n) = o(n) and r k^{-1/2} <= sqrt2 eta rho; so |K_y|/|K_0| <= e^{o(n)} (1-(1-sqrt2 eta)y)^n, which is exponentially small because sqrt2 eta < 1. As |K_y|^{1/n} is concave and |K_y| < |K_0|, it decreases on [y,1]; |K| >= |K_0|/(n+1). Hence g_1 -> 0, s_1 -> 1, diam -> 1, R -> 1/2.

## Numerical tests (evidence only)
* `n121_polygons.cpp`: 400000 random polygons and local search that tries to increase the quotients. Largest values: |s-g|/diam 0.1666665 (1/6), |s-g|/R 0.3333331 (1/3), |s-g|/wbar 0.2617990 (pi/12 = 0.2617994), |s-o|/wbar 0.19335 (kappa = 0.19451). No violation.
* `n121_sec94_chain.py` (Section 9.4), `n121_thm7_lp.py` (Theorem 7): see D2 and D3.

## Is any claim stronger than what is proved?
Only the point of issue 1 (which results use the computation). The words "best possible" and "if and only if" are proved. The new results answer entries of the authors' own table; the problem of Nazarov, Ryabogin and Yaskin (other pairs of points, other sizes) is a list of questions, and the paper says which entries stay open. A short search (Steiner point, centroid, circumcentre, perimeter, diameter) gave no earlier source for Theorems 6 and 7.

## Not checked
The old parts of the paper (Sections 2 to 8), except for what Section 9 uses: Lemma 2.1(b), (5.1), and the deduction at the end of Section 3.3 from Theorem 5(a) and (2.7); these I derived again, they are correct. The results quoted from [Iva] and [MRTY] were not checked again (for [Iva] I compared the quoted statements with its text).
