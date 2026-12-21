Curated by Paata Ivanisvili.

# Blind reconstruction A (target `fiid-mapping-tori`, problem N196) — level-1 reconstruction

Role: BLIND RECONSTRUCTOR (protocol `targets/ROLES.md`). **This is a level-1 reconstruction**: I was given only the
hypotheses and claimed conclusions M0–M6 of `targets/fiid-mapping-tori/blind_statements_A.md`. Every proof below is my own.
The only black boxes are published theorems cited by number, with their hypotheses checked: CJMST Theorems 1.3/6.4 and 4.8(a)
for M1 and M2, and BKS Theorem 1.4 for M3. I do not use any lemma of `targets/fiid-matchings/constructor_D.md`.

Status: COMPLETE (the file was saved incrementally). Verdicts (§10): M0–M5 VALID, each with my own proof; M6 VALID as far as
a literature search can establish it. The main target M1, including comp(Φ₁₂) and comp(Φ₅) with e = e₁, is proved in §1.

## Reading record (PT times from `TZ=America/Los_Angeles date`)

| PT time (Dec 21, 2026) | file opened | status |
|---|---|---|
| 07:27:31 | `targets/fiid-mapping-tori/blind_statements_A.md` (the brief) | allowed |
| 07:27:33 | `targets/ROLES.md` | allowed |
| 07:27:36 | `problems/N196-is-the-cayley-graph-of-the-only-cayley-graph-wit/problem.tex` | allowed |
| 07:27:55 | `targets/fiid-matchings/constructor_D.md` (whole file) | allowed |
| 07:33:42 | `targets/fiid-matchings/audit_hostile_D.md` (whole file) | allowed |
| 07:33:44 | `targets/fiid-matchings/blind_reconstruction_D.md` (whole file) | allowed |
| 07:36:49 | `targets/fiid-matchings/AUDIT.md`: first only its header lines (`grep -n "^#"`), then only lines 96–233 (constructor C, blind reconstruction C, verdict on C, constructor D), 269–318 (hostile audit D) and 363–401 (blind reconstruction D, verdict on D) | allowed sections only; the sections on constructors A, B, E were not read |
| 07:37:04 | arXiv sources of 2009.06721 [CJMST], 2106.01988 [BKS], 2104.14646 [Weilacher] downloaded to `/tmp/blindA/` (third-party texts kept in `/tmp` only) | literature |
| 07:37–07:47 | read in `/tmp/blindA/`: CJMST §1 (Thm 1.3), §2 (word metric τ_A, ρ_τ, "bounded", the walk relations, Lemma 2.4), §3 (Lemma 3.1, Def. 3.2), §4 (Lemma 4.7, Thm 4.8), §5 (Cor. 5.5), §6 (Thm 6.4); BKS §1 (Thm 1.4, Question 1.5, definition of FIID perfect matching); Weilacher §1 (Theorems 1–6, Proposition 1, Problems 1–4) and the statements of Lemma general and Lemma std | literature |
| 07:40:21 | `targets/fiid-mapping-tori/blind_statements_A.md` (re-read) | allowed |
| 07:46:41 | `targets/fiid-matchings/constructor_D.md` (re-read): `grep` for "(H1)", "(H2)", "Lemma T", then lines 136–175 and 263–298 (statements of (H1)–(H2), Lemma T, (H1\*)–(H2\*), Lemma T\*), for the comparison in §1.8 | allowed |
| 07:48–07:58 | M6 literature check (§8): web search snippets; the OpenAlex citation index (lists and abstracts of all works citing BKS, Weilacher, CJMST); arXiv API keyword queries; texts of arXiv 2606.11558, 2612.10338, 2310.20047, 2101.12577, 2401.13866 and of the Oberwolfach report 16/2026 grepped for "matching"; Weilacher's source re-grepped for Theorems 1–2, Proposition 1, Problems 1–4. All third-party texts were stored in, or moved at 07:58:52 and 08:04:35 to, `/tmp/blindA/web/` | literature |
| 07:59:57 | `targets/fiid-mapping-tori/blind_statements_A.md` (re-read: `grep` for the deliverables, then lines 55–75) | allowed |
| 08:00:21 | `problems/N196-…/problem.tex` (re-read: `grep` for "progress", "item", "verified", then lines 124–139, item (5)) | allowed |
| 08:01 | `/tmp/blindA/web/abstracts.json` (abstracts of the 16 citing works that mention matchings) | literature |
| 08:05:30–08:05:51 | While checking which files my 08:04:35 move had taken out of the shared tool-output folder outside the repository, I saw the first ≈110 characters of four files written there by another process: a commit listing about target N094, a paper on spectral projectors, and two lists of arXiv queries on nodal domains and excursion sets. None concerns this target or any forbidden file. I moved them back unread | not mine; returned |

Directory listings (file names only, no contents): `targets/` (07:27:33), the N196 problem folder (07:27:36). I checked at
07:27:46 that `targets/fiid-mapping-tori/blind_reconstruction_A.md` and `code_blind_A/` did not exist yet, and the sizes of
the four allowed files in `targets/fiid-matchings/`. No other file in `targets/fiid-mapping-tori/` was listed or opened.
No forbidden file was opened; no git command of any kind was run.

Files written: this file and `code_blind_A/{common.py, check_algebra.py, check_transition.py}`, created from 07:38:42 on
(§7).

---

## 0. Conventions and elementary facts

Γ = Γ_ρ = Zⁿ ⋊_ρ Z, (v,m)(w,m′) = (v + ρ^m w, m + m′), t = (0,1), h(v,m) = m, and χ := h mod 2 : Γ → Z/2. S is a finite
symmetric generating set with 1 ∉ S. Cay(Γ,S) has the edges {x, xs}, s ∈ S. Write d for its graph metric,
|g|_S = d(1,g), and B(F,r) = {x : d(x,F) ≤ r}. Left multiplication L_g : x ↦ gx is a graph automorphism, so d(gx,gy) = d(x,y).
A perfect matching is identified with a fixed-point-free involution μ of the vertex set with x⁻¹μ(x) ∈ S. For a matching P,
L_gP is the matching x ↦ g·P(g⁻¹x).

- **(G1)** (v,m)⁻¹ = (−ρ^{−m}v, −m).
- **(G2)** For g ∈ Γ and u ∈ Zⁿ: g(u,0)g⁻¹ = (ρ^{h(g)}u, 0). *Proof.* For g = (v,m): (v,m)(u,0) = (v + ρ^m u, m), and
  (v + ρ^m u, m)(−ρ^{−m}v, −m) = (ρ^m u, 0). □
- **(G3)** h is a surjective homomorphism with kernel Zⁿ ≅ Zⁿ × {0}, so χ is a surjective homomorphism. Γ is torsion-free:
  if h(g) ≠ 0 then h(g^j) = j·h(g) ≠ 0, and (v,0)^j = (jv,0).
- **(G4)** If ρ^k = I then t^k is central, and Λ := Zⁿ × kZ ≅ Z^{n+1} is a normal subgroup of index k.

**Columns and rungs.** Let a ∈ S be *odd* (χ(a) = 1). The *columns* are the left cosets C = g⟨a⟩. Each is a bi-infinite
a-path, because a has infinite order by (G3). Once a base point x_C ∈ C is fixed, *position j* on C is the vertex x_C a^j, and
χ(x_C a^j) = χ(x_C) + j. For π ∈ Z/2 the *rung matching* is R_π := {{x, xa} : χ(x) = π}, that is, R_π(x) = xa if χ(x) = π
and R_π(x) = xa⁻¹ otherwise. It is a perfect matching because χ(xa^{±1}) = χ(x) + 1. Moreover

  L_g R_π = R_{π+χ(g)},  since g·R_π(g⁻¹x) = xa^{±1}, with the sign + iff χ(g⁻¹x) = π, iff χ(x) = π + χ(g).

