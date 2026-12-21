Curated by Paata Ivanisvili

# Blind reconstruction A — target `fiid-o2` (problem N196), level 1

Level: **1** (hypotheses and claimed conclusions only, from `targets/fiid-o2/blind_statements_A.md`). All proofs below are
my own, built from the verified items allowed by the brief; every imported statement is quoted with its number.

## Reading record (PT times from `TZ=America/Los_Angeles date`)

| PT time (Dec 21, 2026) | File opened |
|---|---|
| 08:26:37 | `targets/ROLES.md` |
| 08:26:37 | `targets/fiid-o2/blind_statements_A.md` (the brief) |
| 08:26:45 | `problems/N196-is-the-cayley-graph-of-the-only-cayley-graph-wit/problem.tex` |
| 08:26:45 | directory listing of `targets/fiid-matchings/` (file names only) |
| 08:26:51 | `targets/fiid-matchings/constructor_D.md` (allowed, sheet item (5)) |
| 08:27:01 | `targets/fiid-matchings/blind_reconstruction_D.md` (allowed) |
| 08:27:01 | `targets/fiid-matchings/audit_hostile_D.md` (allowed) |
| 08:27:01 | `targets/fiid-matchings/AUDIT.md`: section headings (grep), then only lines 96–233 (constructor C, blind C, verdict C, constructor D), 269–318 (hostile audit D) and 363–401 (blind D, coordinator verdict D). The A, B and E sections were not displayed. |
| 08:31:15 | downloaded to `/tmp/blindA_o2/` (outside the repository): arXiv sources of 2106.01988 (BKS), 2104.14646 (Weilacher), 2009.06721 (CJMST); opened their main TeX files |
| 08:41:05–08:41:17 | `/tmp/blindA_o2/`: arXiv abstracts of 2112.10222 (Bowen–Weilacher) and 2210.14300 (Bowen–Poulin–Zomback), and the source of 2210.14300; opened |
| 08:58–09:20 | own files `targets/fiid-o2/code_blind_A/gadgets.py` and its outputs `run_gadgets_seed{1,2}.txt` (written and read) |
| ~09:01–09:05 | re-read `constructor_D.md` §4.1–4.5 (lines 128–330) and §6.5 (lines 536–675); `blind_reconstruction_D.md` lines 80–315 (between the measured 09:00:40 and 09:12:50) |
| ~09:08–09:10 | re-read `problem.tex` lines 111–141, 206–216, 255–278 |
| 09:12:50–09:14 | re-read CJMST Thms 1.3, 4.8, 6.4; Weilacher Thms 1–2, Prop. 1, Problems 1–4; BKS Thms 1.1, 1.3, 1.4, Q. 1.5 (copies in `/tmp`) |
| ~09:14 | two web searches (works citing BKS, Weilacher, CJMST); the search tool stored the result pages outside the repository (arXiv 2106.01988, 2501.07352, 2106.12530, 2310.20047, 2104.14646, 2308.14941, and a McGill thesis) |
| ~09:16 | re-read the brief, lines 36–75 |
| 09:21–09:27 | this file (written, then re-read in full at 09:26:37 for a final check) |

Not opened: any other file of `targets/fiid-o2/`, anything in `targets/fiid-mapping-tori/`, constructor E files, the other
sections of `AUDIT.md`, `NINTH_PASS_CANDIDATES.md`, `TENTH_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`; no git history.

## 0. Verdicts

| Claim | Verdict | Basis |
|---|---|---|
| Q0 | **VALID** | direct computation (§3) |
| Q1 | **VALID** | Lemma T* with four phases on ⟨c⟩-columns, c = (w,2); one-bridge gadgets for adjacent phases, direct edges for opposite phases; nondegeneracy from s ∉ C(c) (§5) |
| Q2 | **VALID** | generation computed; e₁ ∉ (I+ρ)Z², so Q1 applies (§5) |
| Q3 | **VALID** | generation computed; case 1 of Q4, since C(t⁴) = ⟨t⟩ ∌ e₁t³; explicit gadget with Δ = 4ρ^{n₀}e₁ (§6) |
| Q4 | **VALID** | eight phases on ⟨c⟩-columns, h(c) = 4; one-step switches (Lemma S) for adjacent phases, splicing, Lemma G; case 1: word s⁴; case 2: words (s,s,b,s,s), (s,b^{±1},s), or Theorem V (§6) |
| Q5 | **NOT RECONSTRUCTED** | missing: Borel matchings for bipartite generating sets (lemma BAL, §8.3), and the tricosm class with all odd generators in ⟨t³⟩ and large even exponents (lemma P, §8.3). Proved: a two-phase obstruction (Lemma O) and partial coverage (§8.1) |
| Q6 | **NOT RECONSTRUCTED** | missing: lemma BAL (bipartite S and S with only central even elements), and a switching lemma for "slanted" column generators (lemma SL, §8.3). Example in class (5)(d) that I cannot cover: S = {t^{±5}, (e₁t⁶)^{±1}} (§8.2) |
| Q7 | **NOT RECONSTRUCTED** | needs the non-bipartite part of (5)(d); the hexacosm set {t^{±5}, (e₁t⁶)^{±1}} lies in (5)(d), and no verified tool or proof of mine covers it. If lemma SL holds, the hexacosm part of Q7 follows (§8.2); the tricosm part also needs lemma P |
| Q8 | **checked** | no item of Q1–Q6 found in print; BKS and Weilacher do not cover these sets, and nor do their citers (§9) |

Weakest points are listed in §11.

## 1. Conventions

Γ = Z² ⋊_ρ Z, (v,n)(w,m) = (v + ρⁿw, n+m), (v,n)⁻¹ = (−ρ^{−n}v, −n), tⁿ(v,0)t^{−n} = (ρⁿv, 0). h(v,n) = n, χ = h mod 2.
Tricosm: ρ = [[0,−1],[1,−1]], ρ³ = I. Hexacosm: ρ = [[1,−1],[1,0]], ρ³ = −I, ρ⁶ = I. In both groups ρ² has order 3, and every
power ρʲ ≠ I has no eigenvalue 1 (the eigenvalues of ρ are primitive cube, resp. sixth, roots of unity).
**Borel(S)** (sheet (5)): for every free Borel action of Γ the Schreier graph with edges {x, s·x}, s ∈ S, has a Borel perfect
matching. By sheet (5) this gives an FIID perfect matching of Cay(Γ,S). Cayley graphs use the edges {g, gs}, and left
translations L_k are automorphisms, as in constructor D.

