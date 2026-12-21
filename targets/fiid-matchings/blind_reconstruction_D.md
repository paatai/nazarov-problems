Curated by Paata Ivanisvili

# Blind reconstruction D (target `fiid-matchings`, problem N196: tricosm and hexacosm)

Level 1 (hypotheses and claimed conclusions only). Started 2026-12-21 03:43 PST.
Main body written 2026-12-21 04:58 PST; later additions are timestamped in place.

## Reading record
- Read: `targets/ROLES.md`; the brief `targets/fiid-matchings/blind_statements_D.md`;
  `problems/N196-is-the-cayley-graph-of-the-only-cayley-graph-wit/problem.tex` (including "Our progress").
- Listed (names only, no file opened) the directory `targets/fiid-matchings/` to see which paths to avoid.
- Not opened: any other file in `targets/fiid-matchings/` (constructor, audit, blind and code files),
  `targets/SIXTH_PASS_CANDIDATES.md`, `targets/SEVENTH_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`; no git history.
- Third-party sources (downloaded to /tmp only): arXiv sources of Bowen–Kun–Sabok 2106.01988 [BKS], Weilacher 2104.14646
  [W], Conley–Jackson–Marks–Seward–Tucker-Drob 2009.06721 [CJMST], Conway–Rossetti math/0311476.
- Web pages read (for W8 only): arXiv listing/abstract pages of Bowen–Poulin–Zomback 2210.14300, Bernshteyn–Bowen–Weilacher
  2606.11558 (also its introduction), Murray 2501.07352, Bernshteyn–Weilacher (asymptotic separation index paper),
  Kun–Tóth 2512.17071, Bowen–Girão–Jardón-Sánchez–Terlov 2509.15000 (abstract and introduction), Kastner–Lyons
  2310.20047 (abstract and introduction as shown by a search engine), search-engine result pages for citations of [BKS].
  (A filename search in a tool-output folder shared with other sessions listed files I did not create; I opened none of
  them, only the outputs of my own fetches.)
- Own code: `code_blind_D/` (see Section 9). Evidence only; no proof below depends on it.

## 0. Verdicts (summary; details in the sections below)

| Claim | Verdict | Mechanism |
|---|---|---|
| W1 | VALID | Theorem V below (vertical protocols + one-rung phase switches + asi gluing) with a = t, b = e₁ |
| W2 | VALID | Theorem V with b the translation (in fact: any S containing a translation satisfies Borel(S)) |
| W3 | VALID | Theorem V with e = h(b)/h(a) even |
| W4 | VALID | BKS Thm 1.4 for H = ⟨S_odd⟩ plus the sub-Cayley lift |
| W5 | VALID | elementary |
| W6 | VALID | Section 7: Theorem W (⟨t²⟩-columns, four classes, two- or three-rung gadgets through odd intermediate columns, same gluing), or Theorem V with a = t² |
| W7 | VALID | (a), (b), non-existence in (d) elementary; (c) and the rest of (d) = W6 + automorphism ψ_u |
| W8 | VALID as far as checked | none of W1–W7 found in print; W4's bipartite case is immediate from BKS Thm 1.4 (Section 8) |

## 1. Conventions and elementary facts

- Γ = Z² ⋊_ρ Z, (v,n)(w,m) = (v + ρⁿw, n+m). I read ρ = ((0,−1),(1,−1)) as the matrix with rows (0,−1) and (1,−1)
  (so ρe₁ = (0,1)), and similarly for the hexacosm (ρe₁ = (1,1)). Nothing below depends on this reading: the proofs of
  W1–W3 and W6 only use that ρ has order 3 or 6 (so no real eigenvalue), and the determinants used in W7 and Section 8
  are the same for ρ and ρᵀ.
- Check of the orders: tricosm ρ² + ρ + I = 0 (ρ² has rows (−1,1),(−1,0)); hexacosm ρ² − ρ + I = 0 and ρ_hex² = ρ_tri.
- (v,n)⁻¹ = (−ρ⁻ⁿv, −n); (u,m)(v,0)(u,m)⁻¹ = (ρᵐv, 0). h(g) = t-exponent is a homomorphism onto Z with kernel Z².
- Cayley graph: edges {x, xs}. Schreier graph 𝒢_S(X) of an action: edges {z, s·z}.
- For a free action and x ∈ X, the orbit map o_x(g) = g⁻¹·x is a graph isomorphism Cay(Γ,S) → (orbit of x, 𝒢_S):
  o_x(gs) = s⁻¹·o_x(g) and S = S⁻¹. Moreover o_{gx} = o_x ∘ L_{g⁻¹}, where L_k(y) = ky.
- "M agrees with Π at z" means that z has the same partner in the perfect matchings M and Π.

### 1.1 Reductions (all checked)
- **Borel(S) ⇒ FIID.** Let X₀ be the free part of the Bernoulli shift [0,1]^Γ (full measure: a.s. all labels are distinct),
  with a Borel perfect matching M of 𝒢_S(X₀). Put Φ(ω) = o_ω⁻¹(M ∩ orbit(ω)), a perfect matching of Cay(Γ,S). It is Borel
  in ω, and Φ(γω) = o_{γω}⁻¹(M) = L_γ(o_ω⁻¹(M)) = γ·Φ(ω) because o_{γω} = o_ω ∘ L_{γ⁻¹}. So Φ is an equivariant factor
  map defined a.s., i.e. an FIID perfect matching (the shift convention does not matter: every convention gives a free
  Borel action on the free part).
- **Automorphism invariance (W7(a)).** If α ∈ Aut(Γ) and a is a free Borel action, then a∘α is a free Borel action whose
  S₀-Schreier graph has edges {z, α(s)·z}, i.e. it is the α(S₀)-Schreier graph of a. Hence Borel(S₀) applied to a∘α
  gives Borel(α(S₀)) for a; a ranges over all free Borel actions.
- **Borel sub-Cayley lift.** If T ⊆ S is symmetric and every free Borel action of Γ' = ⟨T⟩ has a Borel perfect matching
  of its T-Schreier graph, then Borel(S): restrict a free Borel Γ-action to Γ' (still free and Borel); its T-Schreier graph
  is a spanning subgraph of the S-Schreier graph. Γ' may have infinite index.

