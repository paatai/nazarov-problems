Curated by Paata Ivanisvili

# N066, upper bound for P{N_z ≥ N}: what N neighbours force, and a reduction to the price of near-connections

Target `neighbour-tail-upper`. Constructor A. Started Tuesday 22 December 2026, 05:06 PT; this version 07:49 PT.

**Status: PARTIAL (unconditional theorems, awaiting hostile audit and blind reconstruction). No exponent p > 1 is proved for P{N_z ≥ N}; the best upper bound is still Ce^{−cN}.** Proved: if N_z ≥ N, then, outside an event of probability at most C exp(−N^{7/5}), at least 3N/4 of the N boundary saddles are *thin*: one of the two basins that meet at the saddle s fills only an area ≤ π exp(−2cN^{2/5}) of the unit disc about s, although s is on its boundary. So a configuration with N neighbours that is cheaper than exp(−N^{7/5}) needs about N exponentially precise near-connections between saddles. A trade-off version with a parameter Y is given, and every joint estimate of the form exp(−cNT^γ), γ > 0, for N thin saddles is shown to give an exponent p = 1+2γ/(3+2γ) > 1; γ = 1 would give 7/5, the exponent of the known lower bound for the probability. The structure of the near-connections (a tree with at most four children per saddle) is proved. Not claimed: any such joint estimate; Section 7 says where the attempts stop.

---

## 1. Claims

> **Notation.** ξ_0, ξ_1, … independent standard complex Gaussian variables (density π^{−1}e^{−|u|²}); f(z) = Σξ_kz^k/√k!; 𝒵_f its zero set; U = log|f| − ½|z|²; X = −∇U. A *gradient curve* is a maximal trajectory of dZ/dt = X(Z) in ℂ∖𝒵_f. B(e) = {e} ∪ {z : the gradient curve through z ends at e} is the basin of e ∈ 𝒵_f. For w ∈ B(e)∖{e} let T(w) ∈ (0,∞) be the time in which the curve goes from w to e. A saddle s of U has two descending separatrices (gradient curves that start at s); almost surely each of them ends at a zero. Two basins are neighbours if they share a boundary gradient curve; a_z is the zero with z ∈ B(a_z), and N_z is the number of neighbours of B(a_z). |·| is also the area, P* the outer probability, D(w,r) a disc.
>
> A saddle s is called **T-thin** if one of its descending separatrices ends at a zero e with |B(e) ∩ D(s,1)| ≤ πe^{−2T}.
>
> **Theorem 1.** There are absolute constants C_0 ≥ 1 and c_0 ∈ (0,1) such that the following holds for all z ∈ ℂ, N ≥ C_0 and 1 ≤ Y ≤ c_0N. Put T = c_0N^{2/3}Y^{−2/3}. Outside an event of outer probability at most C_0e^{−NY}: if N_z ≥ N, and if s_1,…,s_N are saddles such that s_k has one descending separatrix that ends at a_z and one that ends at b_k, where b_1,…,b_N are different from each other and from a_z, then at least 3N/4 of the s_k are T-thin. (Almost surely such s_k exist when N_z ≥ N.) For these k there is e_k ∈ {a_z,b_k} with |s_k−e_k| ≥ c_0√N and T(w) > T for all w ∈ B(e_k)∩D(s_k,1).
>
> **Corollary 2.** For N ≥ C, P*{N_z ≥ N, and fewer than 3N/4 of the s_k are c_0N^{2/5}-thin for some choice of the s_k} ≤ C exp(−N^{7/5}).
>
> **Theorem 3 (reduction).** Let 𝒯(m,T) be the event that at least m saddles are T-thin and have one descending separatrix that ends at a_0 and one that ends at another zero. Suppose that for some γ ∈ (0,1] and c_1, C_1 > 0: P*(𝒯(m,T)) ≤ C_1exp(−c_1mT^γ) for all m ≥ C_1 and C_1 ≤ T ≤ m. Then P{N_z ≥ N} ≤ C exp(−cN^p) for all N ≥ 1, with p = 1+2γ/(3+2γ).
>
> **Theorem 4 (near-connections form a tree; deterministic).** See Section 5. Roughly: on both sides of a thin saddle s_k of B(a), at flux distance ≤ 2πe^{−2T}, there passes an ascending separatrix of a lower boundary saddle of B(a); if s'(k) is the higher one of these two saddles, then every saddle is s'(k) for at most four k.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 1, Corollary 2 | [proved], Section 4; uses Lemmas 4.1, 4.2, Theorems 1.2, 1.4, 4.3 of [NSV] and Lemma "NS" of [Iva] |
| Theorem 3 | [proved], Section 4 |
| Theorem 4 | [proved], Section 5; uses facts (F1) only |
| Hypothesis of Theorem 3 for some γ > 0 | [open]; γ = 0 is known, γ > 1 is impossible (Section 6) |
| P{N_z ≥ N} ≤ exp(−cN^p) for some p > 1 | [not proved] |
| Exponents 13/11 and 5/4 of the first sketch | [failed]: the argument used an independence that is not available (Section 7) |

