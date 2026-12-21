# Hostile audit D — `constructor_D.md` (N196; tricosm and hexacosm, Lemma T, Lemma T*, Theorems A, B, B″, D, D′, D″, Corollaries C, C′, D‴, F)

Curated by Paata Ivanisvili

Version audited: `targets/fiid-matchings/constructor_D.md`, md5 0cbd27ecde87670ed28bcf9242951095, 886 lines (version
"2026-12-21, 3:27 AM PST"), and its code `targets/fiid-matchings/code_D/`.

Started 2026-12-21 03:38 AM PST (Pacific time).

## Status

COMPLETE (finished 2026-12-21 04:33 AM PST). No item is INVALID. Theorems A, B, B″, D, D′, D″, Lemma 6.1 and
Corollaries D‴, F: VALID. Corollaries C, C′: VALID WITH FIXES (wording; both known). Sheet text §8: VALID WITH FIXES.
Nine minor fixes, none touching a proof (list at the end). Novelty: NEW AS FAR AS WE CAN TELL for T, T*, A, B, B″, D,
D′, D″, D‴, F; C, C′ KNOWN. Version 2 (md5 ce9c4ec8919a5af7b5c3b4a60aa8a4db) CONFIRMED at 04:40 AM PST: all nine fixes
applied, nothing else changed (last section).

Files read: `targets/ROLES.md`, `constructor_D.md`, `code_D/*`, `problems/N196-*/problem.tex`, `AUDIT.md`. Not read (by
instruction): `blind_statements_D.md`, `blind_reconstruction_D.md`, `code_blind_D/`, `constructor_E.md`,
`targets/SEVENTH_PASS_CANDIDATES.md`. Third-party sources (CJMST arXiv:2009.06721, BKS arXiv:2106.01988, Weilacher
arXiv:2104.14646) were downloaded to `/tmp/audD` only.

## Item 1. Lemma T (§4.1–4.4)

**Verdict: VALID.** I read §4.1–4.4 line by line and redid every step. No gap found.

* *(H1), rung matchings.* R_π = {{g, ga} : χ(g) = π} is a perfect matching because χ(ga) = χ(g) + 1: each g lies in
  {g, ga} if χ(g) = π and in {ga⁻¹, g} otherwise. Columns are bi-infinite because Γ is torsion-free and the action is
  free. Left translation: L_k R_π = R_{π+χ(k)}; L_k maps a column system to a column system with the same D, ℓ
  (the word metric is left-invariant; switch types shift by χ(k), and (H2b) is required for both types). The orbit
  transport: φ_{φ_x(k)} = φ_x ∘ L_k (checked: φ_{k⁻¹x}(g) = (kg)⁻¹x). Hence the two rung matchings of an orbit do not
  depend on the base point, and relative parities χ(z) − χ(z′) are well defined (z = φ_x(g) determines g because the
  action is free).
* *δ < ∞.* Every orbit is infinite and connected (S generates Γ) and components of 𝒢[B] ⊆ components of 𝒢^{≤N}[B] are
  finite, so every orbit meets A.
* *Claim 1.* For z ~ z′ with δ ≤ R: d(α(z), α(z′)) ≤ R + 1 + R ≤ N, so all α(z), z ∈ K, lie in one component Q of
  𝒢^{≤N}[A] (here 𝒢^{≤N}[A] joins points of A at 𝒢-distance ≤ N, the CJMST F_N(A)), and K ⊆ B(Q, R) is finite. Correct;
  it needs N ≥ 2R + 1 (N = 2R + 2 is used).
* *Claim 2.* Correct, including the last sentence: along a geodesic z = z₀, …, z_k ∈ A with k = δ(z) one has
  δ(z_i) = k − i exactly, so z₀, …, z_{k−1} ∈ Buf and are connected to z inside Buf.
