# Hostile audit J (tenth pass) — reflectionless-products (N060): constructor_J.md

Curated by Paata Ivanisvili

Audited version: `constructor_J.md`, version 2, md5 b1d23aa0799102b6bb94d8327c591ea1 (checked at the start of the audit);
code `code_J/`. Context read: `ROLES.md`, `NOTE.md`, `AUDIT.md` (all passes), `constructor_I.md`, `constructor_H.md`,
`audit_hostile.md` (first pass, §3 and §9), the paper `paper/reflectionless-products/main.tex` (version 7): §1.2
(definitions of ℓ_ν, k-reflectionless, admissible, (H1)), Lemma local, Lemma periodic, Corollary periodic, Remark dilation,
Theorem D and Remark global, §1.10 and Section 14 (Proposition WI, Theorems IP\*, T\*, Corollary AC\*, Proposition FE,
Corollaries structureH1free and perfectH1free, Lemma Asecond), Section 15 (Problems, (NS), (H1-loc), Problem mixed, Lemma
slabatom). Scratch code: `code_hostile_J/`. Owner directive respected: no constants were optimised.

STATUS: final.

## 0. Verdict summary

| Claim | Verdict | Fixes |
|---|---|---|
| Lemma J.A (periodic potential Ṽ) | VALID | — |
| Lemma J.B (periodisation identity, no (H1)) | VALID | — |
| Lemma J.C1, Proposition J.C2 (quantile class, convexity, existence, uniqueness) | VALID | — |
| Proposition J.D (minimiser ⇒ k-reflectionless) | VALID | — |
| Lemma J.E (exactly the planned atoms) | VALID | — |
| **Theorem J.1 (a)–(e): (NS) is false**, and its ℝ^d form via Theorem A | **VALID** | cosmetic C1 |
| Remark J.4 (C null: purely atomic, A″ uncountable) | VALID WITH FIXES | F1 |
| Theorem J.2 (finite levels; periodic mixed measures with (H1)) | VALID | — |
| Theorem J.3 (Remark rem:global(b)) | VALID WITH FIXES | F2, F3 |
| Proposition J.5, Proposition J.6 | VALID | — |
| Non-uniqueness example (§10, O3) | VALID | — |
| O3, sentence "For finite C … the answer is yes" | VALID WITH FIXES | F4 |
| O1, O2 (open; smallest missing lemmas via J.5, J.6) | correctly labelled open; reductions VALID | — |
| §10 "Impact on the paper" | VALID WITH FIXES | F5 |
| Numerics (§11) | reproduced independently; evidence only | cosmetic C2 |

No fatal, serious or moderate error was found. (NS) as stated in version 7 of the paper (no (H1)) is refuted. The
version-6 form ((NS) under (H1)) is **not** refuted: that is O2.

**Required fixes (all minor, fully specified).**

* **F1 (Remark J.4 and the ledger).** "Here ν(A″) = 0" needs Theorem IP\* when A″ is read as in constructor_J (all points
  that are two-sided limits of atoms, atoms included): without IP\* an atom q_I could be a two-sided limit of other atoms.
  With the paper's convention A″ ⊂ A′ (Lemma Asecond) the equality is immediate, because ν is purely atomic. Fix: add
  "(by IP\*, atoms are not in A″)" and list IP\* among the inputs of Remark J.4 in the ledger (§12). The other claims of J.4
  (purely atomic; Q(C∖(E_1∪E_2)) uncountable and contained in A′) use only J.A–J.E, as stated.
* **F2 (Theorem J.3, attribution).** The argument of J.3 (periodised potential, gradient = weighted field, interior minimum
  because Ṽ′(0+) = −∞, strict convexity modulo translations) was given in the first-pass hostile audit
  (`audit_hostile.md`, §3 "Auditor's observation: Theorem 3.4 holds globally, by convexity", recommendation F10), including
  the real-analytic dependence on the weights. The paper did not adopt it (Remark rem:global(b) says "We have not written out
  a proof"). For equal weights the convexity argument is classical (Ventevogel, Physica A 92 (1978); Sandier–Serfaty 2015,
  Prop. 2.3, as recorded in `audit_hostile.md` §9 item 8). Fix: one sentence crediting these. J.3's contribution is a
  complete write-up of the renormalised energy and of the collisions (Lemma J.A(a),(b),(d)), which is what Remark
  rem:global(b) said was missing.
* **F3 (Theorem J.3, the sentence "the zero set Z of Theorem D is globally the graph described in Theorem D(ii)").** In
  Theorem D, Z ⊂ U = {|x_r| < ¼, |y_r| < ½} (paper l. 172). J.3 gives a map X̃(x_0, y), defined for every x_0 ∈ ℝ and every
  y with 1 + y_r > 0, such that Z = {(x, y) ∈ U : (x_1, …, x_{N−1}) = X̃(x_0, y)}; so Z is the graph of X̃ over the set of
  (x_0, y) whose unique configuration lies in U, not over all of a neighbourhood. If real-analyticity of X̃ is meant
  ("the description in Theorem D(ii)" includes it), add the one line that gives it: the Hessian of E_n is the weighted
  Laplacian Σ_{r>σ} c_r c_σ Ṽ″(q_r − q_σ)(e_r − e_σ)(e_r − e_σ)^T with Ṽ″ = −Φ_1′ > 0 (Lemma periodic (iii)), hence
  nondegenerate on {q_0 = 0}, and the analytic implicit function theorem applies at every point (Φ_1 is real-analytic off ℤ).
