Curated by Paata Ivanisvili

# N162, constructor_B4 (leja-general-3): supermartingale criterion and C^{1,a} outer boundaries: hostile audit

Target: `n162_B4_audit_version.md`, md5 c1e47ae129c50de89a364a228b4651d0. Started: Wed 30 December 2026, 02:44 PT. No blind report was opened.

STATUS: FINAL, 03:21 PT, 30 December 2026.

## Verdict table

| Item | Verdict |
|---|---|
| **Theorem 1** (criterion) | **VALID.** Every step was derived again; a second, shorter proof with an explicit inequality is in 2-1. |
| **Theorem 2** (C^{1,a} curves have the property (S_e)) | **VALID**, given Kellogg's theorem, Hopf's lemma and the theorem of Chen and Kumagai (looked up; correct up to one word, Issue 1). Only cosmetic issues. |
| Lemma 1, Lemma 2 | VALID (order of constants: Γ, a → c_1 → s_0, s → e) |
| Lemma 3, limit h → 0 | VALID (one line is missing, Issue 1) |
| Remarks 2 and 4 (re-entrant corners) | the expectation is right; Section 4 contains a proof |
| Two free improvements | Γ may be a **subset** of such curves (arcs, Cantor subsets), Issue 3; x_0 ∈ K arbitrary, Issue 4 |
| **Question (a)** | **Yes, there is an obstruction, proved in Section 4.** It appears not only for almost closed circles, but at **every re-entrant corner of a polygon and at the junction of a T**, for every e > 0. So (S_e) is sufficient, but not necessary. |
| **Question (b)** | Theorem 1′ in Section 5: a total loss L costs only an additional term L in D(j,N) |

## 1. Step table

| Step | What I checked | Result |
|---|---|---|
| Section 2, Step 1 | π_{i+1} ≥ π_i−p_iδ_{x_i}; sign in H_{i+1}−H_i; g_K = 0 on Γ; h_i(x_i) ≤ ℓ for i ≥ 1; M_{j+1}−M_j ≤ log diam K = 0; j = N−1 (empty sum) | correct |
| Step 2 | T ≤ T_p; subadditivity of u^e; Jensen; (2r)^e+r^e ≤ 3r^e | correct, also for \|w−X\| = r (needed, see Issue 1) |
| Step 3 | p_i ≤ a; strong Markov property at σ on {σ < T}; S ≤ T_X; Jensen on {σ ≥ T}: (1−a)log(1/(1−a)) ≤ a; cases a = 0, a = 1 | correct |
| Step 4 | t ≥ d_* > 0, so the logarithm is finite | correct |
| Step 5 | packing in the plane (no curve is needed); dist(y,E_i) = t_i if r_i ≥ 2t_i; telescoping | correct |
| (3.1) | both sides of a curve; the correction for several curves is a harmonic function with zero boundary values near the curve, so bounded; j > 0; kernel (1/π)\|ζ−ξ\|^{−2} of the disc | correct |
| (3.2) | Hf_X in all components; normal derivatives of log\|·−X\| cancel; the curves lie outside of each other because Γ = ∂Ω, so μ' > 0 on all of Γ | correct |
| Lemma 1, R ≥ 2c_1 | odd main term; both integrals; error c_1^a/R+c_1/R² ≤ C/c_1 | correct |
| Lemma 1, R < 2c_1 | φ−1 = s∫φdv/v; G' = v^{−2}log\|1−v²\|, G(0) = G(∞) = 0, so G < 0 (G(√2) = −1.76); 1/x ≥ 1/3; expansion of l for \|u\| ≤ \|q\|/2 with the linear term const·u, const = O(\|q\|^{a−1}); region \|u\| > \|q\|/2 with the integrable singularity at u = q; a−s ≥ a/2; all constants independent of s and c_1 | correct |
| Lemma 2 | e^v ≤ 1+v+v²e^{v^+}/2; the three regions; R ≥ 2c_1; other curves | correct |
| Section 4, process | hypotheses of [CK], Theorem 1.1: closed 1-set, order 1+s ∈ (1,2), kernel comparable to \|z−w\|^{−2−s}; heat kernel for 0 < t ≤ 1 and **every** starting point; hitting of points by occupation times | correct |
| Lemma 3 | f ∈ D since s < 1; symmetric cut-off; density of Lipschitz functions; from almost everywhere to everywhere | correct |
| Proof of Theorem 2 | v_h ∈ C^{1,a} with a > s; Av_h ≤ Av ≤ 0 where \|z'−X\| ≥ h; σ_h increases to T_X by quasi-left-continuity; monotone convergence | correct |

