Curated by Paata Ivanisvili

# Reading B of arXiv:2602.20462 for problem N208

P. Durcik, P. Ivanisvili, J. Roos, X. Xie, "Sharp isoperimetric inequalities on the Hamming cube II: The critical exponent".
Written 22 December 2026, 07:25 - 07:55 Pacific time.

**Conflict of interest.** Paata Ivanisvili, the curator of the collection, is a co-author of this paper, of its predecessor [DIR], of the quoted source [BIM] and of the source of the question [INV]. This check was made by another reader. Nothing was taken on trust: every step was derived again, and the computer-assisted part was redone with own programs written from the text. The authors' programs and data files were neither run nor opened.

## 1. Verdict

**VALID AFTER REPAIR**, for Theorem 1.1, inequality (2.5), Theorems 1.2 and 1.3, formulas (1.2) and (1.4), and for the answer to N208: sigma(p) = 1 for every p >= 1, in particular sigma(1) = 1.

The repairs are two one-line additions (Section 8, items 1 and 2): a missing evaluation f'(1/2) > 0, and a wrong reason for an enclosure in a part of a rectangle that the proof does not need. No statement changes. All computer-assisted claims were verified on their complete stated ranges by two own programs. The two-point inequality was also proved a second time by a partly different route (4.10), in which the case y <= 1/2 needs no computer.

## 2. Source read

| | version | pages | md5 of the PDF |
|---|---|---|---|
| the paper | arXiv:2602.20462v1, 24 Feb 2026 (only version today) | 14 | 3c82fb3bef6b4fd1788455fa7088de8d |
| [DIR] predecessor | arXiv:2407.12674v2, 3 Sep 2026; Adv. Math. 503 (2026) 111264 | 46 | 4681a27fa3ef4c13475aaeaec8884d0d |

The TeX source of the paper (main.tex, md5 3778446af8e3a81888be3c0359379628) was read completely. Of [DIR] I read Sections 1-5 and 6.2-6.5, which contain everything the paper uses. Also read:

- [KP] Kahn-Park, Proc. AMS 148 (2020) 4213-4224, the induction in Section 2;
- [BIM] Beltran-Ivanisvili-Madrid, Trans. AMS (2026), doi 10.1090/tran/9743, read in the arXiv version 2303.06738, Lemmas 2.1 and 2.2;
- [INV] Ivanisvili-Nazarov-Volberg, Discrete Analysis 2018:1, Section 3.6.

## 3. Match with the question

[INV, (50)]: sigma(p) = inf E w_A^{p/2} over all n and all A in {-1,1}^n with |A| = 2^{n-1}; w_A(x) is the number of boundary edges at x, for x in A and for x outside A; E is the uniform mean; there is no outer power 1/p. In the notation of the paper w_A = h_A + h_{A^c} (the sensitivity of 1_A), and the two terms have disjoint supports. Therefore:

1. p = 1: E sqrt(w_A) = E sqrt(h_A) + E sqrt(h_{A^c}). Both sets have density 1/2, so Theorem 1.1 applies to each and gives at least (1/2) sqrt(log2 2) = 1/2 each. The sum is >= 1.
2. p >= 1: w_A takes values in {0,1,2,...}, so w_A^{p/2} >= w_A^{1/2} pointwise and E w_A^{p/2} >= 1.
3. A half-cube has w_A = 1 everywhere, so the value 1 is attained.

Hence sigma(p) = 1 for all p >= 1. Same objects, normalization and quantifiers as in the question; nothing is left open for 1 <= p < 2. The value sigma(p) = 0 for p < 1 (majority functions) was already known.

## 4. The proof, item by item

Notation: c = (x+y)/2, h = y-x, w = 29/32, L(x) = x sqrt(log2(1/x)), Q the cubic with Q(0)=Q(1)=0, Q(1/4)=2^{-3/2}, Q(1/2)=1/2. B = B_w equals L on [0,1/4], Q on [1/4,1/2], J on [1/2,1].
G_1 = sqrt(h^2+B(y)^2)+B(x)-2B(c), G_2 = h+(sqrt2-1)B(y)+B(x)-2B(c), G = max(G_1,G_2).
a0 = 4 sqrt2 - 5, a1 = 3 - 2 sqrt2, E(c) = a0+4 a1 c = -Q''(c)/4.

### 4.1 Reduction to the two-point inequality (Kahn-Park): correct

