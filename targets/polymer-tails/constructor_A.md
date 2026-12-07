# polymer-tails — constructor A

Target: NOTE.md, statement (R) for the right tail of Φ = −ln Z, Z = Z^∞_{0,0} (HKLN, P131-Q3), plus a self-contained
treatment of the refuted left-tail/moment part. Notation as in NOTE.md §2. All claims are tagged; "new" means new as far
as we know (literature check pending).

## 0. Summary

| # | Statement | Hypotheses | Tag |
|---|---|---|---|
| Thm A | Q(Φ > u) ≥ ½ exp(−C_A u^{1+d}) for u ≥ u_A | any β with c(β) < ∞, ξ non-degenerate (no compact support, no weak-disorder assumption) | [proved], new |
| Thm B | Q(Φ > u) ≤ 2 exp(−c_B u^{d}) for u ≥ u_B | ξ ∈ [a,b], α_d λ < 1 | [proved], new (superseded by Thm D if D survives audit) |
| Thm B′ | Q(Z^N < e^{−u}) ≤ 2 exp(−c u^{1+d}/K) for N ≤ K u | ξ ∈ [a,b], α_d λ < 1 | [proved], new |
| Thm D | Q(Φ > u) ≤ 2 exp(−c_D u^{1+d}) for u ≥ u_D (also Z^N, uniformly in N) | ξ ∈ [a,b], α_d λ < 1 | [proved] (audit pending), new |
| Prop C | Q(Φ < −u) ≥ c e^{−Cu}; ⟨Z^l⟩ = ∞ for l > C | ξ non-degenerate, c(β) < ∞, weak disorder | [proved]; known in sharper form (Junk–Lacoin 2025) |

Thm A + Thm D give −ln Q(Φ > u) ≍ u^{1+d}, i.e. the right-tail half (R) of the HKLN conjecture, in the HKLN regime.
Prop C (and Junk–Lacoin) show that the left-tail and moment halves (L), (M) are false.

## 1. Setting and standing facts

w(x,t) = e^{βξ(x,t)}/c(β), i.i.d., ⟨w⟩ = 1. For s ≤ t: Z^t_{x,s} = E_{x,s}[∏_{j=s}^{t} w(γ_j,j)] (HKLN's point-to-line
function; the starting site is included). Z^t := Z^t_{0,0}, Z := lim_t Z^t (a.s.; positive martingale in t).
Downstream functions (starting site excluded): for n ≥ 0, y ∈ ℤ^d, T > n,
Y_T(y,n) := E_{y,n}[∏_{j=n+1}^{T} w(γ_j,j)],  Y(y,n) := lim_T Y_T(y,n) (a.s.).
For a probability ν on ℤ^d: Y_T(ν,n) := Σ_y ν(y) Y_T(y,n).

Compact support: ξ ∈ [a,b] a.s., a < b; e^{−D} ≤ w ≤ e^{D′} with D = ln c(β) − βa > 0, D′ = βb − ln c(β) > 0.
L² region: α_d λ < 1 ⟺ (1+λ)π_d < 1, π_d = return probability of the walk (NOTE.md §2).

F1 (Markov decomposition). For 0 ≤ n < T: Z^T = Σ_y Z^{y,n}_{0,0} Y_T(y,n), Z^{y,n}_{0,0} = E_{0,0}[∏_{j=0}^n w(γ_j,j); γ_n = y].
Letting T → ∞ (finite sum over ‖y‖_1 ≤ n): Z = Σ_y Z^{y,n}_{0,0} Y(y,n).

F2 (replica formula). For a finite (sub-)probability measure Π on paths (γ_j)_{j>n} and T > n,
⟨(E_Π ∏_{j=n+1}^T w(γ_j,j))²⟩ = E_{Π⊗Π}[(1+λ)^{L_{(n,T]}}],  L_I := #{j ∈ I : γ_j = γ′_j},
because ⟨w(x,j)w(x′,j)⟩ = 1 for x ≠ x′ and = c(2β)/c(β)² = 1+λ for x = x′ (Fubini; everything is non-negative).
With Π = δ-start SRW: M := sup_T ⟨Y_T(y,n)²⟩ = E^{⊗2}_{0,0}[(1+λ)^{L_{(0,∞)}}] = Σ_k (1+λ)^k π_d^k(1−π_d)
= (1−π_d)/(1−(1+λ)π_d) < ∞ (the number of returns of γ−γ′ is geometric with parameter π_d, since γ_t − γ′_t has the
law of γ_{2t}).

F3 (walk estimates).
(i) Hoeffding–Doob: for every coordinate i, k ≥ 1, m > 0: P_0(max_{j≤k} |γ^{(i)}_j| ≥ m) ≤ 2e^{−m²/(2k)}; hence the exit
time τ_L of Λ_L := {‖x‖_∞ ≤ L} satisfies P_0(τ_L ≤ k) ≤ 2d e^{−(L+1)²/(2k)}. [Doob's inequality for the submartingale
e^{θγ^{(i)}_j}, increments in [−1,1] with mean 0 so ⟨e^{θΔ}⟩ ≤ e^{θ²/2}; θ = m/k.]
(ii) LCLT bound (standard; HKLN line 516 citing Lawler–Limic): sup_z q_t^z ≤ C_d t^{−d/2}, t ≥ 1.
(iii) Λ_n := {y : ‖y‖_1 ≤ n, ‖y‖_1 ≡ n mod 2}: q_n^y ≥ (2d)^{−n} for y ∈ Λ_n (some nearest-neighbour path of length n
reaches y), q_n^y = 0 otherwise; |Λ_n| ≥ n^d/(2·d!) (the sphere ‖y‖_1 = k has ≥ (k+d−1 choose d−1) ≥ k^{d−1}/(d−1)!
points, and Σ_{0≤j≤n/2} (n−2j)^{d−1} ≥ ½∫_0^n x^{d−1}dx).
(iv) Local Gaussian bound: for N ≥ 2 and x ∈ ℤ^d, q_N^x ≤ 4d·2^d C_d N^{−d/2} exp(−‖x‖_∞²/(8N)).
Proof: N = N_1 + N_2, N_1 = ⌊N/2⌋ ≥ N/4. q_N^x = Σ_y q_{N_1}^y q_{N_2}^{x−y}; split according to ‖y‖_∞ ≥ ‖x‖_∞/2 or
‖x−y‖_∞ ≥ ‖x‖_∞/2; each part is ≤ max_z q_{N_i}^z · P_0(‖γ_{N_{3−i}}‖_∞ ≥ ‖x‖_∞/2) ≤ C_d (N/4)^{−d/2}·2d e^{−‖x‖²_∞/(8N)}.