**(F1)** If σ ∈ GL₂(Z) has order 3, then I + σ + σ² = 0, since σ − I is invertible over Q and (σ − I)(σ² + σ + I) = 0.
**(F2) Centralizers.** If g ∈ Γ has ρ^{h(g)} ≠ I, then C(g) ∩ Z² = ker(ρ^{h(g)} − I) = 0. So h is injective on C(g), and C(g)
is infinite cyclic. If moreover g′ ∈ C(g) has ρ^{h(g′)} ≠ I, then C(g′) = C(g). Indeed, C(g) is cyclic and contains g′,
so every element of C(g) commutes with g′, giving C(g) ⊆ C(g′). Symmetrically, g ∈ C(g′) and C(g′) is cyclic, so
C(g′) ⊆ C(g). In particular C(c²) = C(c) when ρ^{2h(c)} ≠ I.

## 2. Imported tools and the checks I made

**I1 (constructor D, verified; CJMST).** CJMST Thm 1.3 (= Thm 6.4): "Let G be a countable group admitting a normal series
where each quotient of consecutive terms is a finite group, an increasing union of characteristic finite subgroups, or a
torsion-free abelian group with finite Q-rank, except the top quotient can be any group of uniform local polynomial
volume-growth [...]. If X is a standard Borel space and G ↷ X is a free Borel action, then Basdim(G ↷ X) = asdim(G) < ∞."
CJMST Thm 4.8(a): "If Basdim(X, ρ) < ∞ then asi(X, ρ) ≤ 1."
*Hypotheses.* Γ has the series 1 ⊲ Z² ⊲ Γ: Z² is torsion-free abelian of Q-rank 2, and Γ/Z² ≅ Z has polynomial growth.
So every free Borel action has asi ≤ 1. By the definition of asi (CJMST, condition (1′)), for every N there is a Borel
partition X = A ⊔ B such that all components of 𝒢^{≤N}[A] and 𝒢^{≤N}[B] are bounded, hence finite. This is what Lemma T*
and Lemma G use.

**Lemma T, Lemma T\* (constructor D §4.2, §4.5, verified).** (H1\*): a ∈ S has infinite order; Φ is a finite set of perfect
matchings of Cay(Γ,S), invariant under left translation, each made of a-edges. A *hole at s for (P,P′)* on a column κ is
s ≡ π_κ(P); a *defect (t₁,t₂) for P* is t₁ < t₂ with t₁ ≡ π_κ(P), t₂ ≡ π_κ(P)+1. (H2\*): for each ordered pair (P,Q) of
distinct elements of Φ there is a *transition system*:
- a perfect matching of Act(P,Q), the set of columns where P and Q differ;
- base points and positions y, y′ on the two columns of each pair;
- for each pair, k ≤ k₀ bridges: distinct columns ∉ Act(P,Q), and no column is a bridge of two pairs.

It must satisfy two conditions:
- (a) y(j), y′(j), z^i(j) are pairwise at distance ≤ D;
- (b) every set of ℓ consecutive integers contains, for each orientation (M,M′) ∈ {(P,Q),(Q,P)}, a gadget: holes y(s),
  y′(s′) for (M,M′), one defect (t₁^i,t₂^i) for M on each bridge, and k+1 disjoint edges matching the 2k+2 holes.

"Lemma T\*. Assume (H1\*)–(H2\*) [...]. Then the conclusion of Lemma T holds": for every free Borel action and Borel
partition X = A ⊔ B with finite 𝒢^{≤N}-components, 𝒢_S(X) has a Borel perfect matching. With I1 this gives Borel(S).
Lemma T is the two-phase case: (H1) a ∈ S with χ(a) = 1; (H2) a pairing of all a-columns with (a) bounded distances and (b)
switch edges y(s) ~ y′(s′) with χ(y(s)) = χ(y′(s′)) = π, for each π, in every window of ℓ positions.

**Lemma G and the splicing remark (blind D §2; I checked the proof, as the brief requires).** "Lemma G. Let Δ be a finitely
generated group satisfying the hypothesis of [CJMST, Thm 1.3], T a finite symmetric generating set of Δ, and Π₀ a perfect
matching of Cay(Δ,T). Assume (TL) there is an integer R ≥ 3 such that for every k ∈ Δ and every finite F ⊆ Δ there is a
perfect matching M of Cay(Δ,T) that agrees with Π₀ at every vertex of B(F,1) and with kΠ₀ at every vertex outside
B(F,R−1). Then for every free Borel action Δ ↷ X the Schreier graph 𝒢_T(X) has a Borel perfect matching."

*My check.* Take X = U ⊔ V with finite N-classes, N = 2R+2, and V₁ = X ∖ B(U,R).
1. The components K of 𝒢|B(U,R) are finite (the anchors in U of a connected set lie in one finite N-class). The components
   L of 𝒢|V are finite.
2. Rule (a): z ∈ U∩K is matched to Π_{x_K}(z). That point lies in B(U,1) ⊆ X∖V₁ and is adjacent to z, so it lies in K.
   Rule (b): z ∈ V₁∩L is matched to Π_{y_L}(z), at distance ≥ R from U, so in V, hence in L. Each rule uses one perfect
   matching per component, so the edges it selects are disjoint. The (a)-matched set lies in B(U,1) and the (b)-matched
   set lies outside B(U,R−1) (as R−1 ≥ 2), so the two rules do not interact.
3. Let C be a component of 𝒢|(V∖V₁), with C ⊆ K and C ⊆ L, and let M come from (TL) for F = U∩K (transported). For a free
   z ∈ C put z″ := M(z).
   - If z″ were (a)-matched, then z″ ∈ B(U∩K,1). Indeed z″ ~ z forces its component to be K. So M(z″) is the (a)-partner
     of z″, which is not the free point z: a contradiction.
   - If z″ were (b)-matched, then d(z″,U) ≥ R > R−1, so M(z″) = Π_{y_L}(z″) is its (b)-partner ≠ z: a contradiction.
   - Hence z″ is free, so z″ ∈ V∖V₁, and z″ ∈ C. So M restricted to the free points of C is a perfect matching of them;
     choose one by a Borel rule.

All three steps hold. **Lemma G is correct.**

Splicing: "If (TL) is only known for pairs (Π,Π′) joined by a chain Π = Q₀, …, Q_D = Π′ (D bounded independently of k) in
which each consecutive pair satisfies the one-step version 'agree with Q_i on B(F′,1) and with Q_{i+1} outside B(F′,r₁) for
every finite F′', then (TL) holds with R − 1 = D·r₁ + 1."
*My check.* Put M_{i+1} := M_i on B(F,ρ_i) and M′ elsewhere, where M′ is the switch for F′ = B(F,ρ_i).
- If z ∈ B(F,ρ_i) and M_i(z) ∉ B(F,ρ_i), then M_i(z) = Q_i(z) by the induction hypothesis. Also M′ = Q_i on B(F′,1), so
  M′(M_i(z)) = z.