**Schreier graphs, orbit maps, relative parity.** Let Γ ↷ X be a free Borel action on a standard Borel space and 𝒢 = 𝒢_S(X)
(edges {z, s·z}). For z ∈ X the *orbit map* o_z(g) := g⁻¹·z is a bijection Γ → Γ·z by freeness, and it is a graph
isomorphism Cay(Γ,S) → 𝒢|_{Γ·z}. Indeed, o_z maps {g, gs} to {g⁻¹·z, s⁻¹·(g⁻¹·z)}. Conversely, {w, s·w} with w = o_z(g)
equals {o_z(g), o_z(gs⁻¹)}. Hence o_z is an isometry for the graph metrics, and o_{k·z} = o_z ∘ L_{k⁻¹}. For z, z′ in one
orbit put c(z,z′) := χ(g), where g is the unique element with g·z = z′. Then c(z,z″) = c(z,z′) + c(z′,z″), and
c(z, g·z) = χ(g). The map c is Borel on the orbit equivalence relation: {c = 0} = ⋃_{χ(g)=0} graph(z ↦ g·z).

**Lemma F (Borel(S) ⇒ FIID).** If Borel(S) holds, Cay(Γ,S) has an FIID perfect matching.
*Proof.* Let Ω = [0,1]^Γ with the product of Lebesgue measures and the shift (g·ω)(x) = ω(g⁻¹x). For g ≠ 1 the event
{g·ω = ω} is contained in {ω(g⁻¹) = ω(1)}, which is null. So the free part X := {ω : g·ω ≠ ω for all g ≠ 1} is a Γ-invariant
Borel set of full measure, and Γ ↷ X is a free Borel action on a standard Borel space. Let 𝓜 be a Borel perfect matching
of 𝒢_S(X). For ω ∈ X put Φ(ω) := {{x,xs} : {o_ω(x), o_ω(xs)} ∈ 𝓜}, and Φ(ω) := ∅ off X. Each event
{{x,xs} ∈ Φ(ω)} = {ω ∈ X : {x⁻¹·ω, s⁻¹x⁻¹·ω} ∈ 𝓜} is Borel, so Φ is measurable. Φ(ω) is a perfect matching of Cay(Γ,S)
for ω ∈ X, because o_ω is a graph isomorphism onto the component of ω. Equivariance: {x,xs} ∈ Φ(g·ω) iff
{x⁻¹g·ω, s⁻¹x⁻¹g·ω} ∈ 𝓜 iff {g⁻¹x, g⁻¹xs} ∈ Φ(ω) iff {x,xs} ∈ g·Φ(ω). □

(The brief states this implication as part of the setting. The proof is included only for completeness.)

---

## 1. M1 — VALID (own proof)

**Claim M1.** Assume (R). If S contains a with h(a) = ±1 and an even b ∉ ⟨a⟩, then Borel(S) holds, and hence Cay(Γ_ρ,S) has
an FIID perfect matching. In particular this holds for S = {t^{±1}, e^{±1}} with e a cyclic vector (here a = t, b = e), and so
for comp(Φ₁₂) and comp(Φ₅) with e = e₁.

The proof has four steps:

1. Import an asymptotic-separation partition from CJMST (Fact I).
2. Prove a toggle rule on one column (Lemma 1).
3. Show that a *block system* (a partition of the a-columns into blocks of 2 or 4, with gadgets of both parities) gives a
   transition lemma (Lemma 2).
4. Glue local phases along the partition (Lemma 3).

The geometric input is Proposition 4: under (R), blocks of four columns exist. Blocks of two do not always exist (M5).

### 1.1 Import (Fact I): asymptotic separation index ≤ 1

**Fact I.** Let ρ ∈ GL_n(Z) have finite order. For every finite symmetric generating set S of Γ_ρ, every free Borel action
Γ_ρ ↷ X on a standard Borel space, and every N ≥ 1, there is a Borel partition X = U ⊔ V such that every connected
component of 𝒢^{≤N}[U] and of 𝒢^{≤N}[V] is finite. Here 𝒢^{≤N} joins two points at 𝒢_S-distance in [1, N].

*Source and hypotheses* (CJMST = Conley–Jackson–Marks–Seward–Tucker-Drob, arXiv:2009.06721, numbering checked in the
source):

- **Theorem 1.3 (= Theorem 6.4)**, verbatim: "Let G be a countable group admitting a normal series where each quotient of
  consecutive terms is a finite group, an increasing union of characteristic finite subgroups, or a torsion-free abelian group
  with finite Q-rank, except the top quotient can be any group of uniform local polynomial volume-growth or the lamplighter
  group Z₂ ≀ Z. If X is a standard Borel space and G ↷ X is a free Borel action, then asdim_B(G ↷ X) = asdim(G) < ∞."
  - *Check.* Use the series {1} ◁ Zⁿ ◁ Γ_ρ. The quotients Zⁿ and Γ_ρ/Zⁿ ≅ Z are torsion-free abelian of Q-rank n and 1.
    Γ_ρ is countable, and the action is free and Borel.
- **Theorem 4.8(a)**, verbatim: "Let (X, ρ) be a Borel extended metric space with E_ρ countable. (a) If asdim_B(X, ρ) < ∞
  then asi(X, ρ) ≤ 1."
  - *Check.* Following CJMST §2.1, take τ_A(g,h) = least n with gh⁻¹ ∈ Aⁿ, for A = S ∪ {1}. This is a proper
    right-invariant metric on Γ. Let ρ_{τ_A}(x,y) = min{τ_A(1,g) : g·x = y}. Then ρ_{τ_A}(x,y) is the least n with
    y ∈ Aⁿ·x, which is exactly the graph distance of 𝒢_S(X).
  - It is Borel: {ρ_{τ_A} ≤ n} is a finite union of graphs of the Borel maps z ↦ g·z. Its relation E_ρ is the orbit
    relation, which is countable.
  - CJMST define asdim_B(G ↷ X) := asdim_B(X, ρ_τ) for any proper right-invariant τ (§3, after Def. 3.2, where they state that
    the value does not depend on τ). So Theorem 1.3 gives asdim_B(X, ρ_{τ_A}) < ∞, and Theorem 4.8(a) gives
    asi(X, ρ_{τ_A}) ≤ 1.
- **Lemma 3.1(2′) and Definition 3.2**: asi(X,ρ) ≤ 1 means that for every r > 0 there are Borel U₀, U₁ covering X such that
  the walk relations (U_i)_r are *bounded*, that is, every class has finite ρ-diameter (§2.1).
  - Apply this with r = N, U := U₀ and V := U₁ ∖ U₀. A walk inside V is a walk inside U₁, so the classes for V are still
    bounded. The classes are exactly the components of 𝒢^{≤N}[U] and 𝒢^{≤N}[V].
  - Since 𝒢 has degree ≤ |S|, a set of finite diameter in one orbit is finite.
