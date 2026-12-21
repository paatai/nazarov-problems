Curated by Paata Ivanisvili.

# Blind reconstruction B — target `fiid-o2` (problem N196), LEVEL-2 reconstruction

This is a level-2 blind reconstruction: I was given the main claim P0 and the statements (without proofs) of the
waypoints P1–P7 in `targets/fiid-o2/blind_statements_B.md`, and I reconstruct proofs independently.

## Reading record (Pacific time, from `TZ=America/Los_Angeles date`)

| time (PT, Dec 21 2026) | file opened |
|---|---|
| 09:34:02 | directory listings only: `targets/`, `targets/fiid-o2/` (file names, no contents) |
| 09:34:04 | `targets/fiid-o2/blind_statements_B.md` (the brief) |
| 09:34:04 | `targets/ROLES.md` |
| 09:34:08 | directory listings only: `problems/` (grep N196), `targets/fiid-matchings/` (file names, no contents) |
| 09:34:14 | `problems/N196-is-the-cayley-graph-of-the-only-cayley-graph-wit/problem.tex` (whole sheet, incl. "Our progress") |
| 09:34:17 | `targets/fiid-matchings/constructor_D.md` (whole file) |
| 09:34:19 | `targets/fiid-matchings/blind_reconstruction_D.md` (whole file) |
| 09:34:23 | `targets/fiid-matchings/audit_hostile_D.md` (whole file) |
| 09:34:25 | `targets/fiid-matchings/AUDIT.md`: only the list of section headings (grep `^#`), to locate the allowed sections |
| 09:34:30 | `targets/fiid-matchings/AUDIT.md`, allowed sections only: lines 96–233 ("Constructor C", "Blind reconstruction C", "Verdict on constructor C", "Constructor D"), 269–318 ("Hostile audit D"), 363–401 ("Blind reconstruction D", "Coordinator verdict on constructor D"). The sections on constructors A, B, E were not opened. |
| 09:53:23 | re-read: the brief (whole) and this file |
| 09:53:27 | re-read: line counts and headings of `constructor_D.md`, `blind_reconstruction_D.md`; `constructor_D.md` lines 83–332 (§3.1–§4.5); `blind_reconstruction_D.md` lines 37–131 (§1–§2) |
| 09:53:32 | re-read: `constructor_D.md` lines 349–548 (§6.1–§6.4, start of §6.5) |
| 09:53:37 | re-read: `constructor_D.md`, grep for "F0 / Corollary F / Theorem D′ / D″ / D‴" (matching lines only), then lines 674–713 (Corollary D‴, Lemma F0, Corollary F, Remark) |
| 09:53:42 | re-read: `problem.tex`, grep of the item lines, then lines 111–180 (items (4)–(7)) |
| 10:07:30 | literature: web search for the numbering of the Gallai–Edmonds theorem in [LP]; read the text of [LP] §3.1–§3.2 around Theorem 3.1.13 (Gallai's Lemma) and Theorem 3.2.1 |
| 10:17:58 | re-read: the brief, grep for "P6 / P7 / bonus", then lines 60–134 (statements P1–P7, deliverables); `constructor_D.md`, grep of headings and "Lemma 6.2", then lines 416–445 (§6.4: Lemma 6.1, the example, Lemma 6.2) |
| 10:23:38 | re-read: `constructor_D.md` lines 369–396 (§6.2), only the lines matching "example / t² / e₁t" (to confirm the example quoted in §10) |

Not opened: any other file of `targets/fiid-o2/` (constructor, audits, blind A, code, AUDIT.md), anything in
`targets/fiid-mapping-tori/`, constructor E files and other sections of `targets/fiid-matchings/AUDIT.md`,
`targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`. The only git command run was one `git status --short` at
10:23 (names of new and modified files in the working tree, to confirm that my two outputs are the only files I created);
no git log, show, diff or write command was run. Besides the files above I opened only my own outputs (this file and
`targets/fiid-o2/code_blind_B/*`).

## 0. Verdicts

| claim | verdict | where |
|---|---|---|
| P1, Lemma S | VALID (own proof; even with D + ℓ + 1 in place of r₁ = D + ℓ + 4) | §3.1 |
| P1, Lemma Sp | VALID (own proof) | §3.2 |
| P1, Proposition C | VALID (own proof through Lemma G, whose proof I re-checked) | §3.3 |
| P1, (H2⁺) and Lemma S⁺ | VALID: an (H2⁺) system is an (H2\*) system after adding trivial defects, with ℓ′ = max(ℓ,3) | §3.4 |
| P4, Lemma O.1 | VALID | §4.1 |
| P4, Lemma O.2 (i)–(iv) | VALID | §4.2 |
| P4, Theorem O | VALID: the route of the brief, written out as an explicit (H2⁺) system for (P₀,P₁) | §4.3 |
| P5 | VALID (needs only (ii) and (iv) of Lemma 6.1) | §5 |
| P2, Lemma 10.1 | VALID | §6.1 |
| P2, Theorem B‴ (i), (ii), (iv) | VALID | §6.2, §6.3, §6.5 |
| P2, Theorem B‴ (iii) | VALID: (iii) implies the hypothesis of (iv) | §6.4 |
| P3 | VALID (needs only (iv) of Lemma 6.1) | §7 |
| P0 | VALID, given the verified inputs it uses (Theorem K, Theorems B and B″, Lemma F0, Lemma G with import I1; for the FIID consequences the reduction of constructor_D §3.2 and sheet items (4)(a), (5)(c)); I do not use Lemma T\* myself (Lemma 10.1 goes through Proposition C) | §8 |
| P6 | all five sets generate Γ and lie in the class of (5)(d); hexacosm sets: Theorem O (second set after conjugation by (U,0), U = (0,−1), and F0); tricosm: B‴(i), B‴(iv), B‴(iv) | §9 |
| P7 | INVALID as literally stated: some generating sets with ⟨S_odd⟩ of finite index are covered by Theorem O or B‴(i) (and others by Theorem B or B″); VALID in the corrected form "nothing above applies when S has no even element", in particular to S = {t^{±1},(e₁t)^{±1}}; no Borel result for such S (no bonus) | §10 |

Every proof below is my own. The verified inputs that I use as black boxes are listed with their exact statements in
§2, and their hypotheses are checked where they are used.

## 1. Conventions and elementary facts

All facts in this section were checked by hand; the group law, inverses and the order of ρ are also checked in
`code_blind_B/gammagrp.py`.

* Γ = Z² ⋊_ρ Z, (v,n)(w,m) = (v + ρⁿw, n+m). I read ρ by rows: tricosm ρ(x,y) = (−y, x−y), hexacosm ρ(x,y) = (x−y, x).
  Tricosm: ρ² + ρ + I = 0, ρ³ = I. Hexacosm: ρ² − ρ + I = 0, ρ³ = −I, ρ⁶ = I, and ρ_hex² = ρ_tri.
  Determinants: det(I−ρ) = 3 (tricosm), 1 (hexacosm); det(I+ρ) = 1 (tricosm), 3 (hexacosm); in the hexacosm
  det(I−ρ²) = det(I−ρ⁴) = 3 and det(I−ρ^{±1}) = 1.
* (v,n)⁻¹ = (−ρ⁻ⁿv, −n), (u,m)(v,0)(u,m)⁻¹ = (ρᵐv, 0), and for j ≥ 0, (w,m)ʲ = (σ_j^{(m)}w, mj) with
  σ_j^{(m)} := Σ_{i<j} ρ^{mi}. Write σ_j := σ_j^{(1)}. h is a homomorphism onto Z with kernel Z², χ := h mod 2, and
  [Γ,Γ] ⊆ Z².
* **(E1)** If ρᵐ ≠ I, then ρᵐ has finite order o ≥ 2 and no eigenvalue 1, so Σ_{i<o} ρ^{mi} = 0 (multiply by I − ρᵐ).
  Hence (w,m)^o = (0, mo). Tricosm, 3 ∤ m: (w,m)³ = t^{3m}. Hexacosm, m odd: (w,m)⁶ = t^{6m}.
* **(E2) Centralisers.** (u,m) and (v,n) commute iff (I − ρᵐ)v = (I − ρⁿ)u, because (u,m)(v,n) = (u + ρᵐv, m+n) and
  (v,n)(u,m) = (v + ρⁿu, m+n). Let g = (u,m).
  If ρᵐ ≠ I, then I − ρᵐ is injective, so C(g) ∩ Z² = 0, h is injective on C(g), and C(g) is infinite cyclic.
  If ρᵐ = I and u ≠ 0, then (v,n) ∈ C(g) iff ρⁿu = u iff ρⁿ = I, so C(g) = Z² ⋊ oZ with o = ord ρ.
  If ρᵐ = I and u = 0, then g is central. The centre is ⟨t³⟩ (tricosm) and ⟨t⁶⟩ (hexacosm).
* **(E3) Index.** For H ≤ Γ, [Γ : H] = [Z : h(H)]·[Z² : H ∩ Z²] (index formula for h with kernel Z²). So H has finite
  index iff h(H) ≠ 0 and H ∩ Z² has rank 2.
* **(E4) Non-commuting pairs.** If a, a′ do not commute and ρ^{h(a)} ∉ {I, −I}, then ⟨a,a′⟩ has finite index.
  *Proof.* w := aa′a⁻¹a′⁻¹ is a non-zero translation in ⟨a,a′⟩, and a(w,0)a⁻¹ = (ρ^{h(a)}w, 0). An integer matrix of
  finite order other than ±I has no real eigenvalue, so w and ρ^{h(a)}w are independent; also h(a) ≠ 0. Apply (E3). □
  In both groups, ρᵐ ∉ {I,−I} iff 3 ∤ m. (Tricosm: ρᵐ = I iff 3 | m, and −I is not a power of ρ. Hexacosm:
  ρᵐ = ±I iff ρ^{2m} = I iff 3 | m.)
* **(E5) Automorphisms.** For u ∈ Z², ψ_u fixes Z² pointwise and sends t to (u,1). It is an automorphism with inverse
  ψ_{−u}: (u,1)(v,0)(u,1)⁻¹ = (ρv,0), so the defining relations t(v,0)t⁻¹ = (ρv,0) of Γ are respected, and
  ψ_{−u}(ψ_u(t)) = (u,0)(−u,1) = t. Explicitly ψ_u(v,n) = (v,0)(u,1)ⁿ, so ψ_u(t^q) = (σ_q u, q) for q ≥ 1, and
  h∘ψ_u = h. For U ∈ Z², φ_U(g) := (U,0)⁻¹g(U,0) = (w + (ρⁿ − I)U, n) for g = (w,n); φ_U is an inner automorphism
  and h∘φ_U = h.
* **Columns.** For c ∈ S of infinite order the c-columns are the left cosets x⟨c⟩, with positions j ↦ xcʲ (injective);
  consecutive positions are adjacent. A perfect matching made of c-edges restricts on each column to one of the two
  perfect matchings of that bi-infinite path. Left multiplication L_k is an automorphism of Cay(Γ,S); it maps columns to
  columns and preserves the word metric. B(F,r) is the closed r-ball of Cay(Γ,S) around F. "M agrees with P at z"
  means that z has the same partner in M and in P.
* **(Tiling)** On a column with positions y(j), j ∈ Z, and for π ∈ Z/2, the rungs {y(j), y(j+1)} with j ≡ π (mod 2)
  and j, j+1 ∈ (u, u′) cover every position of the open interval (u, u′) exactly once iff u ≡ π + 1 and u′ ≡ π (mod 2)
  (an infinite end imposes no condition). This is immediate, and I use it for every interval below.

## 2. Verified inputs used, with their exact statements

* **Reduction (constructor_D §3.2).** If 𝒢_S(Ω₀) has a Borel perfect matching for the free part Ω₀ of the Bernoulli
  shift, then Cay(Γ,S) has an FIID perfect matching ("Φ is an FIID perfect matching"). So Borel(S) gives FIID.
* **Import I1 (constructor_D §3.3)** from [CJMST, Theorem 1.3] ("Let G be a countable group admitting a normal series
  where each quotient of consecutive terms is a finite group, an increasing union of characteristic finite subgroups, or
  a torsion-free abelian group with finite Q-rank, except the top quotient can be any group of uniform local polynomial
  volume-growth or the lamplighter group Z₂ ≀ Z. If X is a standard Borel space and G ↷ X is a free Borel action, then
  asdim_B(G ↷ X) = asdim(G) < ∞.") and [CJMST, Theorem 4.8(a)] ("If asdim_B(X,ρ) < ∞ then asi(X,ρ) ≤ 1"), as quoted
  in blind_reconstruction_D §1.2 (I did not re-read the arXiv source). Hypotheses for Γ: the normal series Γ ⊳ Z² ⊳ 1
  has quotients Z and Z², torsion-free abelian of finite Q-rank; the action is free and Borel. I use I1 only through
  Lemma G.
* **(H1\*), (H2\*), holes, defects (constructor_D §4.5),** verbatim: "*Hole at s for (P, P′)*, where π_κ(P) ≠ π_κ(P′):
  s ≡ π_κ(P) (mod 2). Then P contains {y(s−2), y(s−1)} and P′ contains {y(s+1), y(s+2)} …" ; "*Defect (t₁, t₂) for P*,
  where t₁ < t₂: t₁ ≡ π_κ(P) and t₂ ≡ π_κ(P) + 1. Then P on the positions outside [t₁, t₂], together with the other
  perfect matching of κ on the positions in (t₁, t₂), match every point of κ except y(t₁), y(t₂)." (H2\*): "For each
  ordered pair (P, Q) of distinct elements of Φ there is a transition system … a perfect matching 𝒫 of Act(P,Q), base
  points on the columns of each pair {κ,κ′} ∈ 𝒫 (positions y(j), y′(j)), and, for each pair, a list of k bridges (k = 0
  allowed): distinct columns β¹, …, β^k ∉ Act(P,Q) with positions z^i(j). No column is a bridge of two pairs. There are
  constants D, ℓ, k₀ … such that k ≤ k₀ and: (a) y(j), y′(j), z¹(j), …, z^k(j) are pairwise at distance ≤ D, for every
  j; (b) for every set I of ℓ consecutive integers and each (M, M′) ∈ {(P,Q), (Q,P)} there is a gadget in I … s, s′ ∈ I
  and, for each i, t₁^i < t₂^i in I such that s, s′ are holes on κ, κ′ for (M, M′), (t₁^i, t₂^i) is a defect on β^i for M
  (M and M′ agree on β^i), and k+1 disjoint edges form a perfect matching of the 2k+2 points y(s), y′(s′), z^i(t₁^i),
  z^i(t₂^i)." I use these definitions; Lemma T\* itself is not used.
* **Theorem B (constructor_D §6.1).** "Let Γ be the tricosm or the hexacosm group and S a finite symmetric generating
  set containing an element a = (w,m) with m odd and an element b = (u,0) with u ≠ 0. Then the conclusions of Theorem A
  hold for Cay(Γ,S)" (Borel perfect matchings for every free Borel action).
* **Theorem B″ (constructor_D §6.2).** "… containing an element a with h(a) = ±1 and an element b with h(b) even and
  b ∉ ⟨a⟩. Then the conclusions of Theorem A hold for Cay(Γ,S)."
* **Lemma 6.1 (constructor_D §6.4).** "S is covered by none of Theorems B, B″ and Corollary C′ if and only if (ii) S
  contains no non-trivial translation (S ∩ Z² ⊆ {1}); (iii) every element of S of odd t-exponent h has |h| ≥ 3; and (iv)
  H = ⟨S_odd⟩ has infinite index in Γ."
* **Lemma 6.2 (constructor_D §6.4)**, two phases are rung phases: quoted, and its proof re-checked, in §10, the only
  place where it is used (a remark on P7).
* **Lemma F0 (constructor_D §6.5).** "Let φ be an automorphism of Γ and S₀ a finite symmetric generating set. If the
  Schreier graph of S₀ has a Borel perfect matching for every free Borel action of Γ, then so does the Schreier graph of
  φ(S₀)." Proof re-checked: for a free Borel action α, α′(γ,x) := α(φ(γ),x) is a free Borel action (α′(γ,x) = x forces
  φ(γ) = 1), and 𝒢_{S₀}(α′) = 𝒢_{φ(S₀)}(α).
* **Lemma G (blind_reconstruction_D §2).** "Let Δ be a finitely generated group satisfying the hypothesis of [CJMST,
  Thm 1.3], T a finite symmetric generating set of Δ, and Π₀ a perfect matching of Cay(Δ,T). Assume (TL) there is an
  integer R ≥ 3 such that for every k ∈ Δ and every finite F ⊆ Δ there is a perfect matching M of Cay(Δ,T) that agrees
  with Π₀ at every vertex of B(F,1) and with kΠ₀ at every vertex outside B(F,R−1). Then for every free Borel action
  Δ ↷ X the Schreier graph 𝒢 = 𝒢_T(X) has a Borel perfect matching." *My check of its proof:* (1) Π_{kx} = o_x(k⁻¹Π₀),
  because o_{kx} = o_x ∘ L_{k⁻¹}. (2) Components of B(U,R) are finite because N = 2R+2 ≥ 2R+1. (3) Rule (a) matches
  inside B(U,1) and within one component K; rule (b) matches points at distance ≥ R+1 from U to points at distance ≥ R,
  which lie in V and in the same component L; the two matched sets are disjoint (one lies in B(U,1), the other at
  distance ≥ R ≥ 3 from U). (4) In step 3 the matching needed is the one of (TL) for k⁻¹ (to agree with Π_{y_L} = o_{x_K}(k⁻¹Π₀));
  the text says "this k", which is harmless since (TL) holds for every element of Δ. (5) If M(z) = z″ for a free z, then
  z″ is neither (a)-matched (else z″ ∈ B(U∩K,1), where M = Π_{x_K} gives the (a)-partner, not z) nor (b)-matched (else
  z″ lies outside B(U∩K,R−1), where M = Π_{y_L} gives the (b)-partner); so z″ is free and lies in the same finite
  component C of V ∖ V₁, and the free points of C have a perfect matching. (6) All choices are Borel (finite classes).
  The proof is correct.
