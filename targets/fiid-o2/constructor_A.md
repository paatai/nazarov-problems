Curated by Paata Ivanisvili

# Constructor A — target `fiid-o2` (problem N196, missing lemma O2): helical columns

Version 2 (December 21, 2026, 9:38 AM PST), fixes from `audit_hostile_A.md` §6: F1 Borel scope of Corollaries B4, B5,
Z (FIID for every S; Borel when ⟨S_odd⟩ has infinite index); F2 credit in "The O2 examples" (§9); F3 Gallai's lemma
cited as Lovász–Plummer, Theorem 3.1.13; F4 sheet text superseded by the audit's §9. Remark R1 added after Corollary Z.
No other change to the mathematics.

STATUS: (a) PROVED (Theorem H, Corollaries H1–H3: in the hexacosm group every S containing (w,2) with w ∉ (I+ρ)Z² is
Borel-matchable; with Corollary F, in both groups every S containing an element of t-exponent ±2 is Borel-matchable; the
hexacosm example {(e₁t³)^{±1}, (e₁t²)^{±1}} is settled). (b) PROVED (Corollary Z: in both groups every Cayley graph has
an FIID perfect matching, and every finite symmetric generating set S with ⟨S_odd⟩ of infinite index is Borel-matchable;
in particular every set in the class of (5)(d) is Borel-matchable). Tricosm: Corollary B5 (uses Gallai's lemma).
Hexacosm: Corollary O1 (Theorem K, or the new Theorem O after conjugating an odd element to t^q). The first tricosm
example {(e₁t³)^{±1}, (t⁴)^{±1}} is Corollary K1, and t-exponent ±4 in general is Corollary K4. No missing lemma remains
for target (b). Borel-matchability of the generating sets with ⟨S_odd⟩ of finite index that no Borel result covers
(e.g. {t^{±1}, (e₁t)^{±1}}) is not claimed.

Timestamps are PT, from `TZ=America/Los_Angeles date`. Readings and `code_A/` before 6:40 AM PST; this file begun
6:53 AM PST; part (a) complete before 7:52 AM PST; Theorem O, Corollaries O1 and Z and §12 written from 8:10 AM PST.

## Claims ledger

All results are for Γ = Z² ⋊_ρ Z, the tricosm or the hexacosm group. "Borel-matchable" is the notion of the N196 sheet,
item (5): for every free Borel action of Γ, the Schreier graph with edges {x, s·x}, s ∈ S, has a Borel perfect matching.
It implies that Cay(Γ,S) has an FIID perfect matching (constructor_D §3.2). "Verified" below means: accepted in the
audit of constructor_D (Lemma T*, I1, §3.2, Lemma F0, Corollary F, Lemma 6.1).

| Id | Statement | Tag | Where; depends on |
|---|---|---|---|
| L2.1 | c = (w,2): c³ = t⁶ is central; the cosets κ(v,ε) = (v,ε)⟨c⟩, v ∈ Z², ε ∈ {0,1}, partition Γ, and position j of κ(v,ε) has height ε+2j | [proved] | §2 |
| L2.2 | R^{(r)} = {{g,gc} : h(g)−r ≡ 0,1 (mod 4)}, r ∈ Z/4, are perfect matchings of c-edges with L_k R^{(r)} = R^{(r+h(k))}; on κ(v,ε) the parity of R^{(r)} is π_ε(r), the same function as for t² | [proved] | §2 |
| L2.3 | Edge rule: for odd a ∈ S and j ∈ 3Z, position j of κ(v,0) is adjacent to position j+η₀ of κ(v+A₀,1), and position j of κ(u,1) to position j+η₁ of κ(u+A₁,0), with A₀ = w_a − ρW_{η₀}, A₁ = ρw_a − W_{η₁} | [proved] | §2 |
| L2.4 | Δ := A₀+A₁ = (I+ρ)A₀ − w and (A₀,1) = ac^{−η₀}; so Δ = 0 iff (ac^{−η₀})² = c. Hexacosm: (I+ρ)Z² = {(x,y) : x+y ≡ 0 mod 3}, and w ∉ (I+ρ)Z² gives Δ ∉ (I+ρ)Z², so Δ ≠ 0 for every odd a | [proved] | §2 |
| H | Theorem H: in either group, if S ∋ c = (w,2) and an odd a with (ac^{−η₀})² ≠ c, then S is Borel-matchable | [proved] (new) | §3; Lemma T*, I1, §3.2 (verified) |
| H1 | Target (a): hexacosm, S ∋ (w,2) with w ∉ (I+ρ)Z² ⟹ S Borel-matchable, FIID perfect matching | [proved] | §4; H, L2.4 |
| H2 | In both groups, every S containing an element of t-exponent ±2 is Borel-matchable | [proved] | §4; H1, Corollary F (verified) |
| H3 | Hexacosm, S = {(e₁t³)^{±1}, (e₁t²)^{±1}} (example of (5)(d)) is Borel-matchable | [proved] | §4; H1 |
| H4 | With H2, a generating set is covered by none of the results in (5) and H2 iff it has no translation, no element of t-exponent ±1 or ±2, and ⟨S_odd⟩ has infinite index; then every even element has abs(h) ≥ 4 | [proved] | §4; Lemma 6.1 (verified) |
| NA | Exact checks: algebra (H0)–(H8) on boxes; the 12 ordered transitions of Theorem H as local gadgets for 17 pairs (c,a); the full Lemma T* construction with helical columns on finite quotients, 25 instances, all four cases; negative controls fail | [numerical] | §5; `code_A/helical_algebra.py`, `helical_gadgets.py`, `helical_torus.py` |

Part (b). New tools: Lemma G (reproduced), one-step switches (Lemma S), adjacent phases (Proposition C), and their
extension (H2⁺) with orientation-dependent bridges (Lemma S⁺).

| Id | Statement | Tag | Where; depends on |
|---|---|---|---|
| G, S, Sp | Lemma G: (TL) ⟹ Borel-matchable; Lemma S: a transition system for (P,Q) gives, for every finite F, a perfect matching equal to P on B(F,1) and to Q outside B(F,r₁); Lemma Sp: splicing | [proved] | §6; I1, §3.2 (verified); Lemma G is from blind_reconstruction_D §2, proof reproduced |
| C | Proposition C: a cyclic family P_r (r ∈ Z/q) of c-rung matchings with L_kP_r = P_{r+h(k)}, with transition systems for all adjacent pairs, makes S Borel-matchable | [proved] | §6; G, S, Sp |
| 7.1, 7.2 | c = (w,2m), 3 ∤ m: c³ = t^{6m} central, 4m phases, adjacent phases differ on one type; an odd a gives cycle displacements Δ_{ε₀}(σ), and some Δ_{ε₀}(σ) ≠ 0 iff ac ≠ ca | [proved] | §7 |
| 7.3 | S = {a^{±1}, c^{±1}}, h(c) = 4, h(a) ≡ ±3 (mod 8): opposite phases (P_r, P_{r+4}) have no (H2\*) system | [proved] | §7 |
| K | Theorem K: c ∈ S with h(c) = ±2m, 3 ∤ m, and an odd a ∈ S with ac ≠ ca ⟹ S Borel-matchable (both groups) | [proved] | §8; C, 7.1, 7.2 |
| K1 | Tricosm {(e₁t³)^{±1}, (t⁴)^{±1}} (first example of (b)) is Borel-matchable | [proved] | §8; K |
| K″, K4 | Theorem K″ (t⁴, an odd power of t and an even b = (w_b,h_b), w_b ≠ 0, in S); Corollary K4: in both groups every S with an element of t-exponent ±4 is Borel-matchable | [proved] | §9; C, K, ψ_u and Lemma F0 (verified) |
| K⁺, K5 | Theorem K⁺: general routes g₁, …, g_n for c with c³ central, conditions (R1)–(R3); Corollary K5: one-element routes, criterion ν₂(h(g)) ≠ ν₂(2m) | [proved] | §9; C, 7.1, 7.2 |
| 10.1, B‴ | Lemma 10.1 (two phases from a pairing of the columns of an odd a with a³ central); Theorem B‴ (i)–(iv), tricosm | [proved; (iv) uses Gallai's lemma, cited: Lovász–Plummer, *Matching Theory*, Theorem 3.1.13] | §10; Lemma T*, I1, §3.2 (verified) |
| B4, B5 | Tricosm: every S with a non-central odd element (B4), and every S (B5), has an FIID perfect matching, and is Borel-matchable if ⟨S_odd⟩ has infinite index | [proved; B5 uses Gallai's lemma (Lovász–Plummer, Theorem 3.1.13)] | §10; B‴, K, Lemma 6.1 (verified) |
| O.1, S⁺ | Odd column generator a: 2h(a) phases, holes of the two orientations of an adjacent pair in different χ-classes; Lemma S and Proposition C hold with (H2⁺), and one adjacent pair suffices | [proved] | §11; S, C |
| O.2 | Hexacosm: a = (u,q) odd has a⁶ = t^{6q}; for 3 ∤ q (or u ∈ 2Z²) a is conjugate to t^q by a translation, which fixes every (w, 6k) | [proved] | §11 |
| O | Theorem O: hexacosm, t^q ∈ S (q odd) and b ∈ S non-central with h(b) ∈ 6Z ∖ {0} ⟹ S Borel-matchable | [proved] | §11; O.1, S⁺ |
| O1 | Hexacosm: every S in the class of (5)(d) is Borel-matchable (Theorem K, or Theorem O after conjugation) | [proved] | §11; K, O, O.2, Lemma F0 (verified) |
| Z | Both groups: for every finite symmetric generating set S, Cay(Γ,S) has an FIID perfect matching, and S is Borel-matchable if ⟨S_odd⟩ has infinite index | [proved; uses Gallai's lemma for the tricosm] | §11; B5, O1, Theorems B, B″, Corollary C′ and Lemma 6.1 (verified) |
| NB | Exact checks of the routes, gadgets, assemblies and case splits of (b); negative controls fail | [numerical] | §12; `code_A/adjacent_gadgets.py`, `k_plus_checks.py`, `odd_columns.py`, `gallai_example.py`, `hex_general.py`, `hex_odd_columns.py` |

## §0 Readings

Read: `targets/ROLES.md`; `targets/NINTH_PASS_CANDIDATES.md` §2; the N196 sheet `problem.tex` (items (4)–(6)); in
`targets/fiid-matchings/`: `constructor_D.md` (all of version 2), `audit_hostile_D.md`, `blind_statements_D.md`,
`blind_reconstruction_D.md` (§1–§3, §7; Lemma G and its splicing remark are used in part (b)), and in `AUDIT.md` only the
sections on constructor D, hostile audit D, blind D and the coordinator verdict on constructor D; `code_D/gadget_check_general.py`
and `code_D/switch_four_phase.py`.

Not opened: in `targets/fiid-matchings/`, `constructor_E.md`, `audit_hostile_E.md`, `blind_statements_E*.md`,
`blind_reconstruction_E*.md`, any `code_*_E` directory, and the other sections of `AUDIT.md`; the folders
`whitenoise-longrange`, `kodaira-lower-tail`, `fiid-mapping-tori`, `plane-wave-level`, `rm-upper-tail`, `trig-*`,
`algebraic-variance`, `kostlan-variance-limit`; `STATE.md`, `PROGRESS.md`. No literature beyond the sources cited in
constructor_D and blind_reconstruction_D was opened; part (b) also cites Gallai's lemma (Lovász–Plummer, *Matching
Theory*, Theorem 3.1.13), stated in §10.

Version 2: read `targets/fiid-o2/audit_hostile_A.md` §§6–9 (and its section headings); no file of `targets/fiid-o2/`
named `blind_reconstruction_*`, `blind_statements_*` or `code_blind_*` was opened.

Notation (as in constructor_D §3.1). (v,n)(w,m) = (v+ρⁿw, n+m); ρ = [[0,−1],[1,−1]] (tricosm, order 3) or
ρ = [[1,−1],[1,0]] (hexacosm, order 6), written by rows. t = (0,1), e₁ = ((1,0),0), h(v,n) = n, χ = h mod 2. Cayley graphs
use right multiplication: edges {g, gs}, s ∈ S. Facts used: (F1) (y,k)⁻¹(u,0)(y,k) = (ρ^{−k}u, 0); (F2) the powers of an
element of order 3 in GL₂(Z) without eigenvalue 1 sum to 0. In both groups ρ² has order 3, so I+ρ²+ρ⁴ = 0, and t⁶ is
central (ρ⁶ = I). For an odd a = (w_a, h_a) put η₀ := (h_a−1)/2 and η₁ := η₀+1 = (h_a+1)/2.

## §1 Where the verified t²-column proof uses t-edges or W_j = 0

The verified proof behind Corollary F consists of the column set-up in the proof of Theorem D, Theorem D′, Theorem D″,
Corollary D‴, Lemma F0 and the automorphism ψ_u (constructor_D §6.5), on top of Lemma T*, I1 and §3.2. For a column
generator c = (w,2) we have c^j = (W_j, 2j) with W₀ = 0 and W_{j+1} = W_j + ρ^{2j}w; for c = t² all W_j are 0, and the
column through (v,ε) is the vertical line {(v, ε+2j)}. Here is every step that uses this, or uses t-edges, and what
replaces it for a helical column (all replacements are proved in §2–§3).

1. *Columns* (proof of Theorem D: "κ(v,ε) := {(v, ε+2j) : j ∈ Z}"). Uses W_j = 0. Helical: κ(v,ε) := (v,ε)⟨c⟩ =
   {(v + ρ^εW_j, ε+2j)}. These cosets still partition Γ and are indexed by (v,ε) ∈ Z² × {0,1} (Lemma 2.1). The
   Z²-coordinate now moves along the column, by ρ^εW_j, which is 3-periodic in j because c³ = t⁶.
2. *Phases* (proof of Theorem D: R^{(r)} := {{(v,n),(v,n+2)} : n − r ≡ 0, 1 (mod 4)}). Written with t²-edges. Helical:
   R^{(r)} := {{g, gc} : h(g) − r ≡ 0, 1 (mod 4)}. The proofs that these are perfect matchings, that
   L_k R^{(r)} = R^{(r+h(k))}, and the formulas π₀(r) = ⌈r/2⌉, π₁(r) = ⌊r/2⌋ (mod 2) use only h(gc) = h(g)+2 and
   h(kg) = h(k)+h(g). Unchanged (Lemma 2.2).
3. *Active and passive columns* (R^{(r)}, R^{(r+2)} differ on every column; R^{(m)}, R^{(m+1)} differ exactly on the
   columns of type m mod 2). Depends only on heights. Unchanged.
4. *Edge rules (E), (O) of Theorem D′.* "(v,2j)·a = (v+w, 2(j+η₀)+1)" uses (v,2j) = (v,0)t^{2j} and ρ^{2j} = I for
   j ∈ 3Z, and then reads the end point as position j+η₀ of the vertical column κ(v+w,1); the second step uses W_{η₀} = 0.
   Helical: for j ∈ 3Z, c^j is central (a power of t⁶), so y(j)·a = (v,0)·a·c^j, and (v,0)·a = (v+A₀, 1)c^{η₀} with
   A₀ = w_a − ρW_{η₀}; similarly A₁ = ρw_a − W_{η₁} replaces ρw (Lemma 2.3). The position shifts η₀, η₁ are unchanged.
   At positions j ∉ 3Z there are also a-edges, with other offsets; they are not used.
5. *Displacement* Δ := (I+ρ)w ≠ 0 in D′, "because −1 is not an eigenvalue of ρ", for the odd element (w,h) with w ≠ 0.
   This is the one genuinely new point. Helical: Δ := A₀ + A₁ = (I+ρ)A₀ − w (Lemma 2.4). It can vanish: exactly when
   (ac^{−η₀})² = c. In the hexacosm, w ∉ (I+ρ)Z² forces Δ ∉ (I+ρ)Z², so Δ ≠ 0 for every odd a, including a = t^h.
6. *Pairs of cases 1–2 of D′*, {κ(v,0), κ(v+w,1)} and {κ(u,1), κ(u+ρw,0)}: these use (E), (O). Helical:
   {κ(v,0), κ(v+A₀,1)} and {κ(u,1), κ(u+A₁,0)}. The hole bookkeeping is unchanged.
7. *Pairs and bridges of cases 3–4 of D′*: pairs {κ(v,0), κ(v+Δ,0)}, v ∈ V₀, bridge κ(v+w,1), and the second edge lands
   on κ(v+w+ρw,0). Helical: bridge κ(v+A₀,1), landing column κ(v+A₀+A₁,0) = κ(v+Δ,0); case 4 symmetrically with
   bridge κ(u+A₁,0). The choice of V₀ (Z² = V₀ ⊔ (V₀+Δ)) and of the defect (|t − x₁| ≤ 6) is unchanged.
8. *(H2\*a) in D and D′*: "y(j)⁻¹y′(j) and y(j)⁻¹z(j) depend only on j mod 3, because (v,n)⁻¹(v+w,n+k) = (ρ^{−n}w,k)".
   This uses vertical columns. Helical: y(j)⁻¹y′(j) = c^{−j}(b⁻¹b′)c^j for the base points b, b′, which depends only on
   j mod 3 because c³ is central. Same conclusion.
9. *(H2\*b)*: gadgets in a bounded window around s, s in a fixed class mod 6. Unchanged.
10. *Theorem D″, edges (E_v), (O_v), (E_v⁻), (O_v⁻)*: "(x,n)·a^{±1} = (x, n±h) for every point" uses a = t^h, W_j = 0 and
    t-edges at all positions. For helical columns, t^h does not commute with c in general, so these edges exist with fixed
    offsets only at j ∈ 3Z. Not needed: D″ was required only when Δ = 0 for every odd a ∈ S, which cannot happen in
    the situation of target (a) (item 5).
11. *Theorem D″, b-edges (B0), (B1)* (at j ∈ 3Z, with W_j = 0 for the columns). Not needed, for the same reason.
12. *Corollary D‴*: the case split "some odd element has non-zero translation part (D′) / every odd element is a power
    of t (D″)" is the t² form of Δ ≠ 0 / Δ = 0. Helical: the split is (ac^{−η₀})² ≠ c / = c. For target (a) only the
    first branch occurs.
13. *Corollary F*: ψ_u straightens c = ((I+ρ)u, 2) to t², and Corollary D‴ is applied to ψ_u⁻¹(S). For
    w ∉ (I+ρ)Z² no automorphism maps t^{±2} to (w,2) (Remark after Corollary F). Replaced by the direct Theorem H.
14. *Theorem D's special edges (E0), (E1), (O0), (O1)* (positions j ≢ 0 mod 3, t²-columns). Not needed (D′ supersedes D).
15. Lemma T*, I1, the reduction §3.2 and Lemma F0 contain nothing specific to t-columns. Unchanged.

## §2 Helical columns for c = (w,2)

Fix c = (w,2) ∈ Γ (either group) and define W_j ∈ Z² by c^j = (W_j, 2j), j ∈ Z.

**Lemma 2.1 (columns)** [proved].
(i) W_{p+q} = W_p + ρ^{2p}W_q for all p, q ∈ Z; W₃ = 0 and W_{j+3} = W_j; c³ = t⁶ = (0,6), and t⁶ is central.
(ii) For v ∈ Z² and ε ∈ {0,1} put κ(v,ε) := (v,ε)⟨c⟩ and y_{v,ε}(j) := (v,ε)c^j = (v + ρ^εW_j, ε+2j). Every g = (u,n) ∈ Γ
equals y_{v,ε}(j) for exactly one triple (v,ε,j): ε ∈ {0,1} with ε ≡ n (mod 2), j = (n−ε)/2, v = u − ρ^εW_j. So the
cosets κ(v,ε) are pairwise distinct and partition Γ. Call ε the *type* of κ(v,ε), (v,ε) its *base point*, and j the
*position* of y_{v,ε}(j); its height is ε+2j.
(iii) For s = (v_s, m) ∈ Γ and j ∈ Z, c^j s c^{−j} = ((I−ρ^m)W_j + ρ^{2j}v_s, m). This depends only on j mod 3, and equals s
for j ∈ 3Z (then c^j = t^{2j} is central).

*Proof.* (i) c^p c^q = (W_p + ρ^{2p}W_q, 2p+2q) is the group law. ρ² has order 3 in both groups and no eigenvalue 1, so
I+ρ²+ρ⁴ = 0 by (F2) and W₃ = (I+ρ²+ρ⁴)w = 0. Hence c³ = (0,6) = t⁶, and (0,6)(v,n) = (ρ⁶v, n+6) = (v,n)(0,6) since ρ⁶ = I.
Then W_{j+3} = W_j + ρ^{2j}W₃ = W_j. (ii) (v,ε)c^j = (v + ρ^εW_j, ε+2j) by the group law. The height n = ε+2j determines ε
and j, and then u determines v. (iii) c^{−j} = (−ρ^{−2j}W_j, −2j), c^j s = (W_j + ρ^{2j}v_s, 2j+m), and so
c^j s c^{−j} = (W_j + ρ^{2j}v_s − ρ^{2j+m}ρ^{−2j}W_j, m). W_j and ρ^{2j} are 3-periodic in j; for j ∈ 3Z, c^j = (c³)^{j/3}
is a power of t⁶. □

**Lemma 2.2 (phases)** [proved]. For r ∈ Z/4 let R^{(r)} := {{g, gc} : g ∈ Γ, h(g) − r ≡ 0 or 1 (mod 4)}. Then:
(i) R^{(r)} is a perfect matching of Cay(Γ,S) made of c-edges, whenever c ∈ S.
(ii) L_k R^{(r)} = R^{(r+h(k))} for every k ∈ Γ, so Φ := {R^{(r)} : r ∈ Z/4} is invariant under left translation.
(iii) On κ(v,ε), {y(j), y(j+1)} ∈ R^{(r)} iff ε+2j−r ≡ 0, 1 (mod 4). So the parity of R^{(r)} on κ(v,ε) (for the positions
y = y_{v,ε}) is π_ε(r), where π₀(r) = ⌈r/2⌉ mod 2 and π₁(r) = ⌊r/2⌋ mod 2; (π₀,π₁) = (0,0), (1,0), (1,1), (0,1) for
r = 0, 1, 2, 3, and π₀(r) − π₁(r) ≡ r (mod 2).
(iv) R^{(r)} and R^{(r+2)} differ on every column. R^{(m)} and R^{(m+1)} differ exactly on the columns of type m mod 2; on the
columns of the other type ε′ they have the common parity π_{ε′}(m) = π_{ε′}(m+1).

*Proof.* This is the proof in constructor_D (Theorem D, "Phases"), which uses only h(gc) = h(g)+2 and h(kg) = h(k)+h(g).
(i) If h(g)−r ≡ 0, 1, then g lies in the rung {g, gc}; otherwise h(gc⁻¹)−r ≡ 0, 1 and g lies in {gc⁻¹, g}. The only rungs
that can contain g are these two, and exactly one of h(g), h(g)−2 is ≡ r or r+1 (mod 4). (ii) L_k{g, gc} = {kg, kgc}.
(iii) h(y(j)) = ε+2j. For ε = 0 the condition is 2j ≡ r or r+1 (mod 4), so j ≡ ⌈r/2⌉ (mod 2); for ε = 1 it is
2j ≡ r−1 or r, so j ≡ ⌊r/2⌋. (iv) Read off from the table in (iii). □

**Lemma 2.3 (edges at positions in 3Z)** [proved]. Let a = (w_a, h_a) be odd, η₀ = (h_a−1)/2, η₁ = (h_a+1)/2, and put
A₀ := w_a − ρW_{η₀},  A₁ := ρw_a − W_{η₁}.
Then for all v, u ∈ Z² and j ∈ 3Z:
 (E) y_{v,0}(j)·a = y_{v+A₀,1}(j+η₀): position j of κ(v,0) is adjacent to position j+η₀ of κ(v+A₀,1);
 (O) y_{u,1}(j)·a = y_{u+A₁,0}(j+η₁): position j of κ(u,1) is adjacent to position j+η₁ of κ(u+A₁,0).

*Proof.* For j ∈ 3Z, c^j is central (Lemma 2.1(iii)), so y_{v,0}(j)·a = (v,0)c^j a = (v,0)a c^j. Now
(v,0)a = (v+w_a, 1+2η₀), and y_{x,1}(η₀) = (x + ρW_{η₀}, 1+2η₀); so (v,0)a = y_{v+A₀,1}(η₀) = (v+A₀,1)c^{η₀}, and
(v,0)a c^j = (v+A₀,1)c^{η₀+j}. Likewise (u,1)a = (u+ρw_a, 2η₁) = (u+A₁, 0)c^{η₁}, because y_{x,0}(η₁) = (x + W_{η₁}, 2η₁). □

**Lemma 2.4 (displacement)** [proved]. In the notation of Lemma 2.3 put Δ := A₀ + A₁.
(i) ac^{−η₀} = (A₀, 1) and Δ = (I+ρ)A₀ − w; equivalently (Δ,0) = (ac^{−η₀})²c^{−1}. Hence Δ = 0 iff (ac^{−η₀})² = c.
(ii) Hexacosm: (I+ρ)Z² = {(x,y) ∈ Z² : x+y ≡ 0 (mod 3)}, a ρ-invariant subgroup of index 3. If w ∉ (I+ρ)Z², then
Δ ∉ (I+ρ)Z², in particular Δ ≠ 0, for every odd a ∈ Γ.
(iii) For c = t² (w = 0, all W_j = 0): A₀ = w_a, A₁ = ρw_a, Δ = (I+ρ)w_a, the data of Theorem D′; and Δ = 0 iff w_a = 0
(−1 is not an eigenvalue of ρ). So the dichotomy Δ ≠ 0 / Δ = 0 is the D′ / D″ split of Corollary D‴.

*Proof.* (i) c^{−η₀} = (−ρ^{−2η₀}W_{η₀}, −2η₀), so ac^{−η₀} = (w_a − ρ^{h_a−2η₀}W_{η₀}, h_a−2η₀) = (w_a − ρW_{η₀}, 1). By
Lemma 2.1(i), W_{η₁} = W_{1+η₀} = W₁ + ρ²W_{η₀} = w + ρ²W_{η₀}. So
Δ = w_a − ρW_{η₀} + ρw_a − w − ρ²W_{η₀} = (I+ρ)(w_a − ρW_{η₀}) − w = (I+ρ)A₀ − w. Also (A₀,1)² = ((I+ρ)A₀, 2), and
((I+ρ)A₀, 2)c^{−1} = ((I+ρ)A₀, 2)(−ρ^{−2}w, −2) = ((I+ρ)A₀ − w, 0).
(ii) I+ρ = [[2,−1],[1,1]] maps (x₀,y₀) to (2x₀−y₀, x₀+y₀), whose coordinate sum 3x₀ is divisible by 3. Both
(I+ρ)Z² and {x+y ≡ 0 mod 3} have index 3 in Z² (det(I+ρ) = 3), so they are equal; ρ commutes with I+ρ, so the subgroup
is ρ-invariant. If Δ ∈ (I+ρ)Z², then w = (I+ρ)A₀ − Δ ∈ (I+ρ)Z².
(iii) Substitute W = 0. □

*Remark (symmetry).* If S ∋ (w,−2), then S ∋ (w,−2)⁻¹ = (−ρ²w, 2), and −ρ²w ∈ (I+ρ)Z² iff w ∈ (I+ρ)Z² (ρ-invariance).
So "S contains (w,±2) with w ∉ (I+ρ)Z²" does not depend on the sign.

## §3 Theorem H

### 3.1 Cited results (exact statements, from constructor_D, verified)

*§3.2 (FIID reduction).* "Let Ω = [0,1]^Γ with the shift (γ·ω)(g) = ω(γ⁻¹g), product measure μ, and free part Ω₀ (Borel,
invariant, μ-conull since Γ is infinite). Suppose M is a Borel perfect matching of 𝒢_S(Ω₀). Put
Φ(ω) := {{g,g′} : {φ_ω(g), φ_ω(g′)} ∈ M}. Then Φ(ω) is a perfect matching of Cay(Γ,S), Φ is measurable, and
Φ(γ·ω) = L_γΦ(ω), because φ_{γω} = φ_ω ∘ L_{γ⁻¹}. So Φ is an FIID perfect matching." Here φ_x(g) := g⁻¹·x.

*I1 (§3.3).* "for every N there is a Borel partition X = A ⊔ B such that every component of 𝒢^{≤N}[A] and of 𝒢^{≤N}[B]
is finite", for every free Borel action of Γ and the graph metric of any finite generating set (CJMST Theorem 1.3 = 6.4
and Theorem 4.8(a)).

*(H1\*)*: "a ∈ S has infinite order. Columns are the left cosets g⟨a⟩, with positions j ↦ ga^j. Φ is a finite set of
perfect matchings of Cay(Γ,S), invariant under left translation, each consisting of a-edges. [...] Once positions y(j)
on κ are fixed, write π_κ(P) ∈ Z/2 for the parity of the j with {y(j), y(j+1)} ∈ P."

*Holes and defects*: "Hole at s for (P, P′), where π_κ(P) ≠ π_κ(P′): s ≡ π_κ(P) (mod 2). Then P contains
{y(s−2), y(s−1)} and P′ contains {y(s+1), y(s+2)}, so P on the positions < s and P′ on the positions > s match every point
of κ except y(s). Defect (t₁, t₂) for P, where t₁ < t₂: t₁ ≡ π_κ(P) and t₂ ≡ π_κ(P) + 1. Then P on the positions outside
[t₁, t₂], together with the other perfect matching of κ on the positions in (t₁, t₂), match every point of κ except
y(t₁), y(t₂)."

*(H2\*)*: "For each ordered pair (P, Q) of distinct elements of Φ there is a transition system. Let Act(P,Q) be the set of
columns on which P and Q differ. The system consists of a perfect matching 𝒫 of Act(P,Q), base points on the columns of
each pair {κ,κ′} ∈ 𝒫 (positions y(j), y′(j)), and, for each pair, a list of k bridges (k = 0 allowed): distinct columns
β¹, …, β^k ∉ Act(P,Q) with positions z^i(j). No column is a bridge of two pairs. There are constants D, ℓ, k₀, the same
for all pairs and all (P,Q), such that k ≤ k₀ and:
 (a) y(j), y′(j), z¹(j), …, z^k(j) are pairwise at distance ≤ D, for every j;
 (b) for every set I of ℓ consecutive integers and each (M, M′) ∈ {(P,Q), (Q,P)} there is a gadget in I. Without bridges:
 s, s′ ∈ I with y(s) ~ y′(s′), s a hole on κ and s′ a hole on κ′ for (M, M′). With bridges: s, s′ ∈ I and, for each i,
 t₁^i < t₂^i in I such that s, s′ are holes on κ, κ′ for (M, M′), (t₁^i, t₂^i) is a defect on β^i for M (M and M′ agree on
 β^i), and k+1 disjoint edges form a perfect matching of the 2k+2 points y(s), y′(s′), z^i(t₁^i), z^i(t₂^i)."

*Lemma T\** (§4.5): "Assume (H1\*)–(H2\*) with constants D, ℓ, k₀, and put c := D, R := 4D + ℓ + 2, N := 2R + 2. Then the
conclusion of Lemma T holds: for every free Borel action and every Borel partition X = A ⊔ B with all components of
𝒢^{≤N}[A] and 𝒢^{≤N}[B] finite, 𝒢_S(X) has a Borel perfect matching. With I1 and §3.2, Cay(Γ,S) has an FIID perfect
matching." (In Lemma T* the letter a is the column generator; below it is c, and a denotes an odd element of S.)

*Lemma F0*: "Let φ be an automorphism of Γ and S₀ a finite symmetric generating set. If the Schreier graph of S₀ has a
Borel perfect matching for every free Borel action of Γ, then so does the Schreier graph of φ(S₀)."

*Corollary F*: "(a) Tricosm: if a finite symmetric generating set S contains an element of t-exponent ±2, then every free
Borel action of Γ has a Borel perfect matching of its Schreier graph, and Cay(Γ,S) has an FIID perfect matching.
(b) Hexacosm: the same holds if S contains an element (w,2) with w ∈ (I+ρ)Z²."

*Lemma 6.1*: "S is covered by none of Theorems B, B″ and Corollary C′ if and only if (ii) S contains no non-trivial
translation (S ∩ Z² ⊆ {1}); (iii) every element of S of odd t-exponent h has |h| ≥ 3; and (iv) H = ⟨S_odd⟩ has infinite
index in Γ. Such an S contains an element of non-zero even t-exponent." (Theorems B, B″ and Corollary C′ are the first
two conditions of the sheet's (5)(b) and the sheet's (5)(c).)

