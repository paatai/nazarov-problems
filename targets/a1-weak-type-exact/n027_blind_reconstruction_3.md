Curated by Paata Ivanisvili

# N027 — blind reconstruction 3: the recursion statements R1–R6

Started 2026-12-29 20:51 PST (Pacific). Level 1 (no hints). Input: blind_inputs/n027_blind_statements_recursion.md (md5 23989c8b…) and the setting of
blind_inputs/n027_blind_statements.md (md5 8353de27…). Not opened: targets/a1-weak-type-exact/, n027_audit_*, n027_blind_reconstruction_*.

## Status table (updated after every step)

| Statement | Status |
|---|---|
| R1 | PROVED as formulated |
| R2 | PROVED as formulated (second estimate even: -h(Q-1)/4 <= U-min <= hQ(s-1), h = 1/K) |
| R3 | PROVED as formulated |
| R4 | PROVED as formulated |
| R5 | PROVED as formulated |
| R6 | PROVED as formulated |

## 0. Basic facts (B1)-(B6) that are used, with short proofs
λ = 2^{-d}, g = U(·,Q), G = g/Q, e_ε = (-(1+ε), 1-ε). A vector (da,db) is admissible iff it is a real multiple of some e_ε with |ε| <= 1 (resp. ε = ±1);
0 is admissible. A configuration on a cube: step functions φ, ω > 0, multipliers, [ω] <= Q; its data (P,w,m) = ((a,b),⟨ω⟩,min ω), its value
v = E[ω1_{ψ>=0}] - E[|φ|ω] <= w. V(P,w,m) = sup v = mU(P,w/m). U is symmetric in a, b (φ -> -φ, ε -> -ε).
**(B1) Splitting.** If the children have data (P_i,w_i,m_i), then P_i-P = (x_i-x)e_ε with one ε, w = avg w_i <= Qm, m = min m_i, v = avg v_i, and every such choice
of configurations on the children is allowed. So V(P,w,m) >= avg V(P_i,w_i,m_i). One child "+", the others equal ("-"): if P = λP₊+(1-λ)P₋, P₊-P₋ admissible,
λw₊+(1-λ)w₋ = Q, 1 <= w₋ <= Q (so w₊ >= Q), w₊/Q <= m₊ <= w₊, then U(P,Q) >= λm₊U(P₊,w₊/m₊)+(1-λ)U(P₋,w₋).   (S)
**(B2) Boundary values.** U(z,s) <= s-|x| (E|φ|ω >= E|φ| >= |x|), with equality if min(a,b) = -y-|x| <= 0: let x >= 0, J a subcube of measure t = λ^k,
φ = (x/t)1_J, all ε = -1, so ψ = y+x-φ >= 0 off J; ω = 1 on J, ω = (s-t)/(1-t) off J; averages over cubes ⊃ J are <= s <= Q. So v >= s-t-x -> s-x.
U(z,s) >= 0 for a = b > 0 (φ = 0). U(z,s) >= -s|x| always (φ = x).
**(B3) Concavity** of U on segments of (z,s) with admissible z-direction (also z constant): by (B1) with all m_i = 1, U is midpoint concave there, and it is
bounded on the segment; so it is concave (for the end points use dyadic ratios). Consequence: U(z,s) >= -|x| for all z: for 0 < a <= b use the segment
from (0,b) to (b,b): U >= (1-a/b)(s-b/2) >= -(b-a)/2.
**(B4) Monotonicity in s.** (a) U(z,s) does not decrease in s; (b) U(z,s)/s does not decrease in s, i.e. U(z,s) <= sG(z); (c) U(z,s')-U(z,s) <= s'-s for s < s'.
(a): induction on the generation N of the configuration: value v, data (P,w,m), w <= w' <= Qm imply V(P,w',m) >= v. N = 0: w = m = 1, v = 1_{y>=0}-|x| <=
U(P,w') by (B2), (B3). Step: choose w_i' in [w_i,Qm_i] with average w' (possible, as avg Qm_i >= Qm >= w') and use (B1).
(b): in the same way, w/Q <= m' <= m implies V(P,w,m') >= v. N = 0: w = m, V(P,w,m') = m'U(P,w/m') >= w1_{y>=0}-m'|x| >= v since m' <= w. Step: some child has
w_i <= w, so w_i/Q <= w/Q <= m' <= m_i; replace its m_i by m'; the new minimum is m' and w <= Qm'. Thus m'U(P,w/m') >= mU(P,w/m).
(c): v(ω) - v(1) = E[(ω-1)(1_{ψ>=0}-|φ|)] <= s-1, so U(z,s) <= U(z,1)+s-1; now use concavity in s.
**(B5) W_p(z) = sup_{1<=s<=Q}(U(z,s)-ps)**, p <= 1 real (also negative). It is concave on admissible segments (B3), convex in p,
(q-p) <= W_p-W_q <= (q-p)Q for p < q; W_p = Q(1-p)-|x| if min(a,b) <= 0; W_p >= -p if a = b > 0 (take s = 1); W_p(z)+pQ >= g(z), with equality for p <= 0 (B4a),
so W_0 = g. And {W_p >= 0} = {G >= p} for every p <= 1: if G(z) >= p take s = Q; if G(z) < p, then U(z,s)-ps <= s(G(z)-p) <= G(z)-p < 0. Also W_{G(z)}(z) = 0.
**(B6) Jump inequality.** If q <= 1 (any sign), P = λP₊+(1-λ)P₋, P₊-P₋ admissible, W_q(P₊) >= 0, then g(P) >= qQ+λW_q(P₊)+(1-λ)W_q(P₋).   (J)
Proof. Let η > 0, U(P_±,s_±) >= W_q(P_±)+qs_±-η, w₋ = s₋, w₊ = (Q-(1-λ)s₋)/λ >= Q, m₊ = w₊/s₊, so 1 <= w₊/Q <= m₊ <= w₊ <= Q/λ. By (S)
g(P) >= λm₊(W_q(P₊)+qs₊-η)+(1-λ)(W_q(P₋)+qs₋-η) >= qQ+λW_q(P₊)+(1-λ)W_q(P₋)-(Q+1)η, because λm₊s₊+(1-λ)s₋ = Q and m₊ >= 1. Let η -> 0.

## 1. R1 — PROVED as formulated
**(W_p) belongs to 𝔉.** (i), (ii): (B5). (iii): W_p(P)+pQ >= g(P) by (B5) and (J) with this q. The set identity is in (B5).

**Minimality.** Let (F_p) be in 𝔉. Claim (*): every configuration with data (P,w,m) and value v satisfies v <= mF_p(P)+pw for all p in [0,1]. For m = 1 this gives
U(z,s)-ps <= F_p(z), hence W_p <= F_p. Proof of (*) by induction on N (φ, ω constant on the cubes of generation N); we may take m = 1.
*N = 0.* w = 1, v = 1_{y>=0}-|x|; to show: F_p(P) >= 1_{y>=0}-|x|-p. If min(a,b) <= 0 (in particular if y >= 0), F_p >= Q(1-p)-|x| >= 1-p-|x|. If 0 < a <= b (b < a is
symmetric), put θ = a/b; (i) on the segment from (0,b) to (b,b) and (ii) give
F_p(P) >= (1-θ)(Q(1-p)-b/2)-θp >= -(1-θ)b/2-p = -|x|-p.   (1.1)
*Step.* Children: data (P_i,w_i,m_i), values v_i <= w_i, min m_i = 1, w = avg w_i <= Q, v = avg v_i. All P_i lie on one line of admissible direction. By induction
v_i <= m_iF_r(P_i)+rw_i for all r in [0,1]. Let q_i = sup{r in [0,1]: F_r(P_i) >= 0} (sup ∅ = -∞). Two facts:
 (α) if r < q_i, then F_r(P_i) >= 0: (iii) with P₊ = P₋ = P_i gives F_r(P_i) >= F_{r'}(P_i)+(r'-r)Q for r < r' with F_{r'}(P_i) >= 0;
 (β) if q_i >= 0, then v_i <= q_iw_i: for q_i = 1 it is v_i <= w_i; for q_i < r <= 1, F_r(P_i) < 0 and v_i <= rw_i; let r -> q_i.
