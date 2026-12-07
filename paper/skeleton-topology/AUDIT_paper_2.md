# Paper audit 2 — paper/skeleton-topology

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Version audited: `main.tex` md5 11120c1960adbe76502c982479e2b253 (971 lines), `main.pdf` md5 f76aa724740349c7c589cdb956309b3a (25 pp.).
Date: 2026-12-07.

Status of this file: IN PROGRESS (skeleton created at the start of the audit; sections are filled in as the audit proceeds).

## Summary
(pending)

## FINAL VERDICT
(pending)

## Detailed checks
(pending)

## Derivations beyond the verified list
The derivations in 2(a) and 2(b) below were written from the statements only (Definition 7.1, the statement of Lemma 7.2,
the statements of Lemmas 8.1, 8.2 and of Proposition 1.9 with the notation of the first paragraph of §8), before the paper's
proofs of these items were read. The comparison with the paper is added afterwards, in a separate paragraph.

### 2(a) Lemma 7.2 / Theorem 1.8(b) — own derivation
Setting: f ∈ 𝒫₁, s a loop saddle at a₀ with descending separatrices δ₁, δ₂, J = δ₁ ∪ δ₂ ∪ {s, a₀}, bulb Ω, Ω zero-free.

*Corner chart at the outlet a₀ (Lemma 7.2(a)).* Write ζ = z − a₀. Since a₀ is simple, L = f′/f = 1/ζ + h with h holomorphic
near a₀, so X = −∇U = −ζ/|ζ|² − conj(h) + z. The rescaled field Z = |ζ|² X = −ζ + |ζ|²(z − conj h) is real-analytic near a₀,
Z(a₀) = 0, DZ(a₀) = −I, and on a punctured neighbourhood its orbits are the gradient curves, with the same orientation (the
factor |ζ|² is positive). The eigenvalues (−1, −1) lie in the Poincaré domain and are non-resonant (−1 = −k has no solution
with k ≥ 2), so by Poincaré's theorem (or Hartman's C¹ linearisation in the plane) there is a diffeomorphism Ψ near a₀ with
Ψ(a₀) = 0, DΨ(a₀) = I, conjugating Z to −ζ. In the chart the gradient curves near a₀ are radii, and the disk D(0,ρ) is forward
invariant. Hence, for small ρ and N = Ψ⁻¹(D(0,ρ)): each δⱼ meets N in one terminal segment, mapped to a radius in a direction
eⱼ; e₁ ≠ e₂ because δ₁ ≠ δ₂ are distinct orbits; s ∉ N; so J ∩ N = Ψ⁻¹ of two radii. The two open sectors of
D(0,ρ) \ (two radii) are connected and disjoint from Ψ(J), and by (P2) at a point of δ₁ they lie on different sides of J.
So exactly one of them is Ψ(Ω ∩ N), of opening θ ∈ (0, 2π), and since DΨ(a₀) = I, its bounding directions are the arrival
directions of δ₁, δ₂. ∂Ω \ {a₀} = δ₁ ∪ {s} ∪ δ₂ is C^∞: away from s these are orbits of a smooth non-vanishing field, and
near s they form the local unstable manifold of a hyperbolic saddle of a real-analytic field, which is C^∞. So (Ω, a₀) ∈ 𝒟.
(The "trapping disc" point is contained in this: an orbit entering Ψ⁻¹(D(0,ρ)) stays there and terminates at a₀, so each
δⱼ crosses ∂N once.)

*Boundary value problem (Lemma 7.2(b)).* U is real-analytic on C \ 𝒵_f ⊃ Ω̄ \ {a₀} (Ω contains no zero, and the only zero on
J is a₀); ΔU = 2π Σ δ_a − 2 = −2 in Ω; on δⱼ the field ∇U is tangent, so ∂ₙU = 0, and ∇U(s) = 0; and
U − log|z − a₀| = log|f(z)/(z − a₀)| − |z|²/2 is real-analytic near a₀ (this is the "harmonic extension" point: the
singular part is exactly log|z − a₀|, no other term). So V = U|_Ω ∈ C²(Ω) ∩ C¹(Ω̄ \ {a₀}) satisfies (7.1).

