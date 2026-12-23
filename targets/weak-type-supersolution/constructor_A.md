Curated by Paata Ivanisvili

# N027 (a): an explicit supersolution of the sharp size Q log Q for the weighted weak-type (1,1) problem

**Problem:** N027, source (a) (arXiv:1506.04710, end of §4) and the weak form of source (b) (arXiv:1612.03958, §3.2).
**Times (PT):** started 21 December 2026, 21:53; function found 22:05; this version 23:28.

**Status: PROVED.** An explicit function B(F,f,λ,w,m) is given which dominates the obstacle, satisfies the one-step inequality for *all* admissible splittings of the dyadic A_1 problem (also for multipliers |ε_J| ≤ 1), and has the size B ≤ K(Q)F/λ with K(Q) = 84(Q+1)log(1+Q)+4Q ≤ 174 Q log(1+Q). This is a proof of C(Q) ≤ CQ log Q by one Bellman function, which is what source (a) asks for ("It is left to find our 𝔹 to have a sharp estimate from above in A_1 problem"), and it is the supersolution of the weak form of source (b). **Not claimed:** the exact Bellman function 𝐁_Q, the exact value of C(Q), any optimality of the constants 84 and 42 (they are not optimized), and the order Q log Q itself (known: Lerner–Ombrosi–Pérez 2009; proof with explicit Bellman functions for the dual L^p problem plus extrapolation: Osękowski 2017).

---

## 1. Claims (self-contained)

**Notation.** log is the natural logarithm. For Q ≥ 1 let

D_Q = { V = (F,f,λ,w,m) ∈ ℝ⁵ : m > 0, F ≥ |f|m, m ≤ w ≤ Qm }.

*Admissible splitting (for Q):* V, V_+, V_− ∈ D_Q such that F, f, λ, w of V are the arithmetic means of those of V_±, m = min(m_+,m_−), and |λ_+−λ_−| ≤ |f_+−f_−|. (Multipliers ε_J = ±1 give |λ_+−λ_−| = |f_+−f_−|; multipliers |ε_J| ≤ 1 give "≤".)

**The function.** Put S = 2Q, K = K(Q) = 84(Q+1)log(1+Q)+4Q, and

G(F,f,λ,w,m) = K F + (1−λ)² ( 3w − (1+S|f|) w²/(S²m) − m ) − 42 m (1+S|f|) log(1+S|f|),

B_1 = min{w, G} if |f| ≤ 1/2,  B_1 = w if |f| > 1/2,

B(F,f,λ,w,m) = inf_{t>0} B_1(tF, tf, tλ, w, m).

> **Theorem 1.** Let Q ≥ 1. Then B: D_Q → [0,∞) has the following properties.
> (i) *(obstacle)* 0 ≤ B ≤ w, and B = w if λ ≤ 0.
> (ii) *(one-step inequality)* B(V) ≥ ½(B(V_+)+B(V_−)) for every admissible splitting.
> (iii) *(size)* B(F,f,λ,w,m) ≤ K(Q) F/λ for λ > 0, and K(Q) ≤ 174 Q log(1+Q).
> (iv) B is even in f, nonincreasing in m, and B(tF,tf,tλ,w,m) = B(F,f,λ,w,m), B(tF,f,λ,tw,tm) = tB(F,f,λ,w,m) for t > 0.
> The same (i), (ii) hold for B_1 (with "λ ≤ 0" replaced by "|1−λ| ≥ 1"), and B_1(F,f,1,w,m) ≤ K(Q)F.

> **Corollary 2.** Let I be a dyadic interval, w a dyadic A_1 weight on I with ⟨w⟩_J ≤ Q ess inf_J w for all dyadic J ⊂ I, φ ∈ L¹(I,w dx), |ε_J| ≤ 1, ψ = Σ_{J⊂I} ε_J(φ,h_J)h_J. Then for λ > 0
> (1/|I|) w{t ∈ I : ψ(t) ≥ λ} ≤ (1/|I|) w{t ∈ I : |ψ(t)| ≥ λ} ≤ K(Q)⟨|φ|w⟩_I/λ.