F4 (Talagrand). Let I be finite, P a product probability on [a,b]^I, A ⊂ [a,b]^I convex, r ≥ 0. Then
P(A)·P(dist(·,A) ≥ r) ≤ exp(−r²/(4(b−a)²)) (Euclidean distance). [M. Talagrand, Publ. Math. IHES 81 (1995),
Thm 4.1.1 (convex-distance inequality) plus the remark that for x ∈ [0,1]^I the Euclidean distance from x to conv(A) is at
most the convex distance; see M. Ledoux, *The concentration of measure phenomenon*, AMS 2001, Cor. 4.10. Rescale [a,b] to
[0,1].]

**Lemma T (lower tail of convex functions).** Let I, P be as in F4 and f : ℝ^I → ℝ convex and differentiable. For m ∈ ℝ,
K > 0 let G := {ξ ∈ [a,b]^I : f(ξ) ≥ m, ‖∇f(ξ)‖_2 ≤ K}. Then for every s > 0,
P(f ≤ m − s)·P(G) ≤ exp(−s²/(4K²(b−a)²)).
*Proof.* A := {ξ ∈ [a,b]^I : f(ξ) ≤ m − s} is convex. For ξ ∈ G, ξ′ ∈ A: m − s ≥ f(ξ′) ≥ f(ξ) + ⟨∇f(ξ), ξ′−ξ⟩ ≥
m − K‖ξ′−ξ‖_2, so ‖ξ′−ξ‖_2 ≥ s/K. Hence G ⊂ {dist(·,A) ≥ s/K}; apply F4. ∎ [proved; standard argument]

## 2. Theorem A (lower bound, conjectured exponent) — [proved], new

**Theorem A.** Let β > 0 with c(β) < ∞ and ξ non-degenerate. Fix δ > 0 with p_δ := Q(w(0,0) ≤ e^{−δ}) > 0
(such δ exists: Q(w < 1) > 0, otherwise w ≥ 1 a.s. and ⟨w⟩ = 1 force w ≡ 1). Then for all u ≥ u_A(d,δ):
Q(Φ > u) ≥ ½ p_δ^{|B|} ≥ ½ exp(−C_A u^{1+d}),  C_A := 4·9^d ln(1/p_δ)/δ^{1+d/2}.
The same lower bound holds for the finite-horizon Z^N whenever N ≥ ⌈3u/δ⌉. (In strong disorder Z = 0 a.s. and the
statement is trivial.)

*Proof.* Parameters: T := ⌈3u/δ⌉, L := ⌈(3u + ln(4d))/√δ⌉, Λ_L := {‖x‖_∞ ≤ L}, B := Λ_L × {0,1,…,T−1},
E := {w(x,t) ≤ e^{−δ} ∀(x,t) ∈ B}; Q(E) = p_δ^{|B|}, |B| = (2L+1)^d T.
Modified weights: w̃ := w off B, w̃ := 1 on B. On E, w ≤ w̃ everywhere.
For a path from (0,0) let τ_L := inf{j : γ_j ∉ Λ_L} and σ := min(τ_L, T) (a stopping time, 1 ≤ σ ≤ T). Then
(γ_j, j) ∈ B for j < σ and (γ_σ, σ) ∉ B. For t ≥ T, on E:
∏_{j=0}^t w(γ_j,j) ≤ e^{−δσ} ∏_{j=σ}^t w̃(γ_j,j).
Let Ŵ_t(y,s) := E_{y,s}[∏_{j=s}^t w̃(γ_j,j)]. The strong Markov property at σ gives, on E,
Z^t ≤ E_{0,0}[e^{−δσ} Ŵ_t(γ_σ,σ)] ≤ E_{0,0}[e^{−δσ}] · max_{(y,s)∈∂B} Ŵ_t(y,s),
∂B := {(y,s) ∉ B : 1 ≤ s ≤ T, ‖y‖_∞ ≤ L+1} ⊇ {possible values of (γ_σ,σ)}, |∂B| ≤ T(2L+3)^d.
Each t ↦ Ŵ_t(y,s) is a non-negative martingale with mean 1 (w̃ independent, mean 1), so Ŵ_t → Ŵ(y,s) a.s.,
⟨Ŵ(y,s)⟩ ≤ 1 (Fatou), and Ŵ(y,s) is σ(ξ(x,r) : (x,r) ∉ B)-measurable, hence independent of E. Letting t → ∞:
on E, Z ≤ E_{0,0}[e^{−δσ}] · max_{∂B} Ŵ.
Escape estimate: E[e^{−δσ}] ≤ e^{−δT} + E[e^{−δτ_L}], and by summation by parts and F3(i),
E[e^{−δτ_L}] = Σ_{k≥1} P(τ_L ≤ k)(e^{−δk} − e^{−δ(k+1)}) ≤ δ·2d Σ_{k≥1} e^{−L²/(2k) − δk}
≤ 2dδ e^{−L√δ} Σ_{k≥1} e^{−δk/2} ≤ 4d e^{−L√δ}
(using L²/(2k) + δk/2 ≥ L√δ and Σ_{k≥1} e^{−δk/2} ≤ 2/δ). With our T, L: E[e^{−δσ}] ≤ 2e^{−3u}.
Hence on E ∩ {max_{∂B} Ŵ ≤ e^u}: Z ≤ 2e^{−2u} < e^{−u} (u > ln 2). By Markov and a union bound,
Q(max_{∂B} Ŵ > e^u) ≤ T(2L+3)^d e^{−u} ≤ ½ for u ≥ u_A. By independence, Q(Φ > u) ≥ Q(E)·½.
Size: for u ≥ u_A we have T ≤ 4u/δ and 2L+1 ≤ 9u/√δ, so |B| ≤ 4·9^d u^{1+d}/δ^{1+d/2}.
Finite horizon: for N ≥ T the same argument with Ŵ_N in place of Ŵ (no limit needed) gives Q(Z^N < e^{−u}) ≥ ½p_δ^{|B|}. ∎

