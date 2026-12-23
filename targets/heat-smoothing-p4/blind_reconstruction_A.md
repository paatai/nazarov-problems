Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): `heat-smoothing-p4`, problem N213, p > 2

Statements file: `blind_statements_A.md`, md5 d2b31ac19eb6a55e4fb99e008f38b1e1. Started 22 December 2026, 05:47 PT; first full version (Sections 2–6) 05:53 PT; final version 06:27 PT.
Level 1: the statements file is the only file of the target folder that was opened. `blind_hints_A.md` was **not** opened, for no statement. The proofs of all claims were on file before a source or the literature was opened.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 | **VALID as an implication** (Section 6), **but empty: its hypothesis (1D_p) is false for every p > 2** (Section 7). For p = 4 there is an exact counterexample with d = 4, D = 6, m = 2. Section 8 gives a repaired form that is an equivalence |
| Theorem 2, (HS_p) ⟹ (N_p) with c = 5/9, C = 2^{3p−1}(ln 8)/c_0 | **VALID** (Section 5); C = 17/c_0 is enough, for every p > 2 |
| Theorem 2, (N_p) ⟹ (HS_p) | **VALID** (Section 5) |
| the equivalence in brackets in (HS_p) | **VALID** (Lemma 6) |
| Proposition 3 | **VALID** (Section 4), exact values 49/15 and 89/27 |
| Proposition 4 (a), (b) | **VALID** (Section 3) |

**Correction that the text needs.** The sentence that (1D_p) "is supported by numerical tests for p = 2.5, 3, 4, 6" must go: (1D_p) is false for all these p. In the cases that I tested, the failure is first seen at (d,D) = (2,4) for p = 6, (3,5) for p = 4, (6,8) for p = 3, (10,12) for p = 2.5 and (40,42) for p = 2.2, so tests in small degrees do not show it when p is close to 2.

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
Let t > 0. By exchangeability and (1.1), E M_{p−1}(f)(f − S_tf) = ½E(M_{p−1}(f(X_0)) − M_{p−1}(f(X_t)))(f(X_0) − f(X_t)) ≥ (4(p−1)/p²)·½E(u(X_0) − u(X_t))² = (4(p−1)/p²)E u(u − S_tu) = (4(p−1)/p²)Σ_j(1 − e^{−jt})||Π_ju||_2². Divide by t and let t → 0. On the left (f − S_tf)/t → Lf in L^p, because f lies in a finite-dimensional space that is invariant under L. On the right (1 − e^{−jt})/t increases to j.
Let v = Σ_{j≤k}Π_ju and w = ||u − v||_2²/||u||_2² (f ≠ 0). By Lemma 2 with β = 2/p, |f − M_{2/p}(v)|^p ≤ 2^{p−2}|u − v|². So the hypothesis gives c^p||v||_2² ≤ 2^{p−2}||u − v||_2², that is, c^p(1 − w) ≤ 2^{p−2}w, or w ≥ κ. Finally Σ_jj||Π_ju||_2² ≥ (k+1)||u − v||_2² ≥ (k+1)κ||f||_p^p. ∎

**Lemma 6 (differential form).** Let p ≥ 2, a ≥ 0, and let V be a finite-dimensional space of real functions on Ω_n, or of real polynomials on R^m, with L V ⊂ V. Then ||S_tf||_p ≤ e^{−at}||f||_p for all f in V, t ≥ 0, if and only if R_p(f) ≥ a||f||_p^p for all f in V.

*Proof.* Let f in V and y(t) = E|S_tf|^p. S_tf stays in V and its coefficients are smooth in t; |r|^p has the continuous derivative pM_{p−1}(r). So y is C^1 (in Gauss space the integrands are bounded by polynomials, locally uniformly in t), and y'(t) = −pR_p(S_tf). If R_p ≥ a||·||_p^p on V, then y' ≤ −pa y, so y(t) ≤ e^{−pat}y(0). Conversely y(t) ≤ e^{−pat}y(0) for t ≥ 0 gives y'(0) ≤ −pa y(0). ∎

For V = T_D on Ω_n this is the equivalence stated in brackets in (HS_p) (ρ = e^{−t}).

