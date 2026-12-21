# Constructor A — target `fiid-mapping-tori` (problem N196): finite-order mapping tori Zⁿ ⋊_ρ Z with det(I − ρ) odd

Curated by Paata Ivanisvili

STATUS: COMPLETE. Targets (i) and (ii) PROVED for every ρ satisfying (R) (Theorem 1). Target (iii): (5)(c) holds
verbatim, PROVED (Corollary 3; FIID, by import of Bowen–Kun–Sabok Theorem 1.4), and it strengthens to "the odd elements of
S generate a non-cyclic subgroup", also for n = 2. Fallback PROVED (Corollary 1a, with explicit constants for comp(Φ₅) and
comp(Φ₁₂)). The plan's route (2) FAILS as stated (§6); the repair is groups of four columns (Lemma TQ).

Folder created 2026-12-21, 6:38 AM PST. This version: 2026-12-21, 7:25 AM PST (Pacific time).

## Claim ledger

Γ_ρ = Zⁿ ⋊_ρ Z; (R) is the standing hypothesis of §2.1: ρ ∈ GL_n(Z), n ≥ 2, ρ of finite order k ≥ 2, no eigenvalue 1,
det(I − ρ) odd (for ρ of finite order: exactly dim_{F₂} H₁(Γ_ρ; F₂) = 1, Lemma 2.1(b)). "Borel-matchable" is as in sheet
item (5); it implies an FIID perfect matching of Cay(Γ_ρ, S) (§3.2).

| id | statement | tag | where | depends on |
|---|---|---|---|---|
| G | Lemma 2.1: cyclotomic factorisation and det(I − ρ); H₁(Γ_ρ) = Z ⊕ Zⁿ/(ρ − I)Zⁿ, and (R) ⟺ dim_{F₂} H₁(Γ_ρ; F₂) = 1, χ = h mod 2 the only homomorphism onto Z/2; under (R) ρ has no real eigenvalue, n is even, and U, ρU are independent for every U ≠ 0; Σ_{j<k} ρ^j = 0 and a^k = t^k for h(a) = 1; (F1); Γ_ρ torsion-free | [proved] | §2.2 | — |
| I1 | Every free Borel action of Γ_ρ has asymptotic separation index ≤ 1; hence, for every N, a Borel partition X = A ⊔ B with all components of 𝒢^{≤N}[A] and 𝒢^{≤N}[B] finite | [proved] by import | §3.1 | CJMST Theorems 1.3, 4.8(a) |
| FR | Borel-matchable ⇒ FIID perfect matching (constructor D §3.2, restated) | [proved] | §3.2 | — |
| TQ | Lemma TQ: (H1) an element a ∈ S of infinite order with χ(a) = 1, and (HQ) a partition of the cosets of ⟨a⟩ into finite groups with bounded distances and gadgets of both types in every window of ℓ positions, together with a partition as in I1 for N = 2R + 2, R = 4D + ℓ + 2, give a Borel perfect matching; with I1, S is Borel-matchable | [proved] | §4 | I1 (for the last clause) |
| 1 | **Theorem 1** (targets (i) and (ii)): if S contains a with h(a) = ±1 and an even element b ∉ ⟨a⟩ (for instance a translation), S is Borel-matchable and Cay(Γ_ρ, S) has an FIID perfect matching | [proved] | §5.1 | G, TQ, I1, FR |
| 1a | **Corollary 1a** (fallback): {t^{±1}, e^{±1}} with e a cyclic vector is Borel-matchable; for comp(Φ₅): D = 8, ℓ = 6, R = 40; for comp(Φ₁₂): D = 16, ℓ = 13, R = 79 | [proved] | §5.2 | 1 |
| 2 | **Theorem 2**: if S contains an odd element and a translation, S is Borel-matchable | [proved] | §5.3 | G, TQ, I1 |
| P | **Proposition P**: if J_e = {j : ρ^j e = ±e} ⊆ 2Z, every pair of t-columns for {t^{±1}, e^{±1}} has switch edges of one type only, so constructor D's Lemmas T and T\* (with the two rung phases) cannot be applied; for ρ = comp(Φ_m) with 4 \| m (e.g. Φ₁₂), J_e ⊆ 2Z for every e ≠ 0 | [proved] | §6 | G |
| PR | Route (2) of the plan (NINTH_PASS_CANDIDATES §4: offsets e and ρ^{j₁}e, "a separate transition system for each ordered pair") | [failed] as stated | §6 | P |
| 3 | **Corollary 3** (target (iii)): if ⟨S_odd⟩ is not cyclic, Cay(Γ_ρ, S) has an FIID perfect matching; in particular (5)(c) holds verbatim; for n = 2 it covers e.g. {(e₁t³)^{±1}, (t³)^{±1}, (t⁴)^{±1}}, which is in the class of (5)(d). No Borel version claimed | [proved] by import | §7.1 | BKS Theorem 1.4, G |
| 4 | **Lemma 4**: (a) the verbatim analogue of (5)(d); (b) S is covered by none of Theorem 1, Theorem 2, Corollary 3 iff S has no translation, no element of t-exponent ±1, and ⟨S_odd⟩ is infinite cyclic; every S with an element of t-exponent ±1 is covered | [proved] | §7.2 | 1, 2, 3 |
| E | Examples: S_e = {(et³)^{±1}, (et⁴)^{±1}} generates Γ_ρ and is uncovered, for every cyclic vector e (all companion matrices); Γ_ρ is not 2-generated when Zⁿ is not a cyclic Z[ρ]-module (Φ₃ ⊕ Φ₆, Φ₃ ⊕ Φ₁₂, Φ₃ ⊕ Φ₃), and then {(e₁t³)^{±1}, (t⁴)^{±1}, (e₃t⁴)^{±1}} is uncovered | [proved] | §7.3 | 4 |
| N1 | Exact checks of G for 17 matrices (n = 2, 4, 6, 8); 9303 gadgets of Theorems 1–2 (0 failures; control 9618/9618 caught); generation indices of §7.3 | [numerical] (exact; evidence only) | §8 | — |
| N2 | The whole construction of Lemma TQ with Theorem 1's groups on finite quotients Γ_ρ/(4Zⁿ × ⟨t^H⟩): 30 instances, 3.9 million vertices, 4,224 phase switches in both orientations, 0 failures; negative control 25,600 failures | [numerical] (evidence only) | §8 | — |
| L | Novelty: TQ, 1, 1a, 2 (for n ≥ 4) and P are NEW AS FAR AS WE CAN TELL; 3 is KNOWN in substance (a direct consequence of BKS Theorem 1.4) | — | §9 | — |

## §0 Readings

`targets/ROLES.md`; `targets/NINTH_PASS_CANDIDATES.md` §4 (and the "Rejected" list); `targets/fiid-matchings/constructor_D.md`
(version 2: §3 setting, §3.2 FIID reduction, §3.3 import I1, §4 Lemma T and Lemma T\*, §5 Theorem A, §6.1–6.4);
`targets/fiid-matchings/audit_hostile_D.md`, `blind_statements_D.md`, `blind_reconstruction_D.md`; in
`targets/fiid-matchings/AUDIT.md` only the sections on constructors C and D and their verdicts; the N196 sheet
`problems/N196-*/problem.tex`, items (4)–(5), "Proof in brief", "Credit" and "Still open". Papers (text copies in /tmp only):
Bowen–Kun–Sabok arXiv 2106.01988 (BKS), Conley–Jackson–Marks–Seward–Tucker-Drob arXiv 2009.06721 (CJMST); Weilacher
arXiv 2104.14646 through constructor D's summary of it. Nothing listed as "do not open" was opened.

## §1 First step: what in constructor D is specific to n = 2, and how it generalises

Constructor D proves item (5) of the sheet for the two 3-dimensional groups (n = 2, ρ of order 3 or 6). Its machinery has
three layers: the import I1 and the FIID reduction (§3 of D), the switching lemmas T and T\* (§4 of D), and the column
pairings with switch edges for particular generating sets (§5–§6 of D). Only the third layer, and two facts in D's §3.1,
use n = 2 or the explicit ρ. Step by step:

| # | step of constructor D | specific to n = 2? | generalisation here |
|---|---|---|---|
| 1 | §3.1: H₁ = Z ⊕ Z/3 (tricosm) or Z (hexacosm), so χ = h mod 2 is the only homomorphism onto Z/2 | explicit ρ | Lemma 2.1(b): H₁(Γ_ρ) = Z ⊕ Zⁿ/(ρ − I)Zⁿ, whose torsion has odd order \|det(I − ρ)\| under (R). Same conclusion. |
| 2 | (F1) conjugation formula; (F2) Σ_{r<o} ρ^r = 0, so t^o is central | no | Lemma 2.1(d), (e), verbatim for every ρ without eigenvalue 1. |
| 3 | (F2), last clause: t³ acts by −I in the hexacosm group (ρ^{k/2} = −I with k/2 odd) | yes, explicit ρ | Not available in general. ρ^{k/2} ≠ −I for the block sums Φ₃ ⊕ Φ₆, Φ₃ ⊕ Φ₁₂ and for the companion matrix of Φ₃Φ₆; and where ρ^{k/2} = −I holds with k/2 even (Φ₁₂, Φ₂₀, Φ₂₄) it produces switch edges of one parity only (step 6). Not used below. |
| 4 | §3.1: the e₁-edges at height j form lines in one of three directions, depending on j mod 3 | yes | In general the e-edges at height j are the translations by ρ^j e; j ↦ ρ^j e has period dividing k (formula (E) in §5). |
| 5 | §3.3, import I1 through the normal series Γ ⊳ Z² ⊳ 1 | no | Same series with Zⁿ (torsion-free abelian of finite Q-rank) and top quotient Z (§3). |
| 6 | §5, Theorem A: the paired column sets {κ_v, κ_{v+e₁}}, v ∈ 2Z × Z, with switch edges at heights j ∈ 3Z; both parities occur because k = 3 is odd (tricosm) or ρ³ = −I with 3 odd (hexacosm) | yes: this is "the choice of the paired column sets" | Pairs {κ_v, κ_{v+e}} work exactly when J_e := {j : ρ^j e = ±e} contains an odd number. This fails for the companion matrices of Φ₁₂, Φ₂₀, Φ₂₄ for every e ≠ 0 and for the companion matrix of Φ₃Φ₆ with e = e₁ (Proposition P, §6). Replaced by **groups of four columns** {κ_v, κ_{v+U}, κ_{v+ρU}, κ_{v+U+ρU}} (Lemma TQ, §4; Theorem 1, §5). They exist because U and ρU are linearly independent for every U ≠ 0 (ρ has no real eigenvalue, Lemma 2.1(c)). |
| 7 | §5: D = 3 ("at most one vertical step reaches a height in 3Z") | yes, explicit ρ | D ≤ 2⌊k/2⌋ + 4 for S = {t^{±1}, e^{±1}} (§5.2); in general D is the maximum of the word lengths of the finitely many elements (ρ^iΔ, 0), 0 ≤ i < k (Lemma 2.1(d) makes the set finite). |
| 8 | §6.1, Theorem B: ρ^{−jm} ∈ {I, −I} for j ∈ 3Z, so the paired columns meet at every height in 3Z | yes (ρ³ = ±I) | Case split (Theorem 2, §5.3): if ρ^m u = ±u, pairs with a switch edge at every height (ℓ = 2); otherwise u and ρ^m u are independent and groups of four are used. |
| 9 | §6.2, Theorem B″, family 2 (hexacosm only): a skewed switch edge of type 1 built from ρ³ = −I | yes | Skewed gadgets on groups of four (Theorem 1): U-edges at heights in kZ and ρU-edges at heights in 1 + kZ, each gadget consisting of two b-edges. |
| 10 | §6.3, Corollaries C, C′: ⟨S_odd⟩ of finite index is "virtually Z³", hence not Z ⋉ Δ | explicit dimension | Virtually Z^{n+1}. Moreover, since Γ_ρ is torsion-free, finite index can be weakened to "not cyclic" (Corollary 3, §7.1). |
| 11 | §6.4, Lemma 6.1 (the generating sets left over) | no | Same statement and proof (Lemma 4, §7.2); the leftover class shrinks with Corollary 3. |
| 12 | §6.4–6.5: Lemma 6.2, Propositions 6.3–6.4, Theorems D, D′, D″, D‴, F (t^{±2}, four phases, bridge gadgets found by search for k ∈ {3, 6}, automorphisms and (I + ρ)Z²) | yes | Not generalised here (not needed for (i)–(iii)). Open for general ρ and recorded as such in the proposed sheet text. |
| 13 | §7, tori (Z/L)² × Z/H | yes | Finite quotients Γ_ρ/(4Zⁿ × ⟨t^H⟩) for n = 4, running the whole construction of Lemma TQ, and exact gadget checks for 17 matrices, n ∈ {2, 4, 6, 8} (§8). |