Fix p in [0,1]. Let A = {i: m_i > 1} and q = max{q_i: i in A} (-∞ if A is empty).
*Case q <= p.* Then v_i <= F_p(P_i)+pw_i for every i: clear for m_i = 1; for i in A with F_p(P_i) < 0 because m_iF_p(P_i) <= F_p(P_i); for i in A with F_p(P_i) >= 0 we have
q_i = p and v_i <= pw_i by (β). Average and use concavity on the line: v <= F_p(P)+pw.
*Case q > p.* Choose i_0 in A with q_{i_0} = q, and r in (p,q) with r > q_i for all i in A with q_i < q. Then
v_i <= F_r(P_i)+rw_i+(q-r)w_i for every i: for m_i = 1 clear; for i in A with q_i < q because F_r(P_i) < 0; for i in A with q_i = q because v_i <= qw_i and F_r(P_i) >= 0 (α).
Let P₊ = P_{i_0} and P₋ = the mean of the other 2^d-1 points P_i. Then P = λP₊+(1-λ)P₋, P₊-P₋ is admissible, F_r(P₊) >= 0, and concavity on the line gives
avg F_r(P_i) <= λF_r(P₊)+(1-λ)F_r(P₋) <= F_p(P)+pQ-rQ by (iii). Therefore
v <= rw+(q-r)w+F_p(P)-(r-p)Q = F_p(P)+pw-(r-p)(Q-w)+(q-r)w <= F_p(P)+pw+(q-r)w. Let r -> q.  QED