Remarks. (1) Only ⟨Ŵ⟩ ≤ 1 is used for the ≍ u^{d+1} exit points (Markov), not their power-law tails.
(2) For small β one can take δ = βt_0 with Q(ξ < ⟨ξ⟩ − 2t_0) > 0, giving C_A ≍ β^{−1−d/2}.

## 3. Proposition C (left tail and moments: elementary refutation) — [proved]; known in sharper form

**Proposition C.** Let ξ be non-degenerate, c(β) < ∞, and assume weak disorder (Q(W > 0) = 1). There are c_C, C_C > 0
with Q(Φ < −u) = Q(Z > e^u) ≥ c_C e^{−C_C u} for all u ≥ 0. Consequently ⟨Z^l⟩ = ∞ for every l > C_C, so (M) fails, and
(L) fails (it would require Q(Φ < −u) ≤ exp(−cu^{1+d/2})).
Known: Junk–Lacoin 2025, Thm 2.1, give the sharp Q(W > u) ≍ u^{−p*(β)} under all exponential moments; Prop C is a
self-contained substitute that needs only c(β) < ∞ for the one β considered.

*Proof.* Choose η > 0 with p′ := Q(w ≥ e^η) > 0 (w non-degenerate with mean 1). Choose R ∈ ℕ with
θ_R := −ln cos(π/(2R+2)) ≤ η/2 (possible since −ln cos x ≤ x² for 0 ≤ x ≤ 1). Let φ(x) := ∏_i cos(πx_i/(2R+2)) on
ℤ^d; φ = 0 when ‖x‖_∞ = R+1, φ ≤ φ(0) = 1, and for x ∈ Λ_R the killed transition operator satisfies
P_Rφ(x) = cos(π/(2R+2))φ(x) (one-dimensional identity cos(α(k+1)) + cos(α(k−1)) = 2cos α cos(αk)). Hence for
S_m := {γ_j ∈ Λ_R, 0 ≤ j ≤ m}: P_{0,0}(S_m) ≥ E_{0,0}[φ(γ_m); S_m] = cos(π/(2R+2))^m = e^{−θ_R m}.
Let F := {w(x,t) ≥ e^η ∀(x,t) ∈ Λ_R × {0,…,m}}, Q(F) = p′^{(2R+1)^d(m+1)}. On F, by F1 restricted to S_m,
Z ≥ e^{η(m+1)} P(S_m) Σ_y ν_m(y) Y(y,m) ≥ e^{(η−θ_R)m} X_m,  ν_m(y) := P(S_m, γ_m = y)/P(S_m),  X_m := Σ_y ν_m(y)Y(y,m).
X_m is independent of F. Uniform positivity: each Y(y,m) has the law of W, ⟨W⟩ = 1 in weak disorder (uniform
integrability, Comets–Yoshida 2006), so there is a convex φ_0 with φ_0(x)/x → ∞ and ⟨φ_0(W)⟩ < ∞; by Jensen
⟨φ_0(X_m)⟩ ≤ ⟨φ_0(W)⟩, so the family {X_m} is uniformly integrable with mean 1; take K with sup_m ⟨X_m; X_m > K⟩ ≤ ¼; then
1 ≤ ¼ + K Q(X_m ≥ ¼) + ¼, i.e. Q(X_m ≥ ¼) ≥ 1/(2K) =: c_*. (This is the device of Junk–Lacoin, proof of Thm 2.1.)
Take m := ⌈2(u + ln 4)/η⌉ + 1. On F ∩ {X_m ≥ ¼}: Z ≥ ¼e^{ηm/2} > e^u. Therefore
Q(Z > e^u) ≥ c_* p′^{(2R+1)^d(m+1)} ≥ c_C e^{−C_C u}, C_C := 2(2R+1)^d ln(1/p′)/η.
Moments: ⟨Z^l⟩ ≥ e^{lu}Q(Z > e^u) ≥ c_C e^{(l−C_C)u} → ∞. ∎

## 4. Theorem B (warm-up upper bound, exponent d) — [proved], new

**Theorem B.** Let ξ ∈ [a,b] (a < b) and α_d λ < 1. With H := D + ln(2d) there are u_B, c_B > 0 such that
Q(Φ > u) ≤ 2 exp(−c_B u^d) for u ≥ u_B.

*Step 1 (worst-case spreading).* By F1 and w ≥ e^{−D}: Z ≥ e^{−D(n+1)} Σ_y q_n^y Y(y,n) ≥ e^{−D−Hn} Ā_n, where
Ā_n := |Λ_n|^{−1} Σ_{y∈Λ_n} Y(y,n) = Y(ν_n, n), ν_n := uniform on Λ_n (F3(iii); we dropped the factor |Λ_n| ≥ 1).
So Φ ≤ D + Hn − ln Ā_n.

*Step 2 (replica bounds).* Fix T > n, Ā_{n,T} := Y_T(ν_n,n). Let (γ,γ′) be independent SRWs started at time n from
independent ν_n-points; τ := inf{t > n : γ_t = γ′_t}; L := L_{(n,∞)}. By the strong Markov property at τ, on {τ < ∞}
L = 1 + L′ with L′ independent of F_τ and geometric(π_d). Hence
V_n := E[(1+λ)^L − 1] = P(τ < ∞)·((1+λ)M − 1).
P(τ < ∞) ≤ Σ_{s≥1} P(γ_{n+s} = γ′_{n+s}) ≤ Σ_{s≥1} min(1/|Λ_n|, C_d(2s)^{−d/2}) ≤ κ_d n^{2−d},
since γ_{n+s} − γ′_{n+s} = (γ_n − γ′_n) + (independent copy of γ_{2s}), P(γ_n − γ′_n = z) ≤ 1/|Λ_n|, and F3(ii);
split at s = n² and use F3(iii): κ_d := 2·d! + C_d 2^{−d/2}·2/(d−2) (for n ≥ 1).
By F2, Var(Ā_{n,T}) = E[(1+λ)^{L_{(n,T]}}] − 1 ≤ V_n.
Gradient: ln Ā_{n,T} is a convex smooth function of the finite vector (ξ(x,t))_{n<t≤T} (log of a positive combination
of exponentials of linear forms), with ∂ ln Ā_{n,T}/∂ξ(x,t) = β μ(γ_t = x), μ the polymer measure of Ā_{n,T}.
O := Σ_{n<t≤T} Σ_x μ(γ_t = x)², Ā²_{n,T} O = Σ_{t,x} A(x,t)² Y_T(x,t)² with A(x,t) := Σ_y ν_n(y)E_{y,n}[∏_{n<j≤t} w; γ_t = x]
(F_{(n,t]}-measurable) and Y_T(x,t) (F_{(t,T]}-measurable) independent. By F2,
⟨Ā²_{n,T}O⟩ ≤ M Σ_{n<t≤T} E[1{γ_t = γ′_t}(1+λ)^{L_{(n,t]}}] = M E[Σ_{k=1}^{L_{(n,T]}} (1+λ)^k] ≤ M(1+λ)V_n/λ.