In the notation of the source: B dominates N_0 (Lemma 4 below), so its induction scheme (4.1)–(4.3) applies with this B.

## 2. Claim ledger

| claim | tag |
|---|---|
| Theorem 1 | [proved] §3 |
| Corollary 2 | [proved] §3, Step 8 |
| B ≥ N_0 (obstacle of source (a), §4) | [proved] Lemma 4 |
| one-step inequality tested on ≈ 10⁷ random and adversarial splittings, Q = 1,…,10⁶; worst case of the second derivative; mutation tests | [numerical], `code_A/verify_supersolution.py`, log `code_A/verify_supersolution.log` (all passed) |
| the symbolic form of the second derivative (formula (5)) | [checked by computer algebra], same script, Part 1 |
| exact function 𝐁_Q, exact C(Q) | open, not claimed |

## 3. Proof

**Idea.** After the substitution y = 1−λ (distance from the level) the unweighted problem is solved by Burkholder's function y²−f²+2F, and the exact function (2.8) of source (b), 1−(λ−F)²/(λ²−f²) for λ > F, is inf_{t>0}[(1−tλ)²−t²f²+2tF]. The function above is its weighted analogue: y² is multiplied by a factor A comparable to w, and f² is replaced by the entropy-like term 42m(1+S|f|)log(1+S|f|). The only dangerous term in the second derivative is 4yA_w dy dw. It is absorbed by the *concavity of A in w*, −2(1+S|f|)y²dw²/(S²m) — the amount of concavity grows linearly in |f| — times the convexity of the entropy term, 42S²m df²/(1+S|f|): the product does not depend on f. The price of the f-dependent concavity is the wrong monotonicity in m, of size m S|f|, and the entropy term pays for it. The logarithm is ∫_{1/Q}^{1} df/f.

Throughout Q ≥ 1, S = 2Q ≥ 2, y = 1−λ, r = S|f|, ρ = 1+r, and

A = A(f,w,m) = 3w − ρw²/(S²m) − m,  so that G = KF + y²A − 42mρ log ρ.  (1)

We work on the larger domain D_S = {m > 0, F ≥ |f|m, m ≤ w ≤ Sm} ⊃ D_Q. The formulas for G, B_1, B make sense there. Note |f| ≤ 1/2 means r ≤ Q, ρ ≤ 1+Q ≤ S.

**Step 1 (elementary bounds).** Let V ∈ D_S, |f| ≤ 1/2. Then

w ≤ A ≤ 3w,  42mρ log ρ ≤ 84 (Q+1)log(1+Q) |f| m ≤ (K−4Q)F.  (2)

*Proof.* ρw²/(S²m) ≤ ρw/S = (1/S+|f|)w ≤ w because w ≤ Sm, S ≥ 2, |f| ≤ 1/2; and m ≤ w. So A ≥ 3w−w−w = w; A ≤ 3w is clear. The function r ↦ (1+r)log(1+r) is convex and vanishes at 0, so for 0 ≤ r ≤ Q it is at most (r/Q)(1+Q)log(1+Q) = 2|f|(1+Q)log(1+Q). Finally |f|m ≤ F. ∎

**Step 2 (obstacle and continuity).** On D_S: 0 ≤ B_1 ≤ w; B_1 = w if |y| ≥ 1 or |f| ≥ 1/2; B_1 is continuous on D_S.
*Proof.* Let |f| ≤ 1/2. By (2), G ≥ 4QF + y²w ≥ 0, so B_1 ≥ 0, and G ≥ w if |y| ≥ 1. If |f| = 1/2, then 4QF ≥ 2Qm = Sm ≥ w, so G ≥ w. Hence min{w,G} = w on |f| = 1/2, which gives continuity across |f| = 1/2. ∎

**Step 3 (monotonicity in m).** If m_1 ≤ m_2 and V_i = (F,f,λ,w,m_i) ∈ D_S, then B_1(V_1) ≥ B_1(V_2).
*Proof.* All V = (F,f,λ,w,m), m_1 ≤ m ≤ m_2, are in D_S. If |f| ≥ 1/2 or |y| ≥ 1, B_1 = w at all of them. Otherwise |f| < 1/2, |y| < 1, and