Remark 1. For p = 1 only the case q <= p occurs, so only F_1 is used: W_1 is the least function with (i), (ii) for p = 1.
Remark 2. A function with (i), (ii) for some p <= 1 is >= -|x|-max(p,0) (see (1.1); for p < 0 the terms (1-θ)Q(1-p)-θp are >= 0). So the pointwise infimum of all
functions with (i), (ii) and further lower bounds of the kind used in R2, R3 is finite, concave on admissible segments and has the same lower bounds: the
"least functions" below exist.

## 2. R2 — PROVED as formulated
Let 𝔉_k be the class of functions in the definition of W^h_k (for given W^h_j, j < k). p_k may be negative; W_p is defined for all p <= 1. Q > 1 (Q = 1: same proof, error 0).
**Step 1: W^h_k <= W_{p_k} for all k >= 0.** Induction: let W^h_j <= W_{p_j} for j < k. W_{p_k} is concave with (ii) by (B5). If j < k and W^h_j(P₊) >= 0, then
W_{p_j}(P₊) >= 0, and by (B5), (J): W_{p_k}(P)+p_kQ >= g(P) >= p_jQ+λW_{p_j}(P₊)+(1-λ)W_{p_j}(P₋) >= p_jQ+λW^h_j(P₊)+(1-λ)W^h_j(P₋). So W_{p_k} is in 𝔉_k.
As p_n = -⌈Q-1⌉/K <= 0, (B5) gives W^h_n+p_nQ <= W_{p_n}+p_nQ = g: the left inequality of the first claim.