*Step 3 (good set, Talagrand).* Let n ≥ n_B with 2.51 V_n ≤ ¼ and K² := 4e²β²M(1+λ)V_n/λ. With f := ln Ā_{n,T}, m := −1,
G := {f ≥ −1, ‖∇f‖ ≤ K}: Q(f < −1) ≤ Var/(1−e^{−1})² ≤ ¼ (Chebyshev) and Q(f ≥ −1, β²O > K²) ≤ e²β²⟨Ā²O⟩/K² = ¼,
so Q(G) ≥ ½. Lemma T: Q(ln Ā_{n,T} ≤ −1 − s) ≤ 2exp(−s²/(4K²(b−a)²)), uniformly in T. Since Ā_{n,T} → Ā_n a.s. (finite
sum), Fatou gives the same bound for Ā_n (strict inequality, then let s vary).

*Step 4.* n := ⌊u/(2H)⌋ (≥ n_B for u ≥ u_B). Then Q(Φ > u) ≤ Q(ln Ā_n < −(u/2 − D)) ≤ 2exp(−(u/2 − D − 1)²/(4K²(b−a)²)),
and K² ≤ C n^{2−d} ≤ C(4H/u)^{d−2} with C := 4e²β²M(1+λ)((1+λ)M−1)κ_d/λ. For u ≥ max(4H, 4(D+1)):
Q(Φ > u) ≤ 2exp(−c_B u^d), c_B := [64(b−a)² C (4H)^{d−2}]^{−1}. ∎

Why only exponent d: the downstream of ν_n diffuses, so the variance proxy Σ_s min(n^{−d}, s^{−d/2}) ≍ n^{2−d} with
n ≍ u (the radius reachable by worst-case spreading within budget u). Section 5 removes this bottleneck.

**Theorem B′ (finite horizon).** Same hypotheses; fix K_0 ≥ 1. For u ≥ u_B′ and every N ≤ K_0 u:
Q(Z^N < e^{−u}) ≤ 2exp(−c u^{1+d}/K_0). With Thm A (finite-horizon form), −ln Q(Z^N < e^{−u}) ≍ u^{1+d} for
N ∈ [⌈3u/δ⌉, K_0u]. [proved]
*Proof.* If N < n := ⌊u/(2H)⌋ then Z^N ≥ e^{−D(N+1)} > e^{−u}. Otherwise repeat Steps 1–4 with T := N: now
P(τ ≤ N) ≤ Σ_{s=1}^{N−n} 1/|Λ_n| ≤ 2·d! K_0 u n^{−d}, and (1+λ)^{L_{(n,N]}} − 1 vanishes on {τ > N} and is ≤ (1+λ)^{1+L′} − 1
on {τ ≤ N}; so V and K² gain the factor ≤ 2·d!K_0u n^{−d}/(κ_d n^{2−d}), i.e. K² ≤ C′K_0 u^{1−d}. ∎

## 5. Theorem D (upper bound with the conjectured exponent 1+d) — [proved] (written proof below; audit pending), new

**Theorem D.** Let d ≥ 3, ξ ∈ [a,b] a.s. (a < b), and α_d λ < 1. There are u_D, c_D > 0, depending only on d, β and the
law of ξ, such that
Q(Φ > u) ≤ 2 exp(−c_D u^{1+d})  for all u ≥ u_D.
The same bound holds for Q(Z^N < e^{−u}), uniformly in N ≥ 1 (Remark 1). With Theorem A:
exp(−C u^{1+d}) ≤ Q(Φ > u) ≤ 2 exp(−c u^{1+d}) for large u, which is statement (R) of NOTE.md.

*Idea.* In Theorem B the paths are spread worst-case over a ball of radius n ≍ u and then diffuse, so the variance proxy
is Σ_s min(n^{−d}, s^{−d/2}) ≍ n^{2−d}. Here they are in addition pushed outward by a random drift whose speed decays like
(1 + s/s_*)^{−d/(d+2)}. The entropy cost is ≍ Σ_s v_s² ≍ n (affordable within the budget u), the radius grows like
R(s) ≍ n (s/s_*)^{2/(d+2)}, and the overlap is Σ_s min(n^{−d}, R(s)^{−d}) ≍ n^{1−d}. The large-deviation cost of the drift is
paid by a change of measure on a set of walk paths of probability ≥ 3/4, not by the environment, so it is a deterministic
factor e^{−Γ}, and Lemma T applies to the remaining convex function.

**Parameters and constants.** All constants below depend only on d, β, law(ξ); C_d is the constant of F3(ii).
- ε_0 := (1 − (1+λ)π_d)/(2(1+λ)) > 0, ρ := π_d + ε_0, so (1+λ)ρ = (1 + (1+λ)π_d)/2 < 1;
  M_1 := (1+λ)/(1 − (1+λ)ρ), M_2 := (1+λ)/(1 − (1+λ)ρ)².
- t_0 := the least integer t ≥ 2 with C_d 2^{d/2} (2/(d−2)) t^{1−d/2} + 5e^{−t/4} ≤ ε_0/2.
- v̄ := min{1/(2d), v_1, v_2}, v_1 := 3H(d−2)/(4d(d+2)), v_2 := ε_0/(4d t_0).
- n := ⌊u/(4H)⌋, s_* := n/v̄, v_s := v̄ (1 + s/s_*)^{−d/(d+2)} (s ≥ 1), R(s) := Σ_{r=1}^{s} v_r,
  S := ⌈6^{(d+2)/2} s_* n^{(d+2)/(2(d−2))}⌉ (drift duration; polynomial in n).