∂G/∂m = y²(ρw²/(S²m²) − 1) − 42ρ log ρ ≤ (ρ−1) − 42ρ log ρ ≤ 0,

since w ≤ Sm, y² ≤ 1 and ρ log ρ ≥ ρ−1. So min{w,G} is nonincreasing in m. ∎

**Step 4 (concavity of G).** Fix m > 0 and let U_m = {(F,f,λ,w): F ≥ |f|m, m ≤ w ≤ Sm, |f| < 1/2, |1−λ| < 1} (a convex set). Then G(·,m) is concave on every segment contained in U_m along which |dλ| ≤ |df|.
*Proof.* G(F,f,λ,w,m) = mG(F/m,f,λ,w/m,1), so let m = 1. Write σ = w/S ∈ [1/S,1]; then

G = KF + y²A − 42ρ log ρ,  A = 3Sσ − ρσ² − 1.  (3)

Parametrize the segment affinely by τ and first consider a part of it on which f does not change sign. Let β = y′, γ = σ′, e = ρ′ = ±Sf′ (constants); then |β| = |λ′| ≤ |f′| = |e|/S. We have

A′ = 3Sγ − eσ² − 2ρσγ,  A″ = −4eσγ − 2ργ²,  (ρ log ρ)″ = e²/ρ,  (4)

G″ = 2β²A + 4yβA′ + y²A″ − 42e²/ρ.  (5)

Put z = |yγ|. Use 0 ≤ A ≤ 3Sσ ≤ 3S, |y| ≤ 1, σ ≤ 1 and 0 ≤ 3S−2ρσ ≤ 3S (because 2ρσ ≤ 2(1+Q) = 2+S ≤ 2S):

2β²A ≤ 6e²/S;
4yβA′ = 4yβγ(3S−2ρσ) − 4yβeσ² ≤ 12z|e| + 4e²/S;
y²A″ = −4y²eσγ − 2ρy²γ² ≤ 4z|e| − 2ρz².

Hence, with 16z|e| ≤ 2ρz² + 32e²/ρ and 10/S ≤ 10/ρ (ρ ≤ S),

G″ ≤ 10e²/S + 16z|e| − 2ρz² − 42e²/ρ ≤ (10+32−42)e²/ρ = 0.  (6)

If the segment crosses f = 0, then G is concave on both sides and continuous; as a function of |f| (other variables fixed) G has at |f| = 0+ the derivative −S(y²σ²+42) < 0, so the slope of G along the segment jumps down by 2S|f′|(y²σ²+42) ≥ 0 at the crossing. So G is concave on the whole segment. ∎

**Step 5 (concavity of B_1).** Let V_0,V_1 ∈ D_S have the same m, and |λ_1−λ_0| ≤ |f_1−f_0|. Then b(τ) = B_1((1−τ)V_0+τV_1) is concave on [0,1].
*Proof.* The segment lies in D_S (for fixed m this is a convex set). Let ω(τ) be the w-coordinate (affine), h = ω−b ≥ 0, continuous by Step 2, and O = {τ ∈ [0,1]: h(τ) > 0}, relatively open. On O we have |f| < 1/2, |y| < 1 and b = G by Step 2, so h is convex on every component of O (Step 4), and on its closure by continuity. Let τ_0 < τ_1 < τ_2 and let ℓ ≥ 0 be the affine function with ℓ(τ_i) = h(τ_i), i = 0,2. If h(τ_1) = 0, then h(τ_1) ≤ ℓ(τ_1). Otherwise let J ∋ τ_1 be its component in O, c = max(τ_0, inf J), d = min(τ_2, sup J). If c > τ_0, then c = inf J > 0 is not in O and h(c) = 0 ≤ ℓ(c); if c = τ_0, h(c) = ℓ(c). In the same way h(d) ≤ ℓ(d). As h is convex on [c,d], h(τ_1) ≤ ℓ(τ_1). So h is convex and b = ω−h is concave. ∎