### 3.2 Statement and proof

**Theorem H** [proved]. Let Γ be the tricosm or the hexacosm group, and S a finite symmetric generating set containing
c = (w,2) and an odd element a with (ac^{−η₀})² ≠ c, where η₀ = (h(a)−1)/2 (equivalently, Δ ≠ 0 in Lemma 2.4;
equivalently, ac ≠ ca, by the Remark after Theorem K in §8). Then
S is Borel-matchable, and Cay(Γ,S) has an FIID perfect matching.

For c = t² the hypothesis says that a has non-zero translation part (Lemma 2.4(iii)), and Theorem H is Theorem D′.

*Proof.* We apply Lemma T* with column generator c. It has infinite order (h(c) = 2), and Φ = {R^{(r)} : r ∈ Z/4} of
Lemma 2.2 satisfies (H1\*). Columns are κ(v,ε) with base points (v,ε) and positions y_{v,ε}(j) = (v,ε)c^j (Lemma 2.1).
Let A₀, A₁, Δ be as in Lemmas 2.3–2.4 for the given a; Δ ≠ 0 by hypothesis. Write Δ = m₀Δ₀ with m₀ ≥ 1 and Δ₀ primitive,
choose a homomorphism λ : Z² → Z with λ(Δ₀) = 1, and put V₀ := {v ∈ Z² : ⌊λ(v)/m₀⌋ even}. Since λ(v+Δ) = λ(v) + m₀,
v ∈ V₀ iff v+Δ ∉ V₀, so Z² = V₀ ⊔ (V₀+Δ).