- If z ∉ B(F,ρ_i) and M′(z) ∈ B(F,ρ_i), then z ∈ B(F′,1), so M′(z) = Q_i(z) = M_i(z).

So M_{i+1} is an involution made of edges. It agrees with Q₀ on B(F,1) and with Q_{i+1} outside B(F,ρ_i + r₁). **Correct.**

**Theorem V (blind D §3, verified).** "Setting. Let a ∈ Γ with h(a) = k ≠ 0, and b = (w,0)·a^e with w ∈ Z² ∖ {0} and
e ∈ 2Z. [...] Theorem V. Every free Borel action of Γ′ has a Borel perfect matching of its T-Schreier graph. Consequently
Borel(S) holds for every generating set S of Γ containing a and b."

**Sheet (5)(b) (verified).** "In both groups, S is Borel-matchable if it contains an odd element and a translation, or an
element a with h(a) = ±1 and an even element outside ⟨a⟩, or t^{±2}. In the tricosm group, every S containing an element of
t-exponent ±2 is Borel-matchable; in the hexacosm group, every S containing an element (w,2) with w ∈ (I+ρ)Z² is."
**Sheet (5)(c), (5)(d) (verified)** are quoted where used (§8).

## 3. Q0 — VALID

- Tricosm: I+ρ = [[1,−1],[1,0]] has determinant 1, so (I+ρ)Z² = Z².
- Hexacosm: I+ρ = [[2,−1],[1,1]] has determinant 3. Its columns (2,1) and (−1,1) lie in L₃ := {x+y ≡ 0 mod 3}, a
  sublattice of index 3. So (I+ρ)Z² ⊆ L₃, both of index 3, and they are equal.
- ρ⁶ = I in both groups, so t⁶(v,n)t^{−6} = (ρ⁶v,n) = (v,n): t⁶ is central.
- For c = (w,2): c³ = ((I+ρ²+ρ⁴)w, 6). σ = ρ² has order 3, so I+σ+σ² = 0 by (F1), and c³ = (0,6) = t⁶. □

## 4. Helical columns, gadgets, and the one-step switch

Throughout §4, c = (w,2m) with m ≥ 1 and 3 ∤ m ("helical"). Put σ := ρ^{2m}. Since 3 ∤ m, σ = (ρ²)^m has order 3.

**4.1 Structure.**
(a) c³ = ((I+σ+σ²)w, 6m) = t^{6m} by (F1), and t^{6m} is central. Writing c^j = (w_j, 2mj), we get w_{j+3} = w_j.
(b) *Columns* are the cosets g⟨c⟩.
- Each column contains exactly one point with t-exponent in [0,2m), its *base* (x,τ). Write κ(x,τ) for the column; τ is
  its *type* and y(j) := (x,τ)c^j its positions, with h(y(j)) = τ + 2mj.
- L_{(u,0)} maps κ(x,τ) onto κ(x+u,τ), preserving positions.
- If p = (X,τ)c^u and g ∈ Γ, then (X,τ)c^{u+3}g = (pg)c³, because c³ is central. So the column of pg depends only on the
  column of p and on u mod 3.

(c) *Phases.* For r ∈ Z/4m put R^{(r)} := {{g,gc} : (h(g) − r) mod 4m ∈ [0,2m)}.
- Each g lies in exactly one rung: in {g,gc} if (h(g)−r) mod 4m < 2m, and otherwise in {gc⁻¹,g}. So R^{(r)} is a perfect
  matching made of c-edges.
- L_k R^{(r)} = R^{(r+h(k))}, so Φ := {R^{(r)}} is left-invariant and (H1\*) holds when c ∈ S.
- With φ_r(g) := ⌊(h(g) − r)/2m⌋ mod 2, g is the lower end of its R^{(r)}-rung iff φ_r(g) = 0. On κ(x,τ),
  π_τ(r) = 0 iff (τ − r) mod 4m < 2m.
- R^{(r)} and R^{(r+1)} differ exactly on the columns of type τ ≡ r (mod 2m). There π flips; on all other columns the two
  phases coincide.

**4.2 Words and Lemma P (parity).** Fix an adjacent pair {r, r+1}. Its *active type* is τ₀ ≡ r (mod 2m), and an orientation
is (M,M′) = (R^{(r_lo)}, R^{(r_hi)}). A *word* g₁, …, g_n ∈ S^{±1} must satisfy:
- (W1) the partial sums Σ_{i≤l} h(g_i) are ≢ 0 (mod 2m) for l < n, and ≡ 0 for l = n;
- (W2) the bridge types τ_l := τ₀ + Σ_{i≤l} h(g_i) (l < n) are pairwise distinct, except where stated otherwise;
- (W3) Σ h(g_i)/2m + (n−1) is even.

*Gadget with residues ε₀, …, ε_{n−1} ∈ Z/3, starting at κ = κ(x,τ₀):*
1. Take s ≡ ε₀ (mod 3) and s ≡ π_{τ₀}(r_lo) (mod 2), and put p₀ := y(s).
2. For l = 1, …, n−1: a_l := p_{l−1}g_l. Pick d_l ∈ {±1,±3,±5} with d_l ≡ ε_l (mod 3), with sign + iff φ_{r_lo}(a_l) = 0,
   and put p_l := a_l c^{d_l}.
3. Finally a_n := p_{n−1}g_n.

The gadget edges are {p_{l−1}, a_l}; its holes are p₀ and a_n; the defect on the column β_l of a_l runs between a_l and p_l.

*Lemma P.* Under (W1)–(W3):
(i) every β_l is passive;
(ii) {a_l, p_l} is a defect for M on β_l;
(iii) a_n lies on a column κ′ of type τ₀ and is a hole for (M,M′).
*Proof.*
(i) τ_l ≢ τ₀ by (W1).
(ii) h(p_l) = h(a_l) + 2md_l, so φ(p_l) = φ(a_l) + d_l = φ(a_l) + 1. With the chosen sign, the lower end of the interval has
φ = 0 and the upper end has φ = 1. This is a defect for M, equivalently for M′, since β_l is passive.
(iii) Put H := h − r_lo. Then H(p₀) = 2mq₀ + δ with q₀ even and δ ∈ {0, 2m−1} (δ = 0 iff r_lo = r). So
H(a_n) = 2m(q₀ + Σh(g_i)/2m + Σd_l) + δ, and φ(a_n) ≡ Σh(g_i)/2m + (n−1) ≡ 0 by (W3), each d_l being odd. □

