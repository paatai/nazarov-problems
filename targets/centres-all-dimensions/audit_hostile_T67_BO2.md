Curated by Paata Ivanisvili

# N121: hostile audit of two pieces: T67 (Sections 6, 7) and BO2

Audited texts: `EX/n121_T67_audit_version.md` (md5 a7a76fe910c1b47d078285c6f003de56), only Sections 6 and 7; `EX/n121_BO2_audit_version.md` (md5 9a4303f6282060001a975897736a12bc).
Started 04:42 PT, December 30, 2026. I did not read other reports on these two texts.

STATUS: finished, 05:19 PT, December 30, 2026.

## 0. Verdicts

| statement | verdict | reason |
|---|---|---|
| BO2, Theorem 5 and Corollary (\|b−o\| < (d/(d+1))R, all d ≥ 2) | **VALID** | every step checked; also true for every ball B(q,r) ⊃ K with q ∈ K |
| BO2, Lemma 1 (sign, non-smooth K) | **VALID** | proof complete for all convex bodies |
| BO2, Lemma 2 (concavity in c) | **VALID** | proof complete |
| BO2, Theorem 6 (B_d = 1−1/d−((9/8)^{1/3}+o(1))d^{−4/3}) | **VALID** | Y ∈ P, divergence, mollification and the order of the limits are correct |
| T67, Theorem 6 (b, o, mean width, d = 10, 11; so all d ≥ 10) | **VALID** | hand part correct (two printed numbers to be changed, F1, F2); certificates replaced by independent ones and verified in exact and interval arithmetic: 828 + 182 rectangles, region covered |
| T67, Theorem 7 (thin cones not optimal) | **VALID WITH FIXES** | statement and values correct; the proof of diam L = 1 needs one more line (F5) |

No theorem or lemma is false, and no gap remains after F5. One numerical sentence of Remark 6.5 of T67 (d = 9, an open dimension) is wrong: F4.

## 1. BO2, Theorem 5 (|b-o| < (d/(d+1))R, every d >= 2)

| step | what I checked | result |
|---|---|---|
| (1.1) | E<x,nu> = E<x-b,nu> since int nu = 0; <= E\|x-b\| <= sigma | ok |
| div_nu(ux) | D(ux) = u Id + x (grad u)^T, grad u = -x: (d-1)u-\|x\|^2+<x,nu>^2 = (d+1)u-1+<x,nu>^2 | ok, sign correct |
| div_nu(uY) | u div_nu Y-<x,Y>+<x,nu><Y,nu> | ok |
| (1.2) | <x-Y,nu> >= 0 because Y(x) in P in K; int div_nu X = int H<X,nu>, H >= 0 | ok |
| (1.3) | E<x,nu>^2 <= E<x,nu> <= sigma; the two gradient terms <= l E u each | ok; only phi and l appear, so Lipschitz phi by mollification |
| non-smooth K | K_i contains K, K_i in B(0,1+1/i), u_i = ((1+1/i)^2-\|x\|^2)/2 >= 0 on K_i, Y in P in K_i; all integrands continuous in (x,nu) for Y in C^1 | ok, complete (this repairs the gap F1 of my audit of the first text) |
| (1.4) | E\|x\|^2 = \|b\|^2+sigma^2 | ok |
| Theorem 5 | Y = 0: (d+1)E u >= 1-sigma; min over sigma of (1-sigma)/(d+1)+sigma^2/2 at sigma = 1/(d+1) is (2d+1)/(2(d+1)^2); 1-(2d+1)/(d+1)^2 = d^2/(d+1)^2 | ok |
| equality | needs \|x-b\| = sigma a.e. on bd K, so K is a ball of radius 1/(d+1), but R = 1 | ok, strict |
| Corollary | Jung: (d/(d+1))(d/(2(d+1)))^{1/2} = 2^{-1/2}(d/(d+1))^{3/2} | ok |

Used is only 0 in K in B(0,1). So more is true: |b-q| < (d/(d+1))r for every ball B(q,r) that contains K and has its centre q in K (equality excluded in the same way).

**BO2, Theorem 5 and Corollary: VALID.**

## 2. BO2, Theorem 6 (B_d = 1-1/d-((9/8)^{1/3}+o(1))d^{-4/3})