So the only load-bearing n = 2 steps are 6, 8 and 9: the pairings. The plan (NINTH_PASS_CANDIDATES §4, route (2)) proposed to
handle step 6 by "a separate transition system for each ordered pair" of phases in Lemma T\*. That does not work as stated
(§6): a transition system of Lemma T\* has to serve both orientations of a phase change, because one buffer component
contains phase changes in both directions between the same two columns. The fix is to let the two offsets e and ρ^{j₁}e
of the plan act on the same columns at once, which forces groups of four columns, and to prove the switching lemma for
groups (Lemma TQ). With groups, no parity condition on ρ is needed, and the stretch goal (ii) comes out of the same proof.

## §2 Setting and group facts

### 2.1 Notation

Γ = Γ_ρ = Zⁿ ⋊_ρ Z with (v,m)(w,m′) = (v + ρ^m w, m + m′); identity (0,0); (v,m)⁻¹ = (−ρ^{−m}v, −m). t = (0,1),
h(v,m) = m, χ := h mod 2 : Γ → Z/2 (a surjective homomorphism). An element g is *odd* or *even* according to h(g); the
*translations* are the elements (v,0) with v ≠ 0. e₁, …, e_n is the standard basis of Zⁿ, and e₁ also denotes (e₁,0)
in generating sets such as {t^{±1}, e₁^{±1}}. S is always a finite symmetric generating set of Γ with 1 ∉ S; Cay(Γ,S) has
the edges {g, gs}, s ∈ S; |g|_S is the word length and d(g,g′) = |g⁻¹g′|_S the (left-invariant) word metric.
S_odd, S_even are the odd and even elements of S.

*Borel-matchable* (sheet item (5)): for every free Borel action of Γ on a standard Borel space, the Schreier graph
𝒢 = 𝒢_S(X) with edges {x, s·x}, s ∈ S, has a Borel perfect matching.

Standing hypotheses **(R)**: ρ ∈ GL_n(Z), n ≥ 2, ρ^k = I with k ≥ 2 minimal, ρ has no eigenvalue 1, and det(I − ρ) is odd.

Companion matrices: for a monic f = x^n + c_{n−1}x^{n−1} + ⋯ + c₀ ∈ Z[x] with c₀ = ±1, comp(f) has comp(f)e_i = e_{i+1}
(i < n) and comp(f)e_n = −Σ_i c_{i−1}e_i; e₁ is a cyclic vector. The examples of the target are comp(Φ₅), comp(Φ₁₀),
comp(Φ₁₂) (n = 4), comp(Φ₇), comp(Φ₉) (n = 6), and block sums such as Φ₃ ⊕ Φ₆ (block-diagonal comp(Φ₃) ⊕ comp(Φ₆)).
For n = 2, comp(Φ₃) and comp(Φ₆) are GL₂(Z)-conjugate to the tricosm and hexacosm matrices of the sheet, and the
code uses the sheet's matrices themselves.

### 2.2 Lemma 2.1 (group facts) [proved]

Let ρ ∈ GL_n(Z) have finite order k ≥ 2.

(a) The characteristic polynomial of ρ is a product Π_i Φ_{m_i} of cyclotomic polynomials with m_i | k, and
det(I − ρ) = Π_i Φ_{m_i}(1), where Φ₁(1) = 0, Φ_{p^a}(1) = p for a prime p and a ≥ 1, and Φ_m(1) = 1 when m has at least two
distinct prime factors.

(b) H₁(Γ_ρ; Z) ≅ Z ⊕ Zⁿ/(ρ − I)Zⁿ. Moreover dim_{F₂} H₁(Γ_ρ; F₂) = 1 if and only if (R) holds. Under (R),
Zⁿ/(ρ − I)Zⁿ is finite of odd order |det(I − ρ)|, and χ is the only homomorphism of Γ_ρ onto Z/2.

(c) Under (R), no m_i is a power of 2 (m_i = 1 included). Hence every eigenvalue of ρ is a primitive m-th root of unity
with m ≥ 3 not a power of 2; ρ has no real eigenvalue; n is even. For U ∈ Zⁿ ∖ {0} and m ∈ Z, the vectors U and ρ^m U are
linearly independent unless ρ^m U = ±U; in particular U and ρU are always linearly independent.

(d) If ρ has no eigenvalue 1, then Σ_{j=0}^{k−1} ρ^j = 0. For a = (w,1), write a^j = (w_j, j) (j ∈ Z). Then
w_j = Σ_{i=0}^{j−1} ρ^i w for j ≥ 0, w_{p+q} = w_p + ρ^p w_q for all p, q ∈ Z, w_k = 0, a^k = t^k, and t^k is central.
For a = (w,−1), a⁻¹ = (−ρw, 1), so a^{−k} = t^k.

(e) (F1) For g = (y,m) and u ∈ Zⁿ: g(u,0) = (ρ^m u, 0)g; equivalently g⁻¹(u,0)g = (ρ^{−m}u, 0).

(f) Γ_ρ is torsion-free; Zⁿ × ⟨t^k⟩ ≅ Z^{n+1} is a normal subgroup of index k. So Γ_ρ is amenable, one-ended and of
polynomial growth of degree n + 1 (these are only used for orientation; the proofs use (a)–(e)).

*Proof.* (a) Since ρ^k = I, the minimal polynomial of ρ divides x^k − 1, which has simple roots; so all eigenvalues are k-th
roots of unity. The characteristic polynomial is monic in Z[x] and all its roots are roots of unity, so its irreducible
factors over Q are cyclotomic polynomials Φ_m (the minimal polynomial of a primitive m-th root of unity), with m | k.
det(I − ρ) is the characteristic polynomial at 1. The values Φ_m(1) are standard: x^m − 1 = Π_{d|m} Φ_d(x) gives
Π_{d|m, d>1} Φ_d(1) = m for m > 1, and induction on m gives Φ_{p^a}(1) = p and Φ_m(1) = 1 otherwise.

(b) The map Γ → Zⁿ/(ρ − I)Zⁿ × Z, (v,m) ↦ ([v], m), is a homomorphism because ρ^m w − w ∈ (ρ − I)Zⁿ. Its kernel is
{((ρ − I)x, 0) : x ∈ Zⁿ}, and each such element is a commutator: (x,0) t (x,0)⁻¹ t⁻¹ = ((I − ρ)x, 0). So the map is the
abelianisation. By universal coefficients, H₁(Γ; F₂) = H₁(Γ; Z) ⊗ F₂. If ρ has eigenvalue 1, the cokernel of ρ − I has
positive rank and the dimension is ≥ 2. If det(I − ρ) is non-zero and even, the cokernel is finite of even order
|det(ρ − I)|, so it maps onto Z/2 and the dimension is ≥ 2. Under (R) the cokernel has odd order, the dimension is 1, and
the only homomorphism onto Z/2 kills the cokernel and is reduction mod 2 on the Z-summand, i.e. χ.

(c) Under (R), det(I − ρ) ≠ 0 excludes m_i = 1, and oddness excludes m_i = 2^a, a ≥ 1, by (a). So every eigenvalue is a
primitive m-th root of unity with m ≥ 3, not real; non-real eigenvalues of a real matrix come in conjugate pairs, so n is
even. If U ≠ 0 and ρ^m U = cU with c ∈ R, then c is a real eigenvalue of ρ^m, hence a real root of unity, c = ±1. For m = 1
this is excluded, since ρ has no real eigenvalue.

(d) (ρ − I)Σ_{j<k}ρ^j = ρ^k − I = 0 and ρ − I is invertible over Q. The formula for w_j and the cocycle identity follow from
a^{p+q} = a^p a^q = (w_p + ρ^p w_q, p + q); w_k = (Σ_{j<k}ρ^j)w = 0; t^k(v,m) = (ρ^k v, m + k) = (v,m)t^k. The last
sentence: (w,−1)(−ρw,1) = (w − ρ^{−1}ρw, 0) = (0,0).

(e) (y,m)(u,0) = (y + ρ^m u, m) = (ρ^m u, 0)(y,m).

(f) If (v,m)^N = (0,0) with N ≥ 1, then Nm = 0, so m = 0 and Nv = 0, so v = 0. Zⁿ × ⟨t^k⟩ is the kernel of
(v,m) ↦ m mod k, and it is abelian because t^k is central. □

Exact checks of (a)–(d) for the 17 example matrices: `code_A/group_facts.py` (§8).

## §3 Imports

### 3.1 I1 (asymptotic separation index) [proved by import]

*CJMST Theorem 1.3 (= Theorem 6.4), verbatim:* "Let G be a countable group admitting a normal series where each quotient
of consecutive terms is a finite group, an increasing union of characteristic finite subgroups, or a torsion-free abelian
group with finite Q-rank, except the top quotient can be any group of uniform local polynomial volume-growth or the
lamplighter group Z₂ ≀ Z. If X is a standard Borel space and G ↷ X is a free Borel action, then
asdim_B(G ↷ X) = asdim(G) < ∞." (A second sentence, on continuous actions, is not used.)

*CJMST Theorem 4.8(a), verbatim:* "Let (X, ρ) be a Borel extended metric space with E_ρ countable. (a) If
asdim_B(X, ρ) < ∞ then asi(X, ρ) ≤ 1."