Let (P,Q) = (R^{(r)}, R^{(r′)}) with r ≠ r′, and (M,M′) ∈ {(P,Q),(Q,P)} with M = R^{(r_lo)}. By Lemma 2.2(iii), a hole at
s on an active column of type ε for (M,M′) means s ≡ π_ε(r_lo) (mod 2), and on a passive column of type ε a defect for M
is a pair t₁ < t₂ with t₁ ≡ π_ε(r_lo) and t₂ ≡ t₁+1. Note r_lo ∈ {r, r′}.

1. r′ = r+2 and r ≡ η₀ (mod 2). All columns are active (Lemma 2.2(iv)). Pairs {κ(v,0), κ(v+A₀,1)} for all v ∈ Z² (a
   perfect matching of all columns, as v ↦ v+A₀ is a bijection); positions y = y_{v,0}, y′ = y_{v+A₀,1}; no bridge. By
   (E), y(s) ~ y′(s+η₀) for s ∈ 3Z. Take s ∈ 3Z with s ≡ π₀(r_lo) (mod 2). Since r_lo ≡ r ≡ η₀ and
   π₀(r_lo) − π₁(r_lo) ≡ r_lo, we get s+η₀ ≡ π₁(r_lo). So s and s+η₀ are holes.
2. r′ = r+2 and r ≡ η₁ (mod 2). Pairs {κ(u,1), κ(u+A₁,0)} for all u; positions y = y_{u,1}, y′ = y_{u+A₁,0}; no bridge.
   By (O), y(s) ~ y′(s+η₁) for s ∈ 3Z. Take s ∈ 3Z with s ≡ π₁(r_lo); then s+η₁ ≡ π₁(r_lo) + r_lo ≡ π₀(r_lo). Holes.
3. {r, r′} = {m, m+1} with m even. Active columns: type 0; passive: type 1, where M has parity π := π₁(m) = π₁(m+1).
   Pairs {κ(v,0), κ(v+Δ,0)} for v ∈ V₀ (a perfect matching of the type-0 columns, since Z² = V₀ ⊔ (V₀+Δ)). Bridge
   β := κ(v+A₀,1): passive, and v ↦ v+A₀ is injective, so no column is a bridge of two pairs. Positions y = y_{v,0},
   y′ = y_{v+Δ,0}, z = y_{v+A₀,1}. By (E), y(s) ~ z(s+η₀) for s ∈ 3Z. By (O) applied to u = v+A₀, z(t) ~ y′(t+η₁) for
   t ∈ 3Z, because u+A₁ = v+Δ. Put p₀ := π₀(r_lo), take s ∈ 3Z with s ≡ p₀ (mod 2), and put x₁ := s+η₀. Let t range over
   T := {t ∈ 3Z : t ≡ p₀+η₁ (mod 2)}, a residue class mod 6; for t ∈ T, s′ := t+η₁ ≡ p₀. So y(s) and y′(s′) are holes.
   The bridge points x₁ ≡ p₀+η₀ and t ≡ p₀+η₀+1 have opposite parities. If x₁ ≡ π, take t := min{t ∈ T : t > x₁}; then
   (x₁, t) is a defect for M on β. Otherwise take t := max{t ∈ T : t < x₁}; then t ≡ π and (t, x₁) is a defect. In both
   cases |t − x₁| ≤ 6. The gadget edges are y(s)z(x₁) and z(t)y′(s′): two disjoint edges matching the four points.
4. {r, r′} = {m, m+1} with m odd. Active: type 1; passive: type 0, with π := π₀(m) = π₀(m+1). Pairs {κ(u,1), κ(u+Δ,1)},
   u ∈ V₀; bridge β := κ(u+A₁,0), injective in u. Positions y = y_{u,1}, y′ = y_{u+Δ,1}, z = y_{u+A₁,0}. By (O),
   y(s) ~ z(s+η₁) (s ∈ 3Z); by (E) applied to v = u+A₁, z(t) ~ y′(t+η₀) (t ∈ 3Z), since v+A₀ = u+Δ. Put p₁ := π₁(r_lo),
   s ∈ 3Z with s ≡ p₁, x₁ := s+η₁, and let t range over {t ∈ 3Z : t ≡ p₁+η₀}, so that s′ := t+η₀ ≡ p₁. The bridge
   points x₁ ≡ p₁+η₁ and t ≡ p₁+η₀ have opposite parities; choose t as in case 3. Edges y(s)z(x₁) and z(t)y′(s′).

The bridges in cases 3–4 are not active, so (H2\*) holds with k₀ = 1, provided (a) and (b) hold.

(H2\*b). Put e := |η₀| + |η₁| + 6. In every case all positions of the gadget lie in [s−e, s+e], and the admissible s form
a residue class mod 6. Let ℓ := 2e+6. A set I = [α, α+ℓ−1] contains some admissible s in [α+e, α+e+5], and then
[s−e, s+e] ⊆ I. This holds for both orientations (M,M′).

(H2\*a). In every case each of y′(j), z(j) has the form b′c^j, where b′ is the base point of its column, and
b⁻¹b′ = (ρ^{−ε}X, ε′−ε) for the base point b = (v,ε) of κ, where X ∈ {A₀, A₁, Δ} and the types ε, ε′ depend only on the
case, not on v. Then y(j)⁻¹y′(j) = c^{−j}(b⁻¹b′)c^j, which by Lemma 2.1(iii) depends only on j mod 3. So the elements
y(j)⁻¹y′(j), y(j)⁻¹z(j) and z(j)⁻¹y′(j), over all pairs, all j and the four cases, form a finite set G_fin ⊆ Γ. Put
D := max{1, max_{g ∈ G_fin} |g|_S}; since d(x,y) = |x⁻¹y|_S, (H2\*a) holds.

Lemma T* gives a Borel perfect matching of 𝒢_S(X) for every free Borel action and every partition as in I1 with
N = 2R+2; I1 supplies the partition. So S is Borel-matchable, and §3.2 gives the FIID perfect matching. □

*Remark.* The proof uses a only through Lemmas 2.3–2.4, and only a-edges at positions in 3Z. It never uses that a has
non-zero translation part: in the hexacosm, a = t^h (h odd) works for every c = (w,2) with w ∉ (I+ρ)Z², and in the
tricosm for every c with (t^h c^{−η₀})² ≠ c. In the tricosm, Δ = 0 does occur, e.g. c = (e₂, 2) and a = t³: there
t³ is central, A₀ = −ρw, and Δ = −(I+ρ+ρ²)w = 0.

## §4 Corollaries for target (a)

**Corollary H1 (target (a))** [proved]. In the hexacosm group, let S be a finite symmetric generating set containing an
element (w,±2) with w ∉ (I+ρ)Z². Then S is Borel-matchable, and Cay(Γ,S) has an FIID perfect matching.

*Proof.* By the Remark after Lemma 2.4, S contains c = (w′,2) with w′ ∉ (I+ρ)Z². χ = h mod 2 maps Γ onto Z/2 and S
generates Γ, so S contains an odd element a. By Lemma 2.4(ii), Δ ≠ 0 for this a, i.e. (ac^{−η₀})² ≠ c. Theorem H
applies. □

**Corollary H2** [proved]. In both groups, every finite symmetric generating set S that contains an element of
t-exponent ±2 is Borel-matchable; hence Cay(Γ,S) has an FIID perfect matching.

*Proof.* S contains some c = (w,2) (if (w,−2) ∈ S, take its inverse). Tricosm: Corollary F(a). Hexacosm: if
w ∈ (I+ρ)Z², Corollary F(b); otherwise Corollary H1. □

**Corollary H3** [proved]. In the hexacosm group, S = {(e₁t³)^{±1}, (e₁t²)^{±1}} is Borel-matchable, and Cay(Γ,S) has an
FIID perfect matching.

*Proof.* S generates Γ. Put a := e₁t³ = (e₁,3) and c := e₁t² = (e₁,2), and compute in the hexacosm, where
ρe₁ = (1,1), ρ²e₁ = (0,1), ρ³ = −I. First ac⁻¹ = (e₁ − ρ³ρ^{−2}e₁, 1) = (e₁ − ρe₁, 1) = ((0,−1), 1) =: b. Then
b² = ((I+ρ)(0,−1), 2) = ((1,−1), 2), and c·b^{−2} = ((1,0),2)·(−ρ^{−2}(1,−1), −2) = ((1,0) − (1,−1), 0) = ((0,1), 0) = e₂.
Conjugating, b e₂ b⁻¹ = (ρe₂, 0) = ((−1,0),0), so Z² ⊆ ⟨S⟩. Finally t = ((0,1),0)·b, since
((0,1),0)((0,−1),1) = ((0,0),1). So ⟨S⟩ = Γ (`code_A/helical_algebra.py` (H7) checks a second word for the same
conclusion). S is in the class of Lemma 6.1: no translation, the odd elements (e₁t³)^{±1} have t-exponent ±3, and
⟨e₁t³⟩ ≅ Z has infinite index. Corollary F does not cover it, since e₁ ∉ (I+ρ)Z² (1+0 ≢ 0 mod 3). Corollary H1 applies
with w = e₁. Explicitly, for a = e₁t³: η₀ = 1, η₁ = 2, W₁ = e₁, W₂ = e₁+ρ²e₁ = (1,1), A₀ = e₁ − ρe₁ = (0,−1),
A₁ = ρe₁ − W₂ = (0,0), Δ = (0,−1) = (I+ρ)A₀ − e₁ = (1,−1) − (1,0). □

**Corollary H4** [proved]. A finite symmetric generating set S of either group is covered by none of: the first two
conditions of the sheet's (5)(b) (Theorems B, B″), the sheet's (5)(c) (Corollary C′), and Corollary H2, if and only if
S contains no translation, no element of t-exponent ±1 or ±2, and ⟨S_odd⟩ has infinite index. Then S contains an even
element, and every even element of S other than 1 has t-exponent of absolute value ≥ 4.

*Proof.* Lemma 6.1 characterises the sets not covered by B, B″, C′; Corollary H2 removes exactly those with an element of
t-exponent ±2. The last sentence: Lemma 6.1 gives an element of non-zero even t-exponent; an even element g ≠ 1 has
h(g) ≠ 0 (no translation) and h(g) ≠ ±2. □

So the part of (5)(d) that remains after (a) is exactly the class of target (b).

## §5 Numerical checks for (a) (`code_A/`, evidence only)

All scripts use exact integer arithmetic in Γ (or in a finite quotient of Γ), were run with `nice -n 10` on one core,
and write only to standard output (logs copied to /tmp). Each has a negative control that must fail.

1. `python3 helical_algebra.py` (1.3 s). On boxes of parameters, both groups: (H0) I+ρ²+ρ⁴ = 0 and c³ = t⁶ for every
   c = (w,2), t⁶ central; (H1) the column decomposition of Lemma 2.1(ii) (5,586 points per group, by the formula and by
   group multiplication); (H2) the conjugation formula of Lemma 2.1(iii) and its 3-periodicity; (H3) the edge rules
   (E), (O) of Lemma 2.3 at j ∈ 3Z (150,000 instances per group); (H4) Δ = (I+ρ)A₀ − w, (Δ,0) = ac^{−η₀}ac^{−η₁}, and
   Δ = 0 iff (ac^{−η₀})² = c; (H5) hexacosm: (I+ρ)Z² = {x+y ≡ 0 mod 3} and Δ ∉ (I+ρ)Z² whenever w ∉ (I+ρ)Z²; (H6) the
   pair and bridge offsets y(j)⁻¹y′(j) are 3-periodic; (H7) generation of the hexacosm example
   ({(e₁t³)^{±1}, (e₁t²)^{±1}}: a(ca⁻¹)³ = −e₁, a conjugate gives −e₂, and (ca⁻¹)⁻¹ = ((0,−1),1) gives t) and its data
   η₀ = 1, A₀ = (0,−1), A₁ = (0,0), Δ = (0,−1) ∉ (I+ρ)Z²; (H8) the parities π_ε(r) of Lemma 2.2(iii), by evaluating the
   definition of R^{(r)} on points. Result: `TOTAL bad = 0`.
2. `python3 helical_gadgets.py` (5.5 s). For 17 pairs (c,a): 9 hexacosm pairs with w ∉ (I+ρ)Z² (the new case; a ranges
   over e₁t³, t³, t^{−1}, t, (2,−1)t^{−5}, (1,1)t³, t⁵, e₁t^{−3}, (3,1)t⁷), 4 hexacosm pairs with w ∈ (I+ρ)Z² and Δ ≠ 0,
   and 4 tricosm pairs with Δ ≠ 0 (a fifth tricosm pair, c = (e₂,2), a = t³, has Δ = 0 and is reported and skipped). For
   each, all 12 ordered transitions (r_lo, r_hi) at 5 base columns and 3 starting offsets: it builds the gadget of
   cases 1–4 of the proof of Theorem H, the phase r_lo below and r_hi above the holes on the active columns, the defect on
   the bridge, and checks by group multiplication that this is a perfect matching (on positions −40..40, away from the
   ends) using only edges of {a^{±1}, c^{±1}}. It checks by evaluating R^{(r)} on points that the paired columns are
   active and the bridge passive, that Z² = V₀ ⊔ (V₀+Δ) on a box, and computes D (BFS word length, 3 ≤ D ≤ 7) and ℓ
   (9 ≤ ℓ ≤ 18). Result: 3,060 gadget instances, by case {1: 510, 2: 510, 3: 1020, 4: 1020}, `TOTAL bad = 0`.
   Negative control `python3 helical_gadgets.py break` (holes at the wrong parity): `TOTAL bad = 12240`.
3. `python3 helical_torus.py 3 random` (7.6 s) and `python3 helical_torus.py 2 structured`. The whole construction of
   Lemma T* (rules (A), (Bfar), (Buf), labels N/F/M, least gadget in [α+1, α+ℓ], defects on bridges, passive columns),
   with the helical transition systems of Theorem H, on the finite quotient (Z/12)² ⋊ Z/H of Γ by the normal subgroup
   12Z² × ⟨t^H⟩ (12 divides H; columns are cycles of length H/2). A is a union of random balls (and, in `random` mode,
   0–2 slabs), phases are random per component, D, ℓ, c = D and R = 4D+ℓ+2 are computed on the quotient. Pairs (c,a):
   hexacosm (e₁t², e₁t³) (the example), (e₁t², t³), (e₂t², (1,1)t^{−3}), ((2,0)t², t^{−1}); tricosm (e₁t², e₁t³).
   Results: `random`, H = 432, 15 instances: `TOTAL bad = 0`, switches by case {1: 612, 2: 268, 3: 422, 4: 270};
   `structured`, H = 1440, 10 instances: `TOTAL bad = 0`, switches by case {1: 872, 2: 252, 3: 574, 4: 1156}. Negative
   control `python3 helical_torus.py 1 structured break`: `TOTAL bad = 4456`. Caveats: in `random` mode several
   instances have a single A-component and few or no switches; for the hexacosm example itself the torus runs exercise
   cases 3 and 4 only (its cases 1 and 2 are covered by item 2). The torus has cyclic columns, unlike Γ; this is a check
   of the bookkeeping, not of the infinite construction.

## §6 Part (b): switching through adjacent phases