- 𝔹 := Euclidean unit ball of ℝ^d, |𝔹| its volume; C_1 := 4d·2^d C_d; C_2 := (1+2d) 2^{d/2} C_1;
  C_3 := C_2 max{1, (64πd)^{d/2}/|𝔹|}; C_7 := 2·d! + 6^d C_3·2d/(d−2) + (2 + 2C_d/(d−2))(2C_3)^{1−2/d} + 1.

**(D0) Step laws.** p_0 := uniform law on E := {±e_1, …, ±e_d}. For ω ∈ 𝔹 and 0 ≤ v ≤ 1/(2d) put
p^{ω,v}(±e_i) := (1 ± d v ω_i)/(2d). This is a probability on E (|ω_i| ≤ 1, dv ≤ ½) with mean vω, every value has
probability ≥ 1/(4d), and
p^{ω,v} = (1 − dv) p_0 + dv q^ω,  q^ω(±e_i) := (1 ± ω_i)/(2d) ≥ 0,  mean of q^ω = ω/d.
So a p^{ω,v}-step can be realised as Bε^0 + (1−B)ε^q with independent B ~ Bernoulli(1−dv), ε^0 ~ p_0, ε^q ~ q^ω; in
particular it differs from an SRW step with probability ≤ dv (coupling with the same ε^0). [elementary]

*Step 1 (worst-case spreading).* As in Theorem B, Step 1: Z ≥ e^{−D−Hn} Ā_n, Ā_n = Y(ν_n, n), ν_n uniform on Λ_n.

*Step 2 (drifted paths, change of measure).* For ω ∈ 𝔹 and y ∈ ℤ^d let P^ω_{y,n} be the law of the walk with γ_n = y and
independent steps: γ_{n+s} − γ_{n+s−1} ~ p^{ω,v_s} for 1 ≤ s ≤ S and ~ p_0 for s > S. On the first S steps,
dP_{y,n}/dP^ω_{y,n} = exp(−Σ_{s=1}^{S} ℓ_s),  ℓ_s := ln(2d p^{ω,v_s}(γ_{n+s} − γ_{n+s−1})).
With x := d v_s ω_i ∈ [−½, ½]:
E^ω[ℓ_s] = H(p^{ω,v_s} | p_0) = Σ_i (1/(2d)) g(x), g(x) := (1+x)ln(1+x) + (1−x)ln(1−x) ≤ (4/3)x²
(g(0) = g′(0) = 0, g″(x) = 2/(1−x²) ≤ 8/3), so E^ω[ℓ_s] ≤ (2d/3) v_s²; and Var^ω(ℓ_s) ≤ max|ℓ_s|² ≤ 4d² v_s²
(|ln(1 ± x)| ≤ 2|x| for |x| ≤ ½). Let
Σ_2 := Σ_{s≥1} v_s² ≤ ∫_0^∞ v̄²(1 + x/s_*)^{−2d/(d+2)} dx = v̄² s_* (d+2)/(d−2) = v̄ n (d+2)/(d−2)
(decreasing integrand). Good event (a set of path segments, depending on ω):
G_ω := {Σ_{s=1}^{S} (ℓ_s − E^ω ℓ_s) ≤ 4d Σ_2^{1/2}}.
Chebyshev (variance ≤ 4d²Σ_2) gives P^ω_{y,n}(G_ω) ≥ 3/4, and on G_ω: dP_{y,n}/dP^ω_{y,n} ≥ e^{−Γ},
Γ := (2d/3)Σ_2 + 4d Σ_2^{1/2} (deterministic, independent of ω, y).
By the Markov property at time n+S (a.s.), for every ω:
Y(y,n) = E_{y,n}[∏_{j=n+1}^{n+S} w(γ_j,j) Y(γ_{n+S}, n+S)] ≥ e^{−Γ} E^ω_{y,n}[1_{G_ω} ∏_{j=n+1}^{n+S} w(γ_j,j) Y(γ_{n+S}, n+S)].
Average over y ~ ν_n and ω ~ Unif(𝔹). Define the path measures on (γ_j)_{j≥n}
Π̃(·) := ∫_𝔹 (dω/|𝔹|) Σ_y ν_n(y) P^ω_{y,n}(·),  Π(·) := ∫_𝔹 (dω/|𝔹|) Σ_y ν_n(y) P^ω_{y,n}(· ∩ G_ω),
so Π ≤ Π̃, Π̃ is a probability and Π(1) ≥ 3/4. Then
Ā_n ≥ e^{−Γ} F̄,  F̄ := E_Π[∏_{j=n+1}^{n+S} w(γ_j,j) Y(γ_{n+S}, n+S)],  F̄_T := E_Π[∏_{j=n+1}^{T} w(γ_j,j)] (T > n).
F̄_T → F̄ a.s. (for T ≥ n+S it is a finite non-negative combination of the Y_T(·, n+S)). The measures Π, Π̃ do not
depend on ξ.
Budget: Hn ≤ u/4, and since v̄ ≤ v_1, v̄ ≤ 1, n ≤ u/(4H):
Γ ≤ (2d(d+2)/(3(d−2))) v̄ n + 4d (v̄ n (d+2)/(d−2))^{1/2} ≤ u/8 + u/8 for u ≥ u_1 := 256 d²(d+2)/(H(d−2)).
Hence, for u ≥ u_1:
Φ ≤ D + u/2 − ln F̄.  (D1)

*Step 3 (first collision of two drifted paths).* Let (y, ω, γ) and (y′, ω′, γ′) be independent, each with law Π̃ (i.e.
y ~ ν_n, ω ~ Unif(𝔹), γ ~ P^ω_{y,n}), and τ := inf{t > n : γ_t = γ′_t}.

**Lemma D2.** There is n_2 = n_2(d, β, law ξ) such that for n ≥ n_2: P(τ < ∞) ≤ C_7 n^{1−d}/v̄. [proved]