*CJMST Definition 3.2 with Lemma 3.1(2′):* asi(X, ρ) ≤ 1 means that for every r > 0 there are Borel sets U₀, U₁ covering X
such that F_r(U_i) is bounded, i.e. every class of the equivalence relation on U_i generated by pairs at distance ≤ r has
finite diameter.

*Hypotheses for Γ_ρ.* The normal series Γ_ρ ⊳ Zⁿ × {0} ⊳ 1 has quotients Zⁿ (torsion-free abelian of Q-rank n) and
Γ_ρ/Zⁿ ≅ Z (top quotient, of polynomial growth; it is also torsion-free abelian of Q-rank 1). Zⁿ × {0} is normal since it
is the kernel of h. So Theorem 1.3 applies to every free Borel action, and Theorem 4.8(a) gives asi ≤ 1 for the orbit
metric of the word metric of S, which is the graph distance of 𝒢_S (as in constructor D §3.3: a path of length L from z
ends at g·z with |g|_S ≤ L, and conversely). Classes of finite diameter are finite since 𝒢 is locally finite, and
replacing U₁ by U₁ ∖ U₀ keeps the property. Consequence used below: **for every N there is a Borel partition X = A ⊔ B such
that every component of 𝒢^{≤N}[A] and of 𝒢^{≤N}[B] is finite**, where 𝒢^{≤N} joins points at 𝒢-distance ≤ N.

(The plan's "Rejected" list says that I1 is not available beyond polynomial growth. That is inaccurate, since
Theorem 1.3 covers all polycyclic groups, but it does not matter here: Γ_ρ has polynomial growth, and the finite order of
ρ is needed anyway, for the bounded distances in (HQ)(a) below.)

### 3.2 Schreier graphs and the FIID reduction (constructor D §3.2, verified there; restated)

Let Γ ↷ X be a free Borel action and 𝒢 = 𝒢_S(X). For x ∈ X, φ_x(g) := g⁻¹·x is a graph isomorphism from Cay(Γ,S) onto
the orbit of x (φ_x(gs) = s⁻¹·φ_x(g), S = S⁻¹, and S generates Γ), and φ_{φ_x(k)} = φ_x ∘ L_k with L_k the left
multiplication by k, an automorphism of Cay(Γ,S). *FIID reduction:* with Ω = [0,1]^Γ, the shift (γ·ω)(g) = ω(γ⁻¹g), the
product measure μ and the free part Ω₀ (Borel, invariant, μ-conull as Γ is infinite), a Borel perfect matching M of
𝒢_S(Ω₀) gives Φ(ω) := {{g,g′} : {φ_ω(g), φ_ω(g′)} ∈ M}, a measurable Γ-equivariant map to perfect matchings of
Cay(Γ,S), i.e. an FIID perfect matching. So Borel-matchable implies an FIID perfect matching of Cay(Γ,S).

### 3.3 BKS Theorem 1.4 (used only in §7), verbatim

"Let Γ be a finitely generated group. • If Γ is isomorphic to Z ⋉ Δ for a finite normal subgroup Δ of odd order, then no
bipartite Cayley graph of Γ admits a factor of iid perfect matching a.s. • Else, if Γ is not isomorphic to Z ⋉ Δ for a
finite normal subgroup Δ of odd order, then every bipartite Cayley graph of Γ admits a factor of iid perfect matching a.s."

## §4 The switching lemma for groups of columns (Lemma TQ)

This section works for any finitely generated group Γ with a finite symmetric generating set S; the structure of Γ_ρ
enters only through I1. It is constructor D's Lemma T (D §4.1–4.4) with the pairs of columns replaced by finite groups of
columns, and with a switch edge replaced by a "gadget": a perfect matching of one hole per column of the group. The proof
follows D's line by line; every place where the pair structure was used is marked "(groups)".

### 4.1 Column systems with groups

**(H1)** a ∈ S has infinite order, and χ : Γ → Z/2 is a homomorphism with χ(a) = 1. *Columns* are the left cosets
κ = g⟨a⟩. For π ∈ Z/2 the *rung matching* R_π := {{g, ga} : χ(g) = π} is a perfect matching of Cay(Γ,S), since
χ(ga) = χ(g) + 1; on each column (a bi-infinite a-path) it restricts to one of the two perfect matchings of that path.

**(HQ)** There are a partition 𝒬 of the set Γ/⟨a⟩ of columns into finite sets, called *groups*; for every column κ a
base point x_κ ∈ κ, with *positions* y_κ(j) := x_κ a^j (j ∈ Z); and constants D ≥ 1, ℓ ≥ 1, such that for every Q ∈ 𝒬:
  (a) d(y_κ(j), y_{κ′}(j)) ≤ D for all κ, κ′ ∈ Q and all j ∈ Z;
  (b) for each π ∈ Z/2 and each set I of ℓ consecutive integers there is a *gadget of type π for Q in I*: positions
      s_κ ∈ I, one for each κ ∈ Q, with χ(y_κ(s_κ)) = π for every κ ∈ Q, together with a set of edges of Cay(Γ,S) that is
      a perfect matching of the set of *holes* {y_κ(s_κ) : κ ∈ Q}.

Lemma T of constructor D is the case in which every group has two columns (a gadget is then one switch edge y(s) ~ y′(s′)
with χ(y(s)) = χ(y′(s′)) = π). The positions s_κ of one gadget may differ from column to column ("skewed" gadgets).

Fix once and for all, for each Q ∈ 𝒬, each π and each interval I of ℓ consecutive integers, one gadget G(Q, π, I). This
is a choice inside the countable group Γ and involves no measurability.

*Transport.* For b ∈ X, φ_b (§3.2) maps columns onto the ⟨a⟩-orbits of the orbit of b, groups to groups, positions to
positions y_{κ,b}(j) := φ_b(x_κ a^j), and gadgets to sets of holes and edges of 𝒢. Consecutive positions are adjacent:
φ_b(x_κ a^{j+1}) = a⁻¹·φ_b(x_κ a^j). Since φ_b is a graph isomorphism onto the orbit, (HQ)(a) and (b) hold for the
transported structure with the same D and ℓ. For z = φ_b(g) put χ_b(z) := χ(g). Replacing b by b′ = φ_b(k) replaces χ_b by
χ_b + χ(k) (because φ_{b′} = φ_b ∘ L_k), so the relative parity χ(z) − χ(z′) of two points of one orbit is well defined.
The orbit has exactly two rung matchings, φ_b(R₀) and φ_b(R₁), and as a set {φ_b(R₀), φ_b(R₁)} does not depend on b
(φ_{b′}(R_π) = φ_b(R_{π+χ(k)})). For a rung matching P of the orbit write π_b(P) for the π with P = φ_b(R_π). Then on
every transported column the rungs of P are {y_{κ,b}(j), y_{κ,b}(j+1)} for the j with χ_b(y_{κ,b}(j)) = π_b(P).

### 4.2 Statement

**Lemma TQ** [proved]. Assume (H1) and (HQ) with constants D, ℓ. Put c := D, R := 4D + ℓ + 2, N := 2R + 2. Let Γ ↷ X be a
free Borel action and X = A ⊔ B a Borel partition such that all components of 𝒢^{≤N}[A] and of 𝒢^{≤N}[B] are finite.
Then 𝒢 = 𝒢_S(X) has a Borel perfect matching. Consequently, if every free Borel action of Γ has asi ≤ 1 (for Γ = Γ_ρ this
is I1), then S is Borel-matchable, and Cay(Γ,S) has an FIID perfect matching (§3.2).

### 4.3 Construction

Let δ(z) := d_𝒢(z, A) (a Borel function). An orbit contained in B would be an infinite connected subset of B (orbits are
infinite, the action being free), contradicting the finiteness of the components of 𝒢[B] ⊆ 𝒢^{≤N}[B]. So δ < ∞. Put
B_far := {δ > R} and Buf := {1 ≤ δ ≤ R} = B ∖ B_far, so X ∖ B_far = A ∪ Buf. Let 𝒦, ℒ, 𝒞 be the sets of components of
𝒢[X ∖ B_far], 𝒢[B] and 𝒢[Buf].