*Lemma C (dependence).*
- By L_{(x,0)}-equivariance, the columns visited are κ(x + b_l, τ_l) and κ′ = κ(x+Δ, τ₀), with b_l and Δ independent of x.
- By 4.1(b), the positions mod 3 of the departure points, and hence the columns visited, depend only on ε₀, …, ε_{n−1}. They
  do not depend on the signs of the d_l, the orientation, or the representative s of its class mod 6.
- All positions lie in [s − L₀, s + L₀] for a constant L₀. □

*Lemma N (nondegeneracy).* Put A := g₁c^{d₁}g₂ ⋯ c^{d_{n−1}}g_n, so that a_n = p₀A. Then Δ = 0 iff A ∈ ⟨c⟩.
- Change the residue of one defect d_l by 2, keeping its sign (pairs {1,3}, {3,5}, {−3,−1}, {−5,−3}). Then
  A⁻¹A′ = Y⁻¹(c^{−d_l}·c^{d_l+2})Y = Y⁻¹c²Y, with Y := g_{l+1}c^{d_{l+1}} ⋯ g_n.
- If both A and A′ lie in ⟨c⟩, then Y⁻¹c²Y ∈ ⟨c⟩, hence Y⁻¹c²Y = c² (compare h), so Y ∈ C(c²) = C(c) by (F2).
- In particular, for l = n−1 (so Y = g_n): if g_n ∉ C(c), one of the two residue choices gives Δ ≠ 0. □

**4.3 Transition systems for adjacent pairs.** Given a word and residues with Δ ≠ 0:
- Write Δ = m₀Δ₀ with Δ₀ primitive, fix λ ∈ Hom(Z²,Z) with λ(Δ₀) = 1, and put V₀ := {x : ⌊λ(x)/m₀⌋ even}. Then
  Z² = V₀ ⊔ (V₀+Δ).
- Pairs: {κ(x,τ₀), κ(x+Δ,τ₀)}, x ∈ V₀ — a perfect matching of the active columns.
- Bridges of the pair x: κ(x+b_l, τ_l), with positions z^l(j) := (x+b_l, τ_l)c^j. When the τ_l are distinct, no column is a
  bridge of two pairs, and the bridges of a pair are distinct.
- (H2\*a): y(j)⁻¹y′(j) = c^{−j}(ρ^{−τ₀}Δ, 0)c^j, and similarly for z^l. These depend only on j mod 3 by 4.1(a), so they are
  bounded.
- (H2\*b): by Lemmas P and C, for each orientation the gadget sits in a residue class of s mod 6, with the same pairing and
  bridges in both orientations. Hence every window of ℓ := 6 + 2L₀ positions contains one.

**Lemma S (one-step switch).** Let Φ be a left-invariant family of c-rung perfect matchings, and let (P,Q) ∈ Φ² have a
transition system as in (H2\*) (constants D, ℓ, k₀). Then for every finite F there is a perfect matching M of Cay(Γ,S)
with M = P at every vertex of B(F,1) and M = Q at every vertex outside B(F,r₁), where r₁ := ℓ + D + 3.

*Proof.* For a pair p let G_p be its columns (active and bridges); distinct pairs have disjoint G_p.
- Let H_p := {j : some y(j), y′(j), z^l(j) lies in B(F,1)}, a finite set. If H_p = ∅, put M := Q on G_p.
- Otherwise let J = [α_J, β_J] run over the maximal integer intervals of ⋃_{n∈H_p}[n−D₁, n+D₁], with D₁ := ℓ+2. Place a
  gadget for (Q,P) in [α_J, α_J+ℓ−1] and a gadget for (P,Q) in [β_J−ℓ+1, β_J]; these windows are disjoint.
- On each active column, the holes in increasing order alternate: (Q,P), (P,Q), (Q,P), … . Use Q below the first hole, P
  between a (Q,P)-hole and the next (P,Q)-hole, and Q between a (P,Q)-hole and the next (Q,P)-hole.
  - This is consistent. A (Q,P)-hole s⁻ gives P-rungs from s⁻+1 on (s⁻+1 ≡ π(Q)+1 = π(P)). A (P,Q)-hole s⁺ gives P-rungs up
    to s⁺−1 (s⁺−2 ≡ π(P)).
- On a bridge, use the common restriction b = P = Q outside the defects and the other matching inside each defect. Defects
  of different gadgets are disjoint intervals, and the b-rungs next to a defect avoid it (definition of defect).
- Match the holes by the gadget edges, and use Q on every other column.

So M is a perfect matching made of S-edges.
- *Near F.* A point z ∈ B(F,1) on a column of G_p sits at a position n ∈ H_p, n ∈ J. All gadget positions of J are
  ≤ α_J+ℓ−1 ≤ n−3 or ≥ n+3, so z and its P-partner lie in a P-stretch or outside all defects, and M(z) = P(z). If z lies on
  no such G_p, its column is passive and M(z) = Q(z) = P(z). (An active column, or a bridge, containing z would have its
  pair p with n ∈ H_p.)
- *Far from F.* M(z) ≠ Q(z) only at positions within D₁ of some n ∈ H_p. Such a z is within D₁ (along its column) + D (by
  (H2\*a)) + 1 of F. □

## 5. Q1 and Q2 — VALID

**Theorem (Q1).** Hexacosm. If S ∋ (w,±2) with w ∉ (I+ρ)Z², then Borel(S).
*Proof.*
- (w,−2)⁻¹ = (−ρ²w, 2), and (I+ρ)Z² is ρ-invariant and symmetric. So we may take c := (w,2) ∈ S, with m = 1 (helical).
- Φ := {R^{(r)} : r ∈ Z/4}. Since S generates Γ and h(Γ) = Z, some s = (v,k) ∈ S has k odd.
- *s ∉ C(c):* C(c) = ⟨g⟩ is infinite cyclic (F2). If s ∈ C(c), then h(g) is odd and divides 2, so we may take h(g) = 1.
  Injectivity of h on C(c) gives c = g². With g = (u,1), g² = ((I+ρ)u, 2), so w ∈ (I+ρ)Z², a contradiction.