*Proof.* (a) Put S_s := γ_{n+s} − y, S′_s := γ′_{n+s} − y′. Then γ_{n+s} − γ′_{n+s} = (y − y′) + (S_s − S′_s), y − y′ is
independent of (S − S′), and P(y − y′ = z) ≤ max ν_n = 1/|Λ_n| ≤ 2·d! n^{−d} (F3(iii)). Hence
P(γ_{n+s} = γ′_{n+s}) ≤ min{2·d! n^{−d}, sup_z P(S′_s − S_s = z)}.
(b) Local bound for fixed ω, ω′ and 4 ≤ s ≤ S. Realise the steps by (D0): B_r, ε^0_r, ε^q_r for γ (law q^ω) and
B′_r, ε′^0_r, ε′^q_r for γ′ (law q^{ω′}), r = 1, …, s, all independent. Let N := #{r ≤ s : B_r = 1} + #{r ≤ s : B′_r = 1}
and U := Σ_r (1−B′_r) ε′^q_r − Σ_r (1−B_r) ε^q_r. Given (B, B′, ε^q, ε′^q), S′_s − S_s − U is a sum of N i.i.d. p_0-steps
(p_0 is symmetric), so P(S′_s − S_s = z | ·) = q_N^{z−U}. N is a sum of 2s independent Bernoulli variables with means
≥ ½, so P(N < s/2) ≤ e^{−s/4} (Hoeffding). On {N ≥ s/2} we have 2 ≤ N ≤ 2s and F3(iv) gives
q_N^{z−U} ≤ C_1 2^{d/2} s^{−d/2} exp(−‖z−U‖²_∞/(16s)). Next, EU = Σ_r v_r(ω′ − ω) = (ω′−ω)R(s), and each coordinate of
U − EU is a sum of 2s independent centred variables, each with range of length ≤ 2, so by Hoeffding
P(|(U−EU)_i| ≥ t) ≤ 2e^{−t²/(4s)}. Splitting according to ‖U − EU‖_∞ ≥ ‖z − EU‖_∞/2 or not:
E exp(−‖z−U‖²_∞/(16s)) ≤ (1 + 2d) exp(−‖z − EU‖²_∞/(64s)). Therefore
P(S′_s − S_s = z | ω, ω′) ≤ C_2 s^{−d/2} exp(−‖z − (ω′−ω)R(s)‖²_∞/(64s)) + e^{−s/4}.  (D2)
(c) Averaging. ω′ − ω has a density ≤ 1/|𝔹| on ℝ^d (convolution of two uniform densities on 𝔹). With ‖x‖²_∞ ≥ ‖x‖²_2/d,
E_{ω,ω′}[s^{−d/2} exp(−‖z − (ω′−ω)R‖²_∞/(64s))] ≤ |𝔹|^{−1} s^{−d/2} R^{−d} ∫_{ℝ^d} exp(−‖x‖²_2/(64ds)) dx = (64πd)^{d/2} |𝔹|^{−1} R^{−d}.
Hence sup_z P(S′_s − S_s = z) ≤ C_3 R(s)^{−d} + e^{−s/4} for 4 ≤ s ≤ S.
(d) Growth of R. v(x) := v̄(1 + x/s_*)^{−d/(d+2)} is decreasing, so R(s) ≥ ∫_1^{s+1} v ≥ ρ(s) − v̄ with
ρ(s) := ∫_0^s v = ((d+2)/2) n [(1 + s/s_*)^{2/(d+2)} − 1]. For s ≥ s_* (so 1 + s/s_* ≥ 2), using y^a − 1 ≥ (1 − 2^{−a}) y^a
for y ≥ 2, a = 2/(d+2): ρ(s) ≥ c_4 n (s/s_*)^{2/(d+2)}, c_4 := ((d+2)/2)(1 − 2^{−2/(d+2)}) ≥ ½ ln 2 ≥ 1/3. For n ≥ 6,
v̄ ≤ 1 ≤ c_4 n/2, so R(s) ≥ (n/6)(s/s_*)^{2/(d+2)} for s ≥ s_*. In particular, by the choice of S, R(S) ≥ n^{(d−1)/(d−2)}.
(e) Drift stage. Using min(A, B+C) ≤ min(A,B) + min(A,C), (a), (c), (d), and s_* ≥ n ≥ 4 (so all s ≤ 3 lie below s_*):
Σ_{s=1}^{S} P(γ_{n+s} = γ′_{n+s}) ≤ Σ_{s≤s_*} 2·d! n^{−d} + Σ_{s>s_*} C_3 6^d n^{−d}(s/s_*)^{−2d/(d+2)} + Σ_{s≥1} min(2·d! n^{−d}, e^{−s/4})
≤ 2·d! n^{1−d}/v̄ + C_3 6^d n^{−d}(1 + s_*(d+2)/(d−2)) + (8d·d! ln n + 5) n^{−d}
≤ (2·d! + 6^d C_3·2d/(d−2)) n^{1−d}/v̄ + (8d·d! ln n + 5) n^{−d}
(Σ_{s>s_*} (s/s_*)^{−b} ≤ 1 + s_*/(b−1) for b = 2d/(d+2) > 1; split the last sum at s = 4d ln n; 1 ≤ s_*).
(f) After the drift stage: for t = n+S+r, r ≥ 1, γ_t − γ′_t = (γ_{n+S} − γ′_{n+S}) + (an independent copy of γ_{2r}), so
P(γ_t = γ′_t) ≤ min(m_S, C_d r^{−d/2}), m_S := sup_z P(γ_{n+S} − γ′_{n+S} = z) ≤ C_3 R(S)^{−d} + e^{−S/4} ≤ 2C_3 n^{−d(d−1)/(d−2)}
for n ≥ n_2 (by (d), and e^{−S/4} ≤ e^{−n/4}). Splitting at r_0 := ⌈m^{−2/d}⌉, Σ_{r≥1} min(m, C_d r^{−d/2}) ≤
(2 + 2C_d/(d−2)) m^{1−2/d} for m ≤ 1, so Σ_{t>n+S} P(γ_t = γ′_t) ≤ (2 + 2C_d/(d−2))(2C_3)^{1−2/d} n^{1−d}.
(g) P(τ < ∞) ≤ Σ_{t>n} P(γ_t = γ′_t); add (e) and (f), and take n_2 so large that also (8d·d! ln n + 5)n^{−d} ≤ n^{1−d}. ∎

**Lemma D3 (renewal).** Let ϑ > n be a stopping time for the joint filtration of (y, ω, γ, y′, ω′, γ′) (with (y,ω,y′,ω′)
measurable at time n) such that γ_ϑ = γ′_ϑ on {ϑ < ∞}. Then P(∃t > ϑ : γ_t = γ′_t | F_ϑ) ≤ ρ on {ϑ < ∞}.
Consequently, with L := L_{(n,∞)} = #{t > n : γ_t = γ′_t}:
E[(1+λ)^L − 1] ≤ M_1 P(τ < ∞),  E[L (1+λ)^L] ≤ M_2 P(τ < ∞). [proved]

