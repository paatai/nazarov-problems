Curated by Paata Ivanisvili

# N141 / N142: the finite-dimensional core FD-Q3 (constructor A)

Started: Tuesday 29 December 2026, 16:15 PT. Status line: IN PROGRESS (nothing claimed yet).

## 0. Setting

K ⊂ B_2^m compact, convex, symmetric.
d(K) = inf_{b≥0,|b|_2=1} max_{v∈K} Σ b_j|v_j|,  L(K) = sup_{a≥0,|a|_2=1} inf{λ : ∃ v∈λK, |v_j| ≥ a_j ∀j}.
FD-Q3: is there φ with L(K) ≤ φ(d(K)) for all m and all K?

Dual norm: ‖x‖ = max_{v∈K}⟨x,v⟩ ≤ |x|_2. d(K) ≥ c ⟺ for every b ≥ 0 there are signs s with ‖sb‖ ≥ c|b|_2.
L(K) > Λ ⟺ there is a ≥ 0, |a|_2 = 1, such that for every sign vector τ there is b^τ ≥ 0 with ⟨a,b^τ⟩ = 1 and ‖τb^τ‖ < 1/Λ.

## 1. Log of steps

(16:20 PT) read the two briefs, the sheets of N141 and N142.

(16:55 PT) Reformulation check [proved, elementary]. Let p_j = a_j^2 (probability on Ω={1..m}), write v_j = a_j f_j. Then
L(K) > Λ at the target a ⟺ no f ∈ ΛK has |f| ≥ 1 everywhere ⟺ for every sign function s on Ω there is a probability measure μ_s with
|∫ s f dμ_s| ≤ 1/Λ for all f ∈ K (separation = minimax). (D) ⟺ for all b ≥ 0 some f ∈ K has ∫ b|f| dp ≥ c|b|_2, |f|_2 ≤ 1. The largest K for given
(μ_s) is {f : |f|_2 ≤ 1, |∫ s f dμ_s| ≤ 1/Λ ∀ s}; its dual ball is conv(B_2 ∪ {±Λ x^s}), x^s = s·dμ_s/dp. So the coordinator's reformulation is right.

Online game (adversary sees the state u) [heuristic, re-derived]: with U(t) = ∫(t-|u|)_+ dp, a repair of mass μ to the level b costs b(Aμ)^{1/2} and lowers U(t)
by μb for all t ≥ b; the adversary (martingale moves, energy A b^2 μ) can restore U only for t ≤ Ab. If U(A^{k+1}) ≥ Λ A^{-k} U(A^k)^{1/2} the repairer pays ≥ Λ.
So an ADAPTIVE adversary wins with Λ ≈ (log m)^c. For a fixed body the answer f_b depends on b only; everything depends on this difference.

(17:20 PT) Structural observations for a positive answer.

