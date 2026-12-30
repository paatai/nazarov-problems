Curated by Paata Ivanisvili

# N053 — blind reconstruction 1 of the statements Y (AD-regular measures and the kernel conj(z)/z^2)

Started: Tue Dec 29 09:50:42 PM PST 2026

Level 1. Read: blind_inputs/n053_Y_blind_statements.md (md5 c907f393…), the sheet problems/N053-*/problem.tex (version of my checkout, 29 Dec 2026) and
targets/ad-regular-zbar-kernel-3/ (proofs of (F), (G), (I), (J)). None of the excluded files was opened.

## Status table (updated after every step)
| Statement | Verdict |
|---|---|
| Theorem Y | NOT PROVED yet (level 1): reduced to one uniformity statement, see Step 5; complete if all zeros of C' in all blow-ups are simple (steps (f),(g),(i) still to be written out) |
| Corollary 1 | PROVED given Theorem Y (4.1) |
| Corollary 2 | PROVED given Theorem Y (4.1) |

## Notes, step 1: frame
Ω = complement of E = supp ν, d(z) = dist(z,E), g' = -u - conj(z)C' holomorphic on Ω. Law: ∫_b e^{tC}(g'+γ(t))dz = 0 for all closed b in Ω, all t. At a zero p of C': g'(p) = -u(p), so |g'(p)| <= A.
Idea (saddle points). For t = re^{iφ}, r -> ∞, let h = Re(e^{iφ}C) (harmonic on Ω). The metric |dC| on Ω is complete (every end is infinitely far; [A2, (3.c)]), so gradient lines of h exist for all
times. For a closed curve b around the part A of E and a zero p of C' let n_p(b) be the intersection number of b with the ascending line through p; it is 0 or ±1 (it depends only on whether the
two ends of this line lie on different sides of b). b can be pushed down until its maximum of h is attained only at zeros p of C' with n_p(b) != 0 ("top points of b in direction φ"), finitely many.
 * One top point p: Laplace's method gives γ(re^{iφ}) -> u(p), bounded.
 * If γ is polynomially bounded on finitely many rays with gaps < π, then γ is a polynomial (Phragmén-Lindelöf); bounded => constant => contradiction to (J).
 * So the only obstruction: for all φ in an arc of length >= π, for every b there are k >= 2 top points with exactly the same critical value, and their contributions to ∫_b e^{tC}dz cancel to all orders.

## Notes, step 2: what the attempts give (plans, not yet proofs, unless marked)
(a) *Asymptotics of γ.* For generic φ (countably many excluded) and every closed curve b: P_b = ∫_b e^{tC}dz and G_b = ∫_b e^{tC}g'dz have pure asymptotics c t^{-κ}e^{tw} near the ray φ, w a critical value of C
(levels that cancel, cancel identically along the whole descending lines; P_b not 0 is of exponential type, so some level survives). Hence γ = -G_b/P_b ~ a t^q e^{βt} near every generic ray.
(b) *Hermitian identity.* With dΨ_t = e^{tC}d conj(z) - t(u-γ(t))e^{tC}dz (Ψ_t single valued on Ω) and Δ = inside of b, for |s+t| small, in particular for s = -t and ALL t:
   (J) (1/2i)∫_b conj(Ψ_{-t}) dΨ_t = -∫_Δ e^{2i Im(tC)} [ |t|^2 (γ(t)-u) conj(γ(-t)-u) + 1 ] dA.
   The weights of the zeros p of C' in the area integral are positive (2π/(|t||C''(p)|) for simple zeros), so nothing cancels between zeros with the same critical value.
   The left side has bounded spectrum along a ray (exponents from C(b) and the type of γ), but C, hence the critical values in Δ, are unbounded near E.
(c) From (b): γ(t) and γ(-t) cannot both tend to infinity on opposite generic rays. With Phragmén-Lindelöf: after a rotation |γ| -> ∞ on generic rays of the right half plane, γ -> b_0 in the left half plane, and
   γ(t) ~ a t^q e^{βt} on the right with one β > 0.
(d) *Goal:* u = b_0 at all zeros of C' (with multiplicity: g'+b_0 vanishes at p at least to the order of C'). Then Θ = -(g'+b_0)/C' = conj(z)+(u-b_0)/C' is holomorphic on Ω, |Θ-conj z| <= C d(z) (compactness of the blow-up
   family + maximum principle), so Θ extends continuously by conj(z) to E, is entire (E has σ-finite length), and E lies in the real-analytic set {Θ(z) = conj z}; so E meets a rectifiable curve in positive length and (I)
   gives a line, whose γ has poles: contradiction. **This last implication (d) => Theorem Y is complete.**
