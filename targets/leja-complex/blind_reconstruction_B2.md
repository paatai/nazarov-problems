Sun Dec 20 10:46:02 PM PST 2026

# Blind reconstruction B2 — target leja-complex (problem N162): the separated complex Key Lemma without (H)

Blind reconstructor B2. Sources read: the brief `targets/leja-complex/blind_statements_B2.md`; the sheet
`problems/N162-lebesgue-constants-of-leja-points-in-the-complex/problem.tex`; the paper `paper/leja-complex/main.tex`;
published literature downloaded to `/tmp/lit` (Section 5). No other file of `targets/leja-complex/` was opened, and no
git history or diff of that folder was consulted. The proofs below use only the definitions `eq:Itau`, `eq:Xj` and
`def:ckl` of the paper; other results of the paper are quoted only in remarks. Code and outputs:
`targets/leja-complex/code_blind_B2/`.

## Verdicts

| Claim | Verdict | Proof |
|---|---|---|
| U1 | VALID | Section 1, Theorem 1.2 |
| U2(a) | VALID | Section 2.1 |
| U2(b) | VALID | Section 2.4 |
| U2(c) | VALID | Section 2.3 |
| U3(a) | VALID | Section 3.1 |
| U3(b) | VALID | Section 3.3 |
| U3(c) | VALID | Section 3.2 |

- No claim is NOT RECONSTRUCTED, so there is no missing step to report.
- Each verdict rests on the complete proof given below. The computations of Section 4 are evidence only.
- Points worth knowing:
  - U1 holds for every τ in the form I_τ(β^{(q)}) = τ^{−1} 2^{s(q−1)} (Theorem 1.2).
  - U3 tacitly needs p ≥ 1, which the stack setting already forces (N = 2^p ≥ 2).
  - The hypothesis λ ≥ 3 of U2(b) is used in exactly one inequality. Some lower bound on λ is needed: for λ = 6/5
    the inequality of U2(b) fails for an explicit configuration with rational coordinates, verified in exact
    arithmetic (Section 2.5). U2(c) and U3 are not affected.
  - U3(b) refutes the separated complex Key Lemma, and with it the route of `prop:ckl-P`. It does not answer
    Question `q:main` (Remark 3.4).

## 0. Conventions

Throughout, y = (y_0, …, y_q) are pairwise distinct points of ℂ, and switching sequences, reference points X_j,
R_n(y) and I_τ(y) are as in `eq:Itau` and `eq:Xj`:

    R_n(y) = ∏_{j=0}^{q−1} |X_j − y_j| / ∏_{j=1}^{q} |y_0 − y_j|,        I_τ(y) = min_n τ^{−m(n)} R_n(y).

A switching sequence n = (n_0, …, n_m) is determined by its set of switching points S(n) = {n_1, …, n_m}, which can be
any subset of {1, …, q} that contains q; m(n) = |S(n)|. For 0 ≤ j ≤ q − 1 the reference point is X_j = y_{σ(j)}, where
σ(j) = min{s ∈ S(n) : s > j}.

- (F1) The minimum defining I_τ is over finitely many n, so it is attained.
- (F2) For 0 < τ ≤ 1 and every n we have m(n) ≥ 1, so τ^{−m(n)} ≥ τ^{−1} ≥ 1. Hence I_τ(y) ≥ τ^{−1} I_1(y) ≥ I_1(y).

## 1. U1 (binary block)

Let v_k = exp(2πi φ₂(k)) and ω_a(z) = ∏_{0≤k<a} (z − v_k) for integers a ≥ 0 (ω_0 = 1).

**Lemma 1.1.** For every a ≥ 0 we have |ω_a(z)| ≤ 2^{s(a)} for |z| ≤ 1, and |ω_a(v_a)| = 2^{s(a)}.