* *Claim 3* (c = D). (a) N at j gives max δ ≤ 2D at j and ≤ 2D + 1 at j ± 1, while F needs max δ ≥ R + 1 − D =
  3D + ℓ + 3. (b) A geodesic of length ≤ D from y(j) to y′(j) has δ ∈ [c + 1 − D, R − c + D] = [1, R], so it lies in Buf
  and joins y(j), y′(j) inside one buffer component; this is exactly where c ≥ D is needed. (c) y(j ± 1) has
  δ ∈ [c, R − c + 1] ⊆ [1, R] (needs c ≥ 1) and is adjacent to y(j) ∈ C. (d) follows from (c) by contraposition (the
  sheet's direct argument is also correct).
* *Claim 4.* α − 1, β + 1 ∈ D_C by 3(c) and are not M by maximality. With α − 1 N and β + 1 F:
  δ(y(α−1)) ≤ c + D, δ(y(β+1)) ≥ R + 1 − c − D, and δ is 1-Lipschitz along the column, so β − α + 1 ≥ R − 2c − 2D =
  ℓ + 2, i.e. [α+1, α+ℓ] ⊆ [α+1, β−1]. The constants are exactly what is needed; no slack is missing.
* *Phase assignment.* Along a maximal run J of D_C the assigned phase on κ can change only (i) between an N- and an
  F-position, which are never adjacent by Claim 3(a), or (ii) at the hole of a switched M-run: at α − 1 | α the phase is
  ph_lo on both sides (s ≥ α + 1), at β | β + 1 it is ph_hi (s ≤ β − 1). So on κ the assigned phase is constant except
  at the hole s (on κ′ at s′).
* *§4.4 items 1–7.* All correct. Item 2: with χ(y(s)) = π, the ph_lo-rung at s − 1 is {y(s−2), y(s−1)} and the
  ph_hi = R(π+1)-rung at s + 1 is {y(s+1), y(s+2)}; s ± 2 ∈ [α − 1, β + 1]. Item 4: δ(z) = 1 forces label N (not in an
  M-run), so the assigned phase is p = p_{K(C)} and z′ ∈ K(C) by Claim 2. Item 5: δ(z) ≥ R ≥ R + 1 − c forces F. Item 6:
  a point of Buf with δ = 1 is never a hole (holes have δ ≥ c + 1 ≥ 2). Item 7: symmetric. A rung never joins A to
  B_far (δ differs by ≥ R + 1 > 1). The hole edge y(s) ~ y′(s′) joins different columns, so it is never a rung.
* *Different buffer components use different pairings P_{b_C}.* Harmless: all holes of C lie in C, and points of C
  are matched by rules that read only C's own pairing.
* *Borel.* δ is Borel (countable union over words); the components of 𝒢[Y] for Borel Y are classes of a countable Borel
  equivalence relation, finite here, so the least point in a Borel linear order is a Borel function (CJMST §2, via
  Lusin–Novikov; [Kechris, Thm 12.16]). Given z, the partner is γ(z)·z with γ(z) ∈ S determined by a finite
  configuration (the components through z, their least points, the group elements g with z = φ_{b_C}(g), and δ on the
  finitely many points y(j), y′(j), j ∈ D_C); each configuration type is a Borel set and there are countably many. So M
  is Borel. *Radii are not uniformly bounded* (components are finite but of unbounded size); that is not needed for
  Borelness, and the sheet does not claim it. The only uniform quantities are D, ℓ, R, N, which control the labels.
* *Perfect matching of every orbit.* Every point gets exactly one partner, the partner is a 𝒢-neighbour (a rung via
  a^{±1} ∈ S or a switch edge), and items 1–7 give symmetry. So M is a perfect matching of 𝒢 on every orbit.

Cosmetic (no fix needed): §4.3 "(d) Say y(j) ∈ C and y(j+1) ∉ C" should say "by (c), an M-position j has j + 1 ∈ D_C";
the given argument covers the case y(j) ∈ C, and the case y′(j) ∈ C is identical.

## Item 2. Import I1 (§3.3)

**Verdict: VALID.** Checked against the arXiv text of CJMST (arXiv:2009.06721v3):

* CJMST §2.1: ρ_τ(x, y) = min{τ(1, g) : g·x = y} with τ the right-invariant word metric τ_A(g, h) = min{n : gh⁻¹ ∈ Aⁿ},
  A = S ∪ {1}. So ρ_τ(x, y) = min{|g|_S : g·x = y}, which is the graph distance of 𝒢 = 𝒢_S(X) (a path x, s₁x, s₂s₁x, …
  of length k reaches g·x with |g|_S ≤ k). Correct as stated.
* Definition 3.2 with Lemma 3.1(2′): asi(X, ρ) ≤ 1 iff for every r > 0 there are Borel U₀, U₁ covering X with
  F_r(U_i) *bounded*, i.e. every class has finite ρ-diameter (§2.2: "bounded" = every class of finite diameter;
  "uniformly bounded" = uniform bound). F_r(U) is the equivalence relation on U generated by pairs at distance ≤ r, so
  its classes are the components of 𝒢^{≤r}[U]. Finite diameter plus local finiteness gives finite classes. Replacing
  U₁ by U₁ ∖ U₀ only refines classes (a chain inside a subset is a chain inside the set). So for each N there is a Borel
  partition X = A ⊔ B with all components of 𝒢^{≤N}[A], 𝒢^{≤N}[B] finite. Correct.
* Theorem 6.4 (= Thm 1.3): "a countable group admitting a normal series where each quotient of consecutive terms is a
  finite group, an increasing union of finite characteristic subgroups, or a torsion-free abelian group with finite
  Q-rank, except the top quotient can be any group of uniform local polynomial volume-growth or Z₂ ≀ Z. Then for every
  free Borel action … asdim_B(G ↷ X) = asdim(G) < ∞." For Γ = Z² ⋊_ρ Z: Γ ⊳ Z² ⊳ 1, both normal in Γ, quotients Z (top;
  also torsion-free abelian of Q-rank 1) and Z². Hypotheses hold. (Also: Γ has polynomial growth, so the one-step
  series Γ ⊳ 1 works.) asdim_B(G ↷ X) is independent of the proper right-invariant metric (CJMST after Def. 3.2), so it
  is finite for ρ_{τ_S}.
* Theorem 4.8(a): "(X, ρ) Borel extended metric space with E_ρ countable. If asdim_B(X, ρ) < ∞ then asi(X, ρ) ≤ 1."
  E_ρ is the orbit equivalence relation, countable. Correct.
* The alternative FIID route (Weilacher's Theorem 6 = [CJMST/Conley–Miller]: conull invariant set with asi_B = 1 for
  hyperfinite graphs) is correctly described and unused.

## Item 3. §3: group law, (F1), (F2), the Cayley graph, the FIID reduction

**Verdict: VALID** (exact integer checks in `code_hostile_D/check_algebra.py`, see Item 9 below).

* Associativity of (v, n)(w, m) = (v + ρⁿw, n + m) and (y, k)⁻¹ = (−ρ^{−k}y, −k): checked. ρ_tri = [[0,−1],[1,−1]]
  (char. poly. λ² + λ + 1, order 3), ρ_hex = [[1,−1],[1,0]] (λ² − λ + 1, order 6). H₁(Γ) = Z ⊕ Z²/(ρ − I)Z² with
  |det(ρ − I)| = 3 (tricosm) and 1 (hexacosm): Z ⊕ Z/3 and Z, so χ = h mod 2 is the only non-trivial homomorphism to Z/2.
* (F1) g⁻¹(u, 0)g = (ρ^{−k}u, 0): checked symbolically and on random elements. (F2) Σ_{r<o} ρ^r = 0 because ρ − I is
  invertible over Q; (w, k)^o = (0, ko) when ρ^k has order o; t³ central (tricosm), t⁶ central and ρ³ = −I (hexacosm):
  checked.
* Directions d_n = ρⁿe₁: tricosm (1,0), (0,1), (−1,−1); hexacosm (1,0), (1,1), (0,1), (−1,0), (−1,−1), (0,−1). Correct.
  The line direction depends only on n mod 3 in both groups. The graph isomorphism (v, n) ↦ (v, −n) between the two
  Cayley graphs is also correct (unused).
* §3.2: φ_x(g) = g⁻¹·x is a graph isomorphism Cay(Γ, S) → orbit (edges {g, gs} ↦ {φ_x(g), s⁻¹φ_x(g)}); with
  (γ·ω)(g) = ω(γ⁻¹g) one has φ_{γω} = φ_ω ∘ L_{γ⁻¹}, hence Φ(γω) = L_γΦ(ω). Φ is Borel because M is Borel and
  ω ↦ g⁻¹·ω is Borel for each g. This is the definition of an FIID perfect matching in the sheet's precise restatement
  and in BKS §2 ("a measurable a.e. perfect matching of the Schreier graphing on the Bernoulli shift").

