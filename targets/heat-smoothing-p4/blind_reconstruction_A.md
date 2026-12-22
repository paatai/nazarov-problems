Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): `heat-smoothing-p4`, problem N213, p > 2

Statements file: `blind_statements_A.md`, md5 d2b31ac19eb6a55e4fb99e008f38b1e1. Started 22 December 2026, 05:47 PT.
Level 1: the statements file is the only file of the target folder that was opened. `blind_hints_A.md` was **not** opened. The proofs in Sections 2–6 were written down before any source or literature was opened.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (conditional on (1D_p)) | **VALID** (Section 6) |
| Theorem 2, (HS_p) ⟹ (N_p) with c = 5/9, C = 2^{3p−1}(ln 8)/c_0 | **VALID** (Section 5); C = 17/c_0 is enough, for every p |
| Theorem 2, (N_p) ⟹ (HS_p) | **VALID** (Section 5) |
| the equivalence in brackets in (HS_p) | **VALID** (Lemma 6) |
| Proposition 3 | **VALID** (Section 4), exact values 49/15 and 89/27 |
| Proposition 4 (a), (b) | **VALID** (Section 3) |

No correction of a statement is needed.

## 2. Tools

**Conventions.** Two situations are treated together.
*Cube:* the space Ω_n, L := N, S_t := T_{e^{−t}}. *Gauss:* the space (R^m, γ_m), L and S_t as in the statements.
H_j is the span of the w_S with |S| = j, resp. of the h_α with |α| = j; Π_j is the orthogonal projection onto H_j, and V_{≤k} = H_0 + … + H_k. So L = j and S_t = e^{−jt} on H_j. S_t is symmetric and Markov: there is a pair (X_0, X_t) whose law is symmetric under exchange, X_0 has the law of the space, and S_tφ(X_0) = E[φ(X_t) | X_0] for φ in L^1. (Cube: X_t = X_0·ε with independent signs, P(ε_i = 1) = (1 + e^{−t})/2. Gauss: X_t = e^{−t}X_0 + (1 − e^{−2t})^{1/2}Z.) So S_t is a contraction on every L^p. For a real f put

R_p(f) := E M_{p−1}(f) Lf = E |f|^{p−2} f Lf.

Note M_a(M_b(s)) = M_{ab}(s).

**Lemma 1 (two-point inequalities).** Let p > 1 and let s, t be real. Then
(1.1) (4(p−1)/p²)·(M_{p/2}(s) − M_{p/2}(t))² ≤ (M_{p−1}(s) − M_{p−1}(t))(s − t),
(1.2) (M_{p−1}(s) − M_{p−1}(t))(s − t) ≤ 2 (M_{p/2}(s) − M_{p/2}(t))².

*Proof.* Let s > t. As M_β has the derivative β|r|^{β−1}, which is locally integrable for β > 0, the Cauchy–Schwarz inequality gives (M_{p/2}(s) − M_{p/2}(t))² = (p²/4)(∫_t^s |r|^{(p−2)/2} dr)² ≤ (p²/4)(s−t) ∫_t^s |r|^{p−2} dr = (p²/(4(p−1)))(s−t)(M_{p−1}(s) − M_{p−1}(t)). This is (1.1).
(1.2), same signs: we may assume s, t ≥ 0. The left side is s^p + t^p − (s^{p−1}t + st^{p−1}), and s^{p−1}t + st^{p−1} ≥ 2(st)^{p/2}, so it is at most (s^{p/2} − t^{p/2})². Opposite signs: s > 0 > t = −τ. The left side is s^p + τ^p + s^{p−1}τ + sτ^{p−1}. As (s^{p−1} − τ^{p−1})(s − τ) ≥ 0, it is at most 2(s^p + τ^p) ≤ 2(s^{p/2} + τ^{p/2})². ∎

**Lemma 2.** For 0 < β ≤ 1 and real a, b: |M_β(a) − M_β(b)| ≤ 2^{1−β}|a − b|^β.

*Proof.* r ↦ r^β is concave on [0,∞) and 0 at 0. For equal signs, ||a|^β − |b|^β| ≤ ||a| − |b||^β by subadditivity. For opposite signs, |a|^β + |b|^β ≤ 2((|a|+|b|)/2)^β. ∎