| step | what I checked | result |
|---|---|---|
| psi_c | psi_c(y) = sup_{w in D_c}(<y,w>-\|w\|^2/2): convex, gradient pi_c, 0 <= psi_c <= \|y\|^2/2, increasing in c | ok |
| (3.1), (3.2) | dist(y,D_c) <= \|y\|-c gives c\|y\|-c^2/2; pi_{sc}(y) = s pi_c(y/s), total <= 2(1-1/s)\|y\| | ok |
| Lemma 2, second differences | (pi_+ + pi_-)/2 in D_c; parallelogram identity: q(c+h)+q(c-h)-2q(c) >= \|pi_+-pi_-\|^2/4 >= h^2 if y is not in D_{c+h} | ok |
| concavity in c | c -> psi_c(y) is midpoint concave and monotone, so concave; M = min_x N(x,.) is a minimum of concave functions; (3.3) with x = x_0(c), M(c+-h) <= N(x,c+-h) | ok |
| contradiction | upper symmetric second derivative of M+c^2/2-c^3/(6a) is <= P(in D_c)-c/a < 0, continuous, so concave; slope at a >= a/2; M(eps a) >= eps a M'(eps a +) needs only M concave on (0,oo), M >= 0 | ok; (1-eps)^2(1+2eps) = 1-3eps^2+2eps^3 > 1-4eps^2 |
| 4.1 | both sides of the equation for c_n are (1+o(1))n^{-3} times (2 sqrt2/3)omega^{3/2} and 1 | ok |
| 4.2 | sigma <= C d^{-2/3}; E u^2 <= C d^{-2}; -<b,p_j> <= C d^{-1/3} from (1.2) with Y = p_j; (4.3), (4.4) since sum lambda_j<b,p_j> = sum lambda_j<p_j,nu> = 0 | ok |
| 4.3, values of Y | Ty/c+ = sum lambda_j(1+<y,p_j>/c+)p_j, coefficients >= 0 for y in D_{c+}, sum 1 | ok, Y in P |
| 4.3, divergence | DY = T Dpi/c+, 0 <= Dpi <= Id symmetric; tr(T Dpi) >= 0, = 1 inside; \|<Dpi nu,T nu>\| <= 2<x,nu> | ok |
| 4.3, mollification | radius < kappa c/2 keeps the value 1/c+ on D_{(1+kappa/2)c}; P is convex; nu is fixed in the average, so (4.4) can still be used | ok |
| (4.6) | c >= eps sqrt3 eta d^{-2/3}, so 8/(kappa c d) -> 0; E[u<x,nu>] = o(1/d); the error o(1)/c+ is o(1)/a because c >= eps a | ok |
| <b,E Y> | E pi_c(r) = 0, \|T b\| <= C d^{-1/3}, E\|r\| <= c(1+1/(3 eps^2)) | ok, C kappa eps^{-2} d^{-1/3} |
| 4.4 | E[u div_nu Y] >= (theta-o(1))/(sqrt3 sigma_1 (d+1)), divided by d+1 again: order d^{-4/3} | ok |
| minimum | s^2/2+theta/(sqrt3 s): s^3 = theta/sqrt3, value (3/2)(theta/sqrt3)^{2/3} = (9/8)^{1/3}theta^{2/3} | ok |
| order of the limits | eta fixed and small, eps, kappa fixed; d -> oo; then kappa -> 0 for fixed eps; then eps -> 0. No constant C depends on eta, eps, kappa | ok |

The Remarks 1 to 3 are correct (in 3, 5/6 is 0.8333, not 0.8334).

**BO2, Theorem 6, Lemma 1, Lemma 2: VALID.**

## 3. T67, Theorem 6 (b and o relative to the mean width, d = 10, 11)

**Verdict: VALID.** The hand part (6.1, 6.3, 6.4) was derived again line by line and every number in it was recomputed in ball arithmetic (`hand_numbers.py`); the certificate part (6.2) was replaced completely by certificates of my own (other nodes, other rectangles, own linear program) and verified in exact integer and interval arithmetic (`verify_T6.cpp`, Section 5). Two printed numbers (F1, F2), one description (F3) and one sentence of a remark (F4) have to be corrected; none of them changes an estimate that is used later.

**3.1. Section 6.1.**