## Item 4. Theorems B and B″ (§6.1, §6.2)

**Verdict: VALID** (both). Exact checks: `check_algebra.py` (identities) and `check_switches.py` (D and ℓ by BFS).

* *Theorem B.* Each coset g⟨a⟩ has exactly one representative (v, n) with 0 ≤ n < |m| (h(ga^j) = h(g) + jm);
  (v, n)b = (v + ρⁿu, n) is again a representative; pairing along the bi-infinite orbits of v ↦ v + ρⁿu is a perfect
  matching of Γ/⟨a⟩ (a fixed choice inside Cay(Γ, S); no Borel choice is needed there). y′(j) = y(j)(ρ^{−jm}u, 0) by (F1)
  with h(a^j) = jm. For j ∈ 3Z, ρ^{−jm} = ±I (ρ³ = I, resp. ρ³ = −I), so y(j)b^{±1} = y′(j), and χ(y(j)) = n + j mod 2
  takes both values on two consecutive multiples of 3: ℓ = 6. On 24 random (a, b) (both groups) the computed ℓ is ≤ 6.
* *Theorem B″.* w_{p+q} = w_p + ρ^p w_q gives w_{m′} + ρ^{m′}w_{−m′} = w₀ = 0, so U = u − w_{m′}, and U = 0 iff
  b = a^{m′}; hence U ≠ 0 iff b ∉ ⟨a⟩. Family 1: a^o = t^o is central (F2). Family 2 (hexacosm), the identity
  ba^ib = a^{2m′+i} for i ≡ 3 − m′ (mod 6): I re-derived ba^ib = (u + ρ^{m′}w_i + ρ^{m′+i}u, 2m′+i) and
  a^{2m′+i} = (w_{m′} + ρ^{m′}w_i + ρ^{m′+i}w_{m′}, 2m′+i); the difference (I + ρ^{m′+i})(u − w_{m′}) vanishes because
  ρ^{m′+i} = ρ³ = −I. Exact check on 3000 random (w, u, m′): 0 failures. χ(y(2m′+i)) = χ(y′(i)) = i mod 2 = 1, so
  family 2 supplies type 1 and family 1 (j ∈ 6Z) type 0. ℓ = 6 + 2|m′| is correct, and in the hexacosm it is attained
  (computed ℓ = 6 + 2|m′| in all 11 random hexacosm cases; ℓ = 6 in the tricosm). Skew switches (s ≠ s′) are
  admissible in Lemma T: both positions lie in [α+1, α+ℓ] ⊆ [α+1, β−1], and §4.4 argues column by column.
* The examples of §6.2 are correct: t²e₁ = (d₂, 2), the hexacosm skew switches (v, 6k)–(v+d₂, 6k+2) and
  (v+d₂, 6k+3)–(v, 6k+5), and S = {t^{±1}, (e₁t)^{±1}, (t²)^{±1}} via a = e₁t (a² = ((I+ρ)e₁, 2) ≠ t²).

## Item 5. Corollaries C, C′ (§6.3)

**Verdict: VALID WITH FIXES** (one wording fix, Fix 2 below).

* BKS Theorem 1.4 (arXiv:2106.01988v2), second bullet: "if Γ is not isomorphic to Z ⋉ Δ for a finite normal subgroup Δ
  of odd order, then every bipartite Cayley graph of Γ admits a factor of iid perfect matching a.s." Its only hypotheses
  are: Γ finitely generated, and a bipartite Cayley graph (finite symmetric generating set). H = ⟨S_odd⟩ of finite index
  is generated by S_odd, χ|_H properly 2-colours Cay(H, S_odd), and H is virtually Z³ (one-ended), so it is not Z ⋉ Δ.
  Correct.
* Coset induction: with ω_g(h) := ω(gh) and (γ·ω)(g) = ω(γ⁻¹g), one has ω_{gh₀} = h₀⁻¹·ω_g, and H-equivariance of Φ_H
  gives the same matching of gH for every representative; (γ·ω)_{γg} = ω_g gives Γ-equivariance; the bad set is a
  countable union (over cosets) of null sets, since ω ↦ ω_g pushes the product measure to the product measure on
  [0,1]^H. The matching uses only S_odd-edges. Correct.
* Credit: C is BKS Theorem 1.4 itself; C′ is the standard coset lift (the same statement as Corollary 3 of
  constructor A, accepted in `AUDIT.md` as folklore level). The ledger tags both "[proved] by import" and does not call
  them new. Correct.
* **Fix 2** (§6.3, "Example covered only by C′", line 410): that S contains t^{±2}, so Corollary D‴ covers it too (with a
  Borel matching). Replace "covered only by C′" by "covered by C′ but not by B or B″ (Corollary D‴ below also covers it)".
  The rest of the example is correct (H = ⟨e₁t³, e₂t³, t³⟩ = Z² × 3Z, index 3; t³ is central in the tricosm).

## Item 6. Lemma 6.1, Lemma 6.2, Proposition 6.3, Lemma 6.4 (§6.4)

**Verdict: Lemma 6.1 VALID. Lemma 6.2 VALID. Proposition 6.3 VALID within its stated model; the two sentences that
draw conclusions from it are overstated: VALID WITH FIXES (Fixes 3, 4, 7). Lemma 6.4 VALID.**

* *Lemma 6.1.* Redone: S_odd ≠ ∅ (χ onto), so B fails iff (ii); C′ fails iff (iv); under (iv), an a ∈ S with
  h(a) = ±1 and S_even ⊆ ⟨a⟩ would give S ⊆ H = Γ, so B″ fails iff (iii). S_even = ∅ would give H = Γ. Correct.
  Cosmetic: the list starts at "(ii)" (there is no (i)).