(e) *Open points:* (e1) uniform stationary phase over infinitely many zeros of C', which may nearly coincide; (e2) the axis t = ±ir, where e^{βt} has modulus 1 and where b_0 has to be identified with u(p).

## Notes, step 3: a cleaner route; what is robust and what is missing
(f) *Growth of γ along every ray.* P_b, G_b are, in a small sector around ANY ray φ, finite sums Σ c_j(t)e^{tw_j} (c_j asymptotic series in fractional powers) + exponentially smaller terms. By the minimum modulus for such sums and
   the maximum principle |γ(re^{iφ})| <= C(1+r)^N e^{H(φ)r}, H = indicator of γ = support function of the convex set K_γ. No genericity is needed.
(g) *Both directions large is impossible, robust form.* If H(φ) > 0 and H(φ+π) > 0, divide (J) by |t|^2γ(t)conj γ(-t): the push-forward density N_0 of dA|Δ under Im(e^{iφ}C) is real-analytic far from C(b). But N_0 >= 0
   and it is unbounded at every value Im(e^{iφ}C(p)), C'(p) = 0 (all contributions positive). Contradiction. So K_γ lies on a ray from 0; after a rotation K_γ = [β_1,β_2] ⊂ [0,∞), and γ is polynomially bounded on the
   imaginary axis: γ(ir) is the transform of a distribution k with support in [β_1,β_2].
(h) *Polynomials.* If β_1 = β_2 = 0, γ is a polynomial, not constant by (J); then (J) on t = ir reads: |p|^2(∂)N_0 = lower order operators on N_u, N_uu (|N_u| <= A N_0, densities in L^1) + smooth, so N_0 is locally bounded:
   contradiction as in (g).
(i) *The axis.* Near the axis γ(t) = Σ e_j t^{q_j}e^{tκ_j}+smaller, κ_j in [β_1,β_2]. Use (J) for t = ir+η, η real, and compare coefficients of e^{ηλ}: the terms with λ = 0 are
   Σ_j |e_j|^2 r^{2q_j}N_0(x-κ_j) + (terms at κ = 0 completed to Σ_p c_p|e_0-u(p)|^2), all >= 0. So at the zeros p of the maximal multiplicity M* (maximum over the whole blow-up family W, where uniform stationary phase is
   available) one gets: no q_j > 0; no e_j with q_j = 0, κ_j != 0; u(p) = b_0 := e_0. Consequence for γ alone: γ(ir+η) = b_0+O(r^{-ε}).
(k) *Missing:* u = b_0 (to the right order) at the zeros of C' of multiplicity < M*, i.e. (e1): in a measure of W there may be infinitely many cells in which lower zeros nearly coincide to a zero of multiplicity M*; their
   contributions decay only like r^{-2/(M*+1)}, and I have no summable majorant at the finer order. If M* = 1 (all zeros simple in all blow-ups) the proof is complete modulo writing down (f), (g), (i).

## Step 4: parts that are complete
**4.1. Corollaries 1 and 2 from Theorem Y (PROVED, given Y).** Corollary 2: by (G) γ is meromorphic; by Y it is not entire, so it has a pole and ν is a multiple of length on a line. Conversely length on a line has
constant densities of all orders by (L). Corollary 1: if μ were not uniformly rectifiable, (F) gives a blow-up limit ν with constant densities of all orders whose support is not contained in a line; this contradicts
Corollary 2. An AD-regular uniformly rectifiable measure is carried up to measure 0 by countably many rectifiable curves, so its support is not purely unrectifiable.