### 1.2 External theorems used (statements quoted from the arXiv sources)
- [CJMST, Theorem 1.3 = `intro:polyasdim`]: "Let G be a countable group admitting a normal series where each quotient of
  consecutive terms is a finite group, an increasing union of characteristic finite subgroups, or a torsion-free abelian
  group with finite Q-rank, except the top quotient can be any group of uniform local polynomial volume-growth or the
  lamplighter group Z₂ ≀ Z. If X is a standard Borel space and G ↷ X is a free Borel action, then
  asdim_B(G ↷ X) = asdim(G) < ∞. [...]"
  Hypothesis check: every group Δ to which I apply it is Δ = L ⋊ Z with L ≅ Z or Z² (or Δ = Γ); the series Δ ⊳ L ⊳ 1
  has quotients Z and L, torsion-free abelian of finite Q-rank. Here asdim_B(G ↷ X) is computed with ρ_τ for a proper
  right-invariant metric τ on G; for the word metric of a finite generating set T, ρ_τ(x,y) = min{|g|_T : g·x = y} is
  exactly the graph metric of the T-Schreier graph (CJMST, intro, paragraph defining ρ_τ).
- [CJMST, Theorem 4.8(a) = `thm:asi`(a)]: "Let (X, ρ) be a Borel extended metric space with E_ρ countable. (a) If
  asdim_B(X, ρ) < ∞ then asi(X, ρ) ≤ 1." By [CJMST, Lemma `lem:equivalent_asym_dim`, (2')], asi(X,ρ) ≤ 1 means: for every
  r > 0 there are Borel sets U₀, U₁ covering X such that the relation 𝔉_r(U_i) ("joined by an r-walk inside U_i") has
  bounded classes. For a locally finite graph metric, bounded classes are finite. Replacing U₁ by U₁ \ U₀ we may assume
  U₀ ⊔ U₁ = X. (Weilacher restates these as [W, Theorems 3 and 4] with the same meaning.)
- [BKS, Theorem 1.4 = `fiid`]: "Let Γ be a finitely generated group. If Γ is isomorphic to Z ⋉ Δ for a finite normal
  subgroup Δ of odd order, then no bipartite Cayley graph of Γ admits a factor of iid perfect matching a.s. Else, if Γ is
  not isomorphic to Z ⋉ Δ for a finite normal subgroup Δ of odd order, then every bipartite Cayley graph of Γ admits a
  factor of iid perfect matching a.s."
- Sub-Cayley lift (FIID version; a verified input of the N196 sheet, allowed by the brief): if T ⊆ S is symmetric and
  nonempty and Cay(⟨T⟩,T) has a ⟨T⟩-FIID perfect matching, then Cay(Γ,S) has a Γ-FIID perfect matching.
- Not used as an input but compared with: [W, Theorem 1] ("Let a: Γ ↷ X be a free Borel action of a marked group (Γ,S)
  [...] with Borel asymptotic separation index 1, and such that none of the elements of S have odd order. Then
  χ'_B(G(a,S)) ≤ |S|+1"), [W, Theorem 2] (abelian groups), [W, Proposition 1] (Δ × Z, Δ odd: no Baire measurable perfect
  matching), [W, Lemma `std`] (the gluing scheme adapted in Lemma G below).

## 2. The gluing lemma (perfect-matching version of [W, Lemma `std`])

**Lemma G.** Let Δ be a finitely generated group satisfying the hypothesis of [CJMST, Thm 1.3], T a finite symmetric
generating set of Δ, and Π₀ a perfect matching of Cay(Δ,T). Assume (TL) there is an integer R ≥ 3 such that for every
k ∈ Δ and every finite F ⊆ Δ there is a perfect matching M of Cay(Δ,T) that agrees with Π₀ at every vertex of B(F,1) and
with kΠ₀ at every vertex outside B(F,R−1). Then for every free Borel action Δ ↷ X the Schreier graph 𝒢 = 𝒢_T(X) has a
Borel perfect matching.