- *(6.1).* Lemma 4.1 reads d b·u ≤ n h_K(u)+p·u+E_S[((x−p)·ν)(u·ν)]; the last term is e_p·u, so (d b−e_p−p)·u ≤ n h_K(u) for all u. Correct. |e_p| ≤ E_S[(x−p)·ν] = d|K|/S, because (x−p)·ν ≥ 0. Test: 400 random polytopes in ℝ³, all vertices and random points p, no violation.
- *(6.2).* W₀/W₁ = d|K|/S, W_{d−1}/W_d = w̄/2 = γ_dM; the quotients W_{i−1}/W_i increase with i. Correct.
- *The point p̄.* 𝒜 is positive semidefinite, but convexity of F is not needed: at a minimum point p̄ of F on conv{p_j}, (p_j−p̄)·∇F(p̄) ≥ 0. ∇F(p) = d b−a+𝒜p = d b−e_p. Hence p̄·v = min_jτ_j = −t, and 0 ≤ t ≤ 1 since Σλ_jτ_j = 0. This is the decisive idea of the section; it is correct.
- *z ≠ 0.* If z = 0, then ρ = |e_{p̄}|/(d−2) ≤ dQ/(d−2) ≤ 1/(d−2) < 1 (dQ = E_S[h_K(ν)] ≤ 1 because K ⊂ B^d). This contradicts ρ ≥ M > 1.
- *(6.3), (6.4)*: q·v = ((d−2)ζ+t)/n ≤ 1; ρ(d−2) = |z+e_{p̄}|. From 1 < M ≤ ρ ≤ ζ+ϑM one gets M ≤ ζ/(1−ϑ) and ζ > 1−ϑ. Correct.
- *Lemma 6.1.* With q·G = σ(c+m̄/n) and m̄ ≤ β: max(α,c+m̄/n)+(β−m̄)/n ≥ max(α,c+β/n), so the first inequality holds. The decomposition into pairs is the one of [H, Lemma 1.3]; the pairs with m_j = 0 need ϕ(0) ≤ max(α,c+β/n)+(1−1/n)β, which follows from ϕ(0) ≤ c. √(π/2)·E[(G·v)⁺] = ½ gives the term t/(2n). In polar coordinates of (σ, orthogonal component) the factor of the integral is √(π/2)·(1/2π)·√(π/2) = ¼. Correct. The proof uses n only as a parameter; I tested the lemma in the plane with the functions ϕ of my certificates (2·4000 random configurations; no violation).

**3.2. Section 6.2.** If (6.5) holds for c, then for every larger c; ϕ is computed for the lower end ζ₀ of the rectangle and for the interval −t₁ ≤ τ ≤ 1, the term t/(2n) is taken at t₀ and the target at ζ₁ (and at t₀ in the second target). These are the correct ends. The term Cτ is harmless: Σλ_j(J_ϕ(τ_j)−Cτ_j) = Σλ_jJ_ϕ(τ_j), because Σλ_jτ_j = 0. The formula for J_ϕ is correct (J(1) = ½, J(m) = τ/2, J(|m−m_i|) = ½√(1−2m_iτ+m_i²)). The logic of the constructor's program (cells, cell at 0, tails, chords and tangents, covering) was read completely and is correct: the three kinds of tail conditions cover {α ≥ 16 or β ≥ 16}, and the rectangles cover the region. Its arithmetic is double precision with the margin 10⁻⁹, which is not a proof in the strict sense; my run removes this restriction (Section 5: 828 and 182 rectangles, all verified, region covered).

**3.3. Section 6.3 (Lemma 6.2).**