* **F4 (§10, O3).** "For finite C (and Q ∈ 𝒦_C^♭) the answer is yes, by Theorem J.3, J.D and J.E" is correct if "finite C"
  means C ∩ [0,1) finite (then |C| = 0, ν_Q is a periodic configuration of n atoms with weights |I_r| in a fixed cyclic
  order, and the atoms are distinct for Q ∈ 𝒦_C^♭). Fix: say "C ∩ [0,1) finite" and add that for C a finite union of
  intervals per period (the finite levels of J.2), uniqueness within 𝒦_C^♭ is **not** proved by J.3, J.D, J.E (J.3 needs
  purely atomic configurations); that case is part of O3.
* **F5 (§10, "Impact on the paper").** "(NS) and the 'possible structure' Σ atoms + ρ1_{int S} dt (Corollary
  structureH1free) are false in general" can be misread as saying that Corollary structureH1free is false. Fix: "(NS) and
  its equivalent form ν = Σ_a ν({a})δ_a + ρ1_{int S}dt (the equivalence is Corollary structureH1free, paper l. 2816) are false
  in general; Corollary structureH1free itself, which keeps the term ν|_{A′}, is consistent with J.1".

**Cosmetic.** C1: in J.1(b), note that A″ is a Borel set, so that ν^c(ℝ∖A″) is defined (A″ is the intersection of the two
G_δ sets ⋂_n ⋃_{a∈A}(a − 1/n, a) and ⋂_n ⋃_{a∈A}(a, a + 1/n); alternatively, Lemma Asecond shows that A″ differs from the
Borel set A′ by a countable set). C2: the punctured-energy table of §11 is for K = 10 points per interval; at K = 20 the
values change by 0.14 (L = 1) to 0.02 (L = 5), the same order as the level-to-level increments (§7 below). The evidence for
O2 is therefore moderate, not strong. It is evidence only and is labelled as such.

**Most dangerous step.** Lemma J.E: the exclusion of unplanned atoms by splitting an atom and pushing the mass of
(x, x + δ) along, with gain ≍ δ^{1−β} against a cost |T| + C_H N(δ)δ^{1−β} = o(δ^{1−β}). Everything in J.1(a)–(c)
depends on it: atoms in bijection with the holes, the non-atomic part of mass θ, and its location on A″. It is the only
place where minimality is used against a non-convex (splitting) competitor. The o(δ^{1−β}) bound uses only N(r) → 0 (local
finiteness) and Lemma J.A(c),(e). Checked line by line (§4), and numerically: as δ → 0, the competitor's energy change
approaches its leading term |F_1||F_2|(Ṽ(δ) − Ṽ(0)) in every case tried (§7). The second most dangerous step is Lemma
J.B, the identification of the first variation with the paper's ℓ_ν(g) without (H1). Checked line by line (§3) and
numerically to 3.5·10^{−12} (§7).

**Novelty (§8).** Theorem J.1: NEW AS FAR AS WE CAN TELL. Theorem J.2: NEW AS FAR AS WE CAN TELL. Remark J.4: NEW AS FAR
AS WE CAN TELL. Theorem J.3: KNOWN in the project (first-pass hostile audit, F10). It is a direct weighted extension of a
classical equal-weight argument. The construction device (quantile functions forced to be constant on prescribed
intervals, together with one-dimensional displacement convexity) is standard Lagrangian technology. Its use to produce
reflectionless measures is new as far as we can tell.

## 1. What the paper means by the objects in (NS) (checked in the TeX)

* `k-reflectionless` (paper §1.2, l. 111): ν locally finite Borel, restricted growth ∫(1+|t|)^{−1−β}dν < ∞, and
  ℓ_ν(g) = 0 for every compactly supported Lipschitz g with ∫g dν = 0. No (H1), no ν ≠ 0, no constant c in the definition.
  The constant c appears only in Proposition WI / Lemma pointwise; it plays no role in J.B or J.D (see §3.4 below).
* Lemma local (b) (l. 632): for ν locally finite with restricted growth, g ∈ Lip_0, ∫g dν = 0, J bounded open with
  dist(supp g, ℝ∖J) > 0: ℓ_ν(g) = ½∬_{J×J}k(t−τ)[g(τ)−g(t)]dν dν + ∫_{ℝ∖J}k(gν)dν, the double integral absolutely
  convergent, k(gν) ν-integrable on ℝ∖J. No (H1). This is exactly what J.B uses.
* Lemma periodic (i)–(iv) (l. 786–801): as quoted in constructor_J §1 (checked verbatim, including the termwise bound
  β|P−2y_0|(nP)^{−1−β} ≤ βn^{−1−β} for P = 1, Φ_1′ < 0 on (0,1), and boundedness of Φ_1 − k − k(·−1) on (0,1)). No
  hypotheses beyond P > 0 and β ∈ (0,1).