* *Lemma 6.2.* Index-2 stabiliser = ker χ (χ is the only homomorphism onto Z/2: H₁ = Z ⊕ Z/3, resp. Z). If the partner a
  of 1 had χ(a) = 0, then L_aM = M would contain {a, a²}, forcing a² = 1. So χ(a) = 1 and M ⊇ R₀(a), hence M = R₀(a).
  Correct.
* *Proposition 6.3.* Redone: both holes have χ = π where p_lo = R_π (a hole for (R_π, R_{π+1}) has χ = π, §4.5); each
  column visit changes χ by m_j ≡ 1, so J is even; in case (A) the c-steps are c, c, (c⁻¹, c)*, c (Σε = 3), in case (B)
  the mirror image (Σε = −3); η_j = +1 iff the phase of class c_j is R_{π+j−1}; Δ = Σ m_jη_j f_{c_j} − (2Σε/3)e₁ with
  f₁ = (−1, 1), f₂ = (−2, −1); case (B) has directions (−β, −α) on classes (1, 2) and gives −(αM₂f₂ + βM₁f₁ − 2e₁);
  span_Z(f₁, f₂) = (I − ρ)Z² = {(x, y) : x + y ≡ 0 (mod 3)} ∌ 4e₁. Correct within the model.
* **Fix 3** (model wording, lines 453–454): the model says the path's "unmatched edges are c^{±1}-edges", but the proof
  (correctly) lets a column visit alternate rungs with unmatched a-edges. Replace by "whose matched edges are a-rungs …
  and whose unmatched edges are c^{±1}-edges between columns and a-edges inside a column".
* **Fix 4** (overstatement, line 487): "So two phases on a-columns do not suffice for the example." Proposition 6.3
  excludes only bridge gadgets with a fixed pairing of class-0 columns and zone-fixed bridge phases (§9 item 7 says so
  itself). Replace by "So, within the model of Proposition 6.3, two phases on a-columns do not suffice for the example."
  The same overstatement in §8 is Fix 7.
* *Lemma 6.4.* Redone: the neighbours of the ends of a run of a column in C lie in A ∪ B_far; ends with equal phases
  leave an even free count, unequal phases an odd one (parity check of the four cases); runs from A to B_far cross the
  level δ = R/2 an odd number of times; one-endedness plus separation makes U_A or U_B finite; the a-edges leaving
  V = U_A ∪ W (or U_B ∪ (C ∖ W)) are exactly the E level-crossing edges, and E is even because V is finite and the
  a-edges form disjoint bi-infinite paths. Correct. The ledger correctly leaves open whether every buffer component
  separates.

## Item 7. Lemma T* (§4.5) and Theorems D, D′, D″, Corollary D‴ (§6.5)

**Verdict: VALID** (all five). One cosmetic fix (Fix 9).

* *Lemma T\*, (i)–(iv).* Phases stay in φ_b(Φ) by left invariance and φ_{φ_x(k)} = φ_x ∘ L_k. Labels with min/max
  over y(j), y′(j), z^i(j): Claim 3(a) (N at j gives max δ ≤ 2D + 1 at j ± 1 < R + 1 − c), 3(b) (all these points have
  δ ∈ [c+1, R−c] at an M-position and pairwise geodesics stay in [1, R], so they all lie in C, including z^i(j)),
  and Claim 4 (β − α + 1 ≥ R − 2c − 2D = ℓ + 2) go through unchanged.
* *(v) well-definedness on passive columns.* A column is a bridge of at most one pair and appears once in its list
  ((H2\*)); the gadgets of different M-runs of a pair lie in the disjoint intervals [α+1, α+ℓ] of their runs, so on a
  bridge column they use disjoint position sets. Correct.
* *(vi) verification.* Bridge holes and defect interiors sit at M-positions, hence in C. A defect (t₁, t₂) has
  t₂ − t₁ odd, so its interior is perfectly matched by the other matching of β, and the b-rungs next to it are
  {t₁−2, t₁−1} and {t₂+1, t₂+2}: no b-rung meets a hole or a defect point, also for the other gadgets on β (same
  argument at each of them). A b-partner z′ ∉ C lies in A (then z′ ∈ K(C), phase p, and p|β = b) or in B_far (z′ ∈ L(C),
  q|β = b), so it is matched back; a rung cannot reach another buffer component. Conversely an A- or B_far-point whose
  partner z′ lies on a passive column of C has δ(z′) = 1 or ≥ R, so z′ is at an N- or F-position, never a hole or
  defect point. Correct, including rungs that leave C.
* *Theorems D, D′, D″.* I hand-checked every case: the edge rules ((E0), (E1), (O0), (O1); (E), (O) with
  η₀ = (h−1)/2, η₁ = (h+1)/2; (E_v), (O_v), their inverses, (B0), (B1)), the hole parities s ≡ π_ε(r_lo), the defect
  parities t₁ ≡ π, t₂ ≡ π + 1, that Δ = (I+ρ)w ≠ 0 (det(I+ρ) = 1 or 3), that Z² = V₀ ⊔ (V₀ + Δ) (⌊λ(v)/m₀⌋ and
  ⌊λ(v)/m₀⌋ + 1 have opposite parities), that v ↦ v + w (u ↦ u + ρw) is injective, that in D″ s′ ≡ p₀ (resp. p₁) for
  both parities of k_b, and that the bridges κ(v, 1−ε), κ(v+Δ, 1−ε), v ∈ V₀, run over the passive columns exactly once.
  All correct. An independent re-implementation from the text of §6.5 (not from `code_D`), `check_gadgets.py`, confirms
  all 12 ordered transitions for Theorem D and for 10 elements a (D′) and 8 pairs (a, b) (D″) in each group, and
  `torus_lemma_Tstar.py` runs the whole construction of Lemma T* with these gadgets on tori (Item 9).
* **Fix 9** (cosmetic, D″ case 4, lines 654–659): the letter u denotes both the column index (u ∈ V₀) and the position
  t + k_b. Rename the position (e.g. x₂ := t + k_b, x₂′ as u′).
* *Corollary D‴.* If some odd element has w ≠ 0, D′ applies; otherwise all odd elements are powers of t, ⟨t⟩ ≠ Γ forces
  an element with w ≠ 0, which is even, and D″ applies (h_b = 0 allowed). Correct; every S ∋ t^{±2} is covered.

## Item 8. Lemma F0, Corollary F and the hexacosm remark (§6.5)