Transition systems for the 12 ordered pairs:
- *Adjacent pairs {r,r+1}.* Word (s,s): (W1) k odd and 2k ≡ 0 mod 2; (W2) one bridge; (W3) k + 1 even. By Lemma N with
  g_n = s ∉ C(c) there are residues with Δ ≠ 0, and §4.3 gives (H2\*).
- *Opposite pairs {r,r+2}.* All columns are active. Position j of κ(x,ε) times s equals position j+η_ε of
  κ(x+δ_ε(j), 1−ε), where η₀ = (k−1)/2 and η₁ = (k+1)/2. Explicitly, (x+w_j, 2j)(v,k) = (x+w_j+ρ^{2j}v, 1+2(j+η₀)), so
  δ₀(j) = w_j + ρ^{2j}v − ρw_{j+η₀}, and similarly for ε = 1; δ_ε depends only on j mod 3 by 4.1(b). For m = 1,
  (π₀,π₁)(r) = (0,0),(1,0),(1,1),(0,1) for r = 0..3, so π₀(r) − π₁(r) ≡ r. Fix j₀ ∈ Z/3.
  - If r ≡ η₀ (mod 2): pair κ(x,0) with κ(x+δ₀(j₀),1), for all x (a perfect matching of all columns). The gadget for
    (M,M′), M = R^{(r_lo)}, r_lo ≡ r, is the single edge y(s₀) ~ y′(s₀+η₀) with s₀ ≡ j₀ (mod 3) and s₀ ≡ π₀(r_lo)
    (mod 2). Then s₀+η₀ ≡ π₀(r_lo) − r_lo ≡ π₁(r_lo), so both points are holes.
  - If r ≡ η₁: pair κ(x,1) with κ(x+δ₁(j₀),0), and the same computation with η₁ applies.
  - (H2\*a): y(j)⁻¹y′(j) = c^{−j}gc^j for a fixed g, which is 3-periodic in j. (H2\*b): s₀ runs over a class mod 6.

Lemma T\* and I1 give Borel(S). □

*Second sentence of Q1.*
- Tricosm: this is sheet (5)(b).
- Hexacosm: if S ∋ (w,±2), invert if necessary to get (w,2). If w ∈ (I+ρ)Z², apply sheet (5)(b); otherwise apply Q1. □

**Q2.** Hexacosm, a := (e₁,3), b := (e₁,2), with ρe₁ = (1,1) and ρ²e₁ = (0,1).
1. a⁻¹ = (e₁,−3) (ρ³ = −I), and g := ba⁻¹ = (e₁+ρ²e₁, −1) = ((1,1),−1).
2. With ρ⁻¹(1,1) = (1,0) and ρ⁻²(1,1) = (0,−1): g³ = ((2,0),−3), so ag³ = (e₁ + ρ³·2e₁, 0) = (−e₁,0). Thus e₁ ∈ ⟨S⟩.
3. g(e₁,0)g⁻¹ = (ρ⁻¹e₁,0) = (−e₂,0), so Z² ⊆ ⟨S⟩. Then t² and t³, hence t, lie in ⟨S⟩: S generates Γ.
4. e₁ = (1,0) has 1 + 0 ≢ 0 (mod 3), so e₁ ∉ (I+ρ)Z² by Q0, and Q1 applies to c = e₁t² ∈ S. □

[numerical] `code_blind_A/gadgets.py` builds the Q2 gadgets for all four adjacent transitions (both orientations, random
base columns), e.g. Δ = (1,1), (1,0), (1,0), (1,0) for r = 0..3. It also builds the opposite transitions for Q2 and three
other Q1 instances, and gadgets for six random Q1 instances: all valid (§10).

## 6. Q3 and Q4 — VALID

**Theorem (Q4).** In both groups, if S contains an element of t-exponent ±4, then Borel(S).
*Proof.* Invert if necessary to get c := (w,4) ∈ S, with m = 2 (helical), and Φ := {R^{(r)} : r ∈ Z/8}.
- *Gluing.* Apply Lemma G with Δ := Γ (hypothesis checked in I1), T := S and Π₀ := R^{(0)}. For k ∈ Γ, kΠ₀ = R^{(h(k) mod 8)},
  reached from R^{(0)} by a chain of at most 4 adjacent phases.
- If every adjacent ordered pair has a transition system, Lemma S gives one-step switches with a common r₁ (finitely many
  pairs). Splicing then gives (TL) with R − 1 = 4r₁ + 1 ≥ 2, and Lemma G gives Borel(S) directly (T = S).

It remains to produce transition systems for (R^{(r)}, R^{(r±1)}), active type τ₀ ≡ r (mod 4).

*Case 1: some odd s = (v,k) ∈ S has s ∉ C(c).* Word (s,s,s,s):
- (W1) partial sums k, 2k, 3k ≢ 0 and 4k ≡ 0 (mod 4);
- (W2) types τ₀+k, τ₀+2, τ₀+3k are distinct;
- (W3) k + 3 is even.

Lemma N with g_n = s gives Δ ≠ 0, and §4.3 gives (H2\*).

*Case 2: every odd element of S lies in C(c).* Fix an odd s ∈ S.
- C(c) = ⟨g⟩ is cyclic; h(g) is odd and divides 4, so take h(g) = 1. Then c = g⁴ and s = g^k, so s⁴ = c^k.
- S ⊄ C(c) (C(c) ≠ Γ), so some b ∈ S∖C(c) exists; b is even and b ∉ ⟨c⟩.
- As s ∈ C(c), (yc^j)s = (ys)c^j. So s maps columns to columns position-independently: σ_s(κ(x,τ)) = κ(x+a_τ, τ+k), with
  the position shifted by a constant depending on τ.
- s⁴ ∈ ⟨c⟩ gives σ_s⁴ = id, i.e. a_τ + a_{τ+k} + a_{τ+2k} + a_{τ+3k} = 0.

Sub-cases by h(b) mod 8:
- *h(b) ≡ 0 (mod 8).* Theorem V with a := c, e := h(b)/4 (even), and (w′,0) := bc^{−e}, where w′ ≠ 0 because b ∉ ⟨c⟩. This
  gives Borel(S) directly.