For an even c with abs(h(c)) ≥ 4 the c-rung family has 2·abs(h(c)) phases, and two phases at distance abs(h(c)) differ on
every column. For S = {a^{±1}, c^{±1}} such a pair has no transition system at all (Proposition 7.3 below). So the
switch from one phase to another is split into steps between adjacent phases, as suggested in constructor_D §6.5 ("a
possible route for (i)"). Instead of thresholds inside Lemma T*, the steps are glued with Lemma G of
blind_reconstruction_D §2 and its splicing remark. That lemma was accepted with blind reconstruction D but not
separately audited, so its proof is reproduced here in full, for Γ itself.

Notation. d is the graph metric of Cay(Γ,S), B(F,r) := {g : d(g,F) ≤ r}. For a perfect matching M and a vertex z, M(z)
is the partner of z; M *agrees with* M′ at z if M(z) = M′(z). kM := {{kg, kg′} : {g,g′} ∈ M} = L_kM. For an action,
φ_x(g) := g⁻¹·x (constructor_D §3.2); φ_x is a graph isomorphism from Cay(Γ,S) onto the orbit of x in 𝒢 = 𝒢_S(X), and
φ_{kx} = φ_x ∘ L_{k⁻¹}.

**Lemma G (gluing)** [proved; blind_reconstruction_D §2, proof reproduced and checked]. Let S be a finite symmetric
generating set of Γ and Π₀ a perfect matching of Cay(Γ,S). Assume
 (TL) there is an integer R ≥ 3 such that for every k ∈ Γ and every finite F ⊆ Γ there is a perfect matching M of
 Cay(Γ,S) that agrees with Π₀ at every vertex of B(F,1) and with kΠ₀ at every vertex outside B(F,R−1).
Then S is Borel-matchable.

*Proof.* Let Γ ↷ X be a free Borel action; distances and balls below are in 𝒢. For x ∈ X put Π_x := φ_x(Π₀), a perfect
matching of the orbit of x; if y = kx then Π_y = φ_x(k⁻¹Π₀). The relation "z, z′ are Π_x-partners" is Borel in
(x,z,z′). By I1 with N := 2R+2 there is a Borel partition X = U ⊔ V such that all components of 𝒢^{≤N}[U] and
𝒢^{≤N}[V] are finite. Put V₁ := X ∖ B(U,R).
1. *Finite pieces.* A connected set Y ⊆ B(U,R) (connected in 𝒢) is finite: for adjacent z, z′ ∈ Y and u, u′ ∈ U with
   d(z,u), d(z′,u′) ≤ R we get d(u,u′) ≤ 2R+1 ≤ N, so all these u lie in one finite component of 𝒢^{≤N}[U], and Y lies in
   the R-ball around it. A connected set Y ⊆ V lies in one component of 𝒢^{≤N}[V], so it is finite. V₁ ⊆ V.
2. *Rules (a), (b).* Let K range over the components of 𝒢[B(U,R)] and L over the components of 𝒢[V] (finite, by 1).
   Choose Borel base points x_K ∈ K and y_L ∈ L (finite classes of a Borel equivalence relation have a Borel
   transversal). Rule (a): each z ∈ U ∩ K is matched to Π_{x_K}(z). Rule (b): each z ∈ V₁ ∩ L is matched to Π_{y_L}(z).
   An (a)-partner z′ = Π_{x_K}(z) is adjacent to z ∈ U, so z′ ∈ B(U,1) ⊆ B(U,R), hence z′ ∈ K; if z′ ∈ U it is matched
   back to z by rule (a) with the same x_K. A (b)-partner z″ = Π_{y_L}(z) satisfies d(z″,U) ≥ d(z,U) − 1 ≥ R ≥ 3, so
   z″ ∈ V and z″ ∈ L; if z″ ∈ V₁ it is matched back by rule (b) with the same y_L. Points matched by (a) are at
   distance ≤ 1 from U and points matched by (b) at distance ≥ R from U, and Π_{x_K}, Π_{y_L} are matchings, so rules
   (a) and (b) together form a matching of 𝒢.
3. *The rest.* A point not covered by (a) or (b) ("free") is not in U and not in V₁, so it lies in V ∖ V₁. Let C be a
   component of 𝒢[V ∖ V₁]. Then C lies in one K (C ⊆ B(U,R)) and in one L (C ⊆ V), so y_L = k·x_K for a unique k ∈ Γ.
   Apply (TL) to k⁻¹ and F := φ_{x_K}⁻¹(U ∩ K) (finite), and transport by φ_{x_K}: M := φ_{x_K}(M₀) is a perfect matching
   of the orbit that agrees with Π_{x_K} on B(U ∩ K, 1) and with φ_{x_K}(k⁻¹Π₀) = Π_{y_L} outside B(U ∩ K, R−1). Let z ∈ C
   be free and z″ := M(z), adjacent to z. Suppose z″ is matched by (a). Then z″ ∈ U, or z″ = Π_{x_{K′}}(u) with
   u ∈ U ∩ K′; in both cases z″ ∈ B(U,1) and z″ is adjacent to z ∈ K, so K′ = K and z″ ∈ B(U ∩ K, 1). Hence
   M(z″) = Π_{x_K}(z″), which is the (a)-partner of z″, not the free point z; this contradicts M(z″) = z. Suppose z″ is
   matched by (b). Then z″ ∈ V₁ ∩ L′ or z″ = Π_{y_{L′}}(p) with p ∈ V₁ ∩ L′; in both cases z″ ∈ V is adjacent to z ∈ L,
   so L′ = L, and d(z″,U) ≥ R, so z″ ∉ B(U ∩ K, R−1). Hence M(z″) = Π_{y_L}(z″), the (b)-partner of z″, again not z.
   So z″ is free; it lies in V ∖ V₁ and is adjacent to z, so z″ ∈ C. Thus M restricts to a perfect matching of the free
   points of C by edges inside C. Among the finitely many such matchings choose the least one for a fixed Borel linear
   order of X (lexicographically).
The union of rules (a), (b) and the matchings of step 3 is a perfect matching of 𝒢. It is Borel, because each rule is
decided by finite configurations (the components, their base points, and Π on them) that depend on z in a Borel way. □

**Lemma S (one-step switch)** [proved]. Let c ∈ S have infinite order, and let P ≠ Q be perfect matchings of Cay(Γ,S)
made of c-edges. Assume that the ordered pair (P,Q) has a transition system in the sense of (H2\*) (§3.1), with constants
D, ℓ, k₀: a perfect matching 𝒫 of Act(P,Q), base points and bridges, (H2\*a), and (H2\*b) for both orientations.
Put r₁ := D + ℓ + 4. Then for every finite F ⊆ Γ there is a perfect matching M of Cay(Γ,S) that agrees with P at every
vertex of B(F,1) and with Q at every vertex outside B(F,r₁).

*Proof.* For a pair π = {κ,κ′} ∈ 𝒫 with positions y(j), y′(j) and bridges β¹,…,β^k (positions z^i(j)), let G_π be the set
of its k+2 columns. Each column lies in G_π for at most one π (active columns lie in exactly one pair, passive columns
are bridges of at most one pair). Let H_π be the set of j ∈ Z such that one of y(j), y′(j), z^i(j) lies in B(F,1); it is
finite, and non-empty for finitely many π. Put D₁ := ℓ+3. For π with H_π ≠ ∅, split ⋃_{n ∈ H_π} [n−D₁, n+D₁] into its
maximal integer intervals J = [α_J, β_J]; each has length ≥ 2D₁+1. In the window I⁻_J := [α_J, α_J+ℓ−1] choose a gadget
for (Q,P), and in I⁺_J := [β_J−ℓ+1, β_J] a gadget for (P,Q) ((H2\*b)). These windows are disjoint, for one J and for
different J. Define M:
* on κ (and likewise κ′): let s⁻_J ∈ I⁻_J and s⁺_J ∈ I⁺_J be the holes of the two gadgets on κ. The holes are matched by
  their gadget edges; positions in (s⁻_J, s⁺_J) by P; all other positions (below the first hole, between s⁺_J and the
  next s⁻_{J′}, above the last hole) by Q;
* on a bridge β^i: the two points of each defect are matched by their gadget edges, the positions strictly inside a
  defect by the perfect matching of β^i other than P|β^i = Q|β^i, and all other positions by P|β^i;
* on every other column (including all columns of pairs with H_π = ∅): by Q.
*M is a perfect matching.* A hole s⁻ for (Q,P) satisfies s⁻ ≡ π_κ(Q), so Q contains {y(s⁻−2), y(s⁻−1)} and P contains
{y(s⁻+1), y(s⁻+2)}; a hole s⁺ for (P,Q) satisfies s⁺ ≡ π_κ(P). Since π_κ(P) ≠ π_κ(Q) on active columns, the P-rungs
{y(i), y(i+1)}, i ≡ π_κ(P), cover (s⁻, s⁺) exactly (from s⁻+1 to s⁺−1), and the Q-rungs cover each of the other open
intervals between consecutive holes exactly. On a bridge, a defect (t₁,t₂) for P has t₁ ≡ π, t₂ ≡ π+1 (π the parity of P
on β^i): the other matching covers (t₁,t₂) exactly, and between two consecutive defects (t₁,t₂) < (t₁′,t₂′) the
P-rungs cover (t₂, t₁′) exactly, since t₂+1 ≡ π and t₁′−1 ≡ π+1. Gadget edges of one gadget form a perfect matching of its
holes and defect points, and different gadgets use different points (disjoint windows or disjoint columns). All rungs
are c-edges and all gadget edges are edges of Cay(Γ,S).
*Agreement with P on B(F,1).* Let z ∈ B(F,1) lie on the column ζ. If ζ is in no G_π with H_π ≠ ∅, then ζ is passive (an
active column ζ lies in a pair π, and z ∈ B(F,1) puts its position into H_π), and M = Q = P on ζ. Otherwise z is at a
position n ∈ H_π of a column of G_π, and n ∈ J with [n−D₁, n+D₁] ⊆ J. All holes and defect points of J lie in
[α_J, α_J+ℓ−1] ∪ [β_J−ℓ+1, β_J], hence at distance ≥ D₁−ℓ+1 = 4 from n, and those of other intervals lie outside J. So on
an active column n−1, n, n+1 lie in (s⁻_J, s⁺_J), where M = P; on a bridge they lie outside all defects and holes, where
M = P.
*Agreement with Q far away.* M(z) ≠ Q(z) only for z on a column of some G_π (H_π ≠ ∅) at a position j in some J, hence
with abs(j−n) ≤ D₁ for some n ∈ H_π. Some column of G_π has its position-n point in B(F,1); its position-j point is within
D of z by (H2\*a), and within D₁ of its position-n point along the column. So d(z,F) ≤ D + D₁ + 1 = r₁. □

**Lemma Sp (splicing)** [proved; the splicing remark of blind_reconstruction_D §2, proof checked]. Let Q₀, …, Q_d be perfect
matchings of Cay(Γ,S), and r₁ ≥ 1, such that for each i < d and every finite F′ there is a perfect matching that agrees
with Q_i on B(F′,1) and with Q_{i+1} outside B(F′,r₁). Then for every finite F there is a perfect matching that agrees with
Q₀ on B(F,1) and with Q_d outside B(F, 1+d·r₁).

*Proof.* Induction: M₀ := Q₀, and M_i agrees with Q₀ on B(F,1) and with Q_i outside F_i := B(F, 1+i·r₁). Given M_i, take
M′ for (Q_i, Q_{i+1}) and F′ := F_i, and put M_{i+1}(z) := M_i(z) for z ∈ F_i and M′(z) otherwise. If z ∈ F_i and
z′ := M_i(z) ∉ F_i, then z′ ∈ B(F_i,1) ∖ F_i, so M_i(z′) = Q_i(z′) = z and M′(z′) = Q_i(z′) = z: M_{i+1}(z′) = z. If
z ∉ F_i and z′ := M′(z) ∈ F_i, then z ∈ B(F_i,1), so Q_i(z) = M′(z) = z′ and M_i(z) = Q_i(z) = z′: M_{i+1}(z′) = M_i(z′) = z.
The other cases are immediate, so M_{i+1} is a perfect matching. It equals M_i = Q₀ on B(F,1) ⊆ F_i, and M′ = Q_{i+1}
outside B(F_i, r₁) = F_{i+1}. □

**Proposition C (adjacent transition systems suffice)** [proved]. Let c ∈ S have infinite order, q ≥ 2, and
Φ = {P_r : r ∈ Z/q} a family of perfect matchings of Cay(Γ,S) made of c-edges with L_kP_r = P_{r+h(k)} for all k ∈ Γ.
Suppose every pair (P_r, P_{r+1}), r ∈ Z/q, has a transition system in the sense of (H2\*). Then S is Borel-matchable,
and Cay(Γ,S) has an FIID perfect matching.

*Proof.* There are finitely many pairs, so the constants D, ℓ, k₀ can be taken uniform; let r₁ be as in Lemma S. A
transition system for (P_r, P_{r+1}) is also one for (P_{r+1}, P_r) ((H2\*) is symmetric in the two orientations), so Lemma
S gives one-step switches from P_r to P_{r±1}. Put Π₀ := P₀. For k ∈ Γ, kΠ₀ = P_x with x = h(k) mod q, and P₀, P_{±1}, …,
P_x is a chain of at most ⌊q/2⌋ adjacent steps. Lemma Sp gives (TL) with R := 2 + ⌊q/2⌋r₁ ≥ 3. Lemma G concludes, and
§3.2 gives the FIID statement. □

## §7 Columns for c with h(c) = 2m, 3 ∤ m

**Lemma 7.1** [proved]. Let c = (w, 2m) with m ≥ 1 and 3 ∤ m, and define W_j by c^j = (W_j, 2mj).
(i) ρ^{2m} has order 3 in both groups; W_{p+q} = W_p + ρ^{2mp}W_q; W₃ = 0 and W is 3-periodic; c³ = t^{6m} is central.
(ii) For v ∈ Z² and ε ∈ {0, …, 2m−1} put κ(v,ε) := (v,ε)⟨c⟩ and y_{v,ε}(j) := (v,ε)c^j = (v + ρ^εW_j, ε + 2mj). Every
(u,n) ∈ Γ is y_{v,ε}(j) for exactly one (v,ε,j): ε = n mod 2m, j = (n−ε)/2m, v = u − ρ^εW_j. (ε is the *type*.)
(iii) For s = (v_s, h_s) and j ∈ Z, c^j s c^{−j} = ((I−ρ^{h_s})W_j + ρ^{2mj}v_s, h_s); it depends only on j mod 3 and equals s
for j ∈ 3Z.
(iv) For r ∈ Z/4m let P_r := {{g, gc} : (h(g) − r) mod 4m ∈ {0, …, 2m−1}}. Each P_r is a perfect matching made of c-edges,
and L_kP_r = P_{r+h(k)}. On κ(v,ε), the parity of P_r is π_ε(r) = 0 if (ε−r) mod 4m ∈ {0, …, 2m−1} and 1 otherwise.
P_r and P_{r+1} differ exactly on the columns of type ε ≡ r (mod 2m), and agree in parity on all other columns. P_r and
P_{r+2m} differ on every column.

*Proof.* (i) Tricosm: ρ has order 3 and 3 ∤ 2m. Hexacosm: ρ has order 6 and gcd(6,2m) = 2. So ρ^{2m} has order 3, has no
eigenvalue 1, and I + ρ^{2m} + ρ^{4m} = 0 (F2); the rest is as in Lemma 2.1, with ρ^{6m} = I. (ii), (iii): as in
Lemma 2.1. (iv) Exactly one of (h(g)−r) mod 4m and (h(g)−2m−r) mod 4m lies in {0, …, 2m−1}; in the first case g lies in
the rung {g, gc}, in the second in {gc⁻¹, g}. h(kg) = h(k) + h(g) gives L_kP_r = P_{r+h(k)}. On κ(v,ε), h(y(j)) = ε+2mj,
and 2mj ≡ 0 or 2m (mod 4m) as j is even or odd; so {y(j), y(j+1)} ∈ P_r for even j iff x := (ε−r) mod 4m < 2m. Replacing r
by r+1 replaces x by x−1 (mod 4m), which changes [x < 2m] iff x ∈ {0, 2m}, i.e. iff ε ≡ r (mod 2m). Replacing r by r+2m
replaces x by x−2m, which always changes [x < 2m]. □

**Lemma 7.2 (odd edges and cycle displacement)** [proved]. Let c be as in Lemma 7.1 and a = (w_a, h_a) odd. For
ε ∈ {0, …, 2m−1} write ε + h_a = ε⁺ + 2m·k(ε) with ε⁺ ∈ {0, …, 2m−1}. Let a_j := c^j a c^{−j} = (x_j, h_a) and
A_ε(j) := ρ^ε x_j − ρ^{ε⁺}W_{k(ε)}.
(i) y_{v,ε}(j)·a = y_{v+A_ε(j), ε⁺}(j + k(ε)) for all v, ε, j, and A_ε(j) depends only on j mod 3.
(ii) Let L be the order of h_a in Z/2m and ε_i := (ε₀ + i·h_a) mod 2m. Then L = 2m/gcd(2m,h_a) is even, ε₁, …, ε_{L−1} are
distinct and ≠ ε₀, ε_L = ε₀, and Σ_{i=0}^{L−1} k(ε_i) = L·h_a/2m = h_a/gcd(2m,h_a) is odd.
(iii) For σ = (σ₀, …, σ_{L−1}) ∈ (Z/3)^L put Δ_{ε₀}(σ) := Σ_{i<L} A_{ε_i}(σ_i). Then
(v,ε₀)·∏_{i=0}^{L−1}(a_{σ_i}c^{−k(ε_i)}) = (v + Δ_{ε₀}(σ), ε₀).
(iv) If ac ≠ ca, then for every ε₀ there is σ with Δ_{ε₀}(σ) ≠ 0. If ac = ca, then Δ_{ε₀}(σ) = 0 for all ε₀, σ.

*Proof.* (i) y_{v,ε}(j)a = (v,ε)c^ja = (v,ε)a_jc^j, and (v,ε)a_j = (v + ρ^εx_j, ε⁺ + 2mk(ε)) = (v + A_ε(j), ε⁺)c^{k(ε)},
because (u,ε⁺)c^k = (u + ρ^{ε⁺}W_k, ε⁺ + 2mk). Periodicity: Lemma 7.1(iii). (ii) g := gcd(2m,h_a) is odd, so L = 2m/g is
even. Summing ε_i + h_a = ε_{i+1} + 2mk(ε_i) over i < L gives Lh_a = 2mΣk(ε_i), and Lh_a/2m = h_a/g is odd. (iii) As in
(i), (u,ε_i)a_{σ_i}c^{−k(ε_i)} = (u + A_{ε_i}(σ_i), ε_{i+1}); induct on i. (iv) A_ε(j) − A_ε(j′) = ρ^ε(x_j − x_{j′}). If
ac ≠ ca, then a₁ = cac⁻¹ ≠ a₀ = a; both have t-exponent h_a, so x₁ ≠ x₀, and changing σ₀ from 0 to 1 changes Δ_{ε₀}(σ) by
ρ^{ε₀}(x₁ − x₀) ≠ 0; so one of the two values is non-zero. If ac = ca, all a_j = a and the product in (iii) is
a^Lc^{−Lh_a/2m}. The centraliser C(c) meets Z² trivially ((u,0) commutes with c iff (I−ρ^{2m})u = 0), so h is injective on
C(c); a^L and c^{Lh_a/2m} lie in C(c) and have the same t-exponent, so the product is 1 and Δ = 0. □

**Proposition 7.3 (no one-step system for opposite phases)** [proved]. Let m = 2, S = {a^{±1}, c^{±1}} with h(c) = 4
and h(a) ≡ ±3 (mod 8). For every r ∈ Z/8 the pair (P_r, P_{r+4}) has no transition system in the sense of (H2\*).

*Proof.* P_r and P_{r+4} differ on every column (Lemma 7.1(iv)), so bridges, which must be passive, do not exist, and a
gadget is a single edge y(s) ~ y′(s′) between holes on the two columns of a pair. These are different cosets of ⟨c⟩,
so the edge is an a-edge {g, ga}. For (M,M′) with M = P_{r_lo}, r_lo ∈ {r, r+4}, a point y(s) is a hole iff
s ≡ π_ε(r_lo), i.e. iff {y(s), y(s+1)} ∈ M, i.e. iff (h(y(s)) − r_lo) mod 8 ∈ {0,1,2,3}. So x := (h(g) − r_lo) mod 8 and
(x + h(a)) mod 8 both lie in {0,1,2,3}: for h(a) ≡ 3 this forces x = 0, for h(a) ≡ 5 it forces x = 3. In both cases the two
columns have types r_lo ≡ r and r+3 (mod 4). So a pair containing a column of type r+1 has no gadget at all. □

So for {(e₁t³)^{±1}, (t⁴)^{±1}} (h(a) = 3) the four-phase format of Lemma T* cannot be extended to the eight phases of
t⁴ by adding transition systems for opposite phases; this is why the switch is split into adjacent steps.

## §8 Theorem K and the tricosm example

**Theorem K** [proved]. Let Γ be the tricosm or the hexacosm group and S a finite symmetric generating set containing an
element c with h(c) = ±2m, where m ≥ 1 and 3 ∤ m, and an odd element a with ac ≠ ca. Then S is Borel-matchable, and
Cay(Γ,S) has an FIID perfect matching.

*Proof.* a commutes with c iff it commutes with c⁻¹, so we may assume c = (w, 2m). Apply Proposition C to Φ = {P_r :
r ∈ Z/4m} (Lemma 7.1(iv)), with q = 4m. Fix r ∈ Z/4m; we give a transition system for (P_r, P_{r+1}). Let
ε₀ := r mod 2m. By Lemma 7.1(iv), Act(P_r, P_{r+1}) is the set of columns of type ε₀, and on a column of any other type
ε both phases have the parity π_ε := π_ε(r) = π_ε(r+1). Let L and ε₁, …, ε_{L−1} be as in Lemma 7.2(ii), choose σ with
Δ := Δ_{ε₀}(σ) ≠ 0 (Lemma 7.2(iv)), and put U_i := Σ_{l<i} A_{ε_l}(σ_l) for 1 ≤ i ≤ L−1. Choose V₀ for Δ as in §3.2,
so Z² = V₀ ⊔ (V₀+Δ).
* Pairs {κ(v,ε₀), κ(v+Δ,ε₀)}, v ∈ V₀: a perfect matching of Act(P_r, P_{r+1}).
* Bridges β^i := κ(v+U_i, ε_i), 1 ≤ i ≤ L−1. They are passive (ε_i ≠ ε₀), pairwise distinct (distinct types), and a
  column of type ε_i can only be the i-th bridge of the pair with v = (its base point) − U_i; so no column is a bridge of
  two pairs.
* Positions y = y_{v,ε₀}, y′ = y_{v+Δ,ε₀}, z^i = y_{v+U_i,ε_i}.
Gadget for (M,M′) ∈ {(P_r,P_{r+1}), (P_{r+1},P_r)}, M = P_{r_lo}: put p := π_{ε₀}(r_lo). Choose s with s ≡ σ₀ (mod 3) and
s ≡ p (mod 2). Put t₀ := s and, for i = 1, …, L−1, x_i := t_{i−1} + k(ε_{i−1}), and let t_i be the least t > x_i with
t ≡ σ_i (mod 3) and t ≡ x_i+1 (mod 2) if x_i ≡ π_{ε_i}, and the largest such t < x_i otherwise. Finally
s′ := t_{L−1} + k(ε_{L−1}).
* Edges. By Lemma 7.2(i), y(s)·a = z¹(x₁), since s ≡ σ₀ and U₁ = A_{ε₀}(σ₀); z^i(t_i)·a = z^{i+1}(x_{i+1}) for
  1 ≤ i ≤ L−2, since t_i ≡ σ_i and U_i + A_{ε_i}(σ_i) = U_{i+1}; and z^{L−1}(t_{L−1})·a = y′(s′), since
  U_{L−1} + A_{ε_{L−1}}(σ_{L−1}) = Δ and ε_L = ε₀. These L edges are pairwise disjoint and match the 2L points y(s), y′(s′),
  z^i(x_i), z^i(t_i).
* Holes. s ≡ p, so y(s) is a hole for (M,M′). Further s′ − s = Σ_{i<L} k(ε_i) + Σ_{i=1}^{L−1}(t_i − x_i), the first sum is
  odd (Lemma 7.2(ii)), each t_i − x_i is odd, and L−1 is odd; so s′ ≡ s ≡ p, and y′(s′) is a hole (κ′ has type ε₀ too).
* Defects. On β^i, x_i and t_i have opposite parities and the smaller one is ≡ π_{ε_i}, so (min, max) is a defect for M,
  and M, M′ agree on β^i.
* (H2\*b). abs(t_i − x_i) ≤ 6 and abs(k(ε)) ≤ K := 1 + ⌈abs(h_a)/2m⌉, so the gadget lies in [s−e, s+e] with e := L(K+6),
  and s ranges over a residue class mod 6; ℓ := 2e+6 works for both orientations, as in §3.2.
* (H2\*a). Each column of the pair has a base point b′ with b⁻¹b′ = (ρ^{−ε₀}X, ε′−ε₀), b = (v,ε₀), X ∈ {Δ, U_i},
  independent of v; the elements c^{−j}(b⁻¹b′)c^j are 3-periodic in j (Lemma 7.1(iii)); so D exists as in §3.2.
Thus (P_r, P_{r+1}) has a transition system with k₀ = L−1, and Proposition C concludes. □

*Remark (m = 1).* For h(c) = 2 the hypotheses of Theorems H and K coincide: (ac^{−η₀})² ≠ c iff ac ≠ ca. Indeed, if
f := ac^{−η₀} satisfies f² = c, then f commutes with c and so does a = fc^{η₀}. Conversely, if ac = ca, then a and c lie
in C(c), which is infinite cyclic because h is injective on it (proof of Lemma 7.2(iv)); its generator g₀ has
t-exponent dividing 2 and h(a), hence ±1, so after replacing g₀ by g₀⁻¹ we get c = g₀², a = g₀^{h(a)} and
ac^{−η₀} = g₀. So for m = 1 Theorem K re-proves Theorem H by a different route (one bridge per adjacent step, no
opposite-phase case). Theorem H remains the primary result for (a), because its proof uses only the verified Lemma T\*.
In the hexacosm with w ∉ (I+ρ)Z², c is not the square of an element of t-exponent ±1, so C(c) has no odd element and
every odd a satisfies ac ≠ ca, as in Corollary H1.

**Corollary K1 (the tricosm example)** [proved]. In the tricosm group, S = {(e₁t³)^{±1}, (t⁴)^{±1}} is Borel-matchable,
and Cay(Γ,S) has an FIID perfect matching.

*Proof.* Generation: b := t⁴(e₁t³)⁻¹ = (0,4)(−e₁, −3) = (−ρe₁, 1), and b³ = (−(I+ρ+ρ²)ρe₁, 3) = t³ by (F2). So
t³ ∈ ⟨S⟩, e₁ = (e₁t³)t^{−3} ∈ ⟨S⟩, e₂ = ρe₁ = b e₁ b⁻¹ ∈ ⟨S⟩ by (F1), and t = e₂·b ∈ ⟨S⟩. S satisfies (ii)–(iv) of
Lemma 6.1 and has no element of t-exponent ±2, so none of the earlier results applies. Take c = t⁴ (m = 2) and
a = e₁t³: ca = (ρ⁴e₁, 7) = (ρe₁, 7) ≠ (e₁, 7) = ac. Theorem K applies. □

Explicit data (checked in `code_A/adjacent_gadgets.py`): W = 0, x_j = ρ^{4j}e₁ = ρ^je₁ = d_{j mod 3} with
(d₀,d₁,d₂) = (e₁, e₂, −e₁−e₂), k(ε) = ⌊(ε+3)/4⌋ = 0, 1, 1, 1 for ε = 0, 1, 2, 3, ε⁺ = ε+3 mod 4, so the cycle is
ε₀ → ε₀−1 → ε₀−2 → ε₀−3 → ε₀ (L = 4, three bridges), and A_ε(j) = d_{(ε+j) mod 3}. With σ = (0,0,0,0),
Δ = d₀+d₁+d₂+d₀ = e₁ ≠ 0 for every ε₀.

## §9 t-exponent ±4 in general

If every odd element of S commutes with c, Theorem K does not apply (Lemma 7.2(iv)). For h(c) = ±4 this case is reduced
to c = t⁴ and odd elements t^h, and then the displacement comes from an even element.

**Theorem K″** [proved]. Let Γ be either group and S a finite symmetric generating set containing t⁴, an odd power t^h
of t, and an element b = (w_b, h_b) with h_b even and w_b ≠ 0. Then S is Borel-matchable, and Cay(Γ,S) has an FIID
perfect matching.

*Proof.* Proposition C with c := t⁴ and Φ = {P_r : r ∈ Z/8} of Lemma 7.1(iv) (m = 2, w = 0): columns are the vertical
lines κ(v,ε) = {(v, ε+4j)}, ε ∈ {0,1,2,3}, with y_{v,ε}(j) = (v, ε+4j). For an element g with h(g) = h_g and a type ε
write ε + h_g = ε^g + 4k_g(ε) with ε^g ∈ {0,1,2,3}. Then:
 (T) for g ∈ {t^h, t^{−h}} and all v, ε, j: y_{v,ε}(j)·g = y_{v,ε^g}(j + k_g(ε));
 (B) for j ∈ 3Z: y_{v,ε}(j)·b = y_{v+δ_ε, ε^b}(j + k_b(ε)), where δ_ε := ρ^εw_b ≠ 0,
because (v, ε+4j)(w_b, h_b) = (v + ρ^{ε+4j}w_b, ε+4j+h_b) and ρ^{4j} = I for j ∈ 3Z (ρ^{12} = I in both groups).
Along any route of edges from a type-ε₀ column through columns of types ε₁, ε₂, … back to type ε₀, the position shifts
add up to Σk = (Σ of the t-exponents of the edges)/4.

Fix r ∈ Z/8 and put ε₀ := r mod 4. Active columns: type ε₀; on a column of type ε ≠ ε₀ both phases have parity
π_ε := π_ε(r). For (M,M′) ∈ {(P_r,P_{r+1}), (P_{r+1},P_r)} with M = P_{r_lo} put p := π_{ε₀}(r_lo). A bridge entered at
position x is left at t := x+1 if x ≡ π_ε and at t := x−1 otherwise, unless stated differently; in both cases
(min(x,t), max(x,t)) is a defect for M and t − x is odd. Three routes, according to h_b mod 8:
* *Case A, h_b ≡ 0 (mod 8).* Δ := δ_{ε₀}; pairs {κ(v,ε₀), κ(v+Δ,ε₀)}, v ∈ V₀(Δ); no bridge. Take s ∈ 3Z with s ≡ p
  (mod 2) and s′ := s + h_b/4. By (B), y(s)·b = y′(s′), and s′ ≡ s because h_b/4 is even. Two holes.
* *Case C, h_b ≡ 2 (mod 4).* Since 2h ≡ 2 or 6 (mod 8), there is σ ∈ {1,−1} with h_b + 2σh ≡ 0 (mod 8); put g := t^{σh}.
  Δ := δ_{ε₀}, ε₁ := ε₀^b = ε₀+2 (mod 4), ε₂ := ε₁^g, and ε₂^g = ε₀ + 2 + 2σh ≡ ε₀ (mod 4). Pairs {κ(v,ε₀), κ(v+Δ,ε₀)},
  v ∈ V₀(Δ); bridges β¹ := κ(v+Δ, ε₁), β² := κ(v+Δ, ε₂). Since ε₁ − ε₀ ≡ 2 and ε₂ − ε₀ ≡ 2 + σh is odd, the types
  ε₀, ε₁, ε₂ are distinct, and both bridges are injective in v. Gadget: s ∈ 3Z with
  s ≡ p; y(s)·b = β¹(x₁), x₁ := s + k_b(ε₀) by (B); β¹(t₁)·g = β²(x₂), x₂ := t₁ + k_g(ε₁); β²(t₂)·g = y′(s′),
  s′ := t₂ + k_g(ε₂) by (T). Then s′ − s = (h_b + 2σh)/4 + (t₁−x₁) + (t₂−x₂) ≡ 0 + 1 + 1 ≡ 0 (mod 2).
* *Case B, h_b ≡ 4 (mod 8).* g := t^h, ε_i := ε₀ + ih (mod 4) for i = 1, 2, 3 (the three passive types), ε₂^b = ε₂, and
  Δ := δ_{ε₂}. Pairs {κ(v,ε₀), κ(v+Δ,ε₀)}, v ∈ V₀(Δ); bridges β¹ := κ(v,ε₁), β² := κ(v,ε₂), β³ := κ(v+Δ,ε₂),
  β⁴ := κ(v+Δ,ε₃). Route: y(s)·g = β¹(x₁); β¹(t₁)·g = β²(x₂); β²(t₂)·b = β³(x₃); β³(t₃)·g = β⁴(x₄);
  β⁴(t₄)·g = y′(s′), with x₁ = s + k_g(ε₀), x₂ = t₁ + k_g(ε₁), x₃ = t₂ + h_b/4, x₄ = t₃ + k_g(ε₂), s′ = t₄ + k_g(ε₃), where s
  is any integer ≡ p (mod 2) and t₂ is chosen in 3Z (so that (B) applies): the least t > x₂ with t ∈ 3Z and t ≡ x₂+1
  (mod 2) if x₂ ≡ π_{ε₂}, the largest such t < x₂ otherwise. Then s′ − s = (4h + h_b)/4 + Σ_{i≤4}(t_i − x_i)
  ≡ h + h_b/4 + 4 ≡ 1 + 1 ≡ 0 (mod 2).
  No column is a bridge of two pairs: types ε₁ and ε₃ occur once per route, with offsets 0 and Δ (injective in v); a
  type-ε₂ column κ(u,ε₂) is β² of the pair v = u and β³ of the pair v = u−Δ, and u, u−Δ are not both in V₀ since
  Z² = V₀ ⊔ (V₀+Δ). β² ≠ β³ because Δ ≠ 0.
In each case all bridges are passive, the gadget edges are disjoint edges of Cay(Γ,S) matching the two holes and the
defect points, and s′ ≡ s ≡ p makes y′(s′) a hole. (H2\*b): every t_i − x_i has absolute value ≤ 6 and every
abs(k) ≤ 2 + max(abs(h), abs(h_b))/4, so the gadget lies in a window [s−e, s+e] with e independent of the pair, and s
ranges over a residue class mod 6 (or mod 2); ℓ := 2e+6. (H2\*a): all columns involved are κ(v+X, ε) with
X ∈ {0, Δ} and ε fixed by the case, so b⁻¹b′ is independent of v and t^{−4j}(b⁻¹b′)t^{4j} depends only on j mod 3. So
every adjacent pair has a transition system (k₀ = 4), and Proposition C concludes. □

**Corollary K4** [proved]. In either group, every finite symmetric generating set S that contains an element of
t-exponent ±4 is Borel-matchable, and Cay(Γ,S) has an FIID perfect matching.

*Proof.* Let c ∈ S with h(c) = ±4; replacing c by c⁻¹, h(c) = 4. If some odd a ∈ S satisfies ac ≠ ca, Theorem K (m = 2)
applies. Otherwise all odd elements of S lie in C(c), which is infinite cyclic (proof of Lemma 7.2(iv); ρ⁴ has order 3
in both groups), C(c) = ⟨g₀⟩. S has an odd element (h(S) generates Z), so h(g₀) is odd and divides h(c) = 4; replacing
g₀ by g₀⁻¹, h(g₀) = 1, g₀ = (u₀,1) and c = g₀⁴. Let ψ := ψ_{u₀} be the automorphism of constructor_D §6.5 (identity on
Z², t ↦ (u₀,1)), and S′ := ψ⁻¹(S). Then t⁴ = ψ⁻¹(c) ∈ S′, the odd elements of S′ lie in ψ⁻¹(C(c)) = ⟨t⟩, and S′ has at
least one, t^h with h odd. S′ generates Γ ≠ ⟨t⟩, so it has an element b ∉ ⟨t⟩; b is even, and b = (w_b, h_b) with
w_b ≠ 0. Theorem K″ applies to S′, and Lemma F0 (with φ = ψ, S₀ = S′) transfers the conclusion to S = ψ(S′). □

*The O2 examples.* The two examples of (5)(d) are settled here and by nothing earlier (their proper symmetric subsets
generate cyclic groups): tricosm {(e₁t³)^{±1}, (t⁴)^{±1}} (Corollary K1) and hexacosm {(e₁t³)^{±1}, (e₁t²)^{±1}}
(Corollary H3). The two three-element sets named in O2 were already covered through subsets by sheet items:

- tricosm {(t³)^{±1}, (t⁴)^{±1}, (e₁t⁴)^{±1}} has an FIID perfect matching by (4)(b) with T = {(t⁴)^{±1}, (e₁t⁴)^{±1}}
  and f = (h/4) mod 2; Corollary K4 adds that it is Borel-matchable (t³ is central, so this goes through Theorem K″,
  Case B, with h = 3 and b = e₁t⁴);
- hexacosm {(t³)^{±1}, (t⁴)^{±1}, (e₁t²)^{±1}} is Borel-matchable by (5)(b) applied to the tricosm group generated by
  T = {(t⁴)^{±1}, (e₁t²)^{±1}} (σ = ρ²; e₁t² has relative t-exponent 1, t⁴ relative t-exponent 2 and t⁴ ∉ ⟨e₁t²⟩);
  Corollaries H1 (c = e₁t², e₁ ∉ (I+ρ)Z²) and K4 give second proofs.

**Theorem K⁺ (general routes)** [proved]. Let Γ be either group and S a finite symmetric generating set. Let c ∈ S
with h(c) = 2m > 0 and c³ central (that is, 3 ∤ m, or c = t^{2m} with 3 | m). Let g₁, …, g_n ∈ S (n ≥ 1) and
H_i := h(g₁) + ⋯ + h(g_i), and assume
 (R1) H_n ≡ 0 (mod 2m), and the residues H_i mod 2m, 0 < i < n, are non-zero and pairwise distinct;
 (R2) H_n/2m + n − 1 is even;
 (R3) some g_i does not commute with c, or c is central and the translation part of g₁g₂⋯g_n is non-zero.
Then S is Borel-matchable, and Cay(Γ,S) has an FIID perfect matching.

*Proof.* If c = t^{2m} is central, Lemma 7.1(ii)–(iv) hold with W_j = 0 and c^jsc^{−j} = s (period 1 instead of 3), by
the same proofs. Lemma 7.2(i) and (iii) hold for every g ∈ Γ in place of a, with the same proofs: with g_j := c^jgc^{−j} =
(x^g_j, h(g)), ε + h(g) = ε^g + 2mk_g(ε), ε^g ∈ {0, …, 2m−1}, and A^g_ε(j) := ρ^εx^g_j − ρ^{ε^g}W_{k_g(ε)}, one has
y_{v,ε}(j)·g = y_{v+A^g_ε(j), ε^g}(j + k_g(ε)). Fix r ∈ Z/4m, ε₀ := r mod 2m, ε_i := (ε₀ + H_i) mod 2m (so ε_n = ε₀, and
ε₁, …, ε_{n−1} are distinct and ≠ ε₀ by (R1)), k_i := k_{g_{i+1}}(ε_i) for i < n (so Σk_i = H_n/2m), and for
σ ∈ (Z/3)^n put Δ(σ) := Σ_{i<n} A^{g_{i+1}}_{ε_i}(σ_i), U_i := Σ_{l<i} A^{g_{l+1}}_{ε_l}(σ_l). Choose σ with Δ(σ) ≠ 0: if
g_{i₀} does not commute with c, then x^{g_{i₀}}_1 ≠ x^{g_{i₀}}_0 and changing σ_{i₀−1} from 0 to 1 changes Δ by
ρ^{ε_{i₀−1}}(x^{g_{i₀}}_1 − x^{g_{i₀}}_0) ≠ 0; if c is central, then (v,ε₀)·g₁⋯g_n = (v + ρ^{ε₀}D, ε₀)c^{H_n/2m} with
(D, H_n) := g₁⋯g_n, so Δ(σ) = ρ^{ε₀}D ≠ 0 for every σ. Now repeat the proof of Theorem K with L := n, the i-th edge of
the route labelled g_{i+1} instead of a, the bridges β^i := κ(v+U_i, ε_i), and the same choice of s, x_i, t_i, s′. The
edges are edges of Cay(Γ,S) by the generalised Lemma 7.2(i); the bridges are passive, distinct and injective in v by
(R1); and s′ − s = Σk_i + Σ_{i=1}^{n−1}(t_i − x_i) ≡ H_n/2m + (n−1) ≡ 0 (mod 2) by (R2), so y′(s′) is a hole. The bounds
for (H2\*a), (H2\*b) are as in Theorem K, with K := 1 + ⌈max_i abs(h(g_i))/2m⌉. Proposition C concludes. □

**Corollary K5 (one-element routes)** [proved]. Let Γ be either group and S a finite symmetric generating set. Write
ν₂ for the 2-adic valuation, with ν₂(0) := ∞. S is Borel-matchable, and Cay(Γ,S) has an FIID perfect matching, if
 (a) S contains c with h(c) = ±2m, 3 ∤ m, and some g ∈ S with gc ≠ cg and ν₂(h(g)) ≠ ν₂(2m); or
 (b) S contains t^{±2m} with 3 | m, and some g = (w, h_g) ∈ S with w ≠ 0, ρ^{h_g} = I and ν₂(h_g) ≠ ν₂(2m).
Theorem K is (a) with g odd.

*Proof.* Take c with h(c) = 2m > 0 and the route g, g, …, g of length n := L := 2m/d, d := gcd(2m, h_g). (R1): ih_g ≡ 0
(mod 2m) iff L | i. (R2): H_L/2m + L − 1 = h_g/d + 2m/d − 1, and since h_g/d and 2m/d are coprime, h_g/d + 2m/d is odd
iff they are not both odd, i.e. iff ν₂(h_g) ≠ ν₂(d) or ν₂(2m) ≠ ν₂(d), i.e. iff ν₂(h_g) ≠ ν₂(2m) (if h_g = 0 then
L = 1 and the sum is 0). (R3): in (a) gc ≠ cg; in (b) c is central and g^L = (Lw, Lh_g) has translation part Lw ≠ 0. □

Example. Hexacosm S = {g₀^{±3}, g₀^{±10}, (e₂t⁶)^{±1}} with g₀ := e₁t: it generates (⟨g₀³, g₀^{10}⟩ = ⟨g₀⟩, g₀⁶ = t⁶,
e₂ = (e₂t⁶)t^{−6}), satisfies (ii)–(iv) of Lemma 6.1, has no element of t-exponent ±2 or ±4, its only odd elements
g₀^{±3} commute with c := g₀^{10}, and ν₂(6) = ν₂(10); so neither Theorem K nor Corollary K5 applies. Theorem K⁺ applies
with c, a := g₀³, b := e₂t⁶ and the route a, a, a, b, a, a, a, b: H_i ≡ 3, 6, 9, 5, 8, 1, 4, 0 (mod 10), H₈/10 + 7 = 10,
and bc ≠ cb (ρ^{10} has no eigenvalue 1).

## §10 Tricosm: odd column generators (Theorem B‴)

Theorems K, K″ use even columns. In the tricosm an odd element a with 3 ∤ h(a) also has a central power, a³ = t^{3h(a)}
(F2), so its columns stay at bounded distance from each other, and the two-phase case of Lemma T\* applies with column
generator a and even switch elements. This is the mechanism of Theorem B″ (h(a) = ±1) for odd elements of any
t-exponent.

**Lemma 10.1 (two-phase systems from pairings)** [proved]. Let a ∈ S be odd with a³ central, P_π := {{g, ga} : χ(g) = π}
for π ∈ Z/2, and Φ := {P₀, P₁}. Let E ⊆ S be a finite set of even elements, and 𝒫 a perfect matching of the set of
a-columns g⟨a⟩ in which every pair can be written {κ, κ′} with a point x ∈ κ and an element b ∈ E such that xb ∈ κ′.
Then (H1\*) and (H2\*) hold with k₀ = 0, ℓ = 6 and D := max{|a^{−j}ba^j|_S : b ∈ E, j ∈ {0,1,2}}. Hence S is
Borel-matchable, and Cay(Γ,S) has an FIID perfect matching.

*Proof.* P_π is a perfect matching (exactly one of {g, ga}, {ga⁻¹, g} has its first point of χ-value π, as a is odd),
consists of a-edges, and L_kP_π = P_{π+χ(k)}. P₀ and P₁ differ on every column. For a column with positions y(j) = xa^j,
{y(s), y(s+1)} ∈ P_π iff χ(y(s)) = π, so s is a hole for (P_π, P_{1−π}) iff χ(y(s)) = π. For a pair as in the statement
put y(j) := xa^j and y′(j) := xba^j (positions on κ′). (a): y(j)⁻¹y′(j) = a^{−j}ba^j depends only on j mod 3, since a³
is central. (b): for j ∈ 3Z, y(j)·b = xa^jb = xba^j = y′(j), and χ(y(j)) = χ(x) + j = χ(y′(j)) because b is even. For
π ∈ Z/2 the j ∈ 3Z with χ(x) + j ≡ π form a residue class mod 6, so every 6 consecutive integers contain such a j, and
s = s′ = j is a gadget for (P_π, P_{1−π}) (two holes joined by a b-edge; no bridge). Lemma T\*, I1 and §3.2 conclude. □

**Theorem B‴ (tricosm)** [proved]. Let Γ be the tricosm group and S a finite symmetric generating set with an odd
element a. Each of the following implies that S is Borel-matchable and Cay(Γ,S) has an FIID perfect matching:
 (i) 3 ∤ h(a), and some even b ∈ S satisfies ab ≠ ba;
 (ii) a is central (a = t^{h(a)}, 3 | h(a)), and some even b = (w_b, h_b) ∈ S has w_b ≠ 0 and 3 | h_b;
 (iii) a is central, and there are even b₁, b₂ ∈ S with gcd(h(b₁), h(a)) = 1 and b₂ ∉ ⟨a, b₁⟩;
 (iv) a is central, and a together with the even elements of S generates a subgroup of finite index in Γ.
(iv) contains (iii); (ii) and (iii) have explicit matchings, (iv) uses Gallai's lemma (stated in the proof).

*Proof.* In each case we construct 𝒫 as in Lemma 10.1. Replacing a by a⁻¹ we may assume m := h(a) > 0; this does not
affect the hypotheses. If a is central, or if 3 ∤ m, then a³ is central (F2).

(i) For v ∈ Z² and n ∈ {0, …, m−1} put κ(v,n) := (v,n)⟨a⟩; every column is exactly one κ(v,n), because
h(ga^i) = h(g) + im. Write a^k = (A_k, km) and b_σ := a^σba^{−σ} = (u_σ, h_b) for σ ∈ {0,1,2}; u₁ ≠ u₀ because
aba⁻¹ ≠ b. For n ∈ {0, …, m−1} write n + h_b = n′ + mk_n with n′ ∈ {0, …, m−1}. Given σ : {0, …, m−1} → {0,1,2},
put x(v,n) := (v,n)a^{σ(n)} ∈ κ(v,n) and T(κ(v,n)) := x(v,n)b⟨a⟩. Since x(v,n)b = (v,n)b_{σ(n)}a^{σ(n)} and
(v,n)b_{σ(n)} = (v + ρⁿu_{σ(n)}, n′ + mk_n) = (v + τ_n, n′)a^{k_n} with τ_n := ρⁿu_{σ(n)} − ρ^{n′}A_{k_n},
  T(κ(v,n)) = κ(v + τ_n, n′),
so T is a bijection of the set of columns (n ↦ n′ permutes {0, …, m−1}). Let C = (n₀, n₁, …, n_{L−1}) be a cycle of
n ↦ n′; its length L divides m, so L is odd. Then T^L(κ(v,n₀)) = κ(v + τ*_C, n₀) with τ*_C := Σ_{i<L} τ_{n_i}. Changing
σ(n₀) from 0 to 1 changes τ_{n₀} by ρ^{n₀}(u₁ − u₀) ≠ 0 and no other term, so σ can be chosen on each cycle with
τ*_C ≠ 0. Fix such σ, and for each cycle choose V_C ⊆ Z² with Z² = V_C ⊔ (V_C + τ*_C) (§3.2). Each column of the sheets
of C is T^i(κ(v,n₀)) = κ(v + Σ_{l<i}τ_{n_l}, n_i) for exactly one i ∈ {0, …, L−1} and v ∈ Z²; give it the label
i + [v ∉ V_C] mod 2. Then T raises the label by 1: for i < L−1 this is clear, and T(T^{L−1}(κ(v,n₀))) = κ(v + τ*_C, n₀)
has label [v + τ*_C ∉ V_C] = 1 + [v ∉ V_C] ≡ (L−1) + [v ∉ V_C] + 1, as L−1 is even. So the pairs {κ, T(κ)}, κ of label 0,
form a perfect matching of all columns, and x := x(κ) satisfies xb ∈ T(κ). Lemma 10.1 with E = {b} applies.

(ii), (iii): a is central, so the columns are the cosets of the normal subgroup ⟨a⟩, i.e. the elements of
Q := Γ/⟨a⟩ = Z² ⋊_ρ Z/m (ρ^m = I since 3 | m), and κ·b is the column of q·b̄ when κ is the column of q. A perfect
matching of Q by pairs {q, q b̄}, b ∈ E, gives 𝒫 as in Lemma 10.1 (x any point of the column of q).
(ii) b^p = (pw_b, ph_b) ∉ ⟨a⟩ for p ≠ 0, so b̄ has infinite order in Q. Each coset q⟨b̄⟩ is a bi-infinite sequence
q b̄^i; choosing one q in each coset, the pairs {q b̄^{2i}, q b̄^{2i+1}} form the required matching, with E = {b}.
(iii) Let b₁ = (w₁, h₁), b₂ = (w₂, h₂). Since gcd(h₁, m) = 1 and 3 | m, 3 ∤ h₁, and b₁^m = ((m/3)(I+ρ^{h₁}+ρ^{2h₁})w₁, mh₁)
= a^{h₁}; the t-exponent of b̄₁^p is ph₁ mod m, non-zero for 0 < p < m, so b̄₁ has order m, and every element of Q is
(ℓ,0)·b̄₁^p for exactly one ℓ ∈ Z² and p ∈ Z/m. Write b̄₂ = (μ,0)·b̄₁^{p₀}; then μ ≠ 0, because b̄₂ ∉ ⟨b̄₁⟩ (b₂ ∉ ⟨a, b₁⟩).
Choose V ⊆ Z² with Z² = V ⊔ (V+μ). For ℓ ∈ V pair (ℓ,0) with (ℓ,0)b̄₂ = (ℓ+μ,0)b̄₁^{p₀}; pair the remaining m−1 points
(ℓ,0)b̄₁^p, p = 1, …, m−1, as {p = 2i−1, p = 2i}, and the remaining points (ℓ+μ,0)b̄₁^{p₀+p}, p = 1, …, m−1, likewise. Every
element of Q lies in exactly one pair, and each pair is {q, q b̄} with b ∈ E := {b₁, b₂}.
(iv) Let E be the set of even elements of S, Ē its image in Q, and H := ⟨Ē⟩ ≤ Q. H is the image of ⟨a, E⟩, so H has
finite index in Q, and H is infinite. The image Z̄ of Z² in Q is normal and isomorphic to Z² (Z² ∩ ⟨a⟩ = 0), so
N := H ∩ Z̄ is normal in H, of finite index in Z̄, and N ≅ Z². Then 2N := {2n : n ∈ N} is characteristic in N, hence
normal in H, and F := H/2N is a finite group of order 4[H : N], an even number. Let G_F be the graph on F with edges
{f, fē}, ē ∈ Ē, fē ≠ f. It is connected (Ē generates F), vertex-transitive (left multiplications are automorphisms),
and has an even number of vertices. We use:
 Gallai's lemma [cited; Lovász–Plummer, *Matching Theory*, Theorem 3.1.13 (Gallai's Lemma): if G is connected and
 ν(G−u) = ν(G) for every vertex u, then G is factor-critical]. If G is a finite connected graph such that every vertex
 of G is missed by some maximum matching of G, then G − v has a perfect matching for every vertex v; in particular
 |V(G)| is odd.