**Step 6 (one-step inequality for B_1 on D_Q).** Let (V,V_+,V_−) be an admissible splitting for Q, and let V′_± be V_± with m_± replaced by m = min(m_+,m_−). Then V′_± ∈ D_S: F_± ≥ |f_±|m_± ≥ |f_±|m, w_± ≥ m_± ≥ m, and w_± ≤ w_++w_− = 2w ≤ 2Qm = Sm. (Here the factor 2 in S = 2Q is used: w_± ≤ Qm may fail.) By Step 3, B_1(V_±) ≤ B_1(V′_±), and by Step 5 (V is the midpoint of V′_+ and V′_−, all with the same m), ½(B_1(V′_+)+B_1(V′_−)) ≤ B_1(V). ∎

**Step 7 (the function B).** For t > 0 let δ_tV = (tF,tf,tλ,w,m). δ_t maps D_Q onto itself and admissible splittings to admissible splittings, so each B_1∘δ_t satisfies the one-step inequality, and so does the infimum: B(V) ≥ inf_t ½(B_1(δ_tV_+)+B_1(δ_tV_−)) ≥ ½(B(V_+)+B(V_−)). This is (ii). If λ ≤ 0, then 1−tλ ≥ 1 for every t, so B(V) = w by Step 2; and 0 ≤ B ≤ w. This is (i).
*Size.* For λ = 1 (y = 0): if |f| ≤ 1/2, B_1 ≤ G ≤ KF; if |f| > 1/2, B_1 = w ≤ Qm < 2QF ≤ KF. For λ > 0 take t = 1/λ: B(V) ≤ B_1(δ_{1/λ}V) ≤ KF/λ. Since Q+1 ≤ 2Q and 4Q ≤ (4/log 2)Q log(1+Q), K ≤ (168+5.78)Q log(1+Q). This is (iii). The homogeneities in (iv) are clear (G is homogeneous of degree one in (F,w,m)); monotonicity in m is Step 3 (δ_t does not change w, m). ∎

**Lemma 4 (N_0 ≤ B).** For V ∈ D_Q let N_0(V) be the largest value of (1/|I|)w{x ∈ I: ε(φ,h_I)h_I(x) > λ} over |ε| ≤ 1 and over φ, w that are constant on the two halves of I, with [w]_{A_1} ≤ Q and the data V. Then N_0 ≤ B on D_Q.
*Proof.* Let φ = f±d, w = w_± on I_±; then ε(φ,h_I)h_I = ±εd on I_±. Let V_± = (|f±d|w_±, f±d, λ∓εd, w_±, w_±) ∈ D_Q. (V,V_+,V_−) is an admissible splitting. The set in question is the union of those I_± for which λ_± = λ∓εd < 0, and there B(V_±) = w_± by (i). So the quantity equals ½Σ_{λ_±<0} w_± ≤ ½(B(V_+)+B(V_−)) ≤ B(V). ∎

**Step 8 (Corollary 2).** Fix λ > 0. By homogeneity let λ = 1. For J ∈ 𝒟(I) let ψ_J be the value on J of Σ_{J′⊋J, J′⊂I} ε_{J′}(φ,h_{J′})h_{J′} (ψ_I = 0), and

V_J = (⟨|φ|w⟩_J, ⟨φ⟩_J, 1−ψ_J, ⟨w⟩_J, ess inf_J w).

Then V_J ∈ D_Q (ess inf_J w ≥ ⟨w⟩_J/Q > 0 and ⟨|φ|w⟩_J ≥ |⟨φ⟩_J| ess inf_J w), and (V_J,V_{J_+},V_{J_−}) is an admissible splitting: the values of φ-averages on J_± are ⟨φ⟩_J ± d_J with d_J = (φ,h_J)|J|^{−1/2}, those of ψ are ψ_J ± ε_Jd_J, and the essential infimum over J is the minimum of those over J_±. Iterating the one-step inequality for B_1 over n generations and using B_1 ≥ 0 and B_1(V_J) = ⟨w⟩_J if |ψ_J| ≥ 1,

