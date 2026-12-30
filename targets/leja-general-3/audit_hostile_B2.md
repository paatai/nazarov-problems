Curated by Paata Ivanisvili

# N162, constructor_B2 (leja-general-3), Theorem 1 for finite unions of segments: hostile audit

Target: `n162_B2_audit_version.md` = `targets/leja-general-3/constructor_B2.md`, md5 134ccfba01b170d33c3c72be92546fcd. Started: Wed 30 December 2026, 01:43 PT. No blind report was opened.

STATUS: FINAL, 01:53 PT, 30 December 2026.

## Verdict table

| Item | Verdict |
|---|---|
| **Theorem 1** (nodes on F) | **VALID WITH FIXES** (three local repairs, Issues 1 to 3; complete texts given) |
| Theorem 1 with arbitrary x_0 ∈ K (Remark 2) | VALID WITH FIXES (Issue 4) |
| Lemma 1 (reduction to a graph) | VALID |
| Lemma 2, Proposition 3 (reduction to a process) | VALID |
| Lemmas 4, 5 (kernel) | VALID |
| Lemma 6, Lemma 7 (compensating kernel, branch points) | VALID (cosmetic: 5(a)) |
| Lemma 8 (generator), (SM) | VALID |
| density of a re-entrance (text before Lemma 9) | WRONG as written at branch points; corrected in Issue 1; all uses stay correct |
| Lemma 9 | VALID |
| Lemma 10 | VALID WITH FIXES (Issue 2: upcrossings with a gap) |
| Lemma 11 | VALID |
| Lemmas 12, 13, 14 | VALID (with Issue 1) |
| Lemma 15 | VALID WITH FIXES (Issue 3: definition of an attempt) |
| Summation, end of the proof | VALID |

No fatal error.

## 1. Step table

### 1.1 Reduction to a graph and to a process (Sections 3, 4)

| Step | What I checked | Result |
|---|---|---|
| Lemma 1 | a face of Γ_0 lies in Ω_K or is disjoint from it, since F = ∂Ω_K; Ω_K minus finitely many points is connected, so finitely many cuts in Ω_K join all faces in Ω_K; the cut intervals do not meet F; x ∈ F lies on the closure of a face in Ω_K, also if x is a vertex (a sector at x belongs to the face); removing the edges without Ω_1 on a side does not enlarge Ω_1 | correct; the argument with isolated points is not needed |
| consequences used later | every point of Γ is on ∂Ω, so for all z,w ∈ Γ∖V there is a common component (Ω) and P(z,w) > 0; all angles are positive (straight sides); cut ends are vertices with κ = ½ | correct |
| Lemma 2, choice of y, I | as in my first audit (Lemmas 10, 11 there); M_{j+1}−M_j ≤ log diam K is included; N−N' ≤ \|V\| | correct |

### 1.2 The kernel (Section 5)

| Step | What I checked | Result |
|---|---|---|
| Lemma 4(a), (c) | as in the first audit | correct |
| Lemma 4(b) | now R may have different slopes on the edges at a vertex: in a sector the extension of piecewise linear data is r(A cos θ+B sin θ), and r log r for α = π; the gradient is O(r^{κ−1}+log(1/r)), so the flux through a small circle tends to 0 and vertices carry no mass | correct |
| Lemma 5(a), (b), (e), (f) | power map; compactness; straight sides, so c_G > 0 | correct |
| Lemma 5(c) | same side of one ray: minus sign; two rays of a sector, or the two sides of a free end (k = 1): plus sign | correct |
| Lemma 5(d) | sides that face different sectors at v but the same component (always possible through Ω): (a) in both variables | correct |
| Lemma 5(g) | first claim termwise b^{κ−1}; second claim for s < r_0 by the sector term on [s,2s], for s ≥ r_0 trivial since u ≤ 1/s | correct |

### 1.3 The compensating kernel (Section 6)