**Verdict: VALID** (all three).

* ψ_u: (u,1)(v,0)(u,1)⁻¹ = (ρv, 0), so t ↦ (u,1), Z² fixed extends to an endomorphism; ψ_{−u} is its inverse;
  ψ_u(t²) = ((I+ρ)u, 2). det(I+ρ) = 1 (tricosm), 3 (hexacosm). Checked exactly (`check_algebra.py`).
* F0: 𝒢_{S₀}(α∘(φ×id)) = 𝒢_{φ(S₀)}(α) as graphs on X, and α∘(φ×id) is free and Borel. Correct. The FIID statement
  follows from the Borel one via §3.2.
* Remark: Z² = ker(Γ → H₁(Γ) = Z) is characteristic in the hexacosm, so every automorphism has the form (v,0) ↦ (Av,0),
  t ↦ (u, ±1). For t ↦ (u, −1): φ(t^{−2}) = (−ρ(I+ρ)u, 2) = ((I+ρ)(−ρu), 2). So the images of t^{±2} with t-exponent +2
  are exactly the (w, 2) with w ∈ (I+ρ)Z² = {(x, y) : x + y ≡ 0 (mod 3)}, both for t-preserving and t-inverting
  automorphisms. Checked by brute force over all automorphisms with |A_{ij}| ≤ 3 and u ∈ [−3, 3]²: 0 exceptions.
  e₁t² = (e₁, 2) is not an image. Correct.

## Item 9. Numerics (§7): rerun and independent checks

**Verdict: VALID as numerical evidence** (correctly tagged [numerical]; nothing in the proofs depends on it).

*Rerun of `code_D`* (one core, `nice -n 10`, log in `/tmp/audD/rerun/` only). All figures reproduce: `gadget_check.py`
12 ordered transitions, 0 bad (negative control 240); `gadget_check_general.py` 9 elements a per group, 0 bad (control
4320); `switch_torus.py 2` 4 instances, 0 bad; `switch_torus.py 1 structured` 2814 + 2196 switches, 0 bad (control
20040); `switch_general.py 2 both random` 4 instances, 0 bad (control 2016 in the structured mode); `switch_four_phase.py`
random `dprime` and `dsecond` (4 + 4 instances) and structured `dsecond` (2 instances, cases {2: 80, 3: 144, 4: 384}),
0 bad (controls 2208 and 2432).

*Independent checks* in `code_hostile_D/` (written from the text of `constructor_D.md`, not from `code_D`):

| script | what it checks | result |
|---|---|---|
| `check_algebra.py` | group law, (F1), (F2), directions, det(ρ−I), det(I+ρ), ψ_u, automorphisms vs. (I+ρ)Z², B″ family 1 and 2 identities (3000 random cases) | 0 bad |
| `check_switches.py` | D and ℓ (BFS word lengths in Γ) for Theorems A, B, B″ | A: D = 3, ℓ = 6 (both groups); B: ℓ ≤ 6 (24 cases); B″: ℓ ≤ 6 + 2\|m′\|, attained in the hexacosm (24 cases); 0 bad |
| `check_gadgets.py` | every gadget of Theorems D, D′ (10 elements a per group), D″ (8 pairs (a, b) per group), all 12 ordered transitions: symmetry, Cayley adjacency, hole and defect parities, active/passive columns, V₀ ⊔ (V₀+Δ), D, ℓ | 27,372 gadgets, 0 bad; Theorem D: D = 5, ℓ = 14 as stated; control (holes shifted by one): 185,048 bad |
| `torus_lemma_T.py` | the full construction of Lemma T (Rules (A), (Bfar), (Buf), labels, M-runs, least switch) on tori 24×24×282 and 24×24×450, transport by left translation, adversarial A (slab with pits of random depth, rough zone of islands, islands at separated heights); Theorem A and the Theorem B″ example S = {t^{±1}, (t²e₁)^{±1}}, both groups | 48 instances, 96 phase-changing buffer components, 16,058 switches (8,029 with N below, 8,029 with F below; 1,764 skew), 0 bad; control (least switch of the wrong type): 25,296 bad |
| `torus_lemma_Tstar.py` | the full construction of Lemma T* (§4.5 (i)–(v)) with the transition systems of Theorems D, D′, D″ (gadgets from `check_gadgets.py`): phases φ_{o_K}(P₀), transport by b_C, labels by min/max of δ over pair and bridge points, least gadget in [α+1, α+ℓ] (asserted to exist, with Claim 4 asserted), defect interiors and Rule (Buf) on passive columns; tori 12×12×H with H ≈ 14R·max\|h\|, the same adversarial shapes as above, P₀ = R^{(r₀)} with r₀ = seed mod 4 | 104 instances: Theorem D; D′ with a = e₁t³ (both groups), (2e₁−e₂)t⁻⁵ (tricosm), e₂t⁵ (hexacosm); D″ with (t³, e₁t²) (both groups), (t⁻⁵, e₂t⁴) (hexacosm). 420 phase-changing buffer components, 28,628 gadgets, both orientations; all four cases occur in each of the five main configurations; 0 bad. Control (holes shifted by one): 69,264 bad |
| `small_open_sets.py` | uncovered 4-element generating sets (item 11) | see item 11 |

*What the numerics show:* the literal rules of §4.3, the gadgets of §6.5 and the global assembly of Lemma T*, each
implemented twice independently, produce perfect matchings on finite tori for the sampled parameters, including both
orientations of M-runs, skew switches and all four cases of Theorems D, D′, D″, and the checkers detect planted
errors. *What they do not show:* anything about infinite orbits, Borelness or asi (on a finite torus the finiteness
hypothesis of Lemma T is vacuous); torus columns are cycles and torus distances are shorter than in Γ; all samples are
finite. Coverage caveat: in the random modes of `code_D` many instances contain no switch at
all (both hexacosm instances of `switch_torus.py 2`, one of `switch_general.py 2 both random`, two of four `dprime` and
three of four `dsecond` random instances), and the D″ cases are covered only in aggregate (the tricosm structured D″
instance has only case 4). In my reduced rerun of `switch_four_phase.py`, case 1 occurred only in a control instance;
the constructor's table in §7.4 reports case 1 in its larger runs, which I did not repeat, and my own
`torus_lemma_Tstar.py` covers all four cases. A trap worth recording in §7: K(C) and L(C) contain C, so o_K or o_L is
often b_C itself, and then the base pair of phases contains P₀; with a fixed P₀ my first T* runs never produced case 1.
Varying P₀ fixed this.