* (NS) (l. 2814): "Let ν be k-reflectionless, and let A″ be the set of points that are limits of atoms of ν from the left
  and from the right. Then ν(A″) = 0." No (H1) in the version-7 statement (the version-6 form assumed (H1) and read
  ν(A′) = 0). Lemma Asecond (one-pass, l. 2777) uses A″ ⊂ A′; constructor_J's A″ (no "⊂ A′") is the (NS) one. Both
  readings are refuted by J.1 (the points Q(s) in J.1(b)(1) are non-atoms). The paper (l. 2816) states that (NS) is
  equivalent to ν = Σ atoms + ρ1_{int S}dt (Corollary structureH1free), that it holds if A″ is countable, and that no result
  excludes "a closed nowhere dense set, possibly of positive length, that carries a part of ν without atoms, with isolated
  atoms in its complementary intervals that accumulate at each of its points from both sides". The quotation in
  constructor_J §0 is verbatim, and J.1 is exactly this scenario.
* IP\* (l. 503), AC\* (l. 519), T\*(iii) (l. 512), FE (l. 535): two-pass, no (H1); Section 14 assumes only "ν ≠ 0
  k-reflectionless"; T\* additionally "ν not a single atom". All hypotheses are met wherever constructor_J uses them
  (periodic ν of mass 1 per period is nonzero and not a single atom).
* Theorem A (l. 128): no hypothesis beyond local finiteness; "μ reflectionless ⟺ ν k-reflectionless". Every product
  m_{d−1}⊗ν with ν locally finite is diffuse in the sense of the memoir of Jaye, Nazarov, Reguera and Tolsa, since
  ∫_{|u|≤R}|u|^{1−s}du < ∞ in ℝ^{d−1} for s < d.

## 2. Lemma J.A and existence (J.C1, J.C2)

**J.A.** (a) For |y| ≤ M < m, h_m′(y) = (m−y)^{−β} − (m+y)^{−β} (from V′ = −k), and the mean value theorem gives
|h_m′(y)| ≤ 2βM(m−M)^{−1−β}; with h_m(0) = 0 this gives the stated bound on h_m. Locally uniform convergence and evenness
are correct. (b) Termwise differentiation on compact L ⊂ ℝ∖ℤ is justified by the same bound, and the resulting sum is the
symmetric sum of Lemma periodic (i). The periodicity argument (D′ = 0 on ℝ∖ℤ, D continuous, D(−½) = 0 by evenness) is
correct. Strict convexity on [0,1] follows from Φ_1′ < 0 on (0,1) and continuity, as written. (c), (d), (e): correct. In
(e), when [a, b] contains an integer the split gives the constant 4C_0/(1−β), which is harmless. Independent check: on
(0,1), Ṽ(z) = −[ζ(β−1, z) + ζ(β−1, 1−z) − 2ζ(β−1)]/(1−β), with Hurwitz ζ. Its derivative is −[ζ(β,z) − ζ(β,1−z)] = −Φ_1(z),
and Ṽ(0+) = 0 = Ṽ(0). The closed form agrees with the series of J.A to 10^{−10}, and periodicity and evenness hold to
3·10^{−16} (`check_JB_JD.txt`).

**J.C1.** (i) The sets D_x + j = Q^{−1}([x+j, x+j+1)) are intervals, pairwise disjoint, integer translates of D_x
(Q^{−1}(B+1) = Q^{−1}(B) + 1), and they cover ℝ; so |D_x| = 1. (ii)–(iv): correct. (v) D_a is a fundamental domain of
ℤ acting on ℝ, F∘(Q×Q) is ℤ²-periodic, and the change of fundamental domain is legitimate for bounded Borel F. The same
argument holds for non-negative Borel F by monotone convergence (this is used in J.6).

**J.C2.** (i) Correct. (ii) The rewriting E(Q) = ½∫₀¹∫_s^{s+1}Ṽ(Q(s′) − Q(s))ds′ds uses 1-periodicity of the integrand in
s′, and Q(s′) − Q(s) ∈ [0,1] there; E is then an integral of convex functions of Q. Strictness: correct (Fubini, h
1-periodic). (iii) Hostile checks:
* 𝒦_C ≠ ∅: Q(s) = ⌊s − c⌋ with c ∈ C is in 𝒦_C, because no s-hole contains a point of c + ℤ ⊂ C. This is not stated but
  is trivial.
* Normalisation: Q_n(0) = 0 gives 0 ≤ Q_n ≤ 1 on [0,1), hence ⌊s⌋ ≤ Q_n(s) ≤ ⌊s⌋ + 1, so Helly applies on every [−M, M].
* Closedness: pointwise limits preserve monotonicity, the relation Q(s+1) = Q(s) + 1, and constancy on each (open) s-hole.
* Continuity of E: for s, s′ ∈ [0,1), |Q_n(s′) − Q_n(s)| ≤ 1 and Ṽ is continuous and bounded on [−1, 1], so E(Q_n) → E(Q)
  by dominated convergence. This is continuity, not merely lower semicontinuity.
* Uniqueness up to a.e. constants: from (ii), via the midpoint.

## 3. Lemma J.B (periodisation) and Proposition J.D (first variation)