Claim: B >= 0, B(0)=B(1)=0 and G[B] >= 0 for 0<=x<=y<=1 imply E sqrt(h_A) >= B(|A|) for all n.
Own proof. n = 0 is trivial. For A in dimension n+1 let A_0, A_1 be the two sections, named so that x=|A_0| <= y=|A_1|. On the A_0 side h_A >= h_{A_0}. On the A_1 side h_A = h_{A_1}+1_D with D = A_1\A_0, |D| >= y-x. Two lower bounds for the mean of sqrt(h_{A_1}+1_D) over A_1:

- sqrt(k+1_D) is the length of the vector (sqrt k, 1_D), and the mean length is at least the length of the mean: >= sqrt(B(y)^2+(y-x)^2);
- for integers k >= 0, sqrt(k+1) >= 1+(sqrt2-1) sqrt k (equality for k=0,1; the difference increases for k>=1): >= y-x+(sqrt2-1)B(y).

So 2 E sqrt(h_A) >= B(x)+max(...) >= 2B(c) = 2B(|A|).
[KP] prove this only for the exponent log2(3/2) and the function 2a(1-a). The general form is [BIM, Lemma 2.1], with the extra hypothesis B(1/2) <= 1/2; that hypothesis follows from the two-point inequality at (0,1).

### 4.2 Facts about L, Q, J: correct

- Q' > 0 and Q'' < 0 on [0,1/2], since a0, a1 > 0 and Q'(1/2) = 0.11438.
- L'' < 0 on (0,1); L''' > 0 exactly for x < x* = e^{-sqrt3/2} = 0.42062; L'''' < 0 on (0,1/2]. Derivative formulas checked symbolically.
- L >= Q on [0,1/4] and L <= Q on [1/4,1/2] ([DIR, Lemma 5.9]). Own proof: Q interpolates L at 0, 1/4, 1/2, so L-Q = (L-Q)'''(xi)/6 * x(x-1/4)(x-1/2), and (L-Q)''' = L'''+16 a1 > 0 because 16 a1 > 2.745 and -L''' < 2.288 on (0,1/2].
- With t(x) = Phi^{-1}((1-x)/w) and t0 = t(1/2) = Phi^{-1}(16/29) = 0.1300186: J = (1/2)exp((t0^2-t^2)/2), J' = kappa t with kappa = 1/(2w phi(t0)), J J'' = -gamma with gamma = kappa^2 = 1.9452056. So J is concave, increasing up to x_1 = 35/64, then decreasing; J(x_1) = 0.5042441, J'(1/2) = 0.1813377. ((J')^2)'' = 2 gamma (gamma+J'^2)/J^2 >= 0 ([DIR, Lemma 3.2]).
- (2.6), used only for Theorem 1.3: [DIR, Prop. 5.11] follows from Phi(t) <= phi(t)/|t| for t<0; proof checked. The constant at x = 1/64 is 1.0173 > 1, and epsilon increases in x because log(w/x) >= 4.06 > e.

### 4.3 Case J (x >= 1/2): correct

F_c(u) = J(c+u)^2-J(c-u)^2+4u^2-4J(c)^2+4J(c)J(c-u) has F_c(0)=F_c'(0)=0 and F_c'' = 2(J'(y)^2-J'(x)^2)+8-4 gamma J(c)/J(x).

- x >= x_1: J(c) <= J(x), 4 gamma < 8, and |J'| increases there, so F_c'' >= 0.
- 1/2 <= x <= x_1: F_c'' >= 8-8 gamma J(x_1)-2J'(1/2)^2 = 0.087365 (the paper says [0.08,0.09]).

Hence F_c >= 0; since 2J(c)-J(x) >= 0 by concavity, this is G_1 >= 0.

### 4.4 Case Q (y <= 1/2): correct, own proof without computer

**(a) c <= 1/4.** Here B(c)=L(c), B(x)=L(x), B(y) >= L(y), so G_1[L] >= 0 for 0<=x<=y<=1/2 suffices ([BIM, Lemma 2.2]). Fix y, let g(x) = G_1[L](x,y) and S the square root in it. Then g(0)=0, because 2L(y/2) = sqrt(y^2+L(y)^2), and g(y)=g'(y)=0. Further
g'' = L(y)^2/S^3+L''(x)-L''(c)/2, g''' = 3L(y)^2 h/S^5+L'''(x)-L'''(c)/4.
For x < x*, L'''(x) > 0 and L'''(c) <= L'''(x), so g''' > 0. For x* <= x <= y <= 1/2, g'' >= 0.644. So g'' changes sign at most once, from - to +. On the convex part g lies above its tangent at x=y, which is 0; on the concave part g >= min of the end values >= 0.
The published proof in [BIM] was checked too; its polynomial identity for v(s) is exact (symbolic check).

**(b) c >= 1/4.** Here B(c)=Q(c), B(y)=Q(y), B(x) >= Q(x). For a cubic, 2Q(c)-Q(x) = Q(y)+h^2 E(c), so G_1[Q] >= 0 is equivalent to 2Q(y)E(c)+h^2 E(c)^2 <= 1. For fixed c the left side increases in h, so take y=1/2 and put v = 1-2c in [0,1/2]; then E = 1-2 a1 v and the claim becomes v(1-2 a1 v)^2 <= 2 a1. The left side increases on [0,1/2] (6 a1 v < 1) and equals 2 a1 at v = 1/2. In 2Q(y)E+h^2 E^2 <= 1 equality holds only at (0,1/2) and (1/2,1/2).

This replaces [DIR, Prop. 6.2] for the exponent 1/2. That proof is correct for 1/2, with two small omissions (Section 8, item 7).

### 4.5 Case LJQ (x <= 1/4, y >= 1/2, x+y <= 1): correct after repair 1

- Rectangle [1/16,1/4]x[1/2,3/4]: (3.3), verified.
- Rest: G_2 is concave in x, since L''(x)-Q''(c)/2 increases in x and y and is -0.6046 at (1/4,1). The end points are x=0, x=1/16, x=1-y.
- x=0: f(y) = y+(sqrt2-1)J(y)-2Q(y/2), f(1/2)=f(1)=0. J'''' = -gamma(gamma+2J'^2)/J^3 < 0, so f'' is concave; f''(1/2)=0.0454, f''(9/16)=0.1004, f''(4/5)=-0.286; f'(9/16)=0.0513, f'(15/16)=-0.0951. To conclude that f' changes sign once one also needs **f'(1/2) >= 0**, which the paper does not state; its value is 0.046517.
- x=1/16: (3.7), verified. x=1-y: concave in y, values 0 (y=1) and 0.0285 (y=3/4).