**Step 2: a family in 𝔉.** For p in [0,1] let k(p) be the integer k with p_{k+1}+hQ < p <= p_k+hQ, i.e. k(p) = ⌊Q+K(1-p)⌋ >= 1. Put
F_p(z) = W^h_{k(p)}(z)+(p_{k(p)}-p)Q+hQ(Q-1).   (2.1)
With k = k(p) and p-p_k in (hQ-h, hQ] the added constant e_p = (p_k-p)Q+hQ²-hQ satisfies e_p < 0.
(i) clear. (ii): if min(a,b) <= 0, F_p >= Q(1-p_k)-|x|+e_p = Q(1-p)-|x|+hQ(Q-1). If a = b > 0, F_p >= -p_k+e_p = -p+(Q-1)(hQ-(p-p_k)) >= -p.
(iii): let p < q <= 1, F_q(P₊) >= 0, j = k(q) <= k = k(p). Since F_p(P)+pQ = W^h_k(P)+p_kQ+hQ(Q-1) and F_q = W^h_j+(p_j-q)Q+hQ(Q-1), (iii) is equivalent to
W^h_k(P)+p_kQ >= p_jQ+λW^h_j(P₊)+(1-λ)W^h_j(P₋). For j = k this is concavity; for j < k it is the defining property of W^h_k, because
W^h_j(P₊) = F_q(P₊)-e_q > 0. So (F_p) is in 𝔉 and by R1 W_p <= F_p for p in [0,1].

**Step 3: lower bound for every k <= n.** Claim: W^h_k(z)+p_ks >= U(z,s)-hQ(s-1) for 0 <= k <= n, 1 <= s <= Q.   (2.2)
Let k >= Q. Put p = p_k+hQ = 1-h(k-Q). Then p <= 1, and p >= p_n+hQ = h(Q-⌈Q-1⌉) > 0 as ⌈Q-1⌉ < Q. k(p) = k, and U(z,s)-ps <= W_p(z) <= F_p(z) = W^h_k(z)-hQ²+hQ²-hQ, so
W^h_k(z)+p_ks >= U(z,s)-hQs+hQ. Let k < Q. W^h_k-kh is concave and has (ii) for p = 1 (Q(1-p_k)-kh >= 0 and -p_k-kh = -1), so by Remark 1
W^h_k-kh >= W_1 >= U(·,s)-s, and W^h_k+p_ks >= U(z,s)-s+kh+(1-kh)s = U(z,s)-kh(s-1).
*First claim, right inequality:* (2.2) with k = n (n >= 1+(Q-1) = Q), s = Q: W^h_n+p_nQ >= g-hQ(Q-1) = g-Q(Q-1)/K.

**Step 4: second claim.** By (2.2) min_{k<=n}(W^h_k(z)+p_ks) >= U(z,s)-Q(Q-1)/K. For the other side, by (B4) and concavity in s there is p* in [0,1] with
U(z,s') <= U(z,s)+p*(s'-s) for all s', so W_{p*}(z)+p*s = U(z,s). Take k in {1,..,K} with p_k <= p* <= p_{k-1}, p* = p_k+θh. The function p -> W_p(z)+ps has difference
quotients in [s-Q, s-1] (B5), hence by Step 1 W^h_k(z)+p_ks <= U(z,s)+θh(Q-s) and W^h_{k-1}(z)+p_{k-1}s <= U(z,s)+(1-θ)h(s-1). The smaller one is
<= U(z,s)+h(Q-s)(s-1)/(Q-1) <= U(z,s)+h(Q-1)/4. As K <= n: |U(z,s)-min_k(W^h_k(z)+p_ks)| <= Q(Q-1)/K.  QED

## 3. R3 — PROVED as formulated
W^+_k is the least function that is concave on admissible segments, has (ii) with p = p_k and satisfies
W^+_k(P)+p_kQ >= p_jQ+λW^+_j(P₊)+(1-λ)W^+_j(P₋) whenever j < k, P = λP₊+(1-λ)P₋, P₊-P₋ admissible, W^+_j(P₊) >= -hQ.   (3.1)
Existence for k <= K: Step 2 and Remark 2.

