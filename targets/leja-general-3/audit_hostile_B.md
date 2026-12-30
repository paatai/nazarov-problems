Curated by Paata Ivanisvili

# N162, constructor_B (leja-general-3), Sections 3 and 4: hostile audit

Target: `n162_B3_audit_version.md` = `targets/leja-general-3/constructor_B.md`, md5 8be16ca37ccda69edfbaddc5ba146178; Theorem 9 and Lemmas 10 to 25 (Sections 3, 4). Started: Wed 30 December 2026, 00:58 PT. No blind report was opened.

STATUS: FINAL, 01:13 PT, 30 December 2026.

## Verdict table

| Item | Verdict |
|---|---|
| **Theorem 9** (x_j ∈ Γ for all j ≥ 0) | **VALID** |
| Theorem 9 with an arbitrary starting point x_0 ∈ K (the remark in 4.1) | VALID WITH FIXES: complete proof in Issue 2 (Theorem 9′) |
| Lemmas 10, 11, Proposition 12 (reduction) | VALID |
| Lemmas 13, 14 (kernel) | VALID |
| Lemmas 15, 16 (compensating kernel) | VALID (cosmetic: Issue 4) |
| Lemmas 17, 18 (generator, process) | VALID (cosmetic: Issue 3) |
| Lemma 19 | VALID WITH FIXES: one missing estimate, re-entrances in the overshoot (Issue 1) |
| Lemmas 20 to 25, summation | VALID |

No fatal error. I tried to break the proof at the re-entrant corner (2.1, 2.2), at the count of the nodes (2.3), at the region sum with several components (2.4), and by two numerical tests (1.8).

## 1. Step table

### 1.1 Reduction (Section 3, 4.1, 4.2)