**4.2. Reduction (PROVED).** *Suppose γ is entire and there is a number b_0 such that g'+b_0 vanishes at every zero p of C' in the part of Ω inside some closed polygon b_2 around a part of E, at least to the order of C' at p, and
|u-b_0| <= C|C'|d there. Then contradiction.* Proof. Θ = -(g'+b_0)/C' is holomorphic on Δ_2 minus E (Δ_2 = inside of b_2). Since u = -g'-conj(z)C', Θ - conj z = (u-b_0)/C', so |Θ(z)-conj z| <= C d(z). Put Θ = conj z on E ∩ Δ_2:
Θ is continuous in Δ_2 and holomorphic off the closed set E of σ-finite length, hence holomorphic in Δ_2 (Besicovitch's removability theorem). So E ∩ Δ_2 lies in Z = {Θ(z) = conj z}. Z is the zero set of the real-analytic
function |Θ(z)-conj z|^2, which is not identically 0 (conj z is not holomorphic on an open set). So Z is locally a finite union of points and analytic arcs. As ν(E ∩ Δ_2) > 0 and ν is comparable to length on E,
one arc meets E in positive length. By (I) ν is a multiple of length on a line, and by (L) γ has poles. Contradiction.
(If g'+b_0 vanishes to the right order at all zeros, the bound |u-b_0| <= C|C'|d follows from compactness: near a zero use the maximum principle for Θ - conj x on a circle of radius ~ d on which |C'| >= c/d.)

## Step 5: where I am stuck (level 2 request)
Known (plan with all main steps): K_γ lies on a ray, γ(ir+η) = b_0+O(r^{-ε}) on the axis orthogonal to it (after rotation), and u = b_0 at all zeros of C' of the maximal multiplicity M* in the blow-up family.
Missing: u = b_0 to the right order at the zeros of lower multiplicity when M* >= 2. The hermitian identity (J) contains infinitely many cells in which lower zeros nearly coincide; at the order r^{-2/(m+1)}, m < M*, I have no summable
majorant, and positivity in physical space (densities N_0, N_uu >= 0) only excludes poles of Θ of strength >= 1/2 (|w-w_0|^{-σ}, σ >= 1/2) and needs γ-b_0 small enough.

## Step 6: further attempts at the gap (all failed)
- Averages of (J) over r with positive kernels: a kernel with nonnegative transform needs low frequencies; it detects only poles of Θ with σ >= 1/2 (for example all simple zeros p with u(p) != b_0), and the terms k_1*N_u, k_1*k_1*N_0 on the
  other side contain the stronger singularities of N_0 at zeros of multiplicity >= 2, which I cannot bound at the points needed.
- Isolation of one critical value by r -> ∞ needs a bound for near coincidences C(q) ≈ C(p) in infinitely many small cells; such a bound is not available for an individual ν.
- Maximal functions over the blow-up family W: no rate for u - b_0 -> 0 when zeros coalesce to multiplicity M*.
- Laplace version (t = z/2, z = 2ir+λ, |λ| small): [γγ*N_0 - γ conj N_u - γ* N_u + N_uu](z) z^2/4 - N_0(z) is entire; I found no contradiction from the abscissa of convergence.
State at the end of level 1: Theorem Y NOT PROVED; Corollaries PROVED given Y. Level 2 requested.


# Level 2

Started: Tue Dec 29 10:45:51 PM PST 2026. Input: blind_inputs/n053_Y_level2_for_reader_1.md.

## Verdicts for the key statements (updated after every step)
| L1 | L2 | L3 | L4 | L5 | L6 | L7 | L8 | L9 | Theorem Y |
|---|---|---|---|---|---|---|---|---|---|
| PROVED | PROVED | PROVED | PROVED | PROVED | PROVED | PROVED | PROVED | PROVED | **PROVED** |

## L2.0 Conventions
ν AD-regular with unbounded support and constant densities of all orders, and *γ is supposed to be entire*. E = supp ν, X = ℂ∖E, δ(z) = dist(z,E), C = C_ν, u, g' = -u-conj(z)C' (holomorphic on X). Law, for closed curves b in X and all t:
(1) ∫_b e^{tC}(g'+γ(t))dz = 0  (from the exact law, because e^{tC}(tu dz-d conj z) = -te^{tC}g'dz-d(conj(z)e^{tC})).
**E is purely unrectifiable** (otherwise ν is a line by (I), and γ has poles by (L)); H^1(E∩B) < ∞ for discs B. By Besicovitch's projection theorem the projection {⟨n,z⟩ : z in E} is a null set for almost every direction n ("good n");
for good n almost every line {⟨n,z⟩ = c} misses E. With two good directions we get *parallelograms with boundary off E*, arbitrarily small ones around every point of E and arbitrarily large ones ("good parallelograms").
So E is totally disconnected, D∖E is connected for every Jordan domain D, and X is connected; E has no isolated points (ν has no atoms).
**The family 𝒦** of all weak limits of ν_{x,r}(A) = r^{-1}ν(x+rA), x in E, r > 0, is compact; its elements are AD-regular with the same constant, have constant densities of all orders and the same γ (sheet, proof of
Theorem H); so all statements above hold for them. If ν_k -> ν' in 𝒦, the supports converge locally in the Hausdorff sense and C'_{ν_k} -> C'_{ν'} locally uniformly on X' = ℂ∖supp ν'. C is invariant under these rescalings
up to additive constants. C is not constant on any disc in X (else it is constant on X, hence a.e., and ν = 0).
"Compactness argument" below: if a scale-invariant statement with a constant fails for constants 1/k (or k), take z_k in X_k, normalize δ(z_k) = 1, nearest point of the support 0, and pass to a limit ν' in 𝒦, z_k -> z', δ'(z') = 1.