**Claim 1.** All members of 𝒦, ℒ, 𝒞 are finite.
*Proof* (D's, verbatim). For z with δ(z) ≤ R pick α(z) ∈ A with d(z, α(z)) = δ(z). If z ~ z′ both have δ ≤ R, then
d(α(z), α(z′)) ≤ 2R + 1 ≤ N. So all α(z), z in one K ∈ 𝒦, lie in one finite component Q of 𝒢^{≤N}[A], and K ⊆ B(Q, R) is
finite. Members of ℒ are finite because 𝒢 ⊆ 𝒢^{≤N}; members of 𝒞 are subsets of members of ℒ. □

**Claim 2.** Each C ∈ 𝒞 lies in a unique K(C) ∈ 𝒦 and a unique L(C) ∈ ℒ. Every z ∈ A adjacent to C lies in K(C), and every
z ∈ B_far adjacent to C lies in L(C).
*Proof* (D's). C is connected and C ⊆ (X ∖ B_far) ∩ B. A neighbour of C in A lies in X ∖ B_far, hence in the component of
C in 𝒢[X ∖ B_far]; a neighbour in B_far lies in B, hence in the component of C in 𝒢[B]. □

Fix a Borel linear order of X and let o_K, o_L, b_C be the least points of K ∈ 𝒦, L ∈ ℒ, C ∈ 𝒞 (Borel choices, the
components being finite). *Phases:* p_K := φ_{o_K}(R₀) and q_L := φ_{o_L}(R₀), each one of the two rung matchings of its
orbit. *Groups in C* (groups): transport 𝒬, the positions and the chosen gadgets G(·) by φ_{b_C}; below, y_κ(j) means
y_{κ,b_C}(j) and χ means χ_{b_C}. For a transported group Q put D_C(Q) := {j ∈ Z : y_κ(j) ∈ C for some κ ∈ Q}, a finite
set (C is finite and (κ, j) ↦ y_κ(j) is injective). Every z ∈ C is y_κ(j) for exactly one transported group Q, one κ ∈ Q
and one j, and then j ∈ D_C(Q).

*Labels* (groups). For j ∈ D_C(Q) let δ_min(j) and δ_max(j) be the minimum and the maximum of δ(y_κ(j)) over κ ∈ Q, and
label j by

  N if δ_min(j) ≤ c;  F if δ_max(j) ≥ R + 1 − c;  M otherwise (all δ(y_κ(j)), κ ∈ Q, lie in [c+1, R−c]).

**Claim 3.** For j ∈ D_C(Q):
 (a) j is not both N and F, and if j is N then j ± 1 is not F;
 (b) if j is M then y_κ(j) ∈ C for every κ ∈ Q;
 (c) if j is M then j ± 1 ∈ D_C(Q);
 (d) if j ∈ D_C(Q) and j + 1 ∉ D_C(Q) (or j − 1 ∉ D_C(Q)), then j is N or F.
*Proof.* By (HQ)(a), δ_max(j) − δ_min(j) ≤ D; δ changes by at most 1 along an edge, in particular from y_κ(j) to y_κ(j±1).
(a) If j is N, then δ_max(j) ≤ c + D and δ_max(j ± 1) ≤ c + D + 1, both < R + 1 − c because R ≥ 2c + D + 1.
(b) (groups) For κ, κ′ ∈ Q, every point of a geodesic from y_κ(j) to y_{κ′}(j), of length ≤ D, has
δ ∈ [c + 1 − D, R − c + D] = [1, R], hence lies in Buf. So all y_κ(j), κ ∈ Q, are connected inside Buf to the one that lies
in C, and all lie in C.
(c) If j is M, then for each κ the point y_κ(j ± 1) has δ ∈ [c, R − c + 1] ⊆ [1, R] and is adjacent to y_κ(j) ∈ C, so it
lies in C.
(d) Pick κ with y_κ(j) ∈ C; then y_κ(j+1) ∉ C. It is adjacent to C, so it is not in Buf; if it is in A, then
δ(y_κ(j)) = 1 ≤ c and j is N; if it is in B_far, then δ(y_κ(j)) ≥ R ≥ R + 1 − c and j is F. □

**Claim 4.** Let [α, β] ⊆ D_C(Q) be a maximal run of M-labels. Then α − 1, β + 1 ∈ D_C(Q) carry labels in {N, F}. If one of
them is N and the other is F, then β − α + 1 ≥ R − 2c − 2D = ℓ + 2.
*Proof.* The first sentence is Claim 3(c) with maximality. Say α − 1 is N and β + 1 is F, and fix any κ ∈ Q. Then
δ(y_κ(α−1)) ≤ δ_min(α−1) + D ≤ c + D and δ(y_κ(β+1)) ≥ δ_max(β+1) − D ≥ R + 1 − c − D. As δ is 1-Lipschitz along the
column κ, (β + 1) − (α − 1) ≥ R + 1 − 2c − 2D. The other orientation is symmetric. □

*Labels to phases.* Let p := p_{K(C)} and q := q_{L(C)}. On each maximal run J of consecutive integers in D_C(Q) (both
ends of J are N or F by Claim 3(d)) put λ(j) := p at N-labels and λ(j) := q at F-labels. For a maximal M-run [α, β] ⊆ J:

* If λ(α − 1) = λ(β + 1) (both N, both F, or p = q), every column κ ∈ Q gets this phase at all positions of [α, β].
* Otherwise ph_lo := λ(α − 1) and ph_hi := λ(β + 1) are the two rung matchings of the orbit (one of α − 1, β + 1 is N and
  the other F). Let π := π_{b_C}(ph_lo). By Claim 4, I := [α + 1, α + ℓ] ⊆ [α + 1, β − 1]. (groups) Take the transported
  gadget G(Q, π, I), with holes y_κ(s_κ), s_κ ∈ I, κ ∈ Q. On each column κ ∈ Q, assign ph_lo to the positions
  α, …, s_κ − 1 and ph_hi to the positions s_κ + 1, …, β; the point y_κ(s_κ) is a hole.

This defines, for each κ ∈ Q and each non-hole position j ∈ D_C(Q), an assigned phase λ_κ(j): λ(j) at N- and
F-positions, and the phase assigned above at M-positions.

**Rule (A).** z ∈ A is matched to its partner in p_K, where K ∋ z.
**Rule (Bfar).** z ∈ B_far is matched to its partner in q_L, where L ∋ z.
**Rule (Buf).** z ∈ C, z = y_κ(j) with κ in the transported group Q: if z is a hole, it is matched to its partner in the
gadget's matching; otherwise to its partner in the rung matching λ_κ(j).

### 4.4 Proof that the rules define a perfect matching

Every point gets exactly one prescribed partner, and every prescribed partner is a 𝒢-neighbour (rung partners are
a-neighbours; gadget edges are images of edges of Cay(Γ,S)). It remains to check symmetry.

1. *Holes.* (groups) All holes of a gadget lie in C by Claim 3(b), since s_κ ∈ I ⊆ [α+1, β−1] are M-positions. The
   gadget's edges form a perfect matching of its holes, so Rule (Buf) matches each hole to a hole that is matched back.
   Holes of different gadgets are different points (different groups, or disjoint M-runs of one group).
2. *Rungs next to a hole.* On κ, χ(y_κ(s_κ)) = π = π_{b_C}(ph_lo). So the ph_lo-rung below the hole is
   {y_κ(s_κ − 2), y_κ(s_κ − 1)}, and the ph_hi-rung above it is {y_κ(s_κ + 1), y_κ(s_κ + 2)}, because ph_hi has parity π + 1
   and χ(y_κ(s_κ + 1)) = π + 1. Neither contains the hole. The positions s_κ ± 1, s_κ ± 2 lie in [α − 1, β + 1], where the
   assigned phases are ph_lo below s_κ and ph_hi above s_κ.
3. *Rungs inside C.* Let z = y_κ(j) ∈ C be a non-hole and z′ = y_κ(j′), j′ = j ± 1, its partner in λ_κ(j). By item 2, z′
   is not a hole. If z′ ∈ C, then j′ ∈ D_C(Q) lies in the same run J, and λ_κ(j′) = λ_κ(j): two adjacent N/F-positions
   carry the same label by Claim 3(a), hence the same phase; an N/F-position and the adjacent end of an M-run carry the
   same phase by construction; and inside an M-run the phase changes only at the hole s_κ, which is neither j nor j′. So
   Rule (Buf) matches z′ back to z.
4. *Rungs from C to A.* If z′ ∈ A, then δ(z) = 1, so j is N and λ_κ(j) = p = p_{K(C)}. By Claim 2, z′ ∈ K(C), and Rule (A)
   matches z′ to its partner in p_{K(C)}, which is z.
5. *Rungs from C to B_far.* If z′ ∈ B_far, then δ(z) = R, so j is F and λ_κ(j) = q = q_{L(C)}. By Claim 2, z′ ∈ L(C), and
   Rule (Bfar) matches z′ back.
6. *Rungs from A.* The p_K-partner z′ of z ∈ A has δ(z′) ≤ 1. If z′ ∈ A, it lies in the same K (adjacent points of
   X ∖ B_far lie in one component), and the same phase matches it back. If z′ ∈ Buf, then z′ ∈ C for a component C with
   K(C) = K (Claim 2); the position of z′ is N (δ(z′) = 1), so z′ is not a hole and is matched by p_{K(C)} = p_K, back to z.
7. *Rungs from B_far.* The same argument: the q_L-partner of z ∈ B_far lies in B_far (same L), or in Buf with δ = R
   (position F, not a hole, phase q_{L(C)} = q_L). It is never in A, since δ(z′) ≥ R ≥ 2.

So the rules define a perfect matching M of 𝒢. Each rule is decided by a finite configuration that is Borel in z: the
components of z and of its neighbours, their least points, δ on them, and the finite data 𝒬, positions and G(·)
transported by φ_{b_C}. So M is Borel. With I1 and §3.2 this proves Lemma TQ. □

*Where the parity went.* A gadget changes the phase of all columns of a group at once, and its holes are matched among
themselves, so no hole is ever left over. A pair of columns (Lemma T) needs switch edges of both types between the same
two columns. A group of four columns can combine edges between different pairs of its columns: in Theorem 1 the gadgets
of one type use the edges κ₀–κ₁ and κ₂–κ₃, and the gadgets of the other type use κ₀–κ₂ and κ₁–κ₃. A group must serve
both orientations (N below and F above, and the reverse) with the same columns, because the labels, hence the runs, are
computed from the groups before the orientation of a run is known.

## §5 Theorems 1 and 2

### 5.1 Theorem 1 (targets (i) and (ii))

**Theorem 1** [proved]. Assume (R). Let S be a finite symmetric generating set of Γ_ρ that contains an element a with
h(a) = ±1 and an even element b ∉ ⟨a⟩. Then S is Borel-matchable, and Cay(Γ_ρ, S) has an FIID perfect matching.
In particular (target (i)), this holds if S contains an element a with h(a) = ±1 and a translation.

(i) is a special case of (ii): a translation (u,0), u ≠ 0, is even, and it is not in ⟨a⟩, because the only element of
⟨a⟩ with t-exponent 0 is the identity.

*Proof.* *Normalisation.* S is symmetric and ⟨a⁻¹⟩ = ⟨a⟩, so we may assume a = (w,1). Then a has infinite order and
χ(a) = 1: (H1) holds with χ = h mod 2. Write a^j = (w_j, j) as in Lemma 2.1(d).

*Columns.* For g = (y,m), the coset g⟨a⟩ contains exactly one element of t-exponent 0, namely ga^{−m}. So the columns are
κ_v := (v,0)⟨a⟩, v ∈ Zⁿ, each listed once. Base points x_{κ_v} := (v,0), positions y_v(j) := (v,0)a^j = (v + w_j, j), and
χ(y_v(j)) = j mod 2.

*The edge formula.* Let m′ := h(b), which is even, and define U ∈ Zⁿ by b = (U,0)a^{m′} (so U = u − w_{m′} if b = (u,m′)).
U ≠ 0, since otherwise b = a^{m′} ∈ ⟨a⟩. By Lemma 2.1(e), a^j(U,0) = (ρ^jU,0)a^j, hence for all v ∈ Zⁿ and j ∈ Z

  (E)  y_v(j)·b = (v,0)a^j(U,0)a^{m′} = (v + ρ^jU, 0)a^{j+m′} = y_{v+ρ^jU}(j + m′).

*Groups.* By Lemma 2.1(c), U and ρU are linearly independent, so Λ := ZU + ZρU is free abelian with basis U, ρU. Fix a
set Rep ⊂ Zⁿ of representatives of Zⁿ/Λ. Every v ∈ Zⁿ is uniquely v = r + αU + βρU with r ∈ Rep and α, β ∈ Z; call v a
*corner* if α and β are even. The groups are

  Q_c := {κ_c, κ_{c+U}, κ_{c+ρU}, κ_{c+U+ρU}},  c a corner.

They partition the set of columns: v = r + αU + βρU lies in Q_c for c = r + 2⌊α/2⌋U + 2⌊β/2⌋ρU and in no other group.

*(HQ)(a).* For κ_v, κ_{v′} in one group, Δ := v′ − v lies in Δ_set := {0, ±U, ±ρU, ±(U + ρU), ±(U − ρU)}, and
y_v(j)⁻¹y_{v′}(j) = a^{−j}(Δ,0)a^j = (ρ^{−j}Δ, 0) by Lemma 2.1(e). Since ρ^k = I, these elements lie in the finite set
F := {(ρ^iΔ, 0) : 0 ≤ i < k, Δ ∈ Δ_set}. With D := max(1, max_{f∈F} |f|_S) < ∞ (S generates Γ), d(y_v(j), y_{v′}(j)) ≤ D.

*(HQ)(b).* For a corner c and j ∈ Z define two gadgets on Q_c, using (E):

* G⁰_j, for j ≡ 0 (mod k), where ρ^j = I: holes y_c(j), y_{c+U}(j + m′), y_{c+ρU}(j), y_{c+ρU+U}(j + m′), matched by the
  b-edges y_c(j)·b = y_{c+U}(j + m′) and y_{c+ρU}(j)·b = y_{c+ρU+U}(j + m′).
* G¹_j, for j ≡ 1 (mod k), where ρ^j = ρ: holes y_c(j), y_{c+ρU}(j + m′), y_{c+U}(j), y_{c+U+ρU}(j + m′), matched by the
  b-edges y_c(j)·b = y_{c+ρU}(j + m′) and y_{c+U}(j)·b = y_{c+U+ρU}(j + m′).

In both, there is one hole on each column of Q_c, the two edges are edges of Cay(Γ,S) (b ∈ S) forming a perfect matching
of the four holes, and every hole has χ = j mod 2 because m′ is even. So G^ε_j is a gadget of type j mod 2, with
positions in {j, j + m′}. Let ℓ := k + 1 + |m′| and let I = [α₀, α₀ + ℓ − 1]. Put c₀ := α₀ if m′ ≥ 0 and
c₀ := α₀ + |m′| if m′ < 0; then {c₀, …, c₀ + k} and {c₀ + m′, …, c₀ + k + m′} are contained in I. Exactly one of the k
consecutive integers c₀, …, c₀ + k − 1 is ≡ 0 (mod k); call it j. Then j + 1 ≤ c₀ + k and j + 1 ≡ 1 (mod k) (k ≥ 2), so
G⁰_j and G¹_{j+1} have all their positions in I, and their types are j mod 2 and j + 1 mod 2. Both types occur in I.

Lemma TQ (with D, ℓ as above), I1 and §3.2 finish the proof. □

*Remarks.* (1) The hypothesis det(I − ρ) odd enters only through Lemma 2.1(c) (no real eigenvalue); with (R) it also
guarantees that χ is the only homomorphism onto Z/2, so that (4)(a) of the sheet does not apply. (2) The gadgets change the
columns in pairs κ_c–κ_{c+U}, κ_{c+ρU}–κ_{c+U+ρU} at heights in kZ, and in pairs κ_c–κ_{c+ρU}, κ_{c+U}–κ_{c+U+ρU} at heights
in 1 + kZ. These are the two offsets "e" and "ρ^{j₁}e" of the plan (with j₁ = 1), used on the same four columns at once.
(3) Exact checks of (E), of the gadgets (5808 gadgets for random a, b in all 17 example matrices), of the window ℓ and of
explicit paths realising D: `code_A/gadget_check.py` (§8).

### 5.2 Fallback cases and explicit constants

**Corollary 1a** [proved] (the analogue of (5)(a)). Assume (R) and let e ∈ Zⁿ ∖ {0} be a cyclic vector of ρ over Z, i.e.
the vectors ρ^i e (0 ≤ i < n) form a Z-basis of Zⁿ (for a companion matrix, e = e₁). Then S = {t^{±1}, e^{±1}} generates
Γ_ρ, and it is Borel-matchable. For comp(Φ₅) and comp(Φ₁₂), with e = e₁, the constants of Lemma TQ can be taken as
below.

*Proof.* ⟨t, (e,0)⟩ contains t^i(e,0)t^{−i} = (ρ^i e, 0), hence Zⁿ, hence Γ. Theorem 1 with a = t (w = 0, w_j = 0),
b = (e,0), m′ = 0, U = e. The columns are the vertical lines κ_v = {(v,j) : j ∈ Z}, y_v(j) = (v,j), and (E) reads
(v,j)·e = (v + ρ^j e, j). The groups are {κ_c, κ_{c+e}, κ_{c+ρe}, κ_{c+e+ρe}}, c a corner for Λ = Ze + Zρe. At heights
j ≡ 0 (mod k) the gadgets are the two horizontal edges (c,j)–(c+e,j) and (c+ρe,j)–(c+ρe+e,j); at heights j ≡ 1 (mod k)
they are (c,j)–(c+ρe,j) and (c+e,j)–(c+e+ρe,j). So ℓ = k + 1. For D: (ρ^iΔ, 0) = t^i(Δ,0)t^{−i}, and
(e,0) = e, (ρe,0) = t e t⁻¹, (e + ρe, 0) = e t e t⁻¹, (e − ρe, 0) = e t e⁻¹ t⁻¹ (and inverses for −Δ). As ρ^k = I,
i may be chosen with |i| ≤ ⌊k/2⌋. So D ≤ 2⌊k/2⌋ + 4. □

| ρ | k | D | ℓ | c = D | R = 4D + ℓ + 2 | N = 2R + 2 | do pairs {κ_v, κ_{v+e₁}} suffice (Lemma T)? |
|---|---|---|---|---|---|---|---|
| comp(Φ₅) | 5 | 8 | 6 | 8 | 40 | 82 | yes: J_{e₁} = 5Z contains odd numbers (switch edges at heights in 5Z, both parities) |
| comp(Φ₁₂) | 12 | 16 | 13 | 16 | 79 | 160 | no: J_{e₁} = 6Z ⊆ 2Z (Proposition P, §6); groups of four are needed |

(The table uses the bound D ≤ 2⌊k/2⌋ + 4; any larger D also works.)

### 5.3 Theorem 2 (an odd element and a translation)

**Theorem 2** [proved]. Assume (R). If S contains an odd element a and a translation b = (u,0), then S is
Borel-matchable, and Cay(Γ_ρ, S) has an FIID perfect matching. (This generalises Theorem B of constructor D, the first
clause of sheet item (5)(b).)

*Proof.* Replacing a by a⁻¹, let a = (w,m) with m ≥ 1 odd; (H1) holds with χ = h mod 2.

*Columns.* g⟨a⟩ contains exactly one element (x,r) with 0 ≤ r < m, since h(ga^j) = h(g) + jm. So the columns are
κ_{x,r} := (x,r)⟨a⟩, (x,r) ∈ Zⁿ × {0, …, m−1}, each listed once. Base points (x,r), positions y_{x,r}(j) := (x,r)a^j, and
χ(y_{x,r}(j)) = r + jm ≡ r + j (mod 2).

*Edge formula.* By Lemma 2.1(e), a^j(u,0) = (ρ^{jm}u,0)a^j and (x,r)(z,0) = (x + ρ^r z, r), so

  (E₂)  y_{x,r}(j)·b = y_{x + ρ^{r+jm}u, r}(j).

*Distances.* For two columns with the same r, y_{x,r}(j)⁻¹y_{x′,r}(j) = a^{−j}(ρ^{−r}(x′ − x), 0)a^j = (ρ^{−r−jm}(x′ − x), 0).
When x′ − x ranges over a finite set, these elements form a finite set (ρ^k = I); D is the maximum of their S-lengths.

By Lemma 2.1(c), either ρ^m u = εu with ε ∈ {1, −1} (case P), or u and ρ^m u are linearly independent (case Q).

*Case P.* Then ρ^{r+jm}u = ε^j d_r with d_r := ρ^r u ≠ 0. For each r let T_r ⊂ Zⁿ contain every second point of each line
x + Zd_r (e.g. T_r := Rep_r + 2Zd_r, Rep_r a set of representatives of Zⁿ/Zd_r). The groups are the pairs
{κ_{x,r}, κ_{x+d_r,r}}, x ∈ T_r. Here y_{x,r}(j)⁻¹y_{x+d_r,r}(j) = (ρ^{−jm}u, 0) = (ε^j u, 0) = b^{ε^j}, so D = 1. At every
position j, the points y_{x,r}(j) and y_{x+d_r,r}(j) are joined by a b-edge: by (E₂), y_{x,r}(j)·b = y_{x+d_r,r}(j) if
ε^j = 1, and y_{x+d_r,r}(j)·b = y_{x,r}(j) if ε^j = −1. This edge is a gadget of type r + j mod 2, so ℓ = 2.

*Case Q.* For each r, Δ₀ := ρ^r u and Δ₁ := ρ^{r+m}u are linearly independent. Group the columns with residue r by the
corners c of Λ_r := ZΔ₀ + ZΔ₁ as in Theorem 1: Q_{c,r} := {κ_{c,r}, κ_{c+Δ₀,r}, κ_{c+Δ₁,r}, κ_{c+Δ₀+Δ₁,r}}. By (E₂),
ρ^{r+jm}u equals Δ₀ for j ≡ 0 and Δ₁ for j ≡ 1 (mod k). Gadgets: for j ≡ 0, the b-edges y_{c,r}(j)–y_{c+Δ₀,r}(j) and
y_{c+Δ₁,r}(j)–y_{c+Δ₁+Δ₀,r}(j); for j ≡ 1, the b-edges y_{c,r}(j)–y_{c+Δ₁,r}(j) and y_{c+Δ₀,r}(j)–y_{c+Δ₀+Δ₁,r}(j). All
holes are at position j, of type r + j mod 2; so ℓ = k + 1.

Lemma TQ, I1 and §3.2 finish the proof. □

For n = 2 this recovers constructor D's Theorem B; for the hexacosm group and m = 3 (ρ³ = −I) one is in case P. For the
example matrices, `code_A/gadget_check.py` checks both cases (3495 gadgets) for h(a) ∈ {1, 3, 5, 7, 9, −3, −5} (§8).

## §6 Why pairs of columns do not suffice, and what happens to the plan's route

For a translation e, put J_e := {j ∈ Z : ρ^j e ∈ {e, −e}}, a subgroup of Z containing kZ.

**Proposition P** [proved]. Let ρ ∈ GL_n(Z) have finite order, e ∈ Zⁿ ∖ {0}, and suppose S = {t^{±1}, e^{±1}} generates
Γ_ρ. If J_e ⊆ 2Z, then any two distinct t-columns κ_v = {(v,j) : j ∈ Z} and κ_{v′} are joined only by edges between
points of equal height, and all these heights have the same parity. Consequently:
 (a) with a = t (up to inversion the only element of S with χ = 1, since e is even), no pairing of the columns
     satisfies (H2)(b) of constructor D's Lemma T: a pair has switch edges of at most one type;
 (b) for Φ = {R₀, R₁}, the two rung matchings of t, no transition system as required by (H2\*) of Lemma T\* exists.

*Proof.* Edges between distinct t-columns are the e^{±1}-edges (v,j) — (v ± ρ^j e, j), at equal heights. If κ_v and κ_{v′}
are joined at heights j and j′, then v′ − v = ερ^j e = ε′ρ^{j′}e with ε, ε′ ∈ {1, −1}, so ρ^{j−j′}e = ±e and
j − j′ ∈ J_e ⊆ 2Z. A switch edge at height j has type j mod 2, which gives (a). For (b): R₀ and R₁ differ on every
column, so Act(R₀,R₁) is the set of all columns and there are no bridge columns; a gadget without bridges for (M, M′) is
a switch edge y(s) ~ y′(s′) with s ≡ s′ ≡ π_κ(M) (mod 2), where π_κ(R₀) = 0 and π_κ(R₁) = 1 for the positions
y(j) = (v,j). (H2\*)(b) demands gadgets for both (R₀, R₁) and (R₁, R₀) between the two columns of every pair, i.e.
switch edges of both types, which (a) excludes. □

*When J_e ⊆ 2Z.* For ρ = comp(Φ_m) with 4 | m (m = 12, 20, 24, …), ρ^{m/2} = −I, and for e ≠ 0 the relation ρ^j e = ±e
forces ±1 to be an eigenvalue of ρ^j, i.e. j ∈ (m/2)Z. So J_e = (m/2)Z ⊆ 2Z for **every** e ≠ 0: for comp(Φ₁₂), no
generating set {t^{±1}, e^{±1}} can be handled by Lemma T with two rung phases. For m odd (J_e = mZ) and for m ≡ 2 (mod 4)
(J_e = (m/2)Z with m/2 odd) pairs work. For reducible ρ, J_e depends on e; for comp(Φ₃Φ₆) and e = e₁, J_{e₁} = 6Z. All
of this is checked exactly in `code_A/group_facts.py` (columns "J_{e1}" and "random e with odd J_e") and
`code_A/gadget_check.py` (last column), §8.

*The plan's route* [failed as stated]. Route (2) of NINTH_PASS_CANDIDATES §4 says: "use positions in kZ (offset e) for one
direction and positions in j₁ + kZ, j₁ of the other parity (offset ρ^{j₁}e), for the other; Lemma T\* allows a separate
transition system for each ordered pair, so no condition such as ρ^{k/2} = −I is needed". The first half is right: at
heights in kZ the e-edges join κ_v to κ_{v+e}, and at heights in 1 + kZ they join κ_v to κ_{v+ρe}. But these are
different partner columns, and Lemma T\* does not allow the pairing to depend on the direction of the phase change:
(H2\*)(b) asks each transition system, the one for (P,Q), to contain gadgets for both (P,Q) and (Q,P). This is not an
artefact of the formulation. In the proof, a buffer component C uses the one transition system selected by its two phases
p = p_{K(C)}, q = q_{L(C)}; the labels N/F/M are computed from the pairing; and a single pair of columns in C typically
has M-runs with N below and F above as well as M-runs with F below and N above (constructor D §6.4: "A fixed pair has
M-runs of both orientations"; the hostile audit of D counted 8,029 switches with N below and 8,029 with F below in its
torus runs of Lemma T). So both orientations must be served by the same pairing, and Proposition P shows this is
impossible for comp(Φ₁₂). The repair is to use both offsets on the same columns: the groups
{κ_v, κ_{v+e}, κ_{v+ρe}, κ_{v+e+ρe}} of Theorem 1 contain both partner relations, and Lemma TQ is the switching lemma
for such groups.

## §7 Target (iii): item (5)(c), and the generating sets left over

### 7.1 Corollary 3 ((5)(c) verbatim, and a strengthening)

**Corollary 3** [proved, by import of BKS Theorem 1.4]. Assume (R), and let H := ⟨S_odd⟩. If H is not cyclic, then
Cay(Γ_ρ, S) has an FIID perfect matching. In particular, (5)(c) holds verbatim for Γ_ρ: if the odd elements of S generate
a subgroup of finite index (for example, if every element of S is odd), Cay(Γ_ρ, S) has an FIID perfect matching.

*Proof.* S_odd ≠ ∅, because S generates Γ and χ ≠ 0 on Γ; S_odd is symmetric. χ restricted to H is a homomorphism equal to 1
on S_odd, so Cay(H, S_odd) is a bipartite Cayley graph of the finitely generated group H. By Lemma 2.1(f), H is
torsion-free, so H ≅ Z ⋉ Δ with Δ finite forces Δ = 1 and H ≅ Z. So if H is not cyclic, the second bullet of BKS
Theorem 1.4 (quoted in §3.3) gives an H-equivariant measurable map Φ_H, defined for almost every ω ∈ [0,1]^H, to perfect
matchings of Cay(H, S_odd). Induce it to Γ exactly as in constructor D's proof of Corollary C′: for ω ∈ [0,1]^Γ and a
left coset gH put ω_g(x) := ω(gx) (x ∈ H), and match gx with gx′ iff {x,x′} ∈ Φ_H(ω_g). Replacing g by gx₀ replaces ω_g by
the shift x₀⁻¹·ω_g, and equivariance of Φ_H shows that the matching of gH does not change; (γ·ω)_{γg} = ω_g gives
Γ-equivariance; the product measure restricted to a coset is the product measure on [0,1]^H, and there are countably
many cosets, so the map is defined almost everywhere. Its values are perfect matchings of Cay(Γ, S_odd), a spanning
subgraph of Cay(Γ,S). Finally, a subgroup of finite index contains a subgroup of finite index of Zⁿ × {0} ≅ Zⁿ, n ≥ 2,
so it is not cyclic. □ No Borel version is claimed.

*The strengthening also applies to n = 2.* In the tricosm and the hexacosm groups, S = {(e₁t³)^{±1}, (t³)^{±1}, (t⁴)^{±1}}
generates Γ (it contains t = t⁴t⁻³ and e₁ = (e₁t³)t⁻³), has no translation, no element of t-exponent ±1 or ±2, and
H = ⟨e₁t³, t³⟩ = ⟨e₁, t³⟩ has infinite index (its translations are Ze₁) but is not cyclic (it contains e₁ and t³, and a
cyclic group containing an element of t-exponent 0 other than 1 has no element of non-zero t-exponent). So this S lies in
the class of sheet item (5)(d) and is not covered by (5)(a)–(c) or by the t^{±2} and exponent-±2 statements of (5)(b);
Corollary 3 gives an FIID perfect matching. The same S works for every ρ for which e₁ is a cyclic vector.

### 7.2 Lemma 4 (what is left)

**Lemma 4** [proved]. Assume (R).
 (a) (the analogue of (5)(d), verbatim) S is covered neither by Theorem 2 (an odd element and a translation) nor by
     Theorem 1 (an element a with h(a) = ±1 and an even element outside ⟨a⟩) nor by (5)(c) verbatim (Corollary 3 with
     finite index) if and only if S contains no translation and no element of t-exponent ±1, and ⟨S_odd⟩ has infinite
     index.
 (b) S is covered by none of Theorem 1, Theorem 2 and Corollary 3 if and only if S contains no translation and no element
     of t-exponent ±1, and ⟨S_odd⟩ is infinite cyclic.
In particular, **every S that contains an element of t-exponent ±1 is covered**: by Theorem 1 (Borel), or else
⟨S_odd⟩ = Γ and Corollary 3 applies (FIID).

*Proof.* (1) S_odd ≠ ∅ (proof of Corollary 3). (2) If S contains a translation, Theorem 2 applies by (1). (3) If a ∈ S has
h(a) = ±1, then either some even b ∈ S lies outside ⟨a⟩ and Theorem 1 applies, or S_even ⊆ ⟨a⟩ ⊆ ⟨S_odd⟩; then ⟨S_odd⟩
contains S, so ⟨S_odd⟩ = Γ and Corollary 3 applies. (a) "If": with no translation, no element of exponent ±1 and
⟨S_odd⟩ of infinite index, none of the three hypotheses holds. "Only if": by (2), (3) and the definition of (5)(c). (b) The
same, with "finite index" replaced by "not cyclic"; ⟨S_odd⟩ ≠ 1 by (1), and it is torsion-free, so "cyclic" means
"infinite cyclic". □

Examples with |S| = 4 covered by nothing in this file are given in §7.3 (checked exactly).

### 7.3 Generating sets left over: examples

**Example 7.3(a)** [proved]. Assume (R) and let e be a cyclic vector of ρ over Z (for companion matrices, e = e₁). Then
S_e := {(et³)^{±1}, (et⁴)^{±1}}, where et^m := (e,0)t^m = (e,m), generates Γ_ρ, and it is covered by none of Theorem 1,
Theorem 2 and Corollary 3.

*Proof.* (et³)⁻¹(et⁴) = t⁻³e⁻¹et⁴ = t and (et³)t⁻³ = e, so ⟨S_e⟩ contains t and (e,0), hence Γ (proof of Corollary 1a).
The four elements have t-exponents ±3 and ±4: no translation, no element of exponent ±1, and S_odd = {(et³)^{±1}}
generates an infinite cyclic group. By Lemma 4(b), S_e is covered by none of the three results. □

S_e also contains no element of t-exponent ±2, so for n = 2 it lies outside the t^{±2} and exponent-±2 clauses of (5)(b) as
well; for the tricosm and hexacosm groups it is an example of the class of (5)(d). For comp(Φ₅), comp(Φ₁₀), comp(Φ₁₂),
comp(Φ₇), comp(Φ₉) and the other companion matrices in `code_A/common.py`, e₁ is a cyclic vector (checked in
`group_facts.py`, column "e1 cyclic over Z"), so S_{e₁} is an uncovered example with |S| = 4 for each of them. Other
4-element examples found by `code_A/coverage.py` (exact index computation): {(t³)^{±1}, (e₁t⁴)^{±1}} for comp(Φ₅),
comp(Φ₁₀), comp(Φ₇), comp(Φ₁₄), comp(Φ₁₈), comp(Φ₂₀); {(e₁t³)^{±1}, (t⁴)^{±1}} for the tricosm group (the example of (5)(d)),
comp(Φ₅), comp(Φ₇), comp(Φ₉), comp(Φ₁₅), comp(Φ₂₄). The set {(e₁t³)^{±1}, (t⁴)^{±1}} does *not* generate the group for the
hexacosm group, comp(Φ₁₀), comp(Φ₁₂), comp(Φ₁₄), comp(Φ₁₈), comp(Φ₃Φ₆) and comp(Φ₂₀) (indices 3, 5, 9, 7, 3, 3 and 25). Hand
check of one index: with c = e₁t³ and d = t⁴, g₁ := dc⁻¹ = t⁴t⁻³e₁⁻¹ = (−ρe₁, 1); writing c = (ℓ_c,0)g₁³ and d = (ℓ_d,0)g₁⁴
gives ℓ_c = (1 + ρ + ρ² + ρ³)e₁ and ℓ_d = ρℓ_c, so ⟨c, d⟩ = (Z[ρ]ℓ_c × {0})⟨g₁⟩ (as in the proof of Lemma 7.3(b)) and the
index of ⟨c, d⟩ in Γ is [Zⁿ : Z[ρ]ℓ_c]. For comp(Φ₁₂), Z[ρ]e₁ = Zⁿ ≅ Z[ζ₁₂] and the index is
|N(1 + ζ + ζ² + ζ³)| = |N(ζ⁴ − 1)|/|N(ζ − 1)| = 9/1 = 9, which the script reproduces as a cross-check.

**Lemma 7.3(b)** [proved]. If Zⁿ is not a cyclic Z[ρ]-module, then Γ_ρ is not generated by two elements; so every
generating set of Γ_ρ has at least six elements (three up to inversion, 1 ∉ S). This holds for the block sums
Φ₃ ⊕ Φ₆, Φ₃ ⊕ Φ₁₂ and Φ₃ ⊕ Φ₃.

*Proof.* Let Γ = ⟨c, d⟩. Since h(Γ) = Z, gcd(h(c), h(d)) = 1, and Nielsen moves (replacing one generator by its product
with the other or with the other's inverse, which does not change the generated group) run the Euclidean algorithm on
(h(c), h(d)) and give Γ = ⟨g₁, z⟩ with h(g₁) = 1 and h(z) = 0, z = (ℓ,0). Conjugation by g₁ acts on Zⁿ × {0} as ρ
(Lemma 2.1(e)), so the subgroup M generated by the g₁^i z g₁^{−i} = (ρ^iℓ, 0), i ∈ Z, is Z[ρ]ℓ × {0}. It is normalised by g₁
and by z, so ⟨g₁, z⟩ = M⟨g₁⟩, and the elements of M⟨g₁⟩ with h = 0 are the elements of M (g₁^j has h = j). Hence
Zⁿ = Z[ρ]ℓ, a cyclic module. For the three block sums, reduce modulo the ideal (2, ρ² + ρ + 1) of Z[ρ]: since Φ₆ ≡ Φ₃ and
Φ₁₂ ≡ Φ₃² (mod 2), the quotient of Zⁿ is F₄ ⊕ F₄ over F₄ = F₂[x]/(x² + x + 1) in all three cases, which needs two
generators; a cyclic Z[ρ]-module would have a cyclic quotient. □

**Example 7.3(c)** [proved]. For ρ = Φ₃ ⊕ Φ₆, Φ₃ ⊕ Φ₁₂ and Φ₃ ⊕ Φ₃ (block-diagonal companion blocks, the Φ₃ block first;
e₃ is the first basis vector of the second block), S := {(e₁t³)^{±1}, (t⁴)^{±1}, (e₃t⁴)^{±1}} generates Γ_ρ and is covered
by none of Theorem 1, Theorem 2 and Corollary 3.

*Proof.* ⟨S⟩ contains (e₃t⁴)(t⁴)⁻¹ = e₃ and x := (e₁t³)(t⁴)⁻¹ = (e₁, −1). Then x³ = ((1 + ρ⁻¹ + ρ⁻²)e₁, −3) = (0, −3) = t⁻³,
because e₁ lies in the Φ₃ block, where 1 + ρ + ρ² = 0 (and ρ⁻¹ = ρ² there). With t⁴ this gives t, then e₁ = (e₁t³)t⁻³. The
Z[ρ]-module generated by e₁ and e₃ is Zⁿ (each is a cyclic vector of its companion block), so ⟨S⟩ = Γ. The t-exponents are
±3, ±4, ±4, and S_odd = {(e₁t³)^{±1}}. □ (`code_A/coverage.py` confirms the three generation claims by exact index
computation and finds no cyclic vector among 300 random vectors for each of the three block sums.)

For Φ₅ ⊕ Φ₃, where e₁ is not cyclic but Z⁶ is a cyclic module (Res(Φ₅, Φ₃) = ±1), the script finds the 4-element example
{(e₅t³)^{±1}, (e₁t⁴)^{±1}}.

## §8 Exact computer checks [numerical; evidence only]

The proofs above do not use these scripts. All arithmetic is exact (Python integers; sympy only for characteristic
polynomials, real roots and Smith normal forms). Each script was run with `nice -n 10` on one core and exits with status 0
exactly when every check passes (with the argument `break`: exactly when the negative control is caught). Outputs are in
`code_A/logs/`. The 17 example matrices (`code_A/common.py`) are: the tricosm and hexacosm matrices of the sheet;
comp(Φ_m) for m = 5, 10, 12 (n = 4), 7, 9, 14, 18 (n = 6), 15, 20, 24 (n = 8); comp(Φ₃Φ₆); and the block sums Φ₃ ⊕ Φ₆,
Φ₃ ⊕ Φ₃, Φ₃ ⊕ Φ₁₂, Φ₅ ⊕ Φ₃ (n = 4, 4, 6, 6). All satisfy (R).

| script | checks | result |
|---|---|---|
| `group_facts.py` | F0: det ρ = ±1, the order k, the characteristic polynomial equals the stated product of cyclotomic polynomials; F1: det(I − ρ) odd, no real eigenvalue, Smith normal form of ρ − I with product \|det(I − ρ)\|, ρ − I invertible mod 2; F2: Σ_{j<k} ρ^j = 0; F3: a^k = t^{±k} for random a = (w, ±1), t^k central; F4: group law, inverses, (F1) and a^j(U,0) = (ρ^jU,0)a^j for random data; F5: ρ^{k/2} = −I?, J_{e₁}, and how many of 40 random e have an odd element in J_e; F6: U, ρU independent for 200 random U; F7: eigenvalues ±1 of ρ^m, m odd; F8: e₁ cyclic over Z | all 17 pass. J_e has no odd element for e = e₁ exactly for comp(Φ₁₂), comp(Φ₃Φ₆), comp(Φ₂₀), comp(Φ₂₄), and for 0 of 40 random e for comp(Φ₁₂), comp(Φ₂₀), comp(Φ₂₄), Φ₃ ⊕ Φ₁₂ (1/40 for Φ₃ ⊕ Φ₆, 5/40 for comp(Φ₃Φ₆), 40/40 for the others). e₁ is cyclic for all matrices except the four block sums |
| `gadget_check.py` | for random a = (w,1), b = (u,m′), m′ ∈ {−6, −4, …, 6} (Theorem 1) and a = (w,m), m ∈ {1, 3, 5, 7, 9, −3, −5}, b a random translation (Theorem 2), at several base columns and levels: (E) every gadget edge is an edge of Cay(Γ, {a^{±1}, b^{±1}}); (H) one hole per column, all holes of the stated type, edges a perfect matching of the holes; (W) both types in every window of ℓ positions; (D) explicit connecting words between the columns of a group; (P) the one-parity obstruction for pairs with S = {t^{±1}, e₁^{±1}} | 5808 gadgets (Theorem 1) and 3495 (Theorem 2), 0 failures. The obstruction (P) holds exactly for comp(Φ₁₂), comp(Φ₃Φ₆), comp(Φ₂₀), comp(Φ₂₄). Negative control (`break`: types mislabelled): 9618 of 9618 gadgets flagged |
| `coverage.py` | exact generation index [Γ : ⟨S⟩] via ⟨S⟩ = (L′ × {0})⟨g₁⟩ (§7.3); the examples of §7.3 | cross-check index 9 reproduced; all statements of §7.3 confirmed; 0 failures |
| `torus_TQ.py` | the whole construction of Lemma TQ with the groups and gadgets of Theorem 1, on finite quotients (below) | 30 instances, 3,883,008 vertices, 0 failures; negative control: 25,600 failures |

*The torus test.* G := Γ_ρ/N with N := 4Zⁿ × ⟨t^H⟩, 2k | H, is a finite quotient (N is normal: 4Zⁿ is ρ-invariant and t^H is
central), and Cay(G, S) is the finite graph on which the construction is run: δ is the distance to a set A (a slab of
height 12 over every column, with 4% of the columns removed (pits) and 12% raised by up to 29 (bumps), and three short
vertical islands half-way up), B_far = {δ > R}, components K, L, C by breadth-first search, least points by a random
priority (a linear order; the construction allows any), phases p_K, q_L, then the labels, runs, M-runs, gadgets and
Rules (A), (Bfar), (Buf) exactly as in §4.3, with groups transported by the least point of each buffer component. The
column system of Theorem 1 is invariant under left multiplication by N (a^H = t^H, the grouping depends on v mod 2 only,
and gadget types depend on positions mod 2k), so everything is well defined on G. Checks: the transported group points
at one position are within distance D (sampled); run ends are N or F (Claim 3(d)); M-runs between N and F have length
≥ ℓ + 2 (Claim 4); holes lie in C; gadget edges are edges; and finally every vertex's partner is a neighbour that is
matched back. Instances: comp(Φ₁₂) with S = {t^{±1}, e₁^{±1}} (D = 16, ℓ = 13, R = 79), with the skewed
S = {t^{±1}, (e₁t²)^{±1}} (m′ = 2, D = 18, ℓ = 15, R = 89), and with a = e₂t ≠ t, b = e₁ (D = 16); comp(Φ₅) with
{t^{±1}, e₁^{±1}} (D = 8, ℓ = 6, R = 40); comp(Φ₃Φ₆) with {t^{±1}, e₁^{±1}} (D = 10, ℓ = 7, R = 49); three random sets A each,
with random least points and with *forced* least points (the least point of the K containing a chosen point of A and the
least point of the L containing a chosen point of B_far have different parities, which makes the main buffer component
phase-changing). Totals: 556 buffer components, 274 phase-changing; 4,224 phase switches, 2,112 with N below and 2,112
with F below; 2,161 gadgets G⁰ and 2,063 gadgets G¹; 512 skewed gadgets; 0 failures. Negative control (`break`: the gadget of
the wrong type is used): 25,600 failures over 3,200 switches.

*A harness condition, and a failed first run.* On G a column is a cycle of length H. If some column avoids B_far, a group
can meet one buffer component at every position and cannot be unrolled to an interval of Z; in Γ this cannot happen (runs
are finite by Claim 1). A first run with H = 360, 432, 200, 240 (instead of 480, 888, 320, 360) had 30 such groups, whose
45,699 points were left unassigned (45,744 vertices without a symmetric partner, the other 45 being neighbours of those
points). It had no failure of any other kind, but it also exercised no phase switch: with one large buffer component C, the
least points of K(C) and L(C) usually coincide (both are the least point of C when C contains the least point of K(C) ∪
L(C)), so p = q. Hence the forced mode. The script now asserts that B_far meets every column.

The test is evidence for the combinatorics of §4.3–§4.4 (labels, runs, gadget types, the parity bookkeeping at the holes,
symmetry of the matching), not for I1 or for measurability, and G is a finite quotient, not a free action.

## §9 Novelty check

*Searches* (this pass, 2026-12-21, between 6:45 and 7:20 AM PST; raw outputs in /tmp only):

1. arXiv API (export.arxiv.org, newest first), with the number of hits: all:"perfect matching" AND all:Cayley (20);
   all:"perfect matchings" AND all:Borel AND all:group (6); all:"factor of iid" AND all:matching (3); all:matching AND
   all:"asymptotic separation index" (1); all:"perfect matching" AND all:amenable (14); all:"perfect matching" AND
   (all:Bieberbach OR all:crystallographic OR all:polycyclic OR all:"virtually abelian") (1); all:"perfect matching" AND
   all:"semidirect product" (0); all:"perfect matchings" AND all:"polynomial growth" (2); all:"factor of iid" AND
   all:"perfect matching" (3); all:"measurable perfect matching" (8); all:"Borel perfect matching" (6); all:tricosm OR
   all:hexacosm (0); all:"mapping torus" AND all:matching (1); all:"Schreier graph" AND all:"perfect matching" (4). All
   titles were read, and the abstracts of the relevant ones.
2. OpenAlex, works citing: Bowen–Kun–Sabok (W3171062915, 26 citers, the newest dated 2026-11-23); Weilacher, arXiv
   2104.14646 (W4401497195, 20 citers, newest 2026-12-07); Conley–Jackson–Marks–Seward–Tucker-Drob (W3087210302, 79 citers,
   newest 2026-12-18). Titles read, abstracts of the relevant ones.
3. Three web searches: FIID perfect matchings of non-bipartite Cayley graphs of crystallographic (Bieberbach) groups;
   Borel perfect matchings of Schreier graphs of polycyclic groups and the asymptotic separation index; the status of
   Question 1.5 of Bowen–Kun–Sabok.

*Findings.* Nothing found treats perfect matchings of non-bipartite Cayley graphs of non-abelian one-ended amenable
groups beyond the sources already on the sheet. The closest works, none of which settles the targets: Weilacher,
arXiv 2104.14646, Theorem 1 (Borel edge colourings with |S| + 1 colours for groups of polynomial growth without
generators of odd order; a Vizing-type bound, which gives no perfect matching; constructor D §2) and Theorem 2 (abelian
groups); Gao–Jackson–Krohne–Seward, arXiv 2401.13866 (Borel perfect matchings for Zⁿ); Murray, arXiv 2501.07352
(fractional perfect matchings); Bernshteyn–Bowen–Weilacher, arXiv 2606.11558 (measurable matchings in unbalanced graphs);
arXiv 2612.10338 (Borel edge colourings of two-ended Schreier graphs); the Borel and measurable Vizing theorems among the
citers of Weilacher (|S| + 1 colours, no perfect matching); arXiv 2608.15422 (Borel graphs generated by commuting
functions). One web-search summary stated that the amenable case of Question 1.5 "was subsequently proved", citing a
Fields Institute talk page. The talk is titled "Applications of perfect matchings in hyperfinite bipartite graphings"
and is about bipartite graphings, and no paper with such a result turned up in the arXiv and OpenAlex searches. The
statement is unsupported and is not used.

*Verdicts.*

* Lemma TQ, Theorems 1 and 2, Corollary 1a, for n ≥ 4 (comp(Φ₅), comp(Φ₁₀), comp(Φ₁₂), comp(Φ₇), comp(Φ₉), Φ₃ ⊕ Φ₆, …):
  **NEW AS FAR AS WE CAN TELL.** For n = 2 the statements of Theorems 1, 2 and Corollary 1a are sheet items (5)(a) and the
  first two clauses of (5)(b) (constructor D); the proof here differs where D used ρ³ = ±I. Lemma TQ is a variant of D's
  Lemma T (which follows the scheme of Weilacher's §4.2), with groups of columns and gadgets in place of pairs and
  switch edges.
* Proposition P and the failure of the plan's route: **NEW AS FAR AS WE CAN TELL** (elementary; it concerns this
  project's lemmas).
* Corollary 3: **KNOWN in substance**, a direct consequence of Bowen–Kun–Sabok Theorem 1.4, like (5)(c). The form
  "⟨S_odd⟩ not cyclic" (rather than "of finite index") and its n = 2 example are immediate from their statement and the
  torsion-freeness of Γ_ρ; we did not find them stated.
* Lemma 4, Lemma 7.3(b) and the examples of §7.3: elementary (Lemma 7.3(b) is a standard Nielsen-move argument).

## §10 Steps an auditor should attack hardest

1. *Claim 3(b), group version (§4.3).* At an M-position all points of the group lie in the same buffer component C. This
   uses c = D and geodesics of length ≤ D between the group's points; check that every point of such a geodesic has
   δ ∈ [c + 1 − D, R − c + D] = [1, R], hence lies in Buf. Without this, a gadget could have holes outside C.
2. *Holes and rungs with skewed gadgets (§4.4, items 1–3).* The hole positions s_κ of one gadget differ from column to
   column (by m′ in Theorem 1), and each column switches phase at its own s_κ. Check that the ph_lo-rung below and the
   ph_hi-rung above every hole lie in [α − 1, β + 1] and avoid the hole, and that the labels, computed per group, give
   every column of the group the same phase at both ends of an M-run.
3. *The types of the gadgets (§5.1).* All four holes of G⁰_j and G¹_j have χ = j mod 2 because m′ is even; both types
   occur in every window of ℓ = k + 1 + |m′| positions, including m′ < 0 (the choice of c₀). Theorem 2, case P: the b-edge
   at position j may point either way (ε^j), and both holes have type r + j.
4. *Where det(I − ρ) odd is used.* Only in Lemma 2.1(c): U and ρU are independent for every U ≠ 0 because ρ has no real
   eigenvalue. Check the cyclotomic bookkeeping (Φ_{2^a}(1) = 2 for a ≥ 1, Φ₁(1) = 0) and the real-eigenvalue argument.
5. *Transport and relative parity (§4.1, §4.3).* The type of the gadget used in C is π = π_{b_C}(ph_lo), computed relative
   to the base point b_C that also transports the gadget. An off-by-one in this parity is exactly what both negative
   controls simulate, and it breaks the matching.
6. *The plan's route (§6).* We claim only that route (2) fails as stated: Lemma T\*'s (H2\*)(b) asks one transition system
   to serve both orders of a pair of phases, and one buffer component does need both orientations with the same pairing.
   Check constructor D's exact statement of (H2\*) and whether an orientation-dependent pairing could be made to work
   (the labels are computed from the pairing, so the orientation is not known when the pairing is chosen).
7. *Corollary 3 (§7.1).* The use of Bowen–Kun–Sabok Theorem 1.4 for H = ⟨S_odd⟩ of infinite index (coset lift as in D's
   Corollary C′), and "H torsion-free, so H ≅ Z ⋉ Δ with Δ finite only if H ≅ Z". FIID only; no Borel statement.
8. *I1 (§3.1).* The hypotheses of CJMST Theorem 1.3 for Γ_ρ (the normal series with Zⁿ and top quotient Z), and the passage
   from Theorem 4.8(a) to the partition X = A ⊔ B with finite components of 𝒢^{≤N}[A] and 𝒢^{≤N}[B].
9. *Lemma 4 and §7.3.* That the uncovered class is described correctly, and the generation claims (hand proofs are given
   for S_e and for the block sums; the other indices are computed by `coverage.py`).

## §11 Proposed text for the N196 sheet

New item (to be numbered (N)), for the list "Our progress", after item (5):

```latex
\item[(N)] \emph{Finite-order mapping tori with $\det(I-\rho)$ odd.} Let $\rho\in\mathrm{GL}_n(\Z)$, $n\ge2$, have finite
order $k\ge2$, no eigenvalue $1$ and $\det(I-\rho)$ odd, and let $\Gamma=\Z^n\rtimes_\rho\Z$, with $t$, $h$, odd and even
elements, translations and Borel-matchability as in (5). For $\rho$ of finite order these are exactly the groups
$\Z^n\rtimes_\rho\Z$ with $\dim_{\mathbb{F}_2}H_1(\Gamma;\mathbb{F}_2)=1$, which (4)(a) leaves open. Examples: the
companion matrices of $\Phi_5$, $\Phi_{10}$, $\Phi_{12}$ ($n=4$) and of $\Phi_7$, $\Phi_9$ ($n=6$), block sums such as
$\Phi_3\oplus\Phi_6$, and for $n=2$ the tricosm and hexacosm groups of (5).
(a) $S$ is Borel-matchable if it contains an element $a$ with $h(a)=\pm1$ and an even element outside $\langle a\rangle$
(for instance a translation), or an odd element and a translation. In particular $\{t^{\pm1},e^{\pm1}\}$ is
Borel-matchable whenever $e$ is a cyclic vector of $\rho$ (for a companion matrix, $e=e_1$).
(b) If the odd elements of $S$ generate a subgroup that is not cyclic (for example, one of finite index), then
$\mathrm{Cay}(\Gamma,S)$ has an FIID perfect matching. For $n=2$ this extends (5)(c): it covers, for instance,
$\{(e_1t^3)^{\pm1},(t^3)^{\pm1},(t^4)^{\pm1}\}$ in the tricosm and hexacosm groups, a generating set of the class of (5)(d).
(c) A generating set is covered by neither (a) nor (b) if and only if it contains no translation and no element of
$t$-exponent $\pm1$, and its odd elements generate an infinite cyclic subgroup. Examples: $\{(et^3)^{\pm1},(et^4)^{\pm1}\}$
for every cyclic vector $e$ of $\rho$. If $\Z^n$ is not a cyclic $\Z[\rho]$-module (for instance for $\Phi_3\oplus\Phi_6$),
$\Gamma$ is not generated by two elements; for $\Phi_3\oplus\Phi_6$ (companion blocks in this order, $e_3$ the first basis
vector of the second block), $\{(e_1t^3)^{\pm1},(t^4)^{\pm1},(e_3t^4)^{\pm1}\}$ is such a set.
```

Addition to "Proof in brief":

```latex
(N): as in (5), with one change. Let $a\in S$ with $h(a)=1$ and let $b\in S$ be even, $b=(U,0)a^{h(b)}$; then
$(v,0)a^j\cdot b=(v+\rho^jU,0)a^{j+h(b)}$. Since $\rho$ has no real eigenvalue, $U$ and $\rho U$ are linearly independent,
and the cosets $(v,0)\langle a\rangle$ are taken in groups of four, $v\in c+\{0,U,\rho U,U+\rho U\}$. At positions in $k\Z$
two $b$-edges match the four cosets of a group in two pairs, and at positions in $1+k\Z$ in the two other pairs; these
two gadgets have opposite parities, and each switches the phase of all four cosets at once, so that the gluing of (5)
goes through. Pairs of cosets alone do not suffice: for the companion matrix of $\Phi_{12}$ and $S=\{t^{\pm1},e^{\pm1}\}$,
for every $e$, all edges between two cosets of $\langle t\rangle$ lie at heights of one parity. An odd element and a
translation are handled in the same way, with groups of two or four cosets. (b) is \cite[Theorem~1.4]{BKS} for the
subgroup generated by the odd elements, with the coset lift; since $\Gamma$ is torsion-free, that subgroup is of the form
$\Z\ltimes\Delta$ with $\Delta$ finite only if it is cyclic.
```

Addition to "Credit":

```latex
In (N), (a) is new as far as we can tell for $n\ge4$ (searches of December 2026: arXiv keyword searches, the works citing
\cite{BKS}, \cite{Wei} and \cite{CJMST}); for $n=2$ it is (5)(a) and the first two clauses of (5)(b). (b) is a direct
consequence of \cite[Theorem~1.4]{BKS}.
```

Change to "Still open": replace "the generating sets of the tricosm and hexacosm groups in (5)(d)" by "the generating sets
of the tricosm and hexacosm groups in (5)(d) that (N)(b) does not cover, and those of (N)(c); for $n\ge4$ the analogues of
the $t^{\pm2}$ and exponent-$\pm2$ statements of (5)(b) are also open". Audit record: "item (N): constructor A of
`targets/fiid-mapping-tori/` (audits to be added)".