## Item 10. Novelty (§2)

**Verdict: Lemma T, Lemma T\*, Theorems A, B, B″, D, D′, D″ and Corollaries D‴, F: NEW AS FAR AS WE CAN TELL.
Corollaries C, C′: KNOWN (C is BKS Theorem 1.4; C′ is the standard coset lift, constructor A's Corollary 3).** The
method adapts Weilacher's asi-based scheme for edge colourings, which §1–§2 credit. One fix (Fix 1).

* **Fix 1** (§2, line 60). "Problem 4 asks for χ′_B = |S| beyond abelian groups." Weilacher's Problem 4 asks the
  opposite: "Is there a marked group (Γ, S) and a free Borel action a : Γ ↷ X satisfying the hypothesis of Theorem 1
  for which χ′_B(G(a, S)) = |S| + 1, and for which Γ is not a finite extension of Z?" (arXiv:2104.14646v2, §3.3). Replace
  the sentence by: "Problem 4 asks whether the bound |S| + 1 can be attained for a group that is not a finite extension
  of Z (by his Theorem 2 it is not attained for abelian groups). Showing χ′_B = |S| for our (Γ, S) would give |S|
  disjoint Borel perfect matchings; that is stronger than our question and open." The conclusion "It does not settle the
  target" stands.
* Searches (Dec 21, 2026, 03:55–04:15 AM PST; downloads in `/tmp/audD/lit` only):
  * Weilacher arXiv:2104.14646v2 (Theorems 1, 2, Problems 2–4 and the footnote on the bipartite case of Problem 3);
    BKS arXiv:2106.01988v2 (Theorem 1.4, Question 1.5); CJMST arXiv:2009.06721v3. Question 1.5 is still listed as open
    in a 2023 thesis ("Descriptive combinatorics and Ramsey theory", Question 6.1.1, amenable one-ended case).
  * Citers of BKS: an open citation index reports 28 today (the constructor listed 26 up to 2026-11-23); its shared query
    budget ran out before I could list them, so I listed the 15 citers known to a second citation index and read titles
    and abstracts:
    2612.10338, 2611.31136, 2610.13551, 2609.33890, 2602.05185, 2601.08983, 2512.18435, 2512.17071, 2501.17445,
    2308.14941, 2302.04727, 2301.03875, 2202.01412, 2112.10222, 1903.02987. None treats perfect matchings of
    non-bipartite Cayley graphs of amenable non-abelian groups (2602.05185 has a measurable Tutte condition under
    spectral hypotheses, not applicable to amenable graphs).
  * arXiv API, title/abstract search: "perfect matching(s)" AND Borel (13); "factor(s) of iid" AND matching (3);
    "asymptotic separation index" (4); "Cayley graph(s)" AND "perfect matching(s)" (15); "non-bipartite" AND matching AND
    (measurable OR Borel OR iid OR graphing) (50, by title); matching AND (polycyclic OR crystallographic OR Bieberbach OR
    "flat manifold") (50, unrelated); "perfect matching" AND ("polynomial growth" OR nilpotent OR "virtually abelian") (4);
    "perfect matching" AND "Schreier graph" (4); authors Weilacher (18), Sabok (29), Bowen (10), Thornton (12). Web
    searches for Borel / factor-of-iid perfect matchings of Cayley graphs of polycyclic, crystallographic or flat-manifold
    groups, 2024–2026.
  * Closest results found: Gao–Jackson–Krohne–Seward 2401.13866 (Borel perfect matchings for free Zⁿ-actions, standard
    generators); Weilacher Theorem 2 (abelian groups); Bowen–Poulin–Zomback 2210.14300 and Bowen–Weilacher 2112.10222
    (bipartite); Kästner–Lyons 2310.20047 (Baire measurable, non-amenable); Csóka–Lippner (FIID, non-amenable);
    Gao–Hu–Zou 2608.15422 (commuting functions); Bernshteyn–Bowen–Weilacher 2606.11558 (unbalanced bipartite);
    Bowen–Conley–Weilacher 2408.09597 (regular subgraphs, bipartite); Murray 2612.10338, 2501.07352 (two-ended;
    fractional). None covers a Cayley graph of the tricosm or hexacosm group.
* No direct shortcut: Cay(Γ, S) is not bipartite (every homomorphism Γ → Z/2 kills e₁, since H₁ = Z ⊕ Z/3, resp. Z;
  e.g. e₁·te₁t⁻¹·t²e₁t⁻² = 1 is a relator of odd length 7 in the tricosm), so BKS does not apply directly; its only
  left-invariant bipartite spanning subgraphs are the t-lines and the e₁-lines, which have no measurable perfect
  matching on the Bernoulli shift (a matching would give a non-constant t²- resp. e₁²-invariant function); Γ is not
  abelian, so Weilacher's Theorem 2 does not apply, and his Theorem 1 gives 5 colours, not a perfect matching.

## Item 11. Sheet text (§8)

**Verdict: VALID WITH FIXES** (Fixes 5–8). Every mathematical statement in §8 rests on a result verified above, but four
sentences are inaccurate or overstated.

* *Bullet 1* (Theorem A; "no longer the smallest open examples"): accurate.
* *Bullet 2* (status of all Cayley graphs): B and B″ (Borel), C′ and C (FIID only, via BKS Theorem 1.4 and the coset
  lift), Lemma 6.1, Theorem D, Corollary D‴ and Corollary F are stated accurately, and so is the conclusion that sheet
  item (4)(a) still cannot be extended to all ten closed flat 3-manifold groups. Two problems:
  * **Fix 5** ("the smallest example": ledger line 25, §8 line 846). |S| = 4 is the least possible size (Γ is
    torsion-free and not cyclic, so S has no involutions and at least two inverse pairs), but the Theorem D set is not
    the only 4-element set in the class of Lemma 6.1, and some 4-element sets are covered by none of the results.
    `small_open_sets.py` (generation certified exactly) finds 96 (tricosm) and 80 (hexacosm) ordered pairs (a, b),
    S = {a^{±1}, b^{±1}}, in the class of Lemma 6.1 and covered by neither D‴ nor F, with h(a) ∈ {±3, 5},
    h(b) ∈ {2, ±4, 6} and small translation parts. Examples, checked by hand:
    - tricosm S = {(e₁t³)^{±1}, (t⁴)^{±1}} (no element of t-exponent ±2): with a = e₁t³, b = t⁴,
      bab⁻¹a⁻¹ = (e₂ − e₁, 0), b²ab⁻²a⁻¹ = (−2e₁ − e₂, 0) span {x + y ≡ 0 (mod 3)}, a⁴b⁻³ = (4e₁, 0) lies outside it,
      and ba⁻¹ = (−e₂, 1); so S generates Γ. ⟨a⟩ ≅ Z has infinite index.
    - hexacosm S = {(e₁t³)^{±1}, (e₁t²)^{±1}} (e₁ ∉ (I+ρ)Z², so F does not apply): g := ba⁻¹ = (e₁+e₂, −1),
      g³ = (2e₁, −3), ag³ = (−e₁, 0), g(e₁,0)g⁻¹ = (−e₂, 0); so S generates Γ. a² = t⁶, so ⟨a⟩ has infinite index.
    Replace "the smallest example of Lemma 6.1" (line 25) by "a smallest example (|S| = 4) of Lemma 6.1", and "Its
    smallest example" (line 846) by "A smallest example (|S| = 4)". List the two sets above as open examples with
    |S| = 4; they are smaller than the 6-element examples of lines 852–853 and of O2.
  * **Fix 6** (lines 850–852). "For these two groups it remains open exactly for the generating sets of Lemma 6.1 not
    covered by Corollary F, together with whatever the sheet lists for the other eight groups." Sheet item (4)(a)
    already gives FIID perfect matchings for every Cayley graph of the other eight groups, so the last clause is wrong,
    and "open exactly" suggests more than is known. Replace by "For these two groups the results above leave exactly the
    generating sets of Lemma 6.1 not covered by Corollary F."
* *Bullet 3* ("Still open" entry).
  * **Fix 7** (line 855). "Proposition 6.3 records why two rung phases do not suffice" overstates Proposition 6.3 (as in
    Fix 4). Replace by "Proposition 6.3 shows that, for the example of Theorem D, two rung phases of e₁t³ with bridge
    gadgets of a fixed pairing and zone-fixed bridge phases (the model of §6.4) do not suffice". O2 should be called a
    sufficient missing lemma: it is one route, through Lemma T*.
* *Bullet 4* (method note).
  * **Fix 8** (lines 856–858). The note drops the hypothesis of Lemmas T and T* (Borel partitions with finite
    𝒢^{≤N}-components, i.e. asi ≤ 1), so as written it claims the tool for every group. After "is a general tool" insert
    "for groups all of whose free Borel actions have Borel asymptotic separation index ≤ 1 (for example polycyclic
    groups: CJMST Theorem 1.3 with their Lemma 2.1, and Theorem 4.8(a))".