## L1 — PROVED
**(L1η)** For every η in (0,1/4] there is c(η) > 0 with ∫_σ|C'||dz| >= c(η) for all z in X and all paths σ from z to {|w-z| = ηδ(z)}. Compactness argument: in the limit C'_{ν'} is not 0 on B(z',η), so |C'_{ν'}| >= m > 0 on some annulus
r_1 <= |w-z'| <= r_2, r_2 < η; for large k |C'_{ν_k}| >= m/2 there, and σ_k crosses a slightly thinner annulus around z_k: ∫ >= m(r_2-r_1)/4. Contradiction. With η = 1/4 this is L1, c_0 = c(1/4).
**Consequence.** Let σ start at z and have C-length ∫_σ|C'||dz| <= L. Let z_0 = z and let z_{k+1} be the first point of σ after z_k with |z_{k+1}-z_k| = δ(z_k)/4. Each step uses C-length >= c_0, so there are at most L/c_0 steps, and
(3/4)δ(z_k) <= δ(z_{k+1}) <= (5/4)δ(z_k). So σ stays in a compact subset of X that depends only on L and on a compact set containing z.
**Lifts.** Let w(x), x >= 0, be a segment or ray with |dw/dx| = 1, w(0) = C(z). Locally C is an open map (z -> z^k in suitable coordinates), so a lift can be continued from every point (at a zero of C' of order k-1 there are k choices). A lift on
[0,x_0) has C-length x_0, so it stays in a compact set K of X; its limit points for x -> x_0 satisfy C = w(x_0), they form a connected subset of the finite set K∩C^{-1}(w(x_0)), so the limit exists. Hence lifts exist for all x.  QED

## L2 — PROVED
Fix φ, p = Re(e^{iφ}C). An ascending line from z is a lift ℓ of C(z)+e^{-iφ}x, x >= 0; it exists by L1, and p(ℓ(x)) = p(z)+x.
**End.** p is bounded on compact subsets of X, so ℓ(x) leaves every compact subset of X for x -> ∞. The limit set of ℓ in the sphere is connected and contained in the totally disconnected set E∪{∞}: it is one point e(ℓ).
**(2) Barrier.** If D is a domain with ∂D compact, ∂D∩E = ∅, ℓ(x_0) in D and p(ℓ(x_0)) > max_{∂D} p, then ℓ(x) stays in D for x >= x_0 (p increases along ℓ), so e(ℓ) lies in (E∩D)∪{∞}, and in E∩D if D is bounded.
**Limits.** Let z_k -> z in X, ℓ_k ascending from z_k. By L1 the arcs ℓ_k([0,N]) lie in one compact subset of X, and by (L1η) they are equicontinuous (C-length < c(η) implies distance < ηδ). So a subsequence converges locally uniformly on [0,∞),
and the limit is an ascending line ℓ from z.
**(3) Ends are continuous:** if ℓ_k -> ℓ in this sense, then e(ℓ_k) -> e(ℓ). For e(ℓ) in E let D be a small good parallelogram around e(ℓ), for e(ℓ) = ∞ the outside of a large one. For some x_0, ℓ(x_0) in D and p(ℓ(x_0)) > max_{∂D}p; then the same
holds for ℓ_k(x_0), k large, and by (2) e(ℓ_k) lies in the closure of D (in the sphere).  QED

## L3 — PROVED (also for -p, for every φ and every element of 𝒦)
Let D be a bounded Jordan domain, A = E∩D not empty, ∂D∩E = ∅. A is compact, H^1(A) < ∞, A is purely unrectifiable; so A has analytic capacity 0 (Mattila-Melnikov-Verdera 1996 for AD-regular sets; G. David 1998) and is removable for
bounded holomorphic functions. If p <= m on D∖E, then f = exp(e^{iφ}C) is bounded and holomorphic on D∖A, hence extends to a holomorphic function f on D, f not identically 0. Its zeros lie in A and are finitely many. A is infinite, so there are a in A
with f(a) != 0 and a disc B around a on which f = e^{L}, L holomorphic. On the connected set B∖E the continuous function e^{iφ}C-L takes values in 2πiℤ, so it is constant. Hence C is equal almost everywhere on B to a holomorphic function,
πν = ∂̄C = 0 on B, against a in supp ν.  QED

## L4 — PROVED (ρ, a depend on φ and ν; the starting points are joined by a curve in X)
Compactness argument. Let the statement fail for z_k with ρ = a = k; normalize as in L2.0: ν_k -> ν', z_k -> z', |z_k| = δ_k(z_k) = 1. As X' is connected and C'_{ν_k} -> C'_{ν'} locally uniformly on X', p_k-p_k(z_k) -> p'-p'(z') locally uniformly on X'.
Take two disjoint good parallelograms D_1, D_2 for E' = supp ν' with D_i∩E' not empty. By L3 there are y_i in D_i∖E' with p'(y_i) > max_{∂D_i}p'. Join y_1 to y_2 by a curve σ in X'. For large k: σ and ∂D_i miss supp ν_k, p_k(y_i) > max_{∂D_i}p_k, and
p_k >= p_k(z_k)-a_0 on σ with a_0 independent of k; everything lies in B(z_k,ρ_0). By (2) ascending lines (for ν_k) from y_1, y_2 have ends in D_1 and D_2, which are different. For k > max(ρ_0,a_0) this is a contradiction.  QED

