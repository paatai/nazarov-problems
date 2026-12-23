Curated by Paata Ivanisvili

# Second check of Section 12 of `blind_reconstruction_A.md` (cacti with empty cycles)

22 December 2026, 03:35–03:43 PT. Checked: `blind_reconstruction_A.md`, md5 9246a39cd7cd1f3cf59a89f2a22e9f74, Section 12 (Theorem 7, Corollary 8). Notation of that file: q polynomial, c_h its critical points, μ_h their multiplicities, k_h = μ_h+1, T̂(q) the plane tree, 𝒞(q) the graph in which every star with k_h ≥ 3 is replaced by a cycle with empty interior.
The reader is the author of `audit_hostile_A.md`. He read Section 12 after his own report was final; he had no proof of this statement of his own. So the theorem has **one author and one auditor**; a blind reconstruction is missing (`blind_statements_B.md` is prepared for it).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 7** (every point a_j of integer weight n_j ≥ 2 of a Morse–Smale configuration can be replaced by a cluster whose zero graph is 𝒞(q_j); every cycle gives one more maximum) | **VALID WITH FIXES** (C1–C3, text only) |
| **Corollary 8** (every plane cactus with empty cycles is the zero graph of a Morse–Smale configuration; 1+f maxima, 0 ≤ f ≤ (N−1)/2) | **VALID** |

## 2. Fixes

- **C1 (order of the quantifiers).** The polynomials q_{j,t} depend on (φ_i), because H_{j,t}(te^{iφ_j}ζ) does (only for one single point, k = 1, they do not). Write: "For all (φ_j) outside a finite union of hyperplanes φ_j = const there are t_0 > 0 and polynomials q_{j,t}, 0 < t < t_0, of degree n_j with q_{j,t} → q_j such that …".
- **C2 (Step 3 (ii), start).** At |u| = Sϖ one has arg Q_h−arg Q_h(c_h) = Im(C_tu^k)+O(|u|^{k+1}). The error is at most ε_S(Sϖ)^k if t is small for given S. Also, |u| need not increase, only log|Q_h(c_h)/Q_h|, which is comparable to |u|^k; so |u| ≥ (1−o(1))Sϖ on the whole way, which is enough for all estimates.
- **C3 (last sentence: "whose interior contains one maximum and no other critical point or sink").** A reason should be given: as t → 0 the closed curve J_t formed by the k edges converges to the star of c_h, which is a tree. Let 𝒰 be a small closed disc that contains this star in its interior. The connected set S²∖𝒰 does not meet J_t; so one side D_t of J_t lies in 𝒰. The only points of A_t in 𝒰 are v_1,…,v_k, the only critical points of U_t in 𝒰 are the k saddles, which lie on J_t, and one maximum. Every face of the zero graph contains a maximum (Theorem 1.4 of the paper); so D_t is one face, and it contains the maximum near c_h.

## 3. Line by line

*Setting.* At c_h, q = q(c_h)(1+Cu^{k}+…); k_h descending and k_h ascending directions. Number of edges of T̂(q): Σk_h = n−1+#h, number of vertices n+#h; no cycle by the argument of Lemma 4(b) (only finitely many trajectories come from the critical points). So T̂(q) is a tree, and the neighbours v_1,…,v_k of c_h are different. |E_q| = Σk_h. Correct.

*Corollary 8.* A cycle of 𝒞 cannot contain an edge in its interior: such an edge would lie on two bounded faces, or twice on one, which the hypotheses exclude. So 𝒞 is a cactus whose cycles are the boundaries of the bounded faces. Edges: N−1+f; T̂ has N+#h vertices and Σk_h = N+#h−1 edges and is connected, a tree. Σ(k_h−1) = N−1 gives 2f ≤ N−1. Glueing: crossing the slit at c_h with increasing arg w is crossing a ray Cu^k > 0 counterclockwise, so it leads from the sheet of v_i to that of v_{i+1}: the orientation is right. χ(X) = N−Σ(k_h−1) = 1; one end; q is a polynomial with simple zeros, critical points c_h of multiplicity k_h−1 and critical values of modulus one with the prescribed arguments. Correct.

*Step 1.* The identity (1+t²|ζ|²)(1+t²|c|²) = |1+t²c̄ζ|²+t²|ζ−c|² and (12.1) recomputed. The unknowns are p = (p_j), deg p_j ≤ n_j−1. H_{j,t} depends on t and on the other p_i, but at t = 0 it is constant in ζ for all p; so the linear part of the conditions at (0,0) is p_j ↦ (p_j^{(l)}(c_h))_{1≤l≤μ_h}. Kernel: p_j′ divisible by a polynomial of degree Σ_{μ_h≥2}μ_h =: m_j ≤ n_j−1, dimension 1+(n_j−1−m_j) = n_j−m_j. So the map is onto, and the implicit function theorem applies, also uniformly in (φ_j). Correct.

*Step 2.* ∂_ζg_h = O(t²|u|). |Q_h′/Q_h| ≥ c|u|^μ. No critical point for S_0ϖ ≤ |u| ≤ u_0, ϖ = t^{2/(μ−1)}, since |u|^{μ−1} > const·t² there. With ϖ^k = t²ϖ² the scaled potential is W = Re(Cs^k)−(N/2)|s|²; the remainder |u|^{k+1} is t²ϖ²·O(ϖ). Critical points: kCs^μ = N s̄, so Cs^k = (N/k)|s|² > 0: k points; |W_ss| = (k−1)N/2 > N/2 = |W_{ss̄}| because k ≥ 3; second derivative in the radial direction (μ−1)N > 0. s = 0 is a nondegenerate maximum (k ≥ 3). Correct.