**Sheet text I would accept** (replacing the four bullets of §8):

1. Item (4) and "Still open": for the tricosm and hexacosm groups with S = {t^{±1}, e₁^{±1}}, every free Borel action
   has a Borel perfect matching of its Schreier graph, so Cay(Γ, S) has an FIID perfect matching (Theorem A). These are
   no longer open examples.
2. Status of all Cayley graphs of these two groups. Borel perfect matchings for every free Borel action (hence FIID
   perfect matchings) whenever S contains: an element of odd t-exponent and a non-trivial translation (B); an element a
   of t-exponent ±1 and an even element outside ⟨a⟩ (B″); t^{±2} (Corollary D‴, from Theorems D′ and D″); in the
   tricosm, any element of t-exponent ±2, and in the hexacosm an element (w, 2) with w ∈ (I+ρ)Z² (Corollary F, by
   automorphisms). FIID perfect matchings (no Borel claim) whenever the odd elements of S generate a subgroup of finite
   index (C′: BKS Theorem 1.4 and the coset lift; C, all elements odd, is BKS Theorem 1.4). By Lemma 6.1, B, B″ and C′
   leave exactly the sets with no non-trivial translation, no element of t-exponent ±1, and odd elements generating a
   subgroup of infinite index. A smallest such set (|S| = 4), tricosm S = {(e₁t³)^{±1}, (t²)^{±1}}, is covered by
   Theorem D. Not covered by these results: the sets of Lemma 6.1 not covered by Corollary F, e.g. tricosm
   S = {(e₁t³)^{±1}, (t⁴)^{±1}} and hexacosm S = {(e₁t³)^{±1}, (e₁t²)^{±1}} (|S| = 4), and tricosm
   S = {(t³)^{±1}, (t⁴)^{±1}, (e₁t⁴)^{±1}}, hexacosm S = {(t³)^{±1}, (t⁴)^{±1}, (e₁t²)^{±1}}. So item (4)(a) still
   cannot be extended to all ten closed flat 3-manifold groups.
3. "Still open": these remaining generating sets. A sufficient missing lemma is O2 (§6.5): for some even c ∈ S, a finite
   left-invariant family of c-rung perfect matchings with transition systems (H2\*). Proposition 6.3 shows that two rung
   phases of e₁t³ with fixed-pairing bridge gadgets and zone-fixed bridge phases do not suffice for the example of
   Theorem D; Theorems D, D′, D″ show how four phases on t²-columns do.
4. Method: for groups all of whose free Borel actions have Borel asymptotic separation index ≤ 1 (e.g. polycyclic
   groups, CJMST), pairing the columns of a generator of infinite order and switching between finitely many
   left-invariant rung phases by bounded paired gadgets (Lemma T; Lemma T* with bridge columns) gives Borel perfect
   matchings, hence FIID ones. It adapts Weilacher's asi-based scheme for Borel edge colourings.
5. Credit: Lemmas T, T*, Theorems A, B, B″, D, D′, D″ and Corollaries D‴, F are new as far as we can tell; C is BKS
   Theorem 1.4, C′ is BKS Theorem 1.4 with the standard coset lift; the asi input is imported from CJMST.