## 3. Facts used
[NSV] = F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, Geom. Funct. Anal. 17 (2007) 887–935; numbers of arXiv:math/0510654v3. [Iva] = the project's paper `paper/gef-basins/main.tex`. C, c > 0 are absolute constants that may change.

**(F1)** Almost surely ([NSV], Theorem 1.2, Lemma 7.2; [Iva], Proposition "global", Lemmas "flow", "sides", "NS"): all zeros are simple; critical points are nondegenerate and do not accumulate; every gradient curve is bounded; there are no saddle connections; every basin is open, bounded, and has area π; each descending separatrix ends at a zero; a point that is neither a zero nor a critical point and lies in no basin lies on an ascending separatrix of a saddle; if p is on an ascending separatrix of the saddle s, then the two sides of the separatrix near p lie in the two basins at the ends of the descending separatrices of s; U decreases strictly along gradient curves; N(a) is the number of zeros b ≠ a such that some saddle has one descending separatrix ending at a and the other one at b. Below, f has all these properties.
**(F2)** ([NSV], Lemma 4.1) P{max_{|z|≤ϱ}U > M} ≤ Cϱ² exp(−ce^{2M}) for ϱ ≥ 1, M > 0.
**(F3)** ([NSV], Lemma 4.2) P{max_{|z|≤ϱ}|f| ≤ e^{−3ϱ²}} < e^{−8ϱ⁴} for ϱ ≥ 1.
**(F4)** ([NSV], Theorem 4.3) For β > 0 there is c(β) > 0 such that for ϱ ≥ ϱ(β) and log²ϱ ≤ M ≤ ϱ²: with probability ≥ 1−exp(−c(β)ϱM^{3/2}) there is no curve γ ⊂ D(0,ϱ⁴) with diam γ ≥ βϱ and max_γU < −M.
**(F5)** ([NSV], Theorem 1.4) Let Q(0,R) be the square with centre 0 and side 2R. For R ≥ 1 the (outer) probability that some gradient curve joins ∂Q(0,R) with ∂Q(0,2R) is ≤ C exp(−cR(log R)^{3/2}).
**(F6)** *For every zero e and t ≥ 0, |{w ∈ B(e)∖{e} : T(w) ≥ t}| = πe^{−2t}.* Proof. An ascending curve in B(e) is bounded and U is bounded below on it, so it stays in a compact subset of ℂ∖𝒵_f and exists for all times. Hence the flow Φ^t of X maps {T > t} bijectively onto B(e)∖{e}. As div X = −ΔU = 2 off the zeros, its Jacobian is e^{2t} (Liouville). So e^{2t}|{T > t}| = π. Let t' ↑ t. ∎

## 4. Proof of Theorems 1 and 3