- *h(b) ≡ 4 (mod 8).* Word (s,s,b,s,s).
  - (W1): partial sums k, 2, 2, k+2 ≢ 0 and total ≡ 0 (mod 4). (W3): k + h(b)/4 + 4 is even.
  - Bridge types τ₀+k, τ₀+2, τ₀+2, τ₀+k+2: slots 2 and 3 share a type.
  - Slot 2 is κ(x+A, τ₀+2) with A = a_{τ₀} + a_{τ₀+k}. Slot 3 is κ(x+A+Δ₃, τ₀+2), obtained by one b-edge. The end column is
    σ_s²(slot 3) = κ(x+Δ₃+A+A′, τ₀) with A′ = a_{τ₀+2} + a_{τ₀+2+k} = −A, using σ_s⁴ = id and {τ₀+2k, τ₀+3k} ≡ {τ₀+2, τ₀+2+k}.
  - So Δ = Δ₃ = base(slot 3) − base(slot 2), which is ≠ 0 since a b-edge never stays in a column (b ∉ ⟨c⟩), for every
    residue choice.
  - Slot 2 of the pair x′ equals slot 3 of the pair x iff x′ = x + Δ, which is impossible for x, x′ ∈ V₀. Slots 1 and 4 have
    their own types and are injective in x.
  - So (H2\*) holds.
- *h(b) ≡ 2 (mod 4).* Word (s, b^ε, s), with ε = ±1 chosen so that (2k + εh(b))/4 is even (the two values differ by h(b)/2,
  which is odd).
  - (W1): partial sums k and k+εh(b) are odd; total ≡ 0 (mod 4). (W2): types τ₀+k, τ₀+k+2. (W3) holds by the choice of ε.
  - Nondegeneracy: change the residue of d₁ by 2. If both A and A′ lie in ⟨c⟩, then by the computation of Lemma N,
    (b^εc^{d₂}s)⁻¹c²(b^εc^{d₂}s) ∈ ⟨c⟩. Since s and c^{d₂} commute with c, this gives b^{−ε}c²b^ε ∈ ⟨c⟩, hence b ∈ C(c²) = C(c),
    a contradiction.

So every adjacent ordered pair has a transition system. □

**Q3.** Tricosm, a := (e₁,3), b := t⁴, with ρe₁ = e₂ and ρ²e₁ = −e₁−e₂.
- *Generation.* bab⁻¹a⁻¹ = (e₂,3)(−e₁,−3) = (e₂−e₁, 0) and b²ab⁻²a⁻¹ = (−2e₁−e₂, 0). These span a lattice of index
  |det| = 3, namely (ρ−I)Z². Also a⁴b⁻³ = (4e₁,0), and its conjugate by b is (4e₂,0), so 4Z² ⊆ ⟨S⟩. Since gcd(3,16) = 1,
  (ρ−I)Z² + 4Z² = Z². Then ba⁻¹ = (−e₂,1) gives t. So S generates Γ.
- *Borel(S).* (v,n)t⁴ = (v,n+4) and t⁴(v,n) = (ρ⁴v,n+4) = (ρv,n+4), so C(t⁴) = {(0,n)} = ⟨t⟩, and s := e₁t³ ∉ ⟨t⟩.
  So Case 1 of Q4 applies.
- *Explicit gadget.* Take residues with all d_l ≡ 0 (mod 3), so d_l = ±3. Every departure height is ≡ n₀ (the height of the
  first hole) mod 3, so each s-step adds ρ^{n₀}e₁ and Δ = 4ρ^{n₀}e₁ ≠ 0. □

[numerical] All 8 adjacent transitions of Q3, and Case 1 and Case 2 of Q4 for 8 + 14 random instances in both groups,
give valid gadgets with a fixed pairing (§10).

## 7. A general helical statement (used in §8)

**Proposition H.** In either group, let c = (w,2m) ∈ S with 3 ∤ m, and let s = (v,k) ∈ S be odd with s ∉ C(c). Then Borel(S).
*Proof.* As Case 1 of Q4, with 4m phases and chains of at most 2m adjacent steps. Put g := gcd(k,2m), which is odd, and
n := 2m/g, which is even. Use the word sⁿ:
- (W1): lk ≡ 0 (mod 2m) iff n | l;
- (W2): the types τ₀ + lk, 0 < l < n, are distinct;
- (W3): k/g + n − 1 is odd + even − 1, which is even.

Lemma N, §4.3, Lemma S, splicing and Lemma G conclude. □ ([numerical] m = 4, 5 in both groups, §10.)

## 8. Q5, Q6, Q7 — NOT RECONSTRUCTED

**8.1 What is covered.** Borel(S) holds, by verified items or by §§5–7, when S contains:
- a translation together with an odd element, or an element a with h(a) = ±1 together with an even element ∉ ⟨a⟩
  ((5)(b));
- an element of exponent ±2 (Q1 + (5)(b)) or ±4 (Q4);
- elements a, b with b = (w,0)a^e, w ≠ 0, e even (Theorem V);
- a helical even c and an odd s ∉ C(c) (Proposition H).

*Hexacosm switch.* Let c ∈ S be helical with all odd elements of S in C(c), and let b ∈ S∖C(c) be helical. Then Borel(S).
For an odd s, ρ^{h(s)} ≠ I, so C(s) = C(c) by (F2). If s ∈ C(b), then C(b) = C(s) = C(c) ∋ b, a contradiction. So s ∉ C(b),
and Proposition H applies to (b,s).

*Tricosm, Lemma T with an odd column generator.* Example S = {t^{±5}, (e₁t⁶)^{±1}} (tricosm). It generates Γ: the
commutator gives (ρ²−I)e₁, whose ρ-orbit spans (ρ−I)Z² (index 3), and (e₁t⁶)⁵t^{−30} = (5e₁,0) completes Z².
- Take a = t⁵ and χ = h mod 2. Columns: κ(x,τ) = {(x, τ+5j)}, τ ∈ Z/5. Since ρ³ = I, the c-edge
  (x,τ+5j)(e₁,6) = (x + ρ^{τ+2j}e₁, τ+5j+6) goes to type τ+1. Choosing j ≡ τ (mod 3) makes the translation e₁.
- Pairing: κ(x,τ) ↔ κ(x+e₁, τ+1) for x₁ even, and κ(x,τ) ↔ κ(x−e₁, τ−1) for x₁ odd. This is consistent around the 5-cycle
  of types and is a perfect matching of all columns.
- The switch edges at positions j ≡ τ (mod 3) have χ = τ + j, of both parities in every 6 consecutive j. So (H2a) and
  (H2b) hold, and Lemma T + I1 give Borel(S).

The same works in the tricosm whenever an odd s has 3 ∤ h(s) (then s³ = t^{3h(s)} is central, so the switch positions are
3-periodic and both χ-types occur) and the induced column map has a pairing. I have checked this only on examples.