If G_F had no perfect matching, some maximum matching would miss a vertex u; for every v, the automorphism f ↦ vu⁻¹f
maps it to a maximum matching missing v, and Gallai's lemma would make |F| odd. So G_F has a perfect matching 𝓜_F
(equivalently, by Exercise 3.2.5 or Theorem 5.5.24 of Lovász–Plummer, a finite connected vertex-transitive graph of
even order has a perfect matching).
For each edge of 𝓜_F fix ē ∈ Ē with the edge = {f, fē}, and match every q ∈ H in the class f with qē. Right
multiplication by ē maps the class f = q₀(2N) bijectively onto q₀ē(2N) (2N is normal), the class of fē, and the
matching rule for that edge read from the other end is right multiplication by ē⁻¹ ∈ Ē; so this is a perfect matching
of H by pairs {q, qē}. Fixing a representative g of each left coset gH of H in Q and translating by g gives a perfect
matching of Q by pairs {q, qē}, ē ∈ Ē, i.e. 𝒫 as in Lemma 10.1 with this E. □

**Corollary B4 (tricosm)** [proved]. In the tricosm group, every finite symmetric generating set S that contains an odd
element outside ⟨t³⟩ (i.e. a non-central odd element): Cay(Γ,S) has an FIID perfect matching, and S is Borel-matchable
if ⟨S_odd⟩ has infinite index in Γ.