K⟨|φ|w⟩_I ≥ B_1(V_I) ≥ 2^{−n} Σ_{|J|=2^{−n}|I|} B_1(V_J) ≥ (1/|I|) w{|ψ^{(n)}| ≥ 1},  ψ^{(n)} = Σ_{|J|>2^{−n}|I|} ε_J(φ,h_J)h_J.

(The first inequality: the λ-coordinate of V_I is 1.) This is the claim for finite sums. In general φ ∈ L¹(I,dx) because w ≥ ⟨w⟩_I/Q > 0 a.e., so ψ^{(n)} converges a.e. to ψ (Burkholder's theorem on martingale transforms of L¹-bounded martingales), and for 0 < δ < 1 Fatou's lemma gives w{|ψ| ≥ 1} ≤ liminf_n w{|ψ^{(n)}| ≥ 1−δ} ≤ |I|K⟨|φ|w⟩_I/(1−δ); let δ → 0. ∎

**On the dynamics in the source.** In (4.1) of arXiv:1506.04710 the condition is printed as |y_{1+}−y_{1−}| = |y_{2+}−y_{2−}| with y_1 = λ+f, y_2 = λ−f, i.e. dλ·df = 0; and V = (V_++V_−)/2 is written for all coordinates. This is a misprint: the splitting produced by a multiplier ε_J = ±1 has |dλ| = |df| (Theorem 3.1 there; Lemma 2.1 and Lemma 3.1 of arXiv:1612.03958), "one of y_1, y_2 does not move", which is what "bi-concavity" means there; and the last coordinate is min(m_+,m_−) (Theorem 3.1 there). The literal reading cannot be meant: it allows splittings with df = 0, dλ ≠ 0, and a function B with 0 ≤ B ≤ w that is concave in λ ∈ ℝ is constant in λ, so B = w and no bound by F/λ is possible. Our cone |dλ| ≤ |df| contains all splittings with |dλ| = |df| and those with dλ = 0 ≠ df.

## 4. What this means for the sheet, and what stays open

* Source (a): **answered.** The question was to find 𝔹 with the one-step inequality, N_0 ≤ 𝔹 and the sharp estimate from above. The order is sharp because C(Q) ≥ cQ log Q for ±1 transforms and large Q (Ivanisvili–Volberg, arXiv:1711.10578, abstract and §2; explicit constant 1/432: Osękowski 2021).
* Source (b), weak form of the sheet ("or at least construct a supersolution as in (a) of the sharp size Q log Q"): **answered.** In the coordinates of source (b), x_1 = f, x_2 = −λ, x_3 = F, x_4 = w, x_5 = m, the function B(x_3,x_1,−x_2,x_4,x_5) satisfies Lemma 3.1 of source (b) and equals x_4 for x_2 ≥ 0; hence 𝐁_Q ≤ B.
* **Open:** the exact function 𝐁_Q, the Monge–Ampère boundary value problem, and the exact C(Q). Numerically (not needed here) the true function is much smaller than B; e.g. for Q = 2 lattice computations give C(2) ≈ 4.55, while K(2) ≈ 285.

*Remark (existence versus formula).* By duality the true Bellman function is the least supersolution, so the existence of *some* supersolution of size Q log Q follows from Lerner–Ombrosi–Pérez; the content of the question is an explicit one that proves the estimate.

## 5. Literature

**Read:** arXiv:1506.04710v1 (complete), arXiv:1612.03958v1 (complete); the published version of source (b): Anal. PDE 11 (2018), no. 8, 2089–2109 — its title is *On weak weighted estimates of the martingale transform and a dyadic shift* (the sheet has the arXiv title), §2 (introduction and Bellman part); A. Osękowski, *Weighted inequalities for martingale transforms and stochastic integrals*, Mathematika 63 (2017), 433–450 (author's version; introduction and the structure of the proof).
**Closest known result:** Osękowski 2017, Theorem 1.2: ‖Y‖_{L^{1,∞}(W)} ≤ c[W]_{A_1}log(1+[W]_{A_1})‖X‖_{L¹(W)}. There the special functions are explicit but belong to the *dual L^p estimate* (variables W and its maximal function); the weak-type bound is then obtained by stopping, Chebyshev and extrapolation with p = 1+1/log(1+[W]_{A_1}) ("Our passage … also involves extrapolation-type argument"). There is no function of the variables (F,f,λ,w,m) with the one-step inequality of the weak-type problem itself.
**Searched (21 December 2026):** all works citing source (a) (22 records), source (b) (20 records), Osękowski 2017, Osękowski 2021 and Reznikov–Volberg 2019 (Semantic Scholar and OpenAlex; titles checked, the close ones opened: Ivanisvili–Volberg, arXiv:1711.10578 (lower bound cQ log Q for martingale transforms; no upper Bellman function for this problem), Osękowski, arXiv:2609.14430 (2026, square function), Holmes Fay–Rey–Škreb 2025 and Holmes Fay–Pence–Small–Zhou (sparse operators, unweighted)); arXiv abstracts "Bellman function" & "A_1" (4), "martingale transform" & "weak type" (8), "martingale transform" & weighted & "weak-type" (1), "supersolution" & "Bellman function" & "weak type" (0); web (2 queries). Nothing constructs such a function.
**Verdict.** Theorem 1 (the explicit supersolution): NEW AS FAR AS WE CAN TELL. Corollary 2 (the estimate): KNOWN (Lerner–Ombrosi–Pérez 2009; Osękowski 2017), new proof.
**Credit for the method.** Burkholder's functions and their homogenization by an infimum (as in the exact unweighted function of Nazarov–Reznikov–Vasyunin–Volberg and Osękowski); weights with a concave correction in w are standard in Bellman proofs of weighted L² bounds. New here is the f-dependent concave correction together with the entropy term.

## 6. Where an auditor should attack

1. **Step 4**, inequality (6): signs and constants of the four terms in (5); the bound 0 ≤ 3S−2ρσ ≤ 3S uses ρ ≤ 1+Q, i.e. |f| ≤ 1/2; the direction of the jump at f = 0.
2. **Step 5**: G is used only where B_1 < w; the points with |f| > 1/2 or |y| > 1 on the same segment are harmless because B_1 = w there.
3. **Step 6**: the enlargement w ≤ 2Qm for the replaced points, and that Step 3 is applied on D_S (all intermediate m are allowed).
4. **Step 2**: G ≥ w on |f| = 1/2 needs the term 4QF in K.
5. The reading of the dynamics of the source (end of §3).

## 7. Proposed text for the sheet (LaTeX)

```latex
\textbf{Our progress:} (a) and the weak form of (b) solved (explicit supersolution of the sharp size); exact function open.

\begin{theorem*}[explicit supersolution]
Let $Q\ge1$, $S=2Q$, $K=84(Q+1)\log(1+Q)+4Q$. For $V=(F,f,\lambda,w,m)$, $F\ge|f|m$, $0<m\le w\le Qm$, put
\[
G=KF+(1-\lambda)^2\Bigl(3w-\frac{(1+S|f|)w^2}{S^2m}-m\Bigr)-42\,m(1+S|f|)\log(1+S|f|),
\]
$B_1=\min\{w,G\}$ if $|f|\le\frac12$, $B_1=w$ if $|f|>\frac12$, and $B(F,f,\lambda,w,m)=\inf_{t>0}B_1(tF,tf,t\lambda,w,m)$.
Then $0\le B\le w$, $B=w$ for $\lambda\le0$, $B\le KF/\lambda\le174\,Q\log(1+Q)\,F/\lambda$ for $\lambda>0$, and
$B(V)\ge\frac12(B(V_+)+B(V_-))$ whenever $F,f,\lambda,w$ are the means of those of $V_\pm$, $m=\min(m_+,m_-)$ and
$|\lambda_+-\lambda_-|\le|f_+-f_-|$. Consequently $C(Q)\le174\,Q\log(1+Q)$, by one Bellman function.
\end{theorem*}
\begin{proof}[Proof in brief]
Put $y=1-\lambda$, $\rho=1+S|f|$, $m=1$, $w=S\sigma$. On the set where $B_1<w$ one has $|f|<\frac12$, $|y|<1$, and along a
segment with $|dy|\le|df|$, $e=d\rho$,
\[
G''\le \frac{10e^2}{S}+16|e||y\,d\sigma|-2\rho|y\,d\sigma|^2-\frac{42e^2}{\rho}\le0 .
\]
So $B_1$ is concave on such segments for fixed $m$, also for $m\le w\le2Qm$. Moreover
$\partial_mG\le(\rho-1)-42\rho\log\rho\le0$. Replacing $m_\pm$ by $m=\min(m_+,m_-)$ increases $B_1(V_\pm)$ and keeps
$w_\pm\le2w\le2Qm$; this gives the one-step inequality for $B_1$, and an infimum of supersolutions is a supersolution.
\end{proof}
\textbf{Novelty and credit.} The bound $C(Q)\lesssim Q\log Q$ is due to Lerner, Ombrosi and P\'erez; Os\k{e}kowski
\cite{Os17} proved it with explicit Bellman functions for the dual $L^p$ problem and an extrapolation argument. The function
above is, as far as we know, the first explicit supersolution of the weak-type problem itself. For $w\equiv1$ the construction
reduces to the homogenization $\inf_t[(1-t\lambda)^2-t^2f^2+2tF]$ of Burkholder's function, which is the exact function (2.8) of \cite{NRVV18}.

\textbf{What remains.} The exact function $\mathbf B_Q$ and $C(Q)$.

\bibitem{Os17} A.~Os\k{e}kowski, \emph{Weighted inequalities for martingale transforms and stochastic integrals},
Mathematika \textbf{63} (2017), no.~2, 433--450; DOI 10.1112/S0025579316000322.
```

Also for the sheet: the published title of \cite{NRVV18} is *On weak weighted estimates of the martingale transform and a dyadic shift*; and the condition "|y_{1+}−y_{1−}| = |y_{2+}−y_{2−}|" quoted in the precise restatement (a) should be replaced by |λ_+−λ_−| = |f_+−f_−|, with m = min(m_+,m_−) (see the end of §3).

---

## Errata after the audit (22 December 2026)

Required by `audit_hostile_A.md` (F1–F5). No change in the mathematics of §§1–3.

* **E1 (F1).** §7, "For w ≡ 1 the construction reduces to the homogenization … of Burkholder's function" is wrong: for Q = 1, w = m = 1 one has G = KF+y²(3−(1+2|f|)/4−1)−42(1+2|f|)log(1+2|f|). Read "the construction is modelled on".
* **E2 (F2).** (2.8), Lemma 3.1, §3.2 are numbers of arXiv:1612.03958v1. In the published version (Anal. PDE 11 (2018), 2089–2109) the exact unweighted function is Theorem 2.14, (2-19), credited there to Reznikov, Vasyunin and Volberg (2013), and the one-step inequality is Theorem 2.7; it is stated there for f_± = f±a, λ_± = λ±ta or λ∓ta, 0 ≤ t ≤ 1, m = min(m_+,m_−), i.e. for the admissible splittings of §1. The remark in §5 that the sheet has the arXiv title of source (b) is wrong.
* **E3 (F4).** §4: arXiv:1711.10578 uses multipliers with values −1 and 0 ((3.2) there), not ±1; as a lower bound for the class |ε_J| ≤ 1 it is what is needed here. For signs: Osękowski 2021.
* **E4 (F5).** B_1 itself, which is given in closed form, dominates N_0: in the proof of Lemma 4, λ_± < 0 gives 1−λ_± > 1, hence B_1(V_±) = w_±. With the one-step inequality and B_1(F,f,1,w,m) ≤ KF this already proves the weak-type estimate; the infimum over t only makes the function homogeneous.
* Lemma 4 holds with the same proof if φ is not constant on the two halves of I.