## 2. Decisive points: own derivation

**2-1. Theorem 1 in one inequality.** Let X = x_i, r = r_i = dist(x_i,E_{i+1}), t = |y−X|, T = T_{i+1}, C_0 = exp(ℓ+(1+log 3)/e), ϱ = C_0r. Put G(u) = log u for u ≥ ϱ and G(u) = log ϱ−1/e+(1/e)(u/ϱ)^e for 0 ≤ u ≤ ϱ. G is an increasing concave function of u^e (the logarithm, continued by its tangent), log u ≤ G(u) ≤ log max(u,ϱ), and G(0) = log r+ℓ+(log 3)/e. For S = min(T_X,T), (1.1) and Jensen give E_yG(|Z_S−X|) ≤ G(t). On {T < T_X} use G ≥ log. On {T_X < T}, an event of probability p_i, G(0) ≥ ℓ+E_X log|Z_T−X| by Step 2 with w = X. So E_yf_X(Z_T)+ℓp_i ≤ G(t), that is cost_i+ℓp_i ≤ log^+(C_0r_i/t_i), and with Step 1
>   D(j,N) ≤ ℓ+Σ_{j<i<N} log^+( C_0r_i/|x_i−x_j| ).  (★)

Step 5 bounds this sum by C log(1/d_*). *Test* (`star_test.py`): 16 τ-Leja sequences (τ = 1, 0.1, 0.02; N = 260) on a segment, two intervals, a Cantor set and a circle, where e = 1 is allowed (see 2-2): (★) holds for all j; the smallest margin is 1.4.

**2-2. No process is needed; the duality is exact.** Consider
> (N_e): for every finite A ⊂ Γ and z ∈ Γ∖A there is a probability κ on A with Σ_wκ(w)|w−X|^e ≤ |z−X|^e for all X ∈ A.