**Lemma 7 (sector).** Let p > 2 and let ω_p in (0, π/2) be defined by tan ω_p = 2(p−1)^{1/2}/(p−2); then sin ω_p = 2(p−1)^{1/2}/p. Let S_z = e^{−jz} on H_j. For every complex function f on Ω_n, or complex polynomial f on R^m, and |arg z| ≤ ω_p: ||S_zf||_p ≤ ||f||_p.

(The statements allow a theorem of Stein that contains such a bound. This short direct proof makes it unnecessary.)
*Proof.* ψ(ζ) = |ζ|^{p−2}ζ̄ is C^1 on C = R², because p > 2. For ζ, η in C let q(ζ,η) = Dψ(ζ)[η]·η = |ζ|^{p−2}|η|² + (p−2)|ζ|^{p−4}Re(ζ̄η)ζ̄η (= 0 for ζ = 0). With ζ̄η = |ζ|(a + ib), q = |ζ|^{p−2}[(p−1)a² + b² + i(p−2)ab]. As (p−2)|ab| ≤ ((p−2)/(2(p−1)^{1/2}))((p−1)a² + b²), q lies in the closed convex cone Λ = {|Im| ≤ cot(ω_p) Re}.
Let Q(f) = E ψ(f)Lf. In Gauss space Q(f) = Σ_iE ∂_iψ(f)∂_if = Σ_iE q(f, ∂_if) is in Λ. On the cube put η_i = f(x) − f(x^{(i)}); then Q(f) = ¼Σ_iE(ψ(f(x)) − ψ(f(x^{(i)})))η_i = ¼Σ_iE∫_0^1 q(f(x^{(i)}) + rη_i, η_i)dr is in Λ, too.
Let z = re^{iω}, |ω| ≤ ω_p. As ∂_rS_zf = −e^{iω}LS_zf, (d/dr)E|S_zf|^p = −p Re(e^{iω}Q(S_zf)), and Re(e^{iω}Q) ≥ cos ω Re Q − |sin ω||Im Q| ≥ 0. So E|S_zf|^p does not increase along the ray. ∎

## 3. Proposition 4

**(a)** Fix i and write f = a + bx_i, where a, b do not depend on x_i. Then D_if = bx_i, D_i(f²) = 2abx_i, D_i(f³) = (3a²b + b³)x_i. D_i is an orthogonal projection and N = Σ_iD_i (both are clear on the w_S). So
E f³D_if = E D_i(f³)D_if = E(3a²b² + b⁴), E f²D_i(f²) = E(D_i(f²))² = 4E a²b², E(D_if)⁴ = E b⁴, E f²(D_if)² = E(a+bx_i)²b² = E(a²b² + b⁴).
The sum over i gives E f³Nf = (3/4)E f²N(f²) + Σ_iE(D_if)⁴. As a²b² + b⁴ ≤ 3a²b² + b⁴ ≤ 3(a²b² + b⁴), also E f²Γ(f) ≤ E f³Nf ≤ 3E f²Γ(f). ∎
Both constants are sharp: f = x_1 gives equality on the left, and for f = 1 + εx_1 the quotient E f³Nf/E f²Γ(f) = (3 + ε²)/(1 + ε²) tends to 3.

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
For c = 5/9 one only needs q ≤ 1/7, that is, c_0C ≥ ln 7/ln(9/8) = 16.5…. So C = 17/c_0 is enough for every p > 2. With ρ^k close to 1 one gets every c < 1, with C = C(c)/c_0.

**(N_p) ⟹ (HS_p).** Let f in T_D on Ω_n be real, n ≥ D ≥ 1, and k = ⌊D/C⌋. Then D ≥ max(1, Ck), so by (N_p) f satisfies the hypothesis of Lemma 5 with this k and c. As k + 1 > D/C,
R_p(f) ≥ (4(p−1)/p²)·(κ/C)·D·||f||_p^p.
By Lemma 6 with V = T_D this is (HS_p) with c_0 = 4(p−1)κ/(p²C), κ = c^p/(c^p + 2^{p−2}). ∎

## 6. Theorem 1 (the implication)