*Proof.* If ⟨S_odd⟩ has finite index, Corollary C′ gives the FIID perfect matching (no Borel claim). If ⟨S_odd⟩ has
infinite index and S fails (ii) or (iii) of Lemma 6.1, then S is covered by Theorem B or Theorem B″ (by the proof of
Lemma 6.1, under (iv) Theorem B″ fails only if (iii) holds), and is Borel-matchable. So assume (ii)–(iv).
(T1) Some odd a ∈ S has 3 ∤ h(a). H := ⟨S_odd⟩ has infinite index (iv). L := H ∩ Z² is normalised by a, which acts on Z²
by ρ^{h(a)}, of order 3 and without real eigenvector; so L has rank 0 or 2. Rank 2 would make H of finite index (h(H) ≠ 0).
So L = 0, h is injective on H, H is infinite cyclic, and every odd element of S commutes with a. The central elements of
Γ are the t^{3k}, so a is not central, C(a) ≠ Γ, and since S generates Γ some s ∈ S does not commute with a; s is even.
Theorem B‴(i) applies.
(T2) Every odd element of S has t-exponent in 3Z, and one of them, a = (w_a, h_a), has w_a ≠ 0. Since h(S) generates Z,
S has an element c with 3 ∤ h(c); it is even, h(c) = 2m with 3 ∤ m. As ρ^{h_a} = I, ac = (w_a + w_c, ·) and
ca = (w_c + ρ^{2m}w_a, ·), and ρ^{2m} has no eigenvalue 1, so ac ≠ ca. Theorem K applies.
An odd element outside ⟨t³⟩ falls under (T1) or (T2). □