*Proof.* Given F_ϑ, the differences X_r := (γ_{ϑ+r} − γ_ϑ) − (γ′_{ϑ+r} − γ′_ϑ) have independent steps ε_j − ε′_j
(j = ϑ+1, ϑ+2, …) with ε_j ~ p^{ω,v_{j−n}} (or p_0 if j > n+S), ε′_j ~ p^{ω′,v_{j−n}} (or p_0), all independent. By (D0)
couple every ε_j, ε′_j with SRW steps ε^0_j, ε′^0_j that differ from them with probability ≤ dv̄ each. The coupled
process Σ(ε^0_j − ε′^0_j) has the law of (γ_{2r})_{r≥0}, which returns to 0 with probability π_d. Hence
P(∃ 1 ≤ r ≤ t_0 : X_r = 0 | F_ϑ) ≤ π_d + 2d t_0 v̄ ≤ π_d + ε_0/2 (v̄ ≤ v_2).
For r > t_0: among the 2r steps at least r/2 are SRW steps (B = 1; steps after n+S always are) except on an event of
probability ≤ e^{−r/4} (Hoeffding), and on that event P(X_r = 0 | ·) ≤ C_d (r/2)^{−d/2} (F3(ii)). Summing over r > t_0
gives ≤ C_d 2^{d/2}(2/(d−2)) t_0^{1−d/2} + 5e^{−t_0/4} ≤ ε_0/2. So the conditional return probability is ≤ ρ.
Apply this at the successive collision times after τ: on {τ < ∞}, L = 1 + L′ with P(L′ ≥ k | F_τ) ≤ ρ^k. For
non-decreasing g ≥ 0 with g(−1) := 0, E[g(L′) | F_τ] = Σ_{k≥0} (g(k) − g(k−1)) P(L′ ≥ k | F_τ) ≤ Σ_{k≥0} g(k) ρ^k. With
g(k) = (1+λ)^{1+k} and g(k) = (1+k)(1+λ)^{1+k} this gives the two bounds, since (1+λ)^L − 1 and L(1+λ)^L vanish on
{τ = ∞}. ∎

*Step 4 (variance and overlap).* By F2 applied to Π, ⟨F̄_T⟩ = Π(1) ≥ 3/4 and, for every T > n,
Var(F̄_T) = E_{Π⊗Π}[(1+λ)^{L_{(n,T]}} − 1] ≤ E_{Π̃⊗Π̃}[(1+λ)^{L} − 1] ≤ M_1 P(τ < ∞)
(Π ≤ Π̃, the integrand is non-negative and non-decreasing in T; Lemma D3). ln F̄_T is a convex differentiable function of
the finite vector (ξ(x,t))_{n<t≤T} (log of a positive combination of exponentials of linear forms) with
∂ ln F̄_T/∂ξ(x,t) = β μ_T(γ_t = x), μ_T the polymer measure of F̄_T; so ‖∇ ln F̄_T‖² = β² O_T,
O_T := Σ_{n<t≤T} Σ_x μ_T(γ_t = x)², and F̄_T² O_T = Σ_{t,x} (E_Π[∏_{j=n+1}^{T} w(γ_j,j); γ_t = x])². The computation of F2 with
the indicator 1{γ_t = γ′_t = x} inserted gives
⟨F̄_T² O_T⟩ = E_{Π⊗Π}[L_{(n,T]} (1+λ)^{L_{(n,T]}}] ≤ E_{Π̃⊗Π̃}[L (1+λ)^L] ≤ M_2 P(τ < ∞).

*Step 5 (good set, Talagrand, conclusion).* Let P̂ := C_7 n^{1−d}/v̄ ≥ P(τ < ∞) (n ≥ n_2) and K² := 64 β² M_2 P̂. Let n_3
be such that 4M_1P̂ ≤ ¼ for n ≥ n_3. Then for every T > n:
Q(F̄_T < ¼) ≤ Q(|F̄_T − ⟨F̄_T⟩| > ½) ≤ 4 Var(F̄_T) ≤ ¼, and
Q(F̄_T ≥ ¼, β² O_T > K²) ≤ Q(F̄_T² O_T > K²/(16β²)) ≤ 16β² M_2 P̂/K² = ¼.
So G := {ln F̄_T ≥ −ln 4, ‖∇ ln F̄_T‖_2 ≤ K} has Q(G) ≥ ½, and Lemma T (f = ln F̄_T, m = −ln 4) gives
Q(ln F̄_T ≤ −ln 4 − s) ≤ 2 exp(−s²/(4K²(b−a)²)) for all s > 0, T > n.
Since F̄_T → F̄ a.s., Fatou gives Q(ln F̄ < −ln 4 − s) ≤ 2 exp(−s²/(4K²(b−a)²)).
By (D1), Φ > u implies ln F̄ < −(u/2 − D) = −ln 4 − s with s := u/2 − D − ln 4 ≥ u/4 for u ≥ 4(D + ln 4). For u ≥ 8H,
n ≥ u/(8H), so K² ≤ 64 β² M_2 C_7 (8H)^{d−1} u^{1−d}/v̄, and
Q(Φ > u) ≤ 2 exp(−u²/(64 K² (b−a)²)) ≤ 2 exp(−c_D u^{1+d}),  c_D := v̄ / (4096 β² M_2 C_7 (b−a)² (8H)^{d−1}),
for u ≥ u_D := max{u_1, 4(D + ln 4), 8H, 4H(n_D + 1)}, n_D := max{n_2, n_3, 6}. ∎

**Remarks on Theorem D.**
1. *Finite horizon* [proved, same proof]. For N ≤ n, Z^N ≥ e^{−D(N+1)} > e^{−u}. For N > n, Step 1 at horizon N gives
   Z^N ≥ e^{−D−Hn} Y_N(ν_n, n). If N ≥ n+S, Step 2 with Y_N in place of Y gives Y_N(ν_n,n) ≥ e^{−Γ} F̄_N; if N < n+S, the
   identity E_{y,n}[X] = E^ω_{y,n}[X e^{−Σ_{s≤S} ℓ_s}] for X = ∏_{j=n+1}^{N} w(γ_j,j) (a function of the first N−n ≤ S
   steps) gives the same. Step 5 holds for every T = N > n without passing to the limit. Hence
   Q(Z^N < e^{−u}) ≤ 2exp(−c_D u^{1+d}) for u ≥ u_D, uniformly in N; this supersedes Theorem B′ under its hypotheses.