**Proposition 8 (a constant in front does not matter).** Let p > 2, d ≥ 1, and let V be a finite-dimensional space of real functions on Ω_n, or of real polynomials on R^m, with LV ⊂ V and Π_jV = 0 for j < d. Consider for f in V, t ≥ 0:
(i) ||S_tf||_p ≤ e^{−cdt}||f||_p; (ii) ||S_tf||_p ≤ B e^{−cdt}||f||_p; (iii) d||f||_p ≤ K||Lf||_p.
Then (ii) with (B, c) implies (iii) with K = B/c; (iii) with K implies (i) with some c = c(p, K) > 0; and (ii) with (B, c) implies (i) with some c' = c'(p, B, c) > 0. The new constants depend on nothing else.

*Proof.* (ii) ⟹ (iii): f = ∫_0^∞S_tLf dt, because L is invertible on V, and Lf is in V.
(iii) ⟹ (ii): Let A = pK/(2(p−1)^{1/2}) (K ≥ 1 if V contains an eigenfunction of L with eigenvalue d; we may always enlarge K to be ≥ 1). For f in V, z ↦ S_zf is entire with values in a finite-dimensional space, and (d/dz)^jS_zf = (−L)^jS_zf. The disc |z − t| ≤ t sin ω_p lies in the sector of Lemma 7. By Cauchy's formula ||L^jS_tf||_p ≤ j!(t sin ω_p)^{−j}||f||_p. All L^iS_tf are in V, so (iii), used j times, gives d^j||S_tf||_p ≤ K^j||L^jS_tf||_p. Together ||S_tf||_p ≤ j!(A/(dt))^j||f||_p for every integer j ≥ 0. Take j = ⌊dt/(eA)⌋. As j! ≤ j^j, the factor is at most (jA/(dt))^j ≤ e^{−j} ≤ e^{1 − dt/(eA)} (for j = 0 it is 1). So (ii) holds with B = e and c = 1/(eA).
(ii) ⟹ (i): Let C = (1/c)·ln(9B)/ln(9/8), where we may assume B ≥ 1, c ≤ 1. *Claim:* if k ≥ 0, v in V_{≤k} is real, d ≥ Ck and h is in V, then ||M_{2/p}(v) − h||_p ≥ (3/5)||v||_2^{2/p}. For k = 0 compare expectations, as in Section 5. For k ≥ 1 let t = ln(9/8)/k; by (ii) we can take q = Be^{−cdt} ≤ Be^{−cC ln(9/8)} = 1/9 in Lemma 4, and (7/9 − 1/9)/(1 + 1/9) = 3/5. Now let f be in V and k = ⌊d/C⌋. By the claim and Lemma 5 with 3/5 for c, R_p(f) ≥ (4(p−1)/p²)κ(k+1)||f||_p^p ≥ c'd||f||_p^p with c' = 4(p−1)κ/(p²C), κ = (3/5)^p/((3/5)^p + 2^{p−2}). Lemma 6 gives (i). ∎

**Proposition 9 (dimension one, unconditional).** Let p > 2. There is c_p > 0, depending only on p, with ||S_tg||_p ≤ e^{−c_pdt}||g||_p for all t ≥ 0, d ≥ 1 and all g in P_{[d,D]}(R), D ≥ d.

*Proof.* The allowed result of Eskenazis and Ivanisvili (Corollary 2) is (iii) for V = P_{[d,D]}(R), with K = T_p. Use (iii) ⟹ (i). ∎