*Proof.* Distances and balls are in 𝒢. For x ∈ X put Π_x = o_x(Π₀) (a perfect matching of the orbit of x; the relation
"z, z' are Π_x-partners" is Borel in (x,z,z')). If y = kx then Π_y = o_x(k⁻¹Π₀) (Section 1).

By Section 1.2, asi ≤ 1; take a Borel partition X = U ⊔ V such that every class of 𝔉_N(U) and 𝔉_N(V) is finite, where
N = 2R + 2. Put V₁ = X \ B(U, R).
1. Components of 𝒢 restricted to X \ V₁ = B(U,R) are finite: if z ~ z' are adjacent there and u, u' ∈ U are within
   distance R of them, then d(u,u') ≤ 2R+1 ≤ N, so all such u for a connected set lie in one finite 𝔉_N(U)-class D, and
   the connected set lies in B(D,R), which is finite. Components of 𝒢 restricted to V are finite (they lie in 𝔉_N(V)
   classes). V₁ ⊆ V.
2. For each component K of 𝒢|(X \ V₁) choose a basepoint x_K ∈ K, and for each component L of 𝒢|V a basepoint y_L ∈ L,
   in a Borel way (finite classes of a Borel equivalence relation admit Borel transversals). Match every z ∈ U ∩ K to its
   Π_{x_K}-partner ("rule (a)") and every z ∈ V₁ ∩ L to its Π_{y_L}-partner ("rule (b)"). The (a)-partners lie in
   B(U,1) ⊆ X \ V₁, hence in K, and an (a)-partner in U is matched back by the same rule. The (b)-partners lie at distance
   ≥ R − 1 ≥ 2 from U, hence in V, hence in L, and are matched back consistently. So rules (a) and (b) give a partial
   matching; the (a)-matched set lies in B(U,1) and the (b)-matched set lies outside B(U,R−1), so they are disjoint.
3. Every vertex not yet matched ("free") lies in V \ V₁. Let C be a component of 𝒢|(V \ V₁) (finite). Then C ⊆ K for one K
   and C ⊆ L for one L, so x_K and y_L lie in one orbit; write y_L = k·x_K. Apply (TL), transported by o_{x_K}, to
   F = o_{x_K}⁻¹(U ∩ K) and this k: there is a perfect matching M of the orbit that agrees with Π_{x_K} on B(U ∩ K, 1) and
   with Π_{y_L} outside B(U ∩ K, R−1). Let z ∈ C be free and z'' = M(z). If z'' were (a)-matched, then z'' ∈ K and z'' is
   in U ∩ K or is the Π_{x_K}-partner of a point of U ∩ K, so z'' ∈ B(U ∩ K, 1) and M(z'') = Π_{x_K}(z'') is its
   (a)-partner, which is not z (z is free); contradiction with M(z'') = z. If z'' were (b)-matched, then z'' ∈ L, z'' is at
   distance ≥ R−1 from U, hence outside B(U ∩ K, R−1), and M(z'') is its (b)-partner ≠ z; contradiction. So z'' is free,
   z'' ∉ U ∪ V₁, and z'' is adjacent to z, so z'' ∈ C. Hence the free vertices of C have a perfect matching inside C.
   Choose one in a Borel way (lexicographically least among the finitely many, for a fixed Borel linear order of X).
The union of the three parts is a Borel perfect matching of 𝒢. ∎

**Splicing remark (used in Section 7).** If (TL) is only known for pairs (Π, Π') joined by a chain
Π = Q₀, Q₁, ..., Q_D = Π' (D bounded independently of k) in which each consecutive pair satisfies the one-step version
"agree with Q_i on B(F',1) and with Q_{i+1} outside B(F', r₁) for every finite F'", then (TL) holds with R − 1 = D·r₁ + 1:
given M_i (agrees with Q₀ on B(F,1), with Q_i outside B(F,ρ_i)), take M' for (Q_i,Q_{i+1}) and F' = B(F,ρ_i), and set
M_{i+1} = M_i on B(F,ρ_i), M' elsewhere. An edge of M_i leaving B(F,ρ_i) has its outer endpoint in B(F',1), where
M' = Q_i = M_i, and conversely; so M_{i+1} is a perfect matching, agreeing with Q_{i+1} outside B(F, ρ_i + r₁).

## 3. Theorem V (vertical protocols)

**Setting.** Let a ∈ Γ with h(a) = k ≠ 0, and b = (w,0)·a^e with w ∈ Z² \ {0} and e ∈ 2Z. Put σ = ρ^k (so
a(v,0)a⁻¹ = (σv,0)), q = ord(σ) ∈ {1,2,3,6}, L = Z[σ]w = span_Z{σⁿw}, Γ' = ⟨a,b⟩, T = {a^{±1}, b^{±1}}.

**Theorem V.** Every free Borel action of Γ' has a Borel perfect matching of its T-Schreier graph. Consequently Borel(S)
holds for every generating set S of Γ containing a and b.

**V.0 (coordinates).** Γ' = ⟨a,(w,0)⟩, and every g ∈ Γ' is uniquely g = (λ,0)aⁿ =: [λ,n] with λ ∈ L, n ∈ Z. Proof:
(w,0) = ba^{−e}. The set {[λ,n]} is a subgroup: [λ,n][λ',n'] = [λ + σⁿλ', n+n'] (as aⁿ(λ',0)a⁻ⁿ = (σⁿλ',0)) and
[λ,n]⁻¹ = [−σ⁻ⁿλ, −n], with L σ-invariant. It contains a = [0,1] and (w,0) = [w,0], and lies in Γ'. Uniqueness: h([λ,n]) =
nk determines n, then λ. Formulas: [λ,n]·a = [λ,n+1]; [λ,n]·b = [λ + σⁿw, n+e]; left multiplication by [μ,n₀] maps
[λ,n] to [μ + σ^{n₀}λ, n₀+n]. Call n the *level* and C_λ = {[λ,n] : n ∈ Z} the *column* of λ (an a-path).

**V.1 (rungs).** Let d = 3 if q ∈ {3,6} and d = 1 if q ∈ {1,2}. For every λ ∈ L and every n ∈ dZ there is a T-edge joining
a vertex of C_λ at level n to a vertex of C_{λ+w} at level n+e, or a vertex of C_{λ+w} at level n to a vertex of C_λ at
level n+e. Proof: σ^n ∈ {I, −I} for n ∈ dZ (σ³ = I if q = 3, σ³ = −I if q = 6, σ² = I if q ∈ {1,2}). If σⁿ = I the edge
is [λ,n] — [λ,n]b = [λ+w, n+e]; if σⁿ = −I it is [λ+w,n] — [λ+w,n]b = [λ, n+e]. In both cases the two endpoint levels
n and n+e have the same parity, because e is even. ∎

**Column pairing.** L = Zw ⊕ Zσw if q ∈ {3,6} (σ satisfies x² ± x + 1 = 0, and σ has no real eigenvector), and L = Zw if
q ∈ {1,2}. Let P* = {{λ, λ+w} : λ ∈ Λ₀}, with Λ₀ = 2Zw + Zσw (resp. 2Zw). P* partitions L into pairs.

**Vertical protocols.** For φ ∈ Z/2 let V_φ = {{[λ,n],[λ,n+1]} : λ ∈ L, n ≡ φ mod 2}, a perfect matching of Cay(Γ',T)
made of a-edges. By V.0, left multiplication by [μ,n₀] maps V_φ to V_{φ+n₀}. So the left translates of V₀ are V₀ and V₁.

**V.2 (phase switch).** Let D₀ = 2|e| + 2d + 2. For φ ≠ φ' and finite F ⊆ Γ' there is a perfect matching M of Cay(Γ',T)
that agrees with V_φ at every vertex of B(F,1) and with V_{φ'} at every vertex outside B(F, R₀ + 1), where
R₀ = D₀ + 2d + 2|e| + 1.

*Proof.* For a pair p = {λ, λ+w} ∈ P* let H_p be the set of levels n such that B(F,1) contains a vertex of C_λ ∪ C_{λ+w}
at level n (finite; empty for all but finitely many p). Split ⋃_{n ∈ H_p}[n − D₀, n + D₀] into its maximal integer
intervals J = [α_J, β_J]. For each J choose n₁ ∈ dZ ∩ [α_J + |e|, α_J + |e| + 2d) with n₁ ≡ φ' (mod 2) and
n₂ ∈ dZ ∩ (β_J − |e| − 2d, β_J − |e|] with n₂ ≡ φ (mod 2) (possible since d is odd), and take the rungs r₁(J), r₂(J)
given by V.1 at these levels. On a column C_μ (μ ∈ p) the endpoint levels ℓ₁ = ℓ₁(J,μ), ℓ₂ = ℓ₂(J,μ) of r₁, r₂ satisfy
ℓ₁ ≡ φ', ℓ₂ ≡ φ (mod 2), α_J ≤ ℓ₁ ≤ min(H_p ∩ J) − 2 and max(H_p ∩ J) + 2 ≤ ℓ₂ ≤ β_J (by the choice of D₀), and the
intervals [ℓ₁(J,μ), ℓ₂(J,μ)] for different J are disjoint and ordered like the J's.
Define M on C_μ: the rungs r₁(J), r₂(J) for all J; the a-edges {[μ,n],[μ,n+1]} with n ≡ φ (mod 2) inside each
(ℓ₁(J,μ), ℓ₂(J,μ)); and the a-edges with n ≡ φ' (mod 2) on the rest of the column. On pairs with H_p = ∅, M = V_{φ'}.
It is a perfect matching: between consecutive switch levels the number of vertices is even (ℓ₂ − ℓ₁ is odd, and
ℓ₁(J') − ℓ₂(J) is odd), the phase-φ' edges below ℓ₁ end with {ℓ₁−2, ℓ₁−1} (ℓ₁ − 2 ≡ φ'), the phase-φ edges start at
ℓ₁ + 1 ≡ φ and end with {ℓ₂−2, ℓ₂−1}, and the vertices at switch levels are covered by the rungs, whose two endpoints
are the switch levels of the two columns of the pair.
Agreement with V_φ on B(F,1): a vertex [μ,n] of B(F,1) has n ∈ H_p ∩ J with ℓ₁(J,μ) + 1 < n < ℓ₂(J,μ) − 1, so it and its
partner lie in a phase-φ stretch. Agreement with V_{φ'} far away: M differs from V_{φ'} only at vertices [μ,m] with μ in
a pair p and |m − n| ≤ D₀ for some n ∈ H_p; such a vertex is within distance D₀ + 2d + 2|e| + 1 = R₀ of B(F,1) (go
along C_μ to a rung of p at a level within d of n, cross it, and go along the other column to level n). ∎

*Proof of Theorem V.* Δ = Γ' satisfies the hypothesis of [CJMST, Thm 1.3] (series Γ' ⊳ L ⊳ 1 by V.0). Take Π₀ = V₀; for
k ∈ Γ', kV₀ ∈ {V₀, V₁}. (TL) holds with R = R₀ + 2: trivially (M = V₀) if kV₀ = V₀, and by V.2 with φ = 0, φ' = 1
otherwise. Lemma G gives the Borel perfect matching; the Borel sub-Cayley lift (Section 1.1) gives Borel(S). ∎

Remarks. (1) Nothing here uses that h(a) is odd; it uses that the a-columns can be paired by b-rungs whose two endpoints
have the same level parity (e even) and that such rungs occur at levels of both parities (d odd). For Z × (odd finite)
the column set cannot be paired, consistent with [W, Proposition 1]. (2) The perfect matching produced is not claimed to
be a decomposition into |S| Borel perfect matchings, so this says nothing about [W, Problem 4].

## 4. W1, W2, W3

- **W1: VALID.** Theorem V with a = t (k = 1, σ = ρ, q = 3 or 6), b = e₁ = (e₁,0)·t⁰ (w = e₁, e = 0), S = {t^{±1}, e₁^{±1}}:
  Γ' = Γ. Borel(S) holds for both groups; the FIID perfect matching follows by Section 1.1.
- **W2: VALID.** If a ∈ S is odd and b = (w,0) ∈ S is a translation, then b = (w,0)a⁰: Theorem V applies (e = 0, w ≠ 0).
  The cases σ = ρ^{h(a)} ∈ {I (tricosm, 3 | h(a)), −I (hexacosm, h(a) ≡ 3 mod 6), order 3, order 6} are all covered
  (Γ' ≅ Z², the Klein bottle group, or L ⋊ Z with L of rank 2). Stronger: since S generates Γ it contains some a with
  h(a) ≠ 0, so Borel(S) holds for every S that contains a translation.
- **W3: VALID.** If h(a) = ±1 and b ∈ S is even with b ∉ ⟨a⟩, put e = h(b)/h(a) = ±h(b) (even) and (w,0) = b a^{−e} ∈ Z²;
  w ≠ 0 because b ∉ ⟨a⟩. Theorem V applies.

Sanity checks of Theorem V against known results: for Z² (a = (0,1), b = (1,0)) it reproduces the Borel perfect matching of
the grid (Gao–Jackson–Krohne–Seward, [W, Thm 2]); for Δ × Z with |Δ| odd the column pairing does not exist and indeed no
Borel perfect matching exists [W, Prop 1]; for Z ⋉ (odd finite) likewise (BKS Thm 1.4, first bullet).

## 5. W4 and W5

- **W4: VALID.** Let S_odd = {s ∈ S : h(s) odd} and H = ⟨S_odd⟩ of finite index. Cay(H, S_odd) is bipartite: h mod 2
  restricted to H is a homomorphism sending every generator in S_odd to 1. H is finitely generated and has finite index in
  Γ, which contains Z² ⋊ ⟨t^q⟩ ≅ Z³ (q = ord ρ) with finite index; so H has polynomial growth of degree 3 and is not
  virtually cyclic, hence not isomorphic to Z ⋉ Δ with Δ finite. By [BKS, Thm 1.4] (second bullet) Cay(H, S_odd) has an
  H-FIID perfect matching. S_odd is symmetric and nonempty, so the sub-Cayley lift gives a Γ-FIID perfect matching of
  Cay(Γ,S). (If every element of S is odd, H = Γ.)
- **W5: VALID.** (⇐) No translation excludes W2; no element with h = ±1 (every odd element has |h| ≥ 3) excludes W3;
  infinite index excludes W4. (⇒) Not W4 gives infinite index. Since h(⟨S⟩) = Z, S contains an odd element, so not W2
  gives "no translation". If some a ∈ S had h(a) = ±1, then not W3 forces every even element of S into ⟨a⟩, so
  Γ = ⟨S⟩ ⊆ ⟨S_odd ∪ {a}⟩ = ⟨S_odd⟩ (a is odd), contradicting not W4. So every odd element has |h| ≥ 3.

## 6. W7

- **(a): VALID** (Section 1.1).
- **(b): VALID.** a := (u,1) satisfies a(v,0)a⁻¹ = (ρv,0), so by the universal property of Z² ⋊_ρ Z there is a unique
  homomorphism ψ_u with ψ_u|Z² = id and ψ_u(t) = a: ψ_u(v,n) = (v,0)aⁿ. It is bijective: aⁿ = (c_n, n) for some c_n,
  and (v',n) = (v' − c_n, 0)aⁿ uniquely. ψ_u(t²) = (u,1)(u,1) = (u + ρu, 2) = ((I+ρ)u, 2).
- **(c): VALID** (an implication from W6, which is proved in Section 7). Tricosm: I + ρ has rows (1,−1),(1,0), det = 1, so (w,2) = ψ_u(t²) with
  u = (I+ρ)⁻¹w. If S contains an element of t-exponent −2, its inverse (also in S) has exponent 2. Then ψ_u⁻¹(S) ∋ t², and
  W6 + (a) give Borel(S).
- **(d): VALID** (first half as an implication from W6, Section 7). Hexacosm: I + ρ has rows (2,−1),(1,1), det = 3, so the index is 3,
  and the same argument as (c) applies when w ∈ (I+ρ)Z². Non-existence: Γ^ab = Z²/(ρ−I)Z² × Z and det(ρ − I) = 1, so
  Γ^ab ≅ Z and every homomorphism Γ → Z is a multiple of h. For α ∈ Aut(Γ), h∘α is onto Z, so h∘α = ±h, α(Z²) = Z² and
  α(t) = (u,ε), ε = ±1. If ε = 1: α(t²) = ((I+ρ)u, 2) and α(t⁻²) has exponent −2. If ε = −1: α(t²) has exponent −2, and
  α(t⁻²) = ((I+ρ⁻¹)u, −2)⁻¹ = (−ρ²(I+ρ⁻¹)u, 2) = ((I+ρ)(−ρu), 2). In every case an image of t^{±2} with exponent +2 has
  translation part in (I+ρ)Z² (which is ρ-invariant). ∎

## 7. W6 (written 2026-12-21 05:10 PST)

**Verdict: VALID** for both groups. Same scheme as Theorem V, with the a-columns replaced by ⟨t²⟩-columns, the two
phases by four "classes", and the one-rung switch by gadgets of two or three rungs through odd "intermediate" columns.

**Setting.** Δ ≤ Γ is generated by a finite symmetric T ∋ t^{±2}, and h(Δ) = Z. Put L_Δ = {λ : (λ,0) ∈ Δ}.
(i) (λ,ℓ)t^{2j} = (λ, ℓ+2j), so whether (λ,ℓ) ∈ Δ depends only on λ and ℓ mod 2. (ii) L_Δ is ρ-invariant: it is invariant
under conjugation by t² (ρ²) and by an odd element (u,k) ∈ Δ (ρ^k), and ρ = ρ^k(ρ²)^{(1−k)/2}. (iii) The odd part
{λ : (λ,1) ∈ Δ} is a coset of L_Δ (nonempty since h(Δ) = Z). The *column* (λ,π) is the ⟨t²⟩-coset {(λ,ℓ) : ℓ ≡ π mod 2}
(π = its parity); the level of (λ,ℓ) is ℓ. The t²-edges are exactly the steps ℓ ↔ ℓ ± 2 along columns.

**Protocols.** For ψ ∈ Z/4 let V_ψ = {{g, gt²} : g ∈ Δ, h(g) ≡ ψ or ψ+1 (mod 4)}, a perfect matching of Cay(Δ,T) (levels
≡ ψ, ψ+1 are matched upwards, levels ≡ ψ+2, ψ+3 downwards). Left multiplication by g₀ maps V_ψ to V_{ψ+h(g₀)}, so
{kV₀ : k ∈ Δ} = {V₀,V₁,V₂,V₃}. A set of t²-edges on a stretch of a column has *class* c ∈ Z/4 if its edges are
{ℓ, ℓ+2} with ℓ ≡ c (mod 4). On columns of parity π, V_ψ has class c_π(ψ) := the element of {ψ, ψ+1} of parity π; the
classes (even, odd) are V₀: (0,1), V₁: (2,1), V₂: (2,3), V₃: (0,3).

**W.1 (toggle rule).** Let C be a column of parity π, m₁ < ... < m_r levels of C, and c ≡ π (mod 2). There is a set of
t²-edges inside C covering exactly the levels of C other than the m_i, of class c below m₁, iff m_i ≡ c + 2(i−1) (mod 4)
for all i; it is then unique, of class c + 2i between m_i and m_{i+1} and of class c + 2r above m_r.
*Proof.* The levels strictly between m_i and m_{i+1} form a t²-path with (m_{i+1} − m_i)/2 − 1 vertices; it has a perfect
matching (necessarily by consecutive pairs) iff this number is even, i.e. m_{i+1} ≡ m_i + 2 (mod 4). Below m₁ the
half-infinite path ends at m₁ − 2, so its pairs are {m₁ − 4j, m₁ − 4j + 2}: class m₁. Above m_r the pairs start at
m_r + 2. ∎ The m_i are called *toggles*.

**Gadgets.** Fix c₀ ∈ {0,2}, c₁ ∈ {1,3} and X ≠ X' in L_Δ. A *gadget* for (X,X'; c₀,c₁) is a finite set Q of pairwise
disjoint T-edges other than t^{±2}-edges ("rungs") such that: the even columns (X,0), (X',0) each contain exactly one
endpoint of Q, at a level ≡ c₀ (mod 4); each column of a finite set I of odd columns (the *intermediates*) contains exactly
two endpoints, the lower ≡ c₁ and the upper ≡ c₁ + 2 (mod 4); no other column contains an endpoint. By W.1, crossing a
gadget upwards turns class c₀ into c₀ + 2 on (X,0), (X',0) and returns the intermediates to class c₁. Below, q = ord ρ.

*Gadget B* (T ∋ s = (v,k), k odd, v ≠ 0). Put u = (I+ρ)v: u ≠ 0 because −1 is not an eigenvalue of ρ, and u ∈ L_Δ
because (v,1) = s·t^{1−k} ∈ Δ and (v,1)²t^{−2} = (u,0). Take X' = X + u and I = {(X+v, 1)} (a column of Δ, as
(X,0)(v,1) = (X+v,1)). Rungs: r₁ = {(X,ℓ), (X,ℓ)s} with q | ℓ and ℓ ≡ c₀ (mod 4); as ρ^ℓ = I, (X,ℓ)s = (X+v, ℓ+k).
r₂ = {(X+v,ℓ'), (X+v,ℓ')s} with ℓ' ≡ 1 (mod q) and ℓ' + k ≡ c₀ (mod 4); as ρ^{ℓ'} = ρ, (X+v,ℓ')s = (X+v+ρv, ℓ'+k) =
(X', ℓ'+k). The two endpoints on the intermediate are ℓ + k ≡ c₀ + k and ℓ' ≡ c₀ − k (mod 4), i.e. the two odd residues;
one is c₁, the other c₁ + 2, and we choose ℓ, ℓ' so that the one ≡ c₁ is the lower. Both congruence systems are solvable
modulo 12 (the residues mod q and mod 4 have matching parities: ℓ even, ℓ' odd), so for every α the gadget can be placed
with all endpoint levels in [α, α + 2|k| + 24].

*Gadget C* (T ∋ t^k with k odd, and b = (w,2m) with m odd, w ≠ 0). Put u = ρw: w ∈ L_Δ as bt^{−2m} = (w,0), so u ∈ L_Δ
by (ii). Take X' = X + u and I = {(X,1), (X',1)} (t ∈ Δ). Rungs: r₁ is the t^k-edge joining (X,a₀) and (X,a₁), where
a₀ ≡ c₀ (mod 4) and a₁ = a₀ + k if c₀ + k ≡ c₁, a₁ = a₀ − k otherwise (then c₀ − k ≡ c₁); so a₁ ≡ c₁.
r₂ = {(X,a₂), (X,a₂)b} with a₂ > a₁, a₂ ≡ 1 (mod q), a₂ ≡ c₁ + 2 (mod 4); (X,a₂)b = (X+ρw, a₂+2m) = (X', a₃) with
a₃ = a₂ + 2m ≡ c₁ (mod 4) since m is odd. r₃ is the t^k-edge joining (X',a₄) and (X',a₅) with a₄ > a₃, a₄ ≡ c₁ + 2 and
a₅ = a₄ ∓ k ≡ c₀ (mod 4) (one sign works since {c₀ + k, c₀ − k} = {c₁, c₁ + 2}). Endpoints: (X,0): a₀; (X,1): a₁ < a₂;
(X',1): a₃ < a₄; (X',0): a₅, as required. Starting with a₀ ∈ [α + 2|k| + 2|m|, α + 2|k| + 2|m| + 4), all endpoint levels lie
in [α, α + 4|k| + 4|m| + 20].

In both cases let W be the stated window length, and note that the gadgets of distinct pairs {X, X+u} use disjoint
columns (the intermediates X+v, resp. (X,1), (X+u,1), determine the pair).

**W.2 (one-step switch).** Let (near, far) be (V₀,V₁) or (V₁,V₀); both have odd class 1, and the even classes differ by 2.
If T allows gadget B or gadget C, there is r₁ depending only on T such that for every finite F ⊆ Δ there is a perfect
matching M of Cay(Δ,T) that agrees with near at every vertex of B(F,1) and with far at every vertex outside B(F,r₁).

*Proof.* Partition L_Δ into pairs {X, X+u} (on each coset X₀ + Zu pair X₀ + 2ju with X₀ + (2j+1)u). For a pair p let G_p
be its two even columns together with its intermediates; distinct pairs have disjoint G_p. Put D₁ = W + 4, let H_p be the
set of levels at which B(F,1) meets a column of G_p, and let J = [α_J, β_J] run over the maximal integer intervals of
⋃_{n ∈ H_p} [n − D₁, n + D₁]. For each J place a gadget Q⁻_J for (X,X'; c₀(far), 1) with endpoints in [α_J, α_J + W]
and a gadget Q⁺_J for (X,X'; c₀(near), 1) with endpoints in [β_J − W, β_J]. Let M consist of all these rungs (all p, all
J); on every column of every G_p, the t²-edges given by W.1 with the class of far below the lowest toggle; and the edges
of far on all other columns (these are odd columns, where near and far agree).
- M is a perfect matching: rungs of different (p,J) are disjoint (disjoint columns or disjoint windows). On an even column
  of G_p the toggles, in increasing order, have residues c₀(far), c₀(far) + 2, c₀(far), ... (one from each Q^∓_J); on an
  intermediate they have residues 1, 3 (from Q⁻_J), 1, 3 (from Q⁺_J), .... Both are the pattern of W.1 started at the class
  of far, so W.1 supplies the t²-edges.
- Near F: a vertex z ∈ B(F,1) on a column of G_p has level n ∈ H_p ∩ J for some J; every toggle of Q⁻_J is ≤ α_J + W ≤ n − 4
  and every toggle of Q⁺_J is ≥ n + 4. Between Q⁻_J and Q⁺_J the class is c₀(far) + 2 = c₀(near) on even columns and 1 on
  intermediates, the classes of near; so M(z) = near(z). Vertices of B(F,1) on other columns are odd, where M = far = near.
- Far from F: M differs from far only on columns of G_p at levels within D₁ of a level of H_p. Such a vertex is joined to a
  vertex of B(F,1) by a path of length bounded in terms of T: at most three rung crossings (s; resp. t^k, b, t^k), each
  preceded by at most 6 t²-steps to reach a level with the needed residue mod q, plus vertical t²-steps. ∎

**W.3 ((TL) for V₀).** For g₀ ∈ Δ, L_{g₀} is an automorphism of Cay(Δ,T) mapping V_ψ to V_{ψ+h(g₀)} and B(F,r) to
B(g₀F,r). Translating W.2 (applied to g₀⁻¹F) by g₀ with h(g₀) = j gives one-step switches (near V_j, far V_{j+1}) and
(near V_{j+1}, far V_j) for every j ∈ Z/4, with the same r₁. Each kV₀ = V_{h(k) mod 4} is reached from V₀ by a chain of at
most two such steps (V₀→V₁, V₀→V₁→V₂, V₀→V₃), so by the splicing remark of Section 2, (TL) holds for Π₀ = V₀ with
R − 1 = 2r₁ + 1.

**Theorem W.** If Δ, T are as in the Setting and T allows gadget B or gadget C, every free Borel action of Δ has a Borel
perfect matching of its T-Schreier graph.
*Proof.* Δ ⊳ L_Δ ⊳ 1 with Δ/L_Δ ≅ h(Δ) = Z and L_Δ ≤ Z²: the hypothesis of [CJMST, Thm 1.3] holds. W.3 gives (TL), and
Lemma G gives the matching. ∎

**Proof of W6.** Let S (for either group) be a finite symmetric generating set of Γ with t^{±2} ∈ S. Since h(S) generates
Z, S contains odd elements.
- *Case B:* some odd s = (v,k) ∈ S has v ≠ 0. T = {t^{±2}, s^{±1}}, Δ = ⟨T⟩ (h(Δ) ⊇ ⟨2,k⟩ = Z). Theorem W with gadget B,
  then the Borel sub-Cayley lift (Section 1.1).
- Otherwise every odd element of S is an odd power of t; fix one, t^k. The odd elements of S and t^{±2} all lie in
  ⟨t⟩ ≠ Γ, so S contains some (w,n) with w ≠ 0, and n is even.
  - *Case A:* some such (w,n) has 4 | n. Then b = (w,n) = (w,0)(t²)^{n/2} with n/2 even, and Theorem V with a = t²
    (h(a) = 2, σ = ρ²) gives Borel(S).
  - *Case C:* otherwise b = (w,2m) with m odd. T = {t^{±2}, t^{±k}, b^{±1}}, Δ = ⟨T⟩. Theorem W with gadget C, then the lift.

The stated instance (tricosm, S = {(e₁t³)^{±1}, (t²)^{±1}}) is Case B with s = (e₁,3), v = e₁, k = 3. (S generates Γ:
(e₁,1) = s t^{−2} ∈ ⟨S⟩ and L_{⟨S⟩} ⊇ Z[ρ](I+ρ)e₁ = (I+ρ)Z² = Z², as det(I+ρ) = 1 in the tricosm; then t = (e₁,0)⁻¹(e₁,1).)
With W6 established, W7(c) and the first half of W7(d) hold unconditionally.

Remarks. (1) In Case B the subgroup Δ can have finite index > 1 (hexacosm, s = (e₁,3): L_Δ = (I+ρ)Z² has index 3);
Theorem W is applied to Δ itself, so this is harmless. (2) The intermediates are needed because a single rung between two
⟨t²⟩-columns of the same parity changes the class correctly only if it comes from an even element (w,n) with 4 | n, which is
Case A. (3) Mechanical check: `code_blind_D/verify_switch.py` (Section 9) builds the matchings of W.2 for gadget B with
k ∈ {1, 3, −5} and gadget C with (k,m) ∈ {(3,1), (5,−3)}, v = w = e₁, both groups and both directions (V₀,V₁), (V₁,V₀),
on random finite F, and checks every assertion of W.2; all passed.

## 8. W8: literature check (written 2026-12-21 05:13 PST)

**Finding: I found none of W1–W7 stated in print**, with three qualifications: the all-odd (bipartite) case of W4 is an
immediate consequence of [BKS, Thm 1.4], and W4 in general is that theorem plus the sub-Cayley lift; W7(a),(b) are
standard facts; the gluing method is that of [W, Lemma `std`] and [CJMST]. What is new is the application to these groups,
in particular non-bipartite Borel perfect matchings (W1–W3, W6). The check is limited to the sources listed below and in
the reading record; I cannot exclude unindexed or very recent work.

What the named sources say (quoted from the arXiv sources):
- [W, Theorem 1] (quoted in 1.2) bounds the Borel edge-chromatic number by |S|+1 under asi 1 when no element of S has
  odd order. Γ is torsion-free (and asi = 1 by [CJMST]), so it applies to every S here, but an (|S|+1)-edge-colouring
  of an |S|-regular graph need not have a colour class that is a perfect matching.
- [W, Theorem 2] is stated for abelian Γ = Δ × Z^d only (Bernoulli shift; d ≥ 2 gives χ'_B = |S|, hence Borel perfect
  matchings). Our groups are virtually Z³ but not abelian, so it does not apply.
- [W, Proposition 1]: for Γ = Δ × Z with Δ finite of odd order, "G(a,S) does not admit a Baire measurable perfect
  matching". Not applicable (Γ is one-ended); Theorem V's column pairing is exactly what fails there.
- [W, Problem 4]: "Is there a marked group (Γ,S) and a free Borel action a: Γ ↷ X satisfying the hypothesis of Theorem 1
  for which χ'_B(G(a,S)) = |S|+1, and for which Γ is not a finite extension of Z?" Not settled here: a Borel perfect
  matching is necessary, not sufficient, for χ'_B = |S|. W1–W3 and W6 only show that, for the generating sets they cover,
  these groups cannot give a positive answer through the absence of Borel perfect matchings.
- [BKS, Theorem 1.4] (quoted in 1.2) is about bipartite Cayley graphs; [BKS, Question 1.5]: "Does every one-ended Cayley
  graph admit a factor of iid perfect matching a.s.?" W1–W3, W6, W7 answer it positively for many non-bipartite Cayley
  graphs of the two groups, but not for all: generating sets with no translation, no element of t-exponent ±1 or ±2,
  and odd elements generating a subgroup of infinite index are covered by none of W2–W7 (some are covered by the more
  general Theorem V: a, b ∈ S with b ∉ ⟨a⟩ and h(b) ∈ 2h(a)Z). Example: S = {(e₁t³)^{±1}, (t⁴)^{±1}} in the tricosm. It
  generates Γ: the commutator t⁴(e₁,3)t⁻⁴(e₁,3)⁻¹ = ((ρ−I)e₁, 0), its ρ-conjugates and (e₁,3)⁴t⁻¹² = (4e₁,0) give
  (ρ−I)Z² + 4Z² = Z² (indices 3 and 16), and then t³, t⁴ ∈ ⟨S⟩. Neither Theorem V (exponents 3 and 4) nor any of W2–W7
  applies to it.
- Works citing [BKS] or close to the topic (abstracts or full text read): Bowen–Poulin–Zomback 2210.14300 (one-ended
  spanning trees; measurable and Baire measurable perfect matchings in regular *bipartite* graphs);
  Bernshteyn–Bowen–Weilacher 2606.11558 (matchings in unbalanced *bipartite* graphs, asi, edge colourings);
  Murray 2501.07352 (Borel *fractional* perfect matchings in quasi-transitive amenable graphs);
  Kun–Tóth 2512.17071 (treeings with few circulations); Bowen–Girão–Jardón-Sánchez–Terlov 2509.15000 (measurable one-ended
  spanning trees); Kastner–Lyons 2310.20047 (Baire measurable perfect matchings for *non-amenable* groups; Γ here is
  amenable). None of them states a perfect-matching result for Z² ⋊_ρ Z or for non-bipartite Cayley graphs of polycyclic
  groups. The Borel perfect matching of the standard Z^d grid (Gao–Jackson–Krohne–Seward, as cited in [BKS]) and
  [W, Thm 2] are abelian. This agrees with the remark on the N196 sheet that no citer of [BKS] answers Q1.5.

## 9. Code (`code_blind_D/`, evidence only; run with `nice -n 10`, one core)

- `column_pairings.py`, `grid_klein.py`: exploratory searches for an earlier approach (invariant "ladder" protocols built
  from perfect matchings of the triangular lattice on a torus, and of a grid on a Klein-bottle quotient). Superseded by
  the vertical protocols of Theorem V; nothing in the proofs uses them. (Torus n = 4: 1920 perfect matchings, 72 invariant
  under the two translations and ρ_tri, 50 of them also under ρ_hex. Klein-bottle quotient m = 4: 272 perfect matchings.)
- `verify_switch.py`: builds, for random finite F (1–6 points), the matchings of V.2 (Theorem V) and W.2 (Theorem W)
  exactly as described (pairing, clusters, rungs or gadgets, filling by the toggle rule), and checks that every edge is a
  T-edge, that the result is a fixed-point-free involution on the 1-neighbourhood of all modified vertices (so a perfect
  matching equal to the far protocol elsewhere), that it equals the near protocol on B(F,1), and that every vertex where
  it differs from the far protocol lies in the bounded region stated in the proof. Cases, both groups, 20 random F each:
  Theorem V with a = t, w = e₁, e ∈ {0, 4, −6}; Theorem W, both directions (V₀,V₁), (V₁,V₀), gadget B with v = e₁,
  k ∈ {3, 1, −5}, gadget C with w = e₁, (k,m) ∈ {(3,1), (5,−3)}. Final run (between 05:05 and 05:10 PST): "ALL OK",
  about 6 s. In an earlier run of the same session the last check failed in 6 gadget cases because the harness bound
  ignored that gadget endpoints may lie up to |k| + 2|m| beyond the search window; the matchings themselves passed the
  other checks, and with the bound corrected everything passes. A first version that built 3D balls of radius ~150
  around F was stopped unfinished after 10 minutes and replaced by the region check above.

## 10. Weakest points

1. **asi input.** Everything Borel rests on [CJMST, Thm 1.3] + [CJMST, Thm 4.8(a)] for Δ = L ⋊ Z (L ≤ Z²) and on reading
   asi ≤ 1 as "for every r, Borel U₀ ⊔ U₁ = X with finite 𝔉_r(U_i)-classes" for the Schreier-graph metric. I checked the
   hypotheses and the definition of ρ_τ in the source; this is the same input Weilacher uses.
2. **Lemma G.** My adaptation of [W, Lemma `std`] from edge colourings to perfect matchings, with the (TL) hypothesis and
   the splicing remark. Step 3 (free vertices of a component C are matched inside C) is the delicate point; the argument
   is written out in full.
3. **Parity and congruence bookkeeping** in V.1/V.2 (d odd, e even, ρ^n = ±I for n ∈ dZ) and in the gadgets (residues mod
   q and mod 4, order of the two toggles on an intermediate). Checked by hand and mechanically for the cases in Section 9,
   not for all (k, m, v, w) by machine. The distance bounds in V.2 and W.2 are stated, not optimized (only their
   independence of F matters).
4. **W4** is FIID only and depends on [BKS, Thm 1.4] and the FIID sub-Cayley lift (black box allowed by the brief).
5. **Conventions.** The reading of ρ (rows versus columns) and of the Bernoulli shift action are immaterial (Section 1).
   W5 is a statement about the literal hypotheses of W2–W4 as worded in the brief.
6. **W8** is a negative literature finding, limited to the sources read.

File completed 2026-12-21 05:16 PST.