- *Alternative route.* Γ_ρ is virtually Z^{n+1} by (G4), and every finitely generated subgroup has polynomial growth of
  degree ≤ n+1. **Corollary 5.5** ("If G is a countable group having uniform local polynomial volume-growth of degree d …
  then asdim_B(G ↷ X) < 2·5^d < ∞") gives the same input. □

The relations E_U = (U)_N and E_V = (V)_N are Borel by CJMST **Lemma 2.4**(b), applied with the finite set
A = {g : |g|_S ≤ N}. Their classes are finite, so they have Borel selectors [Kechris, *Classical Descriptive Set Theory*,
Thm. 12.16], as recalled in CJMST §2.2.

### 1.2 Lemma 1 (toggle rule on one column)

**Lemma 1.** Let C be a column with positions y(j) = x_C a^j. Let p₁ < ⋯ < p_s be integers with χ(y(p_i)) = π_i and
π_{i+1} = π_i + 1, so the parities alternate. Use the following a-edges on C:

- the pairs of R_{π₁} lying below p₁;
- for i < s, the pairs of R_{π_i+1} lying strictly between p_i and p_{i+1};
- the pairs of R_{π_s+1} lying above p_s.

Together they form a perfect matching of C ∖ {y(p₁), …, y(p_s)}. In words: *a hole y(p) with χ(y(p)) = π switches the phase
from R_π below to R_{π+1} above.*

*Proof.* On C, R_π contains {y(j), y(j+1)} iff χ(y(j)) = π.

- Below p₁: χ(y(j)) = π₁ iff j ≡ p₁ (mod 2). So the R_{π₁}-pairs (p₁−2, p₁−1), (p₁−4, p₁−3), … cover exactly the
  positions < p₁.
- Between p_i and p_{i+1}: χ(y(j)) = π_i + 1 iff j ≡ p_i + 1. So the pairs are (p_i+1, p_i+2), …. Since
  χ(y(p_{i+1})) = π_i + 1, the integer p_{i+1} − p_i is odd. Hence the last pair is (p_{i+1}−2, p_{i+1}−1), and the
  positions strictly between are covered exactly.
- Above p_s the argument is the same. □

### 1.3 Block systems and Lemma 2 (transition lemma)

**Definition.** Let a ∈ S be odd. A *block system* for (S,a) with constants D, W ∈ N consists of a partition 𝔅 of the set of
columns Γ/⟨a⟩ into finite blocks and a base point x_C ∈ C on every column, such that:

- **(B1)** d(x_C a^j, x_{C′} a^j) ≤ D for every block Q, all C, C′ ∈ Q and all j ∈ Z;
- **(B2)** for every block Q, every π ∈ Z/2 and every α ∈ Z there are positions p_C ∈ [α, α+W) (one for each C ∈ Q) with
  χ(x_C a^{p_C}) = π for all C ∈ Q, such that the |Q| points x_C a^{p_C} are perfectly matched by edges of Cay(Γ,S).
  This configuration is a *gadget of type π* for Q in the window [α, α+W).

**Lemma 2 (transition).** Assume a block system for (S,a) with constants D, W, and put r := W + D + 1. For every finite
F ⊂ Γ and every π ∈ Z/2 there is a perfect matching M of Cay(Γ,S) with M(x) = R_π(x) for x ∈ F and M(x) = R_{π+1}(x) for
x ∉ B(F, r).

*Proof.* First take π = 0, and put D₀ := W + 1.

*Active blocks and intervals.* For a block Q let H_Q := {j ∈ Z : x_C a^j ∈ F for some C ∈ Q}. These sets are finite, and only
finitely many are nonempty. For each Q with H_Q ≠ ∅, the set ⋃_{j∈H_Q} [j−D₀, j+D₀] is a disjoint union of finitely many
maximal integer intervals J = [α_J, β_J]. Each J is a union of the intervals [j−D₀, j+D₀] with j ∈ H_Q ∩ J. Hence
α_J + D₀ ≤ j ≤ β_J − D₀ for those j, and β_J − α_J ≥ 2D₀.

*Gadgets.* For each such J, take from (B2):

- a gadget of type 1 for Q with positions p_C ∈ [α_J, α_J + W);
- a gadget of type 0 with positions q_C ∈ [β_J − W + 1, β_J].

For every j ∈ H_Q ∩ J we have p_C ≤ α_J + W − 1 = α_J + D₀ − 2 ≤ j − 2 and q_C ≥ β_J − W + 1 = β_J − D₀ + 2 ≥ j + 2.

*The matching M.* M consists of three parts.

- The gadget edges of all chosen gadgets.
- On each column C of an active block, the matching of Lemma 1 with holes {p_C^J, q_C^J : J}. In increasing order these are
  p^{J₁} < q^{J₁} < p^{J₂} < ⋯, with parities 1, 0, 1, 0, …, which alternate. So C carries R₁ below the first hole, R₀ on
  each segment (p^J, q^J), and R₁ elsewhere.
- R₁ on all columns of inactive blocks.

Every vertex lies on exactly one column. A hole is covered by exactly one gadget edge, because each gadget matches its own
|Q| points perfectly and the chosen gadgets are disjoint. Every other vertex is covered by exactly one a-edge of its column
(Lemma 1). So M is a perfect matching.

*M = R₀ on F.* Let x = x_C a^j ∈ F, with j ∈ H_Q ∩ J. Then p_C^J ≤ j − 2 and q_C^J ≥ j + 2. So x and both its a-neighbours
lie strictly inside the R₀-segment, and M(x) = R₀(x).

*M = R₁ off B(F, r).* If M(x) ≠ R₁(x), then x = x_C a^i with C in an active block Q and i ∈ [p_C^J, q_C^J] ⊂ J for some J.
Outside these segments Lemma 1 uses R₁-pairs whose two ends are both outside. Pick j ∈ H_Q ∩ J with |i − j| ≤ D₀ and
C′ ∈ Q with x_{C′} a^j ∈ F. By (B1) and a ∈ S,

  d(x, F) ≤ d(x_C a^i, x_C a^j) + d(x_C a^j, x_{C′} a^j) ≤ D₀ + D = r,

so x ∈ B(F, r), where B(F, r) denotes the closed ball {x : d(x, F) ≤ r}.

*The case π = 1.* Apply the case π = 0 to a⁻¹F to get M′, and take M := L_a M′. Then L_a R₀ = R₁ and L_a R₁ = R₀. For x ∈ F,
M(x) = a·R₀(a⁻¹x) = R₁(x). For x ∉ B(F,r) we have a⁻¹x ∉ B(a⁻¹F, r), so M(x) = R₀(x). □

### 1.4 Lemma 3 (gluing)

**Lemma 3.** Let a ∈ S be odd and assume the conclusion of Lemma 2 for some r ≥ 1; call it (TL_r). Put N := 2r + 2. Let
Γ ↷ X be a free Borel action and X = U ⊔ V a Borel partition such that all components of 𝒢^{≤N}[U] and 𝒢^{≤N}[V] are
finite. Then 𝒢 = 𝒢_S(X) has a Borel perfect matching.

*Proof.* Let K(z) denote the E_U-class of z ∈ U and L(z) the E_V-class of z ∈ V. These are finite. Distinct E_U-classes are at
𝒢-distance > N, and so are distinct E_V-classes. Let x(z) := ς_U(z) and y(z) := ς_V(z), where ς_U and ς_V are Borel selectors
(§1.1).

*Step 1 (rule on U).* For z ∈ U let μ(z) := a⁻¹·z if c(z, x(z)) = 0, and μ(z) := a·z if c(z, x(z)) = 1. This is Borel, since
{z ∈ U : c(z,x(z)) = 0} = ⋃_{χ(g)=0} {z ∈ U : g·z = x(z)}. Each {z, μ(z)} is an edge of 𝒢, since a^{±1} ∈ S.

*The pairs form a matching.* Fix a class K with base point x and put φ(w) := c(w, x) on its orbit. For w ∈ K we have
φ(a^{∓1}·w) = φ(w) + 1. Moreover μ(w) = a⁻¹·w if φ(w) = 0, and μ(w) = a·w if φ(w) = 1. So μ on K is the restriction of the
perfect matching {{w, a⁻¹·w} : φ(w) = 0} of the orbit, namely o_x(R₀). If two points z ≠ z′ of U had overlapping pairs,
then d(z,z′) ≤ 2 ≤ N, so K(z) = K(z′). Both pairs would then belong to the single matching o_x(R₀), so they would coincide.

Let M_U be this partial matching. It covers U ∪ μ(U), and μ(U) ∩ V is Borel. Put V_free := V ∖ μ(U).

*Step 2 (each L_free can be perfectly matched).* Fix an E_V-class L with base point y, and put L_free := L ∩ V_free. Let
K₁, …, K_m be the E_U-classes at distance ≤ 1 from L, with base points x_i. Work in the coordinates o_y. Put
F_i := o_y⁻¹(K_i), which is finite, and δ_i := c(y, x_i). Since o_y is an isometry, d(F_i, F_j) > N for i ≠ j.

*The U-rule in these coordinates.* For z = o_y(g) ∈ K_i we have g·z = y, so c(z, x_i) = χ(g) + δ_i. Therefore
μ(z) = a⁻¹·z = o_y(ga) when χ(g) = δ_i, and μ(z) = a·z = o_y(ga⁻¹) otherwise. That is,

  μ(o_y(g)) = o_y(R_{δ_i}(g)) for g ∈ F_i.   (∗)

*An auxiliary matching P.* For each i with δ_i = 1 take M_i from (TL_r) with M_i = R₁ on F_i and M_i = R₀ off B(F_i, r).
Define P(g) := M_i(g) if g ∈ B(F_i, r) for such an i, and P(g) := R₀(g) otherwise. The index i is unique, since N > 2r.

*P is a perfect matching.*

- Let g ∈ B(F_i,r) and g′ := M_i(g). If g′ ∈ B(F_i,r), then P(g′) = g. Otherwise d(g′,F_i) = r+1. Then g′ lies in no other
  ball, because d(F_i,F_j) > 2r+1, and M_i(g′) = R₀(g′). Hence P(g′) = R₀(g′) = M_i(g′) = g.
- Let g lie in no ball and g′ := R₀(g). If g′ lies in no ball, P(g′) = g. If g′ ∈ B(F_i,r) with δ_i = 1, then g ∉ B(F_i,r)
  gives M_i(g) = R₀(g) = g′. Hence P(g′) = M_i(g′) = g.
- On F_i we have P = R_{δ_i}: if δ_i = 1, P = M_i = R₁ there; if δ_i = 0, F_i is far from all balls, so P = R₀ there.

By (∗), the transported matching P_y := o_y(P) is a perfect matching of the orbit with P_y = μ on K₁ ∪ ⋯ ∪ K_m.

*P_y maps L_free into L_free.* Let z ∈ L_free and w := P_y(z).

- If w ∈ U, then w ∈ K_i for some i, and P_y(w) = μ(w). So z = μ(w) ∈ μ(U), which is impossible.
- So w ∈ V, and d(z,w) = 1 ≤ N gives w ∈ L.
- If w = μ(u) with u ∈ U, then u is adjacent to L, so u ∈ K_i for some i. Then P_y(u) = μ(u) = w = P_y(z), hence u = z ∈ V,
  which is impossible.

So w ∈ L_free, and P_y restricts to a perfect matching of 𝒢[L_free].

*Step 3 (Borel choice).* Fix a Borel linear order ≺ of X. For each class L, choose the least perfect matching of 𝒢[L_free],
comparing sorted edge lists lexicographically with respect to ≺. Let M be the union of M_U and these matchings. Every point
lies in exactly one of U, μ(U) ∩ V, or some L_free, so M is a perfect matching of 𝒢.

M is Borel. For s ∈ S, the set {z ∈ V_free : M(z) = s·z} is the union, over finite A ⊂ Γ with 1 ∈ A, of the sets of z with
L(z) = A·z for which the least perfect matching of the free part of A·z pairs z with s·z. For fixed A this is a Boolean
combination of conditions "g·z ∈ U", "g·z ∈ V", "g·z ∈ μ(U)" and "g·z ≺ g′·z" with g, g′ in the finite set
{|g|_S ≤ N+1}·A. ("L(z) = A·z" means that A·z ⊂ V, that A·z is connected in 𝒢^{≤N}, and that every point of V within
distance N of A·z lies in A·z.) All these conditions are Borel. □

### 1.5 Proposition 4 (four-column blocks under (R))

**Proposition 4.** Assume (R). Let a, b ∈ S with h(a) = 1, b even, h(b) = m′, and b ∉ ⟨a⟩. Then (S,a) has a block system
with blocks of four columns, W = 2|m′| + 2k, and D = max{|(ρ^i d, 0)|_S : 0 ≤ i < k, d ∈ Δ}, where Δ is the finite set of
differences of the vectors ε₀U₀ + ε₁U₁, ε ∈ {0,1}².

*Proof.*

*Columns.* Write a = (w,1). Every coset g⟨a⟩ contains exactly one element (v,0), since h(ga^j) = h(g) + j. So the columns are
C_v = {x_v a^j : j ∈ Z} with x_v := (v,0), v ∈ Zⁿ. Then h(x_v a^j) = j and χ(x_v a^j) = j mod 2.

*b-edges.* b a^{−m′} has h = 0, so b a^{−m′} = (U, 0) for some U ∈ Zⁿ, and U ≠ 0 because b ∉ ⟨a⟩. By (G2),

  x_v a^j · b = x_v (a^j (U,0) a^{−j}) a^{j+m′} = (v + ρ^j U, 0) a^{j+m′} = x_{v+ρ^jU} a^{j+m′}.   (E1)

So position j of C_v is b-adjacent to position j + m′ of C_{v+ρ^jU}.

*U₀ and U₁ are independent.* Put U₀ := U and U₁ := ρU. They are linearly independent over Q. Otherwise ρU = λU with λ ∈ Q,
so λ would be a real eigenvalue of ρ, which M0 (§4) excludes under (R). So Λ₂ := ZU₀ + ZU₁ has rank 2.

*Blocks.* Let T := (a set of representatives of Zⁿ/Λ₂) + 2ZU₀ + 2ZU₁. Every v ∈ Zⁿ is uniquely q + ε₀U₀ + ε₁U₁ with q ∈ T
and ε ∈ {0,1}². So the blocks Q_q := {C_q, C_{q+U₀}, C_{q+U₁}, C_{q+U₀+U₁}}, q ∈ T, partition the columns, each into four
distinct columns.

*(B1).* For d ∈ Δ, x_v⁻¹x_{v+d} = (d,0). So d(x_v a^j, x_{v+d} a^j) = |a^{−j}(d,0)a^j|_S = |(ρ^{−j}d, 0)|_S by (G2). This
depends only on j mod k, so it is at most D.

*(B2).* Let α ∈ Z and choose j ∈ [α+|m′|, α+|m′|+2k).

- *Type 0*: take j ≡ 0 (mod 2k), so ρ^j = I and j is even. By (E1),

    x_q a^j ~ x_{q+U₀} a^{j+m′}  and  x_{q+U₁} a^j ~ x_{q+U₁+U₀} a^{j+m′}.

- *Type 1*: take j ≡ 1 (mod 2k), so ρ^j = ρ and j is odd. By (E1),

    x_q a^j ~ x_{q+U₁} a^{j+m′}  and  x_{q+U₀} a^j ~ x_{q+U₀+U₁} a^{j+m′}.

In both cases each of the four columns contains exactly one of the four points. All four points have χ ≡ j (mod 2), because
m′ is even. All positions lie in [α, α + 2|m′| + 2k). □

### 1.6 Proof of M1

Replace a by a⁻¹ if h(a) = −1. Both lie in S and generate the same subgroup.

1. Proposition 4 gives a block system with constants D and W.
2. Lemma 2 gives (TL_r) with r = W + D + 1.
3. Fact I, applied with N = 2r + 2, gives the partition X = U ⊔ V for any free Borel action.
4. Lemma 3 gives a Borel perfect matching of 𝒢_S(X). This is Borel(S).
5. Lemma F gives the FIID perfect matching.

For S = {t^{±1}, e^{±1}}: take a = t and b = (e,0), which is even and lies outside ⟨t⟩ since e ≠ 0. A cyclic vector is not
even needed for the matching; it only makes S generate Γ. □

*Remark (where (R) is used).* The proof uses (R) only to know that ρ has no real eigenvalue, so that U and ρU are independent.
If ρU = ±U, pairs {C_q, C_{q+U}} work directly: by (E1), the two columns are b-joined at every position.

### 1.7 The test cases

**comp(Φ₁₂), e = e₁.**

- *The matrix.* Φ₁₂ = x⁴ − x² + 1, so ρe₁ = e₂, ρe₂ = e₃, ρe₃ = e₄ and ρe₄ = −e₁ + e₃, with k = 12 and ρ⁶ = −I.
- *The setup.* S = {t^{±1}, e₁^{±1}}, a = t, b = (e₁,0), m′ = 0, U₀ = e₁, U₁ = e₂. The columns are κ_v = {(v,j) : j ∈ Z}.
  The e₁-edges are (v,j) ~ (v + ρ^j e₁, j).
  - By M5, κ_v and κ_{v±e₁} are joined only at heights j ≡ 0 (mod 6), which are all even.
  - κ_v and κ_{v±e₂} are joined only at heights j ≡ 1 (mod 6), which are all odd.
- *Blocks.* {(2c₁+ε₁, 2c₂+ε₂, c₃, c₄) : ε ∈ {0,1}²}, for (c₁, c₂, c₃, c₄) ∈ Z⁴.
- *Type-0 gadget* at height j ∈ 24Z:

    (q,j) ~ (q+e₁,j)  and  (q+e₂,j) ~ (q+e₂+e₁,j).

- *Type-1 gadget* at height j ∈ 1+24Z:

    (q,j) ~ (q+e₂,j)  and  (q+e₁,j) ~ (q+e₁+e₂,j).

- *Constants.* W = 24, and D = 8, computed exactly by breadth-first search (§7, `check_transition.py`). Hence r = 33 and
  N = 68. (A crude a priori bound is D ≤ 10: since ρ⁶ = −I, (ρ^i d, 0) = t^{i′}(±d,0)t^{−i′} with |i′| ≤ 3, and
  |(d,0)|_S ≤ 4 for d ∈ Δ.)
- *Picture of the transition.* On each active block, all four columns switch from R₁ to R₀ at a type-1 gadget below F and
  back to R₁ at a type-0 gadget above F.

**comp(Φ₅), e = e₁.**

- *The matrix.* Φ₅ = x⁴ + x³ + x² + x + 1 and k = 5.
- *The construction.* The same four-column blocks work, with type-0 gadgets at 10Z, type-1 gadgets at 1+10Z, and W = 10.
- *A simpler option, since k is odd.* The pairs {κ_q, κ_{q+e₁}} (q ∈ 2Ze₁ + Ze₂ + Ze₃ + Ze₄) are joined at every height
  j ∈ 5Z, and these heights have both parities. So blocks of size two with W = 10 already form a block system.

### 1.8 Comparison with the verified n = 2 material

The verified switching Lemma T of `constructor_D.md` needs hypothesis (H2): a pairing of the columns in which every pair has
*switch edges of both types* π = 0, 1 in every window of ℓ consecutive positions.

For ρ = comp(Φ₁₂) and S = {t^{±1}, e^{±1}}, the odd generators are only t^{±1}, so the columns must be the κ_v. By M5 (§6),
any two columns are joined only at heights of a single parity, so (H2)(b) fails for every pairing and Lemma T does not
apply. (I did not try to fit the bridged variant Lemma T\* to this case.)

The fix used here is to let *all four columns of a block switch together*. The two e₁-pairs of a block switch at even
heights, and the two e₂-pairs switch at odd heights. Lemma 1 only requires the holes on each single column to alternate in
parity, and Lemma 2 never needs a pair with both parities. Lemmas 1–3 are proved above from scratch.

---

## 2. M2 — VALID (own proof)

**Claim M2.** Assume (R). If S contains an odd element a and a translation b, then Borel(S) holds, and hence there is an FIID
perfect matching.

**Proposition 5 (block system for M2).** Let a = (w,m) ∈ S with m odd, and b = (u,0) ∈ S with u ≠ 0. Then (S,a) has a block
system with blocks of 2 or 4 columns and W = 2k. Its constant D is max{|(ρ^i d, 0)|_S : 0 ≤ i < k, d ∈ Δ′}, where Δ′ is the
finite set of differences of vectors inside one block.

*Proof.*

*Columns.* Every coset g⟨a⟩ contains exactly one element with h ∈ {0, …, |m|−1}, since h(ga^j) = h(g) + jm. So the
columns are indexed by (v,r) ∈ Zⁿ × {0, …, |m|−1}, with base point x_{(v,r)} := (v,r). Position j is (v,r)a^j; it has
h = r + jm and χ = r + j (mod 2), because m is odd.

*b-edges.* By (G2),

  (v,r)a^j · b = (v,r)(a^j(u,0)a^{−j})a^j = (v,r)(ρ^{jm}u, 0)a^j = (v + ρ^{r+jm}u, r)a^j.   (E2)

So position j of C_{(v,r)} is b-adjacent to position j of C_{(v+ρ^{r+jm}u, r)}, which lies on the same sheet r. Fix r and put
U₀ := ρ^r u and U₁ := ρ^{r+m}u = ρ^m U₀. For j ≡ 0 (mod 2k) we have ρ^{r+jm} = ρ^r, and for j ≡ 1 (mod 2k) we have
ρ^{r+jm} = ρ^{r+m}.

*Case (i): U₀ and U₁ are linearly independent.*

- Use blocks of four on sheet r, {C_{(q+ε₀U₀+ε₁U₁, r)} : ε ∈ {0,1}²}, with q in (representatives of Zⁿ/(ZU₀+ZU₁))
  + 2ZU₀ + 2ZU₁, exactly as in Proposition 4.
- At j ≡ 0 (mod 2k): (q,r)a^j ~ (q+U₀,r)a^j and (q+U₁,r)a^j ~ (q+U₁+U₀,r)a^j. The holes have χ = r.
- At j ≡ 1 (mod 2k): (q,r)a^j ~ (q+U₁,r)a^j and (q+U₀,r)a^j ~ (q+U₀+U₁,r)a^j. The holes have χ = r + 1.
- Every window of 2k consecutive integers contains both kinds of j.

*Case (ii): U₀ and U₁ are dependent.*

- Then U₁ = λU₀ with λ ∈ Q an eigenvalue of ρ^m, which has finite order. So λ is a rational root of unity, ε := λ = ±1, and
  ρ^{r+jm}u = (ρ^m)^j U₀ = ε^j U₀ for all j.
- Use blocks of two, {C_{(q,r)}, C_{(q+U₀,r)}}, with q in (representatives of Zⁿ/ZU₀) + 2ZU₀.
- At every position j the two columns are b-adjacent at position j. If ε^j = 1, then (q,r)a^j ~ (q+U₀,r)a^j by (E2). If
  ε^j = −1, then (q+U₀,r)a^j ~ (q+U₀−U₀,r)a^j = (q,r)a^j.
- The two holes have χ = r + j, so any two consecutive j give both types, and W = 2 suffices.

*(B1).* (v,r)⁻¹(v+d,r) = (ρ^{−r}d, 0), so d((v,r)a^j, (v+d,r)a^j) = |a^{−j}(ρ^{−r}d,0)a^j|_S = |(ρ^{−r−jm}d, 0)|_S. This
depends only on (r + jm) mod k. There are finitely many sheets, so the constants are uniform. □

*Proof of M2.* Proposition 5, then Lemma 2, Fact I (with N = 2r+2), Lemma 3 and Lemma F, exactly as in §1.6. □

*Remarks.*

- If h(a) = ±1, M2 is a special case of M1 (a translation is even and lies outside ⟨a⟩). M2 is new for |h(a)| ≥ 3.
- The proof uses neither the parity of det(I − ρ) nor n ≥ 4.
- Case (ii) does occur. For example, for comp(Φ₁₀), a = t⁵ and b = e₁ we have ρ⁵ = −I, so every u is an eigenvector of ρ^m.
- For comp(Φ₁₂) and odd m, case (ii) never occurs, by the eigenvalue argument of M5.

---

## 3. M3 — VALID (own deduction from BKS Theorem 1.4)

**Claim M3.** Assume (R). If H := ⟨S_odd⟩ is not cyclic, then Cay(Γ_ρ, S) has an FIID perfect matching.

*Proof.*

1. *Cay(H, S_odd) is a bipartite Cayley graph of H.* S_odd is finite, symmetric (χ(s⁻¹) = χ(s)) and generates H by
   definition, and 1 ∉ S_odd. Since χ(xs) = χ(x) + 1 for s ∈ S_odd, χ|_H is a proper 2-colouring.
2. *H is finitely generated, and H is not ≅ Z ⋉ Δ with Δ finite of odd order.* H is torsion-free by (G3), so such a finite
   normal Δ would be trivial and H ≅ Z, which is cyclic. This contradicts the hypothesis.
3. *Apply BKS.* BKS (Bowen–Kun–Sabok, arXiv:2106.01988) **Theorem 1.4**, verbatim: "Let Γ be a finitely generated group.
   • If Γ is isomorphic to Z ⋉ Δ for a finite normal subgroup Δ of odd order, then no bipartite Cayley graph of Γ admits a
   factor of iid perfect matching a.s. • Else, if Γ is not isomorphic to Z ⋉ Δ for a finite normal subgroup Δ of odd order,
   then every bipartite Cayley graph of Γ admits a factor of iid perfect matching a.s."
   - Its definition (§1), verbatim: "A Cayley graph G of Γ admits a factor of iid perfect matching if there is a Γ-invariant
     measure on the set of perfect matchings of G which is a factor of the Bernoulli shift."
   - By steps 1 and 2, the second bullet applies to H and S_odd. It gives a measurable H-equivariant
     Ψ : [0,1]^H → {edge sets} that is a.s. a perfect matching of Cay(H, S_odd).
   - Whether a Cayley graph uses edges {x,xs} or {x,sx} is immaterial: x ↦ x⁻¹ maps one convention to the other and
     conjugates left translations into right translations.
4. *Lift to Γ.* The S_odd-edges of Cay(Γ,S) form the disjoint union, over left cosets gH, of copies of Cay(H,S_odd), via
   y ↦ g⁻¹y.
   - For ω ∈ [0,1]^Γ put ω_g(η) := ω(gη) for η ∈ H, and Φ(ω) := ⋃_{gH} g·Ψ(ω_g).
   - *Independence of the representative.* For g′ = gη₀ we have ω_{g′} = η₀⁻¹·ω_g. By equivariance of Ψ,
     g′Ψ(ω_{g′}) = gΨ(ω_g).
   - *Γ-equivariance.* (γ·ω)_g = ω_{γ⁻¹g}, so reindexing the cosets gives Φ(γ·ω) = γ·Φ(ω).
   - *Perfect matching a.s.* Each ω_g is i.i.d. uniform on H and there are countably many cosets, so a.s. every Ψ(ω_g) is a
     perfect matching. Then Φ(ω) is a perfect matching of a spanning subgraph of Cay(Γ,S), hence of Cay(Γ,S). Φ is
     measurable. □

No Borel statement follows, since BKS is a measure-theoretic result. This confirms the part of M6 that says M3 is a direct
consequence of BKS Theorem 1.4, with the routine coset lift above.

---

## 4. M0 — VALID (own proof)

**Claim M0.** For ρ ∈ GL_n(Z) of finite order (n ≥ 1): dim_{F₂} H₁(Γ_ρ;F₂) = 1 iff (R). Under (R), ρ has no real eigenvalue
and n is even.

*Proof.*

*(a) The abelianisation.* t(v,0)t⁻¹(v,0)⁻¹ = ((ρ−I)v, 0), so (ρ−I)Zⁿ ⊂ [Γ,Γ]. Conversely, (ρ−I)Zⁿ is ρ-invariant, hence
normal. The quotient by it is (Zⁿ/(ρ−I)Zⁿ) ⋊ Z, and ρ acts trivially on Zⁿ/(ρ−I)Zⁿ, so the quotient is abelian. Hence
H₁(Γ;Z) = Γ^{ab} ≅ Zⁿ/(ρ−I)Zⁿ ⊕ Z. By universal coefficients (H₀ is free),
H₁(Γ;F₂) ≅ H₁(Γ;Z) ⊗ F₂ ≅ F₂ⁿ/(ρ̄−I)F₂ⁿ ⊕ F₂. Its dimension is 1 + n − rank_{F₂}(ρ̄ − I), which equals 1 iff det(I − ρ) is
odd.

*(b) Oddness of det(I − ρ) is equivalent to (R).* If det(I−ρ) is odd, then 1 is not an eigenvalue, so ρ ≠ I and k ≥ 2.
Also n ≠ 1, since for n = 1 we have ρ = ±1 and det(I−ρ) ∈ {0, 2}. So (R) holds. The converse is part of (R).

*(c) No real eigenvalue.* The eigenvalues of ρ are roots of unity, and the real ones are ±1. The value 1 is excluded by (R).
If −1 were an eigenvalue, take a primitive v ∈ Zⁿ with ρv = −v. Then (I−ρ)v = 2v ≡ 0 (mod 2) while v ≢ 0 (mod 2), so
det(I−ρ) would be even. A real characteristic polynomial without real roots has even degree, so n is even. □

*Cross-check.* det(I−ρ) = ∏_d Φ_d(1)^{m_d}, where χ_ρ = ∏Φ_d^{m_d}. Here Φ₁(1) = 0, Φ_{p^a}(1) = p, and Φ_d(1) = 1 when d
has two distinct prime factors. So (R) holds iff no Φ_d with d a power of 2 divides χ_ρ.

- Excluded: comp(Φ₄) (the quarter turn) and comp(Φ₈).
- Allowed: comp(Φ₅) (Φ₅(1) = 5), comp(Φ₇) (7), comp(Φ₉) (3), comp(Φ₃) ⊕ comp(Φ₆) (3·1), comp(Φ₁₀) and comp(Φ₁₂) (1).

*Caveat (degenerate case).* For n = 0, Γ = Z and dim H₁ = 1, but n ≥ 2 fails. The equivalence needs n ≥ 1, which the brief
implicitly assumes.

*Evidence.* `check_algebra.py` tests 192 finite-order matrices with n ≤ 6: block sums of cyclotomic companions, companions
of squarefree products, and random unimodular conjugates. The equivalence holds for all of them. 47 satisfy (R), and all of
those have n even and no eigenvalue ±1.

---

## 5. M4 — VALID (a), (b), (c) (own proofs)

Throughout, "covered by M1" means: some a ∈ S has h(a) = ±1 and some even b ∈ S lies outside ⟨a⟩. "Covered by M2" means: S
contains an odd element and a translation. "Covered by M3" means: ⟨S_odd⟩ is not cyclic.

Two preliminary facts.

- S_odd ≠ ∅, since otherwise S ⊂ ker χ, a proper subgroup.
- Γ is torsion-free by (G3), so ⟨S_odd⟩ is cyclic iff it is infinite cyclic.

**(a)** *(⇐)* Suppose S has no translation, no element with h = ±1, and ⟨S_odd⟩ is infinite cyclic. Then M1, M2 and M3 do
not apply, by their definitions.

*(⇒)* Suppose none of them applies.

- Since M3 fails, ⟨S_odd⟩ = ⟨c⟩ is infinite cyclic.
- Since M2 fails and S_odd ≠ ∅, S contains no translation.
- Suppose some a ∈ S had h(a) = ±1. Then a ∈ S_odd, so a = c^ℓ with ℓ·h(c) = ±1. Hence ℓ = ±1 and ⟨a⟩ = ⟨S_odd⟩. Since M1
  fails, every even b ∈ S lies in ⟨a⟩, and every odd element of S lies in ⟨S_odd⟩ = ⟨a⟩. So Γ = ⟨S⟩ = ⟨a⟩ would be cyclic.
  This is impossible, because Γ ⊃ Zⁿ with n ≥ 2. □

**(b)** Put g := (e,3) = et³ and f := (e,4) = et⁴.

- By (G1), g⁻¹f = (−ρ^{−3}e, −3)(e,4) = (0,1) = t, and g·t⁻³ = (e,0). So ⟨S_e⟩ contains t and (e,0).
- Hence it contains t^j(e,0)t^{−j} = (ρ^j e, 0) for all j. Since e is cyclic, these span Zⁿ. So ⟨S_e⟩ = Γ.
- S_e has h-values ±3 and ±4. So it contains no translation and no element of exponent ±1, and S_odd = {g^{±1}} generates
  the infinite cyclic group ⟨g⟩.
- By (a) (or directly from the three definitions), S_e is covered by none of M1–M3. □

**(c)** Suppose Γ = ⟨x, y⟩.

- *Reduce to h-values (1, 0).* The Nielsen moves (x,y) ↦ (x, yx^{±1}), (x⁻¹, y), (y, x) preserve generation, and they act on
  (h(x), h(y)) as the Euclidean algorithm. Since h is onto, gcd(h(x), h(y)) = 1. So we may assume a generating pair (a, c)
  with h(a) = 1 and h(c) = 0, that is, a = (w,1) and c = (u,0).
- *The translation part is cyclic.* By (G2), a^j c a^{−j} = (ρ^j u, 0). So N := {(p(ρ)u, 0) : p ∈ Z[x]} = Z[ρ]u × {0} is
  normalised by a and c (note ρ⁻¹ = ρ^{k−1}), hence normal in Γ. It contains c, so Γ = N⟨a⟩.
- An element n·a^j with n ∈ N has h = j. So Zⁿ × {0} = Γ ∩ ker h = N, and Zⁿ = Z[ρ]u is a cyclic Z[ρ]-module. This is the
  contrapositive of (c).
- *The example comp(Φ₃) ⊕ comp(Φ₆).* Suppose Z⁴ = Z[ρ]v. Reducing mod 2 gives F₂⁴ = F₂[ρ̄]v̄. But x²+x+1 ≡ x²−x+1 (mod 2),
  so by Cayley–Hamilton on each block, f̄(ρ̄) = 0 with f̄ = x²+x+1. Hence F₂[ρ̄]v̄ = span(v̄, ρ̄v̄) has dimension ≤ 2 < 4, a
  contradiction. (`check_algebra.py` also checks all 16 vectors mod 2 exhaustively.) □

---

## 6. M5 — VALID (own proof)

**Claim M5.** Let ρ = comp(Φ₁₂), S = {t^{±1}, e^{±1}} and e ∈ Z⁴ ∖ {0}. Every edge of Cay(Γ,S) between two distinct cosets
v⟨t⟩ ≠ v′⟨t⟩ joins points of equal t-exponent, and the t-exponents of all such edges between the two cosets have the same
parity.

*Proof.*

- The coset (v,0)⟨t⟩ is the column κ_v = {(v,j) : j ∈ Z}. A t-edge stays inside a coset.
- An e-edge is (v,j) ~ (v,j)(±e,0) = (v ± ρ^j e, j), so it joins points of equal t-exponent j.
- So the edges between κ_v and κ_{v′} (with d := v′ − v ≠ 0) are exactly at the heights j with ρ^j e = ±d.
- Suppose j and j′ are two such heights. Then ρ^{j′−j}e = ±e, so e is an eigenvector of ρ^{j′−j} with eigenvalue ±1.
- The eigenvalues of ρ are ζ^s, s ∈ {1,5,7,11}, with ζ = e^{2πi/12}. For odd r, ρ^r has eigenvalues ζ^{sr} with sr odd. But
  ζ^q = ±1 forces q ≡ 0 or 6 (mod 12), and such q is even. So ρ^r ∓ I is invertible for odd r, and j′ − j must be even. □

*Consequence.* With S = {t^{±1}, e^{±1}}, the only odd generators are t^{±1}, so every column system uses the columns κ_v.
Each pair of columns has "switch edges" of one parity only, which is the obstruction to (H2) discussed in §1.8.
`check_algebra.py` checks that ρ^r ∓ I is nonsingular for odd r, and checks the single-parity property by brute force for
all 624 nonzero e ∈ {−2,…,2}⁴.

---

## 7. Computations (evidence only)

The scripts are in `code_blind_A/`. They are Python 3, with sympy used only for cyclotomic polynomials. Each run is one
single-threaded process, started from `code_blind_A/` as `taskset -c 0,1 nice -n 10 python3 -B <script>`. The outputs are
kept in `/tmp/blindA/`, not in the repository. The scripts check finite pieces of the infinite statements; they prove nothing.

- `common.py`: exact arithmetic in Γ_ρ, with (v,m)(w,m′) = (v + ρ^m w, m + m′); companion matrices with ρe_i = e_{i+1} for
  i < n; block sums; word lengths in Cay(Γ,S) by bidirectional breadth-first search.
- `check_algebra.py`, last run at 07:59:47 (2.7 s). Its output, line by line:
  - M0: 192 matrices of finite order with n ≤ 6. These are block sums of up to three matrices comp(Φ_d), companion matrices
    of the squarefree products, and 40 random unimodular conjugates. 47 of them satisfy (R). For all 192,
    dim H₁(Γ;F₂) = 1 ⟺ (R). Under (R), no eigenvalue is ±1 and n is even.
  - M5: for comp(Φ₁₂), ρ^r ∓ I is nonsingular for odd r ≤ 11. The single-parity property holds for all 624 nonzero
    e ∈ {−2,…,2}⁴.
  - M1 and M2: the identities (E1) and (E2), the parities of the gadget points, and the S-edges of all gadgets. Tested for 11
    matrices satisfying (R): comp(Φ_d) with d ∈ {5, 7, 9, 10, 12, 15}; comp(Φ₃)⊕comp(Φ₆), comp(Φ₃)⊕comp(Φ₅) and
    comp(Φ₁₂)⊕comp(Φ₃); and the tricosm and hexacosm matrices. Each matrix and claim got 30 random pairs (a, b), of which
    28 and 29 were admissible M1 samples for the tricosm and hexacosm matrices. 52 of the M2 samples fall in case (ii) of
    Proposition 5.
  - M4(b): the identities (et³)⁻¹(et⁴) = t and (et³)t⁻³ = e, for all cyclic vectors e ∈ {−1,0,1}ⁿ of comp(Φ₁₂) (36),
    comp(Φ₅) (38), comp(Φ₁₀) (38), comp(Φ₇) (152) and the tricosm matrix (6).
  - M4(c): for comp(Φ₃)⊕comp(Φ₆), no vector of F₂⁴ generates F₂⁴ over F₂[ρ̄] (all 16 vectors).
  - Last line: `ALL CHECKS PASSED`.
- `check_transition.py`, last edited at 07:52:51; the run took 27 s and finished at 07:53:24. It carries out the
  construction of Lemma 2 literally on the infinite Cayley graph (not on a finite quotient), for 7 configurations. For each
  configuration it builds the blocks and gadgets, computes the exact constant D of (B1) by breadth-first search, and sets
  r = W + D + 1 and N = 2r + 2. Then:
  - for 6 random finite sets F (6 points each), it checks three things. The matching M of Lemma 2 is a perfect matching by
    S-edges at every modified vertex and at every neighbour of one. M = R₀ on F. Every vertex with M ≠ R₁ is within
    D₀ + D = r of F.
  - for the auxiliary matching P of Lemma 3 Step 2, with 4 clusters F_i at mutual distance > N and random δ_i, it checks that
    P is a perfect matching there and that P = R_{δ_i} on each F_i.

  Output:

  | configuration | W | D | r | N | vertex checks, Lemma 2 | vertex checks, P |
  |---|---|---|---|---|---|---|
  | M1, comp(Φ₁₂), S = {t^{±1}, e₁^{±1}} | 24 | 8 | 33 | 68 | 13152 | 2090 |
  | M1, comp(Φ₅), S = {t^{±1}, e₁^{±1}} | 10 | 8 | 19 | 40 | 6716 | 998 |
  | M1, comp(Φ₁₂), a = (e₁−e₃)t, b = e₂t² | 28 | 8 | 37 | 76 | 14324 | 963 |
  | M1, comp(Φ₃)⊕comp(Φ₆), a = e₂t⁻¹, b = e₁+e₃ | 12 | 8 | 21 | 44 | 7672 | 1983 |
  | M1, comp(Φ₁₀), S = {t^{±1}, e₁^{±1}} | 20 | 8 | 29 | 60 | 11074 | 2190 |
  | M2, comp(Φ₁₂), a = e₁t³, b = e₂, t^{±2} ∈ S | 24 | 4 | 29 | 60 | 22528 | 5899 |
  | M2, comp(Φ₁₀), a = t⁵, b = e₁, t^{±2} ∈ S (case (ii), pairs) | 20 | 1 | 22 | 46 | 8208 | 1410 |

  Last line: `ALL CHECKS PASSED`.

No finite-quotient simulation of the whole gluing was run. On a finite quotient the partition of Fact I is trivial, so the
only combinatorial content of Lemma 3 is Step 2, and that is what the multi-cluster test checks.

---

## 8. M6 — VALID as far as a literature search can establish it

**Claim M6.** None of M1, M2 (for n ≥ 4) and M5 is in print; M3 is a direct consequence of BKS Theorem 1.4.

*What the named results give.* All statements were checked in the sources kept in `/tmp/blindA/`.

- **Weilacher, arXiv:2104.14646 (Israel J. Math. 263 (2024)), Theorem 1**, verbatim: "Let a : Γ ↷ X be a free Borel action
  of a marked group (Γ,S) on a standard Borel space X with Borel asymptotic separation index 1, and such that none of the
  elements of S have odd order. Then χ′_B(G(a,S)) ≤ |S|+1."
  - Its hypotheses hold for Γ_ρ: Γ_ρ is torsion-free, and asi ≤ 1 by Fact I.
  - But a Borel edge colouring with |S|+1 colours need not contain a perfect matching, so Theorem 1 gives neither M1 nor M2.
- **Weilacher, Theorem 2**: Γ = Δ × Z^d abelian, on the free part of the Bernoulli shift. Item 3, verbatim: "If d ≥ 2,
  χ′(G) = χ′_B(G) = |S|."
  - Γ_ρ is not abelian (ρ ≠ I), so Theorem 2 does not apply.
  - His Proposition 1 (Δ × Z with Δ of odd order has no Baire measurable perfect matching) concerns two-ended groups.
- **Weilacher, Problem 4**, verbatim: "Is there a marked group (Γ,S) and a free Borel action a : Γ ↷ X satisfying the
  hypothesis of Theorem 1 for which χ′_B(G(a,S)) = |S|+1, and for which Γ is not a finite extension of Z?"
  - 𝒢_S(X) is |S|-regular, so a Borel |S|-edge-colouring consists of |S| Borel perfect matchings. Hence Borel(S) is
    necessary for χ′_B = |S|.
  - M1 and M2 establish this necessary condition for Γ_ρ but do not decide χ′_B. So they neither answer nor contradict
    Problem 4.
- **BKS Theorem 1.4** (quoted verbatim in §3) concerns bipartite Cayley graphs only.
  - By M0, under (R) the only nonzero homomorphism Γ_ρ → Z/2 is χ. So Cay(Γ_ρ,S) is bipartite iff every element of S is
    odd.
  - In M1 and M2, S contains an even element b, so the graph is not bipartite and Theorem 1.4 does not apply.
  - M3 is exactly the case where Theorem 1.4 applies, to the subgroup ⟨S_odd⟩ (§3).
- **BKS Question 1.5**, verbatim: "Does every one-ended Cayley graph admit a factor of iid perfect matching a.s.?"
  - Under (R), Γ_ρ is virtually Z^{n+1} with n + 1 ≥ 3 (G4), hence one-ended.
  - So the FIID parts of M1–M3 are special cases of a positive answer to Question 1.5.
  - By M4(b), they still leave 4-element generating sets of every Γ_ρ open.
- **CJMST** is used here only for the input asi ≤ 1 (Fact I). It contains no matching results.

*Search for later work.* I used the OpenAlex citation index on 21 December 2026, arXiv API keyword queries, and web search
snippets.

- *Citing works.* BKS has 26 citing works, Weilacher 20 and CJMST 79, which is 101 distinct works. I read all titles and the
  88 available abstracts. The 16 abstracts that mention matchings were read in full.
- *The closest works*, none of which gives M1, M2 or M5:

| work | what it proves about matchings |
|---|---|
| Gao–Jackson–Krohne–Seward, *Borel combinatorics of abelian group actions*, arXiv:2401.13866 | Zⁿ and other abelian groups |
| Weilacher, arXiv:2104.14646, Theorems 1–2 | Δ+1 edge colourings; abelian groups |
| Bowen–Kun–Sabok, arXiv:2106.01988 | bipartite Cayley graphs (Theorem 1.4); Question 1.5 left open |
| Csóka–Lippner, arXiv:1211.2374 | every Cayley graph of a non-amenable group (FIID) |
| Kastner–Lyons, *Baire measurable matchings in non-amenable graphs*, arXiv:2310.20047 | non-amenable groups, Baire measurable |
| Bowen–Poulin–Zomback, *One-ended spanning trees and definable combinatorics*, arXiv:2210.14300 | regular bipartite one-ended graphs, Baire measurable and measurable |
| Murray, arXiv:2501.07352 | Borel *fractional* perfect matchings (quasi-transitive amenable graphs) |
| arXiv:2606.11558 (*Measurable matchings in unbalanced graphs*) | unbalanced bipartite graphs |
| arXiv:2608.15422 (*Borel graphs generated by commuting functions*) | graphs of commuting functions |
| Murray, *Borel edge coloring of two-ended Schreier graphs*, arXiv:2612.10338 | two-ended groups, bipartite |
| Bencs–Hrušková–Tóth, arXiv:2101.12577 | FIID Schreier decorations of lattices (not matchings) |
| arXiv:2601.19046 (*LCLs in the Borel hierarchy*) | LCLs on free groups |

- *Other checks.*
  - The Oberwolfach report 16/2026 does not contain the word "matching".
  - 11 arXiv abstract queries returned 24 hits (19 distinct papers), none relevant beyond the table. The queries were
    "perfect matching" with any of semidirect, crystallographic, polycyclic, "virtually abelian" or nilpotent; "perfect
    matching" with Borel and Cayley; "factor of iid" (and "factor of i.i.d.") with "perfect matching"; "perfect matchings"
    with "Schreier graph"; "asymptotic separation index" with matching; Lyons, Nazarov and matching; "one-ended" with
    "perfect matching" and amenable; "Borel perfect matching"; "measurable perfect matching" with group. "Mapping torus"
    with "perfect matching" returned 0 results.
  - The problem sheet's own literature item, a recheck of the BKS citers on 20 December 2026, agrees.

*Conclusion.*

- I found no published source for M1 (any n), M2 (any n) or M5.
- The n = 2 cases of M1 and M2, for the tricosm and hexacosm groups, are in the repository's verified item (5)(a)–(b) of
  `problem.tex`, which is not in print either. This is consistent with the restriction "M2 (for n ≥ 4)" in M6.
- M3 is a direct consequence of BKS Theorem 1.4 plus the routine coset lift of §3.
- So M6 is VALID to the extent that a negative literature claim can be checked. The search is not exhaustive: works without
  abstracts, works outside the citation graph of BKS, Weilacher and CJMST, and very recent preprints could be missed.

---

## 9. Weakest points

1. **Fact I is imported.** It uses CJMST Theorems 1.3/6.4 and 4.8(a), Lemma 3.1(2′), Definition 3.2 and Lemma 2.4(b) as black
   boxes. I checked their hypotheses, but I rely on CJMST's statement (after Definition 3.2, without a separate proof) that
   asdim_B(G ↷ X) does not depend on the proper right-invariant metric τ. If one prefers, Corollary 5.5 gives the same input
   directly. The identification of ρ_{τ_A} with the graph metric of 𝒢_S(X) is by definition (§1.1).
2. **Measurability in Lemma 3 Step 3 is given in sketch form.** The Borel selectors, the Borel linear order and the reduction
   to finitely many shapes A·z are standard, but I did not write every Boolean combination out.
3. **M3 rests entirely on BKS Theorem 1.4**, used as a black box. This includes their definition of FIID (a factor of the
   Bernoulli shift) and their convention for Cayley graphs, which I handled by inversion (§3, step 3).
4. **M6 is a negative literature claim.** It can only be supported, not proved (§8).
5. **M0 for n = 0** is degenerate; I state M0 for n ≥ 1 (§4).
6. **Comparison with the verified material.** I showed that Lemma T of `constructor_D.md` does not apply to comp(Φ₁₂) and
   S = {t^{±1}, e₁^{±1}}, but I did not test the bridged variant Lemma T\*. My proof does not use either.
7. **The computations (§7) are evidence only.** They test the constructions on finite pieces of the infinite Cayley graphs,
   with random F.

---

## 10. Verdicts (level-1 reconstruction)

This was a level-1 reconstruction: I had only the hypotheses and the claimed conclusions. All proofs above are my own. The
only external inputs are CJMST (Fact I), BKS Theorem 1.4 (for M3), and the standard facts cited by number.

| claim | verdict | where |
|---|---|---|
| M1 (one generator of exponent ±1 plus an even element outside its cyclic subgroup; S = {t^{±1}, e^{±1}}; comp(Φ₁₂) and comp(Φ₅) with e = e₁) | **VALID** | §1 |
| M2 (an odd element plus a translation) | **VALID** | §2 |
| M3 (⟨S_odd⟩ not cyclic ⟹ FIID) | **VALID** | §3 |
| M0 (dim H₁(Γ;F₂) = 1 ⟺ (R); no real eigenvalue; n even) | **VALID** | §4 |
| M4 (a), (b), (c) | **VALID** | §5 |
| M5 (single parity between two t-cosets for comp(Φ₁₂)) | **VALID** | §6 |
| M6 (novelty) | **VALID**, as far as a literature search can establish it | §8 |

---