**Proof of Theorem 1.** Let (1D_p) hold. For t > 0 and m ≥ 1 the supremum over P_{[d,D]}(R^m) is equal to the one over P_{[d,D]}(R), which is at most e^{−c_pdt} by Proposition 9. So ||S_tf||_p ≤ e^{−c_pdt}||f||_p for all f in P_{[d,D]}(R^m) and all D ≥ d.
Let now f in L^p(γ_m) be a real tail of level d. Choose polynomials q_i → f in L^p. The projection Π_{<d} onto the degrees below d has finite rank and is bounded on L^p, because |E q h_α| ≤ ||q||_p||h_α||_{p'}. As Π_{<d}f = 0, Π_{<d}q_i → 0, so f_i = q_i − Π_{<d}q_i → f in L^p, and f_i is in some P_{[d,D_i]}(R^m) (or 0). S_t is a contraction, so the inequality passes to the limit. ∎

## 7. The hypothesis (1D_p) is false for every p > 2

### 7.1 An exact example: p = 4, d = 4, D = 6, m = 2

For s = |x|²/2, x in R², s is exponential with mean 1, and the Laguerre polynomial L_n(s) is in H_{2n}(R²).

*Large t.* On the finite-dimensional space P_{[d,D]}(R^m), e^{dt}S_t → Π_d as t → ∞. So (1D_p) implies K_m = K_1, where K_m := sup ||Π_df||_p/||f||_p over 0 ≠ f in P_{[d,D]}(R^m).
On R² take f = P_2(s) − (3/25)P_3(s) with P_2 = s² − 4s + 2, P_3 = s³ − 9s² + 18s − 6. The moments E P_2^{4−j}P_3^j, j = 0,…,4, are 4752, 27072, 202320, 1780704, 17927568, and so
E f⁴/E P_2⁴ = 585144/4296875 = 0.13618….
On R let f = c_0He_4 + c_1He_5 + c_2He_6, c_0 ≠ 0. The even part of f has a norm that is not larger, so we may take c_1 = 0. The moments E He_4^{4−j}He_6^j are 368064, 3939840, 55969920, 942451200, 18231609600, and the quartic polynomial E(He_4 + bHe_6)⁴ − 0.142·E He_4⁴ in b is positive at b = 0 and has no real root (Sturm sequence in rational arithmetic). So K_1^{−4} > 0.142 > K_2^{−4}, and K_2 > K_1. Hence for p = 4, d = 4, D = 6 the supremum in R² is larger than the one in R for all large t.

*Small t.* By Lemma 6, (1D_p) also implies that inf R_p(f)/||f||_p^p over P_{[d,D]}(R^m) does not depend on m. For the radial function f = L_2(s) + (6/25)L_3(s) on R² the quotient is 8728812/2564777 = 3.40334…. For g = uHe_4 + vHe_5 + wHe_6 one finds E g³Lg − 3.41·E g⁴ = A(u,w) + v²B(u,w) + 106535088·v⁴ with a quartic form A and a quadratic form B with rational coefficients, both positive definite (Sturm sequence; discriminant). So the infimum on R is larger than 3.41, and the supremum in R² is larger than the one in R for all small t > 0, too.

`code_blind_A/refute_1D4.py` does these computations with integers and rational numbers only.

### 7.2 All p > 2

For α > −1 let ν_α be the probability measure s^αe^{−s}ds/Γ(α+1) on (0,∞), P_n = P_n^{(α)} the monic polynomials orthogonal for ν_α (P_n = (−1)^nn!L_n^{(α)}), and
δ_α(n) := min_{a real} ||P_n − aP_{n+1}||_{L^p(ν_α)}/||P_n||_{L^p(ν_α)}.

**Lemma 10.** If (1D_p) holds, then δ_{m/2−1}(n) ≥ δ_{−1/2}(n) for all m, n ≥ 1.

*Proof.* Let d = 2n, D = 2n+2. If x has the law γ_m, then |x|²/2 has the law ν_α with α = m/2 − 1, and L F(|x|²/2) = −2[sF'' + (α+1−s)F'](|x|²/2). So P_n^{(α)}(|x|²/2) is in H_{2n}(R^m). With f = (P_n − aP_{n+1})(|x|²/2) we get K_m ≥ 1/δ_{m/2−1}(n). For m = 1, P_n^{(−1/2)}(x²/2) is a multiple of h_{2n}. If f = c_0h_{2n} + c_1h_{2n+1} + c_2h_{2n+2} and c_0 ≠ 0, then the even part of f has a norm that is not larger, so ||f||_p ≥ |c_0|·||h_{2n}||_p·δ_{−1/2}(n), and K_1 = 1/δ_{−1/2}(n). As in 7.1, (1D_p) gives K_m = K_1. ∎

**Theorem 11.** Let p > 2. There are θ > 0 and n_0 such that for all n ≥ n_0 and m = ⌊2θn⌋ + 2 one has δ_{m/2−1}(n) < δ_{−1/2}(n). So (1D_p) is false (with d = 2n, D = 2n+2, for all large t).

*Proof.* Let α_n be either −1/2 for all n (then θ := 0), or α_n ≥ 0 with α_n/n → θ ≥ 0. Put c = 1 + θ, u_± = (c^{1/2} ± 1)² = 1 + c ± 2c^{1/2}, P_n = P_n^{(α_n)}, P_{n+1} = P_{n+1}^{(α_n)}, and ξ for a standard Gaussian variable.

*(a) Zeros.* The zeros s_i of P_n are positive. They are the eigenvalues of the Jacobi matrix with the diagonal 2k+α_n+1 (0 ≤ k < n) and the off-diagonal entries (k(k+α_n))^{1/2} (1 ≤ k < n), so they are at most nb_n with b_n → u_+ (row sums).

*(b) Logarithmic derivative.* V_n(u) := P_n'(nu)/P_n(nu) = (1/n)Σ_i(u − s_i/n)^{−1}. Laguerre's equation sP_n'' + (α_n+1−s)P_n' + nP_n = 0 gives u(V_n² + V_n'/n) + ((α_n+1)/n − u)V_n + 1 = 0. The V_n are locally bounded on C∖[0,u_+] for large n, and uV_n(u) → 1 as u → ∞, uniformly in n. So every limit function V satisfies uV² + (θ−u)V + 1 = 0 and uV → 1 at ∞. The discriminant is (u−u_+)(u−u_−), so V is unique, and V_n → V locally uniformly on C∖[0,u_+], with all derivatives. For real u > u_+ let w = w(u) > c^{1/2} be the solution of u = 1 + c + w + c/w. Then V = (1 + c/w)/u and w' = w²/(w² − c) > 0.

*(c) Quotient.* From P_{n+1} = (s − 2n − α_n − 1)P_n − n(n+α_n)P_{n−1} and sP_n' = nP_n + n(n+α_n)P_{n−1} we get
W_n(u) := P_{n+1}(nu)/(nP_n(nu)) = u(1 − V_n(u)) − 1 − (α_n+1)/n → u(1−V) − c = w(u), with all derivatives, locally uniformly on (u_+,∞).

*(d) The weight.* Let Φ_n(u) = (1/n)ln(P_n(nu)^p n^{−np}u^{α_n}e^{−nu}) for u > b_n. Then Φ_n' = pV_n + α_n/(nu) − 1 → Φ' := pV + θ/u − 1 = [(p−2) + (p−1)c/w − w]/u. So Φ' is positive for w < w_* and negative for w > w_*, where w_* is the positive root of w² − (p−2)w − (p−1)c = 0; as p > 2, w_* > c^{1/2}. Hence Φ has exactly one critical point u_* in (u_+,∞), its maximum, and Φ''(u_*) = −(w² + (p−1)c)/(u(w² − c)) at w = w_*, u = u_*. Moreover Φ_n is concave for u > b_n: V_n' = −(1/n)Σ(u − s_i/n)^{−2} ≤ −1/u², so Φ_n'' ≤ −p/u² + 1/(2nu²) < 0 (the last term only for α_n = −1/2).

*(e) Laplace's method.* Fix b in (u_+, u_*). Let μ_n be the probability measure on [b,∞) with a density proportional to e^{nΦ_n(u)}; it is the image of |P_n|^pν_{α_n}, restricted to s ≥ nb and normalized. Let u_n be the maximum point of Φ_n on [b,∞), so u_n → u_*. For u = u_n + y/n^{1/2} the exponent n(Φ_n(u) − Φ_n(u_n)) tends to Φ''(u_*)y²/2, locally uniformly in y, and by concavity it is at most −κ|y| for |y| ≥ 1, with κ > 0 independent of n. So under μ_n the variable y converges to |Φ''(u_*)|^{−1/2}ξ, with all moments. By (c), and as 0 < W_n(u) ≤ C(1+u) on [b,∞), Z_n := n^{1/2}(W_n(u)/W_n(u_n) − 1) converges in law to e^{1/2}ξ, and ||κ_n + Z_n(1 + κ_n/n^{1/2})||_{L^p(μ_n)} → ||κ + e^{1/2}ξ||_p if κ_n → κ. Here
e = e_p(θ) = (w'/w)²/|Φ''| at u_* = u w²/((w² − c)(w² + (p−1)c)) with w = w_*, u = 1 + c + w + c/w.

*(f) The rest of the integral.* *There is θ_0 > 0 such that for 0 ≤ θ ≤ θ_0 one can choose b in (u_+,u_*) and η > 0 with ∫_0^{nb}(|P_n|^p + n^{−p}|P_{n+1}|^p)dν_{α_n} ≤ e^{−ηn}∫_{nb}^∞|P_n|^pdν_{α_n} for large n.* For α ≥ 0, |P_n(s)| ≤ |P_n(0)|e^{s/2} on (0,∞), and |P_n(0)| = Γ(n+α+1)/Γ(α+1); for α = −1/2, P_n(x²/2) = 2^{−n}He_{2n}(x) and |He_{2n}(x)| ≤ ((2n)!)^{1/2}e^{x²/4}, so |P_n(s)| ≤ 2^{−n}((2n)!)^{1/2}e^{s/2} ≤ n!·e^{s/2} (classical inequalities for Laguerre and Hermite functions, DLMF 18.14.8 and 18.14.9). So on s = nu ≤ nb, up to o(1),
(1/n)ln(|P_n|^p n^{−np}u^{α_n}e^{−nu}) ≤ p(−1 + h(θ)) + (p/2 − 1)b + θ ln b =: B(θ,b), h(θ) = (1+θ)ln(1+θ) − θ ln θ, h(0) = 0
(for α = −1/2 the factor u^{−1/2} is integrable at 0), and the same holds for P_{n+1}/n. On the other side (1/n)ln∫_b^∞e^{nΦ_n}du → Φ̂_θ(u_*), where Φ̂_θ = pU + θ ln u − u and U(u) = lim(1/n)ln(n^{−n}P_n(nu)) = ln u − ∫_u^∞(V(t) − 1/t)dt. Let θ = 0. In terms of w: V = 1/(1+w), u = (1+w)²/w, U = ln w + 1/w, so U = 1 at u = 4 = u_+, and Φ̂_0(4) = p − 4 = B(0,4). As Φ̂_0 increases strictly on [4,u_*], Φ̂_0(u_*) > B(0,4). Both sides depend continuously on (θ,b), so for small θ and b close to u_+ we have Φ̂_θ(u_*) > B(θ,b).

*(g) Limits.* *Lower bound, α_n = −1/2.* By (f), ∫_{nb}^∞|P_n|^pdν = (1 − o(1))||P_n||_p^p. For real a, ||P_n − aP_{n+1}||_p^p ≥ ∫_{nb}^∞|P_n|^p|1 − aP_{n+1}/P_n|^pdν = ||1 − anW_n||_{L^p(μ_n)}^p·∫_{nb}^∞|P_n|^pdν. Write anW_n(u_n) = 1 + κ/n^{1/2}. Then n^{1/2}||1 − anW_n||_{L^p(μ_n)} = ||κ + Z_n(1 + κ/n^{1/2})||_{L^p(μ_n)}. For the optimal a the numbers κ stay bounded, so by (e) liminf n^{1/2}δ_{−1/2}(n) ≥ min_κ||κ + e_p(0)^{1/2}ξ||_p = e_p(0)^{1/2}||ξ||_p (convex and even in κ).
*Upper bound, α_n/n → θ in (0,θ_0].* With a = 1/(nW_n(u_n)), that is κ = 0, and (f) for the integral over (0,nb), limsup n^{1/2}δ_{α_n}(n) ≤ e_p(θ)^{1/2}||ξ||_p.

*(h) Comparison.* For θ = 0: c = 1, w_* = p − 1, u_* = p²/(p−1), e_p(0) = 1/(p−2). Differentiate at θ = 0: from w² − (p−2)w − (p−1)c = 0, dw/dθ = (p−1)/p, and then du/dθ = 1 + (p−1)/p + 1/p = 2. So
d(ln e_p)/dθ at 0 = 2/p + 2(p−1)/p² − (2p−1)/p² − (3p−2)/p² = −(p−1)/p² < 0.
Hence e_p(θ) < e_p(0) for some θ in (0,θ_0]. Take m = ⌊2θn⌋ + 2, α_n = m/2 − 1 = ⌊2θn⌋/2 ≥ 0. By (g), δ_{m/2−1}(n) < δ_{−1/2}(n) for large n, and by Lemma 10 (1D_p) is false. ∎

**Numerical check of Theorem 11** (`code_blind_A/limits_1Dp.py`): n^{1/2}δ_{−1/2}(n) at n = 160 is 2.3198, 1.5440, 1.1702, 0.93054, 0.78467 for p = 2.2, 2.5, 3, 4, 6; the limits (p−2)^{−1/2}||ξ||_p are 2.3163, 1.5379, 1.1686, 0.93060, 0.78521. For α = n/2 (θ = 1/2): 2.2132, 1.4745, 1.1203, 0.89569, 0.76168; the limits e_p(1/2)^{1/2}||ξ||_p are 2.2081, 1.4679, 1.1184, 0.89570, 0.76223.

## 8. What remains of Theorem 1

(1D_p) asks for equality with the same t. An inequality with a slower time is enough, and then the theorem has a content and a converse.

**Theorem 1′.** For every p > 2 the following are equivalent.
(a) There is c > 0 with ||S_tf||_p ≤ e^{−cdt}||f||_p for all m, d ≥ 1, t ≥ 0 and all real Gaussian tails f of level d on R^m.
(b) There is ε > 0 such that for all m ≥ 1, 1 ≤ d ≤ D, t > 0
sup{||S_tf||_p/||f||_p : 0 ≠ f in P_{[d,D]}(R^m)} ≤ sup{||S_{εt}f||_p/||f||_p : 0 ≠ f in P_{[d,D]}(R)}.
(c) There is K with d||f||_p ≤ K||Lf||_p for all m, d ≥ 1 and all real polynomials f on R^m that are orthogonal to the degrees below d.

*Proof.* (b) ⟹ (a): Proposition 9 and the density argument of Section 6. (a) ⟹ (b): let ε = min(c, 1); the supremum on the right is at least e^{−εdt} (f = h_d). (a) ⟺ (c): Proposition 8 for V = P_{[d,D]}(R^m), and density. ∎

So Theorem 1 does not reduce the dimension-free question to a hypothesis that could be true, and the weaker hypothesis (b) is equivalent to the question itself. What is unconditional is Proposition 9 (dimension one).
On the cube Proposition 8 gives in the same way: for p > 2, (HS_p), (HS_p) with a constant factor in front, and "D||f||_p ≤ K||Nf||_p for all n ≥ D ≥ 1 and f in T_D" are equivalent, and by Theorem 2 they are equivalent to (N_p).

## 9. Further checks

1. *Degenerate cases.* Theorem 2: D > n and k = 0 are treated; C ≥ 1 because c_0 ≤ 1. Theorem 1: t = 0 is trivial; d = D is exact (eigenspaces). Lemma 5 with k = 0 only needs d ≥ 1. All claims at p → 2 are consistent (R_2(f) = E fLf ≥ d||f||_2²).
2. *Exact arithmetic* (`exact_checks.py`): Proposition 3; Proposition 4(a) for 200 random functions on Ω_1, …, Ω_5; Proposition 4(b) for p = 4, 6 and random polynomials in 1–3 variables; Lemmas 1 and 2 on 10^6 random pairs.
3. *Search* (`test_1D.py`, exact quadrature, local optimization): for p = 4 and D ≤ 7, and p = 6 and D ≤ 5, the values in R² and R agree to 6 digits, except p = 4: (d,D) = (3,5), (3,6), (4,6), (4,7), (5,7); p = 6: (2,4), (2,5), (3,5). In these cases the supremum in R² is strictly larger, for small t, for t = 0.2 and for t = 1. In R³ (p = 4, D ≤ 4) no difference was seen.
4. For d = 1, D = ∞ and small t there should be no failure: Ehrhard's symmetrization keeps the law of u and does not increase E|∇u|², so the infimum of E|∇u|²/E u² under E M_{2/p}(u) = 0 is the same as on the line. This agrees with the search. It is not used above.
5. *The range 1 < p < 2.* The statements say that (1D_p) must fail there, because the conclusion of Theorem 1 is false. This needs the implication of Theorem 1 for 1 < p < 2, which also holds. Lemmas 1, 3, 4, 6 and (2.1) are valid for p > 1. Lemma 7 follows for p < 2 by duality. In Lemma 5 one uses |M_{2/p}(a) − M_{2/p}(b)| ≤ (2/p)|a−b|(|a|+|b|)^{(2−p)/p} and Hölder's inequality: c^p(1 − w) ≤ (2/p)^p·2^{2−p}·w^{p/2}, so again w ≥ κ(p,c) > 0. So Propositions 8 and 9 hold for all 1 < p < ∞.

## 10. Sources and literature (opened after the proofs were on file)

**Black boxes used.**
- A. Eskenazis, P. Ivanisvili, arXiv:2011.01359v2, Corollary 2, read in the source: for 1 < p < ∞ there are S_p, T_p < ∞ with d||f||_p ≤ T_p||Lf||_p in L^p(γ_1) for all f in P^{≥d} (finite sums of complex multiples of Hermite polynomials of degrees ≥ d) and all d ≥ 1. This is what the statements file says. It is used only in Proposition 9, for p > 2 and real polynomials.
- The theorem of Stein is not used (Lemma 7).
- For Theorem 11 only: DLMF 18.14.8 (e^{−x/2}|L_n^{(α)}(x)| ≤ L_n^{(α)}(0), x ≥ 0, α ≥ 0) and 18.14.9 ((2^nn!)^{−1/2}e^{−x²/2}|H_n(x)| ≤ 1), both read there; Laguerre's equation, the recurrence and the derivative formula.

**Related work found.** M. Mendel and A. Naor (*Nonlinear spectral calculus and super-expanders*, Publ. Math. IHES 119 (2014), 1–95; quoted through the papers below) asked for the dimension-free inequality on the cube. The literature has it in two forms: with a constant factor in front (Eskenazis–Ivanisvili, *Polynomial inequalities on the Hamming cube*, arXiv:1902.02406, (16)) and without (S. Heilman, E. Mossel, K. Oleszkiewicz, *Strong contraction and influences in tail spaces*, arXiv:1406.7855, Conjecture 1.1, with a proof for D = 1). The equivalence of the two forms, and with ||Nf||_p ≥ cD||f||_p (Proposition 8), is not stated in the papers that I opened. The energy form of the inequality is standard (Heilman–Mossel–Oleszkiewicz, Theorem 1.6, for D = 1). A. Eskenazis and H. Zhang (arXiv:2311.09021) study the L^p distance of polynomials of low degree from tail spaces; (N_p) is about M_{2/p} of such polynomials, and I did not find it.
**Verdict on the literature.** I found none of Theorem 1, Theorem 2, Propositions 3, 4(a), 9 and Theorem 11. Proposition 4(b) and (1.1) are well known (Stroock–Varopoulos inequality). The search was short: arXiv queries between 06:23 and 06:26 PT (heat smoothing, tail spaces, hypercube, reverse Bernstein, Ornstein–Uhlenbeck, Laguerre L^p asymptotics) and four papers. I did not look for the note of 18 November 2026 that the statements mention.

## 11. Disclosures

- No other file of the target folder, no other target on N213 and no problem sheet was opened or searched. No result from a copy of this repository appeared.
- No git command was used. One CPU process at a time.
- `code_blind_A/`: `exact_checks.py`, `refute_1D4.py` (exact), `test_1D.py`, `limits_1Dp.py` (numerical), each with its output as `.txt`. The proofs do not use the numerical files. Section 7.1 uses the exact arithmetic of `refute_1D4.py`; Theorem 11 does not.
