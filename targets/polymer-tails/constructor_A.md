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
| Thm D | Q(Φ > u) ≤ 2 exp(−c_D u^{1+d}) for u ≥ u_D | ξ ∈ [a,b], α_d λ < 1 | see §5 for the tag |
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