*Area (Lemma 7.2(c)).* Green on Ω_ε = Ω \ D̄(a₀, ε): −2|Ω_ε| = ∫_{∂Ω_ε} ∂ₙU. On J \ D(a₀,ε) the integrand is 0. For small ε,
J crosses ∂D(a₀,ε) exactly twice (in the chart, |z − a₀| is strictly monotone along each terminal radius) and Ω ∩ ∂D(a₀,ε)
is one arc of length (θ + o(1))ε (the image of the circle in the chart has strictly increasing argument because
DΨ = I + o(1)); there the outward normal of Ω_ε is −(z − a₀)/ε and ∂ₙU = −1/ε + O(1). So −2|Ω_ε| = −θ + o(1) and
|Ω| = θ/2.

*Critical point (Lemma 7.2(d)).* This is Proposition 3.3 (= Theorem 1.8(a)); a vertex of degree one is a local maximum.

*Theorem 1.8(b).* Let f ∈ 𝒫₁ have a vertex m of degree one. By Theorem 1.4(c), the edge at m is e_s for a loop saddle s at
some a₀, m ∈ Ω (the bulb), and Ω has no zero. By (a), (b), (Ω, a₀) ∈ 𝒟 and V = U|_Ω solves (7.1), and V has the critical
point m ∈ Ω. So (Ω, a₀) does not have (H). Contrapositive: if every pair in 𝒟 has (H), no f ∈ 𝒫₁ has a vertex of degree
one, and 𝒫₁ contains a Borel set of full measure (Lemma 2.2). Only (a), (b) and Theorem 1.4(c) are needed; (c), (d) are not.

*On "the Melnikov sign".* The forward implication needs no perturbation argument at all: the counterexample to (H) is the bulb
itself. A Melnikov-type sign computation would be needed only for the converse (from a pair in 𝒟 violating (H) to a loop
saddle with a zero-free bulb with positive probability), which the paper does not claim (Remark 7.3(iv)).

Own verdict before comparison: the statements of Lemma 7.2 and Theorem 1.8(b) are true, with the proof above.