2. *Where the hypotheses enter.* The lower bound w ≥ e^{−D} is used in Step 1 and cannot be dropped: for Gaussian ξ,
   Q(Φ > u) ≥ Q(ln w(0,0) < −2u)·Q(W ≤ e^{u}) ≥ ½e^{−Cu²} (Z = w(0,0)W with W independent of ξ(0,0), ⟨W⟩ ≤ 1), so
   no bound of the form exp(−cu^{1+d}) holds. The upper bound ξ ≤ b is used only through F4. The L² condition is used
   through M_1, M_2 < ∞ (Lemma D3).
3. *Choice of profile.* Any profile v_s ≍ v̄ for s ≤ s_* and v_s ≍ v̄(s/s_*)^{−κ} for s ≥ s_* works if Σ v_s² ≍ v̄²s_*
   (needs κ > ½) and Σ_{s>s_*} (s/s_*)^{−d(1−κ)} ≍ s_* (needs κ < 1 − 1/d); κ = d/(d+2) lies in (½, 1 − 1/d) for d ≥ 3.
4. *Optimality.* Theorem A shows that the exponent 1+d cannot be improved. In Euclidean terms, the proof shows that
   {Φ > u} lies at distance ≥ s/K ≳ u^{(1+d)/2} from the good set G in the coordinates (ξ(x,t))_{t>n}; the box of
   Theorem A changes ≍ u^{1+d} coordinates by O(1), i.e. moves ξ by Euclidean distance ≍ u^{(1+d)/2}.

## 6. Claims ledger (constructor A)

| Id | Claim | Tag | Where |
|---|---|---|---|
| A | Q(Φ > u) ≥ ½exp(−C_A u^{1+d}) (any β, ξ non-degenerate; also Z^N for N ≥ ⌈3u/δ⌉) | [proved], new | §2 |
| C | Q(Φ < −u) ≥ c e^{−Cu}; ⟨Z^l⟩ = ∞ for l > C; (L), (M) false | [proved]; known sharper (Junk–Lacoin 2025) | §3 |
| B | Q(Φ > u) ≤ 2exp(−c_B u^d) (ξ ∈ [a,b], α_dλ < 1) | [proved], new; superseded by D | §4 |
| B′ | Q(Z^N < e^{−u}) ≤ 2exp(−cu^{1+d}/K_0), N ≤ K_0u | [proved], new; superseded by D, Remark 1 | §4 |
| D2 | first-collision bound P(τ < ∞) ≤ C_7 n^{1−d}/v̄ for drifted paths | [proved] | §5 |
| D3 | renewal bound, return probability ≤ π_d + ε_0 for small v̄ | [proved] | §5 |
| D | Q(Φ > u) ≤ 2exp(−c_D u^{1+d}) (ξ ∈ [a,b], α_dλ < 1), also for Z^N uniformly in N | [proved], new | §5 |
| R | A + D: −ln Q(Φ > u) ≍ u^{1+d} in the regime ξ ∈ [a,b], α_dλ < 1 | [proved] (pending audit and blind reconstruction) | §2, §5 |

Standard inputs used without proof: F3(ii) (LCLT sup bound, Lawler–Limic), F4 (Talagrand), uniform integrability of W in
weak disorder (only for Prop C), Hoeffding's inequality.

## 7. Remaining gaps and open points

- (G1) Densities. Everything is stated for tail probabilities on the logarithmic scale; existence and decay of a density
  of Φ (HKLN's literal wording) are not addressed. For discrete ξ even the existence of a density is unclear to us.
- (G2) Beyond the L² region. Theorem A holds throughout; Theorem D uses α_dλ < 1 through M_1, M_2. Extending D to the
  whole weak-disorder region would need a substitute for the second-moment control of F̄_T (e.g. L^p bounds with p < 2 do
  not obviously control the overlap O_T).
- (G3) Environments bounded below but unbounded above (e.g. ξ ≥ a with exponential moments): Step 1 survives, F4 does
  not; a truncation argument seems plausible but is not written.
- (G4) Constants: as β → 0 (law of ξ fixed) our constants behave like c_D ≍ β^{−2} (all other factors in c_D stay
  bounded) and C_A ≍ β^{−1−d/2} (§2, Remark 2); the true small-β order of −u^{−1−d} ln Q(Φ > u) is not determined.
- (G5) Literature: we found no prior proof of an exp(−cu^{1+d}) right-tail bound; a further check is needed before
  claiming novelty.

## 8. Numerical evidence for Lemma D2 — [numerical] (evidence only)

`code_A/collisions.py`, output `code_A/collisions_out.txt` (d = 3, v̄ = 1/6, 10^5 pairs per row, seed 12345). Two
independent walks start at time n uniformly on Λ_n; collisions are counted at times n+1, …, n+T with T = 20 s_* = 120n.
"drift" = the walks of Theorem D (random ω ∈ 𝔹, profile v_s), "plain" = simple random walks (Theorem B).

| n | E[L], plain | E[L], drift | P(L > 0), drift |
|---|---|---|---|
| 4 | 0.1390 ± 0.0016 | 0.1052 ± 0.0014 | 0.0730 |
| 8 | 0.0745 ± 0.0012 | 0.0480 ± 0.0010 | 0.0326 |
| 16 | 0.0384 ± 0.0009 | 0.0171 ± 0.0006 | 0.0119 |
| 32 | 0.0175 ± 0.0006 | 0.0050 ± 0.0003 | 0.0035 |
| 45 | 0.0109 ± 0.0005 | 0.0028 ± 0.0002 | 0.0019 |

Local log-log slopes of the drifted E[L]: 1.13, 1.49, 1.77, 1.71, consistent with the approach to d − 1 = 2 predicted by
Lemma D2 (the drift beats diffusion only once s_* = 6n ≪ n², so small n is a crossover regime). The plain counts are
truncated at T = 120n, which biases their slope upward (the untruncated plain count decays like n^{2−d} = n^{−1}); they
serve only as a reference.