## L5 — PROVED (for every φ; "generic" is needed only later)
**Choice.** Let P̃ be a good parallelogram containing points of E, m̃ = max_{∂P̃}p. By L3 there are z_k in P̃∖E with p(z_k) -> ∞. Then δ(z_k) -> 0, and limit points of z_k lie in E∩P̃; so dist(z_k,∂P̃) is bounded below. Fix z = z_k with
B(z,ρδ(z)) ⊂ P̃ and p(z)-a > m̃. L4 gives y_1, y_2, a curve σ from y_1 to y_2 in B(z,ρδ(z))∖E with p >= p(z)-a > m̃ on σ, and ascending lines ℓ_1, ℓ_2 from y_1, y_2 with ends e_1 != e_2 in E∩P̃.
Choose a good n with ⟨n,e_1⟩ > ⟨n,e_2⟩ and a_0 between these numbers such that {⟨n,z⟩ = a_0} misses E. Let b be the boundary (counterclockwise) of the convex polygon P̃∩{⟨n,z⟩ > a_0}. Then b∩E = ∅, and
(4) a point e of E∩P̃ lies inside b if and only if ⟨n,e⟩ > a_0. So e_1 is inside and e_2 is outside of b. The point ∞ is outside.
A zero ζ of C' is called *mixed* if there are ascending lines from ζ with ends inside and with ends outside of b.
**A mixed ζ with p(ζ) > m̃ exists.** Let σ_in (σ_out) be the set of y in σ from which some ascending line has its end inside (outside) b. Both are closed: if y_k -> y, a subsequence of the lines converges to an ascending line from y (L2), and by (3)
its end is on the same side, since E inside b is open and closed in E∪{∞}. σ_in∪σ_out = σ, y_1 in σ_in, y_2 in σ_out, σ is connected; so some y in σ has ascending lines ℓ, ℓ' with ends inside and outside. Let x_* be the last x with ℓ = ℓ' on [0,x];
ζ = ℓ(x_*). Two different lifts start at ζ, so C'(ζ) = 0, and ζ is mixed, p(ζ) >= p(y) > m̃.
**The maximum is attained.** From a mixed ζ there is an ascending line that meets b. So p(ζ) <= max_b p, and ζ is joined to b by a path of C-length <= max_b p-p(ζ). By L1 the mixed ζ with p(ζ) >= const lie in a compact subset of X; they are finitely
many. So M_0 = max{p(ζ) : ζ mixed} exists, M_0 > m̃.
**Ends.** Let ζ be mixed, p(ζ) = M_0. If ζ were not in P̃, by (2) (applied to the outside of P̃) no ascending line from ζ would enter P̃. So ζ is in P̃, and by (2) all ends of ascending lines from ζ lie in E∩P̃.  QED

**Generic φ.** The set of critical values of C is countable. φ is called generic if for all critical values w != w' neither Re(e^{iφ}(w-w')) = 0 nor w-w' in ℝe^{-iφ}. All but countably many φ are generic. For generic φ: critical points of equal height
have the same critical value; an ascending or descending line that starts at a zero ζ of C' meets no other zero of C'. So, if C-C(ζ) has a zero of order k at ζ, there are exactly k ascending lines ℓ^1,...,ℓ^k from ζ (counterclockwise order, i mod k) and
k descending lines v^i, v^i between ℓ^i and ℓ^{i+1}; all of them are analytic for x > 0.