### 4.6 Case LJ (x <= 1/4, x+y >= 1): correct

With u=h/2 and c fixed, G_2 is concave in u; end points x=1/4 and y=1. x=1/4: (3.8), verified. y=1: g(c) = 2(1-c)+L(2c-1)-2J(c), g(1/2)=0, and g' >= 0.2684, 0.3003, 0.1709 on (1/2,9/16], [9/16,19/32], [19/32,5/8] (paper: 0.26, 0.3, 0.17).

### 4.7 Case QJQ (1/4 <= x <= 1/2 <= y, x+y <= 1): correct after repair 2

- For y <= 33/64 the y-derivative of h^2+J(y)^2-(2Q(c)-Q(x))^2 is positive: (3.11), verified; its monotonicity facts hold there since c <= 65/128 and (J J')' = J'^2-gamma < -1 on [1/2,3/4]. On y=1/2 the expression equals h^3[2 a1-h(1-2 a1 h)^2] >= 0, the same inequality as in 4.4(b), and agrees with the factorisation in [DIR, 6.5] (symbolic check).
- For y >= 33/64: (3.12), verified with a corrected enclosure.

### 4.8 Case QJ (1/4 <= x <= 1/2 <= y, x+y >= 1): correct

- x >= 3/8, y <= 5/8: -d/dx of h^2+J(y)^2-(2J(c)-Q(x))^2 is positive, (3.13), verified. Moving x up to 1/2 keeps c >= 1/2 and ends at Case J.
- y >= 5/8: (3.14), verified. The two pieces cover the case, because x <= 3/8 and x+y >= 1 give y >= 5/8.

### 4.9 Conclusions and applications: correct

- The six cases cover 0<=x<=y<=1, so (2.4) and (2.5) hold; B >= L on [0,1/2] gives Theorem 1.1. Equality for subcubes: h=k on a set of density 2^{-k}.
- (1.2) is Cauchy-Schwarz; exponents beta > 1/2 follow from Hoelder [DIR, Lemma 5.1].
- Theorem 1.2: apply Theorem 1.1 to B u W, which has density 1/2; use sqrt(h) <= h on B and h <= n on W. This is [KP, Conjecture 1.3] with K = 1.
- Theorem 1.3: |grad 1_A| = (1/2)sqrt(w_A), ||f-Ef||_1 = 2|A|(1-|A|), so (4.1) is needed. x <= 1/64: by (2.6), G_P >= x g_{P,1}(x), and g_{P,1} decreases to 0.23227 at 1/64. [1/64,1/4]: (4.2). [1/4,1/2]: G_P(1/2)=0 and -G_P' > 0, (4.3). Both verified.
- Section 5 (Hellinger conjecture implies (1.4)): expansion checked; correct for fixed n as p -> 0.

### 4.10 Second proof of the two-point inequality (own form)

| region | argument |
|---|---|
| y <= 1/2; x >= 1/2 | 4.4; 4.3 |
| x <= 1/64, y >= 1/2, c <= 1/2 | dG_2/dx = -1+L'(x)-Q'(c) >= L'(1/64)-1-Q'(1/4) = 0.1264, so G_2 >= f(y) >= 0; f' > 0 on [1/2,9/16], f > 0 on [9/16,15/16], f' < 0 on [15/16,1] |
| 1/64 <= x <= 1/4, y >= 1/2, c <= 1/2 | G > 0 by boxes |
| x <= 9/64, c >= 1/2 | dG_2/dx >= L'(9/64)-1-J'(1/2) = 0.0721, so G_2(x,y) >= G_2(1-y,y) >= 0 (previous rows, and G_2(x,1-x) > 0 on [1/64,9/64] by intervals) |
| 9/64 <= x <= 1/4, c >= 1/2 | G > 0 by boxes |
| 1/4 <= x <= 1/2 <= y <= 65/128, c <= 1/2 | Psi(y,h) = h^2+J(y)^2-(Q(y)+h^2 E(y-h/2))^2 is >= 0 at y=1/2 and increases in y at fixed h in [0,33/128] |
| 1/4 <= x <= 1/2, y >= 65/128, c <= 1/2 | G > 0 by boxes |
| 3/8 <= x <= 1/2 <= y <= 5/8, c >= 1/2 | dG_1/dx < 0, end value on x=1/2 from Case J |
| 1/4 <= x <= 1/2, y >= 5/8, c >= 1/2 | G > 0 by boxes |

## 5. Quoted results

| result | where used | status |
|---|---|---|
| [KP], [BIM, Lemma 2.1] induction | 2.1 | refereed; own proof in 4.1 |
| [DIR, Lemma 3.2] | Cases J, QJQ | refereed; proved in 4.2 |
| [DIR, Lemmas 5.6, 5.8, 5.9] | L, Q | refereed; proved again for exponent 1/2 |
| [DIR, Prop. 5.11] | (2.6) | refereed; proof checked, hypothesis x/w <= 1/58 < 1/5 holds |
| [DIR, Prop. 6.2] with [BIM, Lemma 2.2] | Case Q | refereed; proof checked for exponent 1/2 and replaced by 4.4 |
| [DIR, Lemma 6.7] | Case LJQ | refereed; proved again |
| [DIR, 6.5], case y = 1/2 | Case QJQ | refereed; proved again |
| [DIR, Lemma 5.1] | remark on beta > 1/2 | refereed; Hoelder |

The needed forms are quoted correctly, apart from items 5 and 6 of Section 8.

## 6. Computations

**Program 1** (`verify.cpp`, `iv.hpp`; C++): own interval arithmetic on doubles, every operation rounded outward by one unit; log, exp and Phi from own series with explicit tail bounds; Phi^{-1} by verified bracketing. Bounds on a box use only that B increases up to x_1 and then decreases, that Q', J' and J J' (on [1/2,3/4]) decrease, and that 2Q(c)-Q(x) decreases in x; the maximum of Q over an interval is taken with the sign of Q'. Boxes are bisected along the longer side; corners lie on a dyadic grid. The paper's claims and all parts of the own form were proved on each of the grids 2^-12, ..., 2^-16. The stronger bounds in the table were proved on 2^-13 and finer; on 2^-12 the bound 4e-4 for (3.14) is not reached. Tests: 16,004 function values against 40-digit values, and 351,585 random points inside accepted boxes; no violation.
**Program 2** (`verify2.py`): ball arithmetic (Arb, through python-flint) with the centred form F(mid)+F_x(box)dx+F_y(box)dy; it uses no monotonicity tables.

Claims of the paper, each on its full stated range (boxes at grid 2^-15 for program 1):

| claim: expression | range | paper | program 1: boxes; stronger bound also proved | program 2: bound, boxes | sampled minimum |
|---|---|---|---|---|---|
| (3.3): G[B_w] | [1/16,1/4]x[1/2,3/4] | > 1e-6 | 4151; > 1e-3 | > 1e-3, 91 | 1.88e-3 |
| (3.7): G_2(1/16,y) | [1/2,3/4] | > 1e-4 | 29; > 1e-3 | > 1e-3, 5 | 1.48e-3 |
| (3.8): G_2(1/4,2c-1/4) | c in [1/2,5/8] | > 0.01 | 5; > 0.02 | > 0.01, 4 | 0.0285 |
| (3.11): h+J(y)J'(y)-(2Q(c)-Q(x))Q'(c) | [1/4,1/2]x[1/2,33/64] | > 1e-5 | 140; > 5e-3 | > 1e-3, 5 | 6.78e-3 |
| (3.12): h^2+J(y)^2-(2Q(c)-Q(x))^2 | [1/4,1/2]x[33/64,3/4] | > 1e-7 | 3391; > 8e-4 | > 1e-4, 169 | 1.06e-3 |
| (3.13): h+(2J(c)-Q(x))(J'(c)-Q'(x)) | [1/4,1/2]x[1/2,5/8] | > 1e-5 | 426; > 8e-3 | > 1e-3, 14 | 9.94e-3 |
| (3.14): sqrt(h^2+J(y)^2)+Q(x)-2J(c) | [1/4,1/2]x[5/8,1] | > 1e-7 | 1990; > 4e-4 | > 1e-5, 136 | 4.97e-4 |
| (4.2): (L(x)+J(1-x))/2-2x(1-x) | [1/64,1/4] | > 1e-4 | 24; > 0.01 | > 0.01, 8 | 0.0130 |
| (4.3): (J'(1-x)-Q'(x))/2-4x+2 | [1/4,1/2] | > 1e-4 | 27; > 0.03 | > 0.01, 2 | 0.0335 |

All single-point evaluations printed in the paper were enclosed by program 1 and are correct. The tightest are g' >= 0.3 (0.300316) and f'(9/16) > 0.05 (0.051323).

Own form (4.10), program 1:

- G > 0: 4913 boxes on [1/64,1/4]x[1/2,1], c<=1/2 (also > 1.5e-3); 22 boxes on [9/64,1/4]x[1/2,1], c>=1/2; 6955 boxes on [1/4,1/2]x[65/128,3/4], c<=1/2 (also > 4e-4); 1439 boxes on [1/4,1/2]x[5/8,1], c>=1/2 (also > 4e-4).
- One-dimensional parts: f, 4+52+2 intervals; G_2(x,1-x), 7; dPsi/dy, 12. dG_1/dx < 0: 86 boxes.

Program 2 confirms all these parts except f' < 0 on [15/16,1], where it covers f > 0 up to 63/64 and f' < 0 beyond.

**Check without case distinctions** (`global.cpp`): rigorous boxes for G[B_w] itself on the whole triangle, down to side 2^-14. 3,437,492 boxes are proved positive; every undecided box lies in {y-x <= 1/16} or {x <= 1/64}, that is, next to the zero set of G.

md5: iv.hpp 7ae4cc03f9d567ebe1766ff7e2737485; verify.cpp 9a3866d150262051a191f0e7fa151696; verify2.py 36a513c52db4e9479deebbfdca3eb853; output verify_final.out eeb6b98205e3e24ac43290f2edd6cc26; output verify2.out b1830dc2972e102d9bb449075f01e1c7. All files are in `/tmp/sc/r208B/work/`.

## 7. Attempts to refute

- All subsets for n <= 5 (n = 5: all pairs of sections, the first one up to the symmetries of the 4-cube): min E sqrt(w_A) = 1 for |A| = 1/2, attained only by half-cubes; min E sqrt(h_A) >= B_w(|A|) for every |A|, equality at |A| = 1/2, 1/4, 1/8, ... only.
- Annealing over balanced sets, n = 6,...,10: never below 1. Best other local minimum 1.06066 = (3/4)sqrt2 (majority of three).
- Hamming balls, n < 60 and n = 100, 200, 400, 1000 (densities within 1e-25 of 0 or 1 left out for the last four): no violation of (2.5). The Gaussian limit requires B_w <= sqrt2 I on [1/2,1); the largest ratio found is 0.9851, the limit at |A| -> 1 is 0.9862.
- 5453 points at 40 digits, clustered at the zeros of G (diagonal, x=0, (0,1/2), (0,1), (1/2,1/2)): no negative value.
- Theorem 1.2 for all partitions with n <= 4 and Theorem 1.3 for all f with n <= 5: true, with equality.
- Smaller w: in Case J, G_1 is negative somewhere for w = 0.897 and nonnegative on the grid for w = 0.898, in agreement with Remark 2.1.

## 8. Misprints and repairs

1. **Section 3.3, after (3.6)**, "it follows that f' has exactly one zero y_1 on (1/2,1)". The printed facts do not exclude a sign change of f' in (1/2,9/16). Add: "and f'(1/2) = 1+(sqrt2-1)J'(1/2)-Q'(1/4) > 0.04". (Value 0.046517.)
2. **Section 3.5, bound before (3.12)**. It replaces Q((x+y)/2) by its value at the upper end, i.e. it uses that 2Q((x+y)/2)-Q(x) increases in y. This is false for x+y > 1.05664, because Q' < 0 beyond 0.52832; for example Q(9/16) = 0.4992 > Q(5/8) = 0.4822. Case QJQ needs only x+y <= 1. Correct text: restrict (3.12) to x+y <= 1 and to boxes with (x_low+y_high)/2 <= 0.528, or use the maximum of Q over [(x_low+y_low)/2, (x_low+y_high)/2]. With the second choice (3.12) is proved here on the full rectangle. In 200,000 random sub-rectangles the printed bound never exceeded the sampled minimum, so only its justification fails.
3. Section 3.3, Case II, "it suffices to show that if x in [0,1/4], y in [1/2,1] ...": add "and x+y <= 1".
4. Section 2.2: the enclosures (2.7) are stated on [1/2,1], but (3.13) and (3.14) as stated use them for c >= 3/8. They hold on [3/32,1], since J J'' = -gamma and J'(x_1)=0.
5. Section 2.1: the general induction statement is [BIM, Lemma 2.1]; [KP] contains the argument for one exponent and one function.
6. Remark 2.2: "[9, Thm. 1.6]" is Theorem 1.7 in the current version of [9].
7. [DIR], proof of Prop. 6.2, Case III: f_{beta,0}' <= 0 is needed on [1/8,1/2] but argued on [1/4,1/2]. For exponent 1/2 it holds on [0,1/2]: the derivative is -2.32689+0.21010y+5.40952y^2+1.67465y^3, increasing, and -0.66013 at 1/2. The second claim of Lemma 6.4 is not proved there; it is true (p_y(1/4) > 0.007) and not needed.

## 9. Later events and searches

Searched on 22 December 2026: arXiv (abstract pages, listings), Crossref, web. zbMATH, Semantic Scholar and OpenAlex did not answer (access or rate limits).

- No newer version, withdrawal, erratum or journal version of the paper was found.
- Two public formalizations of Theorems 1.1-1.3 in a proof assistant by authors of the paper (repositories `roos-j/lean-isoperim` and `XinyuanXie-hub/hamming-cube-inequalities`, November 2026); the first states that its code was produced with automated assistance. I did not compile them. After finishing my own reading I compared with the error reports published with the first one: they contain items 1-4, 6 and 7 of Section 8 and no objection to a theorem.
- "Hellinger contraction with arbitrary Boolean output bias" (preprint, 24 September 2026, corporate author) claims the full Hellinger conjecture and quotes the paper. By Section 5 of the paper it would give a second, independent proof of sigma(1) = 1. Not checked.
- T. S. Tomar, "The L1 Poincare constant of the Hamming cube" (preprint, 2026) claims the sharp constant for real-valued functions. If correct, the remark "still open" after Theorem 1.3 is outdated; this does not touch the paper's results.

## 10. What was not checked

- The authors' code, their partition files, and the formalizations.
- The parts of [DIR] that concern the exponent 0.50057 or the factor 0.997 (6.1, 6.6, 7); the paper does not use them.
- Historical statements of the introduction (Talagrand, Bobkov-Goetze, Harper, constants for real-valued functions); they are not used.
- Remarks 2.1 and 2.2 only numerically; they are not used.
- The programs rely on IEEE double arithmetic and the compiler (program 1; identical output with and without optimisation) and on the ball-arithmetic library (program 2).