- The quoted facts of [H] are correct: Lemma 1.3 (all four cases of (1.1)), Lemma 1.4 (formula (1.2); quadrature agrees to 6·10⁻¹³), J−1 ≥ sin(χ/2)cos(χ/2)/(1+√2) ≥ .207 sinχ for χ ≤ π/2 (first lines of the proof of 1.5, o(χ) ≥ 0), J−1 ≥ .17sin²χ (ball arithmetic), and Lemma 1.6 with −½(1−|x|).
- S_j ≥ r_j because .207/(2·.1035) = 1; p_j·w ≥ s√(1−r_j²)−r_j ≥ s(1−r_j)−r_j. In the other case both angles lie in [π/2,π/2+φ], because p_j·(−p₀) > 0 and ∠(𝑞̂,−p₀) = φ. Sum: 0 ≥ s−(1+s)Σλ_jS_j. Correct.
- With y = ζ−1 ≤ ε/(d−2) the expression −y−(ε−(d−2)y)/(4n) decreases in y; its value at the end is −ε/(d−2). Correct.
- *Numbers.* (i) φ ≤ .37 is false by a little: at t = .945, d = 10 the bound is .37086. With φ ≤ .38 one still has .17cos²(.38) = .1466 > .1035. (ii) From n|q| ≥ 8.6 one gets only φ ≥ .8837√(2ε), not .885. The true bound n|q| ≥ (d−2)ζ+t ≥ d−2−γ_d+1−ε ≥ 8.741−ε gives φ ≥ .8856√(2ε). Then .1035s/(1+s) ≥ .240ε for ε ≤ .055, more than the .225ε that is needed. See F1, F2.
- ε = 0: the assertion is M ≥ ζ, which holds since ζ ≤ 1 ≤ M. (Division by sin or by |𝑞̂+p₀| does not occur in this case.)

**3.4. Section 6.4.**

- *(1)* If G·e < 0 use the point −e, otherwise K_y: M ≥ ½+½(1−y)+kb̄(y), k = √(π/8)·E|G'|; k = 1.82857 and 1.93281. By (6.3), (6.4), (6.7) M−1 ≤ (ε+dQ)/(d−2) ≤ 2.3dQ/(d−2). Constants .1747+.2735x and .1455+.2587x. ϱ ≤ .5723. Correct.
- *(2)* From S(1−b·e) = ∫_0^2(|∂K^y|−v(y))dy: b·e = 1−∫Φⁿ+Q; the bound for 𝒢 is [H, 2.4] with W = 2. (K reaches the height −1 because p₀ = −e ∈ K; above the top of K, Φ = 1. Both are compatible with the concavity of Φ on [0,2].) Correct.
- *(3)* z·e = d b·e−e_{p̄}·e ≤ d(1−2/d−𝒢+Q)+dQ and (d−2)ζt ≥ (d−2−dQ)(1−ε) give d𝒢 ≤ (d−2)ε+3dQ. With ε ≤ 1.3dQ: 𝒢 ≤ 1.4889ϱ and 1.4700ϱ. Correct.
- *(4)* [H, (2.12)] is applied to a body that begins at y = 1−h, so W = 1+h and W−z = 2−y; this is what the text uses. −p̄·e ≥ t²−(1−t²). h ≥ .843, A ≤ 1.0455, 2ϱ(y)/(2−y) ≤ .9689, ∫σ^{n−1} ≤ .02166 and .00640, 1−fⁿ ≤ .2156ϱ and .0718ϱ, Σf^i ≥ 8.49 and 9.81, 𝒢 ≥ 1.636ϱ and 1.768ϱ. This contradicts (3). Correct.

**3.5. Sharpness.** [H, 2.8] is valid for all d ≥ 3 (circumball of the thin cone, height 1/d of the centroid of the lateral surface). Correct.

**3.6. Remark 6.5.** For d = 9 the linear program does not give (6.6) for all t ≥ .52. With my nodes and a fine grid the excess is positive only for .53 ≤ t ≤ .85 (it is −.0055 at t = .9, ζ = 1+(1−t)/(d−2)). The numbers 1.018 and 1.041 are right (at t = 0). Only the remark is concerned (F4).

## 4. T67, Theorem 7 (thin cones are not optimal for s,g and s,b relative to D and R)

**Verdict: VALID WITH FIXES.** The statement is true and the values are right. One step of the printed proof (diam L = 1) does not follow from the numbers given there; the missing argument is one line (F5).