## L6 — PROVED for generic φ (and for every holomorphic 1-form η on X instead of dF)
Let ζ_1,...,ζ_J be the mixed zeros of height M_0, w_0 their common critical value, k_j, ℓ_j^i, v_j^i, e_j^i as above, ω(e) = 1 inside b, 0 outside, n_j^i = ω(e_j^{i+1})-ω(e_j^i); so Σ_i n_j^i = 0.
**Claim (5).** There is c in (0,1) such that for every holomorphic 1-form η on X, for t = re^{iφ}, r > 0:
∫_b e^{tC}η = e^{tw_0} Σ_{j,i} n_j^i ∫_{v_j^i([0,c])} e^{t(C-w_0)}η + O_η(e^{(M_0-c)r}); on v_j^i(x) one has e^{t(C-w_0)} = e^{-rx}.
**1. The curve.** Let N be a compact annular neighbourhood of b in X. As in L5 there are only finitely many zeros ζ of C' with p(ζ) >= M_0-1 from which an ascending line meets N. Choose c in (0,1) such that none of them has height in [M_0-c,M_0). Let 𝒵 be the
set of those with p(ζ) >= M_0-c, so p(ζ) >= M_0. By maximality of M_0, 𝒵 consists of ζ_1,...,ζ_J and of non-mixed zeros. Ascending lines from points of 𝒵 are pairwise disjoint after their starting points (φ generic). Let β in N be a smooth Jordan curve,
homotopic to b in N, counterclockwise, that avoids 𝒵 and crosses these lines transversally in finitely many points y_1,...,y_L; each y_l lies on exactly one of the lines. β and b have the same points of E inside.
**2. Pushing down.** For y in β let D(y) be the descending line from y down to the height M_0-c (a constant path if p(y) <= M_0-c). If y is none of the y_l, D(y) meets no zero of C' (such a zero would be in 𝒵, and y on an ascending line from it). So D(y) is
unique and depends continuously on y in β∖{y_l}. Let y_l^-, y_l^+ in β be close to y_l, before and after it. The homotopy along the paths D(y) shows that the arc of β from y_l^+ to y_{l+1}^- is homologous in X (same boundary) to
D(y_l^+)+λ_l-D(y_{l+1}^-) with a chain λ_l in {p <= M_0-c}.
**3. At y_l.** Let y_l be on ℓ^i = ℓ_ζ^i. In a coordinate ξ with C-C(ζ) = ξ^k one sees: if y -> y_l from the left of ℓ^i, D(y) tends uniformly to the path from y_l down ℓ^i to ζ and then down v^i; from the right: the same with v^{i-1}. So, if β crosses ℓ^i from right to
left, then -D(y_l^-)+[y_l^-,y_l^+]+D(y_l^+) is homologous to -v^{i-1}+v^i (from ζ down to the height M_0-c) plus a chain in {p <= M_0-c}; for a crossing from left to right the sign is opposite.
**4. Counting.** β has its inside on the left; so β crosses ℓ^i from right to left exactly where ℓ^i goes from the inside to the outside. The sum of the signs over the crossings on ℓ^i is ω_β(ζ)-ω(e^i), ω_β(ζ) = 1 if ζ is inside β, else 0. The total
contribution of ζ is Σ_i(ω_β(ζ)-ω(e^i))(v^i-v^{i-1}) = Σ_i(ω(e^{i+1})-ω(e^i))v^i. It is 0 for non-mixed ζ. So b is homologous in X to Σ_{j,i}n_j^i v_j^i([0,c])+λ, λ a fixed chain in {p <= M_0-c}. The form e^{tC}η is closed, |e^{tC}| = e^{rp}: this is (5).  QED

## L7 — PROVED (with b on the side ⟨n,z⟩ > a_0, as chosen above; for the other side the sign is +)
Let R(x) = Σ_{j,i}n_j^i ℓ_j^i(x), x > 0. R(x) -> R_∞ := Σ n_j^i e_j^i (all ends are finite by L5). As Σ_i n_j^i = 0, ⟨n,R_∞⟩ = Σ n_j^i(⟨n,e_j^i⟩-a_0). If n_j^i = 1, then e_j^i is outside, so by (4) ⟨n,e_j^i⟩ < a_0; if n_j^i = -1, e_j^i is inside,
⟨n,e_j^i⟩ > a_0. So every nonzero term is negative, and there are nonzero terms because ζ_j is mixed: ⟨n,R_∞⟩ < 0.  QED