*Proof.* (i) Blocks of roots of unity. Let e ≥ 0 and let M ≥ 0 be divisible by 2^e. For 0 ≤ k' < 2^e the binary digits
of M sit at positions ≥ e and those of k' at positions < e, so φ₂(M + k') = φ₂(M) + φ₂(k'). As k' runs over
{0, …, 2^e − 1}, the integer 2^e φ₂(k') = Σ_{i<e} b_i(k') 2^{e−1−i} runs over {0, …, 2^e − 1}, because reversing
e-digit binary strings is a bijection. Hence {v_k : M ≤ k < M + 2^e} = ζ_M · μ_{2^e}, where ζ_M = exp(2πi φ₂(M)) and
μ_n is the group of n-th roots of unity, and therefore ∏_{M≤k<M+2^e} (z − v_k) = z^{2^e} − ζ_M^{2^e}.

(ii) Factorization. Write a = 2^{e_1} + … + 2^{e_r} with e_1 > … > e_r ≥ 0, so r = s(a), and put
M_i = 2^{e_1} + … + 2^{e_{i−1}} (M_1 = 0). Each M_i is divisible by 2^{e_{i−1}}, hence by 2^{e_i}, and [0, a) is the
disjoint union of the intervals [M_i, M_i + 2^{e_i}). By (i),

    ω_a(z) = ∏_{i=1}^{r} (z^{2^{e_i}} − c_i),        c_i = ζ_{M_i}^{2^{e_i}},  |c_i| = 1,

so |ω_a(z)| ≤ ∏_i (|z|^{2^{e_i}} + 1) ≤ 2^r for |z| ≤ 1.

(iii) Equality at v_a. The digits of M_i and of a − M_i = 2^{e_i} + … + 2^{e_r} are disjoint, so
φ₂(a) − φ₂(M_i) = 2^{−e_i−1} + Σ_{l>i} 2^{−e_l−1}. Multiplied by 2^{e_i} this is 1/2 + Σ_{l>i} 2^{e_i−e_l−1}, and every
exponent e_i − e_l − 1 is a nonnegative integer. Hence v_a^{2^{e_i}} = c_i e^{iπ} = −c_i, every factor of ω_a(v_a) has
modulus 2, and |ω_a(v_a)| = 2^r. ∎

Lemma 1.1 is the identity |w_{E_k}(e_k)| = sup_{|z|=1} |w_{E_k}(z)| = 2^{σ₁(k)} of Chkifa (arXiv:1503.01731,
Theorem 2.2) for the sequence e_k = exp(iπ Σ_j a_j 2^{−j}) of formula (2.3) there, which is v_k; the proof is included
to keep the report self-contained.

**Theorem 1.2 (U1).** For every q ≥ 1 and τ ∈ (0, 1], I_τ(β^{(q)}) = τ^{−1} 2^{s(q−1)}. In particular
I_1(β^{(q)}) = 2^{s(q−1)} and I_1(β^{(2^p)}) = 2^p.

*Proof.* Let y = β^{(q)}, so y_0 = 0 and y_j = v_{j−1} for 1 ≤ j ≤ q. Since |y_j| = 1 for j ≥ 1, the denominator of
R_n(y) is 1. Fix n with switching points n_1 < … < n_m = q and put a_l = n_l − 1, so that 0 ≤ a_1 < … < a_m = q − 1.

- Segment l = 0 (0 ≤ j < n_1, reference point y_{n_1} = v_{a_1}). The factor j = 0 is |v_{a_1} − 0| = 1, and the
  factors 1 ≤ j < n_1 are |v_{a_1} − v_k| with k = j − 1 ∈ [0, a_1). The segment contributes
  |ω_{a_1}(v_{a_1})| = 2^{s(a_1)} by Lemma 1.1.
- Segment l ≥ 1 (n_l ≤ j < n_{l+1}, reference point v_{a_{l+1}}). With k = j − 1 ∈ [a_l, a_{l+1}) the segment
  contributes

      ∏_{a_l≤k<a_{l+1}} |v_{a_{l+1}} − v_k| = |ω_{a_{l+1}}(v_{a_{l+1}})| / |ω_{a_l}(v_{a_{l+1}})| ≥ 2^{s(a_{l+1})} / 2^{s(a_l)},

  by Lemma 1.1: equality in the numerator, the upper bound in the denominator, which is nonzero because the v_k are
  distinct.

The product telescopes: R_n(y) ≥ 2^{s(a_m)} = 2^{s(q−1)}, with equality for n = (0, q), where m = 1. By (F2),
τ^{−m(n)} R_n(y) ≥ τ^{−1} 2^{s(q−1)} for every n, with equality for n = (0, q). Finally s(2^p − 1) = p. ∎

*Remark 1.3.* The lower bound is the chain of inequalities of the proof of `lem:R1` (Andrievskii–Nazarov, §3), with
τ = 1 and k = 0, applied to the Leja sequence (v_k) of the closed disc; the Leja property
∏_{k<a} |z − v_k| ≤ ∏_{k<a} |v_a − v_k| for |z| ≤ 1 is the content of Lemma 1.1.

## 2. U2 (stacking)

Setting of the brief: N ≥ 2, w = (w_0, …, w_N) with w_0 = 0 and w_1, …, w_N distinct points of 𝕋, λ > 1, L ≥ 1,
r_k = λ^{k−L}, and Y = (y_0, …, y_{LN}) with y_0 = 0 and y_{(k−1)N+t} = r_k w_t. Thus r_1 = λ^{1−L} < … < r_L = 1 and
r_{k−1} = r_k/λ.

Notation. Block k is P_k = {(k−1)N + 1, …, kN} and its numerator group is G_k = {(k−1)N, …, kN − 1}. The P_k partition
{1, …, LN} and the G_k partition {0, …, LN − 1}. For j ∈ G_k write j' = j − (k−1)N ∈ {0, …, N − 1}. Then
y_j = r_k w_{j'} if j' ≥ 1, while y_{(k−1)N} equals 0 if k = 1 and r_{k−1} w_N if k ≥ 2; in particular
|y_{(k−1)N}| ≤ r_k/λ.

### 2.1 U2(a)

|y_0| = 0 and |y_{(k−1)N+t}| = r_k ≤ r_L = 1, so Y ⊂ D̄ and |y_i − y_0| ≤ 1 for all i ≥ 1. Put
δ_* = λ^{1−L} min{σ(w), 1 − λ^{−1}}; note 0 < δ_* ≤ (1 − λ^{−1}) r_1 < r_1.

- y_0 and y_i, i ≥ 1: |y_i − y_0| = r_k ≥ r_1 > δ_*.
- Two points of block k: |r_k w_a − r_k w_b| = r_k |w_a − w_b| ≥ r_1 σ(w) ≥ δ_* for a ≠ b.
- Blocks k < k': |r_{k'} w_b − r_k w_a| ≥ r_{k'} − r_k ≥ r_{k'} − r_{k'−1} = (1 − λ^{−1}) r_{k'} ≥ (1 − λ^{−1}) r_1 ≥ δ_*.

So |y_i − y_j| ≥ δ_* > 0 for all 0 ≤ i < j ≤ LN; in particular the points are pairwise distinct. ∎

### 2.2 Block factorization and induced switching sequences

Since |y_j − y_0| = r_k for j ∈ P_k, the denominator of R_n(Y) is ∏_k r_k^N, and for every switching sequence n of Y

    (2.1)    R_n(Y) = ∏_{k=1}^{L} Q_k(n),        Q_k(n) = r_k^{−N} ∏_{j∈G_k} |X_j − y_j|.

For 1 ≤ k ≤ L let T_k(n) = {s − (k−1)N : s ∈ S(n) ∩ P_k} ∪ {N} ⊂ {1, …, N}, and let n^{(k)} be the switching sequence
of w whose set of switching points is T_k(n). For 0 ≤ j' ≤ N − 1 let τ_k(j') = min{t ∈ T_k(n) : t > j'}; then
w_{τ_k(j')} is the reference point of w_{j'} under n^{(k)}. Because w_0 = 0 and |w_t| = 1,

    (2.2)    R_{n^{(k)}}(w) = ∏_{j'=0}^{N−1} |w_{τ_k(j')} − w_{j'}| ≥ I_1(w).

**Lemma 2.1 (local comparison).** Let 1 ≤ k ≤ L, j ∈ G_k, j' = j − (k−1)N and W = w_{τ_k(j')}.
- (i) If σ(j) ≤ kN, then X_j = r_k W. Consequently |X_j − y_j| = r_k |W − w_{j'}| if j' ≥ 1 or k = 1, and
  (1 − λ^{−1}) r_k ≤ |X_j − y_j| ≤ (1 + λ^{−1}) r_k if j' = 0 and k ≥ 2; in the last case |W − w_0| = 1.
- (ii) If σ(j) > kN, then W = w_N and |X_j| ≥ λ r_k.

*Proof.* (i) We have σ(j) > j ≥ (k−1)N and σ(j) ≤ kN, so σ(j) ∈ S(n) ∩ P_k, and t_0 := σ(j) − (k−1)N lies in T_k(n)
with t_0 > j'. Every t ∈ T_k(n) with t > j' is either N ≥ t_0 or equal to s − (k−1)N for some s ∈ S(n) with s > j,
hence s ≥ σ(j) and t ≥ t_0. So τ_k(j') = t_0 and X_j = y_{σ(j)} = r_k w_{t_0} = r_k W. If j' ≥ 1, then
y_j = r_k w_{j'}; if k = 1 and j' = 0, then y_j = 0 = r_1 w_0. If k ≥ 2 and j' = 0, then y_j = r_{k−1} w_N, and
|X_j − y_j| lies between r_k − r_{k−1} and r_k + r_{k−1}.

(ii) S(n) has no element in (j, kN], so T_k(n) has no element in (j', N), and τ_k(j') = N. The point σ(j) lies in a
block P_{k'} with k' ≥ k + 1, so |X_j| = r_{k'} ≥ r_{k+1} = λ r_k. ∎

### 2.3 U2(c)

*Proof.* Let λ > 1. Choose n* with R_{n*}(w) = I_1(w) (F1), and let n be the switching sequence of Y with
S(n) = {(k−1)N + t : 1 ≤ k ≤ L, t ∈ S(n*)}. Since N ∈ S(n*), every kN belongs to S(n); hence σ(j) ≤ kN for all
j ∈ G_k, T_k(n) = S(n*) and n^{(k)} = n* for every k. By Lemma 2.1(i), each factor |X_j − y_j| of Q_k(n) equals r_k
times the corresponding factor of R_{n*}(w), except the factor j' = 0 for k ≥ 2, which is at most
(1 + λ^{−1}) r_k = (1 + λ^{−1}) r_k |W − w_0|. So Q_1(n) = R_{n*}(w) and Q_k(n) ≤ (1 + λ^{−1}) R_{n*}(w) for k ≥ 2.
By (2.1),

    I_1(Y) ≤ R_n(Y) ≤ (1 + λ^{−1})^{L−1} I_1(w)^L. ∎

(The same construction with n* optimal for I_τ(w) gives I_τ(Y) ≤ (1 + λ^{−1})^{L−1} I_τ(w)^L, since m(n) = L m(n*);
this is not part of the claim.)

### 2.4 U2(b)

*Proof.* Let λ ≥ 3 and let n be any switching sequence of Y. Fix k and j ∈ G_k, and let W = w_{τ_k(j')} as in
Lemma 2.1. We show

    |X_j − y_j| ≥ c_{k,j'} r_k |W − w_{j'}|,    where c_{k,0} = 1 − λ^{−1} for k ≥ 2 and c_{k,j'} = 1 otherwise.

- If σ(j) ≤ kN, this is Lemma 2.1(i).
- If σ(j) > kN and j' ≥ 1, then W = w_N and |X_j − y_j| ≥ |X_j| − |y_j| ≥ λ r_k − r_k = (λ − 1) r_k ≥ 2 r_k ≥
  r_k |w_N − w_{j'}|. This is the only place where λ ≥ 3 is used.
- If σ(j) > kN and j' = 0, then W = w_N, |y_j| ≤ r_k/λ, and |X_j − y_j| ≥ (λ − λ^{−1}) r_k ≥ r_k = r_k |w_N − w_0|.

Multiplying over j ∈ G_k and using (2.2): Q_1(n) ≥ R_{n^{(1)}}(w) ≥ I_1(w), and
Q_k(n) ≥ (1 − λ^{−1}) R_{n^{(k)}}(w) ≥ (1 − λ^{−1}) I_1(w) for k ≥ 2. By (2.1),
R_n(Y) ≥ (1 − λ^{−1})^{L−1} I_1(w)^L. Minimizing over n gives I_1(Y) ≥ (1 − λ^{−1})^{L−1} I_1(w)^L. ∎

*Mechanism.* The base point is the common centre, so the denominator charges each point of block k only r_k. A point
of block k whose reference point lies in a later block costs at least (λ − 1) r_k, which for λ ≥ 3 is at least what
any reference point inside the block costs (at most 2 r_k). So leaving a block never helps, and the blocks contribute
independent factors I_1(w).

### 2.5 Equality, and the role of λ ≥ 3

**Corollary 2.2.** Let λ ≥ 3 and suppose that I_1(w) = R_{(0,N)}(w) = ∏_{t=1}^{N−1} |w_N − w_t|. Then
I_1(Y_{L,λ}(w)) = (1 − λ^{−1})^{L−1} I_1(w)^L.

*Proof.* "≥" is U2(b). For "≤" take S(n) = {N, 2N, …, LN}. Every X_j with j ∈ G_k equals r_k w_N, the factors with
j' ≥ 1 are r_k |w_N − w_{j'}|, and for k ≥ 2 the factor j' = 0 is |r_k w_N − r_{k−1} w_N| = (1 − λ^{−1}) r_k exactly:
the last point of block k − 1 and the reference point of block k have the same argument. So
R_n(Y) = (1 − λ^{−1})^{L−1} R_{(0,N)}(w)^L. ∎

The hypothesis λ ≥ 3 cannot simply be dropped. For w = (0, (7 − 24i)/25, (−7 − 24i)/25, (4 − 3i)/5), λ = 6/5 and
L = 3, exact rational arithmetic gives

    [ I_1(Y) / ((1 − λ^{−1})^{L−1} I_1(w)^L) ]² = 286049569/1008189504 ≈ 0.2837 < 1;

an optimal switching sequence of Y has S = {1, 4, 7, 8, 9}, so it does not switch at the block ends 3 and 6
(`check_U2.py`, Part F). In 150 random trials with λ ∈ {1.2, 1.5, 2, 2.5, 2.9} the inequality failed twice, the worst
case at λ = 1.2 (Part D); exact random searches with 400 cases at each λ ∈ {3/2, 2, 5/2, 14/5} found no failure
(Part G). How far λ ≥ 3 can be relaxed is not needed here and was not pursued.

## 3. U3 (consequence)

Let p ≥ 1, N = 2^p, w = β^{(N)} = (0, v_0, …, v_{N−1}) (the N-th roots of unity in bit-reversed order, distinct points
of 𝕋), λ = 3, Y = Y_{L,3}(w) and q = LN = L 2^p.

### 3.1 U3(a)

By Theorem 1.2, I_1(w) = 2^{s(N−1)} = 2^p, and R_{(0,N)}(w) = |ω_{N−1}(v_{N−1})| = 2^p (segment l = 0 in the proof of
Theorem 1.2 with q = N and n = (0, N)). So Corollary 2.2 applies with λ = 3:

    I_1(Y_{L,3}(β^{(2^p)})) = (2/3)^{L−1} 2^{pL}.

Admissibility of (D, Δ) = (1, 3^{1−L} 2^{−p}) in `def:ckl`, item by item:

1. q = L 2^p ≥ 1, and D = 1 ≥ Δ > 0.
2. y_0, …, y_q are pairwise distinct points of E = D̄ (U2(a)).
3. `def:ckl` requires |y_i − y_j| ≥ Δ for all pairs 0 ≤ i < j ≤ q − 1, not only for pairs containing y_0. U2(a)
   gives more, for all pairs 0 ≤ i < j ≤ q: |y_i − y_j| ≥ 3^{1−L} min{σ(w), 2/3}. Here σ(w) = 2 sin(π/2^p) ≥ 4/2^p,
   because sin x ≥ 2x/π on [0, π/2] and π/2^p ≤ π/2, and 2/3 > 1/2 ≥ 2^{−p}. So min{σ(w), 2/3} ≥ 2^{−p} and
   |y_i − y_j| ≥ Δ.
4. In `def:ckl`, D bounds the distances to the base point: |y_i − y_0| ≤ D for 1 ≤ i ≤ q. Here
   |y_i − y_0| = |y_i| = r_k ≤ 1, with equality on the outer block. D is not a diameter (diam Y = 2); using the
   diameter would change only constants.

So U3(a) holds. The exact minimal separation of Y is 3^{1−L} min{2 sin(π/2^p), 1}, between 2Δ and 2πΔ; using it
instead of Δ changes only constants below.

### 3.2 U3(c)

With L = p we have I_1 = (2/3)^{p−1} 2^{p²} and D/Δ = 3^{p−1} 2^p. Since p − 1 ≤ p²/4 (as (p − 2)² ≥ 0) and
log 2 − (1/4) log(3/2) = 0.5918… > 1/2,

    log I_1 = p² log 2 − (p − 1) log(3/2) ≥ p² (log 2 − (1/4) log(3/2)) ≥ p²/2,

while log(D/Δ) = (p − 1) log 3 + p log 2 ≤ p log 6. Hence, for all p ≥ 1,

    I_1 ≥ exp(c (log(D/Δ))²),        c = 1/(2 log² 6) ≈ 0.156.

(As p → ∞, log I_1 / (log(D/Δ))² → log 2 / log² 6 ≈ 0.216.) For every A, exp(c log² x)/x^A → ∞ as x → ∞, and
D/Δ → ∞ as p → ∞, so I_1 is not bounded by any polynomial in D/Δ. In terms of the number of points, q = p 2^p and
log I_1 ~ (log q)²/log 2. ∎

### 3.3 U3(b)

Fix τ ∈ (0, 1], A ≥ 0 and C > 0. For Y = Y_{p,3}(β^{(2^p)}) with the admissible pair of Section 3.1, (F2) and
Section 3.2 give I_τ(Y) ≥ I_1(Y) ≥ exp(c log²(D/Δ)). Since D/Δ = 3^{p−1} 2^p → ∞, for all large p we have
c log²(D/Δ) > log C + A log(D/Δ), that is, I_τ(Y) > C (D/Δ)^A. So the inequality of `def:ckl` fails for a
configuration in D̄ with an admissible pair: CKL_sep(τ; A, C) fails on D̄, and a fortiori on ℂ, because holding on ℂ
requires the inequality for every configuration in ℂ. As τ, A and C are arbitrary, for no τ ∈ (0, 1] are there
A_τ, C_τ with CKL_sep(τ; A_τ, C_τ), so Problem `prob:ckl` has a negative answer. No hypothesis on Sudler products is
used. For instance (`check_U3.py`), the first failing p is 3 (q = 24) for (A, C) = (1, 1), and 6 (q = 384) for
(A, C) = (9/4, 2); here 9/4 = 2κ(1) is the exponent that `prop:ckl-known`(ii) gives on circles. ∎

Two consequences. Since I_τ(αy + β) = I_τ(y) while D and Δ scale by |α|, CKL_sep(τ; A, C) fails on every E ⊂ ℂ that
contains a closed disc of positive radius. And since q = p 2^p is polynomial in D/Δ, the weaker q-dependent bound
I_τ ≤ C (qD/Δ)^A of `prop:packing` fails for every (A, C) as well.

### 3.4 Remarks on the scope of U3

1. What is refuted is the lemma of `def:ckl`, and with it the route of `prop:ckl-P`; polynomial growth of Lebesgue
   constants is not refuted. Lemma `lem:R1` gives only the upper bound |L_{k,n}(x)| ≤ I_τ(x_k, …, x_{n−1}, x), and a
   large I_τ for an arbitrary separated configuration says nothing about Lagrange polynomials. Indeed CKL_sep fails on
   D̄, while Leja sequences (τ = 1) of D̄ have polynomially bounded Lebesgue constants when started on 𝕋 (Calvi–Phung,
   Chkifa, Ounaïes) and, by Theorem `thm:C` of the paper, when started in the open disc. A planar substitute for the Key Lemma
   must use more than mutual separation, for instance the τ-Leja inequality itself. Pouchol makes the analogous point
   on the real line (Section 5, item 2).
2. For a fixed number L of circles the growth is polynomial with exponent tending to L: for fixed L and p → ∞,
   log I_1 / log(D/Δ) → L. So on E_L = {0} ∪ ⋃_{k=1}^{L} 3^{k−L} 𝕋, CKL_sep(τ; A, C) can hold only if A ≥ L. The
   construction needs the common centre as base point and an unbounded number of circles, so it says nothing about
   Problem `prob:2c` (two circles) or Problem `prob:curve` (analytic curves).
3. In the Sudler configuration of `prop:sudler` the mutual separation is at most 2π/(q − 1), and the computed growth
   I_1 ≈ q^{0.9} is compatible with CKL_sep(1; 1, C) (Remark `rem:golden-num` of the paper). The stack instead keeps
   every pair separated at scale Δ = 3^{1−L} 2^{−p} and multiplies L independent block factors 2^p, while D/Δ grows
   only by the factor 3 per layer.

## 4. Numerical evidence (not used in the proofs)

Code in `targets/leja-complex/code_blind_B2/`; run each script from that folder with `python3 <script>`. Each runs in
under 20 seconds.

- `itau.py` evaluates I_τ in three independent ways: (a) enumeration of all 2^{q−1} switching sequences in double
  precision; (b) dynamic programming over the last switching point, F(0) = 1,
  F(i) = min_{h<i} F(h) τ^{−1} ∏_{h≤j<i} |y_i − y_j|, I_τ = F(q)/∏_{j≥1} |y_0 − y_j|, in 50-digit arithmetic;
  (c) the same dynamic programming in exact rational arithmetic on squared distances, for points with rational
  coordinates (including rational points of 𝕋 from Pythagorean triples).
- `check_U1.py` (output `check_U1_output.txt`): exact for q ≤ 4; enumeration for q ≤ 16 and τ ∈ {1, 0.8, 0.5};
  50-digit dynamic programming for all q ≤ 1025 and τ ∈ {1, 1/2}, with
  |log I_τ(β^{(q)}) − log(τ^{−1} 2^{s(q−1)})| ≤ 4.7·10^{−49}; Lemma 1.1 for a ≤ 128.
- `check_U2.py` (output `check_U2_output.txt`): (a), (b) and (c) in 120 random cases by enumeration (λ ≥ 3, LN ≤ 15;
  the dynamic programming agrees to 5·10^{−15}); in 486 cases by 50-digit dynamic programming (N ≤ 8,
  L ∈ {2, 4, 6}, λ ∈ {3, 4, 7}; w = β^{(N)}, roots of unity in natural order, random w); in 60 exact cases with rational
  points of 𝕋 and λ ∈ {3, 7/2, 4, 5}. Equality in (b) occurs, as Corollary 2.2 predicts. For 1 < λ < 3, (a) and (c)
  held in 150 random cases and (b) failed in 2 (Part D); Part F is the exact counterexample of Section 2.5, and Part G
  the exact search at λ ∈ {3/2, 2, 5/2, 14/5}.
- `check_U3.py` (output `check_U3_output.txt`): U3(a) exactly for p ∈ {1, 2} and L ≤ 8, attained by
  S = {N, 2N, …, LN}; by enumeration for q ≤ 16; by 50-digit dynamic programming for p ≤ 5 and L ≤ 6 (difference
  ≤ 6.2·10^{−48}), with minimal separation ≥ 2Δ and max_i |y_i − y_0| = 1. For τ = 1/2 the computed I_{1/2}(Y) equals
  2^L I_1(Y) in the four cases tested. The table for L = p runs to p = 12 (confirmed by dynamic programming up to p = 7,
  q = 896); the ratio log I_1 / log²(D/Δ) stays ≥ 0.229 > c.

## 5. Literature

Downloaded to `/tmp/lit`: arXiv:2111.04607v1, arXiv:1503.01731, arXiv:2607.01836v2.

1. V. Andrievskii, F. Nazarov, *A simple upper bound for Lebesgue constants associated with Leja points on the real
   line*, J. Approx. Theory 275 (2022), 105699; arXiv:2111.04607. Their (3.1) is `eq:Itau`; their Lemma 2 (the Key
   Lemma) assumes separation from x_0 only. In §3 they give the real example x_0 = 0, x_j = (−Λ)^{j−1},
   Λ = 1 + τ^{−1}, with I_τ = τ^{−1}(τ^{−1} + (τ + 1)^{−1})^{q−1}: exponential in q, but polynomial in
   D/Δ = Λ^{q−1}. Their only statement about complex points is the sentence quoted in the N162 sheet; they give no
   complex configuration.
2. C. Pouchol, *Lebesgue constants of Leja sequences: a universal lower bound and improved upper bounds on the real
   line*, arXiv:2607.01836v2 (25 Sep 2026), also HAL hal-05676129v2. Lemma 1.1 and Remark 1.1 (real example
   x_j = (−2)^{j−1}, I_1 = (D/Δ)^{log₂(3/2)}). In "Limitations and perspectives" he writes that an extension to
   K ⊂ ℂ "requires significantly new ideas", and that progress "would therefore seem to require additional
   information on the specific structure of Leja sequences, rather than treating the relevant tails merely as
   arbitrary separated configurations of real points". No planar configuration.
3. V. Totik, *The Lebesgue constants for Leja points are subexponential*, J. Approx. Theory 287 (2023), 105863:
   subexponential growth for Leja and τ-Leja points on every compact subset of ℂ of positive capacity. Only the
   abstract and secondary descriptions were accessible here; nothing in them points to configurations of the kind
   considered.
4. The binary block. L. Białas-Cieź, J.-P. Calvi, *Pseudo Leja sequences*, Ann. Mat. Pura Appl. (4) 191 (2012),
   53–75; J.-P. Calvi, Phung Van Manh, J. Approx. Theory 163 (2011), 608–622; M. A. Chkifa, J. Approx. Theory 166
   (2013), 176–200; M. A. Chkifa, arXiv:1503.01731 (in Curves and Surfaces, Lecture Notes in Comput. Sci. 9213, 2015),
   Theorem 2.2 and formula (2.3). These describe the bit-reversal Leja sequence of the closed disc, which is (v_k), and
   the identity |w_{E_k}(e_k)| = sup_{|z|=1} |w_{E_k}(z)| = 2^{σ₁(k)}, which is Lemma 1.1. M. Ounaïes, J. Approx.
   Theory 213 (2017), 70–77, formula (3), gives the same explicit sequence. With the telescoping of
   Andrievskii–Nazarov §3, U1 is an immediate consequence of this classical identity; I did not find U1 stated as
   such.
5. Outcome of the search. I found no publication that contains a mutually separated planar configuration with I_τ
   super-polynomial in D/Δ, or that settles Problem `prob:ckl` or formulates a separated complex Key Lemma. The
   concentric stacking of Section 2 does not appear in the sources above. The searches covered the Key Lemma of
   Andrievskii–Nazarov in the complex plane, separated configurations and concentric circles, later papers citing
   Andrievskii–Nazarov, and Leja sequences of the disc. One automatically generated search summary asserted that
   Andrievskii–Nazarov contains a counterexample on concentric circles. The text of arXiv:2111.04607 contains no such
   configuration (the word "concentric" occurs only in the proof of an elementary real inequality in its Appendix),
   so that assertion is false.

## 6. Compliance

Files written: this report and the folder `targets/leja-complex/code_blind_B2/` (four scripts and three output
files). Literature was downloaded to `/tmp/lit` only. No git command was run.