**8.2 The hexacosm example S = {t^{±5}, (e₁t⁶)^{±1}} (class (5)(d), not bipartite).**
- *Generation.* t⁵(e₁,6)t^{−5}(e₁,6)⁻¹ = ((ρ⁻¹−I)e₁, 0), and det(ρ⁻¹−I) = 2 − tr ρ⁻¹ = 1. So the ρ-invariant lattice it
  generates is (ρ⁻¹−I)Z² = Z². Then t⁶ and t = t⁶t⁻⁵ lie in ⟨S⟩.
- *(5)(d) membership.* Sheet (5)(d): "A generating set is covered neither by the first two conditions in (b) nor by (c) if
  and only if it contains no translation and no element of t-exponent ±1, and its odd elements generate a subgroup of
  infinite index." Here ⟨t⁵⟩ has infinite index, so S lies in (5)(d).

*Why every tool fails:*
1. *Lemma T with a = t^{±5}:* the only edges between distinct t⁵-columns are e₁t⁶-edges; read from the other end, an
   (e₁t⁶)⁻¹-edge is the same edge. From κ(x,τ) at position j they go to κ(x + ρ^{τ−j}e₁, τ+1) (ρ⁵ = ρ⁻¹, period 6 in j).
   So between two given columns they occur only for j in one class mod 6, all with the same χ-type χ = τ + j, and (H2b)
   fails for every pairing.
2. *Lemma T\* / Lemma S with a = c = e₁t⁶:* here ρ⁶ = I, so the columns {(x + jρ^τe₁, τ+6j)} are straight lines whose
   direction ρ^τe₁ depends on the type ("slanted").
   - The t⁵-edge from position j lands on the column with base x + j(ρ^τ − ρ^{τ+5})e₁ + const, which drifts linearly in j.
   - (H2\*a) forces a bridge to stay within distance D of the active column for all j, hence to be parallel to it, i.e. of
     the active type. For an adjacent pair of phases that type is active, so no passive bridge is possible.
   - A bridgeless gadget would need an edge between two distinct active columns of the same type. But c-edges stay in a
     column and t^{±5}-edges change the type by ±5 ≢ 0 (mod 6).
   - So the adjacent pairs have no transition system.
3. *Theorem V:* needs h(b)/h(a) even; here the ratio is 6/5 or 5/6.
4. *Theorem W:* needs t^{±2}.
5. *(5)(b), (5)(c), Q1, Q4, Proposition H:* not applicable (exponents 5, 6; no helical element).
6. *(4)(a):* not applicable (a single Z/2 quotient). *(4)(b):* needs f ≡ 1 on T ∋ e₁t⁶, but Hom(Γ,Z/2) = {0,χ} and
   χ(e₁t⁶) = 0.

*Classification for the hexacosm (5)(d) (proved, modulo lemma SL).* Let S ∈ (5)(d).
- If S has a helical even c: if some odd s ∉ C(c), Proposition H applies. Otherwise take b ∈ S∖C(c). It is even, not a
  translation, and not central (central elements lie in C(c)). If b is helical, the hexacosm switch applies; if b is
  slanted, one needs SL.
- If S has no helical even element: either some even element is slanted (one needs SL), or every even element is central
  (in ⟨t⁶⟩). In the latter case ⟨S_odd⟩ has finite index: Γ = ⟨S_odd⟩·⟨S_even⟩, and s⁶ = t^{6h(s)} ∈ ⟨S_odd⟩ (for odd h(s),
  Σ_{i<6}ρ^{ih(s)} = 0). That contradicts (5)(d).

So **lemma SL would settle all of (5)(d) in the hexacosm**, hence the hexacosm part of Q7 (the rest is (5)(b)/(c)).

**8.3 The missing lemmas.**
- **SL (slanted switch).** Let c = (w,2m) ∈ S with 3 | m and w ≠ 0, and let s ∈ S be odd with s ∉ C(c²) (in the hexacosm
  C(c²) = Z² ⋊ ⟨t⁶⟩, so every odd s qualifies). Claim: every adjacent pair of the 4m phases on ⟨c⟩-columns admits the
  one-step switch of Lemma S.
  - *What I can prove.* The word sⁿ (n = 2m/gcd(k,2m)) has h(A) ≡ 0 (mod 6), so A commutes with c. Hence the end column is
    independent of the start position. Lemma N's argument gives Δ ≠ 0 for some residues.
  - *What fails.* The bridges drift: β_l(x,j) = κ(x + b_l + ju_l, τ_l). So (H2\*) does not hold as stated.
  - *Sketch.* Restrict gadget starts to two classes mod P, separated by more than twice the gadget span, so that gadgets of
    different pairs never meet on a bridge column at overlapping positions. Bridges of pairs x and x′ = x + qu_l coincide
    only for start positions differing by q. Then enlarge H_p to B(F, D₂). The proof of Lemma S seems to go through.
  - I have not written this in full, and it is the step I would check first.
- **BAL (zero-current switching).** For S whose even part is central or empty (in particular every bipartite S), a finite
  left-invariant family of rung matchings with transition systems for all ordered pairs, or (TL) for some Π₀. Two facts
  bound it.
  - *Lemma O (proved).* Let S consist of odd elements and a ∈ S, with phases R_π(a) = {{g,ga} : χ(g) = π}. For large balls
    F there is no perfect matching M with M = R₀(a) on B(F,1) and M = R₁(a) outside B(F,R).
    *Proof.* M Δ R₁ is a finite union of alternating cycles inside B(F,R). On each cycle, Σ_{black v}(h(M(v)) − h(R₁(v)))
      = 0, since both matchings biject its black points onto its white points. Hence
      Σ_{black v ∈ B(F,R)}(h(M(v)) − h(R₁(v))) = 0. With h(a) > 0: each black v ∈ B(F,1) contributes 2h(a), and every other
      term is ≥ −(max|h(S)| + h(a)). For F = B(e,n), #black(B(e,n+1)) ≥ |B(e,n)|/2, while |B(e,n+R)∖B(e,n+1)| = o(|B(e,n)|)
      (polynomial growth, |B(n)| ~ Cn³). This is a contradiction. □
    So for bipartite S, (TL) fails for Π₀ = R₀(a), and Lemma T has no switch edges (adjacent points have different χ). Any
    working family must have zero mean current.
  - *Positive example (proved).* Tricosm, S ⊇ {t^{±1}, (e₁t^k)^{±1}} with k odd.
    - Φ := {P_{μ,ε}}: rungs {(v,n),(v,n+1)} with n ≡ μ(v) + ε, where μ ∈ Hom(Z²,Z/2)∖{0} and ε ∈ Z/2; six phases, and
      L_{(w,m)}P_{μ,ε} = P_{μ∘ρ^{−m}, ε+m−μ∘ρ^{−m}(w)}.
    - For (P_{μ,ε}, P_{μ′,ε′}), pair columns v ↔ v+d with d ∈ {e₁, ρe₁, ρ²e₁} (the three nonzero classes mod 2). If μ = μ′,
      require μ(d) = 1; otherwise require μ(d) = μ′(d) = 1, which keeps the active coset of ker(μ+μ′) invariant.
    - The edge (v,n)(e₁,k) = (v + ρⁿe₁, n+k) for n ≡ i (mod 3) is a direct gadget with holes n and n+k for both
      orientations, since k ≡ μ(d) ≡ μ′(d) ≡ 1. Lemma T\* applies.
    - The hexacosm analogue fails: for a fixed pair v ↔ v+ρ^ie₁, the edges sit at n ≡ i or i+3 (mod 6), and both choices
      require μ(v) + ε ≡ i.