**3.1 J.B, line by line.** R ≥ |a| + r + 4 gives dist(supp g, ℝ∖J_R) ≥ 1. Lemma local (b) applies (ν is periodic, hence
locally finite with restricted growth), and the tail ∫_{ℝ∖J_R}k(gν)dν → 0 by dominated convergence. J_R is ν-a.e. the
union of the 2R cells [a,a+1) + m, because ν({a + j}) = 0. The substitution and the absolute convergence of the double
integral are correct.
* Near terms. For |m′| ≥ R − 2: |τ + m′| ≥ R − 2 − |a| − 1 ≥ r + 1 and |t + j + m′| ≥ R − |a| − 4 ≥ r, and g vanishes at ±r
  (g is continuous and zero outside [−r, r]). So the restricted inner sum is the full sum φ_g(τ) − φ_g(t+j) =
  φ_g(τ) − φ_g(t). The bound |k(z+j)||φ_g(τ) − φ_g(t)| ≤ L_g|z+j|^{1−β} ≤ L_g, using |φ_g(τ) − φ_g(t)| ≤ L_g d(z) ≤
  L_g|z+j|, is correct.
* Far terms. The re-indexing into T_{−R−m′, R−1−m′} and T_{m−R+1, m+R} is correct (j = m − m′). For z ∈ (0,1),
  T_{p,q}(z) = Σ_{l=1}^{q}(z+l)^{−β} − Σ_{l=2}^{−p}(l−z)^{−β}. Pairing l with −l−1 leaves |p + q + 1| unpaired terms, each of
  modulus ≤ min(−p−1, q)^{−β}. The paired terms are bounded by βl^{−1−β}, and their full sum is Φ_1(z) − k(z) − k(z−1). The
  bound and the limit as min(−p, q) → ∞ with |p + q| bounded follow. The cases z ∈ (−1, 0) and z = 0 are correct.
* The coefficients g(τ + m′), g(t + m) vanish unless |m|, |m′| ≤ M_0, so F_R is a bounded combination of boundedly many
  T's. Dominated convergence on the finite measure ν_0 × ν_0 gives the identity. The integrand is bounded by C_0L_g, since
  |Φ_1(z)| ≤ C_0 d(z)^{−β}.
* Independence of a: the integrand is 1-periodic in t and τ.

**3.2 J.D, line by line.** For |ε| ≤ 1/(2L), T_ε = id + εφ is strictly increasing with T_ε(x+1) = T_ε(x) + 1, so
T_ε∘Q ∈ 𝒦_C (monotone, shift-equivariant, constant on holes). The variation is two-sided (ε of both signs), so the minimum
at ε = 0 is interior. Domination: for d(z) > 0, |εΔ| ≤ |ε|Ld(z) ≤ d(z)/2, so the segment stays at distance ≥ d(z)/2 from ℤ,
and the difference quotient is bounded by 2^βC_0L. Pairs with d(z) = 0 (Q(s′) − Q(s) = ±1, which occurs for an atom whose
level set straddles the period boundary, or z = 0) have Δ = 0 by periodicity of φ. Then e′(0) is given by J.C1(v) with
the bounded periodic F(x, x′) = Φ_1(x′−x)(φ(x′) − φ(x)), and Lemma J.B with (t, τ) = (x′, x) identifies e′(0) with
ℓ_{ν_Q}(g). The singularity of Ṽ′ = −Φ_1 at ℤ is harmless because the displacement difference Δ vanishes to first order in
d(z). This is exactly the bound |φ(t) − φ(τ)| ≤ L d(t − τ) for periodic Lipschitz φ.

**3.3 The test class.** The definition requires ℓ_ν(g) = 0 only for mean-zero g ∈ Lip_0. J.B needs the mean-zero
condition (through Lemma local (b)), and J.D uses it only there. The variation e′(0) = 0 holds for every periodic Lipschitz
φ, including φ_g for g without mean zero; but the identification with ℓ_ν(g) is claimed only for mean-zero g, which is
all that the definition asks. φ_g is Lipschitz (a locally finite sum of translates of g). If φ_g is constant, J.B gives
ℓ_ν(g) = 0 directly, as stated.

**3.4 The constant c.** There is no constant in the definition. For periodic measures the common pointwise field value
(Proposition WI) is 0 by oddness of Φ_1 (Remark rem:global(b)), but neither J.B nor J.D uses pointwise fields.
Remark (§5 of constructor_J): over all of 𝒬 the minimisers are id + c, so ν = m_1, which is consistent with Proposition B.
The argument (E invariant under s-translations, so Q(·+h) − Q is a.e. constant for every h) is correct.

## 4. Lemma J.E (exactly the planned atoms) — the most dangerous step

Checked line by line.
* Right-continuous normalisation: Q^r = Q off a countable set; Q^r ∈ 𝒦_C because s-holes are open. The level sets of Q and
  Q^r have the same interiors, so the conclusions transfer to every minimiser.
* F = Q^{−1}(x) is an interval with α = min F (right-continuity). F + 1 is disjoint from F, so F ⊂ U = [α, α+1).
* If int F is not inside one s-hole, there is s\* ∈ int F ∩ C, so F_1 = [α, s\*) and F_2 = F ∩ [s\*, ∞) both have positive
  length.
* Admissibility of Q_δ: on U it is non-decreasing, since Q_δ = x on F_1 and Q_δ = max(Q, x+δ) ∈ [x+δ, x+1) on
  [s\*, α+1), with Q < x + 1 on U and Q(α+1) = x + 1. It is extended by the shift rule. An s-hole meeting U contains
  neither s\* (s\* ∈ C) nor α. If it contained α, it would lie in F, since Q is constant on it and Q(α) = x, and it would
  contain points below α = min F. An s-hole ending at α lies to the left of U. So every s-hole meeting U lies in [α, s\*)
  or in [s\*, α+1), where Q_δ is a function of Q.