**Corollary B5 (tricosm: every generating set)** [proved; uses Gallai's lemma]. In the tricosm group, for every finite
symmetric generating set S, Cay(Γ,S) has an FIID perfect matching, and S is Borel-matchable if ⟨S_odd⟩ has infinite
index (for instance if every odd element of S is central).

*Proof.* If S contains a non-central odd element, Corollary B4 applies. Otherwise every odd element of S lies in
⟨t³⟩, the centre. S contains an odd element a (S generates Γ and χ : Γ → Z/2 is onto). Every element of S is even or
lies in ⟨t³⟩, so Γ = ⟨S_even⟩·⟨t³⟩, and since [⟨t³⟩ : ⟨a⟩] = |h(a)|/3, the subgroup ⟨a, S_even⟩ has index at most
|h(a)|/3 in Γ. Theorem B‴(iv) applies. □

Examples. Tricosm {(e₁t⁵)^{±1}, (e₂t⁶)^{±1}}: generation (e₂t⁶)(e₁t⁵)⁻¹ = (e₂ − ρe₁, 1) = (0,1) = t, so ⟨S⟩ ∋ t, e₁;
it satisfies (ii)–(iv) of Lemma 6.1 and has no element of t-exponent ±2 or ±4; (e₁,5)(e₂,6) = (2e₁, 11) ≠ (e₁+e₂, 11)
= (e₂,6)(e₁,5), so Theorem B‴(i) applies. Tricosm {(t³)^{±1}, (t⁸)^{±1}, (e₁t⁸)^{±1}}: B‴(iii) with a = t³, b₁ = t⁸,
b₂ = e₁t⁸ (e₁t⁸ ∉ ⟨t⟩). Tricosm {t^{±15}, (e₁t^{10})^{±1}, (2e₁t^{10})^{±1}, (t⁶)^{±1}}: all odd elements are central,
and none of (i)–(iii) applies ((ii): the even elements with t-exponent in 3Z are t^{±6}; (iii): gcd(10,15) = 5,
gcd(6,15) = 3); it generates Γ ((e₁t^{10})(2e₁t^{10})⁻¹ = −e₁, then t^{10}, t⁶, t^{15} give t), and B‴(iv) applies
(Corollary B5). Here H = Q, N = Z̄, and F = (Z/2)² ⋊ Z/15 has 60 elements (§12 checks 𝓜_F and its lift).

## §11 Hexacosm: odd columns with 2q phases (Theorem O)

In the hexacosm an odd a has a⁶ = t^{6h(a)} central (or a² central if 3 | h(a)), but the switch edges of Lemma 10.1 exist
only in one χ-class (§12, hexacosm diagnostic). A cyclic family of 2·h(a) phases of a-rungs replaces the two phases
P_χ; its adjacent steps still need holes of both χ-classes, one for each orientation, but now the two orientations can
use different bridges.

**Lemma O.1** [proved]. Let a = (w_a, q) ∈ Γ with q ≥ 1 odd, a^j = (A_j, qj). For v ∈ Z² and ε ∈ {0, …, q−1} put
κ(v,ε) := (v,ε)⟨a⟩ and y_{v,ε}(j) := (v,ε)a^j = (v + ρ^εA_j, ε + qj); every element of Γ is y_{v,ε}(j) for exactly one
(v,ε,j). For r ∈ Z/2q let P_r := {{g, ga} : (h(g) − r) mod 2q ∈ {0, …, q−1}}. Each P_r is a perfect matching made of
a-edges, L_kP_r = P_{r+h(k)}, P_r and P_{r+1} differ exactly on the columns of type ε ≡ r (mod q), and P_r, P_{r+q} differ
on every column. On a column of type ε ≡ r, a point y(s) is a hole for (P_r, P_{r+1}) iff h(y(s)) ≡ r (mod 2q), and a
hole for (P_{r+1}, P_r) iff h(y(s)) ≡ r + q (mod 2q).

*Proof.* As Lemma 7.1(ii), (iv), with 2m replaced by q and 4m by 2q: qj ≡ 0 or q (mod 2q) as j is even or odd. A hole
for (P, P′) is a point y(s) with {y(s), y(s+1)} ∈ P; on a column of type ε ≡ r, (h(y(s)) − r) mod 2q ∈ {0, q}, and
y(s) is a lower point of P_r iff this residue is 0, of P_{r+1} iff it is q. □

So for odd q the holes of the two orientations of an adjacent pair lie in different χ-classes, and a single edge of
even t-exponent between two active columns serves only one orientation (as in §12). This is why bridges are allowed to
depend on the orientation.

*(H2⁺).* Same as (H2\*) (§3.1), except that in (b) a gadget for (M,M′) may use any sub-list β^{i₁}, …, β^{i_{k′}} of the
bridges of its pair: defects (t₁^i, t₂^i) on these bridges only, and k′+1 disjoint edges forming a perfect matching of
the 2k′+2 points y(s), y′(s′), z^i(t₁^i), z^i(t₂^i).

**Lemma S⁺** [proved]. Lemma S and Proposition C hold with (H2⁺) in place of (H2\*). In Proposition C it suffices that
the single pair (P₀, P₁) has an (H2⁺) transition system.

*Proof.* In the proof of Lemma S nothing changes except that a bridge β^i of π carries the defects of those gadgets that
use it, and no others; on β^i, M is P outside these defects and the other perfect matching of β^i inside them. The
three verifications (perfect matching, agreement with P on B(F,1), agreement with Q outside B(F,r₁)) use only that each
defect on a bridge is a defect for P (bridges are passive, so P and Q have the same parity there), that different
gadgets use disjoint windows or disjoint columns, and (H2\*a) for all columns of G_π (now the pair and all its bridges).
For the second statement: t has t-exponent 1, so L_t is an automorphism of Cay(Γ,S) with L_tP_r = P_{r+1}; it maps an
(H2⁺) system for (P_r, P_{r+1}) (pairs, base points, bridges, gadgets) to one for (P_{r+1}, P_{r+2}) with the same
constants. □

**Lemma O.2 (odd elements of the hexacosm group)** [proved]. Let Γ be the hexacosm group and a = (u, q) with q odd.
(i) a⁶ = t^{6q}, which is central.
(ii) For U ∈ Z², (U,0)⁻¹a(U,0) = (u − (I−ρ^q)U, q). If 3 ∤ q, then det(I − ρ^q) = 1, and U := (I−ρ^q)⁻¹u ∈ Z² gives
(U,0)⁻¹a(U,0) = t^q. If 3 | q, then ρ^q = −I, and some U gives (U,0)⁻¹a(U,0) = t^q iff u ∈ 2Z² (U = u/2).
(iii) (U,0)⁻¹(w,n)(U,0) = (w + (ρⁿ−I)U, n); for 6 | n this is (w,n).
(iv) Let c = (w_c, 2m) with 3 ∤ m commute with a. If (U,0)⁻¹a(U,0) = t^q, then (U,0)⁻¹c(U,0) = t^{2m}. If 3 | q, then
u ∈ 2Z².

*Proof.* q ≡ ±1 (mod 6) gives ρ^q = ρ^{±1}, of order 6; q ≡ 3 (mod 6) gives ρ^q = ρ³ = −I. Neither has eigenvalue 1.
(i) a⁶ = ((I + ρ^q + ⋯ + ρ^{5q})u, 6q). For ρ^q = −I the sum is I − I + I − I + I − I = 0; otherwise
(I − ρ^q)·(sum) = I − ρ^{6q} = 0 and I − ρ^q is invertible. The centre of Γ is ⟨t⁶⟩.
(ii), (iii) Multiply out: (−U,0)(x,n)(U,0) = (x − U + ρⁿU, n). I − ρ = [[0,1],[−1,1]] and I − ρ⁻¹ = −ρ⁻¹(I − ρ) have
determinant 1, and I − ρ³ = 2I.
(iv) The conjugate (w′, 2m) of c commutes with t^q, so ρ^qw′ = w′ and w′ = 0. If 3 | q, then ac = ca reads
(I − ρ^{2m})u = (I − ρ^q)w_c = 2w_c. ρ^{2m} has order 3 and characteristic polynomial x² + x + 1, so
det(I − ρ^{2m}) = 3 is odd, I − ρ^{2m} is invertible mod 2, and u ∈ 2Z². □

**Theorem O** [proved]. Let Γ be the hexacosm group and S a finite symmetric generating set containing t^q for some
odd q ≥ 1 and an element b = (w, 6k) with k ≠ 0 and w ≠ 0 (an element of t-exponent in 6Z ∖ {0} that is not central).
Then S is Borel-matchable, and Cay(Γ,S) has an FIID perfect matching.

*Proof.* Replacing b by b⁻¹ = (−w, −6k), we may assume k ≥ 1. Apply Lemma S⁺ with column generator a := t^q: by Lemma
O.1 (A_j = 0) the columns are κ(v,ε) = {(v, ε+qj) : j ∈ Z}, ε ∈ {0, …, q−1}, with y_{v,ε}(j) = (v, ε+qj), and the
phases are P_r, r ∈ Z/2q. We give an (H2⁺) system for (P₀,P₁). Its active columns are the κ(v,0); on a column of type
ε ≠ 0, P₀ and P₁ have the same rungs, and (x,n) is the lower end of its rung iff n mod 2q < q. Let L := q/gcd(q,6k),
the order of 6k in Z/q; L is odd, and the types τ_i := 6ki mod q, 1 ≤ i ≤ L−1, are distinct and non-zero. We use
 (E) (x,n)·b^{±1} = (x ± ρⁿw, n ± 6k) and (x,n)·a^{±3} = (x, n ± 3q); since 3q ≡ 3 (mod 6), ρ^{n±3q} = −ρⁿ.
*Forward gadget* (for (P₀,P₁)). Put p₀ := (0,0) and, for i = 1, …, L, p_{2i−1} := p_{2i−2}·b and, if i ≤ L−1,
p_{2i} := p_{2i−1}·a^{3σ_i}, where σ_i := 1 if p_{2i−1} is the lower end of its rung and σ_i := −1 otherwise. Before
the i-th b-edge the t-exponent is ≡ 3(i−1) (mod 6) (each hop adds 3q ≡ 3, each b-edge 6k ≡ 0), so by (E) the i-th
b-edge adds (−1)^{i−1}w to the translation part, and
  p_{2i−1} = (w·[i odd], 6ki + 3q(σ₁ + ⋯ + σ_{i−1})),  1 ≤ i ≤ L.
For i ≤ L−1, p_{2i−1} and p_{2i} lie on the column κ(w·[i odd], τ_i), three positions apart, and the smaller position is
the lower end of a rung; so (min, max) is a defect for P₀ (= P₁ there). The end point p_{2L−1} = (w, 6kL + 3qΣσ) lies on
κ(w,0); 6kL = q·6k/gcd(q,6k) with 6k/gcd(q,6k) even, and Σσ is a sum of L−1 signs, an even number; so
h(p_{2L−1}) ≡ 0 (mod 2q), and p_{2L−1} is a hole for (P₀,P₁) by Lemma O.1, as is p₀ on κ(0,0).
*Reverse gadget* (for (P₁,P₀)). Put p′₀ := (0,3q), a hole for (P₁,P₀) on κ(0,0) (3q ≡ q mod 2q), and
p′_{2i−1} := p′_{2i−2}·b⁻¹, p′_{2i} := p′_{2i−1}·a^{3σ′_i} with the same rule. Before the i-th b⁻¹-edge the t-exponent is
≡ 3i (mod 6), so this edge adds −(−1)^iw = (−1)^{i−1}w:
  p′_{2i−1} = (w·[i odd], 3q − 6ki + 3q(σ′₁ + ⋯ + σ′_{i−1})),
which for i ≤ L−1 lies on κ(w·[i odd], τ_{L−i}) (−6ki ≡ 6k(L−i) mod q), with a defect as before; and p′_{2L−1} is a hole
for (P₁,P₀) on κ(w,0) (h ≡ 3q ≡ q mod 2q).
Each gadget consists of L disjoint b-edges matching its 2L points, which lie on the two active columns κ(0,0), κ(w,0)
and on L−1 bridges of distinct passive types, two points on each.
*Pairs and bridges.* Put Δ := w, choose V₀ with Z² = V₀ ⊔ (V₀+w) (§3.2), and for v ∈ V₀ take the pair
{κ(v,0), κ(v+w,0)} with the gadgets left-translated by (v,0); this preserves h, hence rungs, holes and defects, and maps
κ(x,ε) to κ(v+x,ε). For the type τ_i the forward gadget uses κ(v + w·[i odd], τ_i) and the reverse gadget
κ(v + w·[(L−i) odd], τ_i) = κ(v + w·[i even], τ_i) (L is odd). So the pair's bridge list is the 2(L−1) passive columns
κ(v+X, τ_i), X ∈ {0, w}, and G_π ⊆ {κ(v+X, ε) : X ∈ {0, w}}. The sets {v, v+w}, v ∈ V₀, are pairwise disjoint, so no
column lies in G_π for two pairs.
*(H2⁺a).* (v, qj)⁻¹(v+X, ε+qj) = (ρ^{−qj}X, ε): finitely many values.
*(H2⁺b).* Right multiplication by the central element t^{6q} = a⁶ shifts all positions by 6 and preserves everything
above. A b-edge changes the position by at most 6k/q + 1 and a hop by 3, so a gadget lies within e := L(⌈6k/q⌉ + 4) of
its start, and the starts form the residue classes 0 (forward) and 3 (reverse) mod 6; ℓ := 2e + 6 works.
So (P₀,P₁) has an (H2⁺) system with k₀ = 2(L−1), and Lemma S⁺ concludes. □

**Corollary O1 (hexacosm: the class of (5)(d))** [proved]. Let S be a finite symmetric generating set of the hexacosm
group that satisfies (ii)–(iv) of Lemma 6.1. Then S is Borel-matchable, and Cay(Γ,S) has an FIID perfect matching.
More precisely, one of the following holds:
 (A) some c ∈ S with h(c) ≡ ±2 (mod 6) does not commute with some odd a ∈ S; then Theorem K applies;
 (B) for some odd a ∈ S and U ∈ Z², φ(g) := (U,0)⁻¹g(U,0) maps a to t^{h(a)}, and S contains an element b ∉ Z(Γ) with
 h(b) ∈ 6Z ∖ {0}; then Theorem O applies to φ(S) (φ(b) = b by Lemma O.2(iii)), and Lemma F0 (with φ⁻¹) transfers the
 conclusion to S.

*Proof.* Suppose (A) fails, and let E₂ := {c ∈ S : h(c) ≡ ±2 mod 6}; every c ∈ E₂ commutes with every odd element of S.
S has odd elements, since h(S) generates Z.
*Step 1: some odd a = (u,q) ∈ S, q > 0, and U ∈ Z² give φ(a) = t^q, and then φ(c) = t^{h(c)} for every c ∈ E₂.* If some
odd element of S has t-exponent prime to 3, use Lemma O.2(ii). Otherwise every element of S outside E₂ has t-exponent in
3Z, so E₂ ≠ ∅ (h(S) generates Z), and Lemma O.2(iv), applied to any odd a ∈ S and some c ∈ E₂, gives u ∈ 2Z²; use Lemma
O.2(ii). The last statement is Lemma O.2(iv).
*Step 2: S contains an element b ∉ Z(Γ) with h(b) ∈ 6Z ∖ {0}.* Otherwise every element of S is odd, lies in E₂, or is
central (S contains no translation other than 1, by (ii)). If E₂ = ∅, then ⟨S⟩ = ⟨S_odd⟩·Z₀ with Z₀ := ⟨S ∩ Z(Γ)⟩ ⊆ ⟨t⁶⟩,
and t^{6q} = a⁶ ∈ ⟨S_odd⟩ (Lemma O.2(i)); so [Γ : ⟨S_odd⟩] = [Z₀ : Z₀ ∩ ⟨S_odd⟩] ≤ q, contradicting (iv). If E₂ ≠ ∅, pick
c ∈ E₂; then φ(c) = t^{2m} with 3 ∤ m, and each odd a′ ∈ S commutes with c, so φ(a′) = (u′, q′) commutes with t^{2m}:
ρ^{2m}u′ = u′, hence u′ = 0. So φ maps every element of S into ⟨t⟩ (central elements are fixed by φ), and ⟨S⟩ ≠ Γ, a
contradiction. Steps 1 and 2 give (B). □

**Corollary Z (every generating set)** [proved; besides the cited results of §3.1 it uses Gallai's lemma (tricosm)].
Let Γ be the tricosm or the hexacosm group and S a finite symmetric generating set. Then Cay(Γ,S) has an FIID perfect
matching. If ⟨S_odd⟩ has infinite index in Γ (in particular, if S is in the class of (5)(d)), then S is
Borel-matchable.

*Proof.* If ⟨S_odd⟩ has finite index: Corollary C′. Otherwise, if S fails (ii) or (iii) of Lemma 6.1: Theorem B or
B″. Otherwise: Corollary B5 (tricosm) or Corollary O1 (hexacosm). □

So the hexacosm part of (b) does not use Theorems H, K″, K⁺ or Corollaries F, K4, K5: Theorems K and O suffice (Theorem
H remains the primary result for (a), since its proof uses only the verified Lemma T\*).

*Remark (the Borel residue; audit_hostile_A.md, R1).* For S = {t^{±1}, (e₁t)^{±1}} all elements are odd, so Cay(Γ,S)
is bipartite, but the Schreier graph of the Bernoulli shift has no measurable 2-coloring (such a coloring f would
satisfy f(t²x) = f(x), and the even subgroup acts ergodically), so bipartite Borel tools do not apply directly, and
whether such S, and the other generating sets with ⟨S_odd⟩ of finite index that no Borel result covers, are
Borel-matchable is not settled here.

Example. S₀ := {(e₁t⁵)^{±1}, ((1,1)t⁶)^{±1}} generates Γ (((1,1)t⁶)(e₁t⁵)⁻¹ = ((1,1) − ρ⁶ρ⁻⁵e₁, 1) = t), satisfies
(ii)–(iv) of Lemma 6.1, has no element of t-exponent ±2 or ±4, and no element of non-zero t-exponent with a central cube
(((1,1)t⁶)³ = (3(1,1), 18), and (e₁t⁵)³ has t-exponent 15 ∉ 6Z); so none of §§3–9 applies. Lemma O.2: I − ρ⁵ = I − ρ⁻¹ = ρ,
U = ρ⁻¹e₁ = (0,−1), and φ(S₀) = {t^{±5}, ((1,1)t⁶)^{±1}}; Theorem O applies. A second system for S₀ itself, found by search
(routes b^{∓5} with mixed exit residues, eight bridges, odd bridge differences), is checked in
`code_A/hex_odd_columns.py`.

## §12 Numerical checks for (b) (`code_A/`, evidence only)

Exact integer arithmetic in Γ; every script runs in under 20 s on one core (`nice -n 10`), prints `TOTAL bad`, and has
a negative control that must fail. Points of gadgets are produced by group multiplication, not by the formulas of the
proofs, and rungs, holes and defects are evaluated from the definition of the phases.
* `adjacent_gadgets.py` (Theorem K, Theorem K″, Proposition 7.3, Lemma S): Theorem K for 31 random pairs (c, a) with
  ac ≠ ca, m ∈ {1, 2, 4, 5}, both groups, all adjacent pairs and both orientations (holes, defects, passive and distinct
  bridges, Δ ≠ 0 independent of v, s and the orientation and equal to Δ_{ε₀}(σ) of Lemma 7.2, no column a bridge of two
  pairs, Z² = V₀ ⊔ (V₀+Δ) on a box, and the Lemma S assembly of a (Q,P)- and a (P,Q)-gadget into a perfect matching);
  for 5 commuting pairs Δ(σ) = 0 for all σ (Lemma 7.2(iv)); Theorem K″ in all classes of h_b mod 8; Proposition 7.3 by
  brute force; route lengths 1, 2, 5, 2 for h_b ≡ 0, 2, 4, 6 (mod 8). TOTAL bad = 0; control (start holes of the wrong
  parity): bad = 52416.
* `k_plus_checks.py` (Theorem K⁺, Corollary K5): 38 random (c, g) with gc ≠ cg and ν₂(h(g)) ≠ ν₂(2m), both groups, g odd
  and even: bad = 0; 10 controls with ν₂ equal: bad > 0 each (the end point is not a hole); the route a,a,a,b,a,a,a,b
  of the §9 example: bad = 0; a closed route violating (R2): bad = 1; central c = t⁶ with g ∈ {e₁t^{12}, (1,−1)t^{24},
  (2,1)t^{−12}} in both groups: bad = 0; control g = e₁t^{18}: bad = 12. TOTAL bad = 0.
* `odd_columns.py` (Theorem B‴(i)–(iii), hexacosm diagnostic): (i) 14 random tricosm pairs (a, b), the map T, cycles,
  τ* ≠ 0, labels, the pairing covering a box once, switch edges at j ∈ 3Z with both χ-values; controls with ab = ba give
  τ* = 0; (ii), (iii) pairings of boxes of Q. Hexacosm diagnostic: for 8 pairs with ab ≠ ba, the switch edges
  a^jb = ba^j occur for j in one residue class mod 2 only (one χ-value), which is why Lemma 10.1 fails there and §11 uses
  2q phases. TOTAL bad = 0; control (labels without the V_C term): bad = 2662.
* `gallai_example.py` (B‴(iv) example of §10): S generates Γ; G_F (60 vertices) is connected and has a perfect
  matching; its lift matches 375 elements of a box of Q by an involution {q, qē}. TOTAL bad = 0.
* `hex_general.py` (Lemma O.2, Theorem O, Corollary O1): the systems of the proof of Theorem O for 13 triples (q, w, k),
  q ∈ {1, 3, 5, 7, 9, 11, 13, 15}, L ∈ {1, 3, 5, 7, 11, 13}: gadgets of all pairs in a box (shifted by t^{6q}), holes,
  defects, end points on κ(v+w,0), bridges of equal type differing by ±w, no column in G_π for two pairs, the V₀ partition,
  transport by t^r (r = 1, …, 2q−1), and the Lemma S⁺ assembly; the same gadgets conjugated by (U,0) for 12 random
  a = (u,q) (Lemma O.2), checked against the a-rungs; integrality of (I−ρ^q)⁻¹e₁ exactly for 3 ∤ q. Corollary O1: 400
  random hexacosm generating sets in the class of (5)(d) (Theorem K: 384, Theorem O: 16, neither: 0) and 200 sets with
  even elements of t-exponent ≢ 0 (mod 6) commuting with the odd one (Theorem O: 200, neither: 0). TOTAL bad = 0.
  Control (reverse gadget started at (0,q) instead of (0,3q)): bad = 4425, from the triples with 3 ∤ q; for 3 | q the
  control changes nothing, since then q ≡ 3 (mod 6) and (0,q) is an admissible start, as the proof predicts.
* `hex_odd_columns.py` (second system for S₀, §11 Example): search over routes b^{±5} and exit residues, 157 compatible
  (forward, reverse) pairs with Δ = e₁; for the chosen one, 363 translated pairs, the assembly and the transport by t^r:
  TOTAL bad = 0; control (V₀ = {v₁ even}): bad = 82.

## Steps an auditor should attack hardest

Part (a):
1. Lemma 2.4(i), the identity Δ = (I+ρ)A₀ − w. It rests on W_{η₁} = W₁ + ρ²W_{η₀} (the cocycle identity of Lemma 2.1(i)
   with p = 1, q = η₀), which must hold for negative η₀ too (h(a) ≤ −1). Then Lemma 2.4(ii): w ∉ (I+ρ)Z² ⟹ Δ ∉ (I+ρ)Z².
2. Lemma 2.3: that c^j is central for j ∈ 3Z, and the identification of (v,0)a = (v+w_a, h(a)) with position η₀ of
   κ(v+A₀,1), with the convention y_{v,ε}(j) = (v + ρ^εW_j, ε+2j) (the factor ρ^ε on the type-1 columns is what puts ρ in
   A₀ = w_a − ρW_{η₀} and leaves none in A₁ = ρw_a − W_{η₁}).
3. Theorem H, cases 3–4: that the second gadget edge leaves the bridge κ(v+A₀,1) from a position in 3Z and lands on
   κ(v+Δ,0), at position t+η₁ measured from the base point (v+Δ,0); that the bridge is passive with the same parity π for
   both orientations; the order of x₁ and t in the defect.
4. (H2\*a): that b⁻¹b′ = (ρ^{−ε}X, ε′−ε) does not depend on v, so that one finite set G_fin serves all pairs.
5. That the verified Lemma T* uses only (H1\*)–(H2\*) for its column generator, i.e. nothing about vertical columns or
   t-edges (its proof refers to left cosets g⟨a⟩ and positions ga^j only).
6. Corollary H1: S has an odd element (χ is onto); the description of (I+ρ)Z² and the sign symmetry (w,−2) ↔ (−ρ²w,2).
7. Corollary H3: the generation computation and that e₁ ∉ (I+ρ)Z².

Part (b), in order of the weight carried by Corollary Z:
8. Theorem O, the bookkeeping of t-exponents mod 6: before the i-th b-edge of the forward gadget the t-exponent is
   ≡ 3(i−1), before the i-th b⁻¹-edge of the reverse gadget (start (0,3q)) it is ≡ 3i; hence the translation parts
   w·[i odd] of the bridge points in both gadgets. Then: the reverse gadget visits the type τ_{L−i} at step i, so for each
   passive type the two orientations use κ(v,τ) and κ(v+w,τ); the end points are holes (6k/gcd(q,6k) even, Σσ even, and
   3q ≡ q mod 2q); G_π ⊆ {κ(v+X,ε) : X ∈ {0,w}} and Z² = V₀ ⊔ (V₀+w) make the G_π disjoint.
9. Lemma S⁺: that Lemma S survives orientation-dependent bridges (a bridge carries only the defects of the gadgets using
   it; windows of one pair are disjoint), and the transport by L_t, which needs only that L_t is a graph automorphism
   with L_tP_r = P_{r+1} (t need not be in S).
10. Lemma O.2 and Corollary O1: det(I − ρ^{±1}) = 1; for 3 | q, ac = ca with h(c) ≡ ±2 (mod 6) forces u ∈ 2Z²
   (det(I − ρ^{2m}) = 3 is odd); conjugation by a translation fixes every (w,6k) and every central element; the case split
   (S has no translation by (ii); elements of t-exponent in 6Z ∖ {0} are central or not); [Γ : ⟨S_odd⟩] ≤ q when E₂ = ∅;
   φ(S) ⊆ ⟨t⟩ when E₂ ≠ ∅ commutes with all odd elements and S has no non-central element of t-exponent in 6Z ∖ {0}.
11. Theorem K: Lemma 7.2(ii) (Σk(ε_i) = h_a/gcd(2m,h_a) is odd), Lemma 7.2(iv) (some Δ_{ε₀}(σ) ≠ 0 iff ac ≠ ca), and
   s′ ≡ s (mod 2) in the gadget; the claim that the bridges κ(v+U_i, ε_i) are injective in v.
12. Lemma S and Proposition C: the windows (D₁ = ℓ+3), the agreement with P on B(F,1) and with Q outside B(F,r₁),
   r₁ = D + ℓ + 4; (TL) with R = 2 + ⌊q/2⌋r₁ through Lemma Sp. Lemma G, step 3: that a component C of 𝒢[V ∖ V₁] lies in
   one K and one L, and the transport of (TL) by φ_{x_K}.
13. Tricosm, Corollary B5 through B‴(iv): 2N is normal in H (characteristic in N ⊴ H), |F| = 4[H:N] is even, G_F is
   vertex-transitive, Gallai's lemma gives 𝓜_F, and the lift (right multiplication by ē maps the class f onto the class
   fē). B4 (T1): H ∩ Z² has rank 0 or 2 because ρ^{h(a)} has no real eigenvector.
14. Corollary Z: that Lemma 6.1 (cited) puts every S failing one of (ii)–(iv) under Theorem B, B″ or Corollary C′, in both
   groups; Corollary C′ is FIID only.

## Proposed text for the N196 sheet

Superseded by audit_hostile_A.md §9 (proposed item (8)(a)–(c) against commit 7a0d94ee).