| step | what I checked | result |
|---|---|---|
| section of K_ε | (1−t)L+tI₀ decreases in t because I₀ ⊂ L; so the fibre over y is a ball of radius εf(y), {f ≥ t} = (1−t)L+tI₀ | ok |
| g(K_ε) | centre of mass for f^k, exactly for every ε | ok |
| c(∂K_ε), k ≥ 2 | density f^{k−1}(1+ε²\|∇f\|²)^{1/2} over int L; the parts over the edges of L that meet I₀ (bottom, sides), where f > 0, have area O(ε^k). f is Lipschitz: \|∇f\| = 1/(h_L(u)−h_{I₀}(u)) at a point with the normal u of the level curve, ≤ 1/(1−2a) = 1.15 for the first body, ≤ 1/(1−a) = 1.16 for the second (grid: 1.08 and 0.60) | ok |
| s, D, R | continuous; s does not depend on the dimension of the space | ok |
| (7.1) | area (1−t)²A+t(1−t)ℓ₀H, moment (1−t)³M+t(1−t)²ℓ₀H²/2; Beta integrals 2, k and 6, 2k over (k+1)(k+2) and (k+1)(k+2)(k+3); compared with a grid computation from the definition of f (5 digits) | ok |
| r_k | the derivative in k has the sign of AH−3M; 3M−AH = 0.4439… and 2.4460… | ok, decreasing to H |
| Steiner point | s = H/2+(1/π)∫arctan R′: I computed s from (1/π)∫h(θ)u(θ)dθ (vertices and arcs separately); the balls agree to 12 digits | ok |
| D: difference | s−½+(1−r_k)/(k+3); positive if r_k ≤ 1 (s > ½), increasing in k as long as r_k > 1, because r_k decreases | ok |
| D: diam L = 1 | a corner and the opposite arc: 1. Two points of opposite arcs: the printed data 2R ≤ .991, H−T < .17 give only √(.991²+.17²) = 1.0055 | the conclusion is true (brute force: .9895), the argument is missing: F5 |
| R: R(L) = 1 | L ⊂ unit disc; the top (0,1) and the two lower corners lie on the circle and 0 is in their convex hull (the corners have the height −.9914) | ok |
| R: difference | s−1+(2−r_k)/(k+3), s > 1, same monotonicity | ok |
| (b) | the density f^{k−1} in dimension d = k+2 is the one for g in dimension d−1, and (d−2)/d = ((d−1)−1)/((d−1)+1); so d ≥ 8 and d ≥ 10 | ok |

Values in ball arithmetic, computed with a separate program (rigorous integration): D, k = 5: s = 0.5621720309…, r₅ = 1.494211…, excess 3.95655…·10⁻⁴; R, k = 7: s = 1.0723445750…, r₇ = 2.706221…, excess 1.722448…·10⁻³.

*Remark after Theorem 7.* The numbers −.014 (d = 6, D) and −.012 (d = 8, R) are the best values of the two-parameter families. With general symmetric planar profiles (36 free nodes) I found −.0109 and −.0107, and .0021 (d = 7), .0029 (d = 9). Bodies of revolution L ⊂ ℝ^m with 3 ≤ m ≤ d instead of m = 2 are worse in all cases d ≤ 8 (D) and d ≤ 10 (R). So my search supports the conjecture; it proves nothing (floating point, special families).

## 5. Independent computations

All programs are in `EX/n121_T67_BO2_audit_code/`. I used no program and no certificate of the constructor.

**5.1. Certificates for (6.6) and for .9 ≤ t ≤ .945 (proof level).** `gen_T6.py` solves one linear program for each rectangle [t₀,t₁]×[ζ₀,ζ₁] and writes integers: ϕ at 114+115 nodes (multiples of 1/1024 between −20 and 20, different on the two half lines; the values are multiples of 2⁻³⁰), and C. `verify_T6.cpp` reads only this file. It checks

- (6.5) on every cell of the grid in exact integer arithmetic (128 bit): the lower bound "values at the vertices minus h²/4-terms" for one of the two branches; cells that meet the line α = c+β/n are divided into 8×4 parts; the cell at 0 and the tails (one or both variables ≥ 20) by polynomial conditions with a rational lower bound for 2√(1−1/n);
- J_ϕ(τ)−Cτ+t₀/(2n) > target for −t₁ ≤ τ ≤ 1 in interval arithmetic (every operation widened by one unit in the last place), chords for positive and tangents for negative jumps, adaptive division of the τ-interval;
- that the rectangles cover {0 ≤ t ≤ .945, 1−ϑ ≤ ζ ≤ 1+(1−t)/(d−2)}, in exact arithmetic, with the first target for t ≤ .9 and the second one for t ≥ .9.

| d | rectangles | not verified | smallest proved excess | region covered |
|---|---|---|---|---|
| 10 | 828 | 0 | 4.3·10⁻⁶ | yes |
| 11 | 182 | 0 | 2.0·10⁻³ | yes |