**Step 1: W^+_K >= g.** For p in [0,1] let k(p) = ⌊K(1-p)⌋, i.e. p_{k+1} < p <= p_k, and F_p = W^+_{k(p)}+(p_{k(p)}-p)Q; the added constant is in [0,hQ).
(i) clear. (ii): Q(1-p_k)-|x|+(p_k-p)Q = Q(1-p)-|x|; for a = b > 0: -p_k+(p_k-p)Q >= -p. (iii): let p < q <= 1, F_q(P₊) >= 0, j = k(q) <= k = k(p). As
F_p(P)+pQ = W^+_k(P)+p_kQ, (iii) says W^+_k(P)+p_kQ >= p_jQ+λW^+_j(P₊)+(1-λ)W^+_j(P₋): for j = k this is concavity, for j < k it is (3.1), because
W^+_j(P₊) = F_q(P₊)-(p_j-q)Q > -hQ. By R1 F_0 >= W_0, i.e. W^+_K >= g (k(0) = K, p_K = 0).

**Step 2: W^+_k <= H_k := W_{p_k-hQ}-hQ for 0 <= k <= K.** Induction; let it hold for all j < k. H_k is concave. (ii): if min(a,b) <= 0,
H_k = Q(1-p_k)-|x|+hQ(Q-1); if a = b > 0, H_k >= -(p_k-hQ)-hQ = -p_k. (3.1) with W^+_j (j < k): if W^+_j(P₊) >= -hQ, then H_j(P₊) >= -hQ, i.e.
W_r(P₊) >= 0 for r = p_j-hQ, and (J) (r may be negative) gives
g(P) >= rQ+λW_r(P₊)+(1-λ)W_r(P₋) = p_jQ-hQ²+hQ+λH_j(P₊)+(1-λ)H_j(P₋). By (B5) H_k(P)+p_kQ = W_{p_k-hQ}(P)+(p_k-hQ)Q+hQ²-hQ >= g(P)+hQ²-hQ. Together
H_k(P)+p_kQ >= p_jQ+λH_j(P₊)+(1-λ)H_j(P₋) >= p_jQ+λW^+_j(P₊)+(1-λ)W^+_j(P₋).
So H_k belongs to the class whose least element is W^+_k.

**Step 3.** By (B5), equality for p <= 0: H_K = W_{-hQ}-hQ = g+hQ²-hQ = g+Q(Q-1)/K. So 0 <= W^+_K-g <= Q(Q-1)/K.  QED

## 4. R4 — PROVED as formulated
**Step 1: {c >= 0: g(c,c) > 0} = [0,C), C = C^{(d)}(Q).** (Point (c,c): x = 0, y = -c.) (This also holds if C = ∞.)
(a) g(0,0) = Q, and g(c',c') >= g(c,c) for 0 <= c' <= c: adding c-c' to ψ enlarges {ψ >= 0}, so U does not decrease in y.
(b) Let c >= C. For every configuration with ψ_0 = -c the definition of C gives c E[ω1_{ψ>=0}] <= C E[|φ|ω], so v <= (C/c-1)E[|φ|ω] <= 0; hence g(c,c) = 0.
(c) Let 0 < c < C. There is a configuration with x₂ < 0, |x₂|E[ω1_{ψ>=0}] > cE[|φ|ω]. Multiply φ and x₂ by c/|x₂|: ψ_0 = -c and v > 0. With ω/min ω in place of ω and (B4b)
g(z₁) > 0 for some z₁ = (a₁,b₁), a₁+b₁ = 2c, say a₁ <= b₁. g >= 0 on the diagonal ((B2); it is Q for a = b <= 0). Now use concavity in a and in b only (so the
argument is valid for both classes) and the symmetry of g; c is the mid-point of a₁ and b₁:
g(c,b₁) >= ½(g(a₁,b₁)+g(b₁,b₁)) >= ½g(z₁),  g(c,a₁) >= ½(g(a₁,a₁)+g(b₁,a₁)) >= ½g(z₁),  g(c,c) >= ½(g(c,a₁)+g(c,b₁)) >= ½g(z₁) > 0.
**Step 2.** c = 0 is allowed in the definition of C_K, as W^h_n(0,0)+p_nQ >= Q(1-p_n)+p_nQ = Q. If c is allowed, then by R2 g(c,c) >= W^h_n(c,c)+p_nQ > 0, so c < C. Hence C_K <= C.
Let c < C and δ = g(c,c) > 0. By (a) and R2, W^h_n(c',c')+p_nQ >= g(c',c')-Q(Q-1)/K >= δ-Q(Q-1)/K > 0 for 0 <= c' <= c as soon as K > Q(Q-1)/δ; then C_K >= c.
So C_K -> C.  QED