(i) (S_e) implies (N_e): κ = law of Z_{T_A}. This is also true if Z lives on a larger set than Γ.
(ii) (N_e) is enough for Theorem 1: let W be the Markov chain that starts at x_j and goes from x_k to a point of E_{k+1} with the law κ_k given by (N_e) for z = x_k, A = E_{k+1}. The index increases at every step. For X = x_i, |W−X|^e is a supermartingale as long as the index is < i, since then X ∈ E_{k+1}; from x_i the chain reaches E_{i+1} in one step, and for p ∈ E_{i+1} with |X−p| = r we get E|W−X|^e ≤ E|W−p|^e+r^e ≤ 2r^e. So 2-1 and Step 1 hold word by word.
(iii) By the minimax theorem for matrices (N_e) fails for (z,A) **if and only if** there is a probability ν on A with p_ν(w) > p_ν(z) for all w ∈ A, p_ν(w) = ∫|w−X|^edν(X). So the criterion holds if and only if no such ν exists.
(iv) (N_e) implies (N_{e'}) for e' < e (Jensen), and it passes to subsets of Γ. On a line and on a circle (N_1) holds: exit distribution of Brownian motion from the interval (arc) between the two neighbours of z in A; |·−X| is concave along the interval (arc). (If z lies outside of the hull of A on the line, take the nearest point of A.) So Theorem 1 contains the polynomial bound of Andrievskii and Nazarov for uniformly perfect K ⊂ ℝ, for all τ ≤ 1.

**2-3. Lemma 1.** For a line and the kernel |u|^{−2−s} the generator of the stable process of order 1+s > 1 satisfies A log|·−X| = −c_s|·−X|^{−1−s}; the main term I_0 is this fact with the cut-off at c_1. The errors are relative errors R^a(1+log^+(c_1/R)) ≤ Cc_1^a with constants that depend on Γ and a only; so c_1 can be chosen first, and s_0(c_1) afterwards for the case R ≥ 2c_1. Both cases use −2πμ' ≤ −c_μ; this is the only place where the shape of Ω enters, and it is the place that breaks at re-entrant corners (Section 4).

## 3. Issues

**Fatal:** none. **To be fixed:** none.

**Issue 1 (cosmetic, one line each).** (a) Section 4: [CK, Theorem 1.1] gives a Feller process with the heat kernel for every starting point; the word "conservative" is not in the theorem. *Add:* "Constants belong to D and E(1,·) = 0, so Q_t1 = 1." (b) Section 2: *add* "The filtration satisfies the usual conditions. At σ the process may be on the circle |w−X| = r; Step 2 is true for |w−X| ≤ r." (c) Lemma 3: *add* "A_hf is continuous for small h, since {w: |w−z| = h} has at most two points and a is continuous off the diagonal." (d) Lemma 1: *add* "c_1 is so small that every disc B(z,4c_1), z ∈ Γ, meets Γ in one arc." (e) The letter a has three meanings (exponent, kernel, probability).

**Issue 2 (cosmetic).** Section 8: "not yet audited" is to be changed; add "x_0 ∈ K arbitrary" with Issue 4.

**Issue 3 (free strengthening of Theorem 2).** *Replace the last sentence of Theorem 2 by:*
> Theorem 1 applies to every compact K with Hölder continuous g_K whose outer boundary Γ is **contained** in a finite disjoint union Γ' of C^{1,a} Jordan curves that lie outside of each other. *Proof.* In Section 2 only the nodes must lie on Γ; the process may live on Γ' ⊃ Γ, because (1.1) is used only for nodes X. Sections 3 and 4 construct Z on Γ' (with the equilibrium measure of Γ'). QED

This covers all C^{1,a} arcs, disjoint finite unions of arcs and curves (put an arc on a thin closed curve), and all their uniformly perfect subsets.

**Issue 4 (free strengthening, x_0 ∈ K arbitrary, Γ as in Theorem 2, x_m ∈ Γ for m ≥ 1).** *Add:*
> Let x_0 ∈ K∖Γ. Then x_0 lies in the interior D of one of the curves. Start Z with the harmonic measure ω of D at x_0. For X ∈ Γ, ∫log|w−X|dω(w) = log|x_0−X|. By 2-1 for the starting points w, cost_i+ℓp_i ≤ ∫log^+(C_0r_i/|w−x_i|)dω(w). For fixed w, Step 5 gives Σ_i log^+(C_0r_i/|w−x_i|) ≤ C log(1/d_*)+C log^+(d_*/dist(w,E_1)). In B(x_i,d_*/2) the density of ω is comparable to a constant, since the Green function of D with pole x_0 is positive and harmonic in D∩B(x_i,d_*) and vanishes on Γ. So ∫log^+(d_*/dist(w,E_1))dω ≤ C+CΣ_iω(B(x_i,d_*/2)) ≤ C, because these discs are disjoint. Hence D(0,N) ≤ C log(1/d_*). QED

So for τ = 1 the theorem holds for every Leja sequence.

## 4. Question (a): yes, and already for polygons

By 2-2 the criterion is a statement on Γ alone: it holds if and only if no ν as in 2-2(iii) exists, wherever the process lives.

**Proposition 4-1.** (N_e), and so (S_e), fails for **every** e ∈ (0,1] if
(1) Γ is the letter T; (2) Γ is a Jordan polygon with a re-entrant corner (exterior angle α < π), for instance an L-shape; (3) Γ contains, for a sequence η_k → 0, sets similar to {0} ∪ (unit circle without an arc of relative length η_k). There is a continuum K = Γ with connected complement and the property (3).

**Lemma 4-2.** Let g_K be continuous, μ the equilibrium measure, z ∈ Γ, B = Γ∩B(z,ρ), A = Γ∖B, X_1 ∈ A, |X_1−z| = ρ, l = log(|w−X|/|z−X|). If (N_e) holds, there is a probability κ on A with V(X) := −∫l dκ(w) ≥ (e/3)∫min(l²,|l|)dκ(w) ≥ 0 for all X ∈ A, and
>  (e/3)∫dκ(w)∫_A min(l²,|l|)dμ(X) ≤ ∫_AV dμ ≤ (log 2)(1+1/e)μ(B)+∫_B log(ρ/|z−X|)dμ(X).  (O)

*Proof.* Take a weak limit of the κ for finite dense subsets of A: ∫|w−X|^edκ ≤ |z−X|^e for all X ∈ A. With e^x ≥ 1+x+min(x²,|x|)/3 for x = el this gives the first claim. ∫log|w−X|dμ(X) = log cap K for all w ∈ Γ, so ∫_ΓV dμ = 0 and ∫_AV dμ = ∫dκ(w)∫_B l dμ(X). Here l ≤ log 2+log(|w−z|/ρ)+log(ρ/|z−X|), and ∫|w−z|^edκ ≤ ∫|w−X_1|^edκ+ρ^e ≤ 2ρ^e, so ∫log(|w−z|/ρ)dκ ≤ (log 2)/e. QED

*Proof of (1).* Bar [−1,1], stem [0,−i], z = −id, ρ = d/4. On the stem the density of μ is ≤ C|X| (two sectors of 90 degrees), so the right side of (O) is ≤ C(1+1/e)d². On the bar near 0 the density is ≥ c, and ∫_{d ≤ |X| ≤ 2d, X ∈ bar}min(l²,|l|)|dX| ≥ cd for all w ∈ A: by scaling d = 1; the integral is continuous in w, tends to ∞ for w → ∞, and is 0 only for w = z and for the mirror point of z, which are not in A. So c e d ≤ C(1+1/e)d², which is false for d < c'e². QED

*Proof of (2).* Let z = 0 be the corner, the sides near 0 in the directions e^{±iα/2}. The negative axis starts inside of the polygon and leaves it at some X_0 ∈ Γ. Let J ⊂ Γ be a small arc at X_0, |arg(−X)| ≤ (π−α)/4 on J. For |w| ≤ c_0 the angle between w and X ∈ J is ≥ π/2+(π−α)/4, so −l = Re(w/X)+O(|w|²) ≤ −c|w|. For |w| > c_0 the mean of −l over J is ≤ C. Let q = κ(|w| > c_0). As V ≥ 0 on J and |w| ≥ ρ on A, 0 ≤ −cρ(1−q)+Cq, so q ≥ c'ρ: far jumps are necessary. For |w| > c_0, ∫_A min(l²,|l|)dμ(X) ≥ c, because μ does not live on a line. So the left side of (O) is ≥ c e ρ, the right side is ≤ C(1+1/e)ρ^{π/α}, and π/α > 1: false for small ρ. QED

*Proof of (3).* Let ν be the normalized arc length on the circle without the arc, m_e the mean of |1−X|^e over the full circle. e ↦ m_e is strictly convex, m_0 = 1, m_0' = ∫log|1−X| = 0, so m_e > 1. For w on the arc set p_ν(w) ≥ (m_e−2^eη)/(1−η), and p_ν(0) = 1. So (N_e) fails if η(2^e−1) < m_e−1. *Example:* c_k = 2^{−k}, R_k = 2^{−k−3}, A_k = circle |w−c_k| = R_k without the arc of relative length 1/(k+1) at its top, S_k = [c_k−iR_k,c_k], L_k = [c_{k+1}+R_{k+1},c_k−R_k], K = {0}∪⋃(A_k∪S_k∪L_k). QED

*Numerical table* (`lp_static.py`, `lp_table.txt`; linear program, κ with a density). Largest e for which κ exists; z at the distances d = 1/4, 1/16, 1/64, 1/256 from the corner, A = Γ∖B(z,d/4):

| Γ | e_max |
|---|---|
| square, convex corner / corner of 11 degrees / two segments with the angle 60 degrees | 0.69 / 0.73 / 0.64 or more for all d |
| T, z on the bar | 0.75, 0.70, 0.70, 0.69 |
| T, z on the stem | 0.28, 0.08, 0.02, 0.00 |
| L-shape, re-entrant corner | 0.19, 0.07, 0.03, 0.01 |
| cross / 5-star | 0.28, 0.08, 0.02, 0.00 / 0.14, 0.01, 0.00, 0.00 |
| circle with a gap of relative length η = 0.4, 0.3, 0.2, 0.1, 0.05, z = centre | 0.43, 0.24, 0.11, 0.028, 0.007 (about 3η²) |

The values do not change with twice as many cells. `lp_dual.py` gives explicit measures ν with p_ν(w) > p_ν(z) on all of A (17,000 to 32,000 test points) for T and L at d = 1/64, e = 0.2, for the corner of L at e = 0.1 and e = 0.02, and for the 5-star at e = 0.1.

**Consequences.** (i) Your example is right. With the equilibrium measure ν of the circle with a gap, p_ν(w) ≥ 1+e log cos(πη/2)+ce² on the set and p_ν(0) = 1; so a gap η forces e ≤ Cη². (ii) The obstruction is much more common: at re-entrant corners the harmonic measure from outside is too small to pay for the far jumps. L and T have polynomial growth by constructor_B2, so (S_e) is **not necessary**, and B2 and B4 are complementary. (iii) The boundary of an L-shape is a quasicircle, so the criterion cannot give all quasicircles, and not all uniformly perfect sets. (iv) The table suggests that (S_e) holds if at each corner every side borders a sector of Ω with an angle ≥ π (convex corners, bent arcs); so Theorem 2 should extend to such piecewise C^{1,a} curves (numerical evidence only). (v) If nodes may lie inside of K (τ < 1), the criterion fails even for the disc: centre and full circle.

## 5. Question (b): how much loss is allowed

**Theorem 1′.** Let K, the nodes, y = x_j, E_i, T_i, r_i = dist(x_i,E_{i+1}), t_i = |y−x_i| be as in Section 2 of the target. Let Z be a strong Markov process on a set that contains Γ, or a chain as in 2-2, which hits the nodes, and assume with some C_1

>  (B)  E_{x_i} log^+( |Z_{T_{i+1}}−x_i|/r_i ) ≤ C_1  for j < i < N.

> Put C_0 = e^{ℓ+C_1}, G_i(u) = log max(u,C_0r_i), S_i = min(T_{x_i},T_{i+1}), λ_i = ( E_yG_i(|Z_{S_i}−x_i|)−G_i(t_i) )^+ and L = Σ_{j<i<N}λ_i (total loss). Then D(j,N) ≤ ℓ+Σ_{j<i<N}log^+(C_0r_i/t_i)+L ≤ C log(1/d_*)+L, C = C(ℓ,C_1).

*Proof.* Let X = x_i, T = T_{i+1}. On {T < T_X}, f_X(Z_T) ≤ G_i(|Z_S−X|). On {T_X < T} (probability p_i), ℓ+E_Xf_X(Z_T) ≤ ℓ+log r_i+C_1 = G_i(0). So E_yf_X(Z_T)+ℓp_i ≤ E_yG_i(|Z_S−X|) ≤ G_i(t_i)+λ_i, that is cost_i+ℓp_i ≤ log^+(C_0r_i/t_i)+λ_i. Use Step 1 and Step 5 (the constant C_0 is arbitrary there). QED

The proof works for every G_i with G_i(u) ≥ log u, G_i(0) ≥ log r_i+ℓ+C_1 and G_i(u) = log u for u ≥ Cr_i. Under (S_e) take G from 2-1: then L = 0. So **L = O(log N) gives polynomial growth, and L = O(log^q N) gives Λ_n ≤ exp(C log^q n)**.

**(b1) A bounded factor.** E_z|Z_S−X|^e ≤ C|z−X|^e is enough for (B). It is not enough for L: every far node may lose (log C)/e, and there are up to N of them.

**(b2) Size of an admissible loss.** Let d be such that a ϱ-separated subset of Γ∩B(z,R) has at most C(R/ϱ)^d points (d = 2 always; d = 1 on graphs). There are at most C2^{nd} nodes with t_i ∈ [2^{−m},2^{1−m}) and r_i/t_i ∈ (2^{−n−1},2^{−n}]. So L = O(log N) if λ_i ≤ (r_i/t_i)^d(ε_n+ε'_m) with Σε_n+Σε'_m ≤ C; for instance λ_i ≤ C(r_i/t_i)^{d+δ}, δ > 0. The critical size λ_i ≤ C(r_i/t_i)^d alone gives L = O(log²N), so Λ_n ≤ exp(C log²n), still better than the known exp(C log⁴n). Lemma 15 of constructor_B2 has this form, with regions R in place of dyadic shells: 2^{−n}(e^{−c'n}+e^{−λN_y(R)}), d = 1. This is how L and T are covered although (S_e) fails.

**(b3) Critical jumps.** Allow stopping times at which Z jumps from z to a point w with a law κ_s such that only ∫log|w−X|dκ_s(w) ≤ log|z−X| holds for the remaining nodes X (no loss for the logarithm, a loss for |·|^e; the harmonic measure at z of the complement of Γ∖B(z,ϱ), ϱ ≤ dist(z,remaining nodes), has this property at every z ∈ Γ). Between two such jumps let (1.1) hold (from the position after one jump up to the position before the next one), and let (B) hold. With G from 2-1, now with C_0 = exp(ℓ+C_1+1/e), E G_i grows only at the critical jumps, by at most ∫log^+(C_0r_i/|w−x_i|)dκ_s(w). So, if m is the mean number of critical jumps before x_N is reached and ϰ = E Σ_sκ_s,
>  L ≤ ∫Σ_i log^+(C_0r_i/|w−x_i|)dϰ(w) ≤ C m log(1/d_*)+C∫log^+(d_*/dist(w,E_{j+1}))dϰ(w).

So a **bounded mean number** of critical jumps is allowed (this repairs the enclosed points: one jump from the centre to the circle), and O(log N) of them give exp(C log²n). A critical jump of length h ≤ C dist(z,E) that ends at a distance ≥ h/C from E (E = remaining nodes) adds only O(1) to L: nodes at a distance ≥ 2h from z contribute only if t < 2C_0r_i, at most C per dyadic shell and Ch/t each; nodes nearer than 2h contribute only if r_i ≥ ch, these are at most C, and each contributes at most C, because G is Lipschitz in log u. So O(log N) jumps of this kind are allowed, too.

**Not enough by itself:** log|Z−X| is a supermartingale for all X (true for the trace of Brownian motion on every Γ). Far nodes may then lose the critical size of (b2), and (B) fails, because planar Brownian motion does not hit points.

## 6. Does it answer the question; novelty; not checked

(1) No, but it is a new class: with Issues 3 and 4, polynomial growth for every K with Hölder continuous g_K whose outer boundary lies on finitely many disjoint C^{1,a} curves or arcs (no curve inside of another one), for every τ ∈ (0,1] (nodes x_m ∈ Γ for m ≥ 1), in particular for uniformly perfect subsets of such curves. Compared with constructor_B2 and its addendum: lower regularity, but no corners. Still open: corners with only C^{1,a} sides, cusps, quasicircles, general uniformly perfect K, τ < 1 with nodes inside. The status "partial" does not change. A good next target is a process as in (b3) or with a loss as in (b2) at re-entrant corners of C^{1,a} curves.
(2) Novelty: polynomial bounds for Leja sequences are known on the real line (Andrievskii–Nazarov, J. Approx. Theory 2022; better exponents and τ-Leja sequences: arXiv 2607.01836), for planar sets only subexponential growth (Taylor–Totik 2010, Totik 2023). Images of Leja points of the disc under conformal maps (arXiv 1411.5527) are not Leja points of K. A short search (30 December 2026) found no polynomial bound for smooth planar curves and no use of supermartingales for this question.
(3) Not checked: the programs of Remarks 2 and 3 of the target; Kellogg's theorem and Hopf's lemma were used as known; Bernstein's inequality and the separation lemma were derived in the first audit.