* Energy bookkeeping over U² (legitimate, since U has length 1 and the integrand is periodic):
  * Pairs in (F_1 ∪ R_δ)² and in F_2² do not change.
  * F_1 × F_2 (both orders, with the factor ½) gives |F_1||F_2|(Ṽ(δ) − Ṽ(0)).
  * Pairs with a member in G_δ have measure ≤ 2|G_δ| ≤ 2N(δ), and their arguments move by ≤ δ. With the factor ½ and
    J.A(e) they give ≤ C_H N(δ)δ^{1−β}.
  * F_2 × R_δ gives T.
* Bound on T: the u ∈ R_δ with y(u) ∈ B have measure ν(x + B), because (Q|_U)_#m_1 = ν|_{[x, x+1)}. The pieces y ∈ [δ, 2δ)
  and (1−δ, 1) cost ≤ 2C_H N(2δ)δ^{1−β}. For y ∈ [2δ, 1−δ], the segment [y−δ, y] stays at distance ≥ d(y)/2 from ℤ, so
  J.A(c) gives 2^βC_0 δ d(y)^{−β}. The points t = x + y with y > ½ are moved to t − 1 by periodicity, so these terms are
  bounded by 2^βC_0δ∫_{δ≤|t−x|≤1/2}|t−x|^{−β}dν(t).
* The layer-cake step: r^{−β} = 2^β + ∫_r^{1/2}βρ^{−1−β}dρ and Tonelli give ∫_{[δ,1/2]}r^{−β}dν̂ ≤ 2^β + β∫_δ^{1/2}ρ^{−1−β}
  N(ρ)dρ. If N ≤ ε on (0, r_0], the last integral is ≤ εδ^{−β}/β + r_0^{−β}/β, hence it is o(δ^{−β}). So |T| = o(δ^{1−β}).
* Gain: J.A(d) gives Ṽ(δ) − Ṽ(0) ≤ −δ^{1−β}/(1−β) + C_1δ, hence E(Q_δ) < E(Q) for small δ.
* Conclusion: int F lies in an s-hole I; Q = x on I, so I ⊂ F, and since I is open, I ⊂ int F, hence int F = I.

Hostile attempts that failed:
* (i) An atom whose level set contains a hole together with a piece of C of positive measure: this is exactly the case
  excluded by the splitting.
* (ii) An atom whose level set is a piece of C without holes: s\* exists in the same way.
* (iii) Masses near x on the left: they are not moved, and only F_2 and G_δ move.
* (iv) The case where x + δ exceeds some values of Q on R_δ is impossible by the definition of R_δ.
* (v) Use of J.D or IP\*: neither is used, as claimed.

J.E needs only minimality, local finiteness (N(r) → 0) and Lemma J.A.

## 5. Theorem J.1 (a)–(e), Remark J.4, the ℝ^d form

(a) Correct. q_I is an atom since |Q^{−1}(q_I)| ≥ |I| > 0. J.E gives int Q^{−1}(q_I) = I, so the weights are |I| and the
q_I are distinct. Every atom is some q_I by J.E, and the order is preserved.

(b) The decomposition ν(B) = |Q^{−1}(B) ∩ C| + Σ_I|I|1_B(q_I) holds because ℝ is the disjoint union of C and the s-holes.
ν^C has no atoms: for y = q_I, Q^{−1}(y) ⊂ Ī and Ī ∩ C ⊂ ∂I, which is null. The mass per period is |C ∩ D_x| = θ (D_x is an
interval of length 1 and C is 1-periodic). Points (1)–(3): s ∈ C∖(E_1 ∪ E_2), and nowhere density gives holes in
(s, s + r). Their left endpoints α′ satisfy α′ > s, because s ∉ E_1 and s ∉ I. Their images q_I lie in (x, Q(s+r)] and
differ from x, and Q(s+r) → x by continuity at s. Correct. Then ν^c(ℝ∖A″) ≤ |C ∩ (E_1 ∪ E_2)| = 0 (measurability of A″:
cosmetic C1).

(c) The inequality uses only (b). The equality uses IP\*: atoms are isolated in S, hence not limits of other atoms. Correct
as stated.

(d) Q^{−1}(J) has positive length, so it meets an s-hole. Then q_I ∈ J ⊂ S is isolated in S (IP\*), but no point of an open
interval J ⊂ S is isolated in S. Correct. So supp ν has empty interior, and a representation Σ atoms + ρ1_{int S}dt would
be purely atomic, contradicting ν^c ≠ 0.

(e) J.C2(iii). Correct.

ℝ^d form. By Theorem A, μ = m_{d−1}⊗ν is reflectionless for the s-Riesz transform, s = β + d − 1 ∈ (d−1, d). It is
diffuse and has restricted growth at infinity (Theorem A(i),(ii)). It is non-atomic in ℝ^d, its support ℝ^{d−1}×S is
nowhere dense, and it gives infinite mass to ℝ^{d−1}×A″. Each atom q_I becomes the hyperplane measure |I|·𝓗^{d−1}|_{x_d=q_I}.
Correct.