## 5. R5 — PROVED as formulated
"Concave" means: concave on segments of ℝ²×[1,Q] with admissible z-direction (also constant z). The least functions exist: the infimum of all functions with the
required properties has them, U is one of them (Step 1), and all are >= -|x| (segment from (0,b) to (b,b) as in (B3)).
**Step 1: U^{[N]} <= U.** U is concave, >= s-|x| for min(a,b) <= 0, >= 0 for a = b > 0: U^{[0]} <= U. If U^{[N]} <= U, then U >= U^{[N]}, U is concave and, by (S),
U(P,Q) >= λm₊U(P₊,w₊/m₊)+(1-λ)U(P₋,w₋) >= λm₊U^{[N]}(P₊,w₊/m₊)+(1-λ)U^{[N]}(P₋,w₋): U^{[N+1]} <= U.
**Step 2: U^{[N]}(z,s) does not decrease in s.** Let Ũ(z,s) = inf_{0<=t<=1}U^{[N]}(z,s+t(Q-s)). For fixed t the map (z,s) -> (z,s+t(Q-s)) is affine and keeps the
z-direction, so Ũ is an infimum of concave functions, hence concave. The bounds s-|x| and 0 hold for Ũ. For N >= 1 (induction) Ũ(z,s) >= inf_tU^{[N-1]}(z,s+t(Q-s)) >=
U^{[N-1]}(z,s), and Ũ(P,Q) = U^{[N]}(P,Q) keeps the inequality at s = Q. So Ũ is a competitor, Ũ >= U^{[N]}, i.e. U^{[N]}(z,s') >= U^{[N]}(z,s) for s' >= s.
**Step 3.** Let N > ⌈Q-1⌉, K = N-⌈Q-1⌉, h = 1/K, p_k = 1-kh; then n = K+⌈Q-1⌉ = N in R2. Put Y_k(z) = sup_s(U^{[k]}(z,s)-p_ks). Claim: Y_k >= W^h_k for k >= 0.
Induction: let Y_j >= W^h_j for j < k. Y_k is concave on admissible segments; Y_k >= Q-|x|-p_kQ for min(a,b) <= 0; Y_k >= -p_k for a = b > 0 (s = 1). Let j < k,
W^h_j(P₊) >= 0, so Y_j(P₊) >= 0. For η > 0 take s_± with U^{[j]}(P_±,s_±) >= Y_j(P_±)+p_js_±-η, w₋ = s₋, w₊ = (Q-(1-λ)s₋)/λ, m₊ = w₊/s₊ (allowed values). As in (B6)
Y_k(P)+p_kQ >= U^{[k]}(P,Q) >= U^{[j+1]}(P,Q) >= p_jQ+λm₊Y_j(P₊)+(1-λ)Y_j(P₋)-(Q+1)η; here m₊ >= 1; let η -> 0:
Y_k(P)+p_kQ >= p_jQ+λY_j(P₊)+(1-λ)Y_j(P₋) >= p_jQ+λW^h_j(P₊)+(1-λ)W^h_j(P₋). So Y_k is a competitor for W^h_k.
**Step 4.** p_N <= 0 and Step 2: Y_N(z)+p_NQ = sup_s(U^{[N]}(z,s)-|p_N|(Q-s)) = U^{[N]}(z,Q). So by R2
U^{[N]}(z,Q) >= W^h_N(z)+p_NQ >= g(z)-Q(Q-1)/K, K = N-⌈Q-1⌉. With Step 1 this is the claim.  QED

## 6. R6 — PROVED as formulated
For a pair with q = G(P₊) the quantity in the statement is Φ = λqQ+(1-λ)[W_q(P₋)+qQ] = qQ+(1-λ)W_q(P₋). The line P₊P₋ is defined, so P₊ != P₋; put e = P₊-P₋ (admissible).
Let g be affine on {P₊+δe: |δ| <= δ₀}, δ₀ > 0. For |δ| <= δ₀ let
P₊^δ = P₊+δe,  P^δ = λP₊^δ+(1-λ)P₋ = P+λδe,  q(δ) = G(P₊^δ).
P₊^δ-P₋ = (1+δ)e is admissible, q(δ) <= 1, q(δ) is an affine function of δ with q(0) = q, and W_{q(δ)}(P₊^δ) = 0 by (B5). Therefore (J) gives, whatever the sign of q(δ) is,
g(P^δ) >= q(δ)Q+(1-λ)W_{q(δ)}(P₋) =: Ψ(δ),  |δ| <= δ₀.
Ψ is convex (p -> W_p(P₋) is convex, q(δ) is affine), and Ψ(0) = Φ(P₊,P₋) = g(P) by hypothesis. So
g(P^δ₀)+g(P^{-δ₀}) >= Ψ(δ₀)+Ψ(-δ₀) >= 2Ψ(0) = 2g(P).
On the line, g is concave (admissible direction). A concave function on [P^{-δ₀},P^{δ₀}] whose value at the mid-point is <= the mean of the end values equals its
chord: it is >= the chord, and a value > chord at some point t between P and P^{±δ₀} would make the value at P (between t and the other end point) > chord.
So g is affine on [P-λδ₀e, P+λδ₀e].  QED
Remark. The condition G(P₊) >= 0 is not needed in the inequality g(P) >= Φ(P₊,P₋): (J) holds for q < 0. This is used here if q = 0 (then q(δ) < 0 may occur).

## 7. Remarks, checks (finished 2026-12-29 20:55 PST)
- No correction of R1-R6 is needed. All proofs hold for |ε_J| <= 1 and for multipliers ±1 (only horizontal and vertical segments are used where a special
  direction is chosen) and for every d >= 1; the case d >= 2 enters only in R1 (several children with m_i > 1; reduction to one child by the choice of r).
- The constant in R3 is sharp: let Q be an integer, Q <= K, a = b = c >= C^{(d)}(Q) (finite). With k_0 = K-Q, p_{k_0} = hQ, (ii) gives W^+_{k_0}(c,c) >= -hQ, and (3.1) with
  P₊ = P₋ = (c,c), j = k_0, k = K gives W^+_K(c,c) >= hQ²-hQ = Q(Q-1)/K, while U(c,c,Q) = 0.
- Where the two shifts come from: R2 loses because W^h_j(P₊) >= 0 is asked only on the grid (shift of p by hQ upwards, R2 Step 2); R3 gains by the
  same amount (shift by hQ downwards, R3 Step 2). In both cases the total error is hQ·Q-hQ and does not add up over the jumps.
- Numerical test (n027_blind_3_code/recursion_check.cpp): grid version with λ = 1/2 on [-2Q,L]², steps 0.25 or 0.5, Q = 1.5, 2, 2.5, 3, K = 1,2,3,4,6,8,12, reference
  W^+_24. Every inequality of R2 (first claim) and R3 holds; W^+_K-U reaches Q(Q-1)/K on the diagonal, U-(W^h_n+p_nQ) stays much below the bound.
- Not checked: claims 1-9 of the other statements file (not part of this task), novelty.