(The excess is small only because the division stops as soon as the bound is proved. The linear program itself has at the worst place, t ≈ .1, ζ = 1+(1−t)/(d−2), d = 10, a reserve of about .0017 in M; for d = 11 the smallest reserve found on the upper edge is .012.) Certificates: `cert10.txt.gz`, `cert11.txt.gz` (md5 of the unpacked files 21d9e96f6923c49c487f10e05fea36e8, e57aa2ae83c00380e9b48fa2e62c402a). Tests of the verifier: a file with one rectangle removed and a file with one changed coefficient are rejected; for one certificate the bound was compared with quadrature (4·10⁻⁹), with 20001 values of τ and with 4·10⁶ random pairs (α,β); 113 of 114 changes of one value of ϕ by .005 are rejected, and in the remaining case no random pair violates (6.5). A compilation without optimisation gives the same output.

**5.2. Hand part of Theorem 6 (proof level).** `hand_numbers.py`: all constants of 6.3 and 6.4 in ball arithmetic, all inequalities true (with the two corrections F1, F2). `h_lemmas.py`: [H, Lemmas 1.3 to 1.5].

**5.3. Theorem 7 (proof level).** `t7.py` (ball arithmetic), `t7b.py` (tests).

**5.4. Tests, not proofs.** `test_T6.py`: (6.1) for random polytopes, Lemma 6.1 in the plane. `t_bo2.py`: inequality (1.2) of BO2 for 1500 random polygons and polytopes and random C¹ maps Y into P: the difference left−right is ≥ −10⁻¹² (for polygons inscribed in the circle it is 0, as it must be: there u = 0 at the vertices). A first run with 24 quadrature nodes per edge showed −2.4·10⁻³; I isolated the cause (steep Y, too few nodes): with 192 nodes the same case gives −1.4·10⁻¹⁴. Lemma 2 of BO2 for 120 random distributions: max_c[P(z−x₀ ∈ D_c)−c/a] ≥ .033. The expansion 4.1: (1−1/n−c_n)n^{4/3} = 1.0274, 1.0342, 1.0374 for n = 10⁵, 10⁶, 10⁷, limit 1.0400. `conj.py`, `profile.py`: the search described in Section 4. `d9.py`: Remark 6.5.

## 6. Issues and complete fixes

Only F5 is a missing step of a proof. F1 and F2 are wrong or too weak printed numbers; F3, F4, F6, F7, F8 are corrections of wording.

**F1 (T67, 6.3, proof of Lemma 6.2: "S_j≥1 (φ≤.37 and .17cos²(.37)>.1035)").** The bound for φ at t = .945, d = 10 is .37086. *Replace by:* "S_j≥1 (φ≤.38 and .17cos²(.38)>.146>.1035)".

**F2 (T67, 6.3, end of the proof: "n|q|≥(d−2)ζ+t≥8.6; so φ≥.885√(2ε)").** 8.6 gives only .8837. *Replace by:* "n|q| ≥ (d−2)ζ+t ≥ d−2−γ_d+1−ε ≥ 8.741−ε. Since √(1−t²) = √(2ε)·√(1−ε/2) and √(1−ε/2)/(8.741−ε) ≤ .1144+10⁻⁵ for 0≤ε≤.055 (it decreases), the angle between q and v is at most .1145√(2ε); so φ ≥ .885√(2ε)". The next inequality .1035s/(1+s) ≥ .225ε is then true with .240 instead of .225.

**F3 (T67, 6.2, description of the check of (6.5)).** The difference of the two sides is α²+(1−1/n)β² plus a bilinear function (first term of the maximum) or β² plus a bilinear function (second term); the case "α²" does not occur. *Also replace* the last sentence of 6.2 by: "The certificates were found in double precision. An independent set of certificates (828 rectangles for d=10, 182 for d=11) was verified in exact integer and interval arithmetic."

**F4 (T67, 6.5: "d=9: (6.6) is true for t≥.52").** *Replace by:* "d=9: the linear programming bound gives (6.6) only for .53≤t≤.85; for smaller t and for .86≤t≤.9 it is too weak". (Numerical statement.)