| Step | What I checked | Result |
|---|---|---|
| S_z | supported on the edge e(z), S_z = d^{−2}F(\|X−v\|/d)·cut-off, F = x^{m_1} at 0, x^{−p} at ∞, m_1, p > 2+κ_max | well defined; C² across vertices since m_1 ≥ 3 |
| (6.2) | ∫F(t)t^{κ−1}dt < ∞ for κ < p | correct |
| (6.3) | homogeneity −3 on both sides; the six partial integrals: b^{m_1−1}, b^{κ−1}, b^{κ−1} (b ≤ 1), b^{−κ−1}, b^{−p−1} (b ≥ 1); needs m_1 > κ, p > κ | correct |
| w not on e(z) | A_0[χS](w) = ∫χS P(w,·) ≥ 0; the pairs (σ,σ') of sides are the same for X and for z, because X runs only through e(z); so the bound holds **for every pair separately**, also at branch points and for rays without a common sector | correct; **this is the step that failed for the older slack function** |
| w on e(z) | near part ≤ CS^/b (second derivative, and gradient times O(b^{−2})); far part: \|a−b\| ≥ b/4 makes the same-side kernel ~ K_κ; S^/b ≤ (C/d)K_κ(d,b): exponents m_1−1 ≥ κ−1 for b ≤ d, p ≥ κ for b ≥ d | correct; χ_z < 1 only for b ~ d |
| Lemma 7(i), (6.4)–(6.6) | as in the first audit (derived and tested there); the integral ∫(1−χ_z)dμ is over the edge only | correct |
| Lemma 7(ii) | R_z = q_z on the other edges, continuous at the vertices | correct |
| Lemma 7(iii) | off e(z): \|q_z\| ≤ (c_Gd)^{−2} ≤ a_z/(4d²); sup F enters c_1 | correct |
| Lemma 7(iv) | "Lemma 5(b) with r = c_*d" must be r = 2c_*d (derivatives are needed for \|t\| ≤ c_*d) | correct with this change (cosmetic) |

### 1.4 The process (Section 7)

| Step | What I checked | Result |
|---|---|---|
| Lemma 8(a) | as Lemma 17(a) of the first text; also for w on rays that are not adjacent to the ray of z, where P(z,w) is small but > 0: k_u(w) ≥ (ρ/4)P(z,w) and \|εdψ_z(w)\| ≤ εC_1P(z,w) ≤ P(z,w)/8, so J ≥ P/8 | correct at branch points and end points |
| Lemma 8(b) = (G) | −εd[(1−χ)(q+a d^{−2})+c_1χS_z]; slack only for X on e(z); for other X the sum is −g_{Γ'}(z,∞) ≤ 0 exactly | correct; note: at X = v the slack is 0 |
| (SM) | X = v' ∈ V: re-entrance at v ≠ v' has mean change −g(z,∞) ≤ 0; L = log\|·−v\| is a supermartingale while \|Z−v\| > δ_1 | correct |
| density of e_z | **"≤ Cδ_1P(z_1,w), z_1 a point with \|z_1−v\| = δ_1" is false for one fixed z_1 at a branch point**; see Issue 1 | to be fixed |
| Lemma 9(a) | adjacent rays, distances ~ s: J ≥ c/s²; at most k(v)+1 jumps; density of the last landing ~ 1/s | correct |
| Lemma 9(b), (c) | scaling; for (c) choose s' ≈ \|e_0−v\|; for \|e_0−v\| > 4r_0 a bounded number of further steps at the scale r_0 | correct |

### 1.5 The first nodes at their scale (Section 8)

| Step | What I checked | Result |
|---|---|---|
| Lemma 10, overshoot and undershoot | Lemma 5(g) for z' at distance ≥ 2s or ≤ s/2; for z' between s/2 and 2s compare with the scale 2\|z'−v\| or \|z'−v\|/2; conditional tail e^{−κ_min h}; re-entrances at v and at other vertices included, termwise | correct |
| Lemma 10, from above | L is a bounded supermartingale until τ∧T (o ≥ log 8δ_1); E[(L(Z_T)−o); T<τ] ≤ λ+E(o−L(Z_τ)) | correct |
| Lemma 10, crossings | the diffusion crosses a single level infinitely often; the number N must be the number of upcrossings from o to o+1. Then E N ≤ C: from {o+1 ≤ L ≤ o+C} the process gets with probability ≥ c onto the ray of e_0 a little above e_0, staying in {L > o}, and runs into e_0 before the next jump; so T comes before the next return to {L ≤ o} | **to be fixed (small), Issue 2** |
| (8.1), (8.2) | \|y−v\| ≤ 3\|y−X\| if \|y−X\| ≥ d_X/2; f_X(Z_T) ≤ max(L(Z_T),l_X)+log 2 | correct |
| Lemma 11, cases (1)–(5) | complete list: L_0 ≤ l_X gives (1), (2), L_0 > l_X gives (3)–(5); b_{i−1} = l_X in (1), a_{i−1} = l_X in (3); b_i non-decreasing, a_i non-increasing in i; (5) at most once per vertex; b_i = 0 or L_0 > log r_0 included | correct |
| number of L-nodes; terms near y | ≤ C(η) per ray and dyadic distance; telescoping of dist(y,E_i) | correct |

### 1.6 Creeping and splitting nodes (Section 9)

| Step | What I checked | Result |
|---|---|---|
| (9.1), (9.2) | word for word the estimates of the first text; order c_3 → C'(ℓ) → η_1 | correct |
| entrance density at a branch point | number of re-entrances × δ_1Σ_eP(z_e,w) ≤ C∫_shell G(z)P~(z,w)dz, because e_z charges {2δ_1 ≤ \|w−v\| ≤ 2.5δ_1} on **every** ray e with probability ≥ c, and Z stays there for a time ≥ cδ_1 with probability ≥ c, disjoint in time for different re-entrances | correct with the sum over the rays (Issue 1); with one fixed z_1 the argument would fail for w on a ray not adjacent to that of z |
| Lemma 12 | only A f_X ≤ 0 is used outside the excursions, no slack; new excursions start at g/2, by a jump, or at y | correct |
| Lemma 13 | jump into I only; absorption; T_i in place of T_{i+1}: from X the process leaves I by a jump with probability ≤ C(g_i/d_X)², and then ≤ 2 expected returns; Cg_iP~(z,X) ≤ C∫_IJ(z,w)dw for z ∉ I | correct |
| Lemma 14 | ≤ C such indices per dyadic distance; telescoping | correct |

### 1.7 Summation over the splitting nodes (Section 10; new, replaces the Lyapunov functions)

| Step | What I checked | Result |
|---|---|---|
| (10.1) | e^{−λmin(a,b)} ≤ e^{−λa}+e^{−λb}; geometric in k for each ray | correct |
| first term of (9.3) ≤ C2^{−n}π_i | P~(z,x_i) ≤ (C/t)∫_UP~(z,w)dw, because P~(z,·) is constant up to a factor on \|w−x_i\| ≤ cc_*t; a jump into U hits x_i ∈ E_i before the next jump with probability ≥ c, so the mean number of jumps into U before T_i is ≤ Cπ_i | correct |
| (10.2) | only Z_s ∈ e (the edge of x_i) is used: there d s_z(x_i) ≥ cd^{−1}F(\|x_i−v\|/d), F(x) ≥ c min(x^{m_1},x^{−p}); the cut-off is 1 since \|x_i−v\| ≤ r_0; for \|x_i−z\| small the term \|x_i−z\|^{−2} is larger | correct |
| Claim (1) | Lemma 9(a): Z gets onto e at a distance ~ s with a law of density ~ 1/s; outside I_i with probability ≥ ½, since \|I_i\| ≤ 2c_3d_X; from there I_i cannot be entered without a jump before T_i | correct; c_3 is chosen after the constants of Lemma 9 |
| Claim (2) | exponential tails of the log-increments and of the entrance depth: Lemma 5(g), for exits by a jump from inside the band after a change of the scale by a factor 2, re-entrances termwise | correct |
| Claim, attempts | **the attempt ends "at the exit from W_N", but the steps are defined by the band [s/M',M's]**, which can leave W_N; the two do not fit together. With the exit tested only at the times θ_l everything is right | to be fixed (definition), Issue 3 |
| Claim, conclusion | first jump into U before T_i and before a good event: depth + Σ\|increments\| ≥ N log 2 − C; exponential Markov inequality with E[1_{no end}e^{λ_0\|incr\|}] ≤ 1−c_9/4; mean number of attempts ≤ C; every good event gives ≥ c to γ_i(N+C_1'), on disjoint time intervals | correct |
| Lemma 15 from the claim | C_0(N+C_1') ≤ n/4, so 2^{−n}C ≤ c2^{−C_0(N+C_1')} for n ≥ n_0; for n ≤ n_0 or N < 0 the bound π_i ≤ 1 is enough | correct |
| Proposition 3 | ≤ C2^n splitting nodes of class n in R (ξ_i ≥ c2^{−n}t), each ≤ C2^{−n}(e^{−c'n}+e^{−λN_y}); n ≤ C log(1/δ); (10.1) | correct; **the number of nodes enters only through the packing in R** |

### 1.8 Own numerical tests (evidence only; `n162_B2_audit_code/`)

`t1_star.py`, infinite stars with explicit kernel: T (z on the bar, z on the stem), cross, a Y with an angle of 0.5, an uneven 5-star, a free end. (6.6) holds with relative error ≤ 6·10⁻³ (quadrature) where P is not tiny; A_0[χS]/P lies in [−0.04, 0.26]; on rays without a common sector with z, where P(z,w) = 0, also A_0[χq](w) and A_0[χS](w) vanish (≤ 10⁻⁷). So the cancellation is exact at branch points.
`t2_leja.py`: max_j D(j,n), n ≤ 480, on T, cross, 5-star and a comb with four branch points, Leja points and τ-Leja points (τ down to 0.02) chosen at random or as close as possible to the branch point: between −1.4 and 9.4, quotient by log n at most 2.3 and not growing. No contradiction.

## 2. The points that decide the validity: own derivation

**2.1 Branch points.** In my first audit I noted that the proof stops at branch points because the slack S_z was positive on all rays, while P(z,w) can be small or 0 for w on a ray without a common sector. The new S_z lives on e(z) only. Then for w ∉ e(z): A_0[χS](w) = ∫_{e(z)}χS_z(X)P(X,w)dX, and X has exactly the same sides as z. For each pair (σ,σ') of sides the function X ↦ P_{σσ'}(X,w) is ~ K_κ(|X−v|,b) or ~ m_σ(X)m_σ'(w), and in both cases ∫S_zP_{σσ'}(·,w) ≤ (C/d)P_{σσ'}(z,w), because S_z has enough decay at 0 (m_1 > κ) and at ∞ (p > κ). No comparison between different rays is needed. If P(z,w) = 0, the left side is 0, too.
The term χq_z does not vanish on the other rays, but there it is the restriction of a function that is harmonic in X near these rays, and (6.6) says that its A_0-image is L[P(w,·)] near z, again ≤ (C/d)P(z,w) with the same pairs of sides. So J ≥ P/8 > 0 at every branch point and at free ends.
**The price** is that (G) has no slack for X off e(z), in particular none at X = v. So |Z−v|^{q} is no longer a supermartingale, only log|Z−v|. This is why Lemma 10 is weaker than Lemma 19 of the first text (it has (L(z)−o)^+ on the right), and why Lemma 11 needs the case list. The list is complete.

**2.2 The gain for far nodes without Lyapunov functions.** For a splitting node with g_i = 2^{−n}t the positive term is 2^{−n}·P(jump near x_i before T_i). The negative term sees only the time that Z spends on the ray of x_i. The claim says: before Z comes into U it must spend time on this ray, except with probability e^{−λ_0N}, where N is the logarithmic distance of the start. I derived it again as follows. At each scale s passed on the way to t, the process gets with probability ≥ c_9 onto the ray e, outside I_i, and stays there for a time ~ s. So the probability to pass k scales without such an event is ≤ (1−c_9)^k, and the probability to jump over k scales at once is ≤ Ce^{−κ_min k log 2}. Both are exponential, and the exponential Markov inequality combines them. The loss 2^{−C_0N} in the weight of the negative term is compensated by the choice N ≤ n/(4C_0). This produces the factor e^{−c'n}, and the sum over the 2^n nodes of class n converges. If n is large against N_y(R), the second factor e^{−λN_y(R)} remains; it is not summable in n, but the sum over n ≤ C log(1/δ) times the sum (10.1) over the regions gives C log(1/δ). So the loss is one logarithm, as needed.

**2.3 Order of the constants:** Γ → r_0, c_G, κ_min, κ_max → p, m_1, F, η, χ_0 → c_* → c_1 → C_1 → ε → ρ_0 → c_2, constants of J → M, c of Lemma 9 → c_3 → C'(ℓ) → η_1 → η = η_1c_3, C'(η_1) → C of (9.3) → M', c_0, c_9 → λ_0, C_1' → n_0, c', λ. None depends on N, δ, j, y or the nodes.

## 3. Issues

**Fatal:** none. Issues 1 to 3 are local repairs; they change no statement of a lemma.

**Issue 1 (to be fixed). Density of a re-entrance (after (SM), and "Entrance density" in Section 9).** The bound "≤ Cδ_1P(z_1,w)" with one point z_1 is false at a branch point: in a cross let z be on the ray 1 and w on the opposite ray 3 with δ_1 ≪ |w−v| = b ≪ 1; then P(z_1,w) ~ δ_1b (only through Ω at the scale 1), but from v the process also sees the rays 2 and 4, and the density is ~ δ_1·δ_1b^{−3}. *Replace the sentence by:*
> For every z ∈ Γ with |z−v| ≤ δ_1 the density of e_z at w, |w−v| ≥ 3δ_1, is comparable to δ_1Σ_eP(z_e,w), where e runs through all rays at v and z_e ∈ e, |z_e−v| = δ_1. (Use (7.2) with Γ∩B(v,2δ_1) in place of J_r, Lemma 5(a) for s ↦ P(s,w) on each ray, and c ≤ g(z,s) ≤ C(1+log(2δ_1/|s−z|)) for |s−v| ≤ 3δ_1/2.) Lemma 5(g) holds for each z_e, hence for re-entrances. Moreover e_z gives a probability ≥ c to {w ∈ e: 2δ_1 ≤ |w−v| ≤ 5δ_1/2} for every ray e.

*In Section 9 replace "After a re-entrance … ∫_{|z−v|<3δ_1}G(z)dz" by:*
> After a re-entrance at v, for every ray e at v, Z stays with probability ≥ c for a time ≥ cδ_1 in {z ∈ e: δ_1 < |z−v| < 3δ_1}, where it does not meet E_{i+1}. So the expected number n_v of re-entrances at v satisfies n_vδ_1 ≤ C∫_{z∈e, |z−v|<3δ_1}G(z)dz for every ray e, and n_vδ_1Σ_eP(z_e,w) ≤ C∫_{|z−v|<3δ_1}G(z)P~(z,w)dz.

**Issue 2 (to be fixed). Lemma 10: the number of upward crossings of one level is infinite for a diffusion.** *Replace the text from "After tau the process crosses" to the end by:*
> If o ≥ log r_0−C the lemma is trivial, since L ≤ 0. Let τ_0 = τ (τ_0 = 0 if L(z) ≤ o), σ_k = inf{u ≥ τ_k: L(Z_u) ≥ o+1}, τ_{k+1} = inf{u ≥ σ_k: L(Z_u) ≤ o}, and let N be the number of the k ≥ 0 with σ_k < T. If τ_k ≤ T ≤ σ_k, then (L(Z_T)−o)^+ ≤ 1, or T = σ_k and the overshoot has a mean ≤ C. By the overshoot estimate E[(L(Z_{σ_k})−o)^+ | F_{τ_k}, σ_k < T] ≤ C, and by the first part, applied at σ_k, E[(L(Z_T)−o)^+; T < τ_{k+1} | F_{σ_k}] ≤ (L(Z_{σ_k})−o)+C. So E(L(Z_T)−o)^+ ≤ (L(z)−o)^+ + C + C E N. Given σ_k < T, we have L(Z_{σ_k}) ≤ o+C with probability ≥ ½. From there Z reaches with probability ≥ c, by at most k(v)+1 jumps and always staying in {L > o}, a point w on the ray of e_0 with o+1/8 ≤ L(w) ≤ o+1/4 (proof of Lemma 9(a)), and then runs through e_0 before its next jump (Lemma 9(b), since |w−e_0| ≤ |w−v|/4). Since L(e_0) = o, this gives T ≤ τ_{k+1}. So P(N > k+1 | N > k) ≤ 1−c/2, and E N ≤ C. QED

**Issue 3 (to be fixed). Lemma 15, definition of an attempt.** *Replace "Call the part of the path between … an attempt" and the next sentence by:*
> An attempt begins at a time θ_m with Z_{θ_m} ∈ W_N such that m = 0 or Z_{θ_{m−1}} ∉ W_N. It ends at the first θ_l, l > m, with Z_{θ_l} ∉ W_N, or earlier at T_i, at the first good event, or at the first jump into U. (So an exit from W_N inside of a step is ignored; during the steps of an attempt the path stays in W_{N+C_1'} except at the end of a step.) By (1), with probability ≥ c_9 the first step of an attempt contains T_i, a good event or a jump into U. So the mean number of attempts before the first of these events is ≤ 1/c_9.

*and "an attempt ends in U without a good event" by* "an attempt ends with a jump into U that is preceded neither by T_i nor by a good event". A direct jump from outside of W_N into U is the case of an attempt of length 0 with entrance depth ≥ N log 2−C. For N ≤ 2 the claim is trivial.

**Issue 4 (to be fixed). Remark 2 in Section 11, x_0 not on F.** "Integrable with respect to ω_y" is not enough; one needs a mean ≤ C log N, uniformly in x_0. The complete text is Issue 2 (Theorem 9′) of `n162_B3_audit_hostile.md`; it applies with Lemmas 10 to 15 in place of Lemmas 19 to 25 there, and with Lemmas 11 and 14 in place of 21 and 24 (the only sums that contain the distance from the starting point to the nodes). In addition: (10.1) holds for every starting point y' ∈ Γ, and in the cases (1), (3), (5) of Lemma 11 all levels that occur are ≥ log(8δ_1), also if y' is very near to a vertex. So **Theorem 1 holds with x_j ∈ F for j ≥ 1 and x_0 ∈ K arbitrary**, C = C(K,τ). For τ = 1 this covers every Leja sequence.

**Issue 5 (cosmetic).** (a) Lemma 7(iv): Lemma 5(b) with r = 2c_*d. (b) (SM): optional stopping at T∧σ, see Issue 3 of the first audit. (c) Section 4: if I is empty, N−j ≤ |V|. (d) Lemma 9(c): for |e_0−v| ∈ (4r_0,8r_0] use a bounded number of additional steps. (e) Lemma 1: the remark on isolated points is not needed. (f) Section 13: add "x_j ∈ F for j ≥ 1", and "for X on the open edge of z".

## 4. What is settled on the sheet N162

Theorem 1 with Issue 4 contains Theorem 9 of `constructor_B.md` for sets whose outer boundary lies in Γ, and the results of (a) on the sheet for polygonal outer boundaries with nodes on the boundary. **Settled:** polygons with re-entrant corners (L-shape), the letter T, crosses, stars, all polygonal graphs, connected or not, and all uniformly perfect subsets; every τ ∈ (0,1]; the bound ‖w_n‖_K ≤ c^nn^C for these K. Both "simplest open cases" of the sheet (L-shape and letter T) are closed. **Still open:** curved sides with re-entrant corners or branch points; cusps; τ < 1 with points inside a non-convex polygon; general quasicircles; general uniformly perfect K; explicit exponents. The status "partial" does not change.

## 5. What is missing for more general sets

**(a) Piecewise C² graphs without cusps.** No new idea seems to be needed. With q_z(X) = −(d/ds)²log|γ(s)−X| the identities (6.5), (6.6) stay exact, and q_z ≥ c|X−z|^{−2} near z. To be written: Lemma 5 for curvilinear sectors (conformal maps with C^{1,α} control, second derivatives at the scale d, so C^{2,α} sides are safer than C²), and L with the kernel log|γ(t)−γ(s)|.

**(b) Quasicircles.** Two things are missing. There is no second derivative along Γ; it can be replaced by a difference over two neighbours at the scale εd, and A_0 of this difference still vanishes exactly off the neighbours. But then the sign fails: near z, on all scales, the curve has points X at which the difference of log|·−X| is positive, and there nothing compensates it (for segments q_z > 0 on B(z,c_Gd) is used in Lemma 7(iii) and in (G)). One needs a substitute for "log|X−·| is concave along Γ near z".

**(c) All uniformly perfect K.** In addition there is no order on K: the proof uses that Z cannot pass a node without hitting it, that a splitting node lies between two later nodes, and that a region t contains at most C2^n nodes of class 2^{−n} (C4^n in the plane, which is not summable against 2^{−n}). For dusts, carpets and sets with interior all three fail; the best bound stays exp(C log⁴n).

## 6. Answers to the two questions; not checked

(1) The theorem is a further large class for the question of the source, with an exact cancellation (6.6) as substitute for the Key Lemma; it does not answer the question for all uniformly perfect K. (2) Novelty: the searches of the first audit (30 December 2026) cover this statement, too; no polynomial bound for graphs with branch points was found (subexponential growth: Totik; Taylor–Totik). Credit as there.
Not checked: the numerical claims of the ledger (row 3), the constants by compactness in Lemma 5, the paper of the project (standard step and separation were derived again in the first audit).

---

# PART 2: curved edges (addendum)

Target: `n162_B2_curved_audit_version.md`, md5 409a17240423a9b9ebc7d6951756bb65. Started: Wed 30 December 2026, 02:09 PT. No blind report was opened.

STATUS OF PART 2: FINAL, 02:31 PT, 30 December 2026.

| Item | Verdict |
|---|---|
| **Theorem 2** (C⁴ graphs, no cusps) | **VALID WITH FIXES**: no fatal error; the changes are correct, three places need a longer text (Issues C1 to C3), and Issues 1 to 4 of Part 1 apply |
| Definition of a C⁴ graph | to be clarified (C1) |
| Section 3 (Lemma 1, metric facts) | change complete and correct |
| Lemma 4 | not mentioned in the addendum; (b) needs one paragraph (C2) |
| Lemma 5(b), (d), (e), (f), (g) | changes correct; (b), (f) complete, (d), (e), (g) follow from C2 |
| Lemma 5(a), (c) (kernel near curved corners) | correct, but only sketched; complete proof in C2 |
| Section 6: q_z, (A.1), Lemma 6 | correct |
| Section 6: χ_z, (6.4) | small gap (evenness), removed by C3 |
| (6.5), (6.6), Lemma 7 | correct |
| Lemma 8, (SM) | correct |
| Lemmas 9 to 15, summation | correct; one line on arclength is missing in Section 9 (C4) |
| Regularity | "C^{1,1} not covered" is too careful: with the argument in 2-4 (own derivation) edges of class C^{1,1} are enough |

## 2-1. Every change, what I checked, result

| Change | What I checked | Result |
|---|---|---|
| Definition of a C⁴ graph | "meet only at end points" must mean: the common points are end points of **both** edges (else an end point can lie inside of another edge, even tangentially) | clarify (Issue C1) |
| Section 3, Lemma 1 | finite plane graph with Jordan arcs as edges: finitely many faces; at a vertex the k arcs have k different tangents, so the complement is locally k curved sectors, and x ∈ F at a vertex is on an edge of a face in Ω_K; cuts of small sub-arcs | complete, correct |
| Section 3, metric facts | \|γ(s)−γ(t)\| ~ \|s−t\| (injective, \|γ'\| = 1, closed interval); \|γ(t)−v\| = t(1+O(t²)); ≤ Ct/δ separated nodes; choice of y | correct |
| Lemma 4 (not mentioned) | (a), (c) need no change; (b): gradient bound at a vertex of a curved sector | correct, one line is missing (Issue C2) |
| (5.1) on curved edges (not mentioned) | the kernel has no term c/(s−t): h'(s)h'(t)/(h(s)−h(t))² = (s−t)^{−2}+⅙{h,s}+…; so the principal value in arclength is the normal derivative | correct |
| Lemma 5(b) | scaling by 1/r, r ≤ 2c_Gd: the arc is C⁴-close to a segment; Schauder: C^{3,α} boundary gives ∂_nu ∈ C^{2,α}; k = 1, 2 | complete, correct |
| Lemma 5(a) | power map: the side t ↦ te^{iθ}(1+O(t)) becomes u ↦ ue^{iκθ}(1+O(u^{1/κ})), a C^{1,β} arc with β = min(1,1/κ), straight angle at 0; Kellogg–Warschawski | correct, but only sketched; the exponent and the free end are missing: complete text in Issue C2 |
| Lemma 5(c) | "comparable to the kernel of the straight sector": for two points of the same side one needs \|Φ(z)−Φ(w)\| ~ \|a^κ−b^κ\| also for a near b; this does not follow from \|Φ\| ~ \|·\|^κ alone, but from \|Φ'\| ~ \|·\|^{κ−1} by integration along the side | correct, reason missing: Issue C2 |
| Lemma 5(d), (e), (g) | follow from (a) and compactness as before | correct |
| Lemma 5(f) | Schwarzian derivative ≤ Cd^{−2} (h ∈ C³ at the scale d); chord against arc: 1/(s−t)² = \|z−w\|^{−2}+O(1) | complete, correct |
| q_z on a curve | −(d/ds)²log\|γ(s)−X\| = Re[γ'²/(z−X)²−γ''/(z−X)]; harmonic in X off z, also at ∞ | correct |
| (A.1) | E = log\|(γ(s)−γ(t))/(s−t)\| is C³ on the closed square, because the divided difference ∫₀¹γ'(t+θ(s−t))dθ is C³ and ≠ 0; so q_z = t^{−2}+O(1) on the **whole** edge; \|q_z\| ≤ Cd^{−2} for \|X−z\| ≥ c_Gd | correct |
| χ_z "unchanged" | with χ_z(X) = χ_0(\|X−z\|/d) the function 1−χ_z is **not even** in the arclength t, so L[t] = 0 and L[1] = m_0/d in (6.4) are not exact | small gap, harmless; removed by a better definition: Issue C3 |
| Lemma 6 "unchanged" | S_z is C² along e(z) with the same bounds; near part by Lemma 5(f) in arclength; far part and (6.2), (6.3) by Lemma 5(c), (d) | correct |
| (6.5), (6.6) with E | potential of m = (1−χ_z)·density: ∫[log\|s−t\|+E]m dt, two derivatives in s; the E-term is ≤ Cc_*d sup\|φ\| | correct; for φ = μ' relative size ≤ Cc_*²d², for φ = P(w,·) ≤ CdP(w,z) ≤ (C/d)P(w,z) |
| Lemma 7(i), (ii), (iv) | order c_* → c_1 as before; near part of (iv): two derivatives of X ↦ q_z(X) along Γ for \|X−z\| ≥ c_*d/3 are ≤ Cd^{−4} | correct |
| Lemma 7(iii) | q_z ≥ −Cd^{−2} where χ_z > 0, C independent of c_*; a_z ≥ 1/(2c_*²) | correct |
| Lemma 8(a) | ∫_{J_r}log(r/\|s−z\|)ds ≥ 2r, because chord ≤ arc; slit tips of curved slits | correct |
| Lemma 8(b) = (G) | where χ_z < 1: q_z ≥ t^{−2}−C ≥ ½\|X−z\|^{−2} for c_* small; where χ_z = 1: q_z cancels exactly, whatever its sign | correct |
| (SM), re-entrances, Lemmas 9–11 | only Lemma 5, (G), scaling; L = log\|·−v\|, S_z(v) = 0 | correct (with Issues 1, 2 of Part 1) |
| Section 9 | log\|X−w\| = log\|w\|+O(w²), \|w\| ≤ c_3d_X: error Cc_3² in (9.1), (9.2); the diffusion in arclength has no drift, so exit probabilities stay linear in arclength; ξ_i and g must be measured in arclength | correct, one line is missing (Issue C4) |
| Lemmas 13–15, summation | no geometry beyond Lemma 5 and packing | correct (with Issue 3 of Part 1) |
| "C⁴ is used" | for the text as it stands C^{3,α} is enough (E ∈ C², Lemma 5(b) with k = 2, Lemma 5(f)); with a short other argument even C^{1,1} | see 2-4 |

## 2-2. Repairs (complete texts)

**Fatal:** none.

**Issue C1 (definition).** *Replace "such that two different edges meet only at end points" by:* "such that every common point of two different edges is an end point of both". (An end point inside of another edge is made a vertex by dividing that edge; then the condition on the tangents applies.)

**Issue C2 (to be fixed: Lemma 5(a), (c), Lemma 4(b) in a curved sector).** *Insert:*
> *Conformal map of a curved sector.* Let v = 0, let S be a component of B(0,8r_0)∖Γ with the angle α, κ = π/α. Each side of S is an arc γ(t) = te^{iθ}(1+O(t)), γ'(t) = e^{iθ}(1+O(t)), γ'' = O(1); for α < 2π the two sides have the directions θ_1 and θ_1+α, for a free end (α = 2π) they are the two sides of one arc. For small r_0 the arguments of the points of S fill an interval of length < 2α, so a branch of p(w) = w^κ is defined and injective on S. With u = t^κ the image of a side is Γ_θ(u) = p(γ(t)), and Γ_θ'(u) = p'(γ(t))γ'(t)/(κt^{κ−1}) = e^{iκθ}(1+O(u^{1/κ})), Γ_θ''(u) = O(u^{1/κ−1}). So Γ_θ' is Hölder continuous with the exponent β = min(1,1/κ). Since κα = π, the two images have opposite directions at 0 and form there one arc of class C^{1,β}. Let φ be the conformal map of p(S) onto the half-disc {|ζ| < 1, Im ζ > 0} with φ(0) = 0 that takes the image of |w| = 8r_0 to the half-circle, and Φ = φ∘p. By the theorem of Kellogg and Warschawski |φ'| ~ 1 on p(S∩B(0,4r_0)), up to the boundary. Hence
>   |Φ'(w)| ~ |w|^{κ−1}, |Φ(w)| ~ |w|^κ for w ∈ S̄, |w| ≤ 4r_0.  (C)
> *(c)* Φ is real and monotone on each side. For two points of the same side at the distances a < b from v, |Φ(z)−Φ(w)| = ∫|Φ'|ds ~ ∫_a^bt^{κ−1}dt ~ b^κ−a^κ, also if b is near a; for points of different sides Φ has different signs and |Φ(z)−Φ(w)| = |Φ(z)|+|Φ(w)| ~ a^κ+b^κ. The kernel of the half-disc is (1−x²)(1−y²)/(π(x−y)²(1−xy)²) ~ (x−y)^{−2} for |x|,|y| ≤ c < 1. So P_S(z,w) = |Φ'(z)||Φ'(w)|k(Φ(z),Φ(w)) has the size claimed in (c); the passage from S to D is the same as for straight sides.
> *(a)* If u > 0 is harmonic in S∩B(0,r) and 0 on the sides, then u∘Φ^{−1} is positive and harmonic in {|ζ| < cr^κ, Im ζ > 0} and 0 on the diameter, so its normal derivatives at the points with |ζ| ≤ cr^κ/2 are comparable to one number. With (C) this is (a) for |X| ≤ c'r, and a bounded number of applications of (b) at the scale r gives it for |X| ≤ r/2. The constants do not depend on r.
> *Lemma 4(b) at a vertex.* Let R(v) = 0. Then |R(X)| ≤ C|X−v|, and since the harmonic measure of {X ∈ Γ: |X−v| ≥ τ} at a point w ∈ S with |w−v| = ϱ ≤ τ is ≤ C(ϱ/τ)^κ by (C), |HR(w)| ≤ C(ϱ^κ+ϱ log(1/ϱ)). After scaling by 1/ϱ Schauder's estimate in {ϱ/2 < |w−v| < 2ϱ} gives |∇HR| ≤ C(ϱ^{κ−1}+log(1/ϱ)).

**Issue C3 (to be fixed: definition of χ_z).** With χ_z(X) = χ_0(|X−z|/d) the function 1−χ_z is even in t only up to O(t³), and (6.4) uses the evenness. *Replace the definition by:*
> For z = γ(s_z) let χ_z(γ(s)) = χ_0(|s−s_z|/d) on the edge e(z), and χ_z = 1 on Γ∖e(z).

Then L is literally the functional of constructor_B2.md. Since |X−z| ≤ |s−s_z| ≤ |X−z|+C|X−z|³, "χ_z < 1 implies |X−z| ≤ c_*d" stays true, and "χ_z = 0 for |X−z| ≤ c_*d/2" becomes "for |X−z| ≤ c_*d/3", which is enough in Lemma 7(iii).

**Issue C4 (cosmetic).** (a) Say that (5.1) holds on curved edges because the kernel has no term c/(s−t) (Lemma 5(f)). (b) Section 9: *add* "Let p be the later node on the edge of X with the smallest arclength distance ξ from X; put X = 0, p = −ξ and measure g in arclength, too; so g ≥ ξ. For points of the edge at a distance ≤ c_3d_X, arclength and distance differ by a factor 1+O(c_3²), and Lemmas 11, 14 and Section 10 use ξ_i only up to constant factors." (c) "C⁴" can be replaced by C^{3,α}, see also 2-4. (d) Issues 1 to 4 of Part 1 apply here, too; with Issue 4 the starting point x_0 ∈ K is arbitrary.

## 2-3. Own numerical tests (evidence only)

`t3_curved.py`: images of stars under u ↦ u/(1+βu), |β| = 0.9, that is circular arcs that meet at 0 with the angles of the star; the kernels are exact by conformal invariance. T (bar, stem), cross, corner with the angles 5.2 / 1.08 and 0.6 / 5.68; d(z) = 0.05 and 0.3 to 0.36, curvature times d up to 0.63. The curved form of (6.6), with the term E, holds with relative error ≤ 10⁻³; c_*d|A_0[χq]| ≤ 2.72P; dA_0[χS]/P lies in [−0.02, 0.29].
`t4_leja_curved.py`: max_jD(j,n), n = 60, 120, 240, 480, on a curved 4-star, on the boundary of a moon-shaped domain and on the outer boundary of two overlapping discs (two re-entrant curved corners); τ down to 0.02, also with nodes as close as possible to a corner. All values lie between −2.1 and 8.4, the quotient by log n is ≤ 2.1. There is no systematic growth; in one row (moon, τ = 0.02) the quotient goes from −0.02 up to 0.86, below the values of the other sets.
`t5_c11.py`, `t6_rough.py`: see 2-4 and 2-5.

## 2-4. Own remark: edges of class C^{1,1} are enough (own derivation; please let somebody else check it)

**Remark.** Theorem 2 holds for graphs whose edges are only C^{1,1} (γ' Lipschitz), so for all piecewise C^{1,1} curves and graphs without cusps.

More than C^{1,1} is used only in (A.1), in (6.4) to (6.6) (two derivatives of ∂_nu) and in Lemma 5(f). *Replacements:*

> **(A.1).** Let γ''(s_z) = iκ_zγ'(s_z) exist; this is so for almost every z. The tangent angle is Lipschitz, so γ(s_z+t)−z = γ'(s_z)t(1+ia(t)−b(t)) with real a = O(t), b = O(t²). For X = γ(s_z+t) this gives Re[γ'²/(z−X)²] = t^{−2}Re(1+ia−b)^{−2} = t^{−2}+O(1) and Re[γ''/(z−X)] = O(|a/t|)+O(|t|) = O(1). So (A.1) holds for almost every z. This is enough: a diffusion spends no time in a null set, f_X∘γ has a bounded second derivative away from X, so Itô's formula holds, and J(z,·) is needed for almost every z only.
>
> **(6.4) to (6.6).** Let W ≥ 0 vanish on Γ and be harmonic off Γ near z: W = g for μ; for P(w,·) let W be the sum over the sides of w of ∂_{n_w}G_D(w,·) in the component D at this side, and 0 in all other components. Let φ be the density (μ' or P(w,·)), so ΔW = 2πφ ds near z. Put B = B(z,c_*d/3), N(ζ) = ∫(1−χ_z(X))log(|X−ζ|/(c_*d))φ(X)dX, v = W−N. Then v is harmonic in B, since χ_z = 0 on Γ∩B. On Γ∩B we have W = 0, so N = −v there and
>   (d/ds)²N(γ(s))|_{s=s_z} = −D²v(z)[γ',γ']−⟨∇v(z),γ''(s_z)⟩.  (6.4*)
> By Lemma 5(b) without derivatives W ≤ Cc_*dφ(z) and |N| ≤ Cc_*dφ(z) in B; so (6.4*) is ≤ Cφ(z)/(c_*d) in absolute value. The derivation of (6.5), (6.6) uses only that ∫log|X−ζ|dμ(X) and ∫log|X−ζ|dω_{w'}(X)−log|w'−ζ| are constant for ζ ∈ Γ. So it gives ∫χ_zq_zdμ = (6.4*) for φ = μ', and A_0[χ_zq_z](w) = (6.4*) for φ = P(w,·). Hence |A_0[χ_zq_z](w)| ≤ (C/(c_*d))P(w,z) for |w−z| ≥ 2c_*d.
>
> **Lemma 7(i).** Let a_± ≥ 0 be the normal derivatives of g at z on the two sides, a_++a_− = 2πμ'(z), and let y be the distance from the tangent line, with sign. By the C^{1,1/2} estimate for g at the scale d, |W−a_+y^+−a_−y^−| ≤ Cc_*^{1/2}·c_*dμ'(z) in B, and N differs by at most the same amount from the potential of the straight edge with the constant density μ'(z). For this straight model (6.4*) is μ'(z)L[1] = μ'(z)m_0/d. So the estimates for derivatives of harmonic functions give ∫χ_zq_zdμ = (μ'(z)/d)(m_0+O(c_*^{−1/2})), and m_0 ≥ 2/c_*. The rest of the proof of Lemma 7 is unchanged.
>
> **Lemma 5(f)** is used beyond P(z,w) ~ |z−w|^{−2} (this follows from (c)) only in the near part of Lemma 6. There apply the C^{1,1/2} estimate at the scale b to the harmonic extension of the function χ_zS_z−χ_zS_z(w), cut off at the scale b: its normal derivative at w is ≤ CS^/b. In Lemma 8(a) one has P(s,w) = P(z,w)(1+O(ρ_0^{1/2})). In Lemma 4(b) it is enough that R is C^{1,1} on every closed edge.

C2 uses only γ'' = O(1); Section 3 and Section 9 use only |γ(s)−γ(t)| = |s−t|(1+O(|s−t|²)). Below C^{1,1} the argument stops: with unbounded γ'' the term ⟨∇v,γ''⟩ and the error in (A.1) are unbounded.
*Test* `t5_c11.py`: edge with a jump of the curvature (0 against 0.94), exact conformal map; up to the distance 10^{−6} from the jump φ''/φ grows to 3·10⁵, but (6.4*)·d/φ(z) stays in [5.09, 5.69] for φ = ∂_nu with m_0 = 5.42, and in [2.5, 4.2] for a Poisson kernel with the pole at a distance between d and 1.5d; |q_z−t^{−2}| ≤ 0.37.

## 2-5. Can the same proof give the full question of the sheet?

1. **No.** The proof reaches finite graphs with C^{1,1} edges without cusps, but not every Lipschitz graph, not every quasicircle and not every uniformly perfect K.
2. **The step that fails first for Lipschitz graphs and quasicircles is the sign in (A.1)**, used in Lemma 7(iii) and in (G): s ↦ log|γ(s)−X| must be concave at z, up to O(d^{−2}), for every later node X with |X−z| ≤ c_*d. If the curve oscillates on all scales with the relative size λ, a second difference with the step h contains a term of size up to λh/|X−z| and of either sign against the good term h²/|X−z|². The exact identity (6.6) survives for every local operator, but it compensates only outside of the cut-off.
3. **The second step that fails are the pointwise kernel bounds** (Lemma 5(b), (d)): on Lipschitz graphs P(w,·) is only an A_∞ weight, on quasicircles only a doubling measure. This looks repairable (arcs instead of points).
4. **For a general uniformly perfect K it fails at once in Sections 3 and 7**: there is no curve, so the process does not hit the nodes; a node does not lie between two later nodes (Lemmas 12, 13); a region has up to C4ⁿ nodes of class 2^{−n} instead of C2ⁿ, against the gain 2^{−n} in Lemma 15.
5. **Approximation by polygons does not help directly:** n^c corners are needed, and the sum in Section 10 is over all corners, so the bound is only (number of corners)·C log n, worse than the known exp(C log⁴n) for Λ_n.

**A way that may work for flat rough curves (idea, not checked).** Replace εdf'' by two-point jumps on all scales h with the weight h^{−1−α}dh, 1 < α < 2, and compensate every scale separately, with the cut-off at C_0h; (6.6) holds for each scale. Then the sign is needed only for h ≥ |X−z|/C_0, and the bad term costs at most Cλ. *Test* `t6_rough.py` (curve with oscillations of relative size λ on 17 scales, 3000 pairs): the second derivative has the wrong sign for 13 % of the pairs already at λ = 0.01; the sum over the scales has the right sign for all 600 tested pairs and three values of α if λ ≤ 0.1, and the wrong sign for some pairs if λ ≥ 0.3. So (G) seems possible for Lipschitz graphs with a small constant and for nearly flat quasicircles. Section 9 must be written again for a process that can jump over nodes. For large λ a new idea is needed.

## 2-6. What is settled; not checked

**Settled** by Theorem 2 with C1 to C3 and Issues 1 to 4 of Part 1: Λ_n ≤ Cn^C for every K with Hölder continuous g_K (for instance uniformly perfect) whose outer boundary lies in a finite graph with C⁴ edges without cusps; every τ ∈ (0,1]; x_j ∈ F for j ≥ 1, x_0 ∈ K arbitrary. If 2-4 is confirmed: also C^{1,1} edges. **Still open:** cusps; edges with unbounded curvature; Lipschitz graphs; quasicircles; general uniformly perfect K; τ < 1 with points inside; explicit exponents. The status "partial" does not change. Novelty and credit: as in Part 1; no new search was made for curved graphs.
**Not checked:** the constants by compactness in Lemma 5(d), (e); the idea at the end of 2-5.