Remark (3) (Q injective on C∖E_1) is correct. Remark J.4: purely atomic, since |C| = 0 makes ν^C = 0. Q(C∖(E_1∪E_2)) is
uncountable and consists of non-atoms that are two-sided limits of atoms, hence it lies in A′ without IP\*. The sentence
"ν(A″) = 0" needs F1.

Nontriviality: ν has mass 1 per period, with infinitely many atoms per period and a non-atomic part of mass θ > 0. It is
not a lattice, not m_1, and not one of the finite periodic configurations of the paper.

## 6. Theorems J.2, J.3, Propositions J.5, J.6, open items

**J.2.** Checked line by line.
* §§4–6 do not use nowhere density, as claimed.
* Q is not constant on any subinterval of int Γ_i, by J.E.
* Continuity on int Γ_i: a jump produces a bounded gap (Q(u−), Q(u+)) of S (J.C1(iv)), with an atom endpoint by T\*(iii).
  If Q(u−) = p_j, isolation of p_j (IP\*) forces Q = p_j on an interval (v, u) ⊂ int Γ_i, which is impossible since
  Q^{−1}(p_j) ⊂ H̄_j. The case Q(u+) = p_j is symmetric.
* Q is therefore a homeomorphism of int Γ_i onto (a_i, b_i), and AC\* applies on (a_i, b_i) ⊂ S.
* p_{i−1} ≠ a_i and b_i ≠ p_i by IP\*.
* S = X: correct.
* A′ = ∅ (atoms locally finite), so FE gives finite energy on every compact set, i.e. (H1).
* The even case n = 1: the reflection Q̃(s) = −Q(−s) is in 𝒦_C, uniqueness gives Q̃ = Q + c a.e., and ν is symmetric about
  −c/2. One slab and one atom per period, each symmetric, are centred at −c/2 and −c/2 + ½. Correct.
* Scaling ν ↦ λν to reach Lemma slabatom's weight b: correct (ℓ_{λν} = λ²ℓ_ν, and restricted growth is preserved).
* The half-widths l that occur are honestly left open.

J.2 answers the periodic part of Problem mixed (mixed measures exist, also under (H1)), with prescribed masses.

**J.3.**
* E_n is convex on Ω̄_n: for r > σ, q_r − q_σ ∈ [0,1], and Ṽ is even and convex on [0,1].
* Strict convexity transversal to (1, …, 1): some w_r ≠ w_σ.
* Gradient: ∂E_n/∂q_r = c_rΣ_σc_σṼ′(q_r − q_σ) = −c_rE(q_r), using Ṽ′ odd and Φ_1(0) = 0. Correct.
* Corollary periodic and Σ_r c_rE(q_r) = 0 give: reflectionless ⟺ ∇E_n = 0 ⟺ minimiser over Ω_n (C¹ and convex on an open
  convex set).
* Existence on the compact set Ω̄_n ∩ {q_0 = 0}. Boundary minima are excluded by moving the last point of a maximal block
  of coinciding points by δ: the gain is c_{r_2}(Σc_σ)(Ṽ(δ) − Ṽ(0)) ≍ −δ^{1−β}, against O(δ) from the other points.
  Correct.

So J.3 proves the statement that Remark rem:global(b) formulates and leaves unproved. Fixes F2 (attribution) and F3 (domain
and analyticity of the "global graph").

**J.5.** Checked.
* 𝒦_C ⊂ 𝒦_{C_L}, so E(Q_L) ≤ E(Q).
* Oscillation of Q − s is ≤ 1 and the mean is 0, so |Q_L(s) − s| ≤ 1.
* Helly; the limit lies in 𝒦_C, because each s-hole of C is an s-hole of C_L for large L. The limit has energy ≤ E(Q),
  hence is a minimiser. The normalisation passes to the limit, so the limit is Q a.e.
* Convergence at continuity points, and vague convergence: correct.
* Density bound: ν^c_{Q_L} = (Q_L)_#(m_1|_{C_L}) ≥ (Q_L)_#(m_1|_C) (this uses J.1(b), hence J.E for Q_L).
  (Q_L)_#(m_1|_C) → Q_#(m_1|_C) vaguely by dominated convergence, and inequalities against M·m_1 survive vague limits.
  Correct.

**J.6.** Checked.
* (1) Pairs at distance ≥ ½ are bounded by 2^β. Pairs at distance < ½ have d = |t − τ|. Translating cells preserves d,
  so each cell pair contributes ≤ ℰ. The fundamental-domain argument extends to non-negative integrands. Correct.
* (2) Pointwise a.e. convergence where d(Q(s′) − Q(s)) > 0, and Fatou. Correct.

**O1, O2.** The reductions are correct. O1: since every bounded gap has an atom endpoint (T\*(iii)) and atoms are isolated
(IP\*), ℝ∖S is the union of the gaps adjacent to atoms. The dichotomy "|S| = 0 ⇒ ν^c singular continuous" is correct, and
J.5 shows that a uniform density bound at finite levels gives absolute continuity. O2: J.6 shows that a uniform bound on
ℰ(Q_L) gives (H1). Both are correctly labelled open. J.1 does not decide whether a k-reflectionless measure can have a
singular continuous part (Problem mixed, second half), and does not decide (H1-loc).