## L8 — PROVED
**Expansions at w_0.** Near ζ_j let C-w_0 = ξ^{k_j}, z = ζ_j+h_j(ξ), h_j holomorphic, h_j(0) = 0. Put w = w_0+e^{-iφ}y, y = ϱe^{iϑ}, 0 <= ϑ <= π, and let z_j^i(y) be the branch of C^{-1} with ξ = ξ_j^i ϱ^{1/k_j}e^{iϑ/k_j}, where ξ_j^i is the k_j-th root of e^{-iφ} in the
direction of ℓ_j^i. Then z_j^i = ℓ_j^i(ϱ) for ϑ = 0 and z_j^i = v_j^i(ϱ) for ϑ = π. With k = lcm(k_1,...,k_J): Σ n_j^i z_j^i(y) = Σ_α a_α y^α for small |y|, α in (1/k)ℤ, α > 0 (the constant term is Σ_jζ_jΣ_i n_j^i = 0). For integers α the
coefficient is 0: (ξ_j^i)^{αk_j} = e^{-iφα} does not depend on i and Σ_i n_j^i = 0. So with 𝒜 = {α in (1/k)ℤ : α > 0, α not an integer}, for small x > 0
(6) R(x) = Σ_{α in 𝒜} a_α x^α,  Λ(x) := Σ n_j^i v_j^i(x) = Σ_{α in 𝒜} a_α e^{iπα}x^α.
In the same way, if g_j is the primitive of g' near ζ_j with g_j(ζ_j) = 0: B(x) := Σ n_j^i g_j(ℓ_j^i(x)) = Σ_𝒜 b_α x^α and G(x) := Σ n_j^i ∫_{v_j^i([0,x])}g'dz = Σ_𝒜 b_α e^{iπα}x^α.
**Growth.** R is real-analytic on (0,∞) (no zeros of C' on the ℓ_j^i, x > 0) and R(∞) != 0 by L7. So R is not identically 0 near 0; let α_0 be the least α with a_α != 0. By (5) with η = dz and Watson's lemma, for t = re^{iφ},
∫_b e^{tC}dz = e^{tw_0}(a_{α_0}e^{iπα_0}Γ(α_0+1)r^{-α_0}+o(r^{-α_0})), while |∫_b e^{tC}g'dz| <= K e^{M_0 r} by (5) with η = g'dz. (1) gives |γ(re^{iφ})| <= K'r^{α_0} for large r. This holds for every generic φ (b, α_0, K' depend on φ).
**γ is a polynomial.** γ is entire of exponential type by (J). Take five generic φ_1 < ... < φ_5 that divide the plane into sectors of opening < π/2+1/10. In each closed sector divide γ by (t-t_*)^N, t_* outside the sector, N large; the quotient is bounded
on the two sides and of exponential type, so it is bounded (Phragmén-Lindelöf, opening < π). Hence |γ(t)| = O(|t|^N) and γ is a polynomial.  QED