*Comparison with the paper (read afterwards, ll. 706–726).* The paper's proof is the same as mine: Y = |z − a₀|²X, Poincaré's
theorem [Arn88, Ch. 5] for the non-resonant node with linear part −I, D Ψ(a₀) = I, (P2) to select the sector; (b) and (c) as
above; Theorem 1.8(b) by exactly the contrapositive above. No Melnikov argument is used or needed. One small gap in the text:
the remark after Definition 7.1 (l. 693) derives "D ∩ ∂D(a₀,ε) is an arc of length (θ+o(1))ε, D ∩ D(a₀,ε) is connected" from
Ψ(z) = z − a₀ + o(|z − a₀|) alone; that C⁰ statement does not exclude the image of a small circle crossing a bounding ray
several times. It is the C¹ information DΨ(z) = I + o(1) (available, Ψ is C¹ with DΨ(a₀) = I; for the bulb even real-analytic)
that makes the argument of Ψ strictly monotone along small circles. Lemma 7.2(c) and Proposition 7.6 (Step "D ∩ D(a₀,r)
connected") rely on this remark, so the one-word fix is required (see Required changes, R1). The conclusions are unaffected.

**Verdict item 2 (Lemma 7.2, Theorem 1.8(b)): VALID** (with the wording fix R1).

### 2(b) Lemmas 8.1, 8.2 / Proposition 1.9 — own derivation
Setting: f ∈ 𝒫₁, m a vertex, darts at m cyclically ordered on ∂V_η, r_b the number of sectors of the basin b at m,
deg(m) − M(m) = Σ_{r_b ≥ 1} (r_b − 1), gaps of b as defined in §8, G(e) for a loop e at m as defined in §8.

*Local picture of a loop.* Let e = e_s be a loop at m with darts d₁, d₂, C = ē. Inside V_η, K ∩ V_η is m together with the
darts, and an ascending curve that enters V_η stays there, so e ∩ V_η = d₁ ∪ d₂ and C ∩ V_η = d₁ ∪ {m} ∪ d₂, a cross-cut of
the Jordan domain V_η. So V_η \ C has two components; each lies inside or outside C, and by (P2) at a point of d₁ they lie
on different sides. Hence the darts other than d₁, d₂ split into a block x₁, …, x_p (inside C) and a block y₁, …, y_q
(outside C), with cyclic order d₁, x₁, …, x_p, d₂, y₁, …, y_q, and G(e) = {d₁, x₁, …, x_p, d₂}.

*Lemma 8.1(a).* If every dart at m lay in E, then m also has a neighbourhood W (namely V_η) with W ∩ K ⊂ E, so K ∩ E would be
open in K; it is closed (E compact) and contains m, so K ∩ E = K by connectedness (Theorem 1.4(a)). Then K ⊂ E is compact,
and by local finiteness K would have finitely many edges, contradicting Theorem 1.4(a). ✔

*Consequence: q ≥ 1.* Take E = closed disk bounded by C. Points of E \ C are interior points of E; points of C \ {m} = e are
interior points of an edge, where K coincides locally with e ⊂ E. If q = 0 every dart would lie in E. So q ≥ 1.

*Lemma 8.1(b).* Let b = B(a_out(e)). By (F4) the sectors outside C adjacent to d₁ and d₂, i.e. (y_q, d₁) and (d₂, y₁), lie in b.
The sectors (d₁, x₁), …, (x_p, d₂) (or (d₁, d₂) if p = 0) lie in the inner component of V_η \ C; b is connected, disjoint from
C ⊂ K and contains a_out outside C, so b lies outside C and contains none of them. So G(e) is a maximal block of consecutive
darts not separated by a sector of b, i.e. a gap of b. ✔ (With q ≥ 1 the two bounding b-sectors are distinct.)

*Lemma 8.1(c).* G(e) is a proper block (q ≥ 1) with at least two darts, so its two end darts are well defined, and they are
the darts of e. If G(e) = G(e′), the end darts coincide, so e and e′ share a dart, so e = e′. ✔

*Lemma 8.2.* Let ℒ_b be the set of loops e at m with B(a_out(e)) = b. By 8.1(b), (c), e ↦ G(e) is an injection of ℒ_b into
the r_b gaps of b. If it were onto, every dart would lie in some G(e), e ∈ ℒ_b, hence in E = ∪_{e∈ℒ_b} (closed disk of C(e)).
E is compact, contains m, and every point of (K ∩ E) \ {m} has a neighbourhood W with W ∩ K ⊂ E (interior points of some disk;
or interior points of some loop e, where K = e locally). This contradicts 8.1(a). So |ℒ_b| ≤ r_b − 1 (trivial if ℒ_b = ∅).
Each loop e lies in ℒ_b for exactly one b, and that b has r_b ≥ 1 by (F4); summing, ℓ(m) ≤ Σ_{r_b ≥ 1}(r_b − 1) = deg(m) − M(m). ✔

*Proposition 1.9, first claim.* Let deg(v) = 3 and let B₁ ≠ B₂ be basins with v ∈ ∂Bᵢ and ∂Bᵢ the union of exactly two closed
edges. ∂Bᵢ is connected (Theorem 1.4(a)) and has the bounded face Bᵢ, so by (P4) it contains a cycle. Connected plane
multigraphs with two edges and a cycle: (A) a bigon, two edges joining distinct vertices u, w; (B) a loop at u and an edge
uw; (C) two loops at u. In (C) Bᵢ must be the region between nested loops, and v = u carries two loops: deg(v) ≥ 4, excluded.
In (B), ∂Bᵢ contains the pendant edge only if it lies inside the loop and Bᵢ = (inside of the loop) \ (edge); if v = w, then
every edge at w lies inside the loop and is disjoint from the basin Bᵢ, so deg(w) = 1, excluded; if v = u, the third dart at
v lies inside the loop, contradicting the consequence q ≥ 1 above (equivalently the proof of Theorem 1.4(d)), excluded.
So both ∂Bᵢ are bigons with vertices v and mᵢ ≠ v, and each consists of two of the three edges at v. Two 2-subsets of a
3-set meet, so m₁ = m₂ =: m; they are different subsets, since a Jordan curve has one bounded face and B₁ ≠ B₂. So all three
edges α, β, γ at v join v to m. ✔

*Proposition 1.9, second claim.* Θ₀ = ᾱ ∪ β̄ ∪ γ̄ is a theta graph; by Euler it has 3 faces, two bounded. B₁, B₂ are connected,
disjoint from Θ₀ with boundary in Θ₀, so they are its bounded faces; label so that ∂B₁ = ᾱ ∪ β̄, ∂B₂ = β̄ ∪ γ̄, and let O be
the unbounded face. At v the third sector, adjacent to α and γ, lies in O, in a basin b₀ ≠ B₁, B₂. The basin on a fixed side
of an edge is constant along the edge (it is B(a₁(s)) or B(a₂(s))), so at m the sectors on the O-side of α and of γ lie in b₀.
B₁, B₂ contain no darts, so at m the cyclic order is α, β, γ, x₁, …, x_k with sectors (α,β) ⊂ B₁, (β,γ) ⊂ B₂, and the x's
on the O-side. k ≥ 1: otherwise every point of Θ₀ has a neighbourhood W in which W ∩ K ⊂ Θ₀, so Θ₀ = K (connected), but K has
infinitely many edges. Hence (γ, x₁) and (x_k, α) are two distinct sectors of b₀, and G* = {α, β, γ} is a gap of b₀.
G* contains no dart of a loop, so G* ∉ {G(e) : e ∈ ℒ_{b₀}}. If every other gap of b₀ were some G(e), e ∈ ℒ_{b₀}, then every
dart would lie in E′ = E ∪ (closed disk bounded by ᾱ ∪ γ̄), with E as in Lemma 8.2; E′ satisfies the hypothesis of 8.1(a)
(near v, K is the union of the three darts of α, β, γ; near interior points of the edges K is the edge; the open disk bounded
by ᾱ ∪ γ̄ is B₁ ∪ B₂ ∪ β, open). Contradiction with 8.1(a). So |ℒ_{b₀}| ≤ r_{b₀} − 2, and summing as in Lemma 8.2,
ℓ(m) ≤ deg(m) − M(m) − 1. ✔

*Consequence for Θ.* In an occurrence of Θ the vertex v is interior, so deg(v) = 3 (Lemma 4.1), and the two bigon faces are
basins bounded by exactly two edges of K (a marked face of a patch is bounded by the same edges in the patch as in K). So
deg(m) − M(m) > ℓ(m) at the vertex m joined to v, which an affirmative answer to [Iva1, Question 12.4] excludes. Θ is admissible
((T1) clear; the marked face between the outer triangle and the theta is simply connected, because the closed theta disk meets
the triangle only at m) and has no cut edge. ✔

Own verdict before comparison: Lemmas 8.1, 8.2 and Proposition 1.9 are true, with the proofs above.

*Comparison with the paper (read afterwards, ll. 814–846).* Same skeleton, with three cosmetic differences, all correct:
(a) the paper proves 8.1(a) by a last-exit argument along a path in K from a point outside E to m (K is connected and
locally finite, hence path-connected; t* = sup{t : γ(t) ∉ E}; γ(t*) = m by the hypothesis on E; then γ(tₙ) lies on a dart not
in E) — equivalent to my clopen argument; (b) 8.1(c) by nesting (e′ ⊂ int C(e) gives int C(e′) ⊂ int C(e), and the darts of e
would lie inside C(e)) instead of my "end darts of a proper block" argument; (c) in Proposition 1.9 the loop at v is excluded
by an Euler count (∂B(a_out) = C ∪ ē′ would have only the faces int C and the unbounded face, so the basin would be unbounded)
instead of my case analysis of two-edge graphs, and the bigon structure then follows directly because e₁, e₂, e₃ are not loops.
The extra gap at m is found exactly as in my derivation (G₀ = {d₁′, d₂′, d₃′}, E = D₀ ∪ closed loop disks, Lemma 8.1(a)), and
the step "some dart of m lies in Ψ" (so S₁ ≠ S₃) is the same as my "k ≥ 1". I checked every step of the written proofs:
(F3) gives V_η ∩ C(e) = d ∪ d′ ∪ {m}; the face of K on a fixed side of an edge is constant along the edge (§2.4); the gap
count r_{Φ₃} ≥ |ℒ| + 2 uses that G₀, the G(e) (pairwise distinct by 8.1(c)) and the gap of the dart outside E are distinct.
The admissibility of Θ (l. 845) is asserted without proof; it is immediate (see my derivation) — optional suggestion O3.
Remark after Lemma 8.2 (l. 830): equality deg − M = ℓ ⇔ |ℒ_b| = r_b − 1 for every b with r_b ≥ 1 — correct.

**Verdict item 5 (Lemmas 8.1, 8.2, Proposition 1.9): VALID.**
### Item 4: Proposition 7.6 / Theorem 1.8(c) — hostile line-by-line check (ll. 776–796)
Statement: (D, a₀) ∈ 𝒟, V solves (7.1), p ∈ D critical ⇒ ⟨y − p, n(y)⟩ < 0 for some y ∈ ∂D \ {a₀}.

- φ = V − V(p) + ½|z − p|²: Δφ = −2 + 2 = 0 ✔; φ ∈ C¹(D̄ \ {a₀}) ✔; φ(p) = 0, ∇φ(p) = ∇V(p) = 0 ✔; φ = log|z − a₀| + O(1) → −∞
  at a₀ ✔; ∂ₙφ = ∂ₙV + ⟨y − p, n⟩ = ⟨y − p, n⟩ ✔; so φ is a non-constant harmonic function on the Jordan domain D.
- Near p: φ = Re F, F(p) = 0, F′(p) = 0 (since ∇φ(p) = 0), F ≢ const, so F = c(z − p)^k(1 + O(z − p)), k ≥ 2; in the conformal
  coordinate ζ with F = ζ^k, {φ ≠ 0} is 2k ≥ 4 alternating sectors ✔ (there are k ≥ 2 negative sectors, used in Step 1).
- N₀ ⊃ D ∩ D(a₀, r) (connected for small r — this is the remark after Definition 7.1, see R1; φ < 0 there since φ → −∞) ✔;
  any other negative component misses D(a₀, r), so its closure misses a₀ ✔.
- Step 1: radial segments ρ₁ ⊂ S₁, ρ₂ ⊂ S₂ from p, an injective polygonal arc γ ⊂ N₀ from x₁ to x₂ (N₀ is open and connected;
  p ∉ N₀ since φ(p) = 0). Taking the last visit t₁ of γ to ρ₁ and the first visit t₂ > t₁ to ρ₂ gives a Jordan curve
  Z = [p, γ(t₁)] ∪ γ[t₁, t₂] ∪ [γ(t₂), p] ⊂ D with φ < 0 on Z \ {p} ✔. Choosing the small disk at p of radius less than
  dist(p, γ) (implicit in the text, harmless), the two parts of the disk minus the two segments are connected, disjoint from Z,
  each contains a positive sector (signs alternate, S₁ ≠ S₂) and by (P2) at a smooth point of ρ₁ they lie in different
  components of C \ Z ✔. The positive component B containing the inner positive sector is disjoint from Z, hence inside Z,
  and int Z ⊂ D because C \ D is connected, unbounded and disjoint from Z ✔. B̄ ⊂ D compact, φ = 0 on ∂B, φ > 0 in B: the
  maximum over B̄ is attained in B, contradicting the strong maximum principle ✔.
- Step 2: a negative component N ≠ N₀ containing a negative sector at p; N̄ ⊂ D̄ \ {a₀} compact, p ∈ ∂N ✔. The minimum point y
  of φ on N̄ (φ(y) < 0) is not in N (strong minimum principle, φ(p) = 0 on ∂N), not in D \ N (φ = 0 on ∂N ∩ D), so
  y ∈ ∂D \ {a₀} ✔. D ∩ D(y, r) is connected (∂D smooth at y), negative, meets N, so lies in N; φ > φ(y) in N ✔. Interior ball
  condition at y from the C^∞ boundary ✔; ∂ₙφ(y) exists since φ ∈ C¹ up to ∂D near y ✔. Hopf [GT01, Lemma 3.4] (L = Δ,
  c = 0, u = −φ, u(y) > u in N, interior sphere) gives ∂ₙ(−φ)(y) > 0, i.e. ⟨y − p, n(y)⟩ < 0 ✔ (the outer normal of N at y is
  n(y) because N = D near y).
- Star-shaped ⇒ ⟨y − p, n(y)⟩ ≥ 0: if negative, y − p points strictly into D at the C¹ boundary point y, so y + t(y − p) ∈ D for
  small t > 0, and the segment [p, y + t(y − p)] ⊂ D would contain y ∉ D ✔. Convex ⇒ star-shaped about every point ✔.
- Theorem 1.8(c) (l. 795): Lemma 7.2(a), (b) put (Ω, a₀) in 𝒟 with V = U ✔; Lemma 7.2(d) gives a critical point, so Ω is not
  convex ✔; "the distance to a₀ is not nonincreasing along both separatrices" is Corollary 7.5(a) with c = a₀, i.e. it comes
  from Proposition 7.4, not from 7.6 ✔. I also checked Proposition 7.4 and Corollary 7.5 (item 3 of STATUS, not assigned to me):
  ΔΠ_q = −4 Re q′ ✔; Π_q ≥ 0 on δ₁ ∪ δ₂, Π_q(s) = 0, Π_q bounded below at a₀ (→ +∞ in the second case of (3), by compactness
  of Ā and the direction statement of the remark after Definition 7.1) ✔; the ε log(|z − a₀|/R) device and the minimum
  principle give Π_q ≥ 0 ✔; Π_q(p) = 0 and the strong minimum principle force Re q′ ≡ 0, q = iκz + d ✔; real-analyticity on the
  connected set C \ 𝒵_f, discreteness of 𝒵_f and a₀ ∈ 𝒵_f force rotations about a₀, contradicting nondegeneracy at p ≠ a₀ ✔.
  The final sentence (θ ≥ π allows only c = a₀ and no d) ✔. Item 3: VALID.
- Attribution: the Neumann-convexity remark and the "variant of the proof of [Hat25, Proposition 1.5]" credit (l. 780) are
  appropriate; I could not open [Hat25] here to confirm the numbering (see §4 below).
- Special case check: the disk of Remark 7.3(ii) is convex, so has (H); indeed ∇V₀ = 0 ⇔ (t − 2)(t² − 1) = 0 for z = t a₀,
  giving only −a₀ ∈ ∂D and 2a₀ ∉ D̄ — consistent.

I found no error. **Verdict item 4 (Proposition 7.6, Theorem 1.8(c)): VALID.**

## Required changes
(pending)

## Optional suggestions
(pending)