| Step | What I checked | Result |
|---|---|---|
| τ-Leja ⟺ h_m(x_m) ≤ ℓ | g_K = 0 on K, because g_K is Hölder continuous (no irregular points) | correct |
| D ≤ C log N ⟹ Theorem 9 | log\|w_N'(x_j)\| = M_N − D(j,N) + (log\|w_j(x_j)\| − M_j), the last bracket in [−ℓ,0]; near x_j the maximum principle on \|z−x_j\| = N^{−A} with \|w_N\| ≤ e^{M_N+Ng_K} | correct, constants do not depend on N |
| separation of the nodes | Schwarz lemma for w_k near its zero x_i, k g_K ≤ 1 at distance (ck)^{−1/α} | correct |
| Lemma 10 | T_i < T_{i+1} only on {Z_{T_i} = x_i}; ∫h_i d(π_{i+1}−π_i) ≥ −p_ih_i(x_i) ≥ −ℓp_i, since h_i ≥ 0 on K; H_i is finite because the nodes are distinct; telescoping; also for i ∉ I (then T_i = T_{i+1}, p_i = 0) | correct |
| exceptional nodes, y | at most one node within δ/2 of each vertex; \|y−x_i\| ≥ ¾δ; needs δ ≤ c(Γ), which is harmless | correct |
| Lemma 11 | D(j,N)−D(j,N') has ≤ \|V\|+1 terms; log(\|y−x_i\|/\|x_j−x_i\|) ≤ \|y−x_j\|/\|x_j−x_i\|, sum over dyadic distances with ≤ Ct/δ nodes; case I = ∅ | correct |

### 1.2 The kernel (4.3)

| Step | What I checked | Result |
|---|---|---|
| (4.1) | normal derivative of the Poisson integral; both sides; P symmetric; half-plane 1/(π\|z−w\|²) | correct |
| Lemma 13(a) | in Ω the extension of log\|·−X\| is log\|·−X\| − g; the smooth parts of the two sides cancel; both sides facing Ω (arc) included | correct |
| Lemma 13(b) | Δ(HR) = A_0R ds; vertices carry no mass since the gradient is O(\|w−v\|^{κ−1}+log), κ ≥ ½; ∫ψ = 0; the constant is ∫R dμ | correct |
| Lemma 13(c) | h−Hf vanishes on Γ', Laplacian −A_0f ds on J | correct |
| Lemma 14(a), (b) | power map, boundary Harnack in a half-disc, scale invariant | correct |
| Lemma 14(c) | lower bound by G_{S'} ≤ G_D; upper bound by the strong Markov property on the arc of radius 8r_0 and (a) in both variables; mixed pairs for an arc: a^{κ_1−1}b^{κ_2−1} ≤ C a^{κ_1−1}b^{−κ_1−1} for a ≤ b ≤ 1, and with S = 2 for b ≤ a | correct |
| Lemma 14(d), (e), (f) | compactness and Harnack; reflection; c_G exists because there are no cusps | correct |

### 1.3 The compensating kernel ψ_z (4.4)

| Step | What I checked | Result |
|---|---|---|
| L[1], L[t], L[t²e], (4.2) | two integrations by parts; m_0 ∈ [2/c_*, 4/c_*] since ∫χ_0' = 1 on [c_*/2, c_*]; \|e\| ≤ ½sup\|φ''\| | correct |
| (4.3), (4.4) | second derivative along the edge of ∫log\|X−ζ\|dμ = log cap and of ∫log\|X−ζ\|dω_{w'} = log\|w'−ζ\| (−g(w')); the smooth function q_z cancels in A_0; P(w,·) is the normal derivative of the Poisson density | correct; also if both sides of z face the same component (arc) |
| Lemma 15(i) | ∫χ_zq_z dμ = (μ'(z)/d)(m_0+O(c_*)); ∫(1−χ_z)dμ = dμ'(z)m_1(1+O(c_*²)); m_0/m_1 ∈ [c_*^{−2}, 4c_*^{−2}]; error O(c_1/c_*) | correct, order c_* → c_1 |
| Lemma 15(iii) | R_z + a_zd^{−2} = χ_z(q_z+a_zd^{−2}−c_1S_z) ≥ χ_za_z/(2d²): off the edge q_z ≥ −(c_Gd)^{−2} ≥ −a_z/(4d²), since c_* < c_G/8; R_z is constant near w | correct; this is the point where the angle of the corner enters only through c_G |
| Lemma 15(iv) | far: (4.4), (4.2), Lemma 14(b) with r = 2c_*d; A_0[1−χ_z](w) ≤ CdP; near: C²-norm at scale d | correct |
| Lemma 16, integral | x^{κ−1}(d+x)^{−p}, 0 < κ < p; rest d^{p−2} ≤ Cd^{κ_max−2} | correct; needs p > κ_max |
| Lemma 16, (4.5) first part, (1) | Taylor polynomial of order one at the vertex v' near w; the affine part cancels over the two sides; (d'/r')log(2r'/d') ≤ C ≤ CΣm~_σ because one of the two sectors at a corner has κ ≤ 1 | correct (**decisive for re-entrant corners: here α_1+α_2 = 2π is used**); the escape through the arc, k(w)·O(r'^{−1}(d'/r')^{κ−1}), is not mentioned but smaller |
| (4.5) first part, (2) | P(X,w) ≤ CΣ_S(x/d)^{κ_S−1}P^S(z,w) for x ≤ T/8, d ≤ T/C_6: Lemma 14(a) for the normal derivative of the Green function with pole w in the sector at v | correct; for T/8 > r_0 use S ≤ Cs_T for x ≥ r_0 |
| (4.5) second part | T ≤ C_6d: P ≥ cd^{−2}Σ(d'/d)^{κ_S−1}; T ≥ C_6d in the disc: (d/T)^{κ_S}/(dT) ≥ (d/T)^p/(dT); else P ≥ cd^{κ_max−1}Σm_σ(w), since on one component of Γ every side of w faces a component that a side of z faces | correct |
| other components of Γ | S constant there; only Ω is common; z has a side facing Ω by the hypothesis on Γ | correct (**here the hypothesis "outer boundary" is used**) |

### 1.4 The generator (4.5)

| Step | What I checked | Result |
|---|---|---|
| Lemma 17(a) | (4.7) from Lemma 13(c); ∫log(r/\|s−z\|)ds = 2r; k_u ≥ (r/π)P(1−O(ρ_0/c_*)) ≥ (ρ/4)P; near z the density C/r + C(r(\|w−z\|−r))^{−1/2} is integrable in u; J ≥ P/8 for ε ≤ 1/(8C_1) | correct |
| Lemma 17(b) = (G) | −q_z + R_z = −(1−χ_z)(q_z+a_zd^{−2}) − c_1χ_zS_z; the harmonic measure term is −g_{Γ'}(z,∞) ≤ 0, or ≤ C(1+log^+(ρ/\|X−z\|)) if X lies in the gap, beaten by εd\|X−z\|^{−2} = (ε/(ρ_0ρ))(ρ/\|X−z\|)² for ρ_0 ≤ cε | correct, also for X = v ∈ V and X on another component |
| Lemma 17(c) | harmonic function \|w−v\|^q cos(q(θ−α/2))/cos(qα/2), q < κ_min; positive normal derivative q tan(qα/2)\|w−v\|^{q−1} on both sides; the constant of the middle term does not depend on ε, ρ_0 | correct for all angles, end points included |
| Lemma 17(d) | exact computation x^q{qA f_v + q²[…]}; (G) at X = v gives −c_2/x; tails min(t/x,x/t)^{κ_min} | correct |
| Order of the constants | Γ → r_0, c_G, p → c_* → c_1 → (C_1) → ε → ρ_0 → c_2 → q_1; none depends on N, δ | consistent |

### 1.5 The process and the L-nodes (4.6, 4.7)

| Step | What I checked | Result |
|---|---|---|
| Process | total jump rate ≤ C/δ_1, diffusion coefficient ≥ εδ_1 on Γ_0; e_z charges only points at distance ≥ 2δ_1 from v; components of Γ communicate through Ω; one-dimensional diffusion hits points | well defined, strong Markov, hits every point of Γ_0 |
| (SM) | (G) and ∫f_X de_z − f_X(z) = −g(z,∞) ≤ 0 for dist(X,V) ≥ 2δ_1; f_X is bounded before the entrance into B_X, and at the entrance integrable since the jump density is bounded, so optional stopping at T∧σ (unbounded time) is allowed | correct (the integrability should be said, cosmetic) |
| Lemma 18(a), (b) | time scale d, jump rate ≤ C/d; between z and R the function d is ≥ min(c(Γ), d(z)/C', 2δ_1); J(z',w) ≥ cP~(z,w) for \|z'−z\| ≤ c d(z); e_z has the density ~ δ_1P(z_1,w) by Harnack in B(v,2δ_1) | correct |
| Lemma 19, claim P_z(T<σ_1) ≥ c_8 | R_0 lies in {d ≥ 4δ_1}; from outside: supermartingale \|Z−v\|^{q_1}, M ≥ 2^{1/q_1}; rates into B(v,2a_0) and into R_0 have the same order because **each ray at v borders all sectors at v**; from inside: Lemma 17(c) and the same comparison; also for re-entrances | correct for re-entrant corners and end points |
| Lemma 19, overshoot | occupation time of the annulus 2^{−m}MD: C2^{mq_0} by Dynkin's formula for the truncated \|·−v\|^{q_0} (truncation error L^{−(κ_min−q_0)}); times 2^{−mκ_min}; q_1 < q_0 < κ_min | correct; the re-entrances are not mentioned: see Issue 1 |
| Lemma 19, recursion | w_K ≤ (1−c_8)w_K + CM^{−Kq_1}; w_K ≤ 1 is finite; D ≥ 8δ_1, so no re-entrance at v before the return to B(v,D) | correct |
| Lemma 20 | cost_i ≤ E[f_X(Z_T)−f_X(Z_σ); σ<T]; Lemma 19 with D = 2D_i ≥ 8δ_1, trivial if D > 1; density ≤ C/d_X on B_X needs c_3 ≪ c_* | correct |
| Lemma 21 | for i < k: \|x_i−x_k\| ≥ ξ_i > ηd_X, so ≤ C(η) L-nodes per ray and dyadic distance; two telescoping sums, each ≤ log(C/δ_1) | correct |

### 1.6 Creeping and splitting nodes (4.8)

| Step | What I checked | Result |
|---|---|---|
| p on the edge of X, g ≥ ξ | η < c_G/2; if there is no later node in (0,c_3d_X), g = c_3d_X ≥ ξ since η = η_1c_3 | correct |
| (4.8) | the diffusion εd f'' has no drift, so the exit probabilities are linear; P_w(jump) ≤ C(w+ξ)(g−w)/d_X²; a jump from I lands at the scale d_X | correct |
| ζ ≤ C+log^+(ξ/\|w\|); (4.9) | for w > 0 the bound is convex in w, so the end points of [C'ξ, g/2] decide: −log C'+1 and −¼log(g/ξ)+2; order ℓ → C' → η_1; c_3 small first | correct |
| Entrance density a(w) | expected number of re-entrances ≤ (C/δ_1)·(occupation of δ_1<\|z−v\|<3δ_1), since E_{i+1} ⊂ {d ≥ 8δ_1}; density of e_z ≤ Cδ_1P(z_1,w); w ↦ P~(z,w) is constant up to a factor on I for all z, also z near I, because P~ = d^{−2} there and c_3 ≪ c_* | correct; C_10 does not depend on η_1 |
| Lemma 22 | f_X(Z) is a supermartingale outside the excursions, also on (g/2,g); new excursions start only at g/2, by a jump, or at y; the gain −(g/2−C'ξ) beats C_10·O(ξ); {Z_{T_i} = x_i} needs an excursion | correct |
| Lemma 23 | entrance into I only by a jump, since both end points are later nodes; part over I: g_i·d_X^{−2}·(g_i²/d_X)·(number of visits), absorbed; from T_i to T_{i+1}: ≤ Cp_i(g_i/d_X)² | correct (the absorbed quantity is finite because E T_{i+1} < ∞) |
| Lemma 24 | ≤ C such nodes per dyadic distance from y; telescoping of dist(y,E_i) | correct |

### 1.7 Summation (4.9)

| Step | What I checked | Result |
|---|---|---|
| T_i ≤ τ_R for x_i ∈ R | τ_R = time when R∩{d ≥ 8δ_1} is covered; all x_i, i ∈ I, have d ≥ 8δ_1; the regions cover them | correct |
| class g_i ∈ [a,2a) | ξ_i ≥ η_1a/2; disjoint intervals B(x_i,η_1a/8); z ∉ I_i gives \|z−x_i\| ≥ ξ_i, so P~(z,·) is constant up to a factor there | correct |
| (A) | g_iP~(z,x_i) ≤ Cd^{−1}(t/d)^{κ_min} against c_2d s_z ≥ c/d: zero for d ≥ Mt | correct; needs only κ_min > 0 |
| (B), (C) | number of classes: a ≥ cd^{p+1}t^{−p}, a ≥ cd^{C}; P~(z,R^+) ≤ Cd^{−1}(d/t)^{κ_min} | correct |
| (4.11) | from R^+ the process covers R before the next jump with probability ≥ c, so ≤ C jumps into R^+ before τ_R, and rate ≥ cP~(z,R^+) | correct |
| P~(z,B(v,2t)) ≤ CP~(z,R) | Lemma 14(a) in each sector at v; the ray of R borders all of them | correct (**used for re-entrant corners**) |
| Step 1 | W = h(\|z−v\|/t): AW ≥ cx^{−1}(x/t)^{q_0} − Cx^{−1}(x/t)^{κ_min}; losses for x ≥ c't bounded by (4.11); 0 ≤ W ≤ 1 | correct |
| Step 2 | m_R = t^κ with the smallest exponent at v; from Mac the region R is reached with probability ≥ cm_R in bounded time, if necessary after one jump to the component of v; time and number of jumps ≤ C/m_R; Dynkin with W_1 | correct; **several components: this is where they matter** |
| Number of regions | ≤ C log(1/δ_1), each contributes ≤ C | correct |

### 1.8 Own numerical test (evidence only; `n162_B3_audit_code/t1_wedge.py`)

Infinite wedge with the angles α = 0.35, 1.2, π/2, 2.5, 3.8, 5.0, 5.9 (the other angle is 2π−α, so sharp convex, re-entrant and nearly slit corners), explicit kernel, z = 1, w on both rays at the distances 10⁻⁶ to 10⁵: (4.4) holds with a relative error ≤ 3·10⁻⁴ (quadrature); c_*|A_0[χq]| ≤ 2.72 P(z,w) (m_0c_* must lie in [2,4]); A_0[χS]/P lies between −0.45 and 12.2 for all angles, without growth at either end. This is Lemma 15(iv), (4.4) and Lemma 16 in the scale-invariant case.

Direct test of the statement (`t2_leja.py`): boundary of an L-shape and a square with a deep narrow notch (interior angle near 2π), start at the re-entrant corner, n ≤ 480; Leja points, random τ-Leja points (τ = 0.5, 0.1), and τ-Leja points taken as close as possible to the re-entrant corner. max_j D(j,n) is between −0.9 and 5.4, that is ≤ 1.2 log n, without growth of the quotient. No contradiction.

## 2. The points that decide the validity: own derivation

**2.1 Why re-entrant corners are no obstacle any more.** The sheet N162 proves that for a *static* measure the costs with respect to a base point cannot all be negative: ∫log|z−X|dμ(X) is constant for z ∈ Γ, so the μ-mean of the costs is 0. The new inequality (G), A_z log|z−X| ≤ −c_2d s_z(X) < 0 for every X ≠ z, seems to contradict this. It does not. If one integrates (G) over X, the integral of −|X−z|^{−2} near X = z diverges; the constant potential gives only the *finite part* identity (4.3), in which the divergence is compensated by a positive mass at X = z. In terms of the process: the diffusion along Γ cannot pass a node X without hitting it, and the price for the approach to X is paid separately, in the excursions of Lemmas 20, 22, 23. For a jump process alone (ε = 0) one has A f_X(z) = g_{Γ'}(z,X)−g_{Γ'}(z,∞) > 0 for X near z, and (G) is false. So the diffusion part is essential, and the theorem is consistent with the obstruction on the sheet.

**2.2 The sign of (G) and the positivity of J together.** Let R = χ(q−c_1S)−a d^{−2}(1−χ). Then
 (i) Σ of the three terms at X (|X−z| ≥ 2ρ): −g_{Γ'}(z,∞) − εdq(X) + εdR(X) = −g_{Γ'}(z,∞) − εd[(1−χ)(q+a d^{−2}) + c_1χS] < 0. Here q = |X−z|^{−2} > 0 where χ < 1, because this happens only on the edge of z. Where q(X) < 0 (X on another edge) we have χ = 1, and q cancels exactly. So the angle of the corner plays no role in the sign.
 (ii) The price is the kernel εdψ_z, ψ_z = (1/2π)A_0R, which must be dominated by the positive kernel ≥ ¼P(z,w). A_0[χq](w) is not small by itself; the identity (4.4), A_0[χq](w) = L[P(w,·)] ≈ (m_0/d)P(w,z), gives exactly this domination, with a relative constant that does not see w at all. I derived (4.4) again from ∫log|X−ζ|dω_{w'}(X) = log|w'−ζ| (−g(w') in Ω) by two derivatives in ζ along the edge of z and one normal derivative in w', and checked it numerically (1.8).
 (iii) For S (Lemma 16) the only delicate place is w next to a corner v'. The potential loss is a term (d'/T)log(2T/d')·s_T/T, which must be ≤ C(s_T/T)Σm~_σ(w). Since the two sides of w face the two sectors at v' with α_1+α_2 = 2π, one of the exponents κ is ≤ 1 and Σm~_σ ≥ 1. At a branch point this is still true, but P(z,w) ≥ cd^{p−1}Σm_σ(w) fails for rays without a common sector. So the proof really stops there, as the text says.

**2.3 The number of nodes does not enter.** Creeping nodes: with the entrance density a(w), constant up to the factor C_10 on I = (−ξ,g), the excursions contribute at most inf a·[C_10∫_{−ξ}^{C'ξ}(C+ℓ+log^+(ξ/|w|))dw − (g/2−C'ξ)] ≤ inf a·[C''ξ − g/2] ≤ 0 for ξ ≤ η_1g. The bound ζ ≤ −ℓ−1 on [C'ξ,g/2] is the place where the gain comes from: starting at w ≤ g/2 the diffusion hits −ξ before g with probability (g−w)/(g+ξ), about ½ or more, and there f_X = log ξ instead of log w. At w = C'ξ the gain is about log C', at w = g/2 about ½log(g/ξ) (at least ¼log(g/ξ)−2 with the jumps), and between them the convexity of the bound decides. So it is larger than ℓ+1 if first C' = e^{ℓ+2} and then η_1 is small.
Splitting nodes: for fixed z and a region R at the distance t of v, the classes g_i ~ a contribute ≤ CP~(z,R^+) each, whatever the number of the nodes is, because the intervals B(x_i,η_1a/8) are disjoint; and only the classes with a ≥ cd s_z/P~ have a positive part. For d = |z−v| ≥ Mt: g_iP~(z,x_i) ≤ Cd^{−1}(t/d)^{κ_min} ≤ CM^{−κ_min}d^{−1} < c_2d s_z(x_i) ~ d^{−1}: nothing is left. This needs κ_min > 0 only.

**2.4 One region costs O(1), also with several components.** For z near another vertex v', x = |z−v'|, the rate into R is ≤ Cx^{κ_min−1}m_R with m_R = t^κ. The time weighted with x^{q_0−1} near v' is ≤ C·(number of visits to the middle part Mac) by Dynkin's formula for |·−v'|^{q_0}, and the number of visits before R is covered is ≤ C/m_R, because from every point of Mac the region R is entered with probability ≥ cm_R within bounded time. If z ∈ Mac lies on another component of Γ, it sees only Ω; but it jumps to the component of v with probability ≥ c, and from there both sectors at v are seen. The product m_R·(1/m_R) is bounded. With the wrong exponent (for instance κ of the other sector) the product would be a power of 1/t; so the choice "smallest exponent at v" and the additional jump are necessary, and both are in the text.

## 3. Issues

**Fatal:** none.

**Issue 1 (to be fixed, small). Lemma 19, overshoot at σ_1: the re-entrances are missing.** The text counts only the jumps with intensity J. *Add after "made constant beyond L M D with a large constant L)":*
> Re-entrances: each re-entrance at v raises the truncated function |.−v|^{q_0} in the mean by at least cδ_1^{q_0} (from ≤ δ_1^{q_0} to ≥ (2δ_1)^{q_0}). So by Dynkin's formula the expected number of re-entrances before σ_1 is ≤ C(MD/δ_1)^{q_0}. Each of them leads to a distance ≥ t ≥ MD with probability ≤ C(δ_1/t)^{κ_min}. Their contribution to E[(x/D)^{q_1}; σ_1 < ∞] is therefore ≤ C(MD/δ_1)^{q_0}(δ_1/(MD))^{κ_min}M^{q_1} ≤ CM^{q_1}, because q_0 < κ_min and δ_1 ≤ D/8.

**Issue 2 (to be fixed). The starting point x_0 outside of Γ.** Theorem 9 assumes x_j ∈ Γ also for j = 0. The remark after it is right in substance, but "the logarithms … are integrable" is not enough: one needs a mean ≤ C log N, uniformly in x_0 and N. This matters for the use on the sheet ("Leja sequences with any starting point"). *Replace the remark by:*
> **Theorem 9′.** The conclusion holds, with C = C(K,Γ,τ), if x_j ∈ Γ for all j ≥ 1 and x_0 ∈ K is arbitrary. *Proof.* Let x_0 ∉ Γ. For j ≥ 1 nothing changes: only the starting point y near x_j and the later nodes are used. Let j = 0, let D_0 be the component of C∖Γ with x_0 ∈ D_0 and ω its harmonic measure at x_0. Start Z at a random point with the law ω (with a re-entrance if this point is at distance ≤ δ_1 from V). In Lemma 10 the number f_{x_i}(y) may be replaced by f_{x_i}(x_0), since the proof does not use that y is the starting point: with M_0 = 0 and M_1 ≤ C, D(0,N') ≤ C+Σ_{0<i<N'}(cost_i+ℓp_i), cost_i = E f_{x_i}(Z_{T_{i+1}})−f_{x_i}(x_0). For X ∈ Γ we have ∫f_X dω = f_X(x_0)−g_Γ(x_0) or f_X(x_0) ≤ f_X(x_0). Hence cost_i+ℓp_i ≤ ∫(cost_i^{y'}+ℓp_i^{y'})dω(y'), where the index y' means the start at y'. For a fixed y' ∈ Γ that is not a node the proofs of Lemmas 19 to 25 apply; the position of the starting point enters only in Lemmas 21 and 24, where the sums are now ≤ C log(1/δ)+C log(1/dist(y',E_1)) (≤ C nodes for each dyadic distance ≥ c dist(y',E_1), and the same telescoping). So D(0,N) ≤ C log(1/δ)+C∫log(1/dist(y',E_1))dω(y'). Since |x_0−x_i| ≥ δ and Γ contains a continuum that joins x_i to the circle of radius δ about x_i, Beurling's estimate gives ω(B(x_i,s)) ≤ C(s/δ)^{1/2} for s ≤ δ/2. So ω(dist(.,E_1) < s) ≤ CN(s/δ)^{1/2}, and the integral is ≤ C log(N/δ) ≤ C log N. QED

For τ = 1 the points x_j, j ≥ 1, are automatically on the outer boundary of K (maximum principle). So Theorem 9′ covers all Leja sequences, with any starting point, of every K whose outer boundary is Γ or a uniformly perfect subset of Γ.

**Issue 3 (cosmetic). (SM) and optional stopping.** f_X is unbounded below and T_{i+1} is not bounded. *Add after (SM):* "Before the entrance into B(X,r) the function f_X is bounded, and at the entrance E|f_X(Z_σ)| < ∞, because the jump density is bounded near X. So optional stopping is allowed at T∧σ for every stopping time T with E T < ∞."

**Issue 4 (cosmetic). Proof of Lemma 16.** (a) In (1), the Poisson integral in S∩B(v',r') with zero data on the arc has the normal derivative pv∫(k(X)−k(w))P_S(w,X)dX − k(w)·O(r'^{−1}(d'/r')^{κ−1}); the last term is ≤ C s_Tr'^{−1}(d'/r')^{κ+1}. (b) In (2) "x ≤ T/8" should be "x ≤ min(T/8,r_0)"; for larger x one has T ~ 1 and S ≤ Cd^{p−2} ≤ Cs_T.

**Issue 5 (cosmetic). Section 1.** "for all τ-Leja sequences on the outer boundary of K": say "with x_j on the outer boundary for j ≥ 1" (Issue 2). In the proposed text for the sheet the condition on x_0 is missing, and "Γ is the boundary of the unbounded component" should be "every point of Γ lies on the boundary of the unbounded component of C∖Γ" (the two are equivalent for disjoint polygons and arcs).

## 4. Comparison with the sheet N162 (problem.tex, md5 f03953336da0d26beb7b1bf37b708bc2)

| Open part named on the sheet | State after Theorem 9 / 9′ |
|---|---|
| "polygons with a re-entrant corner (interior angle larger than π), for instance an L-shaped polygon" (header and "Still open") | **SETTLED**, for all polygons, all disjoint unions of polygons and polygonal arcs, and all uniformly perfect subsets; all τ ∈ (0,1] with x_j ∈ Γ for j ≥ 1, x_0 ∈ K arbitrary (Issue 2). For τ = 1 every Leja sequence is covered |
| ‖w_n‖_K ≤ c^n n^C for these K | settled, by the equivalence stated on the sheet |
| letter T, other branch points | open; the proof really needs that every ray at a vertex borders all sectors there (Lemma 16; 2.2(iii)) |
| outer boundaries with cusps | open (angle 0 or 2π is excluded: κ = ∞) |
| piecewise C^{1,1} Jordan curves with re-entrant corners (curved sides) | open; the text only says that an extension is possible |
| τ < 1 and points inside a polygon with a re-entrant corner | open (for convex polygons it is in (a) of the sheet) |
| general uniformly perfect K | open; exp(C log⁴n) is the best bound |
| explicit exponents; Key Lemma for separated points of a τ-Leja configuration | not touched; the starting points and the reference measures are not only nodes |

The paragraph on the sheet that explains why the method of (a) fails at a re-entrant corner stays correct; one sentence should say that the new proof avoids it by a *process* instead of a measure (2.1).

**Two consequences that the text does not claim** (short; they should be read once by somebody else before they are used):
(A) *All regular K.* The Hölder continuity is used only for the separation. For every regular compact K with x_j ∈ Γ (j ≥ 1) and every s > 0 the Schwarz lemma gives |x_i−x_k| ≥ 2sτe^{−nG(s)} for i < k ≤ n, and the proof gives D(j,n) ≤ C(Γ,τ)log(1/δ) for δ = min(c(Γ), 2sτe^{−nG(s)}). So Λ_n ≤ Cn[e^{nG(s)}/s]^C, with C depending only on Γ, τ (diam Γ ≤ 1). This is the form of the bound asked for in the "Precise restatement" of the sheet, with another exponent.
(B) *Lower bound for |w_n(z)|, z ∈ K ∩ Γ,* as in (a) of the sheet: use the same proof with z in the place of x_j and all nodes x_0, …, x_n as later nodes ("j = −1", h_0 = 0), and y at distance ≥ cδ from all nodes. Only the nearest node can be closer to z than δ/2. Result: |w_n(z)| ≥ n^{−C}‖w_n‖_K min(1, min_j|z−x_j|). If x_0 ∉ Γ, leave it out of I: then p_0 = 0 and cost_0 ≤ C log(1/δ).

## 5. Answers to the two questions

**(1) Does the theorem answer the question of the source?** The source asks for an extension to the complex plane and for a substitute for the Key Lemma. Theorem 9 gives polynomial growth for a further natural class, with a new substitute: hitting distributions of a jump diffusion on Γ in place of fixed measures. It does not answer the question for all uniformly perfect sets. The status "partial" does not change; the "simplest open case" of the sheet is closed, the letter T is now the simplest one.

**(2) Novelty and credit.** Two searches (30 December 2026): Andrievskii–Nazarov (arXiv:2111.04607), Pouchol (arXiv:2607.01836), Totik and Taylor–Totik (subexponential), Andrievskii (arXiv:1612.00519, quasiconformal arcs, subexponential). No polynomial bound for non-convex polygons was found. Numerical experiments with Leja-type points on an M-shaped polygon are in arXiv:2311.06511; they should be cited as numerical evidence. Tools that deserve a reference in a paper: traces of Brownian motion on a closed set as jump processes (Fukushima–Oshima–Takeda, *Dirichlet Forms and Symmetric Markov Processes*), Dynkin's formula, Beurling's projection theorem (for Issue 2). The idea to compensate the wrong sign of the second derivative by a rearrangement of the jump measure (4.4) was not found elsewhere.

**Order of all constants (complete list):** Γ → r_0, c_G, κ_min, κ_max, p → c_* → c_1 → C_1 → ε → ρ_0 → c_2, q_0, q_1, constants of J and of Lemma 18 → c_3 (≪ c_*) → C_10 → (ℓ) → C' ≥ e^{ℓ+2} → η_1 (then C' ≥ 1/η_1 for splitting nodes) → η = η_1c_3 → C of (4.10) → M, M', c', c''. Then δ, δ_1 = c_0δ/8 and N. No constant depends on δ, N, j or on the nodes.

## 6. Not checked

Section 5 of the target (general tools, not used in the proof), Section 7, the numerical claims of the constructor, the possible extensions in Section 6. The standard step "D(j,N) ≤ C log N ⟹ Theorem 9" was derived again here; the paper of the project was not opened. Lemma 14(b)–(e) were checked by the arguments named there, with constants by compactness, not with explicit constants.