- **P (tricosm patterns).** Tricosm, all odd elements of S central (in ⟨t³⟩), with helical even elements of exponents other
  than ±2, ±4. Words s^{n₁}b^{±1}s^{n₂} solve (W1)–(W3) in the examples I tried (for instance h(c) = 10, h(b) = 14, word
  (s,b,s)), with nondegeneracy as in Case 2 of Q4. A general solvability statement for the congruences, and the same-type
  bookkeeping, are not done.

**Verdicts.**
- *Q5:* NOT RECONSTRUCTED (BAL for bipartite S; P; and SL for tricosm sets where §8.1 does not apply).
- *Q6:* NOT RECONSTRUCTED (BAL for S_even ⊆ ⟨t⁶⟩; SL for slanted sets such as §8.2).
- *Q7:* NOT RECONSTRUCTED. FIID for the bipartite and S_odd-finite-index sets is (5)(c); for the rest, the example of §8.2
  is uncovered. The last sentence of Q7 is a correct consequence of sheet (4)(a) for the other eight flat manifold groups
  ("8 of the 10 closed flat 3-manifold groups (all but the tricosm and hexacosm groups)"), but it depends on the open part.

I found no counterexample: every set I examined either is covered or fails only for lack of a construction. None of Q5–Q7
is INVALID as far as I can tell.

## 9. Q8 — literature check

- **Weilacher (arXiv 2104.14646).**
  - Thm 1: "free Borel action [...] with Borel asymptotic separation index 1, and such that none of the elements of S have
    odd order. Then χ′_B(G(a,S)) ≤ |S|+1". This is an edge-colouring bound; |S|+1 colours give no perfect matching.
  - Thm 2: abelian Γ = Δ × Z^d, the free part of the Bernoulli shift; for d ≥ 2, χ′ = χ′_B = |S|. This is abelian only.
  - Prop. 1: Δ × Z with |Δ| odd has no Baire-measurable perfect matching.
  - Problem 4: "Is there a marked group [...] satisfying the hypothesis of Theorem 1 for which χ′_B = |S|+1, and for which Γ
    is not a finite extension of Z?" Nothing here settles it: a Borel perfect matching is one colour class, not |S| of them.
- **BKS (arXiv 2106.01988).**
  - Thm 1.4 characterizes FIID perfect matchings of **bipartite** Cayley graphs; it is measurable/FIID, not Borel.
  - Q. 1.5: "Does every one-ended Cayley graph admit a factor of iid perfect matching a.s.?" The sets in Q1–Q4 are
    non-bipartite (they contain even elements), so Thm 1.4 does not apply. Only the two-ended case is Borel there
    (Lemma 9.1(ii)).
- **CJMST (arXiv 2009.06721).** Asymptotic dimension and asi only; it contains no matching results.
- **Citers found.**
  - Bowen–Weilacher 2112.10222: definable Kőnig theorems, edge colourings of bipartite graphs, Δ + asi bounds.
  - Bowen–Poulin–Zomback 2210.14300: Borel one-ended spanning trees; perfect matchings only Baire-measurably / a.e.
  - 2501.07352: Borel *fractional* perfect matchings in quasi-transitive amenable graphs.
  - Kastner–Lyons 2310.20047: Baire-measurable matchings, non-amenable.
  - 2308.14941: Borel local lemma / LOCAL algorithms under finite asi; perfect matching is not a local problem there.
  - 2106.12530: FIID balanced orientations, non-amenable.

  None gives integral Borel perfect matchings for non-bipartite Cayley graphs of the tricosm or hexacosm groups.
- **Conclusion.** Q1–Q4 (proved here) were not found in print; Q5–Q6 are not in print either. This is a December 2026
  search, not exhaustive.

## 10. Code evidence (`targets/fiid-o2/code_blind_A/`)

`gadgets.py` (run with `nice -n 10`, one core) implements the group law, helical columns and the phases R^{(r)}. It builds
the gadgets of §4.2 exactly as specified: start class mod 6, forced defect signs, free residues mod 3. For random base
columns and both orientations it checks four things:
- the resulting matching on the involved columns is a perfect matching made of S-edges, equal to R^{(r_lo)} far below and
  R^{(r_hi)} far above;
- the end column is the same for both orientations and is translation-equivariant (fixed Δ ≠ 0);
- same-type bridge slots differ by ±Δ;
- the opposite transitions of Q1 work with the direct pairing.

Outputs `run_gadgets_seed1.txt` and `run_gadgets_seed2.txt`:
- 316/316 adjacent transitions valid in each seed (Q1: 6 instances; Q2; Q3; Q4 Case 1: 8 instances; Q4 Case 2: 14
  instances in both groups; m = 4, 5 in both groups);
- the opposite transitions of 4 Q1/Q2 instances: 0 defects;
- negative controls (odd s ∈ C(c), 28 transitions): no nondegenerate gadget found, as Lemma N predicts.

This is evidence, not proof.

## 11. Weakest points

1. Lemma S and the use of splicing + Lemma G in Q4 replace Lemma T\* for an eight-phase family; I proved Lemma S here
   (§4.3), and it was not audited.
2. Case 2 of Q4 with h(b) ≡ 4 (mod 8): the shared bridge type of slots 2 and 3 relies on σ_s⁴ = id (s⁴ ∈ ⟨c⟩). The code
   confirms Δ = base(slot 3) − base(slot 2) in all tested instances.
3. Lemma C's claim that the columns depend only on residues mod 3 uses that c³ is central. That is exactly why the slanted
   case (3 | m) is excluded; any argument assuming it there would be wrong.
4. Q5–Q7: the missing lemmas are SL (sketched only), BAL (only an obstruction and one positive family), and P (examples
   only).