## Overall verdicts

| result | verdict |
|---|---|
| Theorem A (S = {t^{±1}, e₁^{±1}}, both groups: Borel perfect matching for every free Borel action; FIID perfect matching) | **VALID** |
| Theorem B | **VALID** |
| Theorem B″ | **VALID** |
| Corollaries C, C′ | **VALID WITH FIXES** (Fix 2); both known (BKS Theorem 1.4; coset lift) and credited as such |
| Lemma 6.1 | **VALID** |
| Theorems D, D′, D″ | **VALID** (Fix 9 is cosmetic) |
| Corollary D‴ | **VALID** |
| Corollary F (with Lemma F0 and the hexacosm remark) | **VALID** |
| Lemma T, Lemma T\*, import I1, Lemma 6.2, Lemma 6.4 | **VALID** |
| Proposition 6.3 | **VALID within its stated model**; the conclusions drawn from it need Fixes 3, 4, 7 |
| §2 literature | **VALID WITH FIXES** (Fix 1) |
| Sheet text (§8) | **VALID WITH FIXES** (Fixes 5–8); the text I would accept is in Item 11 |

Novelty: Lemmas T, T\*, Theorems A, B, B″, D, D′, D″ and Corollaries D‴, F are NEW AS FAR AS WE CAN TELL; Corollaries
C, C′ are KNOWN (BKS Theorem 1.4, plus the coset lift for C′).

## Required fixes (all minor; none touches a proof)

1. §2, line 60 (Weilacher's Problem 4). Replace "Problem 4 asks for χ′_B = |S| beyond abelian groups. That would give
   |S| disjoint Borel perfect matchings, so it is strictly stronger than our question, and it is open." by "Problem 4
   asks whether the bound |S| + 1 can be attained for a group that is not a finite extension of Z (by his Theorem 2 it
   is not attained for abelian groups). Showing χ′_B = |S| for our (Γ, S) would give |S| disjoint Borel perfect
   matchings; that is stronger than our question and open."
2. §6.3, line 410. "Example covered only by C′" → "Example covered by C′ but not by B or B″ (Corollary D‴ below also
   covers it)".
3. §6.4, lines 453–454 (model of Proposition 6.3). "whose unmatched edges are c^{±1}-edges and whose matched edges are
   a-rungs" → "whose matched edges are a-rungs … and whose unmatched edges are c^{±1}-edges between columns and a-edges
   inside a column".
4. §6.4, line 487. "So two phases on a-columns do not suffice for the example." → "So, within the model of
   Proposition 6.3, two phases on a-columns do not suffice for the example."
5. Ledger line 25 and §8 line 846. "the smallest example" / "Its smallest example" → "a smallest example (|S| = 4)" /
   "A smallest example (|S| = 4)"; in §8 add the 4-element sets not covered by any result here, tricosm
   S = {(e₁t³)^{±1}, (t⁴)^{±1}} and hexacosm S = {(e₁t³)^{±1}, (e₁t²)^{±1}} (optionally also in O2).
6. §8, lines 850–852. Replace "it remains open exactly for the generating sets of Lemma 6.1 not covered by Corollary F,
   together with whatever the sheet lists for the other eight groups" by "the results above leave exactly the
   generating sets of Lemma 6.1 not covered by Corollary F" (sheet item (4)(a) already covers the other eight groups).
7. §8, line 855. "Proposition 6.3 records why two rung phases do not suffice" → "Proposition 6.3 shows that, for the
   example of Theorem D, two rung phases of e₁t³ with bridge gadgets of a fixed pairing and zone-fixed bridge phases
   (the model of §6.4) do not suffice"; call O2 "a sufficient missing lemma".
8. §8, lines 856–858. After "is a general tool" insert "for groups all of whose free Borel actions have Borel asymptotic
   separation index ≤ 1 (for example polycyclic groups: CJMST Theorem 1.3 with their Lemma 2.1, and Theorem 4.8(a))".
9. Cosmetic: §6.5, Theorem D″ case 4, lines 654–659. The letter u is both the column index (u ∈ V₀) and the position
   t + k_b; rename the position (e.g. x₂ := t + k_b, and x₂′ for u′).

Optional: the cosmetic notes in Items 1 and 6 (wording of Claim 3(d); the list of Lemma 6.1 starts at (ii)), and a remark
in §7 that many random torus instances contain no switch and that a fixed P₀ biases the cases that occur (Item 9).

## Confirmation of version 2

Checked 2026-12-21, 04:40 AM PST. Version 2 of `constructor_D.md`: md5 ce9c4ec8919a5af7b5c3b4a60aa8a4db, 895 lines
(commit 5491a72b), compared with version 1 (md5 0cbd27ecde87670ed28bcf9242951095, commit dbfffe6d) by `git diff` and a
word-level diff (34 insertions, 25 deletions).

**Verdict: CONFIRMED.** Fixes 1–9 are applied as specified, nothing else changed, and I accept the resulting §8 text.

* Fixes 1, 2, 4, 6, 7 and 8 use my replacement wording verbatim. Fix 1 rechecked against the paper: Weilacher's note
  under Problem 4 says that by Theorem 2 the answer is "No" for abelian Γ.
* Fix 3: the model now has matched edges = a-rungs of class-1 and class-2 columns and unmatched edges = c^{±1}-edges
  between columns and a-edges inside a column, which is what the (unchanged) proof of Proposition 6.3 uses.
* Fix 5: "a smallest example (|S| = 4)" in ledger row D and in §8; the two open 4-element sets are added in §8 and in
  O2 (§6.5).
* Fix 9: in Theorem D″ case 4 the positions u, u′ are renamed x₂, x₂′; definitions, edges and parities are unchanged.
* Nothing else: the word-level diff contains only these edits and a version note (lines 7–8) that lists them correctly.
  No statement, proof, constant, tag or numerical claim changed, and there is no new mathematics.
* §8 as a whole is accurate and not overclaimed. It keeps the constructor's arrangement rather than my Item 11 text,
  which is fine.
* Optional cosmetic: line 9 still says "This version: 2026-12-21, 3:27 AM PST", which contradicts the version 2 note.