O1 [proved modulo routine]. (D) for all b gives large norms for MOST signs. Let v_A ∈ K be the vector for b = 1_A. If F ⊂ {±1}^m is the set of ε with
‖ε‖ small, F cannot shatter A (the pattern sign v_A|_A is missing), so |F| is tiny by Sauer–Shelah. (The spill-over of v_A off A needs an extra argument.) So (D)
is morally the cotype-type condition (D'): E‖Σ ε_j b_j e_j‖ ≥ c'|b|_2 for all b ≥ 0.

O2 [heuristic → proved parts]. LINEARIZATION. By (D') and Elton–Pajor/Mendelson–Vershynin a proportional σ ⊂ A has: every s ∈ {±1}^σ lifts to
F(s) ∈ C|A|^{1/2}K with F(s)|_σ = s, F odd. The noise operator gives V_s = ρ^{-1}T_ρF(s) ∈ (C/ρ)|A|^{1/2}K, V_s|_σ = s, and
V_s = L(s) + E_s with L LINEAR (degree-1 part of F), E_s|L(s)|^2 ≤ C|A|, E_s|E_s|^2 ≤ Cρ^4|A|. So up to a small L^2 error K contains random-sign images
L(s) of cubes by linear maps, with cost only 1/ρ. Since the masses of the failing sets decrease doubly exponentially, ρ = ρ_r → 0 is affordable.
Consequence: one linear map 𝐋 on all of R^Ω with diagonal 1, HS-norm ≤ C, and 𝐋(sa) ∈ CK + (small ball) for most signs s.

O3 [proved, elementary]. If a matrix L has L_jj ≥ c and columns of norm ≤ 1, then the ellipsoid L(B_2) ∩ B_2 (up to √2) satisfies (D) with constant c/2
(random signs), hence is large by Bang–Nazarov. Gap: O2 gives L(sa) ∈ CK only for typical s, the Bang solution uses special s.

O4 [proved, example]. LOCAL REPAIR IS IMPOSSIBLE EVEN FOR ELLIPSOIDS: tree, L e_j = e_j + Σ_{children} g e_child with all sizes g = 2^{-i} (A 4^i/i^2 children each
sign), u = 0 at the root, u = 1 elsewhere: every correction of the root by ξ ∈ [1,V^{-1/2}] kills ≫ 1 children, and so on. So any proof must choose the
solution globally (Bang's maximum), not by corrections of an arbitrary first approximation.

(18:05 PT) MAIN IDEA FOR A COUNTEREXAMPLE [heuristic, to be checked]: "random guess + decoding" on TWO levels with N = exp(poly(n)).

Sites: I (n sites, total mass 1/2) and J (N sites, total mass 1/2, N ≥ exp(poly n)). K = conv of
  (z, G(z)), z ∈ R^I,   and   (H(y), y), y ∈ R^J   (so (D) is trivial, with d ≥ c(A), if |G(z)|_2 ≤ A|z|_2, |H(y)|_2 ≤ A|y|_2 in the normalized L^2 norms).
- G(z) = RANDOM function on J, independent for different z of a net; site distribution P(|G(z)_j| ~ 2^{-i}·(amplitude of z)) ~ A 4^i(density of z at this
  amplitude)/(1+i)^2. Because N ≫ exp(n), a union bound over all configurations z_1..z_k shows: every combination Σλ_iG(z_i) (+ earlier known terms) is small on
  a set of sites of positive density; a repair of a set of density w in I (any amplitude) creates failures of density ≥ A'w ≥ w in J.
- H(y) = DECODING: y must be large on the failing set Z ⊂ J of the present state; since J is exponentially larger than I, Z (even a part of it, even with padding)
  determines the whole state on I (list decoding of a random code, short list). H(y) := ∓(state on I) on a set of density ~|y|^2, so it kills these sites.
- Heuristic result: every round costs ≥ w_0^{1/2} and makes no progress, so L(K) → ∞ with d(K) ≥ c(A) fixed (Λ up to a small power of n = a power of log N, in
  agreement with the logarithmic theorem).
Why information theory allows this: failing sites of J carry ≫ n bits. (With all sites of comparable mass an entropy count seems to favour the repairer.)

(18:20 PT) The two-level idea FAILS in the form above [fails: averaging]. Reasons, both proved:
F1. Random G is useless: the repairer averages z = (1/k)Σ z_i over z_i near z; independent G(z_i) average to size A/√k. Dual form: a certificate x^s = (ξ,η) needs
    ⟨η,G(z)⟩ = -⟨ξ,z⟩ + O(|z|/Λ) for ALL z, so η is correlated with G(z) for all z in a cap; if the G(z) are nearly orthogonal this contradicts Bessel.
F2. Counting. Let H: ℓ_2^M → R^n be ANY map with |H(y)| ≤ A|y| and K_1 = conv{(H(y),y): |y| ≤ 1}. If M > 4A^2(20Λ)^n, then (0,e_c) ∈ ΛK_1 for some c
    (all c outside a set of 4A^2(20Λ)^n indices). Proof: otherwise for every c there is (ξ_c,η_c) with |⟨ξ_c,H(y)⟩+⟨η_c,y⟩| ≤ |y| for all y, ⟨η_c,e_c⟩ ≥ Λ;
    then |ξ_c| ≤ Λ/A w.l.o.g.; more than 4A^2 of the ξ_c lie within 1/(10A) of each other, so the corresponding η's differ by ≤ 2.1 in norm and one
    η has > 4A^2 coordinates ≥ Λ-2.1, against |η| ≤ A|ξ|+1.
    Sharper (sparse recovery): only about exp(cn/Λ^2) of the e_c can be "robustly damaging".
So spill-over that depends on a lot of information can be averaged away; the damage that survives all convex combinations is "nearly linear".

(18:55 PT) O5 [heuristic, promising tool]. SUBGAUSSIAN SOLUTIONS. If T = 𝐋D_a satisfies E‖Tg‖_K ≤ C (O2) and t is any O(1)-subgaussian random vector
(mean 0, E e^{⟨t,y⟩} ≤ e^{C|y|^2}), then E‖Tt‖_K ≤ C'E‖Tg‖_K ≤ C'' by Talagrand's comparison (majorizing measures). So repairs made with FRESH
RANDOM SIGNS, each site used O(1) times, cost O(1) IN TOTAL, whatever the number of rounds. For one fixed linear T the scheme "random start t_0 = M g, then
repair the failing sites with fresh signs" is a subcritical branching process (each repair kills ≲ A/M further sites), because u = Tt_0 has density ≤ 1/M per
site and the adversary (= the fixed T) does not know t_0. This should give for a fixed T a random solution |(Tt)_j| ≥ c a_j, i.e. "Bang + Banaszczyk".
Remaining difficulty: K contains Tt only up to an L^2 error ε (cost C(ε)); the error may kill a set of mass ε^2 which is chosen AFTER t; to repair it one must
query K with a new b that reveals information on t.
O6 [heuristic] information count: a query that covers a failing set of density w by a set of density β reveals ≈ w log(1/β) (per site of Ω), a kill needs
≈ log M per site (u has spread M). So w_{k+1} ≈ w_k log(1/β_k)/log M, cost β_k^{1/2}: this works down to w ≈ exp(-M^c) and reproduces the known bound
L(K) ≤ (log m)^C; below this density one failing site carries more bits than log M and the count no longer helps.

(19:25 PT) KEY REDUCTION (flat target a = m^{-1/2}(1,...,1)) — [proof sketched, every step standard].
R1. (D) with constant c ⟹ for every A ⊂ Ω there is σ ⊂ A, |σ| ≥ c_1|A|, and a map F_A: {±1}^σ → C_1|A|^{1/2}K with F_A(s)_j = s_j for all j ∈ σ, all s.
    Proof idea: apply (D) to 1_B/|B|^{1/2} for all B ⊂ A with |B| = β|A|, β = β(c) small. v_B is ≥ (c/2)|B|^{-1/2} on B' ⊂ B, |B'| ≥ c^2|B|/4, and
    {|v_B| ≥ (c/2)|B|^{-1/2}} has ≤ 4|B|/c^2 points; counting pairs shows log N(P_AK, (c/10)B_2) ≥ c_3|A|. Mendelson–Vershynin (entropy vs. combinatorial
    dimension) ⟹ a proportional coordinate projection of P_AK contains a cube of side c_5|A|^{-1/2}. No K-convexity, no typical signs.
R2. Iterate: A_0 = Ω, σ_i ⊂ A_i, A_{i+1} = A_i∖σ_i. Then |A_i| ≤ (1-c_1)^i m, the costs are a geometric series, and
        F(s) = Σ_i F_{A_i}(s|_{σ_i}) ∈ C_2 m^{1/2}K for ALL s ∈ {±1}^Ω,   F(s)_j = s_j + h_j(s),  h_j does not depend on s_j,  Σ_j F(s)_j^2 ≤ C_2^2 m.
R3. So FD-Q3 for flat a follows from
  (P) If F: {±1}^m → R^m, F(s)_j = s_j + h_j(s), ∂_jh_j = 0, |F(s)|_2^2 ≤ C^2m for all s, then some signed measure ν, ‖ν‖ ≤ C'(C), has |∫F_j dν| ≥ 1 ∀j.
  F is fixed BEFORE s is chosen: the "adversary" is no longer adaptive. Plan for (P): multilinear extension, F(ρt)/ρ with t uniform in [-1,1]^m: site j is
  t_j + (independent of t_j), so P(|v_j| < δ) ≤ δ; repair failing sites by moving t_j by ±2δ; expected number of new failures per repair ≲ Cδ/θ^2 (θ = relative lowering of the
  threshold): subcritical. Difficulties: conditioning, degenerate Jacobians.

(20:05 PT) On problem (P). Notation: F(X)_j = X_j + h_j(X_{≠j}) multilinear on [-1,1]^m, K_j(X) = Σ_i|∂_jF_i(X)|^2 (column j, does not depend on X_j).
P1 [proved]. After the noise T_ρ: Σ_jK_j(X) ≤ C_ρ m for EVERY X (Bessel for the orthonormal functions (s_j-ρX_j)/√(1-ρ²X_j²) of the product measure with mean ρX).
P2 [proved]. First round is subcritical: for X uniform, P(|v_j|<w) ≤ w and E[1_{|v_j|<w}K_j] ≤ wE K_j, because K_j does not depend on X_j. So repairing all
    failing sites once by ±Kw produces only a failing mass ≲ C(K)w^2. The difficulty is the second round (the law of X given the history).
P3 [plan, linear F = 𝐋]. Gibbs measure ν ∝ Π_iψ(v_i)·γ with ψ = 0 on |v| ≤ w/2, ψ = 1 for |v| ≥ w, ∫(ψ'^2/ψ-ψ'')_+ ≤ C/w. The density φ_j(y) of v_j satisfies
    (ln φ_j)'' ≥ -E_y[V''(X_j) + Σ_i(∂_jF_i)^2U''(v_i)], U = -ln ψ (variance term ≥ 0; F is linear in X_j). With bounded columns this keeps all
    densities bounded for small w (cavity/LLL induction), hence Π ψ(v_i) ≠ 0 somewhere, i.e. a solution. Columns are uniformly bounded in the linear case.
P4 [difficulty, nonlinear F]. K_j(X) ≤ C only for most j at each X ("address functions": the exceptional j depends on X). A trap is conceivable: the Gibbs
    measure may prefer X for which an exceptional j_0 fails. Needs: a better choice of F, or a different measure.

(18:20 PT; the times of the last three entries were written ~40-120 min too late) New points on (P).
P5 [proved, trivial but important]. Only NON-EMPTINESS of the good set is needed, and the sets A_k may be chosen depending on the MEASURE (law of X), not on the
    realized X. So no information about X leaks into the choice of F_{A_k}. Scheme: S_k = sites already served, ν_k = a law of the old variables for which all sites in S_k
    are good, A_k = Ω∖S_k deterministic; add new independent variables X^{(k)} with F_{A_k}; cost Σ|A_k|^{1/2} = geometric series.
P6 [heuristic count]. If all v_i, i ∈ S_k, have density ≤ D near ±w under ν_k, then with amplitude ξ, w ≪ ξ ≪ √w, the new variables serve all but a w/ξ-fraction of
    A_k and damage at most CDξ^2|A_k|/(θw) ≪ |A_k| old sites. So |A_{k+1}| ≤ ε|A_k|. What is missing: a class of laws ν with density bounds which is stable under
    conditioning on "no failure".
P7 [fails as stated]. The convexity estimate (ln φ_j)'' ≥ -E_y[V''+Σβ_i^2U''(v_i)] of P3 gives only D ≤ C·K_j/w (it throws away the variance term), so P(|v_j|<w) is not
    shown to be small. P3 is therefore NOT a proof yet, even for linear F.

(19:05 PT) Direction decided: POSITIVE answer via (P). State of the argument for (P):
P8 [proved for finite range]. If every h_j depends on ≤ Δ variables and every variable enters ≤ Δ of the h_j, (P) holds with w ~ 1/(3Δ^2) by the Lovász local lemma
    (X uniform on [-1,1]^m, events |v_j| < w have probability ≤ w because X_j is independent of h_j(X_{≠j})), for nonlinear F too, uniformly in m.
P9 [key for dense systems, heuristic]. Only ℓ^2-influences are bounded: Σ_i|∂_jF_i|^2 ≤ C (after T_ρ and after discarding bad columns), the ℓ^1-sums are not. Use repairs with
    FRESH SYMMETRIC SIGNS: for multilinear f, E_r f(X+r)^2 = Σ_S r^{2S}(∂_Sf(X))^2, first-order terms vanish, so the effect of a set of repairs on any smooth
    functional is controlled by Σ_j r_j^2|∂_jF_i|^2 — dimension free. A repair of j (size r ∈ ±[Kw,2Kw]) spoils a fresh site i with probability ≲ w (needs |∂_jF_i| ≥ θ/K,
    at most CK^2/θ^2 such i) and a site visited before with probability ≲ 1/K (needs |∂_jF_i| ≥ 1/5, at most 25C such i). So the branching number is
    ≲ CK^2w/θ^2 + C/K < 1.
P10 [open points of the proof]. (i) quenched version: replace "fresh site has density ≤ 1" by a count of chains i_0→i_1→… of near-failing sites at the random start;
    (ii) sites with exceptionally large columns K_j(X) (rare: hypercontractivity gives P(K_j ≥ t) ≤ C t^{-q/2}, q = 1+ρ^{-2}); (iii) targets a that are not flat.

(18:50 PT) A CLEAN TOOL [proved below in the bounded-row case].
P11. DIFFUSION + LYAPUNOV FUNCTION. Let F: [-1,1]^m → R^m be multilinear, ∂_jF_j = 1, rows bounded: Σ_j(∂_jF_i(X))^2 ≤ R for all i, X. Let χ be a bump: χ = 1 on |y| ≤ 1,
    χ = 0 for |y| ≥ 2. Run dX_j = χ(v_j/w)^{1/2}dB_j, v = F(X). No Itô drift, because F is multilinear. Take φ even, bounded, φ'' = -1 on |y| ≤ 2, 0 ≤ φ'' ≤ 1/(4R) outside
    (possible: spread the positive curvature over a length ~ 8R). For site j_0 put λ = Σ_n (W^T/(2R))^nδ_{j_0}, W_{ij} = sup-type bound for (∂_jF_i)^2 [for constant W; in general use the
    function λ(X)]. Then Σλ_i ≤ 2, W^Tλ ≤ 2Rλ, and Φ = Σλ_iφ(v_i/w) satisfies LΦ ≤ -(1/4w^2)Σλ_jχ_j. Hence E∫χ_{j_0}dt ≤ C(R)w^2 for EVERY site and EVERY starting
    point; by Khasminskii the activity time of each coordinate has exponential tails on the scale w^2, and P(|X_j - X_j(0)| > 1/2) ≤ 2e^{-c/w}.
    When the process stops, |v_j| ≥ w at all sites whose coordinate stayed in [-1,1].
    So w ~ 1/ln m serves ALL sites: this gives L(K) ≤ C(c) ln(em) (better power than on the sheet) as soon as the rows are bounded. For fixed w a fraction e^{-c/w} of
    over-budget sites remains.
P12 [difficulty]. Remove the over-budget sites (a "local lemma" for dense, ℓ^2-bounded dependencies); rows are bounded only if |F_i(s)| ≤ C for all s, i.

(19:20 PT) Further tools and a stronger target.
P13 [proved]. INTERIOR MINIMUM. J(v) = Σ_j(|v_j|-a_j)^2. If v minimizes J over MK and v ∈ (M/2)K, then |v_j| ≥ (c²/8)a_j for ALL j. (Test v ± tk, k from (D) for the
    failing set B, t = c|a_B|: the mean of J drops by ≥ ½c²|a_B|².) So a counterexample needs J-minimizers on the boundary of MK for all M ≤ Λ.
P14 [proved for free moves]. For v = F(t), t ∈ [-1,1]^m (F from R2): at a minimum of J every site with |t_j| < 1 (unsaturated) and column K_j ≤ K has |v_j| ≥ c/(1+K):
    the test ±ξe_j costs only ξ²K_j and gains 2ξ. Only SATURATED sites can fail.
P15 [plan, strong improvement]. LARGE BUDGETS FOR SMALL SETS. A set D of density V may use own variables in a range Λ = V^{-1/4} at the small cost ΛV^{1/2}. If the activity times have
    exponential tails (P11), the failing density goes from V to exp(-V^{-1/4}) in one phase, while the threshold drops by a fixed factor M_2. The number of phases is then
    ~ log* m, i.e. L(K) ≤ C(c)^{log* m} instead of (ln m)^{γ/2}. Environment: outside D all sites are ≥ M_2 × (new threshold), so the activity stays localized:
    |D_{l+1}| ≤ (CR/M_2²)|D_l|. Needed: rows Σ_j(∂_jG_i)^2 bounded for the functions G_D used. For i ∈ σ the row of its own function is exactly 1.

(19:35 PT) P15 has a gap [fails: the sites that are pushed down one after another need new own variables one after another, cost Σ|D_l|^{1/2} instead of |∪D_l|^{1/2}].
P16. LOCAL LEMMA FOR DENSE (ℓ²-bounded) SYSTEMS — union bound over update sequences [plan with all steps; linear F].
  v = 𝐋X, 𝐋_jj = 1, columns |𝐋e_j|² ≤ C. X(0) uniform on [-1,1]^m. A site is failing if |v| < w at the start, or |v| < w/2 later. Update a failing site k:
  X_k → X_k + ξ, ξ uniform on ±[Kw,2Kw], fresh. For a FIXED sequence (k_1,…,k_T) all states are explicit functions of the independent variables X(0), ξ_1..ξ_T.
  Event E_t: v_{k_t} ∈ (-w,w) before step t; own variable y_t = the last update of k_t (or X_{k_t}(0)). Jacobian matrix M = (∂v_{k_t}/∂y_{t'}) has unit diagonal; by
  restricted invertibility a proportional set J of steps is well-conditioned, so P(∩E_t) ≤ (C/K)^{c|J|} (factor w for first visits). A step that is not a root needs a change
  |Δ| ≥ w/2 (first visit) or ≥ (K-2)w (repeated visit) caused by the previous updates; by Chebyshev/Hoeffding this gives the summable weights Σ_k(𝐋_{k k_r})² ≤ C.
  So Σ_{sequences} P < ∞ if K = K(C) is large and then w = w(C,K) small: the process stops, all |v_j| ≥ w/2, each |X_j| bounded? (number of updates of one site has
  exponential tails; add the bad events |X_j| > 2 to the list).
Consequence if P16 is completed: FD-Q3 with a bound depending on c and on the K-CONVEXITY constant of the space (R1 + linear part of F is then in CK), i.e. a counterexample
must contain ℓ_1^n uniformly. Known classes on the sheet (2-convex norms, L^1, C(T)) do not contain this one.

(18:55 PT real time) MASTER PLAN for a full positive answer [plan; the union bound makes ADAPTIVE choices harmless].
Observation: in a union bound over all possible histories (sets B_1,B_2,…) the functions F_{B_n} are FIXED for a fixed history, although K chose them "knowing" B_n. The information
in B_n is paid for by P(B_n); what is needed is only: under the random start, near-failure at a set A of sites has probability ≤ (C w^{c})^{|A|} for ARBITRARY centres.
Round n: B_n = set of bad sites, fresh Y^n uniform on [-1,1]^{B_n}, add α_n ρ_n^{-1}F_{B_n}(ρ_nY^n) = α_n(𝐋_{B_n}Y^n + E_{B_n}(Y^n)); cost C α_n ρ_n^{-1}(|B_n|/m)^{1/2}.
  own coefficient of Y^n_j at j is α_n; Σ_i|(𝐋_B)_{ij}|² ≤ C on average; by hypercontractivity P(|E_{B,i}| ≥ θ) ≤ (ρ^{1/2}‖F_{B,i}‖_2/θ)^{1+1/ρ}, so for ρ_n = (|B_n|/m)^{1/8} the sites where
  the nonlinear error exceeds θ_n form a set of density ≪ |B_n|/m; they are put into B_{n+1}. No K-convexity is needed.
B_{n+1} = sites with |v_i| < threshold after round n, plus the exceptional sites. Want E|B_{n+1}| ≤ δ|B_n|. Then Σ cost < ∞.
To do: (1) exact bookkeeping of thresholds (many sites that are pushed only slightly: energy instead of cardinality); (2) the joint small-ball estimate with degenerate rows (restricted
invertibility); (3) sites with large rows; (4) weights a; (5) infinite systems (N142): all steps are norm-convergent series, so the infinite case should be included.

(19:35 PT real time) Analysis of the master plan.
M1 [proved, key trick]. REPEATED FAILURES ARE FREE OF CYCLES. If the site i is bad before round n_1, gets the fresh own push α τ_i (exact value on σ, no influence of the other
    fresh variables of the same function on i), and is bad again before round n_2, then v_i(n_2)-v_i(n_1) = ατ_i + (terms with fresh variables of rounds in (n_1,n_2)). Both values
    lie in (-w,w), so τ_i lies in a window of relative length 2w/α whose centre depends only on LATER variables. The system is triangular: for a fixed history all these events
    have joint probability ≤ Π(2w/α). No linearity, no bound of operator norms, no K-convexity.
M2 [proved]. For fixed t the spill of F_B(t) has ℓ²-norm² ≤ C|B| (all t), so at most C(α/θw)²|B| sites move by ≥ θw.
M3 [idea]. DENSITY RESTORING (as in query-to-communication lifting): condition on the exact history; if the deficiency of the law of the environment grows by H, fix the values of
    ≤ H/(const·ln(1/w)) further ("compromised") sites; the law of the other sites is again blockwise dense. The compromised sites are treated together with the bad ones in the
    next round. Expected deficiency per round ≤ ε|B_n| ln(1/w), so |B_n| decays geometrically.
M4 [obstacle]. Many sites may be moved by tiny amounts; thresholds must be lowered by θ_n with Σθ_n < ∞ while the ratio is C(K/θ_n)²w^{ρ}; so M1–M3 alone give failing density
    e^{-w^{-c}} at bounded cost (again L(K) ≤ (ln m)^{C}, but now with C not depending on c?). To pass below this density slightly deficient sites have to be corrected by the own variables of the FIXED
    global function F_Ω (no extra cost), whose influence matrix is not adapted to the history.

(real time 19:10 PT) M5 [proved, with M1]. All events can be made "repeated": start with v = 0, push only bad sites, L_1 = L_1(c,δ) blocks per super-round, group the events by the delay κ of the own
    push; for each κ the system is triangular; so for a fixed history P ≤ Π(4w/α)^{1/L_1}. No density assumption on the start is needed.
M6 [obstacle, precise form]. The union bound over histories loses a factor exp(g·m), g = (4w/α)^{1/L_1}, in the first round; so it controls |B_n| only down to |B_n| ~ gm·(…);
    conditional versions (density restoring) lose the small biases accumulated on ALL sites. A "local" argument (as in the local lemma) is needed for deep levels.
M7 [idea]. FUNCTIONALS WITH AN AUXILIARY MAXIMUM: if Ξ(s) = max_φ[Ψ_φ(s) - pen(φ)] and s* maximizes Ξ over {±1}^m, then s* is a local maximum of Ψ_{φ*} for the optimal φ*. So
    parameters can be adapted to the solution without any continuity, as long as they are chosen by a MAXIMUM. (For linear F with bounded norm this would give |v_j| ≥ w for all j,
    if exceptional sites could be given larger weights b_j ~ w|(𝐋^T(bs))_j| in this way.)

(real time 19:25 PT) THEOREM CANDIDATE with a complete proof scheme (every step checked on paper once):
**Theorem T.** L(K) ≤ C(c)·κ(K)·(ln em)^{1/2} for d(K) ≥ c, κ(K) = K-convexity constant of (R^m,‖·‖_K) ≤ C ln(em) (Pisier). So L(K) ≤ C(c)(ln em)^{3/2}: the exponent does not depend on c
(sheet: γ/2 > 1+2log_2(1/c)); and L(K) ≤ C(c,κ)(ln em)^{1/2} for B-convex norms.
Steps. T1 (lifting theorem, any weight b): F_b: {±1}^m → C_0|b|K, F_b(s)_j = b_js_j + h_j(s), h_j independent of s_j. T2: columns c_j(b) = E s_jF_b(s): (c_j)_j = b_j, Σ|c_j|² ≤ C_0²|b|²,
E‖Σg_jc_j‖_K ≤ Cκ|b|. T3 (Brouwer): F_b can be chosen continuous in b (partition of unity), so there is b ≥ a, |b| ≤ C(c), with |c_j|² ≤ C_1b_j² and a_j²T_j(b) ≤ b_j², where
T = (I-Q)^{-1}M, M_i = 2C_1+R_i, R_i = Σ_j(c_j)_i²a_j²/(a_i²b_j²), Q_ij = (c_j)_i²a_j²/(2M_ia_i²b_j²). T4 (diffusion): dX_j = χ(u_j/w)^{1/2}(a_j/b_j)dB_j, u_i = a_i^{-1}Σ_j(c_j)_iX_j. Lyapunov function
Σλ_iφ_i(u_i/w) with λ = Σ_n(Q^T)^nδ_j gives E τ_j ≤ Cw²T_j from every state, P(τ_j ≥ b_j²/a_j²) ≤ 2e^{-c/w²}. T5: w² = c/ln(em): with probability ≥ 1/2 all τ_j ≤ b_j²/a_j², then X is
1-subgaussian and E‖Σ X_jc_j‖_K ≤ C E‖Σg_jc_j‖_K by Talagrand's comparison theorem; all sites end with |u_i| ≥ w.
To improve: unbounded activity times are harmless in spaces of finite cotype if the rare long activities are "independent enough" (predictable contraction principle + Maurey's theorem on
operators from C(K) into cotype-q spaces). That would give L(K) ≤ C(c,κ), i.e. a counterexample to FD-Q3 would have to contain ℓ_1^n uniformly.

(real time ~19:30 PT) **THEOREM U (full answer for UMD spaces) — proof scheme complete.**
If d(K) ≥ c and the norm ‖·‖_K has UMD constant ≤ β, then L(K) ≤ C(c,β), independent of m. Consequence: N141 and N142 have positive answers for every UMD Banach space X
(they are reflexive, so the coefficient body is closed) and every system with Bessel's inequality.
Proof = Theorem T without budgets: the diffusion runs until all sites are good (it converges a.s.); E τ_j^p ≤ C_p(w²T_j)^p from every state (Khasminskii); X = Σ_j∫σ_jdB_j e_j;
one-sided decoupling (UMD) replaces B by an independent copy B~; given the activity times τ, Σ_j√(τ_j)(a_j/b_j) g_jc_j is Gaussian with a random profile; UMD ⟹ cotype q < ∞, Maurey–Pietsch:
E_g‖Σα_jg_jc_j‖ ≤ Cℓ(Σμ_jα_j^r)^{1/r} with a FIXED probability μ, so the expectation over τ is ≤ C w·C(c,β). Also K-convexity constant ≤ β, so ℓ = E‖Σg_jc_j‖ ≤ C(c,β). Take w = 1.
Simplification for Theorem T: if all brackets are ≤ 1, X = E[W(1)|·] by Knight's theorem, so E N(X) ≤ E N(g) for every norm N (no majorizing measures).

(real time ~19:45 PT) SIMPLIFICATIONS AND A STRONGER THEOREM.
S1 [proved]. (D) ⟹ (D'): E‖Σλ_jε_je_j‖_* ≥ c_7c²|λ|_2 for ALL λ. Proof: b_j = λ_jξ_j, ξ_j = δ^{-1/2}·Bernoulli(δ), δ ~ c². sup_σ‖σb‖_* = sup_{v∈K}Σb_j|v_j|; symmetrization and the contraction
   principle give E sup ≤ δ^{1/2}|λ| + 4δ^{-1/2}E‖Σλ_jε_je_j‖_*, while |b| ≈ |λ|. So if the last mean were small, (D) would fail for some b.
S2 [proved]. Let V(g) ∈ K norm Σλ_jg_je_j. T e_j = E g_jV(g): Σλ_jT_jj = E‖Σλ_jg_je_j‖_* ≥ c'|λ|, Σ|Te_j|² ≤ 1. Minimax: for every b there is a random vector V(g) ∈ K with E g_jV_j ≥ c'b_j/|b| for all j.
   (No entropy, no cubes needed.)
S3 [key]. PARTIAL INFORMATION. g_j = W_j(1), W_j independent Brownian motions. For any adapted usage 0 ≤ τ_j(t) ≤ 1 the process v_t = ΛE[V | W_j on [0,τ_j(t)], j ≤ m] is a martingale with values in ΛK.
   So the K-norm is under control for free, for EVERY body K; own coefficients, rows and columns of the derivative are martingales too and are controlled by Gaussian hypercontractivity
   for all sites simultaneously if τ_j ≤ ε = c/ln(em). The Lyapunov argument needs usage ~ Λ^{-2}·ln(em) per site, so Λ ~ ln(em):
**Theorem T'.** L(K) ≤ C(c) ln(em) for all K with d(K) ≥ c. More generally: all but a²-mass V of the sites with ‖·‖ ≤ C(c)ln(e/V), also for infinite systems.
**Theorem U.** L(K) ≤ C(c,β) for UMD norms ⟹ N141 and N142 hold for all UMD spaces.
FIRST DECISION: write out T' and U in full; then return to the general case (over-budget sites, fraction e^{-cΛ}, are the only obstacle left).

--- (20:00 PT, 29 Dec) From here on: this file is the working log; the report is `constructor_A.md`. Time stamps of the entries above are partly wrong (real times 16:20-19:25 PT). ---

(20:00) MORE SIMPLIFICATIONS [proved on paper, being written out].
S4. In the Lyapunov lemma the constant M can be the same for all sites (M = 8C_1); no row sums are needed. S = M Σ_l (2P)^l 1, P = W/M; then PS <= S/2.
S5. Mass version of T' without any union bound: E sup_t (G^2 - e^2 Gbar^2)_+ <= 4 e^{2-p} Gbar^2 (hypercontractivity, Hilbert-valued), budgets N_j = C n S_j, so the expected
    excess drift for site k is <= C n e^{-p} S_k. Hence P(site k is lost) <= 2^{-n} + C n e^{-p} for each k. Result: ||F|| <= C c^{-6} ln(e/V), all sites good outside a set of a^2-mass V; no dependence on m.
S6. Finite cotype enters only through a set function: N(1_E)^q <= q Q nu(E) (Pisier's extremal-family argument, 6 lines). No theorem of Maurey is needed.
S7. K-convexity with constant beta follows from the same decoupling lemma + Jensen.
S8. UMD + cotype 2 => martingale cotype 2, so for spaces of cotype 2 Theorem U is already on the sheet (iv),(ix),(xii). New are UMD spaces whose dual span Z has no cotype 2 (Sobolev, Besov, ...).

(20:25 PT) S9 [proved; MUCH SHORTER PROOF OF THEOREM A for finite systems, z = 0]. Use the witness (xii) of the sheet (dual side): if L(K) > Λ at a, there are b^τ ≥ 0, ⟨a,b^τ⟩ = 1, ‖τb^τ‖ < 1/Λ for all signs τ; the walk that flips
   τ_j at rate b^τ_j/a_j gives a martingale W = Z - D, Z = τa, ‖W‖ ≤ 4 up to time Λ. UMD^+ (E‖Σε_kd_k‖² ≤ β_+²E‖Σd_k‖²): E‖Σε_kΔZ_k‖ ≤ 4β_+ + 3. Given the walk, Σε_kΔZ_k = Σ_j2a_jξ_je_j, ξ_j = sum of n_j signs,
   so by Lemma 1 (random signs!) E_ε‖…‖ ≥ c'(Σa_j²n_j)^{1/2}, and Σa_j²n_j ≈ T = Λ. Hence Λ ≤ C(1+β_+)²c^{-4}: explicit, and only the ONE-SIDED randomized UMD inequality in Z is needed.
S10 [proved]. Dual "optional sampling": own clocks A_j(t) = ∫b_j/a_j; flips in own clock = independent Poisson processes; M_j(r) independent martingales; W_T = Σ_jM_j(A_j(T))e_j. If A_j(T) ≥ N_j for all j, then
   M(N) = E[W_T | F_N], so ‖M(N)‖ ≤ 4, contradiction with (D') if Σa_j²N_j ≥ C/c'². More generally the adversary needs irregular usage: Σa_j²E(N_j-A_j(T))_+ ≥ c''Σa_j²N_j for every choice of N.
S11 [idea]. BIASED RESAMPLING. Resample site j at rate b^τ_j/a_j with mean ηs_j (s = typical random signs): Z_T - Z_0 = ∫(ηs∘b^τ - τ∘b^τ)dt + M_T. So ‖η∫s∘b^{τ(t)}dt‖ ≤ 2 + T/Λ + ‖M_T‖, E‖M_T‖ ≤ C√T. If the average of
   b^{τ(t)} were independent of s, (D') would give a contradiction for T ≥ C/(ηc')². Problem: information on s revealed by the path is ~ C/c'² per used site, too much by a constant factor.
   With replicas (R → ∞): ‖x∘β(x)‖ ≤ 1/Λ for x ∈ [-1,1]^m, β(x) = E_{π_x}b^τ, π_x stationary law of the resampling with means x.
S12 [fails: averaging]. Pointer model: blocks of k sites, pattern on a block points to the next block, every τ has a cycle S(τ), b^τ uniform on it. Killed by a random walk with patterns biased to a typical s.

(20:45 PT) S13 [proved, details checked]. Shifts z in the short proof S9: start the walk at τ_j(0) = sign z_j; then E∫(1-⟨τb,z⟩)dt ≤ t, stop when this integral reaches 4Λ. So Theorem A with shifts: norm ≤ Cβ_+²c^{-4}, β_+ = upper randomized UMD
   constant of Z. Rademacher form of Lemma 1: E‖Σε_jy_jx_j‖ ≥ (c²/32)|y|. The section 4.6 of the report can be replaced by one page.
S14 [idea, dual closedness]. If v ∈ CK has |v_j| ≥ κa_j off H, then for ALL τ with τ = sign v off H the certificate satisfies Σ_{j∉H}a_jb^τ_j ≤ C/(κΛ): the walk started there stays in H for a time ≪ κΛ, whatever happens on H.
S15 [model computation]. DECISION TREES: norm with ‖Σ_rσ_re_{j_r(σ_{<r})}‖ ≤ 1 on every branch (depth N = Λ√m). Every τ has a certificate, so L(K) ≥ Λ. But (D') for all weights then forces nested closed regions H_0 ⊃ H_1 ⊃ …, |H_{i+1}| ≤ |H_i|/2,
   and every branch falls from H_i into H_{i+1} after ≤ C√|H_i| steps; so N ≤ C'√m and Λ ≤ C'. So decision trees are NOT counterexamples (no spill-over in this model, since v can be cut off outside closed regions).
S16. Averaging attacks on an adversary b^τ: (i) resampling biased to a typical s (kills usage that does not depend on s); (ii) two states with the same usage S: (σ-σ')∘b_S has small norm (kills robust dependence: classes of measure ≥ e^{-θ|S|}, θ ≪ c'^4).

(21:00 PT) S17 [proved, Kakutani]. SELECTION PRINCIPLE. L(K) ≤ Λ ⟺ there is a CONTINUOUS map Φ from Δ = {y ≥ 0, ⟨a,y⟩ = 1} to [-1,1]^m with ‖Φ(y)∘y‖ ≥ 1/Λ for all y. (If L(K) > Λ, then for every x ∈ [-1,1]^m the convex set
   𝒴(x) = {y ∈ Δ: ‖x∘y‖ < 1/Λ} is nonempty; y ↦ 𝒴(Φ(y)) has a fixed point.) So the signs may depend continuously on the weights y; for each y typical random signs are good by (D'). Not used so far; the obstruction
   is topological (extension over high-dimensional cells).
S18 [proved]. LOW INFORMATION INEQUALITY. Let s be uniform signs, ω a path that reveals about each s_j at most a small amount θ (posterior of s given R replicas ω_1..ω_R is a product measure with biases ≤ C(θR_j)^{1/2}, R_j = number
   of replicas using j). If Y(ω) ≥ 0 is the usage, then E‖s∘E[Y|s]‖ ≥ c E|E[Y|s]| for flat usage. So an adversary b^τ needs usage that stays unpredictable even if s is known: mass(path over time T) ≤ (C/T)·mass(region).
S19 [proved]. Holding times: resample j at rate b_j/(L_ja_j), bias η during the first K resamplings: (c/4)η|a∘E[A∧KL|s]| ≤ T/Λ + 2|a∘E[A∧L|s]|. Consequence: heavy tails of the usage with exponent ≥ 1/2 are the only escape.
S20 [fails]. Path-dependent weights: a K-valued martingale F with own coefficients ≥ b_j(t,ω) at the active times exists iff E∫Σh_jb_jds_j ≤ ΛE‖Σx_j∫h_jdw_j‖ for all adapted h ≥ 0 (duality). For functions of the endpoint W(1) only, the
   over-budget sites are unpredictable and one pays for all sites; for path-dependent functions one needs a lower bound for stochastic integrals, i.e. a one-sided UMD property.
S21 [fails]. Generations with large margins and memoryless (exponential) wear-out thresholds: re-margining to distance R costs energy ~R², so the reproduction number does not depend on R and stays > 1. A total bound of the activity
   (Lyapunov function) does not bound the number of generations; the cost is Σ√v_r. A "self-organized critical" body is the only scenario left for a counterexample.

(21:20 PT) **S22 [proved, big extension of Theorem A]. INTERPOLATION CRITERION.** In the walk proof one only needs that the randomized sum R = Σε_iΔZ(T_i) is o(Λ^{1/2}) (the trivial bound is 2Λ^{1/2}). Let N be a norm on R^m with
   ‖Σy_jx_j‖ ≤ N(y) ≤ A‖Σy_jx_j‖^{1-θ}|y|^θ, 0 ≤ θ < 1 (e.g. N = complex interpolation norm between Z and ℓ²). W is bounded by 10 in Z and E|W_σ|² = 4E Q ≤ 4Λ in ℓ², so (E N(W_σ)²)^{1/2} ≤ 10A(4Λ)^{θ/2}.
   (a) If N has upper randomized UMD constant β_+: E‖R‖ ≤ E N(R) ≤ 10Aβ_+(4Λ)^{θ/2}, while E‖R‖ ≥ c_0Λ^{1/2}/4: so L(K) ≤ (CAβ_+c^{-2})^{2/(1-θ)}.
   (b) If N has martingale cotype 2 (N 2-uniformly convex): γE Σ N(ΔZ)² ≤ E N(W_σ)², and Σ‖ΔZ‖² ≥ 4c²Q: again L(K) ≤ (CAγ^{-1/2}c^{-1})^{2/(1-θ)}.
   So FD-Q3 holds as soon as SOME interpolation space between Z and ℓ² is UMD (or 2-uniformly convex).
   Consequences (finite systems): Z ⊂ L¹(ν;E) with E UMD (density by Maurey's factorization; N = L^p(φ^{1-p}ν;E)); Z ⊂ predual of a von Neumann algebra, REAL scalars, so X = self-adjoint part of any C*-algebra (this is the
   "natural open case" on the sheet: dual of K(ℓ²)_sa) (density by the non-commutative little Grothendieck theorem, N = Kosaki L_p, 1<p<2, UMD and 2-uniformly convex); real Banach lattices of cotype 2 (Krivine/Maurey factorization
   ℓ² → φL² → Z, N = Calderon product, p-convex and 2-concave, hence 2-uniformly convex); Z ⊂ L¹/H¹_0 for Bessel systems in L² (N = L^p/H^p).
**S23 [idea, proved for approximable X]. INFINITE SYSTEMS** by the ℓ²-sum trick of item (viii) (N142): operators T_N: Y_N* → X, norming on span{x_1..x_N}; Y = ℓ²-sum of Y_{N_n}, u_j = (2^{-n/2}T*x_j)_n; lower random estimate with weights
   d_j² = Σ_{n: N_n ≥ j}2^{-n}; walk with amplitudes a_jd_j^{-2}. Works for X = C(T;E*), K(ℓ²)_sa, nuclear C*-algebras (real scalars).

(22:00 PT) S24 [gap in S22 for von Neumann algebras]. The non-commutative little Grothendieck theorem gives the density in the form f_1(a*a)+f_2(aa*) (left AND right), so the Hilbert norm H on M_* is L²_l + L²_r; an interpolation space
   between M_* and H that is UMD needs a "K-closedness" statement (triangular truncations are unbounded on S_1). Fine in the tracial case (Bessel in L²(τ)). For the general case use S25 instead.
**S25 [new, to be checked line by line]. BANG'S METHOD FOR REAL SCALARS IN PREDUALS OF VON NEUMANN ALGEBRAS.** Let ψ be a normal state on M with |Σy_jx_j(a)| ≤ K|y|ψ(a²)^{1/2} for a = a* (little Grothendieck). f(t) = 1-√(1-t²) is operator convex on
   [-1,1]: f(t) = t²∫(1-λt)^{-1}dμ(λ), dμ = π^{-1}√(1-λ²)dλ. Put U(x) = sup{x(a) - ψ(f(a)): a = a*, ‖a‖ < 1}: convex, 1-Lipschitz for the norm of M_*. If x = ψ(Df(a)[·]) then ψ(f'(a)²) ≤ |x|_H². Second derivative of
   Ψ(a) = ψ(f(a)): 2∫‖G_λ^{1/2}dG_λξ‖²dμ, G_λ = (1-λa)^{-1}. With e = 1(|a| ≤ 1-κ) and d = d_0 - (1-e)d_0(1-e), ‖d_0‖ ≤ 1, it is ≤ C(κ)(1+|x|_H) because ∫G_λdμ ≤ 1 and ∫G_λ²dμ ≲ 1+|f'|. And
   |x_j((1-e)d_0(1-e))| ≤ Kψ(1-e)^{1/2} is small. So U has quadratic gain ≥ κ(c) in the directions x_j at all points of the cube; the criterion of item (ix), Step 1, on the sheet of N141 applies. Consequence: N141 and N142 have positive answers for
   REAL scalars for X = A_sa, A any C*-algebra, and whenever Z is isomorphic to a real subspace of the predual of a von Neumann algebra. (On the sheet this is the "natural open case".)

(20:55 PT) Request of the coordinator: write S22, its consequences, S23 now. Checks before writing:
S26 [proved]. S25 checked with a FINITE step: a_± = r(a ± td), r = (1+8t²/κ)^{-1}, stays in the unit ball (Schur complement) and the normalization costs only O(t²); exact second difference
   ½Σf(a±td) - f(a) = t²∫G_λ d[½ΣG_λ(a±td)]dG_λ dμ(λ). So the natural open case (dual of K(ℓ²)_sa, all C*-algebras, real scalars) is settled by S25, for finite and infinite systems; S22 alone does not reach it (gap S24).
S27 [proved]. S23 with θ > 0 needs finite-dimensional V_N: then T_N*x_j → 0 (j → ∞) and the ℓ²-norm in the n-th component only sees the indices j ≤ N_{n+1}.
S28 [proved]. Lattices: N_θ(z)² = inf_{λ'}∫z² (dλ')^{1-θ}(dλ)^θ is p-convex and 2-concave with constants 1, 1/p = 1-θ/2; no citation for Calderon products is needed.
(21:10 PT) Written in the report: Lemma 2 (walk), Theorem E (interpolation criterion), Theorem F (infinite systems), Cor. 1 (L¹(ν;E), C(T;Y)), Cor. 2 (real lattices), Cor. 3 (weak type projections). Next: Theorem G (real scalars, duals of C*-algebras; S25/S26).

(21:20 PT) REPORT FROZEN: constructor_A.md, blind_statements_A.md, MAIN_READY.txt (Theorems A-G, Corollaries 1-3). Everything after this line goes to this log or to a second file; the report is not changed any more.

GENERAL CASE (after the report). Question of the coordinator: a body K for which no norm between Z and ℓ² has a martingale property.
G1 [fact, answers part of the question]. For EVERY K the complex interpolation space [Z,ℓ²]_θ has martingale cotype 2/θ (interpolate f ↦ (d_kf) between L^∞(Z) and L²(ℓ²)); it is θ-Hilbertian. What can fail is only β_+ < ∞ (UMD^+) and cotype 2.
   θ-Hilbertian spaces need not be UMD: iterated L_p(L_q(L_p(…))) have exponentially growing UMD constants (Qiu, J. Funct. Anal. 2012, from memory). So candidates: lattices Z with cotype q > 2 built by iterating L¹(L^q), with a system that satisfies (B), (D').
G2 [heuristic]. Haar example: X = L^∞ ∩ ℓ² (dyadic martingales, coefficients of ±1-valued h_v), Z = L¹ + ℓ². (D) holds [proved: stop the random martingale when it leaves [-C,C]]. Interpolation spaces are of type f^{θ/2,2}_{2/θ} on the tree, UMD; so no counterexample.
G3 [reformulation]. (P) is a HAT GUESSING problem: F_j(w) = w_j - g_j(w_{≠j}); without convexity the "sum mod q" strategy forces a hole for every w with |F|² ≤ Cm. Convex hulls destroy it (the guesses average out). A counterexample = guesses that are right on
   average for every DISTRIBUTION of hats. Linear guesses: Bang gives L ≤ d^{-2}. 
G4 [free resets, promising]. In the proof of Theorem B F_b(s,w) ∈ Λ_bK for EVERY (s,w), so a lost coordinate can be reset (s_j → 0) without any cost in the norm. Forward moves are fair, a reset is not: it gives a drift Σ_j ½ds_j ∂²_{w_j}F.
   Its size is ℓ²-small for one j, but many resets may add up along few directions (operator j ↦ ∂²_jF is only Hilbert–Schmidt). To be decided: can this drift be absorbed?
G5 [bookkeeping]. With new functions for lost sites (mass V_r in phase r) the cost is ΛΣ_r V_r^{1/2}; the Lyapunov function bounds only the total activity ΣT_r ≤ C, V_r ≤ qT_r. Bad scenario: T_r = τ for C/τ phases, τ → 0 (avalanches of amplification 1/q). Any bound for the number of
   phases would give FD-Q3 with a constant that does not depend on m.
G6 [idea: composition]. If bodies with d = 1-ε, L ≥ 1+Cε^α, α < 1, and a composition with d(K_1∘K_2) ≥ d_1d_2, L(K_1∘K_2) ≥ L_1L_2 existed, iteration 1/ε times would give a counterexample. In dimension 2: L-1 ≤ Cε. The obvious composition loses L_1 (inner signs make the outer body solid).
G7 [entropy heuristic]. K has e^{cm} extreme points, a typical combination has no hole with probability e^{-m/Λ}: a counterexample must correlate exponentially many combinations.

G8 [proved, new, simple]. UNIFORM CURVATURE AT ONE POINT. For p ∈ Δ = {p ≥ 0, Σp_j = 1} let W_p(y) = E‖y + TΣ_j√p_j g_jx_j‖_Z, T = 4/c', where E‖Σ√p_jg_jx_j‖ ≥ c' for all p (Lemma 1). W_p is convex and 1-Lipschitz. Heat equation: ∂W_p/∂p_j = (T²/2)∂_j²W_p
   (∂_j = derivative in the direction x_j). For ‖y‖ ≤ 1 the function T ↦ E‖y+TG_p‖ is convex, so Σp_j∂_{p_j}W_p = (T/2)∂_T(…) ≥ ½(Tc' - 2) ≥ 1. If p* minimizes W_p(y) over Δ, then ∂_{p_j}W ≥ Σp_i∂_{p_i}W ≥ 1 for ALL j. So: for every y in the unit ball of Z there is a
   convex 1-Lipschitz function V_y with ∂_j²V_y(y) ≥ c'²/8 in ALL directions x_j. (Bang's method needs one function for all points of the cube, or at least a sign vector s that maximizes V_{y_s}: a pure equilibrium of max_s min_p W_p(y_s). Minimax gives only a mixture
   of maximizers s, i.e. again a statement in the mean.)
G9 [proved]. NOISE ALONG THE USED DIRECTIONS. Walk of Lemma 2, usage A_j(t) = ∫a_jb_j ds (ΣA_j = t), v(η,t) = E‖Z_t + √η Σ_j√A_j(t) g_jx_j‖. Itô/heat: ∂_tv = (2+η/2)EΣȦ_jκ_j ± 2/Λ, ∂_ηv = ½EΣA_jκ_j (κ_j = curvature of the smoothed norm in the direction j, up to the step size a_j). If the usage is steady,
   A_j ≈ tȦ_j, then v is a function of (4+η)t; since v(0,t) ≤ 1 and v(η,t) ≥ c'√(ηt) - 1, this gives Λ ≤ C/c'². So the adversary must use FRESH directions (small A_j(t)) all the time, at points where the smoothed norm has no curvature in these directions.
   This is a proof without any martingale property for steady usage; new compared with S18/S19.

G10 [proved, small structural facts]. (i) A family K ∋ ε1_{S(ε)^c} for ALL sign vectors ε, with certificates 1_{S(τ)}: then |Σ_{S(τ)∖S(ε)}τ_jε_j| ≤ |S|/Λ for all pairs; taking ε = τ off S(τ) gives S(ε) ≈ S(τ) for all signs on S(τ), so all f ∈ K are small on S(τ) and (D) fails for b = 1_S.
   So in a counterexample elements close to ε exist only for special ε on every small set. (ii) If v⁰ ∈ CK is good off S with signs τ, then for every choice of signs on S the certificate lives on S up to a mass C/Λ (S14). (iii) Hash functions s ↦ hole j(s) must be shared by neighbours: mixtures of s and s^{(i)} with
   weights ≠ ½ have no hole at i, so J(s) ∩ J(s^{(i)}) ≠ ∅; holes can be handed over only through common elements.
G11 [heuristic]. Relation with LIPSCHITZ GAMES (Azrieli–Shmaya, Math. Oper. Res. 2013): players s_j maximize, noise weights p_j minimize the common function W_p(y_s); by G8 a pure equilibrium is a solution of the coefficient problem. Influences are bounded in ℓ², which is the critical case for pure equilibria (loss (ln m)^{1/2} by sampling).
G12 [heuristic]. Bodies in random position (random orthonormal basis, e.g. the ball of trilinear forms on ℓ²_n with a generic basis of R^{n³}) satisfy (B), (D), but there the union of the planks {|v_j| < a_j/Λ} is generic and does not cover K (first moment (1-C/Λ)^m > 0). So tensor-type spaces need a special system, not a generic one.
Next: numerical experiment in small dimension: maximize d(K) for given L(K) ≥ Λ (certificates y^τ as variables), to see whether L ≤ d^{-2} can be violated.

G13 [heuristic, but a clean model]. THE GAME FOR d(K) = 1-ε. Every b has v_b = σ(b)b + e(b), |e(b)| ≤ (2ε)^{1/2}. Positions x_j of |F_j|/a_j in units of ε^{1/2}. A repair of a set B costs μ(B)^{1/2}, lifts B, and gives the adversary a perturbation h with Σa_j²h_j² ≤ μ(B); the repairer may choose the sign of h
   (so only second order effects count). Potential Φ = Σa_j²(x_j)_-²: a strike at depth ≥ 2 lowers Φ by ≥ ¾ of the potential it touches; cost = (mass)^{1/2}.
   (a) If the adversary knows the whole state, he holds with the profile mass{x < -z} = exp(-e^{cz}): at the mass scale e^{-k} a shift of the level by ~1/k halves the potential, strikes are too expensive. So the full-information game is lost by the repairer at C ~ ln ln m levels, and the bound of the paper,
   L ≤ 1+Cε^{1/8}+C ε^{1/2} ln ln m, is sharp for all methods that treat K as an adaptive adversary.
   (b) In a body the answer e(b) depends on b only. A proof of FD-Q3 must use this. Information count: a struck site (mass τ) carries ln(1/τ) nats, a target near the edge costs ln(1/V) nats with V ≥ τ: so information alone does not forbid the cascade ("dominoes": j struck → π(j) pushed). Local pointer rules are linear in b,
   and linear rules are beaten by the choice of signs (Bang). A counterexample needs pointers that depend on the pattern of b in a robust way, for all b with decoys.
   (c) All sign patterns σ(b) equal: then b = y^τ/|y^τ| defeats the certificate, L ≤ 1+Cε^{1/2}. So on the sets S(τ) the signs σ(b) must be balanced.
G14. So the smallest open case is: d(K) ≥ 1-ε with a fixed small ε, and the question is whether the non-adaptive adversary can keep the double exponential profile. This regime is much cleaner than c small.

NUMERICAL CHECK (1 core): identity (G2) of Theorem G holds with error 4e-16 (random 4x4 matrices); Step 4 (norm of r(a ± td) ≤ 1, spectrum of a touching ±1) holds in 4000 random trials.

G15 [proved; ANSWERS THE COORDINATOR'S QUESTION; corrects G2]. A BODY FOR WHICH NO NORM BETWEEN Z AND ℓ² HAS A MARTINGALE PROPERTY, AND WHICH IS NEVERTHELESS LARGE.
   T = binary tree with levels 0..n-1, sites = nodes v; a branch β = (σ_0,…,σ_{n-1}) visits v_k = (σ_0,…,σ_{k-1}). K_n = {f ∈ R^T: |f|_2 ≤ 1, |Σ_{j<k}σ_jf_{v_j}| ≤ 1 for all β, k}: coefficients of dyadic martingales bounded in L^∞ and in ℓ² (X = L^∞ ∩ ℓ², Haar functions with values ±1; Z = L¹+ℓ²).
   (i) d(K_n) ≥ 1/4: f_v = ε_vb_v with random signs, stopped when the partial sum exceeds 2.
   (ii) L(K_n) ≤ 1+√2: let A(v)² = Σ_{w ≥ v}a_w² (subtree). Keep |M(v)| ≤ 1+√2 - √2A(v); take |f_v| = a_v and send the larger value |M(v)|+a_v to the child with the smaller A. (B = √2A satisfies B - min(B_+,B_-) ≥ a_v.)
   (iii) W = Σ_kσ_ke_{v_k} along a random branch is a martingale with ‖W‖ ≤ 1, |W| = √n. If ‖·‖ ≤ N ≤ A‖·‖^{1-θ}|·|^θ, then N(W) ≤ An^{θ/2}, while E N(Σε_kσ_ke_{v_k}) ≥ c√n by Lemma 1. So β_+(N) ≥ cA^{-1}n^{(1-θ)/2} and γ(N) ≤ CA²n^{-(1-θ)} for EVERY such N, θ < 1.
   So Theorem E does not see this space, but the coefficient problem is easy there: the solution is found by STEERING (deterministic choice of signs from the root to the leaves), not by a martingale argument. (G2 claimed UMD interpolation spaces: false; BMO is not L^∞ here.)
G16 [consequence]. The martingale lemma "bounded W with jumps ±2a_je_j has energy ≤ C" is false in general under (B), (D). Any proof of FD-Q3 must use the freedom to choose the dynamics (steering). Vector-valued trees (f_v ∈ Y, ‖·‖_Y ≤ |·|_2) are also of this type; the game "R chooses signs of a jump vector, P chooses the child".

G17 [heuristic]. Composition along a tree: if a gadget with N possible certificates collects g(Σa²)^{1/2}, the minimal mass M(ρ) that forces the value ρ satisfies M(ρ) = min_α [N·M(ρ-gα)+α²], so M(ρ) = (N-1)/(Ng²)·ρ²: a tree over a gadget gains at most the factor (N/(N-1))^{1/2} ≤ √2, and d drops by a constant factor.
   So iterated tree compositions give at best L ≈ d^{-const}, no counterexample.
G18 [proved as a necessary condition]. Flat a, certificates c_S = w^S a 1_S/μ(S), ‖c_S‖ ≤ 1/Λ. For a typical sign vector ε no family of certificates with agreement ≥ x with ε can average to a multiple ≥ x of εa1_U/μ(U) on a set U: (D') gives μ(U)^{1/2} ≥ c'xΛ, impossible for Λ > 1/(c'x). Random-like families with ≥ 2^k
   certificates of size k (needed to cover all sign vectors) do average in this way, so they violate (D). A counterexample must have, for typical ε, all correlated certificates confined to a small, ε-dependent part of the index set.
G19 [proved]. Vector-valued trees (any Y with ‖·‖_Y ≤ |·|) are large with L ≤ 1+√2 (part 2, Proposition H'); numerical check of the scalar steering: 300 random trees, largest partial sum 1.41 ≤ 2.41.
(22:15 PT) Part 2 written: constructor_A_part2.md (Theorem H, Prop. H', Lemma I, Prop. J, assessment). Report files unchanged since 21:13 PT.