*Step 3 (i).* Ġ = −k²|C|²|s|^{2μ}+kNG for G = Cs^k recomputed. Im G = Im G_0·e^{kNτ} ≠ 0 stays finite in finite time. If the trajectory existed for all times, then |G| ≥ |Im G| → ∞ and d Re G/dτ ≤ −c|G|^{2μ/k} with 2μ/k > 1, so Re G → −∞ in finite time, a contradiction. So the trajectory reaches infinity in finite time with arg G → ±π. Correct.

*(ii).* d log Q_h/dτ = −|Q_h′/Q_h|²−2(Q_h′/Q_h)∂_{ζ̄}g_h recomputed. |d arg Q_h| ≤ C t²|u|^{1−μ}|d log|Q_h||. With L = log|Q_h(c_h)/Q_h| ~ |u|^k the integral is t²∫L^{(1−μ)/k}dL = O(t²L^{2/k}) = O(t²|u|²), because 1+(1−μ)/k = 2/k > 0; and t²|u|² ≤ S^{1−μ}|u|^k for |u| ≥ Sϖ. So the trajectory cannot leave the sector, it reaches |u| = u_0 in finite time, and there arg Q_h−arg Q_h(c_h) = O(ε_S(Sϖ)^k+t²u_0²) → 0. Correct (with C2).

*(iii), end.* Correct (with C3). All descending separatrices end at points of A_t, so A_t is Morse–Smale; the ascending ones need not be followed. Count: S_t−M_t = S_0−M_0+Σ_jΣ_hμ_h = (k−2)+(N−k) = N−2, as it must be.

*Edges of G_0 at a_j.* E_q is the set of all ascending directions of log|q_j|, also of those at multiple critical points; for θ−φ_j ∉ E_{q_j} the proof of Proposition 6(2) applies without change, since the trajectory from infinity stays away from all c_h. Correct.

## 4. Own numerical test (other examples than in the report; evidence only)

`code_audit_A/cactus_own_check.py` (solution of the conditions of Step 1, also for several clusters), `cf3.cpp`. Expected graph and degrees in all 27 cases, for t = 0.1, 0.03 (one cluster) and t = 0.1, 0.05, 0.02 (several clusters):
- one point: triangle; 4-cycle; triangle with an edge; bow-tie; 4-cycle and triangle with a common vertex; three triangles with a common vertex; 5-cycle with two more edges;
- weights (3,1): triangle with a pendant edge; (5,1): bow-tie with a pendant edge; (3,3): two triangles joined by an edge (N = 6, degrees 3,3,8); (5,4,1): N = 10, M = 4; three points of weight 3 at the vertices of a triangle: N = 9, M = 5, degrees 3,3,3,6,9.

*Quantitative test of Steps 2 and 3.* The proof predicts that the two edges that come from the cycle around c_h to v_i arrive there at an angle of order ϖ^k = t^{2k/(μ−1)}. Observed exponents (`cactus_scaling.py`): 5.65, 5.85 (μ = 2, predicted 6); 3.92, 3.98 (μ = 3, predicted 4); 3.29, 3.32 (μ = 4, predicted 10/3); 2.94, 2.98 (μ = 5, predicted 3).

*Warning for programs.* Because of this small angle the order of the edges at a point is easily read wrongly. My first run gave the degrees 7,7 instead of 5,9 for the 5-cycle with two edges at t = 0.03: the arrival angle had been read at a distance of up to 2 percent, with an error of about 10⁻⁴. With angles read close to the points the disagreement disappears. The same error explains two of the 14 types reported for N = 4 (errata E9 in `constructor_A.md`).

## 5. What the theorem gives

- For every N and every f with 0 ≤ f ≤ ⌊(N−1)/2⌋ there are maps in T_N with exactly 1+f vertices; before, families for every N were known only with one vertex (Theorem 2) and with two (Theorem 4).
- For N = 4: the triangle with a pendant edge. Together with the results that are checked twice (path, star, 4-cycle, K_4, a double edge with one pendant edge at each end) and with two further maps that the proof of Theorem 4 in `blind_reconstruction_A.md` gives for other angles φ_1 (double edge with two pendant edges at one end; double edge with a path of two edges at one end), eight of the 12 types seen numerically are then proved.
- It does not give cycles with something inside, cycles of length two, or two faces with a common edge; no restriction follows.

## 6. Known and new

*Known:* plane trees as graphs of polynomials with simple critical points (Marin 1987; Shub–Tischler–Williams 1988). For arbitrary polynomials, also with multiple critical points and with trajectories between critical points, the trees are described by M. Zach, *On the topology of complex univariate polynomials*, Mat. Contemp. 53 (2023), DOI 10.21711/231766362023/rmc535, Theorem 3.5 (after N. A'Campo); there the multiplicity of a zero is the number of edges that end at it, so the statement needed here (simple zeros) is not literally that theorem. It follows from the glueing of sheets, as in the report.
*New as far as I can tell:* that a multiple critical point can be kept in the presence of the other points and of the curvature of the sphere (Step 1), and that the spherical term then splits it into one maximum and k saddles. Searches on 22 December 2026, 03:40 PT (ten arXiv queries, web): nothing.

## 7. Sheet

Not on the sheet N069 for the moment. After a positive blind reconstruction I would accept:

```latex
\item[(2$'$)] \emph{Points can be replaced by cacti.} In (2) the trees $T_j$ can be replaced by plane cacti with empty cycles: connected plane graphs with
$n_j$ vertices in which every bounded face is bounded by a cycle of length at least three and no two bounded faces have a common edge. Every cycle
gives one more local maximum. In particular every plane cactus with empty cycles with $N\ge2$ vertices is the zero graph of a Morse--Smale
configuration of $N$ points; so for every integer $f$ with $0\le f\le(N-1)/2$ some skeleton in $\mathcal T_N$ has exactly $1+f$ vertices.
```