**O3.**
* The example: C = [0,½] + ℤ, and Q = 0 on [0,½], Q = ½ on (½,1) lies in 𝒦_C. ν_Q = ½Σ_jδ_{j/2} is a lattice with equal
  weights, hence k-reflectionless by Corollary periodic (n = 1). ν_Q^c = 0, whereas the minimiser has a slab of mass ½. The
  example is correct.
* It shows that J.D has no converse over 𝒦_C. Convexity plus stationarity in the directions T∘Q does not give minimality,
  because the direction towards the minimiser splits the atom at 0 and is not of the form ψ∘Q with ψ Lipschitz.
* Numerically the O3 configuration has energy −0.2688 against −0.3434 for the minimiser (β = ½, K = 40), as it must.
* For the sentence on finite C, see F4.

**Impact paragraph:** F5.

## 7. Numerics (evidence only; independent code in `code_hostile_J/`)

1. `check_JB_JD.py` → `check_JB_JD.txt`.
   * Setup: random 1-periodic measures with 5 atoms per period, and g a combination of tents with ∫g dν = 0 and ∫t g dν = 0.
   * Three computations: (A) the paper's ℓ_ν(g) via Lemma local (b) (R = 5, tail summed over 2·10^5 periods on each
     side); (B) the right-hand side of J.B; (C) the central difference of ε ↦ E(T_ε∘Q) at 0 (ε = 10^{−5}).
   * β ∈ {0.3, 0.5, 0.8}, three seeds each: |A − B| ≤ 1.7·10^{−13} and |B − C| ≤ 3.5·10^{−12}, with values of order
     10^{−2}–10^{−1}.
   * Ṽ closed form against the J.A series: agreement to 10^{−10}.
2. `finite_levels.py` → `finite_levels_b05.txt`, `finite_levels_b03_b08.txt`.
   * Independent minimiser: Chebyshev interpolation of the smooth parts of Φ_1, Φ_1′ and Ṽ from Hurwitz ζ, and damped
     Newton with the order kept. Same scheme as constructor_J (θ = ½, K = 10).
   * len(S_L) and ρ_max reproduce constructor_J §11 to all printed digits. β = ½, L = 1…5: len 0.6952, 0.6257, 0.5927,
     0.5778, 0.5719; ρ_max 0.9810, 0.9661, 0.9641, 0.9645, 0.9643. β = 0.3, 0.8 (L ≤ 4) agree likewise.
   * Field at the particles ≤ 5·10^{−10}.
   * Field at interior midpoints (discretisation residual): 5·10^{−4}–1.7·10^{−2}. At L = 1, β = ½ it decreases with K
     (middle half of the slab): 9.6·10^{−4} (K = 10), 3.7·10^{−4}, 1.7·10^{−4}, 6.8·10^{−5}, 2.6·10^{−5} (K = 160). This
     is consistent with a continuum minimiser whose field vanishes on the slab, as J.D predicts.
3. `check_JE.py` → `check_JE_b05.txt`, `check_JE_b08.txt`.
   * (1) Continuum energies of the finite levels, extrapolated in K (K = 10, 20, 40, 80; increments ∝ K^{−(2−β)}):
     * β = ½: E_1, E_2, E_3 = −0.389658, −0.388834, −0.388781.
     * β = 0.8: −1.594758, −1.587427, −1.586726.
     * They are monotone, as the nested classes require (𝒦_{C_{L+1}} ⊂ 𝒦_{C_L}), and the increments shrink fast
       (8.2·10^{−4}, 5.2·10^{−5}; 7.3·10^{−3}, 7.0·10^{−4}).
   * (2) J.E on C = [0,½] + ℤ (K = 40):
     * Forcing an unplanned atom of 2, 6, 12 or 24 of the 40 slab particles raises the constrained minimum (β = ½: by
       3.6·10^{−4}, 9.6·10^{−4}, 4.0·10^{−3}, 2.1·10^{−2}).
     * The J.E competitor Q_δ lowers the energy for small δ. In every case the relative difference between its energy
       change and the leading term |F_1||F_2|(Ṽ(δ) − Ṽ(0)) decreases as δ decreases. At δ = 10^{−4} it is ≤ 2% for
       all clusters tried, except the 2-particle cluster at β = ½ (9%; 29% at δ = 10^{−3}). Example (24 particles,
       δ = 10^{−4}, β = ½): −4.495·10^{−4} against −4.500·10^{−4}.
     * At δ ≥ 10^{−2} the push cost is not negligible for small clusters (the energy change can even be positive), which
       is expected: J.E is asymptotic in δ.
4. `check_field_energy.py` → `check_field_energy_b05.txt`. Punctured energies ℰ_L, β = ½, L = 1…5:
   * K = 10: 1.7502, 1.8822, 1.9663, 2.0198, 2.0549. These reproduce `code_J/pot_b05.txt`.
   * K = 20: 1.8912, 1.9626, 2.0169, 2.0535, 2.0780.
   * Both rows have shrinking increments (ratios 0.64–0.68 at K = 10, and 0.76, 0.67, 0.67 at K = 20).
   * The K-dependence is of the same order as the L-dependence, so the evidence for O2 is moderate (cosmetic C2).

None of this is used in any proof, and none of it contradicts any claim.

## 8. Literature and novelty