**F5 (T67, Section 7, *Diameter*: "all other pairs (two points of the arcs, T≤y≤H, H−T<.17) a smaller one").** The numbers in the text give only 1.0055 for two points of opposite arcs. *Insert:* "On the arcs R′(y)=−y/√(1−y²)≤−T/√(1−T²)<−1.47. Let (x,y) and (−x′,y′) be points of the two arcs, y≤y′, δ=y′−y≤.17. Then x+x′=R(y)+R(y′)≤2R(T)−1.47δ≤.991−1.47δ, and the square of the distance is at most (.991−1.47δ)²+δ². This is a convex function of δ; it is .991² for δ=0 and <.58 for δ=.17. So the distance is ≤.991. Two points of the same arc have a distance <.53, and a point of an arc is not farther from the corner on its own side than from the other corner." With this diam L = 1 is proved.

**F6 (T67, Section 7, "As in the proof of Theorem 4(d)").** There the text says that f is Lipschitz in the examples; for the new bodies nothing is said. *Add:* "Here f is Lipschitz too: at a point of a level curve {f=t} with the outer normal u, |∇f|=1/(h_L(u)−h_{I₀}(u)), and in the interior of L only normals occur for which h_L(u)−h_{I₀}(u) is at least 1−2a (diameter) or 1−a (circumradius)." In 4(d) itself the error O(ε²) should be O(ε), because the parts of ∂K_ε over the edges of L through z, where f>0, have an area of order ε^k; the limit does not change.

**F7 (BO2, Remark 3).** 5/6 = 0.8333…, not 0.8334.

**F8 (BO2, optional).** The proof of Theorem 5 uses only 0 ∈ K ⊂ B(0,1). So it gives more: |b−q| < (d/(d+1))r for every ball B(q,r) ⊃ K with q ∈ K. (Equality would make K a ball of radius r/(d+1) with the centre b and |b−q| = dr/(d+1), and then q ∉ K, because |b−q| > r/(d+1) for d ≥ 2.)

## 7. Consequences for the sheet

**Does it answer the question of the sheet, and what stays open?** *Pair c(∂K), o, mean width:* the sharp constant (d−2)/(2dγ_d) is now proved for all d ≥ 10 (d ≥ 12 before); it is false for d = 3 and open for 4 ≤ d ≤ 9. *Pair c(∂K), o, circumradius:* no exact value, but B_d < d/(d+1) for all d ≥ 2, which is better than both earlier bounds 1−1/(2d) and (d²−d+√(2d))/(d²+1) for every d ≥ 2, and the first two terms after 1 of B_d for d → ∞ are known: B_d = 1−1/d−(9/8)^{1/3}d^{−4/3}+o(d^{−4/3}). Relative to the diameter the Corollary gives (1/√2)(d/(d+1))^{3/2}. The exact values of B_d and of the diameter constant stay open for every d ≥ 3. *Pairs s,c(K) and s,c(∂K), D and R:* Theorem 7 gives no constant; it shows that thin cones are not extremal for d ≥ 7 (s,g; D), d ≥ 9 (s,g; R), d ≥ 8 (s,b; D), d ≥ 10 (s,b; R). The exact constants stay open in all these cases, and the optimality of thin cones for smaller d is a conjecture.

**Novelty and credit (short search, December 30, 2026).** I found no earlier result on these pairs in dimension d ≥ 3. To be cited: Croft–Falconer–Guy, Problem A25 (the question); Minkowski and Radon for |g−o| < (d/(d+1))R; Linhart and Böröczky–Hug (arXiv:1909.00782) for the mean width and the circumradius; Eggleston, Dutkevich, Scott for g, o in the plane; Nazarov–Ryabogin–Yaskin (arXiv:2305.15646) and Myroshnychenko–Ryabogin–Tatarko–Yaskin (arXiv:2611.11635) for the pair c(K), c(∂K). The new points of the two texts are, as far as I can see, the choice of the minimum point p̄ in 6.1 of T67 (one point q ∈ K without a loss of order Q in M), and in BO2 the field u(x)(x−Y(x)) together with Lemma 2.

**Not checked.** Sections 1 to 5 of T67 except Lemma 4.1, the statement of Theorem 4(d) and (4.1); the numerical statement of 6.5 for 4 ≤ d ≤ 9 and the value .3352 there; the sheet. While looking for an arXiv number I saw single bibliography lines of other N121 reports in the folder; I did not read reports on the two audited texts.