* **Theorem K (brief).** "Let Γ be the tricosm or the hexacosm group and S a finite symmetric generating set containing
  an element c with h(c) = ±2m, where m ≥ 1 and 3 ∤ m, and an odd element a with ac ≠ ca. Then Borel(S)."
* **Sheet item (5)(c).** "If the odd elements of S generate a subgroup of finite index (for example, if every element of
  S is odd), then Cay(Γ,S) has an FIID perfect matching." **Sheet item (4)(a)** (last sentence): every Cayley graph of
  "8 of the 10 closed flat 3-manifold groups (all but the tricosm and hexacosm groups)" has an FIID perfect matching;
  item (5) identifies the remaining two with the groups Z² ⋊_ρ Z above.
* **[LP] Theorem 3.1.13 (Gallai's Lemma).** "If graph G is connected and ν(G − u) = ν(G) for each u ∈ V(G), then G is
  factor-critical." (Factor-critical: G − u has a perfect matching for every u; in particular |V(G)| is odd.) Used once,
  in §6.5, for a finite simple graph; hypotheses checked there.

## 3. P1 — switching tools

### 3.1 Lemma S (one-step switch) — VALID

*Statement* as in the brief. I prove it with D + ℓ + 1 in place of r₁ = D + ℓ + 4 (agreement with Q outside
B(F, D+ℓ+1) implies agreement outside B(F, r₁)).

*Proof.* Fix the transition system of (P,Q) (pairing 𝒫 of Act(P,Q), base points, bridges, constants D, ℓ, k₀) and a
finite F. For a pair p = {κ,κ′} ∈ 𝒫 with positions y(j), y′(j) and bridges β¹, …, β^k with positions z^i(j), call
y(j), y′(j), z¹(j), …, z^k(j) the *points of p at position j*, and put

  H_p := {j ∈ Z : some point of p at position j lies in B(F,1)}.

H_p is finite (positions are injective and B(F,1) is finite). If H_p ≠ ∅, let J_p := ⋃_{j∈H_p} [j−ℓ, j+ℓ] (integer
intervals) and call its maximal intervals of consecutive integers the *components* of J_p. For a component C = [α,β]:

* (J1) if j ∈ H_p ∩ C then [j−ℓ, j+ℓ] ⊆ C (it is an interval inside J_p that meets C); hence H_p ∩ C ⊆ [α+ℓ, β−ℓ],
  α+ℓ and β−ℓ lie in H_p, and β − α ≥ 2ℓ;
* (J2) the windows I_lo(C) := [α, α+ℓ−1] and I_hi(C) := [β−ℓ+1, β] contain no element of H_p (an element of H_p in them
  would lie in C and contradict (J1)); they are disjoint by (J1), and windows of different components are disjoint;
* (J3) every j ∈ C satisfies |j − j₀| ≤ ℓ for some j₀ ∈ H_p.

*Construction of M.*
* Columns that are neither active nor a bridge of a pair: M := P = Q there.
* A pair p with H_p = ∅: M := Q on κ, κ′, and M := P = Q on its bridges.
* A pair p with H_p ≠ ∅: for each component C choose a gadget for (Q,P) in I_lo(C) and a gadget for (P,Q) in I_hi(C)
  ((H2\*b) for both orientations). Let s_lo(C) < s_hi(C) be their holes on κ and s′_lo(C) < s′_hi(C) on κ′. On κ: Q-rungs
  below the first hole, P-rungs strictly between s_lo(C) and s_hi(C), Q-rungs strictly between s_hi(C) and s_lo(C⁺) (C⁺ the
  next component), Q-rungs above the last hole; the same on κ′ with s′. On a bridge β^i: for every gadget of p using β^i
  with defect (t₁,t₂), the points z^i(t₁), z^i(t₂) are holes, the positions in (t₁,t₂) receive the perfect matching of
  β^i other than P|β^i; all other positions of β^i receive P|β^i = Q|β^i. The holes of each gadget are matched by its
  edges.

*M is a perfect matching.* Every vertex lies on exactly one column, and a column is active (in exactly one pair), a
bridge of exactly one pair, or neither. On an active κ, s_lo(C) ≡ π_κ(Q) and s_hi(C) ≡ π_κ(P) = π_κ(Q) + 1 by the
definition of holes. By (Tiling) the prescribed rungs cover every non-hole point of κ exactly once and contain no hole:
Q below s_lo(C₁) needs s_lo ≡ π_κ(Q); P on (s_lo, s_hi) needs s_lo ≡ π_κ(P)+1 and s_hi ≡ π_κ(P); Q on (s_hi, s_lo(C⁺))
needs s_hi ≡ π_κ(Q)+1 and s_lo(C⁺) ≡ π_κ(Q); Q above the last s_hi needs s_hi ≡ π_κ(Q)+1. All hold. On a bridge β^i
with π := π_{β^i}(P), every defect has t₁ ≡ π, t₂ ≡ π+1, the defects lie in disjoint windows, and (Tiling) shows that
P-rungs outside the closed defect intervals and the other rungs inside the open ones cover every non-endpoint exactly once.
The gadget edges form a perfect matching of the holes and defect endpoints of their gadget, and different gadgets use
disjoint point sets (different pairs use disjoint columns; the gadgets of one pair use disjoint windows). Rungs are c-edges
and gadget edges are edges of Cay(Γ,S). So M is a perfect matching of Cay(Γ,S).

*M agrees with P on B(F,1).* Let z ∈ B(F,1). If z lies on a column that is neither active nor a bridge, M = P there.
Otherwise z is a point of some pair p at a position j ∈ H_p; let C = [α,β] be the component containing j. By (J1)
α+ℓ ≤ j ≤ β−ℓ. On an active column, s_lo(C) ≤ α+ℓ−1 < j < β−ℓ+1 ≤ s_hi(C), so z is matched by a P-rung. On a bridge,
every defect lies in a window, and no window contains j (J2), so z is matched by P.

*M agrees with Q outside B(F, D+ℓ+1).* If M(z) ≠ Q(z), then z is a point of a pair p at a position j lying in a
component C of J_p: on active columns M differs from Q only at positions in [s_lo(C), s_hi(C)] ⊆ C, on bridges only on
closed defect intervals, which lie in windows ⊆ C. By (J3) choose j₀ ∈ H_p with |j−j₀| ≤ ℓ and a point w₀ ∈ B(F,1) of p
at position j₀; let z₀ be the point at position j₀ on the column of z. Then
d(z,F) ≤ d(z,z₀) + d(z₀,w₀) + d(w₀,F) ≤ ℓ + D + 1, using that consecutive positions are adjacent and (H2\*a). □

### 3.2 Lemma Sp (splicing) — VALID

*Proof.* Put ρ_i := 1 + i·r₁. I show by induction on i ≤ d that there is a perfect matching M_i agreeing with Q₀ on
B(F,1) and with Q_i outside B(F,ρ_i). For i = 0 take M₀ := Q₀. Given M_i (i < d), apply the hypothesis to
(Q_i, Q_{i+1}) and F′ := B(F,ρ_i): M′ agrees with Q_i on B(F′,1) = B(F,ρ_i+1) and with Q_{i+1} outside
B(F′,r₁) = B(F,ρ_{i+1}). Let M_{i+1} := M_i at the vertices of B(F,ρ_i) and M′ at the other vertices.
It is a perfect matching: let z ∈ B(F,ρ_i) and w := M_i(z). If w ∈ B(F,ρ_i), then M_{i+1}(w) = M_i(w) = z. If not,
then w ∈ B(F,ρ_i+1) ∖ B(F,ρ_i), so M_{i+1}(w) = M′(w) = Q_i(w) = M_i(w) = z (M′ = Q_i on B(F′,1), and M_i = Q_i outside
B(F,ρ_i)). Let z ∉ B(F,ρ_i) and w := M′(z). If w ∉ B(F,ρ_i), then M_{i+1}(w) = M′(w) = z. If w ∈ B(F,ρ_i), then
z ∈ B(F′,1), so w = M′(z) = Q_i(z) = M_i(z), and M_{i+1}(w) = M_i(w) = z. Agreement: M_{i+1} = M_i on
B(F,ρ_i) ⊇ B(F,1), and M_{i+1} = M′ = Q_{i+1} outside B(F,ρ_{i+1}). For i = d this is the claim, ρ_d = 1 + d·r₁. □

### 3.3 Proposition C — VALID

I write n for the number of phases (the brief's q), Φ = {P_r : r ∈ Z/n}, n ≥ 2, L_kP_r = P_{r+h(k)}.

*Proof.* For each r ∈ Z/n with P_r ≠ P_{r+1}, Lemma S applied to the transition system of (P_r, P_{r+1}) with constants
D_r, ℓ_r gives the one-step property of Lemma Sp for (P_r, P_{r+1}) with radius D_r + ℓ_r + 4; if P_r = P_{r+1}, the
one-step property holds trivially with M := P_r. Put r₁ := max_r (D_r + ℓ_r + 4) and R := 2 + (n−1)r₁ ≥ 3. Check (TL) of
Lemma G with Δ := Γ, T := S, Π₀ := P₀: given k ∈ Γ and finite F, let r ∈ {0, …, n−1} with r ≡ h(k) (mod n); then
kΠ₀ = L_kP₀ = P_r. Lemma Sp for the chain P₀, P₁, …, P_r (d = r ≤ n−1) gives a perfect matching agreeing with P₀ on
B(F,1) and with P_r outside B(F, 1 + r·r₁) ⊆ B(F, R−1). The other hypotheses of Lemma G: Γ satisfies the hypothesis of
[CJMST, Thm 1.3] (§2), S is a finite symmetric generating set, P₀ is a perfect matching. Lemma G gives a Borel perfect
matching of 𝒢_S(X) for every free Borel action, i.e. Borel(S). □

### 3.4 (H2⁺) and Lemma S⁺ — VALID

*Claim.* An (H2⁺) transition system for (P,Q) with constants D, ℓ, k₀ is an (H2\*) transition system for (P,Q) with
constants D, ℓ′ := max(ℓ,3), k₀ (same pairing, base points and bridge lists).

*Proof.* (H2\*a) is unchanged. Let I be a set of ℓ′ consecutive integers and (M,M′) ∈ {(P,Q),(Q,P)}. I contains ℓ
consecutive integers, hence an (H2⁺) gadget, which uses a sub-list of the bridges. For each bridge β^i of the pair not in
the sub-list, choose t ∈ I with t ≡ π_{β^i}(M) and t+1 ∈ I (possible since |I| ≥ 3); then (t, t+1) is a defect for M on
β^i (empty interior), and {z^i(t), z^i(t+1)} is an M-rung, i.e. a c-edge. Adding these defects and edges gives a gadget in
the sense of (H2\*): the new points lie on columns that the (H2⁺) gadget does not use, so the edges stay disjoint and
form a perfect matching of all 2k+2 points. □

So Lemma S (with r₁ = D + ℓ′ + 4), Lemma Sp and Proposition C hold with (H2⁺) in place of (H2\*). (My proof of Lemma S
also works directly with sub-lists: unused bridges simply stay in phase P.)

*The single-pair version.* L_t is an automorphism of Cay(Γ,S), and the hypothesis is L_tP_r = P_{r+1}. For
r ∈ {0, …, n−1}, L_{t^r} carries an (H2⁺) system of (P₀,P₁) to one of (P_r, P_{r+1}) with the same constants:
L_g maps columns to columns (g·x⟨c⟩ = (gx)⟨c⟩), Act(P₀,P₁) onto Act(L_gP₀, L_gP₁), positions to positions
(L_g(xcʲ) = (gx)cʲ), P-rungs to L_gP-rungs (so holes and defects to holes and defects), edges to edges, and preserves
distances. Proposition C then applies. □

## 4. P4 — hexacosm: odd columns with 2q phases

### 4.1 Lemma O.1 — VALID

*Proof.* (Coordinates) For g = (x,n) write n = ε + qj with ε ∈ {0, …, q−1}; this determines (ε, j), and then
g = y_{v,ε}(j) = (v + ρ^εA_j, ε + qj) iff v = x − ρ^εA_j. (Perfect matching) Call g a *lower end* for P_r if
(h(g) − r) mod 2q ∈ {0, …, q−1}, and let its partner be ga if g is a lower end and ga⁻¹ otherwise. Since
h(ga^{±1}) = h(g) ± q, g is a lower end iff ga is not; so this is a fixed-point-free involution whose pairs are a-edges,
and it is P_r. (Equivariance) L_k maps {g, ga} to {kg, kga}, and h(kg) − (r + h(k)) = h(g) − r, so L_kP_r = P_{r+h(k)}.
(Active columns) On κ(v,ε), h(y(j)) = ε + qj, and qj ≡ 0 or q (mod 2q) according to the parity of j. So P_r contains
{y(j), y(j+1)} for the j of one parity: π_κ(P_r) = 0 iff (ε − r) mod 2q ∈ {0, …, q−1}. P_r and P_{r+1} differ on κ iff
exactly one of ε − r, ε − r − 1 (mod 2q) lies in {0, …, q−1}, i.e. iff (ε − r) mod 2q ∈ {0, q}, i.e. iff ε ≡ r (mod q).
P_r and P_{r+q} differ on every column, because (ε − r − q) mod 2q ∈ {0, …, q−1} iff (ε − r) mod 2q ∈ {q, …, 2q−1}.
(Holes) On a column with ε ≡ r (mod q), s is a hole for (P_r, P_{r+1}) iff s ≡ π_κ(P_r), i.e. iff y(s) is a lower end for
P_r, i.e. iff (h(y(s)) − r) mod 2q ∈ {0, …, q−1}. Here h(y(s)) − r ≡ 0 or q (mod 2q), so this means h(y(s)) ≡ r
(mod 2q). Likewise s is a hole for (P_{r+1}, P_r) iff y(s) is a lower end for P_{r+1}, iff (h(y(s)) − r − 1) mod 2q ∈
{0, …, q−1}, iff h(y(s)) ≡ r + q (mod 2q). □

### 4.2 Lemma O.2 — VALID

Let a = (u,q), q odd.
(i) a⁶ = (Σ_{i<6} ρ^{qi}u, 6q). If 3 ∤ q, ρ^q = ρ^{±1} has order 6; if 3 | q, ρ^q = (ρ³)^{q/3} = −I (q/3 odd). In
both cases ρ^q ≠ I, and (E1) with o = 6 (a multiple of ord ρ^q, so the sum is still 0) gives a⁶ = (0,6q) = t^{6q},
which is central.
(ii) (U,0)⁻¹a(U,0) = (−U,0)(u + ρ^qU, q) = (u − (I − ρ^q)U, q). If 3 ∤ q, I − ρ^q = I − ρ^{±1} has determinant 1, so
U := (I − ρ^q)⁻¹u ∈ Z² gives t^q. If 3 | q, I − ρ^q = 2I, and u − 2U = 0 is solvable iff u ∈ 2Z².
(iii) (U,0)⁻¹(w,n)(U,0) = (−U + w + ρⁿU, n) = (w + (ρⁿ − I)U, n), which is (w,n) when 6 | n.
(iv) Let c = (w_c, 2m), 3 ∤ m, commute with a. If φ := φ_U maps a to t^q, then φ(c) = (w′, 2m) commutes with t^q:
t^q(w′,2m) = (ρ^qw′, q+2m) and (w′,2m)t^q = (w′, 2m+q), so ρ^qw′ = w′, and w′ = 0 because ρ^q ≠ I has no eigenvalue 1.
So φ(c) = t^{2m}. If 3 | q, then ρ^q = −I and ac = ca reads u − w_c = w_c + ρ^{2m}u, i.e. (I − ρ^{2m})u = 2w_c. As
3 ∤ m, det(I − ρ^{2m}) = 3 is odd, so I − ρ^{2m} is invertible mod 2 and u ∈ 2Z². □

### 4.3 Theorem O — VALID

*Setting.* Hexacosm; a := t^q ∈ S with q ≥ 1 odd; b := (w, 6k) ∈ S with w ≠ 0, k ≠ 0. Put g := gcd(q, 6k) (odd),
L := q/g (odd; the order of 6k in Z/q), and E_g := {g, 2g, …, q−g} = {6ki mod q : 0 < i < L}. Note that 6k/g is even.
Here A_j = 0, so the columns are κ(v,ε) = {(v, ε+qj) : j ∈ Z}, with positions y_{v,ε}(j) = (v, ε+qj). Use the 2q phases
P_r of Lemma O.1. By Lemma O.1, L_tP_r = P_{r+1}, Act(P₀,P₁) is the set of type-0 columns, and on them the holes for
(P₀,P₁) are the even positions and the holes for (P₁,P₀) the odd positions (h(y(s)) = qs ≡ 0 resp. q (mod 2q)). On a
column κ(v,e) with 1 ≤ e ≤ q−1, P₀ contains {y(j), y(j+1)} iff (e+qj) mod 2q ≤ q−1 iff j is even; so π(P₀) = 0 there,
and a defect for P₀ (= P₁ on such columns) is a pair (t₁,t₂) with t₁ even and t₂ odd.

By Lemma S⁺ (single-pair version, §3.4) and Proposition C, Borel(S) follows once (P₀,P₁) has an (H2⁺) transition
system. Here it is.

*Pairing and bridges.* Let c(w) be the gcd of the coordinates of w and λ ∈ Hom(Z²,Z) with λ(w) = c(w) (w/c(w) is
primitive). V₀ := {v : ⌊λ(v)/c(w)⌋ even} satisfies Z² = V₀ ⊔ (V₀ + w), since λ(v+w) = λ(v) + c(w). The pairs are
{κ(v,0), κ(v+w,0)}, v ∈ V₀, with base points (v,0) and (v+w,0): y(j) = (v, qj), y′(j) = (v+w, qj). The bridges of the
pair of v are the 2(L−1) columns κ(v,e) and κ(v+w,e), e ∈ E_g, with positions z(j) = (v or v+w, e+qj). Each column of
type e ∈ E_g is a bridge of exactly one pair (of v if v ∈ V₀, of v − w otherwise), and bridges are passive. k₀ := 2(L−1).

*(H2⁺a).* For two points (v₁, e₁+qj), (v₂, e₂+qj) of one pair at position j,
(v₁, e₁+qj)⁻¹(v₂, e₂+qj) = (ρ^{−e₁−qj}(v₂−v₁), e₂−e₁), with v₂−v₁ ∈ {0, ±w} and e₁, e₂ ∈ {0} ∪ E_g. This element depends
only on (j mod 6, e₁, e₂, v₂−v₁), so finitely many elements occur; D := the largest of their word lengths.

*Routes.* Fix a pair v ∈ V₀, an integer s and ς ∈ {+1, −1}. Put p₀ := y(s) = (v, qs) and, for i = 1, …, L:
p̃_i := p_{i−1}·b^ς; if i < L, let β_i be the column of p̃_i, π_i the position of p̃_i on β_i, σ_i := +1 if π_i is even
and −1 if π_i is odd, and p_i := p̃_i·t^{3qσ_i} (the point of β_i at position π_i + 3σ_i); finally p_L := p̃_L.

**Claim R.** Assume ς = +1 and s ≡ 0 (mod 6), or ς = −1 and s ≡ 3 (mod 6). Then:
(a) p_L = y′(s′) with s′ ≡ s (mod 2);
(b) β₁, …, β_{L−1} are distinct bridges of the pair: β_i = κ(v+w, e_i) for odd i and κ(v, e_i) for even i, where
e_i := 6kςi mod q ∈ E_g. For ς = +1 they are {κ(v+w,6ki) : i odd} ∪ {κ(v,6ki) : i even}; for ς = −1 they are the other
L−1 bridges;
(c) on β_i, (t₁,t₂) := (min, max)(π_i, π_i+3σ_i) has t₁ even and t₂ = t₁+3 odd, a defect for P₀ = P₁;
(d) the L edges {p_{i−1}, p̃_i} (i = 1, …, L) are disjoint b-edges and form a perfect matching of the 2(L−1)+2 points
y(s), y′(s′) and p̃_i, p_i (i < L);
(e) the positions s′, π_i, π_i+3σ_i minus s depend only on ς (not on s within its residue class mod 6, nor on v).

*Proof of Claim R.* b⁻¹ = (−ρ^{−6k}w, −6k) = (−w, −6k), so a b^ς-step from a point of height h adds ςρ^hw to the
translation part and 6kς to the height; a hop by t^{±3q} keeps the translation part and adds ±3q to the height. Since
6kς ≡ 0 and 3q ≡ 3 (mod 6), the height at the start of step i is ≡ qs + 3(i−1) (mod 6), so step i adds
ςρ^{qs}(ρ³)^{i−1}w = ςρ^{qs}(−1)^{i−1}w. Under the assumption, ςρ^{qs} = I: for ς = +1, qs ≡ 0 (mod 6); for ς = −1,
qs ≡ 3 (mod 6) (q odd) and −ρ³ = I. So step i adds (−1)^{i−1}w, and after step i the translation part is v+w (i odd) or
v (i even). The height of p̃_i is qs + 6kςi + 3qΣ_{i′<i}σ_{i′} ≡ 6kςi (mod q), so p̃_i has type e_i, which is in E_g for
0 < i < L and 0 for i = L. Hence p_L ∈ κ(v+w, 0) (L odd), at position s′ = s + ς(6k/g) + 3Σ_{i<L}σ_i; 6k/g is even and
Σ_{i<L}σ_i ≡ L−1 ≡ 0 (mod 2), so s′ ≡ s (mod 2). This proves (a). (b) The e_i, 0 < i < L, are distinct because L is the
order of 6k in Z/q, and {6ki mod q : 0 < i < L} = E_g. For ς = −1, e_i = −6ki ≡ 6k(L−i), and i ↦ L−i exchanges odd and
even i (L odd); so ς = −1 uses κ(v+w, 6ki′) for even i′ and κ(v, 6ki′) for odd i′, the complement. (c) If π_i is even,
the defect is (π_i, π_i+3); if π_i is odd, it is (π_i−3, π_i) and π_i−3 is even. (d) The points lie on pairwise distinct
columns, except p̃_i ≠ p_i on β_i. Each point is an endpoint of exactly one of the edges: y(s) = p₀ of edge 1, p̃_i of
edge i, p_i of edge i+1 (i < L), y′(s′) = p̃_L of edge L. The edges are {x, xb^ς} with b ∈ S. (e) π_i − s =
(6kςi − e_i)/q + 3Σ_{i′<i}σ_{i′}, and the σ_{i′} are determined by the parities of the π_{i′}, which depend only on the
parity of s and on ς. □

*(H2⁺b).* Let Λ be the largest span (max − min of the positions s, s′, π_i, π_i+3σ_i) of the two route gadgets; by
Claim R(e) it does not depend on s or v, and Λ ≤ 2(6|k|/q + 3)L + 2. Put ℓ := Λ + 6. Given a window I of ℓ consecutive
integers: for (M,M′) = (P₀,P₁) choose s ≡ 0 (mod 6) so that the gadget of ς = +1 starts within the first 6 integers of
I; then all its positions lie in I. Its holes s, s′ are even, hence holes for (P₀,P₁) on κ(v,0) and κ(v+w,0) (Claim R(a)
and Lemma O.1); its defects are defects for P₀ on L−1 bridges of the pair (Claim R(b),(c)); its L edges form a perfect
matching of the 2(L−1)+2 points (Claim R(d)). For (P₁,P₀) use ς = −1 and s ≡ 3 (mod 6): the holes s, s′ are odd, as
required. So (H2⁺) holds with constants D, ℓ, k₀, the two orientations using complementary halves of the bridge list.
(For L = 1 there are no bridges and the gadget is the single b^ς-edge y(s) ~ y′(s + 6kς/q).)

Proposition C with Lemma S⁺ (single-pair version, L_tP_r = P_{r+1}, n = 2q ≥ 2, a = t^q ∈ S of infinite order) gives
Borel(S). □

*Evidence* (`code_blind_B/theorem_O.py`, not a proof): for 8 parameter sets (q, w, k) ∈ {(5,e₁,1), (5,(1,1),1), (3,e₁,1),
(7,e₁,−1), (9,(2,1),1), (1,e₁,1), (15,e₁,1), (5,(0,2),2)} (with extra generators where needed so that S generates Γ) the
script builds the gadgets by group multiplication, checks Claim R and the window property, computes D and ℓ (for example
q = 5, w = e₁, k = 1: L = 5, 8 bridges per pair, D = 8, ℓ = 24), and then builds the switched matching of Lemma S for
random finite F and both orientations, checking that it is a fixed-point-free involution made of S-edges, equals P₀ (or
P₁) on B(F,1), and differs from the target phase only inside B(F, D+ℓ+1). No defect occurred. A negative control (holes at
s ≡ 1 or 4 (mod 6)) fails as it should: the route then ends on κ(v + ρ^{qs}w, 0) instead of κ(v+w, 0).

## 5. P5 — hexacosm case split — VALID

I use only (ii) and (iv) of Lemma 6.1 ((iii) is not needed). Recall (E2): an element (w, 6k) is central iff w = 0.

*Proof.* If (A) holds, write h(c) = ±2m with m ≥ 1; h(c) ≡ ±2 (mod 6) means 3 ∤ m, and the odd a ∈ S has ac ≠ ca, so
Theorem K applies (its hypotheses are exactly these). Assume from now on that (A) fails: every c ∈ S with
h(c) ≡ ±2 (mod 6) commutes with every odd element of S. S_odd ≠ ∅ because χ is onto and S generates Γ.

*Sub-case α: some odd a = (u_a, q) ∈ S has 3 ∤ q.* (1) Every odd a′ ∈ S commutes with a: otherwise (E4) (ρ^q ∉ {±I})
makes ⟨a,a′⟩ ⊆ ⟨S_odd⟩ of finite index, contradicting (iv). (2) Every c ∈ S with h(c) ≡ ±2 (mod 6) commutes with a,
since (A) fails. (3) The remaining elements of S have t-exponent in 6Z, and not 0 by (ii). If all of them commuted with a,
then S ⊆ C(a), which is infinite cyclic by (E2) (ρ^q ≠ I); but Γ is not cyclic. So some b ∈ S with h(b) ∈ 6Z ∖ {0}
does not commute with a, and b is not central. (4) By Lemma O.2(ii), U := (I − ρ^q)⁻¹u_a ∈ Z² gives φ_U(a) = t^q.

*Sub-case β: every odd element of S has t-exponent in 3Z.* Since h(S) generates Z, some c ∈ S has h(c) ∉ 3Z; c is even,
so h(c) = 2m with 3 ∤ m. Fix an odd a = (u_a, q) ∈ S (3 | q). As (A) fails, c commutes with a, so u_a ∈ 2Z² by Lemma
O.2(iv), and U := u_a/2 gives φ := φ_U with φ(a) = t^q (Lemma O.2(ii)). For any odd a′ ∈ S, φ(a′) = (u′, q′) commutes
with φ(c) = t^{2m} (Lemma O.2(iv)); comparing t^{2m}(u′,q′) = (ρ^{2m}u′, q′+2m) with (u′,q′)t^{2m} = (u′, q′+2m) gives
ρ^{2m}u′ = u′, so u′ = 0 (ρ^{2m} has order 3). Likewise φ(c′) = t^{h(c′)} for every c′ ∈ S with h(c′) ≡ ±2 (mod 6)
(it commutes with a). So φ maps every element of S with t-exponent ∉ 6Z into ⟨t⟩. If every b ∈ S with h(b) ∈ 6Z were
central, then b = t^{h(b)} = φ(b), and φ(S) ⊆ ⟨t⟩ could not generate Γ. So some b ∈ S with h(b) ∈ 6Z is not central,
and h(b) ≠ 0 by (ii).

In both sub-cases (B) holds. *Then Theorem O applies to φ(S):* φ = φ_U is an automorphism (E5), so φ(S) is a finite
symmetric generating set; it contains φ(a^{±1}) = t^{±h(a)}, hence t^q for the odd q := |h(a)| ≥ 1; and
φ(b) = b = (w_b, 6k) by Lemma O.2(iii), with k = h(b)/6 ≠ 0 and w_b ≠ 0 (b not central). Theorem O gives Borel(φ(S)),
and Lemma F0 with the automorphism φ⁻¹ and S₀ := φ(S) gives Borel(S). □

*Evidence* (`code_blind_B/case_split.py`): 6000 random generating sets of the hexacosm group (generators with coordinates
in [−2,2]² and t-exponents up to 15 in absolute value): 2856 have ⟨S_odd⟩ of finite index, 124 are covered by Theorem B,
103 by Theorem B″, 2682 fall in (A), 188 in (B) sub-case α, 47 in (B) sub-case β (all with U = 0); a hand-made set
{(2e₁)t³, (1,−1)t², e₂t⁶} realises sub-case β with U = e₁ ≠ 0. In every case (B) the script checks φ_U(a) = t^{h(a)},
φ(b) = b non-central, and runs the two routes of §4.3 for φ(S). No set fell through.

## 6. P2 — tricosm: odd column generators

### 6.1 Lemma 10.1 — VALID

*Proof.* a ∈ S is odd, so it has infinite order, and P_π := {{g, ga} : χ(g) = π} is a perfect matching made of a-edges
(χ(ga) = χ(g) + 1); L_kP_π = P_{π+χ(k)} = P_{π+h(k)} (indices in Z/2). Act(P₀,P₁) is the set of all columns. For each
pair p = {κ,κ′} ∈ 𝒫 choose x ∈ κ and b = b_p ∈ E with xb ∈ κ′, and use the base points x and x′ := xb, so y(j) = xaʲ and
y′(j) = xbaʲ = y(j)·(a^{−j}baʲ). No bridges (k₀ = 0). The same system serves (P₀,P₁) and (P₁,P₀).
(H2\*a): d(y(j), y′(j)) = |a^{−j}baʲ|_S, and a^{−j}baʲ depends only on j mod 3 because a³ is central; so it is ≤ D.
Holes: P_π contains {y(j), y(j+1)} iff χ(y(j)) = χ(x) + j = π; so s is a hole for (P_π, P_{π+1}) on κ iff
χ(y(s)) = π, and on κ′ iff χ(y′(s)) = π, where χ(y′(j)) = χ(y(j)) since b is even.
(H2\*b): for j ∈ 3Z, aʲ is central, so y(j)b = xaʲb = xbaʲ = y′(j), an edge (b ∈ S) whose endpoints have
χ = χ(x) + j. Six consecutive integers contain two consecutive multiples j, j+3 of 3, of different parities; for
(M,M′) = (P_π, P_{π+1}) take the one with χ(x) + j ≡ π and s = s′ = j. So ℓ = 6.
Proposition C with n = 2 gives Borel(S). (Equivalently: these are (H1\*)–(H2\*) with D, ℓ = 6, k₀ = 0, and Lemma T\* of
constructor D with I1 gives the same conclusion.) □

### 6.2 Theorem B‴(i) — VALID

*Proof.* Replacing a by a⁻¹ (note a⁻¹b ≠ ba⁻¹ iff ab ≠ ba), assume q := h(a) > 0; q is odd and 3 ∤ q. Then
σ_q = Σ_{i<q}ρ^i equals I (q ≡ 1 mod 3) or I + ρ (q ≡ 2 mod 3), because I + ρ + ρ² = 0; det(I + ρ) = 1 in the
tricosm. So u := σ_q⁻¹w_a ∈ Z² gives ψ_u(t^q) = (σ_q u, q) = a (E5). Put S₀ := ψ_u⁻¹(S) and b₀ := ψ_u⁻¹(b) = (w₀, h₀):
S₀ is a finite symmetric generating set containing t^q, and b₀ ∈ S₀ is even and does not commute with t^q. As
t^q(w₀,h₀) = (ρ^qw₀, q+h₀) and (w₀,h₀)t^q = (w₀, h₀+q), and ρ^q ≠ I has no eigenvalue 1, this means w₀ ≠ 0.
Apply Lemma 10.1 to S₀, a := t^q ((t^q)³ = t^{3q} is central) and E := {b₀}. The t^q-columns are
κ(v,ε) = {(v, ε+qj)}, v ∈ Z², 0 ≤ ε < q. Let f(κ(v,ε)) := κ(v + w₀, (ε + h₀) mod q). For x := (v, ε+qj) with
ε + qj ≡ 0 (mod 3) (such j exists since 3 ∤ q), xb₀ = (v + ρ^{ε+qj}w₀, ε+qj+h₀) = (v + w₀, ε+qj+h₀) ∈ f(κ(v,ε)). f is a
bijection of the set of columns (inverse κ(v,ε) ↦ κ(v−w₀, (ε−h₀) mod q)) and fⁿ(κ(v,ε)) has translation part v + nw₀,
so f has no finite orbit. Choose a column κ₀ in each f-orbit (the set of columns is countable) and pair f^{2i}(κ₀) with
f^{2i+1}(κ₀), i ∈ Z: every pair is {κ, f(κ)}, so it has x ∈ κ with xb₀ ∈ f(κ). Lemma 10.1 gives Borel(S₀), and Lemma F0
with φ := ψ_u gives Borel(ψ_u(S₀)) = Borel(S). □

### 6.3 Theorem B‴(ii) — VALID

*Proof.* a is odd and central, so a = t^q with q odd and 3 | q (centre ⟨t³⟩); replacing a by a⁻¹, q > 0. As ⟨a⟩ is
central, the a-columns are the elements of Γ̄ := Γ/⟨a⟩, and for every x ∈ κ = g⟨a⟩, xb ∈ gb⟨a⟩ (gaʲb = gbaʲ). So
f(g⟨a⟩) := gb⟨a⟩ is a well-defined bijection of the columns with x ∈ κ ⟹ xb ∈ f(κ). Its orbits are infinite:
fⁿ(g⟨a⟩) = g⟨a⟩ iff bⁿ ∈ ⟨a⟩, and bⁿ = (nw_b, nh_b) (ρ^{h_b} = I since 3 | h_b), which is in ⟨a⟩ = {(0, qj)} only for
n = 0 (w_b ≠ 0). Pair along the orbits as in §6.2 and apply Lemma 10.1 with E := {b} (a³ = t^{3q} is central). □

### 6.4 Theorem B‴(iii) — VALID (it implies the hypothesis of (iv))

*Proof.* As in §6.3, a = t^q, q odd, 3 | q. Let b₁ = (w₁, h₁): gcd(h₁, q) = 1, so 3 ∤ h₁ and ρ^{h₁} ≠ I. The group
C := ⟨a, b₁⟩ is abelian (a is central) and lies in the centraliser of b₁, which is infinite cyclic with h injective on it
(E2); h(C) = gcd(q, h₁)Z = Z. So C = ⟨g₀⟩ with h(g₀) = 1, g₀ = (u₀, 1) = ψ_{u₀}(t). Since b₂ ∉ C, b₂′ := ψ_{u₀}⁻¹(b₂) =
(w′, h₂) ∉ ⟨t⟩, i.e. w′ ≠ 0. ⟨t, b₂′⟩ contains b₂′t^{−h₂} = (w′,0) and t(w′,0)t⁻¹ = (ρw′,0), so it has translations of
rank 2 and h-image Z: finite index by (E3). Applying ψ_{u₀}, ⟨a, b₁, b₂⟩ = ⟨g₀, b₂⟩ has finite index, hence so does
⟨a, S_even⟩ ⊇ ⟨a, b₁, b₂⟩. Now (iv) applies. □

### 6.5 Theorem B‴(iv) — VALID

*Proof.* As in §6.3, a = t^q, q > 0 odd, 3 | q, the a-columns are the elements of Γ̄ = Γ/⟨a⟩, and for b ∈ S_even every
x ∈ κ has xb ∈ κb̄. So it suffices to find a perfect matching of the graph 𝒞 on Γ̄ with edges {γ, γb̄}, b ∈ S_even,
b̄ ≠ 1: then every pair is {κ, κb̄} and Lemma 10.1 with E := S_even applies (a³ central).

*Reduction to K̄.* K := ⟨a, S_even⟩ has finite index; K̄ := K/⟨a⟩ ≤ Γ̄ is generated by the images of S_even. 𝒞 is the
disjoint union of its restrictions to the left cosets γK̄, and left multiplication by γ maps 𝒞[K̄] isomorphically onto
𝒞[γK̄]. Fixing a representative of each coset, it suffices to find a perfect matching of 𝒞[K̄].

*A finite quotient of even order.* L_K := K ∩ Z² has finite index in Z² (E3) and is normalised by K, so ρ^{h(k)}L_K = L_K
for k ∈ K and 2L_K ⊴ K. N₀ := 2L_K·⟨a⟩ is a normal subgroup of K (a is central) containing ⟨a⟩. Let h(K) = dZ; d | q
because a ∈ K. An element (2ℓ,0)aʲ = (2ℓ, qj) is a translation only for j = 0, so N₀ ∩ L_K = 2L_K and h(N₀) = qZ. By the
index formula for h|_K (kernel L_K), |Q| := [K : N₀] = [dZ : qZ]·[L_K : 2L_K] = 4q/d, which is even. Let π : K → Q := K/N₀;
π factors through K̄, and Q is generated by π(S_even). Let 𝒬 be the finite simple graph on Q with edges {x, x·π(s)},
s ∈ S_even, π(s) ≠ 1. It is connected, and vertex-transitive (left multiplications are automorphisms).

*𝒬 has a perfect matching.* Otherwise every maximum matching misses at least two vertices (|Q| is even), so some vertex
u₀ is missed by some maximum matching, i.e. ν(𝒬 − u₀) = ν(𝒬). By vertex-transitivity ν(𝒬 − u) = ν(𝒬) for every u. 𝒬 is
connected, so [LP, Theorem 3.1.13] (Gallai's Lemma; hypotheses: G connected and ν(G−u) = ν(G) for each u, both checked)
says 𝒬 is factor-critical, so |Q| − 1 is even: a contradiction. (A direct proof, for the record: if a maximum matching M
missed u ≠ v, choose such (M,u,v) with d(u,v) minimal, and w the neighbour of u on a shortest u–v path; M covers w, a
maximum matching N misses w, N covers u and v by minimality; the component of M Δ N at w is a path starting with an
M-edge; if it ends with an M-edge, N is not maximum; if it ends with an N-edge at x, M Δ path is a maximum matching missing
w and one of u, v, at distance < d(u,v): contradiction.)

*Lift.* Let M_Q be a perfect matching of 𝒬. For each edge {x,y} ∈ M_Q choose s_{x,y} ∈ S_even with x·π(s_{x,y}) = y and
put s_{y,x} := s_{x,y}⁻¹ ∈ S_even (S is symmetric; y·π(s_{x,y}⁻¹) = x). For k̄ ∈ K̄ with x := π(k̄) and y := M_Q(x), let
m(k̄) := k̄·s̄_{x,y}. Then π(m(k̄)) = y, so m(m(k̄)) = k̄s̄_{x,y}s̄_{y,x} = k̄, and m(k̄) ≠ k̄ because π(m(k̄)) ≠ π(k̄). So m is
a fixed-point-free involution of K̄ whose pairs are edges of 𝒞[K̄], i.e. a perfect matching of 𝒞[K̄]. □

*Evidence* (`code_blind_B/btriple.py`): for 4 sets of type (i) (after ψ_u⁻¹), 2 of type (ii) and 4 of type (iv)
(including the two P6 sets and {t^{±3}, t^{±15}, (e₁t^{10})^{±1}, (2e₁t^{10})^{±1}} with a = t^{15}, where
[Γ : ⟨a,S_even⟩] = 5 = 15/3 and several cosets occur), the script builds the pairing on a box of columns and checks that
it is a fixed-point-free involution, that each pair has x, b with xb in the partner column, that y(j)b = y′(j) with
χ(y(j)) = χ(y′(j)) = χ(x) + j for j ∈ 3Z, computes D, and in case (iv) checks |Q| = 4q/d, connectivity of 𝒬 and the
existence of a perfect matching (networkx). No defect occurred.

## 7. P3 — tricosm case split — VALID

I use only (iv) of Lemma 6.1 and that S generates Γ; (ii) and (iii) are not needed.

*Proof.* S_odd ≠ ∅ since χ is onto.

*(T1) Some odd a ∈ S has 3 ∤ h(a).* If an odd a′ ∈ S did not commute with a, then by (E4) (ρ^{h(a)} ∉ {±I}) ⟨a,a′⟩ would
have finite index, and so would ⟨S_odd⟩, contradicting (iv). So S_odd ⊆ C(a), which is infinite cyclic (E2); hence
⟨S_odd⟩ is a non-trivial subgroup of an infinite cyclic group, i.e. infinite cyclic. If every even element of S commuted
with a, then S ⊆ C(a) and Γ would be cyclic. So some even b ∈ S has ab ≠ ba, and Theorem B‴(i) applies.

*(T2) Every odd element of S has t-exponent in 3Z, and some odd a = (u,q) ∈ S is not central.* Then ρ^q = I and u ≠ 0,
so C(a) = Z² ⋊ 3Z by (E2). Since h(S) generates Z, some s ∈ S has h(s) ∉ 3Z; it is even, so h(s) = 2m with 3 ∤ m, and
s ∉ C(a). Taking c := s or s⁻¹, h(c) = 2m′ with m′ ≥ 1 and 3 ∤ m′, and ac ≠ ca. Theorem K applies (its hypotheses: an
element c with h(c) = ±2m′, m′ ≥ 1, 3 ∤ m′, and an odd a with ac ≠ ca).

*(T3) Every odd element of S is central.* Then S_odd ⊆ ⟨t³⟩, so ⟨S_odd⟩ = ⟨t^e⟩ with e the gcd of the t-exponents of
S_odd, an odd multiple of 3. As ⟨S_odd⟩ is central, Γ = ⟨S⟩ = ⟨t^e⟩·⟨S_even⟩. Let a ∈ S be odd, q := |h(a)|, and
K := ⟨a, S_even⟩. Every γ ∈ Γ is t^{ei}k₀ with k₀ ∈ ⟨S_even⟩ ⊆ K, so γK = t^{ei}K, and t^{ei}K depends only on
i mod (q/e) because t^q ∈ K. Hence [Γ : K] ≤ q/e ≤ q/3, and Theorem B‴(iv) applies (a is central and odd, K has finite
index).

The three cases are exhaustive: either some odd element has 3 ∤ h, or all have 3 | h and then some is non-central or all
are central. □

*Evidence* (`code_blind_B/case_split.py`): 6000 random generating sets of the tricosm group: 2432 with ⟨S_odd⟩ of finite
index, 103 Theorem B, 106 Theorem B″, 1356 (T1), 1762 (T2), 241 (T3); in each case every claimed property was checked
(T1: S_odd commutes with a, ⟨S_odd⟩ has no translation, an even b with ab ≠ ba; T2: the element c; T3: the index bound for
every odd a). No set fell through.

## 8. P0 — VALID (given the verified inputs listed)

*Proof.* Let Γ be the tricosm or the hexacosm group and S a finite symmetric generating set (1 ∉ S) with ⟨S_odd⟩ of
infinite index. S_odd ≠ ∅ because χ is onto.
1. If S contains a translation (u,0), u ≠ 0, Theorem B (with any odd element of S) gives Borel(S).
2. Otherwise, if S contains a with h(a) = ±1: if every even element of S were in ⟨a⟩, then S ⊆ ⟨S_odd⟩ (a ∈ S_odd) and
   ⟨S_odd⟩ = Γ, a contradiction. So some even b ∈ S is not in ⟨a⟩, and Theorem B″ gives Borel(S).
3. Otherwise S satisfies (ii), (iii), (iv) of Lemma 6.1. Tricosm: by §7, (T1) gives Borel(S) by B‴(i) (§6.2), (T2) by
   Theorem K, (T3) by B‴(iv) (§6.5). Hexacosm: by §5, (A) gives Borel(S) by Theorem K, (B) by Theorem O (§4.3) and
   Lemma F0.

*In particular*, sheet item (5)(d) describes its class as the generating sets that contain "no translation and no element
of t-exponent ±1, and its odd elements generate a subgroup of infinite index"; these have ⟨S_odd⟩ of infinite index, so
they are Borel-matchable. *FIID consequences:* if ⟨S_odd⟩ has finite index, sheet item (5)(c) gives an FIID perfect
matching of Cay(Γ,S); otherwise Borel(S) and the reduction of constructor_D §3.2 give one. So every Cayley graph (finite
symmetric generating set) of the tricosm and hexacosm groups has an FIID perfect matching, and with sheet item (4)(a)
(the other 8 closed flat 3-manifold groups) every Cayley graph of each of the ten closed flat 3-manifold groups has
one. □

Verified inputs this rests on: Theorem K (black box; hypotheses checked in §5 and §7), Theorems B and B″ (black boxes),
Lemma F0 (proof re-checked), Lemma G (proof re-checked) with import I1, and for the FIID consequences the reduction of
constructor_D §3.2 and sheet items (4)(a), (5)(c). Everything else above is proved here.

## 9. P6 — the test sets

All five sets generate Γ, contain no translation and no element of t-exponent ±1, and have ⟨S_odd⟩ cyclic, hence of
infinite index; so all five lie in the class of (5)(d). Hand computations (each also run in `code_blind_B/case_split.py`):

| S | group | generation | route to Borel(S) |
|---|---|---|---|
| {t^{±5}, (e₁t⁶)^{±1}} | hexacosm | g := (e₁t⁶)t⁻⁵ = (e₁,1), g⁶ = t⁶ (E1), so t = t⁶t⁻⁵, e₁ = gt⁻¹, and t e₁ t⁻¹ = (1,1) | §5 sub-case α with a = t⁵, U = 0, b = e₁t⁶ (no element has h ≡ ±2 mod 6, so (A) fails): Theorem O with q = 5, w = e₁, k = 1 (L = 5, 8 bridges per pair; code: D = 8, ℓ = 24) |
| {(e₁t⁵)^{±1}, ((1,1)t⁶)^{±1}} | hexacosm | a := e₁t⁵, a⁻¹ = (−ρe₁, −5) = (−(1,1), −5), so ((1,1)t⁶)a⁻¹ = t and at⁻⁵ = e₁ | §5 sub-case α: I − ρ⁵ = I − ρ⁻¹ = ρ, U = ρ⁻¹e₁ = (0,−1), φ_U(a) = t⁵, φ_U(b) = b; Theorem O for {t^{±5}, ((1,1)t⁶)^{±1}} (q = 5, w = (1,1), k = 1), then Lemma F0 |
| {(e₁t⁵)^{±1}, (e₂t⁶)^{±1}} | tricosm | a := e₁t⁵, a⁻¹ = (−ρ⁻⁵e₁, −5) = (−e₂, −5), so (e₂t⁶)a⁻¹ = t and at⁻⁵ = e₁ | §7 (T1): 3 ∤ 5, and with b := e₂t⁶, ab = (e₁+ρ²e₂, 11) = (2e₁, 11) ≠ (e₁+e₂, 11) = ba: B‴(i); here u = (0,−1), ψ_u⁻¹(S) = {t^{±5}, (e₂t⁶)^{±1}} |
| {(t³)^{±1}, (t⁸)^{±1}, (e₁t⁸)^{±1}} | tricosm | t = (t³)³t⁻⁸, e₁ = (e₁t⁸)t⁻⁸ | §7 (T3): a = t³ central, ⟨a, S_even⟩ = Γ (index 1 ≤ 3/3): B‴(iv), with |Q| = 4·3/1 = 12; B‴(iii) also applies (b₁ = t⁸, b₂ = e₁t⁸ ∉ ⟨t³,t⁸⟩ = ⟨t⟩); Theorem K does not (the only odd elements are central) |
| {t^{±15}, (e₁t^{10})^{±1}, (2e₁t^{10})^{±1}, (t⁶)^{±1}} | tricosm | (2e₁t^{10})(e₁t^{10})⁻¹ = (2e₁ − e₁, 0) = e₁, (e₁t^{10})e₁(e₁t^{10})⁻¹ = ρ^{10}e₁ = e₂, so Z² ⊆ ⟨S⟩; then t^{10}, and t³ from t^{15}, t⁶; gcd(10,3) = 1 gives t | §7 (T3): a = t^{15} central, ⟨a, S_even⟩ = Γ (index 1 ≤ 15/3): B‴(iv), with |Q| = 60. Neither (ii) (the even elements with non-zero translation part have h = 10 ∉ 3Z) nor (iii) (gcd(10,15) = 5, gcd(6,15) = 3) applies, so this set needs (iv) |

The script also confirms the two examples of sheet item (5)(d): tricosm {(e₁t³)^{±1}, (t⁴)^{±1}} falls in (T2) (Theorem K
with c = t⁴), hexacosm {(e₁t³)^{±1}, (e₁t²)^{±1}} in (A) (Theorem K with c = e₁t²).

## 10. P7 — scope: INVALID as literally stated; VALID in a corrected form; no bonus

The brief asks: "Confirm or refute: when ⟨S_odd⟩ has finite index, none of the above gives Borel(S); for example
S = {t^{±1}, (e₁t)^{±1}}."

*The general sentence is false.* Each of the following sets has ⟨S_odd⟩ ⊇ ⟨t, e₁t⟩ = Γ, and is Borel-matchable:
* S₂ = {t^{±1}, (e₁t)^{±1}, (e₁t⁶)^{±1}}, by the waypoints alone: in the hexacosm Theorem O applies (q = 1, b = e₁t⁶,
  w = e₁, k = 1); in the tricosm B‴(i) applies (a = t, b = e₁t⁶, tb = (ρe₁, 7) ≠ (e₁, 7) = bt).
* S₁ = {t^{±1}, (e₁t)^{±1}, (t²)^{±1}} (either group): Theorem B″ applies with a = e₁t, b = t² (t² ∉ ⟨e₁t⟩, since the
  only element of ⟨e₁t⟩ of t-exponent 2 is (e₁t)² = (e₁+ρe₁, 2) ≠ t²). This is the example of constructor_D §6.2.
* S₃ = {t^{±1}, (e₁t)^{±1}, e₁^{±1}}: Theorem B applies.

*Corrected statement (proved): nothing above gives Borel(S) when S has no even element; in particular for the example.*
Each result used here needs an even element of S: Theorem B (a translation), Theorem B″ (an even b ∉ ⟨a⟩), Theorem K
(an element c with h(c) = ±2m), Lemma 10.1 (each pair of the perfect matching 𝒫 of the a-columns needs some b ∈ E, a set
of even elements of S), B‴(i)–(iii) (an even b, resp. even b₁, b₂), B‴(iv) (⟨a, S_even⟩ of finite index, impossible when
S_even = ∅ because ⟨a⟩ is cyclic), Theorem O (b = (w,6k) ∈ S), and P0 (⟨S_odd⟩ of infinite index, impossible when
S = S_odd because S generates Γ). The example S = {t^{±1}, (e₁t)^{±1}} generates Γ (e₁ = (e₁t)t⁻¹) and has no even
element, so nothing above applies to it; its FIID perfect matching is given by (5)(c) (Cay(Γ,S) is bipartite).

*A structural reason (own observation, with proof).* Let S = S_odd. Then χ is a proper 2-colouring of Cay(Γ,S), and every
column generator a ∈ S is odd. For an odd a ∈ S put R_π(a) := {{g, ga} : χ(g) = π}, π ∈ Z/2 (the family of Lemma 10.1).
In every gadget of an (H2\*) or (H2⁺) transition system for an adjacent pair, the two holes have the same colour:
for (R_π(a), R_{π+1}(a)) both satisfy χ = π (§6.1, which does not use that a³ is central), and for the 2q phases of
Lemma O.1 both satisfy h ≡ r (mod 2q) for (P_r, P_{r+1}) and h ≡ r+q (mod 2q) for (P_{r+1}, P_r). A defect (t₁,t₂) on an
a-column has t₂ − t₁ odd, so its endpoints have different colours. So the 2k′+2 points of a gadget contain k′+2 points of
one colour and k′ of the other, and no k′+1 edges of the bipartite graph Cay(Γ,S) match them perfectly. Hence for
S = S_odd neither family has a transition system for any adjacent pair, and Proposition C cannot be applied with them.
This covers every two-phase family of Proposition C: such a family is the orbit of P₀ under left translation (h is
onto), it has two elements (a matching fixed by every L_k contains {1, c} with c its partner of 1, hence also
L_c{1, c} = {c, c²}, so c² = 1, impossible in the torsion-free group Γ), and by Lemma 6.2 of
constructor D ("Let M be a perfect matching of Cay(Γ,S) whose orbit {L_k M : k ∈ Γ} under left translation has exactly
two elements. Then there is a ∈ S with χ(a) = 1 such that the orbit is {R₀(a), R₁(a)}"; I re-checked its proof: the
stabiliser of M has index 2, χ is the only homomorphism onto Z/2 because Γ^ab is Z ⊕ Z/3 resp. Z, and χ(M(1)) = 0 would
force M(1)² = 1) it is {R₀(a), R₁(a)} for an odd a ∈ S. For families of more than two phases other than those of
Lemma O.1 I make no claim.

*Bonus.* None: I found no Borel perfect matching for S = {t^{±1},(e₁t)^{±1}} and make no claim either way.

## 11. Code (`targets/fiid-o2/code_blind_B/`, evidence only; one core, `nice -n 10`, every file < 20 kB)

* `gammagrp.py`: exact arithmetic in both groups, index of ⟨S⟩ through h(⟨S⟩) and a Hermite basis of ⟨S⟩ ∩ Z²
  (formula (E3)), generation test; self-test of associativity, inverses and ρ-orders.
* `theorem_O.py` (`nice -n 10 python3 theorem_O.py`, 6 random sets F per parameter set, about 3 minutes): §4.3, results
  quoted there.
* `btriple.py` (`nice -n 10 python3 btriple.py`, about 1 second): §6, results quoted there.
* `case_split.py` (`nice -n 10 python3 case_split.py 6000`, a few seconds): §5, §7, §9 and the dispatch of §8, results
  quoted there.

These computations check finite pieces of the constructions; they are not proofs of the infinite statements.

## 12. Weakest points and notes for the coordinator

1. P0 rests on Theorem K as a black box (cases (T2) and (A)), and on Theorems B and B″ for sets with a translation or an
   element of t-exponent ±1. I did not reconstruct these; their hypotheses are checked at each use.
2. P7 is false as literally stated (§10 gives three counterexamples); the corrected statement "nothing above applies when
   S has no even element" is proved, together with a colour-balance obstruction for the two phase families used here.
3. P3 holds with (iv) alone, and P5 with (ii) and (iv) alone; Lemma S holds with radius D + ℓ + 1; B‴(iii) is not an
   independent route (it implies the hypothesis of (iv)).
4. In Lemma G (verified input) step 3 applies (TL) to k⁻¹, not to "this k"; harmless, since (TL) is assumed for every k.
5. The statements of [CJMST, Theorems 1.3 and 4.8(a)] are taken from the quotes in blind_reconstruction_D §1.2 (an
   allowed verified file); I did not re-read the arXiv source. [LP, Theorem 3.1.13], the only external theorem I use
   beyond these, was checked against the text of the book, and §6.5 also gives a direct proof of the case used.
6. Lemma T\* of constructor D is not used: Lemma 10.1 goes through my Proposition C, which uses Lemma G.
7. The obstruction in §10 (no transition system when S has no even element) covers the two-phase families and the 2q
   phases of Lemma O.1 only; it says nothing about a Borel perfect matching for such S by other means.