## L9 — PROVED (for almost every φ; "in the mean" = after averaging with a smooth weight)
**1. Condition (A).** *For almost every φ: for every zero ζ of C' and every ascending line ℓ from ζ with finite end, ∫_x^{x+1}|ℓ'(s)|ds -> 0 for x -> ∞.* Proof. Fix ζ (order k, C-C(ζ) = ξ^k) and one of the k sheets, i.e. a continuous choice of the starting ray for
0 < φ < 2π; ℓ_φ is the line for φ. On the open set S = {(x,φ) : no zero of C' on ℓ_φ((0,x])} the map w = C(ζ)+e^{-iφ}x -> Z(w) = ℓ_φ(x) is holomorphic, and injective because C(Z(w)) = w; for generic φ all x > 0 occur. As dA_w = x dx dφ and |∂_xℓ_φ| = |Z'(w)|,
the area formula gives ∬_{S, ℓ_φ(x) in B(0,m)}|ℓ_φ'(x)|^2 x dx dφ <= πm^2 for every m. So for almost every φ the inner integral is finite for all m. If the end of ℓ_φ is finite, ℓ_φ(x) in B(0,m) for some m and all x >= x_1, and
(∫_x^{x+1}|ℓ'|ds)^2 <= ∫_x^{x+1}|ℓ'|^2ds <= x^{-1}∫_x^∞|ℓ'|^2 s ds -> 0. There are countably many ζ and sheets.  QED(A)
**2. The identity.** Let φ be generic with (A), γ(t) = Σ_{m=0}^{M'}γ_m t^m. Take P̃, b, ζ_j, n_j^i, R, B, Λ, G as above for this φ. By (1) and (5) with η = g'dz and η = dz, for t = re^{iφ}:
∫_0^c e^{-rx}dG(x)+γ(re^{iφ})∫_0^c e^{-rx}dΛ(x) = O(r^{M'}e^{-cr}). Insert the expansions of G, Λ (Watson's lemma to all orders). The coefficient of r^{-β} vanishes for every β in (1/k)ℤ∖ℤ (put a_β = b_β = 0 for β <= 0):
b_βe^{iπβ}Γ(β+1)+Σ_m γ_m e^{imφ}a_{β+m}e^{iπ(β+m)}Γ(β+m+1) = 0. Divide by e^{iπβ}Γ(β+1) (finite and not 0, β is not an integer): b_β+Σ_mγ_m(-e^{iφ})^m a_{β+m}Γ(β+m+1)/Γ(β+1) = 0. As ∂_x^m x^{β+m} = x^βΓ(β+m+1)/Γ(β+1), this says
B(x)+Σ_mγ_m(-e^{iφ})^m R^{(m)}(x) = 0 for small x > 0. Differentiate; both sides are real-analytic on (0,∞), so for all x > 0
(7) Σ n_j^i g'(ℓ_j^i)(ℓ_j^i)' + Σ_mγ_m(-e^{iφ})^m R^{(m+1)} = 0.
From C(ℓ_j^i(x)) = w_0+e^{-iφ}x: C'(ℓ)ℓ' = e^{-iφ}, so g'(ℓ)ℓ' = -u(ℓ)ℓ'-conj(ℓ)C'(ℓ)ℓ' = -u(ℓ)ℓ'-e^{-iφ}conj(ℓ). The n_j^i are real, hence
(8) e^{-iφ} conj(R(x)) = -Σ n_j^i u(ℓ_j^i(x))(ℓ_j^i)'(x) + Σ_mγ_m(-e^{iφ})^m R^{(m+1)}(x), x > 0
(this is L9 multiplied by e^{-iφ}: d/dw = e^{iφ}d/dx on the ascending rays).
**3. Mean values.** Let ψ be smooth with support in (0,1), ∫ψ = 1. Multiply (8) by ψ(x-x_0) and integrate, x_0 -> ∞. Left: e^{-iφ}conj(R_∞) in the limit. First term on the right: at most A sup|ψ| Σ|n_j^i|∫_{x_0}^{x_0+1}|(ℓ_j^i)'|dx -> 0 by (U) and (A) (all ends
are finite, L5). The other terms: ∫ψ(x-x_0)R^{(m+1)}dx = (-1)^{m+1}∫ψ^{(m+1)}(x-x_0)(R(x)-R_∞)dx -> 0. So R_∞ = 0, against L7.  QED

# Conclusion
**Theorem Y — PROVED (level 2).** If γ were entire, L8 would make it a polynomial and L9 would give R_∞ = 0, a contradiction to L7. All multiplicities of the zeros of C' are included. (J) is used only for "exponential type", (I) and (L) only for "E purely unrectifiable".
**Corollary 1 and Corollary 2 — PROVED** (derivation from Theorem Y, (F), (G), (L) in 4.1 above).

# Remarks on the key statements (level 2)
- All nine statements are correct. Precisions: **L5** holds for every φ (generic φ is needed from L6 on). **L6** is proved above for all holomorphic 1-forms η in place of dF. The form with dF is
  enough for the application: (1) for t -> 0 gives ∫_b g'dz = -γ(0)∫_b dz = 0 for all closed b, so g'dz = dF with a single-valued holomorphic F on X. **L7**: the sign depends on the side of the line on which b lies; "< 0" is right for b on the side ⟨n,z⟩ > a_0. **L8**: κ depends on φ; this is enough.
  **L9**: "tends to 0 in the mean" is used in the form: averages with a fixed smooth weight on [x_0,x_0+1] tend to 0 for x_0 -> ∞.
- Order of the choices: φ (generic, with (A)); P̃; z, y_1, y_2, σ, e_1, e_2; n, a_0, b; M_0, ζ_j, w_0; N, c, 𝒵, β; then r -> ∞, and at the end x_0 -> ∞. No constant has to be uniform in φ.
- Comparison with level 1: the cancellation between several zeros with the same critical value, which stopped the level-1 plan, cannot be complete for the curve b of L5, because the continued sum R tends to R_∞ != 0. The hermitian identity (J), the
  constant b_0 and the multiplicity M* of the level-1 part are not used.
- Numerical test of formula (5), signs and integers n_j^i included (n053_Y_blind_1_code/saddle_check.py, C rational, poles in the role of E): a simple zero (k = 2) and a zero of C' of order 2 (k = 3); the ratio integral/saddle sum is
  1.0011+0.0011i for r = 160 and 1.0000 for r = 3000.
- Quoted theorems: Besicovitch's projection theorem; analytic capacity 0 of compact purely unrectifiable AD-regular sets (Mattila-Melnikov-Verdera 1996; David 1998); Watson's lemma; Phragmén-Lindelöf; facts (F), (G), (I), (J), (L), (U) of the input.

Finished: Tue Dec 29 10:54:25 PM PST 2026 (second reading of the Level 2 part done).