**Lemma 3 (M_{2/p} of a function of low degree decays slowly).** Let p > 1, k ≥ 0, let v in V_{≤k} be real, and φ = M_{2/p}(v). Then ||φ||_p^p = ||v||_2², and for t ≥ 0
||S_tφ||_p ≥ (2e^{−kt} − 1) ||φ||_p.

*Proof.* M_{p/2}(φ) = v, so |φ|^p = v². In particular φ is in L^p and M_{p−1}(φ) is in L^{p'}. By exchangeability and (1.2)
E M_{p−1}(φ)(φ − S_tφ) = ½ E (M_{p−1}(φ(X_0)) − M_{p−1}(φ(X_t)))(φ(X_0) − φ(X_t)) ≤ E (v(X_0) − v(X_t))² = 2E v(v − S_tv) = 2Σ_{j≤k}(1 − e^{−jt})||Π_jv||_2² ≤ 2(1 − e^{−kt})||v||_2².
So E M_{p−1}(φ)S_tφ ≥ (2e^{−kt} − 1)||φ||_p^p, and by Hölder the left side is at most ||φ||_p^{p−1}||S_tφ||_p. (φ = 0 is trivial.) ∎

**Lemma 4.** Let v, φ, k, p be as in Lemma 3, let t > 0, and let h in L^p be real with ||S_th||_p ≤ q||h||_p, q ≥ 0. Then
||φ − h||_p ≥ ((2e^{−kt} − 1 − q)/(1 + q)) ||φ||_p.

*Proof.* (2e^{−kt} − 1)||φ||_p ≤ ||S_tφ||_p ≤ ||S_t(φ − h)||_p + ||S_th||_p ≤ ||φ − h||_p + q||h||_p ≤ (1+q)||φ − h||_p + q||φ||_p. ∎

**Lemma 5 (from the distance to the energy).** Let p > 2, and let f be a real function on Ω_n, or a real polynomial on R^m. Let k ≥ 0 be an integer and 0 < c ≤ 1, and suppose that
||M_{2/p}(v) − f||_p ≥ c||v||_2^{2/p} for all real v in V_{≤k}.
Then R_p(f) ≥ (4(p−1)/p²)·κ·(k+1)·||f||_p^p with κ = c^p/(c^p + 2^{p−2}).

*Proof.* Let u = M_{p/2}(f), so f = M_{2/p}(u) and ||u||_2² = ||f||_p^p. First,
(2.1) R_p(f) ≥ (4(p−1)/p²) Σ_j j||Π_ju||_2².
On the cube N = Σ_iD_i, and D_i is an orthogonal projection. So E g D_if = E D_ig D_if = ¼E(g − g(x^{(i)}))(f − f(x^{(i)})). With g = M_{p−1}(f) and (1.1) we get R_p(f) ≥ (4(p−1)/p²)Σ_iE(D_iu)² = (4(p−1)/p²)E uNu. In Gauss space there is equality: this is Proposition 4(b), proved in Section 3, together with E|∇u|² = Σ_jj||Π_ju||_2². The latter holds because u is C^1 and u, ∇u grow at most like polynomials: integration by parts gives E ∂_iu·h_α = (α_i+1)^{1/2}E u h_{α+e_i}, and Parseval gives Σ_iE(∂_iu)² = Σ_α|α|(E u h_α)².
Let v = Σ_{j≤k}Π_ju and w = ||u − v||_2²/||u||_2² (f ≠ 0). By Lemma 2 with β = 2/p, |f − M_{2/p}(v)|^p ≤ 2^{p−2}|u − v|². So the hypothesis gives c^p||v||_2² ≤ 2^{p−2}||u − v||_2², that is, c^p(1 − w) ≤ 2^{p−2}w, or w ≥ κ. Finally Σ_jj||Π_ju||_2² ≥ (k+1)||u − v||_2² ≥ (k+1)κ||f||_p^p. ∎

**Lemma 6 (differential form).** Let p ≥ 2, a ≥ 0, and let V be a finite-dimensional space of real functions on Ω_n, or of real polynomials on R^m, with L V ⊂ V. Then ||S_tf||_p ≤ e^{−at}||f||_p for all f in V, t ≥ 0, if and only if R_p(f) ≥ a||f||_p^p for all f in V.

*Proof.* Let f in V and y(t) = E|S_tf|^p. S_tf stays in V and its coefficients are smooth in t; |r|^p has the continuous derivative pM_{p−1}(r). So y is C^1 (in Gauss space the integrands are bounded by polynomials, locally uniformly in t), and y'(t) = −pR_p(S_tf). If R_p ≥ a||·||_p^p on V, then y' ≤ −pa y, so y(t) ≤ e^{−pat}y(0). Conversely y(t) ≤ e^{−pat}y(0) for t ≥ 0 gives y'(0) ≤ −pa y(0). ∎

For V = T_D on Ω_n this is the equivalence stated in brackets in (HS_p) (ρ = e^{−t}).

**Lemma 7 (sector).** Let p > 2 and let ω_p in (0, π/2) be defined by tan ω_p = 2(p−1)^{1/2}/(p−2); then sin ω_p = 2(p−1)^{1/2}/p. For every complex polynomial g on R and all z with |arg z| ≤ ω_p, ||S_zg||_p ≤ ||g||_p, where S_zh_n = e^{−nz}h_n.

This is contained in the theorem of Stein that the statements allow (with some sector and some bound on closed subsectors, which would be enough). It has a short direct proof, so that theorem is not needed.
*Proof.* Let z = re^{iω}, |ω| ≤ ω_p, G = S_zg. The function ζ ↦ |ζ|^p is C^1 on C, and ∂_rG = −e^{iω}LG. So (d/dr)E|G|^p = −p Re(e^{iω}Q) with Q = E|G|^{p−2}Ḡ LG. The function ψ = |G|^{p−2}Ḡ is C^1, because ζ ↦ |ζ|^{p−2}ζ̄ is C^1 for p > 2, and it grows at most like a polynomial, so Q = E ψ'G'. Where G ≠ 0 write ḠG' = |G|(a + ib) with real a, b. Then ψ'G' = |G|^{p−2}|G'|² + (p−2)|G|^{p−4}Re(ḠG')ḠG' = |G|^{p−2}[(p−1)a² + b² + i(p−2)ab]; where G = 0 both sides are 0. As (p−2)|ab| ≤ ((p−2)/(2(p−1)^{1/2}))((p−1)a² + b²), we get |Im Q| ≤ cot(ω_p) Re Q. So Re(e^{iω}Q) ≥ cos ω Re Q − |sin ω||Im Q| ≥ 0 for |ω| ≤ ω_p, and E|G|^p does not increase along the ray. ∎

## 3. Proposition 4

**(a)** Fix i and write f = a + bx_i, where a, b do not depend on x_i. Then D_if = bx_i, D_i(f²) = 2abx_i, D_i(f³) = (3a²b + b³)x_i. D_i is an orthogonal projection and N = Σ_iD_i (both are clear on the w_S). So
E f³D_if = E D_i(f³)D_if = E(3a²b² + b⁴), E f²D_i(f²) = E(D_i(f²))² = 4E a²b², E(D_if)⁴ = E b⁴, E f²(D_if)² = E(a+bx_i)²b² = E(a²b² + b⁴).
The sum over i gives E f³Nf = (3/4)E f²N(f²) + Σ_iE(D_if)⁴. As a²b² + b⁴ ≤ 3a²b² + b⁴ ≤ 3(a²b² + b⁴), also E f²Γ(f) ≤ E f³Nf ≤ 3E f²Γ(f). ∎
Both constants are sharp: f = x_1 gives equality on the left. For f = 1 + εx_1 the quotient of the last two terms tends to 3 as ε → 0.

**(b)** For p = 2, M_{p−1}(f) = M_{p/2}(f) = f, and the claim is E fLf = E|∇f|². Let p > 2. M_{p−1} and M_{p/2} are C^1 with the derivatives (p−1)|r|^{p−2} and (p/2)|r|^{(p−2)/2}. Gaussian integration by parts (E g Lf = E ∇g·∇f for a polynomial f and a C^1 function g such that g, ∇g grow at most like polynomials) gives E|f|^{p−2}f Lf = (p−1)E|f|^{p−2}|∇f|², and |∇M_{p/2}(f)|² = (p²/4)|f|^{p−2}|∇f|². ∎

## 4. Proposition 3

Let r² = x² + y². As yx² = He_2(x)He_1(y) + y and y³ = He_3(y) + 3y, we have f = 2y − U with U = He_3(y) + He_2(x)He_1(y) = y(r² − 4), which is in H_3. So f is in P_{[1,3]}(R²), and Lf = 2y − 3U = y(14 − 3r²).
In polar coordinates r² = 2τ with τ exponential of mean 1, independent of the angle, and y⁴ = r⁴ sin⁴. The angular factor cancels:
E f³Lf/E f⁴ = E r⁴(6 − r²)³(14 − 3r²)/E r⁴(6 − r²)⁴ = E τ²(3−τ)³(7−3τ)/E τ²(3−τ)⁴.
(3−τ)³(7−3τ) = 189 − 270τ + 144τ² − 34τ³ + 3τ⁴ and (3−τ)⁴ = 81 − 108τ + 54τ² − 12τ³ + τ⁴. With E τ^j = j! the numerator is 378 − 1620 + 3456 − 4080 + 2160 = 294, and the denominator is 162 − 648 + 1296 − 1440 + 720 = 90. The quotient is 294/90 = 49/15.
Let T = X cos θ + Y sin θ and R = −X sin θ + Y cos θ. They are independent and standard, Y = T sin θ + R cos θ, X² + Y² = T² + R². So
E[f | T = t] = E(t sin θ + R cos θ)(6 − t² − R²) = sin θ·t(6 − t² − 1) + cos θ·E R(6 − t² − R²) = sin θ(5t − t³).
g = 5t − t³ = 2He_1 − He_3, so Lg = 2t − 3(t³ − 3t) = 11t − 3t³. With s = t², (5−s)³(11−3s) = 1375 − 1200s + 390s² − 56s³ + 3s⁴ and (5−s)⁴ = 625 − 500s + 150s² − 20s³ + s⁴. The moments E t⁴, …, E t^{12} are 3, 15, 105, 945, 10395. So E g³Lg = 4125 − 18000 + 40950 − 52920 + 31185 = 5340 and E g⁴ = 1875 − 7500 + 15750 − 18900 + 10395 = 1620, quotient 89/27. Finally 89/27 − 49/15 = (445 − 441)/135 = 4/135 > 0. ∎

## 5. Theorem 2

**(HS_p) ⟹ (N_p).** Let (HS_p) hold with c_0. The function w_S with |S| = D = 1 shows c_0 ≤ 1, so C := 2^{3p−1}(ln 8)/c_0 ≥ 1. Let n, k, g ≠ 0 and D ≥ max(1, Ck) be as in (N_p), φ = M_{2/p}(g), so ||φ||_p = ||g||_2^{2/p}.
- D > n: T_D = {0}, and the distance is ||φ||_p.
- k = 0: φ is a constant and E h = 0 for h in T_D, so ||φ − h||_p ≥ |E(φ − h)| = ||φ||_p.
- k ≥ 1, D ≤ n: let e^{−t} = ρ = (8/9)^{1/k}. For h in T_D we can take q = ρ^{c_0D} ≤ (8/9)^{c_0C} in Lemma 4. As 2^{3p−1} > 32, q ≤ (8/9)^{32 ln 8} < 10^{−3}. Lemma 4 gives ||φ − h||_p ≥ ((7/9 − q)/(1 + q))||φ||_p > (3/4)||φ||_p.

So (N_p) holds with these C and c = 3/4, hence also with c = 5/9. ∎
For c = 5/9 one only needs q ≤ 1/7, that is, c_0C ≥ ln 7/ln(9/8) = 16.5…. So C = 17/c_0 is enough for every p > 1. With ρ^k close to 1 one gets every c < 1, with C = C(c)/c_0.

**(N_p) ⟹ (HS_p).** Let f in T_D on Ω_n be real, n ≥ D ≥ 1, and k = ⌊D/C⌋. Then D ≥ max(1, Ck), so by (N_p) f satisfies the hypothesis of Lemma 5 with this k and c. As k + 1 > D/C,
R_p(f) ≥ (4(p−1)/p²)·(κ/C)·D·||f||_p^p.
By Lemma 6 with V = T_D this is (HS_p) with c_0 = 4(p−1)κ/(p²C), κ = c^p/(c^p + 2^{p−2}). ∎

## 6. Theorem 1

Let p > 2. Steps 1–4 are in dimension one and do not use (1D_p). T_p is the constant of the allowed result of Eskenazis and Ivanisvili: d||g||_p ≤ T_p||Lg||_p for every polynomial g on R with E g X^j = 0, j < d. With g = h_d we see T_p ≥ 1.

**Step 1 (decay with a constant).** Let A = pT_p/(2(p−1)^{1/2}). *For every complex polynomial g on R with E gX^j = 0 for j < d, and t > 0, ||S_tg||_p ≤ e^{1 − dt/(eA)}||g||_p.*
z ↦ S_zg is an entire function with values in a finite-dimensional space, and (d/dz)^jS_zg = (−L)^jS_zg. The disc |z − t| ≤ t sin ω_p lies in the sector |arg z| ≤ ω_p. By Cauchy's formula and Lemma 7, ||L^jS_tg||_p ≤ j!(t sin ω_p)^{−j}||g||_p. All polynomials L^iS_tg are orthogonal to the degrees below d. So we can apply the quoted result j times: d^j||S_tg||_p ≤ T_p^j||L^jS_tg||_p. Together ||S_tg||_p ≤ j!(A/(dt))^j||g||_p for every integer j ≥ 0. Take j = ⌊dt/(eA)⌋. As j! ≤ j^j, the factor is at most (jA/(dt))^j ≤ e^{−j} ≤ e^{1 − dt/(eA)} (for j = 0 it is 1).

**Step 2 (distance).** Let C = eA(1 + ln 9)/ln(9/8). *If k ≥ 0, v is a real polynomial on R of degree ≤ k, d ≥ max(1, Ck), and h is a real polynomial on R with E hX^j = 0 for j < d, then ||M_{2/p}(v) − h||_p ≥ (3/5)||v||_2^{2/p}.*
For k = 0 compare expectations, as in Section 5. For k ≥ 1 let t = ln(9/8)/k. By Step 1 we can take q = e^{1 − dt/(eA)} ≤ e^{1 − C ln(9/8)/(eA)} = 1/9 in Lemma 4, and (7/9 − 1/9)/(1 + 1/9) = 3/5.

**Step 3 (energy).** Let g be in P_{[d,D]}(R), real. Lemma 5 with f = g, c = 3/5 and k = ⌊d/C⌋ gives R_p(g) ≥ c_p d||g||_p^p, where c_p = 4(p−1)κ/(p²C) and κ = (3/5)^p/((3/5)^p + 2^{p−2}). This constant depends only on p.

**Step 4.** By Lemma 6 with V = P_{[d,D]}(R): ||S_tg||_p ≤ e^{−c_pdt}||g||_p for all real g in P_{[d,D]}(R), 1 ≤ d ≤ D, t ≥ 0.

**Step 5 (use of (1D_p)).** For t > 0 and m ≥ 1 the supremum over P_{[d,D]}(R^m) is equal to the one over P_{[d,D]}(R), which is at most e^{−c_pdt}. So ||S_tf||_p ≤ e^{−c_pdt}||f||_p for all f in P_{[d,D]}(R^m) and all D ≥ d.

**Step 6 (density).** Let f in L^p(γ_m) be a real tail of level d. Choose polynomials q_i → f in L^p. The projection Π_{<d} onto the degrees below d has finite rank and is bounded on L^p, because |E q h_α| ≤ ||q||_p||h_α||_{p'}. As Π_{<d}f = 0, Π_{<d}q_i → 0, so f_i = q_i − Π_{<d}q_i → f in L^p, and f_i is in some P_{[d,D_i]}(R^m) (or 0). S_t is a contraction, so the inequality of Step 5 passes to the limit. ∎

## 7. Remarks

1. **What is used of (1D_p).** Only the inequality "≤". The constant c_p of Theorem 1 is the constant of the unconditional one-dimensional statement in Step 4.
2. **A factor in front does not matter.** Lemma 4 allows q = Ae^{−c'dt} with any constant A. So Steps 1–4 show: a class of tails that is invariant under L and satisfies d||f||_p ≤ K||Lf||_p satisfies the inequality ||S_tf||_p ≤ e^{−cdt}||f||_p with the constant 1 in front, with c = c(p, K) > 0. The converse follows from f = ∫_0^∞S_tLf dt. So, for each p > 2, (HS_p) is also equivalent to: ||Nf||_p ≥ cD||f||_p for all f in T_D (on the cube use the theorem of Stein in place of Lemma 7). In the same way, in Theorem 1 the hypothesis can be weakened to an inequality with constants, for instance sup over R^m at time t ≤ K·(sup over R at time εt).