By the stationarity of U let z = 0, and write a = a_0. Put
 r_0 = √N/40, β = 1/320 (so β√N = r_0/8), M = C_1N^{1/3}Y^{2/3} with C_1 = c(β)^{−2/3},
c(β) from (F4). N is large, so r_0 ≥ 8. We require c_0 ≤ C_1^{−3/2}; then M ≤ N for Y ≤ c_0N.

**The exceptional events.**
 Ω_1: for one of R' = R, 2R, 4R, 8R, R = N²/64, some gradient curve joins ∂Q(0,R') with ∂Q(0,2R'). By (F5) P*(Ω_1) ≤ Ce^{−cN²}.
 Ω_2: max_{|z|≤N²}U > M. By (F2) P(Ω_2) ≤ CN⁴exp(−ce^{2M}) ≤ Ce^{−N²}, because M ≥ C_1N^{1/3}.
 Ω_3: some disc D(w,r_0), |w| ≤ N², contains at least N/4 zeros. *Claim: P(Ω_3) ≤ Ce^{−cN²}.* Every such disc is contained in one of at most CN³ discs of radius ϱ = 2r_0, and by stationarity it suffices to consider D(0,ϱ). Suppose that it contains zeros b_1,…,b_n, n ≥ N/4. Divide f by the Blaschke product of the disc D(0,6ϱ) with these zeros. For |z|, |b| ≤ ϱ each factor is at most 6ϱ·2ϱ/(36ϱ²−ϱ²) = 12/35 < e^{−1}. So max_{|z|≤ϱ}|f| ≤ e^{−N/4}max_{|z|≤6ϱ}|f|. By (F2), outside an event of probability ≤ CN exp(−ce^{N/8}), the last maximum is ≤ exp(18ϱ²+N/16). As 18ϱ² = 72N/1600 ≤ N/16, we get max_{|z|≤ϱ}|f| ≤ e^{−N/8} ≤ e^{−3ϱ²}, because 3ϱ² = 12N/1600. By (F3) this has probability < e^{−8ϱ⁴} = e^{−cN²}.
 Ω_4: there is a curve γ ⊂ D(0,N²) with diam γ ≥ β√N and max_γU < −M. By (F4) with ϱ = √N, P(Ω_4) ≤ exp(−c(β)√N·C_1^{3/2}√N·Y) = e^{−NY}.
For c_0 small, NY ≤ c_0N² is at most the exponent cN² in the first three bounds. So the union has outer probability ≤ C_0e^{−NY}.

**Outside these events.** Let N_0 ≥ N and s_k, b_k as in the theorem.
*Positions.* The gradient curve from 0 to a starts in Q(0,R), so a ∈ Q(0,2R). The separatrix from s_k to a ends in Q(0,2R), so s_k ∈ Q(0,4R). The separatrix from s_k to b_k starts in Q(0,4R), so b_k ∈ Q(0,8R). If e ∈ {a,b_k} and w ∈ B(e)∩D(s_k,1), then w ∈ Q(0,8R), and the curve from w to e lies in Q(0,16R) = Q(0,N²/4) ⊂ D(0,N²).
*Far ends.* Outside Ω_3 at most N/4 of the different zeros b_k lie in D(a,r_0). Let k be one of the other indices (at least 3N/4 of them). Then |b_k−a| ≥ r_0, so |s_k−e| ≥ r_0/2 for some e = e_k ∈ {a,b_k}.
*Travel time.* Let w ∈ B(e)∩D(s_k,1), w ≠ e, and let γ be the gradient curve from w to e. |w−e| ≥ r_0/2−1 ≥ 3r_0/8. Since U → −∞ at e, there is a first point q on γ with U(q) ≤ −M. After q, U < −M on γ. Outside Ω_4 every compact arc of γ after q has diameter < β√N, so |q−e| ≤ β√N = r_0/8. Hence |w−q| ≥ r_0/4; in particular q ≠ w and U(q) = −M. Outside Ω_2, U(w) ≤ M. Let t be the time from w to q. Then
 r_0/4 ≤ ∫_0^t|X| ≤ (t∫_0^t|X|²)^{1/2} = (t(U(w)−U(q)))^{1/2} ≤ (2Mt)^{1/2}.
So T(w) > t ≥ r_0²/(32M) = cN^{2/3}Y^{−2/3}, with c = 1/(51200C_1). We take c_0 ≤ min(c,1/80).
*Conclusion.* B(e_k)∩D(s_k,1) ⊂ {e_k}∪{w ∈ B(e_k) : T(w) ≥ T}, and in fact e_k ∉ D(s_k,1). By (F6) its area is ≤ πe^{−2T}. The existence of the s_k is the last statement of (F1). ∎

**Corollary 2** is the case Y = N^{2/5}: N·Y = N^{7/5} and N^{2/3}Y^{−2/3} = N^{2/5}.

**Proof of Theorem 3.** By Theorem 1, P{N_0 ≥ N} ≤ C_0e^{−NY}+P*(𝒯(m,T)), m = ⌈3N/4⌉, T = c_0(N/Y)^{2/3}. Take Y = N^{2γ/(3+2γ)}. Then N/Y = N^{3/(3+2γ)}, C_1 ≤ T ≤ m for large N, and NT^γ = c_0^γN·N^{2γ/(3+2γ)} = c_0^γN^p, NY = N^p. For bounded N enlarge C. ∎

## 5. Near-connections form a tree (Theorem 4)

Let f satisfy (F1), and let a be a zero. The *flux* of an arc J of a level curve of U is ∫_J|∇U|dl. Let s_1,…,s_K be different saddles; suppose that s_k has a descending separatrix δ_k that ends at a. Let J_1,…,J_K be pairwise disjoint compact arcs of level curves {U = u_k}, without critical points, such that δ_k meets J_k at an interior point p_k, and such that
 (i) the part of δ_k between s_k and p_k does not meet J_j for j ≠ k;
 (ii) T ≥ T_0 on J_k∩B(a), and each of the two components of J_k∖{p_k} has flux > 2πe^{−2T_0}.
Let I_k be the component of J_k∩B(a) that contains p_k.

> **Theorem 4.** (a) I_k has flux ≤ 2πe^{−2T_0}. Its end points p_k^+, p_k^- are interior points of J_k. Each p_k^± lies on an ascending separatrix σ_k^± of a saddle s_k^± with U(s_k^±) < u_k, and a descending separatrix of s_k^± ends at a.
> (b) Choose ε = ε_k ∈ {+,−} such that s'(k) := s_k^ε has the larger value of U among s_k^+, s_k^-. The map k ↦ (σ_k^ε, side of σ_k^ε on which I_k lies near p_k^ε) is injective. So every saddle is s'(k) for at most four k, and there are at least K/4 different saddles s'(k).

*Proof.* (a) A trajectory meets a level curve at most once. So the map (w,r) ↦ Φ^r(w), w ∈ I_k, −∞ < r < T(w), is injective into B(a) (backward times: see (F6)). Since X is normal to J_k and the Jacobian of Φ^r is e^{2r}, the area of its image is ∫_{I_k}∫_{−∞}^{T(w)}e^{2r}dr|∇U|dl = ½∫_{I_k}e^{2T(w)}|∇U|dl ≤ π. This is the bound for the flux. By (ii) the ends of I_k are interior points of J_k. They are in ∂B(a), so they are in no basin (basins are open and disjoint), and they are neither zeros nor critical points. By (F1) they lie on ascending separatrices of saddles; points of B(a) accumulate at p_k^±, so one of the basins at s_k^± is B(a).
(b) Let j ≠ k have the same image (σ,side), σ an ascending separatrix of s' = s'(j) = s'(k); put p = p_k^{ε_k}, p̃ = p_j^{ε_j}. Both are on σ. They are different points, so u_j ≠ u_k, say u_j < u_k. Every point y ∈ I_k is in B(a), so its curve crosses the level u_j at exactly one point G(y), and G is continuous on I_k by transversality. The curve of p is σ, it passes p̃ before it goes to s'. So G extends continuously to p with G(p) = p̃. The flow preserves the sides of σ, therefore G(y) ∈ I_j for y near p. Let I* be the open arc of J_j between p̃ and p_j; I* ⊂ I_j ⊂ B(a). We claim G(I_k) ⊂ I*. Otherwise, moving y from p along I_k, there is a first y_0 ∈ I_k with G(y_0) ∉ I*, and then G(y_0) ∈ {p̃,p_j}. But G(y_0) ∈ B(a) and p̃ ∉ B(a). If G(y_0) = p_j, then y_0 is on δ_j above p_j, i.e. between s_j and p_j, and on J_k; this contradicts (i).
Now let p* be the other end of I_k, on the ascending separatrix of s*, the other one of the saddles s_k^±. If U(s*) < u_j, then the curve of p* also crosses the level u_j, and G extends continuously to p*. So G(p*) is in the closure of I*, which is contained in B(a)∪{p̃}. As p* ∉ B(a), G(p*) = p̃. Then p* and p are on the same trajectory and on the same level, so p* = p, which is impossible for the two ends of an arc. Hence U(s*) ≥ u_j > U(s'), which contradicts the choice of s'(k) = s'. ∎

*Remark.* By Theorem 1 (last statement), condition (ii) with T_0 = T holds at the thin saddles with e_k = a for all arcs J_k ⊂ D(s_k,1) with fluxes > 2πe^{−2T} on both sides of p_k. The saddles with e_k = b_k are thin on the other side; there the same statement (a) holds with b_k in place of a.

## 6. Bearing on the question
[NSV], Question 12.4: "Find the order of decay of P{N_z > N} as N → ∞." Known: exp(−CN^{7/5}) ≤ P{N_z ≥ N} ≤ Ce^{−cN} (lower bound: `targets/neighbour-tail-lower`; upper bound: `targets/basin-counts-chains`). **The upper bound is not improved here.** What is new:
1. *The exponent 7/5 is explained from above.* All mechanisms other than near-connections (overcrowding of zeros, deep valleys) cost at least N^{7/5}. If the answer is larger than exp(−N^{7/5}) by more than a constant in the exponent, then this is due to N simultaneous near-connections of precision exp(−cN^{2/5}) that cost less than N·N^{2/5}.
2. *The missing estimate is isolated:* the hypothesis of Theorem 3. Any γ > 0 gives p > 1. It holds with T^γ replaced by a constant (this is the known bound e^{−cN}). It cannot hold with γ > 1: the proof of Theorem 3 would give an exponent larger than 7/5, against the lower bound of `targets/neighbour-tail-lower`.
3. For fixed A (Y = A): outside an event of probability C_0e^{−AN} the precision is even exp(−c_AN^{2/3}).

## 7. Where the attempts at the hypothesis of Theorem 3 stop
Details are in `SKETCH.md`. Let s_1,…,s_m be T-thin.
1. *Independence.* An event at s_k of precision e^{−T} is independent, up to this precision, only of the behaviour of f at distances ≳ √T. So one can use only about N/T saddles, with gain T each: total N, i.e. γ = 0. The exponents 13/11 and 5/4 in the first version of the sketch used more than this and are withdrawn.
2. *Perturbation.* Along f → f(1+εh), h = ψ/f, ψ entire, the flux distance D_k of the near-connection has the derivative Λ_k(h) = Im∫e^{−2t}dh(γ_k(t)) ([Iva], Melnikov formula). If |Λ_k(h_k)| were bounded below for local perturbations h_k by more than the influence of h_j, j ≠ k, on D_k, then a maximum principle would give the product estimate, hence γ = 1 on a sparse set of saddles. But Λ_k can be small for all h at once: this happens when the path of s_k winds around s_k and its time measure 2e^{−2t}dt is close to the harmonic measure of the loop seen from s_k. With a budget Y per saddle, such degenerate saddles cannot be excluded by counting. For fixed points in place of saddles the difficulty disappears, because local translations preserve the law of f and move the strands relative to the point; at a saddle they move the saddle and the strand together.
3. *One saddle.* Moving one zero towards the path until it captures the path shows that D_k is not flat, and suggests P ≤ exp(−T/Y^C) for one saddle. But a bound for the slices in each variable does not give a bound for the product over many saddles (Loomis–Whitney goes in the other direction).

## 8. Literature
Read: [NSV] §§4, 6–9, 11, 12; the project's `paper/gef-basins`, `paper/basin-tails`, the statements of `targets/neighbour-tail-lower`, `targets/basin-counts-chains`. No new search; the sheet N066 records the searches up to 21 December 2026 (nothing on the tails of N_z). *Verdict:* Theorems 1, 3, 4 NEW AS FAR AS WE CAN TELL. *Credit:* the argument "length² ≤ time × drop, and a long curve cannot be deep" is the length and area estimate of [NSV], Section 8 and Theorem 4.3; the bound for many zeros in a disc is the classical Jensen argument combined with [NSV], Lemma 4.2; the description of neighbours by saddles is from [Iva].

## 9. Steps an auditor should attack hardest
1. Section 4, *Travel time*: the estimate is for all points w of B(e_k) in the unit disc about s_k, not only for the separatrix.
2. (F4): the range log²ϱ ≤ M ≤ ϱ², and that the exponent c(β)ϱM^{3/2} equals NY for the chosen M.
3. Ω_3: the constants 12/35 < 1/e, 18ϱ² ≤ N/16, 3ϱ² ≤ N/8 for ϱ = √N/20.
4. Section 5(b): continuity of G at the ends, the meaning of "side", and the use of (i).
5. That the choice of the saddles s_k in Theorem 1 is arbitrary (the exceptional event does not depend on it).

## 10. Proposed text for the sheet N066 (section "Our progress", after the bounds)
```latex
\emph{What a large $N_z$ needs.} Call a saddle $s$ of $U$ $T$-\emph{thin} if one of the two basins at $s$ meets the unit disc about $s$ in a set of area at most
$\pi e^{-2T}$. There are absolute constants $C,c>0$ such that for $N\ge C$ and $1\le Y\le cN$ the following holds outside an event of probability at most $Ce^{-NY}$:
if $N_z\ge N$, then at least $\frac34N$ of the $N$ saddles that separate the basin of $z$ from its neighbours are $T$-thin with $T=cN^{2/3}Y^{-2/3}$. For $Y=N^{2/5}$ this
is the precision $\exp(-cN^{2/5})$ and the exceptional probability $\exp(-N^{7/5})$. Hence the order $\exp(-cN^{7/5})$ would follow from the estimate $\exp(-cNT)$
for the probability that a basin has $N$ $T$-thin saddles; an estimate $\exp(-cNT^{\gamma})$ with any $\gamma>0$ would give $\P\{N_z\ge N\}\le\exp(-cN^{p})$ with
$p=1+\frac{2\gamma}{3+2\gamma}>1$. No such estimate with $\gamma>0$ is known. (Proof: at most $N/4$ of the neighbouring zeros are within distance $c\sqrt N$ of the zero of $B_z$, since more would cost
$e^{-cN^2}$; a gradient curve of length $\ell\ge c\sqrt N$ whose drop is $h$ needs the time $\ell^2/h$, and $h\le CN^{1/3}Y^{2/3}$ outside an event of probability $e^{-NY}$
by \cite[Theorem~4.3]{NSV07}; the points of a basin with travel time $>t$ have area $\pi e^{-2t}$.)
```