Searches: reflectionless measures for Riesz kernels with nowhere dense support or non-atomic parts; the Jaye–Nazarov theory
and the memoir of Jaye–Nazarov–Reguera–Tolsa; reflectionless measures with singular components for the Cauchy kernel;
homogeneous Cantor spectra; one-dimensional Riesz gases with exponent in (−1, 0); Riesz equilibrium measures on Cantor
sets; quantile (Lagrangian) parametrisations with constancy constraints. Copies of papers were kept outside the
repository.

* **Riesz kernels, s-growth.** Jaye–Nazarov (arXiv:1309.6661; later Parts I and II): for s ∈ (0, d) the support of a
  reflectionless measure for the s-Riesz transform is nowhere dense (Theorem 1.4 there). For s ∈ (d−1, d) there is no
  nontrivial one (Proposition 1.3 there; this is [JN2, Proposition 3.3] in the paper). For 0 < s < 1: Prat–Tolsa, Ann.
  Acad. Sci. Fenn. Math. 40 (2015). All of these concern non-atomic measures with μ(B(x,r)) ≤ Λr^s. The product measures of
  J.1 violate this bound at small scales (they contain hyperplanes), so there is no conflict. These results do not give
  examples.
* **The source of N060.** In the memoir of Jaye–Nazarov–Reguera–Tolsa (arXiv:1602.02821, §5), the examples are m_d, a
  hyperplane, and equally spaced hyperplanes, and "a full description … remains an interesting open problem". The list is
  not claimed to be complete (paper l. 80). Our searches found no example with nowhere dense support and a
  non-hyperplane part, either there or elsewhere.
* **Closest analogues (β = 1, Cauchy kernel, a different notion).**
  * Sodin–Yuditskii, J. Geom. Anal. 7 (1997): reflectionless Jacobi matrices whose spectrum is a homogeneous Cantor set of
    positive length. The spectral measures are absolutely continuous on a nowhere dense set.
  * Nazarov–Volberg–Yuditskii (arXiv:0711.0948, 2007): weakly reflectionless measures (boundary values of the Cauchy
    transform purely imaginary Lebesgue-a.e. on E) with a point mass and a singular continuous component, on Widom sets.
    They recall that on homogeneous sets such measures have no singular part, a known fact used by Sodin–Yuditskii.
  * These are reflectionless in the spectral-theory sense (a.e. boundary values), not in the weak sense with mean-zero
    tests, and for the Hilbert kernel the gaps may be empty. For β < 1, Theorem T\*(iii) forces an atom at an endpoint of
    every bounded gap, so those pictures do not transfer. The atoms-in-every-gap structure of J.1 is specific to β < 1.
* **Riesz gases with exponent in (−1, 0)** (pair potential −|r|^{1−β}): Ventevogel (1978); Sandier–Serfaty (2015,
  Prop. 2.3); arXiv:2309.08951; arXiv:2609.28503. Equal-weight periodic minimisers are lattices. Nothing was found on
  clusters of prescribed masses or Cantor-type equilibria.
* **Constrained equilibria.** Riesz equilibrium measures on a fixed compact set (for example on Cantor sets) have constant
  potential on the support. They are stationary only under re-weighting, not under transport. On an interval the
  equilibrium measure for −|t|^{1−β} has edge density ≍ t^{β/2−1}, which is not reflectionless (paper, Lemma defect). J.1
  avoids this by prescribing masses and order rather than the support (constructor_J §10).
* **The device.** The quantile (monotone rearrangement) parametrisation, with constancy of the quantile function on an
  interval meaning a Dirac mass, is the Lagrangian framework of one-dimensional sticky-particle dynamics: Natile–Savaré,
  SIAM J. Math. Anal. 41 (2009); Brenier–Gangbo–Savaré–Westdickenberg, J. Math. Pures Appl. 99 (2013). Convexity along
  monotone transport in one dimension is McCann's displacement convexity (cited in the paper with Carrillo–Chipot–Huang).
  The class 𝒦_C is a closed convex subset of that cone.

Verdicts:
* Theorem J.1 (a k-reflectionless measure for |t|^{−β}, β ∈ (0,1), with nowhere dense support and a non-atomic part of
  positive mass on A″; equivalently a reflectionless product measure for the s-Riesz transform, s ∈ (d−1, d), with these
  features): NEW AS FAR AS WE CAN TELL.
* Theorem J.2 (periodic mixed slab-and-atom measures with prescribed masses): NEW AS FAR AS WE CAN TELL.
* Remark J.4 (periodic purely atomic, uncountable A′): NEW AS FAR AS WE CAN TELL.
* Theorem J.3: KNOWN in the project (first-pass hostile audit, F10). It is a direct weighted extension of the classical
  equal-weight argument; F2.

## 9. Files and hygiene

Scratch code and outputs (all < 10 kB) in `code_hostile_J/`: `check_JB_JD.py/.txt`, `finite_levels.py` with
`finite_levels_b05.txt` and `finite_levels_b03_b08.txt`, `check_JE.py` with `check_JE_b05.txt` and `check_JE_b08.txt`,
`check_field_energy.py/.txt`. All runs were single-threaded (thread counts of the numerical libraries set to 1). A final
reproduction run of all four scripts at nice 10 (10 s in total) reproduced every saved output exactly. No git command with
write effect was run. No third-party sources are stored in the repository.
