# Blind reconstruction C — target `fiid-matchings` (problem N196)

Curated by Paata Ivanisvili

Level 1 (statements only). Brief: `targets/fiid-matchings/blind_statements_C.md`.
Read: the brief, `targets/ROLES.md`, `problems/N196-*/problem.tex`, and published literature downloaded to /tmp
(Bowen–Kun–Sabok arXiv:2106.01988v2 [BKS], Lyons–Nazarov arXiv:0911.0092 [LN], Csóka–Lippner arXiv:1211.2374 [CL],
Weilacher arXiv:2104.14646v2 [Wei], Conway–Rossetti arXiv:math/0311476 [CR]).
Not read: any other file in `targets/fiid-matchings/` (no constructor, audit or other blind file, no other code folder).
Code: `targets/fiid-matchings/code_blind_C/` only.

Started: Sun Dec 20 11:05 PM PST 2026.

## Status log
- 23:05 PST: file created.
- 23:20 PST: exact homology computations done (`code_blind_C/cryst.py`, output `cryst_output.txt`); V1, V2, V6 written.
- 23:26 PST: finite sanity checks (`code_blind_C/finite_checks.py`, output `finite_checks_output.txt`); V3, V4, V5 written.
- 23:33 PST: V7, V8, V9, V10, summary of verdicts, literature summary and computation list written; [BKS] definitions
  and [CR, Table 6] re-checked against the papers. Reconstruction complete.

---

## 0. Conventions, standing tools and external results

Throughout, Γ is a finitely generated group, S a finite symmetric generating set, 1 ∉ S, and Cay(Γ,S) has edges
{x, xs}. Γ acts on Cay(Γ,S) by left multiplication. Labels ω = (ω_x)_{x∈Γ} are i.i.d. uniform on [0,1]; Γ acts on
X = [0,1]^Γ by (γ·ω)_x = ω_{γ^{-1}x}. A Γ-FIID object is a measurable map ω ↦ M(ω) with M(γ·ω) = γ M(ω).
X₀ ⊂ X denotes the Γ-invariant conull set of label configurations with pairwise distinct labels; Γ acts freely on X₀.

**Dictionary (graphings).** For ω ∈ X₀ the map ι_ω(x) = x^{-1}·ω is a graph isomorphism from Cay(Γ,S) onto the
component of ω in the Schreier graph 𝒢_S on X₀ (ω ~ s·ω, s ∈ S), because ι_ω(xs) = s^{-1}·ι_ω(x). An equivariant
measurable edge set ω ↦ M(ω) corresponds to the Borel edge set {ι_ω(e) : e ∈ M(ω)} of 𝒢_S and conversely; M(ω) is a.s. a
perfect matching iff the corresponding edge set is a perfect matching on an invariant conull set (the set of bad points
is null and its Γ-saturation is a countable union of null sets). This is the equivalence stated in [BKS, §2]: "a Cayley
graph of Γ admits a factor of iid perfect matching if and only if there exists a measurable a.e. perfect matching of the
corresponding Schreier graphing on the Bernoulli shift."

### 0.1 External results used (exact statements)

- **[BKS, Theorem 1.4].** "Let Γ be a finitely generated group. • If Γ is isomorphic to Z ⋉ ∆ for a finite normal
  subgroup ∆ of odd order, then no bipartite Cayley graph of Γ admits a factor of iid perfect matching a.s. • Else, if Γ
  is not isomorphic to Z ⋉ ∆ for a finite normal subgroup ∆ of odd order, then every bipartite Cayley graph of Γ admits a
  factor of iid perfect matching a.s." Here "bipartite" = no odd cycles ([BKS, §1]: "we work with bipartite graphs,
  i.e. graphs which admit no odd cycles"). Hypotheses to check at each use: the group is finitely generated and the
  Cayley graph (finite symmetric generating set, 1 excluded) has no odd cycle.
- **[BKS, Corollary 1.2].** "Every regular hyperfinite one-ended bipartite graphing admits a measurable perfect
  matching."
- **[BKS, Theorem 1.1].** "Let G be a hyperfinite one-ended bipartite graphing. If G admits a measurable perfect
  fractional matching which is everywhere positive, then G admits a measurable perfect matching."
- **[BKS, Theorem 3.3].** "Let G be a bipartite graphing f : V(G) → N be integrable and c : E(G) → N be measurable.
  Suppose that G admits a measurable perfect fractional f-matching τ such that supp(τ, c) is hyperfinite and nowhere
  two-ended. Then G admits a measurable perfect f-matchings σ bounded by c such that |σ − τ| < 1. [...]" with
  [BKS, Def. 3.2] supp(τ,c) = {e : 0 < τ(e) < c(e)}.
  Definitions in [BKS, §2]: a graphing is "a Borel, locally countable probability measure preserving graph on a standard
  probability space"; a locally countable Borel graph is pmp if its connectedness relation is pmp; "a graphing G is
  n-ended if the connected component of every vertex of G has n ends" (finite components are 0-ended); a graphing is
  hyperfinite if it is hyperfinite a.e.; "Any Schreier graph of an amenable group action is a.e. hyperfinite."
- **[LN, Theorem 1.1].** "Let G be a bipartite non-amenable simple Cayley graph of a group Γ. Then there is an Γ-factor
  of independent uniform [0, 1] random variables on Γ that is a perfect matching of G a.s."
- **[CL, Theorem 1.1].** "Let Γ be a finitely generated non-amenable group with finite symmetric generating set S. Let
  G = Cay(Γ, S) denote the associated Cayley graph. Then there is a factor of IID on G that is almost surely a perfect
  matching."
- **Hyperfiniteness.** The orbit equivalence relation of a pmp action of a countable amenable group is hyperfinite
  (Ornstein–Weiss 1980; Connes–Feldman–Weiss 1981); subrelations and restrictions to Borel subsets of a hyperfinite
  relation are hyperfinite (Jackson–Kechris–Louveau, J. Math. Logic 2 (2002), Prop. 1.3); restrictions of a pmp countable
  Borel equivalence relation to a Borel set of positive measure are pmp for the normalized measure.
- **Ends of groups.** A finitely generated group has 0, 1, 2 or infinitely many ends (Freudenthal, Hopf); 0 iff finite;
  2 iff virtually infinite cyclic (Hopf; Wall; [BKS, §2]: "if the Cayley graph of a finitely generated group is
  two-ended, then the group admits Z as a normal subgroup of finite index [SW79, Theorem 5.12]"); a group with
  infinitely many ends contains a non-abelian free subgroup (Stallings), so it is not amenable. Equivalently, for
  amenable groups: components of hyperfinite locally finite graphings have at most two ends (Adams 1990, Thm 5.1, quoted
  in [BKS, §1–2]). Hence: **an infinite, finitely generated, amenable group that is not virtually cyclic is one-ended.**
- **Bernoulli mixing.** For every γ_k → ∞ in an infinite countable group and measurable A, B ⊂ X:
  μ(A ∩ γ_k·B) → μ(A)μ(B).
- **Verified inputs (brief):** (J1) sub-Cayley lift; items (1), (2), (3) of "Our progress" of the N196 sheet.

### 0.2 Elementary lemmas proved here

**Lemma F (finite groups).** If H is a finite group, T ⊂ H ∖ {1} symmetric generating, and Cay(H,T) has a perfect
matching M₀, then Cay(H,T) has an H-FIID perfect matching.
*Proof.* On X₀ let v(ω) be the vertex with the smallest label; put M(ω) = v(ω)M₀. Left multiplication is a graph
automorphism, so M(ω) is a perfect matching; v(γ·ω) = γv(ω), so M(γ·ω) = γM(ω); M is a measurable (locally constant on
X₀) function of ω. ∎

**Lemma K (König).** A finite k-regular bipartite graph with k ≥ 1 has a perfect matching (Hall: for a set W in one
side, k|W| = e(W, N(W)) ≤ k|N(W)|). ∎

**Lemma C (bipartite sub-Cayley graphs).** If f : Γ → Z/2 is a homomorphism and T ⊂ f^{-1}(1), then Cay(⟨T⟩,T) has no
odd cycle: x ↦ f(x) is a proper 2-colouring, since f(xt) = f(x) + 1. ∎

**Lemma D (detecting Z ⋉ odd).** If H ≅ Z ⋉ Δ with |Δ| odd, then |Hom(H, Z/2)| = 2, i.e. dim_{F₂} H₁(H;F₂) = 1.
*Proof.* A homomorphism H → Z/2 sends each δ ∈ Δ (of odd order) to an element of odd order of Z/2, i.e. to 0; so it
factors through H/Δ ≅ Z, and |Hom(Z, Z/2)| = 2. ∎
Consequently: if dim H₁(H;F₂) ≥ 2, or if H is not virtually cyclic, then H ≇ Z ⋉ (odd).

**Lemma B (bipartite input).** If H is a group, T ⊂ H ∖ {1} finite, symmetric, nonempty and generating H, Cay(H,T)
has no odd cycle, and H is finite or H ≇ Z ⋉ (odd), then Cay(H,T) has an H-FIID perfect matching.
*Proof.* H infinite: [BKS, Thm 1.4], second bullet (H is finitely generated by T; Cay(H,T) has no odd cycle).
H finite: Cay(H,T) is a finite connected |T|-regular bipartite graph with |T| ≥ 1, so Lemma K gives a perfect matching
and Lemma F an FIID one. ∎

---

## V1. Elements of even order

> **V1.** If S contains an element of finite even order, Cay(Γ,S) has an FIID perfect matching.

**Verdict: VALID.**

*Proof.* Let s ∈ S have order 2k, k ≥ 1.
- k = 1: s = s^{-1}, and the s-edges {x, xs} form a perfect matching (each x lies on exactly the edge {x, xs}, because
  {x, xs} = {y, ys} forces y = x or y = xs). It is Γ-invariant (deterministic), hence FIID.
- k ≥ 2: the s-edges form the disjoint cycles x⟨s⟩ = (x, xs, ..., xs^{2k-1}) of even length 2k ≥ 4, one per left
  coset of ⟨s⟩. On X₀ let y(C) be the vertex of the coset C with the smallest label and put
  M(ω) = ⋃_C {{y(C)s^{2j}, y(C)s^{2j+1}} : 0 ≤ j < k}. Each cycle receives one of its two perfect matchings; the rule
  depends only on the (finitely many) labels of C, so M is measurable; left multiplication maps cosets of ⟨s⟩ to cosets,
  preserves right multiplication by s and transports labels, so M(γ·ω) = γM(ω). ∎

*Literature.* Folklore; the same argument ("γ has finite, even order. The Cayley graph of Γ decomposes into γ-cycles of
even length [...] so it admits a measurable perfect matching") is in the proof of [BKS, Proposition 9.7] (D_∞ case).
The involution case is also noted in item (1) of the N196 sheet.

---

## V6. Parity criterion (written before V2, which uses it)

> **V6.** Let f: Γ → Z/2 be a nonzero homomorphism and let T ⊆ S ∩ f⁻¹(1) be symmetric and nonempty. If ⟨T⟩ is
> finite, or infinite and not isomorphic to Z ⋉ (odd), then Cay(Γ,S) has an FIID perfect matching.

**Verdict: VALID.**

*Proof.* H = ⟨T⟩ is generated by the finite symmetric set T ∌ 1 (1 ∉ S). By Lemma C, Cay(H,T) has no odd cycle; it has
edges since T ≠ ∅. By Lemma B (BKS Thm 1.4 if H is infinite and H ≇ Z ⋉ (odd); Lemmas K, F if H is finite),
Cay(H,T) has an H-FIID perfect matching. By (J1) (T ⊆ S symmetric, nonempty), Cay(Γ,S) has a Γ-FIID perfect matching. ∎

Hypotheses of [BKS, Thm 1.4] checked: H finitely generated; Cay(H,T) is a Cayley graph of H with respect to a finite
symmetric generating set not containing 1; it has no odd cycle; H is not Z ⋉ (odd).

*Literature.* An immediate consequence of [BKS, Thm 1.4] plus coset gluing (J1); not stated in print in this form as far
as I can tell.

---

## V2. Two independent parity characters

> **V2(a).** If dim_{F₂} H₁(Γ;F₂) ≥ 2, i.e. Γ surjects onto (Z/2)², then every Cayley graph of Γ has an FIID perfect
> matching. In particular this holds when b₁(Γ) ≥ 2.
> **V2(b).** The threshold 2 is sharp: Z × Z/3 has dim H₁ = 1 and a bipartite Cayley graph with no FIID perfect matching.

**Verdict: (a) VALID; (b) VALID.**

*Equivalence of the two formulations.* H₁(Γ;F₂) ≅ Γ^{ab} ⊗ F₂ = Γ^{ab}/2Γ^{ab} (universal coefficients), an
F₂-vector space; every homomorphism Γ → (Z/2)² factors through it. So Γ ↠ (Z/2)² iff dim ≥ 2. If b₁(Γ) ≥ 2 then
Γ^{ab} ≅ Z^{b₁} ⊕ (finite), so dim ≥ b₁ ≥ 2.

*Proof of (a).* Let φ : Γ ↠ (Z/2)² and let S be any finite symmetric generating set, 1 ∉ S. φ(S) generates (Z/2)²,
so φ(S) contains two distinct nonzero vectors u ≠ v (one nonzero vector generates a group of order 2); u, v is a basis.
Let α, β be the dual basis (α(u)=1, α(v)=0, β(u)=0, β(v)=1) and put h = (α+β)∘φ : Γ → Z/2; h(x) = 1 iff
φ(x) ∈ {u, v}. Let T = S ∩ h^{-1}(1) = S ∩ φ^{-1}{u,v}; T is symmetric (h(s^{-1}) = h(s)) and contains elements a, b
with φ(a) = u, φ(b) = v. On H = ⟨T⟩ the homomorphisms α∘φ and β∘φ to Z/2 are linearly independent (values (1,0) at a and
(0,1) at b), so dim H₁(H;F₂) ≥ 2 and, by Lemma D, H ≇ Z ⋉ (odd). V6 (with f = h ≠ 0) gives the FIID perfect matching. ∎

*Proof of (b).* Γ = Z × Z/3: Γ^{ab} ⊗ F₂ = F₂ ⊕ (Z/3 ⊗ F₂) = F₂, so dim H₁ = 1. S = {±(1,0), ±(1,1)} generates
((1,1) − (1,0) = (0,1)), and every s ∈ S has odd first coordinate, so Cay(Γ,S) has no odd cycle (Lemma C with
f(n,k) = n mod 2). Γ = Z ⋉ Δ with Δ = {0} × Z/3 normal of order 3, so by [BKS, Thm 1.4] (first bullet) no bipartite Cayley
graph of Γ, in particular Cay(Γ,S), has an FIID perfect matching. (Independently: Lemma P below, which needs no
bipartiteness.) ∎

*Literature.* (a) is a short consequence of [BKS, Thm 1.4] and (J1); I found no statement of it in print. (b): the
example class Z × C_3 is pointed out on the N196 sheet as a consequence of [BKS, Thm 1.4]; see also [Wei, Proposition 1]
(Z × Δ, |Δ| odd: no Baire-measurable perfect matching).

---

## 0.3 Further lemmas (parity obstruction; nilpotent groups)

**Lemma P (parity obstruction, any generating set).** Let Γ have a finite normal subgroup Δ of odd order with
π : Γ ↠ Γ/Δ ≅ Z. Then no Cayley graph Cay(Γ,S) has an FIID perfect matching (bipartite or not).
*Proof.* Layers L_n = π^{-1}(n) are cosets of Δ, of odd size. R = max_{s∈S}|π(s)|. For a perfect matching M let c_n be
the number of M-edges with one end in L_{≤n} and the other in L_{>n}; c_n < ∞ since such edges have both ends in the
finite set L_{n-R+1} ∪ ... ∪ L_{n+R}. For an edge with end-layers i ≤ j one checks case by case
[i ≤ n < j] + [i < n ≤ j] ≡ [i = n] + [j = n] (mod 2) (both sides are 2, 1, 1, 2 or 0, 0 for i<n<j, i=n<j, i<n=j,
i=j=n, j<n, i>n). Summing over M: c_n + c_{n-1} ≡ |L_n| ≡ 1 (mod 2). Suppose M(ω) is an FIID perfect matching; let
A = {ω : c_0(M(ω)) odd} and pick g with π(g) = 1. Left multiplication by g maps L_j to L_{j+1}, so
c_0(gM) = c_{-1}(M) and, by equivariance, 1_A(g·ω) = 1 − 1_A(ω) a.s. Hence μ(A) = 1/2 (the shift preserves μ) and A is
invariant under g², which has infinite order. Mixing gives μ(A) = μ(A ∩ g^{2k}·A) → μ(A)², so μ(A) ∈ {0,1}: a
contradiction. ∎
(This is the dichotomy of item (3) of the N196 sheet and the argument of [BKS, Lemma 9.1(i)], which does not use
bipartiteness.)

Standard facts on nilpotent groups (Robinson, *A Course in the Theory of Groups*, 2nd ed., §5.2): (R1) [5.2.5] for every
group, the commutator map induces an epimorphism Γ^{ab} ⊗ γ_i/γ_{i+1} → γ_{i+1}/γ_{i+2} (γ_i the lower central series),
and for i = 1 the map Γ^{ab} × Γ^{ab} → γ₂/γ₃ is bilinear and alternating ([x,x] = 1), so γ₂/γ₃ is an image of
Λ²(Γ^{ab}); (R2) [5.2.7] the elements of finite order of a nilpotent group form a (characteristic) subgroup τ(Γ); (R3)
a finite nilpotent group is the direct product of its Sylow subgroups; (R4) for a finite p-group P ≠ 1, P/Φ(P) is a
nonzero F_p-vector space (Burnside basis theorem).

**Lemma N1.** A finitely generated nilpotent group Γ with b₁(Γ) ≤ 1 is virtually cyclic (finite if b₁ = 0). Hence an
infinite, finitely generated nilpotent group that is not virtually cyclic has b₁ ≥ 2.
*Proof.* Γ^{ab} ≅ Z^b ⊕ F, b ≤ 1, F finite. Λ²(Z^b ⊕ F) = Λ²(Z^b) ⊕ (Z^b ⊗ F) ⊕ Λ²F is finite because Λ²(Z^b) = 0 for
b ≤ 1, so γ₂/γ₃ is finite by (R1); inductively γ_{i+1}/γ_{i+2}, an image of the finitely generated group
Γ^{ab} ⊗ (finite), is finite. As γ_{c+1} = 1, γ₂ = [Γ,Γ] is finite. If b = 0, Γ is finite. If b = 1, pick g whose image
in Γ^{ab} has infinite order; ⟨g⟩γ₂ has finite index in Γ and ⟨g⟩ has index ≤ |γ₂| in ⟨g⟩γ₂. ∎

**Lemma N2.** If Γ is infinite, finitely generated, nilpotent and virtually cyclic, then τ = τ(Γ) is finite and normal,
Γ/τ ≅ Z, and Γ ≅ Z ⋉ τ.
*Proof.* τ is a normal subgroup by (R2). Let C ⊴ Γ be infinite cyclic of finite index (the normal core of a finite-index
infinite cyclic subgroup). τ ∩ C = 1, so τ embeds in the finite group Γ/C. Γ/τ is torsion-free (x^n ∈ τ forces x ∈ τ)
and virtually Z, hence ≅ Z (by the two-ended structure theorem quoted in item (3): a finite normal subgroup Δ' with
quotient Z or D_∞; torsion-freeness forces Δ' = 1 and excludes D_∞). For g mapping to a generator, Γ = ⟨g⟩ ⋉ τ. ∎

**Lemma N3.** Let Γ = ⟨g⟩ ⋉ τ be nilpotent of class c, with τ finite of even order and g of infinite order. Then
dim_{F₂} H₁(Γ;F₂) ≥ 2.
*Proof.* χ(g^n x) = n mod 2 (x ∈ τ) is a nonzero homomorphism. By (R3) τ = τ₂ × τ_{2'} with τ₂ ≠ 1 the Sylow 2-subgroup;
τ₂ and τ_{2'} are characteristic in τ, hence normal in Γ. Let V = τ₂/Φ(τ₂) ≠ 0 (R4) and p : τ → V the projection
(τ → τ₂ → V), a homomorphism commuting with conjugation by g; let A ∈ GL(V) be v ↦ g^{-1}vg. For x ∈ τ₂ the image of
[x,g] = x^{-1}x^g in V is (A − 1)p(x) (V is abelian and inner automorphisms of τ₂ act trivially on V), so the image of
the c-fold commutator [x,g,...,g] ∈ γ_{c+1}(Γ) = 1 is (A − 1)^c p(x): A − 1 is nilpotent on V ≠ 0, so (A − 1)V ≠ V.
Choose a linear λ : V → F₂, λ ≠ 0, λ((A − 1)V) = 0, i.e. λ∘A = λ, and put ψ(g^n x) = λ(p(x)). Since
(g^n x)(g^m y) = g^{n+m} x^{g^m} y, ψ is a homomorphism: λ(A^m p(x) + p(y)) = λ(p(x)) + λ(p(y)). χ(g) = 1, ψ(g) = 0,
and there is x ∈ τ₂ with ψ(x) = 1, χ(x) = 0; so (χ, ψ) : Γ ↠ (Z/2)². ∎

*Both facts need nilpotency* (in the brief they are stated inside V3, where Γ is nilpotent): p3 is not virtually cyclic
and has b₁ = 0; Z ⋉_α (Z/2)² with α of order 3 is virtually cyclic, its torsion subgroup (Z/2)² has even order, but
α − 1 is invertible on F₂² (characteristic polynomial x² + x + 1), so H₁(Γ;Z) = Z and dim H₁(Γ;F₂) = 1.

---

## V3. Nilpotent dichotomy

> **V3.** Let Γ be an infinite finitely generated nilpotent group. If Γ ≅ Z ⋉ (odd), no Cayley graph of Γ has an FIID
> perfect matching. Otherwise every Cayley graph of Γ has one. Include the group-theoretic facts used: a
> non-virtually-cyclic Γ has b₁ ≥ 2; a virtually cyclic Γ whose torsion subgroup has even order has dim H₁(Γ;F₂) ≥ 2.

**Verdict: VALID** (the two facts are true for nilpotent Γ, which is the setting of V3; they are false for general
groups, see the remark after Lemma N3).

*Proof.* If Γ ≅ Z ⋉ Δ with |Δ| odd: Lemma P (also item (3) of the sheet). Otherwise:
- Γ not virtually cyclic: b₁(Γ) ≥ 2 by Lemma N1, so V2(a) applies.
- Γ virtually cyclic: Γ ≅ Z ⋉ τ(Γ) by Lemma N2. If |τ| were odd, Γ would be Z ⋉ (odd); so |τ| is even, Lemma N3 gives
  dim H₁(Γ;F₂) ≥ 2 and V2(a) applies. ∎

Consistency of the dichotomy: if Γ ≅ Z ⋉ Δ' with |Δ'| odd then Δ' = τ(Γ) (Δ' is a finite normal subgroup, so
Δ' ⊆ τ; Γ/Δ' ≅ Z is torsion-free, so τ ⊆ Δ'), so the two cases are exclusive.

*Literature.* Abelian case: [Wei, Theorem 2] (free rank d ≥ 2: χ'_B(G) = |S|; d = 1: χ'_B(G) = |S| iff ∆ has even
order; each colour class of a Borel |S|-edge-colouring of the Bernoulli Schreier graph is a Borel perfect matching), and
[Wei, Prop. 1] for the obstruction. For non-abelian nilpotent groups (e.g. the discrete Heisenberg group with arbitrary,
possibly non-bipartite, generating sets) I found no statement in print; new as far as I can tell. The group facts are
standard.

---

## V4. List of groups

> **V4.** Every Cayley graph has an FIID perfect matching for each of: BS(1,n) = ⟨a,t | tat⁻¹ = aⁿ⟩ with n odd, n ≠ 1;
> every group with a D_∞ quotient; every group surjecting onto Z²; Γ₁ × Γ₂ infinite, where each factor has a Z/2
> quotient; lamplighters B ≀ Z with |B^{ab}| even; Z² ⋊_A Z with det(A − I) even.

**Verdict: VALID.** In each case Γ is infinite and finitely generated and dim H₁(Γ;F₂) ≥ 2, so V2(a) applies.
- BS(1,n): abelianizing tat^{-1}a^{-n} gives (n − 1)a = 0, so Γ^{ab} ≅ Z/|n−1| ⊕ Z (t free). For n odd, n ≠ 1, |n − 1| is
  even and nonzero, so Γ^{ab} ⊗ F₂ = F₂². (n = −1: Klein bottle group.)
- D_∞ quotient: D_∞ = Z/2 ∗ Z/2 has abelianization (Z/2)², so Γ ↠ D_∞ ↠ (Z/2)².
- Γ ↠ Z² ↠ (Z/2)².
- Γ₁ ↠ Z/2 and Γ₂ ↠ Z/2 give Γ₁ × Γ₂ ↠ (Z/2)² (Γ₁ × Γ₂ is finitely generated because it has Cayley graphs).
- B ≀ Z = (⊕_Z B) ⋊ Z with B finitely generated (finite in the lamplighter case): (f, n) ↦ (∑_i f(i) mod [B,B], n) is a
  homomorphism onto B^{ab} × Z (the shift does not change the sum), and B^{ab} × Z ↠ (B^{ab}/2B^{ab}) × Z/2. If |B^{ab}|
  is even (B^{ab} finite abelian of even order), B^{ab}/2B^{ab} ≠ 0, so dim ≥ 2.
- Γ = Z² ⋊_A Z (A ∈ GL₂(Z)): Γ^{ab} ≅ Z²/(A − I)Z² ⊕ Z, so Γ^{ab} ⊗ F₂ ≅ coker(Ā − I) ⊕ F₂ with Ā = A mod 2.
  coker(Ā − I) ≠ 0 iff det(Ā − I) = 0 in F₂ iff det(A − I) is even (including det(A − I) = 0, when b₁ ≥ 2). ∎
  (Γ^{ab}: the commutator subgroup is generated, as a normal subgroup, by [t,v] = (A^{±1} − I)v and [v,w] = 1, and
  (A^{-1} − I)Z² = (A − I)Z².)

*Literature.* Consequences of V2(a); for Z² ⋊_A Z and BS(1,n) one-ended (amenable, not virtually cyclic) cases the
non-bipartite statement is not in print as far as I can tell. The lamplighter and product cases are likewise new as
stated (bipartite sub-cases are in [BKS, Thm 1.4]).

---

## V5. The ten closed flat 3-manifold groups

> **V5.** dim H₁(Γ;F₂) ≥ 2 for exactly eight of them: all except the tricosm and the hexacosm groups. Hence every Cayley
> graph of those eight has an FIID perfect matching.

**Verdict: VALID.**

*Homology input (in print).* [CR, Table 6] lists H₁: torocosm c1 ∞³; dicosm c2 2²·∞; tricosm c3 3·∞; tetracosm c4
2·∞; hexacosm c6 ∞; didicosm c22 4²; first amphicosm +a1 2·∞²; second amphicosm −a1 ∞²; first amphidicosm +a2 2²·∞;
second amphidicosm −a2 4·∞ (notation: ∞ = Z, n = Z/n). Hence dim H₁(·;F₂) = 3, 3, 1, 2, 1, 2, 3, 2, 3, 2 respectively:
≥ 2 for all except c3 (Z/3 ⊕ Z) and c6 (Z). That these ten groups are all the 3-dimensional Bieberbach groups is the
Hantzsche–Wendt–Nowacki classification (Wolf, *Spaces of constant curvature*, Thms 3.5.5 and 3.5.9; [CR, §1]).

*Independent exact check* (`code_blind_C/cryst.py`): each group is built from the International Tables operations of the
corresponding space group (P1, P2₁, P3₁, P4₁, P6₁, P2₁2₁2₁, Pc, Cc, Pca2₁, Pna2₁), checked to be torsion-free with the
right holonomy and orientability, and |Γ^{ab} ⊗ Z/m| is computed exactly in the finite group Γ/mL (every homomorphism
Γ → Z/m kills mL) for m = 2, 3, 4, 8. Output (`cryst_output.txt`):

| space group | manifold | holonomy | orientable | m=2 | m=3 | m=4 | m=8 | dim H₁(F₂) | [CR] H₁ |
|---|---|---|---|---|---|---|---|---|---|
| P1 | torocosm | 1 | yes | 8 | 27 | 64 | 512 | 3 | Z³ |
| P2₁ | dicosm | 2 | yes | 8 | 3 | 16 | 32 | 3 | (Z/2)² ⊕ Z |
| P3₁ | tricosm | 3 | yes | 2 | 9 | 4 | 8 | **1** | Z/3 ⊕ Z |
| P4₁ | tetracosm | 4 | yes | 4 | 3 | 8 | 16 | 2 | Z/2 ⊕ Z |
| P6₁ | hexacosm | 6 | yes | 2 | 3 | 4 | 8 | **1** | Z |
| P2₁2₁2₁ | didicosm | 4 | yes | 4 | 1 | 16 | 16 | 2 | (Z/4)² |
| Pc | 1st amphicosm | 2 | no | 8 | 9 | 32 | 128 | 3 | Z/2 ⊕ Z² |
| Cc | 2nd amphicosm | 2 | no | 4 | 9 | 16 | 64 | 2 | Z² |
| Pca2₁ | 1st amphidicosm | 4 | no | 8 | 3 | 16 | 32 | 3 | (Z/2)² ⊕ Z |
| Pna2₁ | 2nd amphidicosm | 4 | no | 4 | 3 | 16 | 32 | 2 | Z/4 ⊕ Z |

All counts agree with [CR, Table 6] (e.g. (Z/4)² gives 4, 1, 16, 16). The tricosm and hexacosm are identified
unambiguously by their holonomy (Z/3, Z/6). The FIID statement then follows from V2(a). ∎

*Literature.* The homology is classical ([CR, Table 6]; Wolf). The FIID consequence is new as far as I can tell (the
torocosm case Z³ is [Wei, Thm 2]).

---

## V7. Odd-coset contraction

> **V7.** Let K be infinite, amenable, finitely generated and not virtually cyclic, and T a finite symmetric generating
> set of K with 1 ∉ T. Let A ≤ K be a finite subgroup of odd order with ⟨T ∩ A⟩ = A, and suppose there is a homomorphism
> f: K → Z/2 with f(t) = 1 for every t ∈ T ∖ A. Then Cay(K,T) has a K-FIID perfect matching, and by (J1) so does every
> Cay(Γ,S) with S ⊇ T. Include the finite fact used: if |A| is odd and T ∩ A generates A, then Cay(A, T ∩ A) with one
> vertex deleted has a perfect matching.

**Verdict: VALID** (main external input: [BKS, Theorem 1.1]; [BKS, Thm 3.3] with c ≡ 1 works equally).

**Lemma G (finite fact).** A finite connected vertex-transitive graph G with an odd number of vertices is
factor-critical: G − v has a perfect matching for every v. In particular this holds for Cay(A, T ∩ A) (connected because
T ∩ A generates A; vertex-transitive by left multiplication; |A| odd).
*Proof.* Every maximum matching misses a vertex (|V| odd); applying automorphisms, every vertex is missed by some maximum
matching. Suppose some maximum matching misses two vertices; among all maximum matchings M and pairs u ≠ v of
M-exposed vertices choose one with d(u,v) minimal. d(u,v) ≥ 2 (else M + uv is larger). Let w be an interior vertex of a
shortest u–v path, so d(u,w), d(w,v) < d(u,v); w is M-covered (else (M; u, w) is a better choice). Let N be a maximum
matching missing w, and P the component of M Δ N containing w: a path starting at w with an M-edge. If P had odd length,
its last edge would be in M and its far end z would be N-exposed (z cannot carry an N-edge: an edge of M ∩ N at z would
be a second M-edge at z), so P would be N-augmenting — impossible. So P has even length, M' = M Δ P is a maximum matching,
w is M'-exposed, and the far end z of P is the only M-exposed vertex that becomes covered. M-exposed vertices have degree
≤ 1 in M Δ N, so they can lie on P only as its end z; hence one of u, v, call it x ≠ z, is still M'-exposed, and
(M'; w, x) has d(w,x) < d(u,v): contradiction. So maximum matchings miss exactly one vertex, and for each v the maximum
matching missing v is a perfect matching of G − v. ∎
(This is the argument of Gallai's lemma — a connected graph G with ν(G − v) = ν(G) for all v is factor-critical —
see Lovász–Plummer, *Matching Theory*, Ch. 3, specialised to vertex-transitive graphs.)
Exhaustive/sampled check: `finite_checks.py` (1), all symmetric generating sets of Z/3, ..., Z/15, Z/3², Z/7⋊Z/3, and
3000 samples each for Z/5², Z/9⋊Z/3, Heis(F₃), Z/13⋊Z/3: no failure.

*Proof of V7.* Write T_A = T ∩ A (symmetric, ∌ 1) and T_out = T ∖ A.
1. *Structure.* f(A) = 0 (A has odd order), so f is constant on left cosets xA. T_out ≠ ∅ (otherwise K = ⟨T⟩ ⊆ A is
   finite). An edge {x, xt} is *internal* (both ends in xA) iff t ∈ T_A and *external* iff t ∈ T_out, and then
   f(xt) = f(x) + 1. For v ∈ C = xA, a ↦ va is an isomorphism of Cay(A, T_A) onto the internal graph of C sending 1 to v.
   Every coset C meets exactly d = |A|·|T_out| ≥ 1 external edges (pairs (y,t) ∈ C × T_out give distinct edges and none has
   both ends in C).
2. *The coset graph Q_K* (vertices K/A; one edge per external edge, joining the cosets of its ends) is connected, d-regular
   as a multigraph, has no loops and no odd cycle (xA ↦ f(x) is a proper 2-colouring). Its underlying simple graph is
   **one-ended**: K is one-ended (§0.1, ends of groups: infinite, amenable, not virtually cyclic); for finite F ⊂ K/A,
   with π : K → K/A, the components of Q_K − F correspond bijectively to those of Cay(K,T) − π^{-1}(F) (preimages of
   components are connected because cosets are internally connected and Q-edges lift to Cayley edges; no Cayley edge
   joins preimages of different components), with finiteness preserved (finite fibres). So Q_K − F has exactly one
   infinite component, and Q_K is infinite.
3. *The quotient graphing.* Let X₀ ⊂ [0,1]^K be the free part with distinct labels and
   Y = {ω ∈ X₀ : ω_1 < ω_a ∀a ∈ A∖{1}}; since (a·ω)_1 = ω_{a^{-1}}, Y meets each A-orbit exactly once, μ(Y) = 1/|A|.
   Let ρ(ω) be the point of A·ω in Y. Under ι_ω (Dictionary, §0), the coset xA corresponds to the A-orbit of x^{-1}·ω, i.e.
   to ρ(x^{-1}·ω). Define a Borel graph 𝒬 on Y by y ~ ρ(t^{-1}a^{-1}·y) (a ∈ A, t ∈ T_out) — the external edge {a, at} of
   the root coset ends in the coset atA — with multiplicity m(y,y') = #{(a,t) : ρ(t^{-1}a^{-1}·y) = y'} (symmetric: it
   counts the external edges between the two cosets). Each component of 𝒬 is isomorphic to the simple graph of Q_K. Its
   connectedness relation is the orbit relation E_K restricted to Y, which is pmp for μ_Y = |A| μ|_Y and hyperfinite (K
   amenable; restriction of a hyperfinite pmp relation). So 𝒬 is a hyperfinite, one-ended graphing with no odd cycles
   (bounded degree ≤ d). τ(y,y') = m(y,y')/d is a Borel perfect fractional matching (∑_{y'} τ(y,y') = d/d = 1), positive on
   every edge of 𝒬. All hypotheses of [BKS, Thm 1.1] hold, so 𝒬 has a measurable perfect matching 𝒩, defined on a
   conull set which we take E_K-invariant.
   (Alternatively [BKS, Thm 3.3] with f = c = 1: τ < 1 on every edge, since τ = 1 at an edge would make that component a
   single edge, so supp(τ,1) = 𝒬 is hyperfinite and one-ended.)
4. *Lifting.* For a.e. ω, N(ω) = {{xA, x'A} : {ρ(x^{-1}·ω), ρ(x'^{-1}·ω)} ∈ 𝒩} is a perfect matching of Q_K, measurable
   and equivariant (N(γ·ω) = γN(ω)). For each {C, C'} ∈ N(ω) pick, among the m ≥ 1 external edges between C and C', the one
   whose pair (smaller end-label, larger end-label) is lexicographically least (labels are distinct, distinct edges have
   distinct end-pairs). The resulting set M₁(ω) of external edges covers exactly one vertex v_C of each coset C. Fix a
   perfect matching N₀ of Cay(A, T_A) − {1} (Lemma G) and set M(ω) = M₁(ω) ∪ ⋃_C v_C N₀. By step 1, v_C N₀ is a perfect
   matching of C ∖ {v_C}; v_C is covered once by M₁. So M(ω) is a perfect matching of Cay(K,T). Every choice is a rule
   that commutes with left multiplication and depends measurably on (𝒩, labels), so M is a K-FIID perfect matching.
5. (J1) with T ⊆ S symmetric nonempty gives the statement for Cay(Γ,S). ∎

Hypotheses of [BKS, Thm 1.1] checked: graphing (Borel, locally finite, pmp on a standard probability space), hyperfinite,
one-ended (every component), bipartite in the BKS sense (no odd cycles), measurable perfect fractional matching that is
positive on every edge. [BKS, Cor. 1.2] (a black box of the brief) would suffice if 𝒬 were regular as a simple graph;
it is d-regular only with multiplicities (in general m(y,y') varies), so I use [BKS, Thm 1.1], the main theorem of the
same paper, from which [BKS] derives Cor. 1.2 (take τ ≡ 1/d). Where each hypothesis of V7 is used: amenability (hyperfiniteness), infinite + not virtually
cyclic (one-endedness; for K = Z × Z/3, A = Z/3, T = {±(1,0), ±(0,1)} all other hypotheses hold and Lemma P shows the
conclusion fails), |A| odd (f(A) = 0 and Lemma G), ⟨T ∩ A⟩ = A (connected cosets, Lemma G), f (bipartite Q_K).
Finite check of the combinatorial reduction (`finite_checks.py` (2)): on finite quotients p3m1/mL, p31m/mL
(K = ⟨r,g⟩) and B ≀ Z/n (n even) the contraction + lifting + filling produces a perfect matching in all cases tried.

*Literature.* New as far as I can tell. The contraction of orbits of a finite **normal** subgroup is used in
[Wei, Corollary 1 and Proposition 1] for edge colourings; here A need not be normal (left cosets are contracted), and
the rounding step is [BKS, Thm 1.1].

---

## V8. Examples of V7

> **V8(a).** In the wallpaper groups p3m1 and p31m, let r be a rotation of order 3 and g a glide reflection. Then
> Cay(⟨r,g⟩, {r^{±1}, g^{±1}}) has an FIID perfect matching.
> **V8(b).** Let B be finite of odd order, S_B a symmetric generating set of B, and S = S_B ∪ {t^{±1}} in B ≀ Z. Then
> Cay(B ≀ Z, S) has an FIID perfect matching.
> **V8(c).** Let K be a crystallographic group of dimension ≥ 2 and T = T_A ∪ T′ a symmetric generating set, where T_A
> generates a finite subgroup A of odd order and every element of T′ reverses orientation. Then Cay(K,T) has an FIID
> perfect matching.

**Verdict: (a) VALID. (b) INVALID as literally stated, because of the degenerate case B = 1; VALID for B ≠ 1 (|B| ≥ 3).
(c) VALID.**

*(a)* K = ⟨r,g⟩, T = {r^{±1}, g^{±1}} (four distinct elements, 1 ∉ T), A = ⟨r⟩ of order 3, f = orientation character
(determinant of the linear part, a homomorphism on the whole wallpaper group). g has infinite order and reverses
orientation, so g^{±1} ∉ A and T ∩ A = {r^{±1}} generates A; f(g^{±1}) = 1. K is finitely generated and amenable
(virtually abelian), infinite, and not virtually cyclic: g² is the translation by 2u ≠ 0 (u the glide vector, parallel to
the axis) and r g² r^{-1} is the translation by R(2u), R the rotation by ±120°, so K contains the rank-2 lattice
⟨2u, 2Ru⟩. V7 applies. ∎ (Both groups contain order-3 rotations and glides; see `finite_checks.py` (3).)

*(b)* Counterexample to the literal statement: B = {1} (odd order 1), S_B = ∅ (the only symmetric generating set with
1 ∉ S_B), B ≀ Z = Z, S = {t^{±1}}: Cay(Z, {±1}) has no FIID perfect matching (Lemma P with Δ = 1; [LN, §1]; [BKS,
Thm 1.4]). For B ≠ 1: K = B ≀ Z = (⊕_Z B) ⋊ ⟨t⟩, generated by S (the lamp group is generated by the conjugates
t^k B t^{-k}); A = B (lamp at 0), odd order, T ∩ A = S_B generates A; f(b, n) = n mod 2 has f(t^{±1}) = 1. K is amenable
(extension of the locally finite group ⊕B by Z), infinite, finitely generated, and not virtually cyclic: ⊕_Z B is an
infinite torsion subgroup, while a torsion subgroup H of a virtually-Z group with infinite cyclic normal C of finite index
satisfies H ∩ C = 1 and so embeds in the finite group K/C. V7 applies. ∎ Fix: add "B ≠ 1".

*(c)* K is a discrete cocompact group of isometries of R^n, n ≥ 2; by Bieberbach's first theorem it contains a lattice
Z^n of finite index, so it is finitely generated, amenable, infinite and not virtually cyclic. Elements of A have odd
order, hence preserve orientation, so T′ ∩ A = ∅ and T ∩ A = T_A generates A. f = orientation character satisfies
f(t) = 1 on T ∖ A = T′. V7 applies. ∎ (If A = 1, T = T′ and this is the bipartite case of [BKS, Thm 1.4].)

*Literature.* New as far as I can tell. In (a), in (b) with B ≠ 1 and in (c) with T_A ≠ ∅ the Cayley graph has odd
cycles (Cay(A,T_A) is regular on an odd number ≥ 3 of vertices, so not bipartite), so [BKS, Thm 1.4] does not apply;
[CL] needs non-amenability; [Wei, Thm 2] is for abelian groups, and [Wei, Thm 1] gives (|S|+1)-edge colourings (not
perfect matchings) and assumes no generator of odd order.

---

## V9. Wallpaper groups

> **V9(a).** dim H₁(Γ;F₂) is: p1 2, p2 3, pm 3, pg 2, cm 2, pmm 4, pmg 3, pgg 2, cmm 3, p4 2, p4m 3, p4g 2, p3 0, p3m1 1,
> p31m 1, p6 1, p6m 2.
> **V9(b).** Every Cayley graph of each of the 17 wallpaper groups has an FIID perfect matching. In particular this holds
> for every Cayley graph of p3m1 and of p31m.

**Verdict: (a) VALID (exact computation). (b) VALID** (uses V1, V2(a), V6, V8(a)/V7 and the verified item (2)).

*(a)* `code_blind_C/cryst.py` builds each group from the International Tables operations (lattice coordinates; cm and
cmm converted to a primitive basis) and computes |Γ^{ab} ⊗ Z/m| = |Q|/|[Q,Q]Q^m| exactly in Q = Γ/mL, m = 2, 3, 4, 8:

| group | m=2 | m=3 | m=4 | m=8 | dim H₁(F₂) | claim | consistent with Γ^{ab} |
|---|---|---|---|---|---|---|---|
| p1 | 4 | 9 | 16 | 64 | 2 | 2 | Z² |
| p2 | 8 | 1 | 8 | 8 | 3 | 3 | (Z/2)³ |
| pm | 8 | 3 | 16 | 32 | 3 | 3 | Z ⊕ (Z/2)² |
| pg | 4 | 3 | 8 | 16 | 2 | 2 | Z ⊕ Z/2 |
| cm | 4 | 3 | 8 | 16 | 2 | 2 | Z ⊕ Z/2 |
| pmm | 16 | 1 | 16 | 16 | 4 | 4 | (Z/2)⁴ |
| pmg | 8 | 1 | 8 | 8 | 3 | 3 | (Z/2)³ |
| pgg | 4 | 1 | 8 | 8 | 2 | 2 | Z/2 ⊕ Z/4 |
| cmm | 8 | 1 | 8 | 8 | 3 | 3 | (Z/2)³ |
| p4 | 4 | 1 | 8 | 8 | 2 | 2 | Z/2 ⊕ Z/4 |
| p4m | 8 | 1 | 8 | 8 | 3 | 3 | (Z/2)³ |
| p4g | 4 | 1 | 8 | 8 | 2 | 2 | Z/2 ⊕ Z/4 |
| p3 | 1 | 9 | 1 | 1 | 0 | 0 | (Z/3)² |
| p3m1 | 2 | 1 | 2 | 2 | 1 | 1 | Z/2 |
| p31m | 2 | 3 | 2 | 2 | 1 | 1 | Z/6 |
| p6 | 2 | 3 | 2 | 2 | 1 | 1 | Z/6 |
| p6m | 4 | 1 | 4 | 4 | 2 | 2 | (Z/2)² |

All 17 values agree with the claim. Hand checks: p3m1 is the triangle reflection group ⟨a,b,c | a²,b²,c²,(ab)³,(bc)³,
(ca)³⟩, abelianization Z/2 (a = b = c); p3 = ⟨a,b | a³,b³,(ab)³⟩, abelianization (Z/3)².

*(b)* Let Γ be a wallpaper group and S any finite symmetric generating set (1 ∉ S).
- p1, p2, pm, pg, cm, pmm, pmg, pgg, cmm, p4, p4m, p4g, p6m: dim H₁ ≥ 2 by (a); V2(a).
- p3: item (2) of the N196 sheet (verified input).
- p6 = {(R^k, v)}, R the rotation by 60°. The elements with k even form the index-2 subgroup p3, so S contains some s with
  k odd; for k = ±1, R^k − I is invertible, so s is a rotation of order 6; for k = 3, a rotation of order 2. V1 applies.
- p3m1, p31m: holonomy D₃ = {I, R, R², M₁, M₂, M₃}. Elements: translations; (R^{±1}, v), rotations of order 3 (R − I
  invertible); (M_i, v): a reflection (order 2) if M_i v + v = 0, otherwise a glide, of infinite order, with
  g² = translation by M_i v + v = 2u, u ≠ 0 on the +1-eigenline of M_i (checked in `finite_checks.py` (3)).
  Let f = orientation character; its kernel p3 is a proper subgroup, so S ∩ f^{-1}(1) ≠ ∅.
  - Case 1: S contains a reflection: V1.
  - Case 2: no reflection in S, so G_S := S ∩ f^{-1}(1) is a nonempty symmetric set of glides.
    - 2a: G_S contains glides with two different linear parts M_i ≠ M_j. Their squares are translations along two
      non-parallel lines, so ⟨G_S⟩ ⊇ Z²: infinite, not virtually cyclic, hence ≇ Z ⋉ (odd). V6 (f, T = G_S) applies.
    - 2b: all glides of S have the same linear part M. The linear parts of S lie in {I, R, R², M} and generate D₃ (the
      holonomy map is onto), and ⟨M⟩ ≠ D₃; so S contains a rotation r of order 3. With g ∈ G_S, {r^{±1}, g^{±1}} ⊆ S, and
      V8(a) plus (J1) give the FIID perfect matching.

  Every generating set falls into Case 1, 2a or 2b. ∎

*Literature.* (a): the abelianizations follow from the standard presentations of the plane groups (Coxeter–Moser,
*Generators and Relations for Discrete Groups*, Ch. 4); I verified them exactly here. (b): new as far as I can tell. The
N196 sheet records the p3 case as the project's own verified item (2); for p3m1 and p31m with generating sets of type
2b (one rotation class plus parallel glides, which have odd cycles), and for the dim-1 or dim-0 groups in general, no
printed result applies (the N196 sheet cites Bencs–Hrušková–Tóth, *Factor-of-iid Schreier decorations of lattices in
Euclidean spaces*, Discrete Math. 347 (2024) 114056, for FIID Schreier decorations of the kagome lattice, without a
perfect matching).

---

## V10. Fractional criterion

> **V10.** Let Γ be amenable. Cay(Γ,S) has an FIID perfect matching iff it has an FIID perfect fractional matching τ such
> that, almost surely, the graph {e : τ(e) > 0} has no odd cycle and no two-ended component.

**Verdict: VALID** (external input: [BKS, Theorem 3.3]).

*(⇒)* If M is an FIID perfect matching, τ = 1_M is an FIID perfect fractional matching whose support M consists of
disjoint single edges: no odd cycle, every component finite (0-ended).

*(⇐)* Let H(ω) = {e : τ(e) > 0}. If τ(e) = 1 at e = {u,v}, then τ vanishes at every other edge at u or v, so {e} is a
whole component of H; a component of H that is a single edge has τ = 1 on it. Hence the components of
supp(τ,1) = {e : 0 < τ(e) < 1} are exactly the components of H that are not single edges; by hypothesis none is
two-ended (a.s.). Pass to the Schreier graphing on X₀ (Dictionary, §0): let 𝓗 be the Borel subgraph of 𝒢_S formed by the
edges ι_ω(e) with τ(e) > 0 (τ is equivariant, so this is well defined), restricted to an invariant conull Borel set on
which all a.s. properties hold. Then:
- 𝓗 is a graphing: Borel, bounded degree ≤ |S|; its connectedness relation is a subrelation of the orbit relation E_Γ,
  hence pmp;
- 𝓗 is hyperfinite: E_Γ is hyperfinite (Γ amenable) and subrelations of hyperfinite relations are hyperfinite;
- 𝓗 is bipartite in the BKS sense (no odd cycles a.s.);
- τ restricted to 𝓗 is a measurable perfect fractional 1-matching (f ≡ 1, integrable), c ≡ 1, and supp(τ,1) is
  hyperfinite and nowhere two-ended (the components of supp(τ,1) are components of 𝓗).
[BKS, Thm 3.3] gives a measurable perfect 1-matching σ of 𝓗 bounded by 1, i.e. a measurable perfect matching of 𝓗 with
|σ − τ| < 1. Since 𝓗 ⊆ 𝒢_S spans all vertices, σ is a measurable a.e. perfect matching of the Schreier graphing of
Cay(Γ,S), i.e. (Dictionary) an FIID perfect matching. ∎

Remarks. (i) The condition "no two-ended component" cannot be dropped: [BKS, Example 3.1] is a one-ended graphing whose
fractional matching has two-ended support (lines with τ = 1/2) and no measurable perfect matching; for Cayley graphs, on
Cay(Z, {±1}) τ ≡ 1/2 has bipartite two-ended support and no FIID perfect matching exists. (ii) The condition "no odd
cycle" cannot be dropped either: on Cay(Z × Z/3, {±(1,0), ±(0,1)}), τ = 1/2 on the edges {x, x ± (0,1)} and 0 on the
others is an invariant perfect fractional matching whose support is a disjoint union of triangles (finite components,
none two-ended), yet there is no FIID perfect matching (Lemma P, Δ = {0} × Z/3). (iii) For non-amenable Γ the
equivalence also holds, trivially, since both sides are true by [CL, Thm 1.1].

*Literature.* (⇒) is trivial and (⇐) is [BKS, Thm 3.3] applied to the support; [BKS, Cor. 3.5] is the analogous
characterisation for bipartite graphings. The formulation for arbitrary (non-bipartite) Cayley graphs is not stated in
print as far as I can tell, but it is an immediate corollary of [BKS, Thm 3.3]. ("Nowhere two-ended" is not defined
separately in [BKS]; any reading — no two-ended component, or a null set of vertices in two-ended components — is
satisfied here, since after discarding an invariant null set supp(τ,1) has no two-ended component at all.)

---

## Summary of verdicts

| claim | verdict | external inputs (beyond (J1)) |
|---|---|---|
| V1 | VALID | none |
| V2(a) | VALID | [BKS, Thm 1.4] via V6 |
| V2(b) | VALID | [BKS, Thm 1.4] first bullet (or Lemma P) |
| V3 | VALID (both group facts are true for nilpotent Γ; false in general) | V2(a); Lemma P; Robinson §5.2 |
| V4 | VALID | V2(a) |
| V5 | VALID | [CR, Table 6] (independently recomputed); V2(a) |
| V6 | VALID | [BKS, Thm 1.4] |
| V7 | VALID | [BKS, Thm 1.1]; Lemma G (Gallai-type, proved here) |
| V8(a) | VALID | V7 |
| V8(b) | INVALID as stated: B = 1 gives Cay(Z, {±1}), which has no FIID perfect matching. VALID for B ≠ 1 | V7; Lemma P |
| V8(c) | VALID | V7; Bieberbach's first theorem |
| V9(a) | VALID (exact computation, two values also by hand) | none |
| V9(b) | VALID | V1, V2(a), V6, V8(a), item (2) of the sheet |
| V10 | VALID | [BKS, Thm 3.3] |

Dependencies: V6 → V2(a) → V3, V4, V5, V9(b); V7 → V8 → V9(b). The only step where a claim fails is the degenerate
case B = 1 of V8(b).

## Literature check (summary)

Printed sources used: [BKS] Thms 1.1, 1.4, 3.3, Cor. 1.2, Cor. 3.5, Example 3.1, Prop. 9.7, Lemma 9.1; [LN] Thm 1.1;
[CL] Thm 1.1; [Wei] Thms 1, 2, Cor. 1, Prop. 1; [CR] Table 6; Robinson §5.2; Wolf Ch. 3; Coxeter–Moser Ch. 4;
Lovász–Plummer Ch. 3. Claims in print: V1 (folklore; the argument is in the proof of [BKS, Prop. 9.7]); V2(b) (an
instance of [BKS, Thm 1.4]); the abelian sub-cases of V3 ([Wei, Thm 2, Prop. 1]); the homology tables behind V5 and
V9(a) (classical). New as far as I can tell: V2(a), V3 for non-abelian nilpotent groups, V4, the FIID part of V5, V6,
V7, V8, V9(b), and V10 in its non-bipartite Cayley-graph form (an immediate corollary of [BKS, Thm 3.3]). Searches of
the arXiv and of the web for factor-of-iid perfect matchings of non-bipartite Cayley graphs of amenable groups
(virtually abelian, wallpaper, nilpotent, lamplighter, solvable) found nothing beyond [BKS], [Wei], [LN], [CL] and
the Schreier-decoration paper cited on the N196 sheet.

## Computations (evidence, not proofs of the infinite statements)

All in `targets/fiid-matchings/code_blind_C/`, run with `nice -n 10` on one core.
- `cryst.py` → `cryst_output.txt`: the 17 plane groups and the 10 three-dimensional Bieberbach groups from their
  International Tables operations, in lattice coordinates; exact torsion-freeness test (integer membership in the
  lattice); |Γ^{ab} ⊗ Z/m| = |Q|/|[Q,Q]Q^m| in the finite group Q = Γ/mL, m = 2, 3, 4, 8. Used for V5 and V9(a).
- `finite_checks.py` → `finite_checks_output.txt`: (1) factor-criticality of Cay(A, T_A) for odd |A| (Lemma G);
  (2) the V7 contraction–lifting–filling procedure on finite quotients of p3m1, p31m and B ≀ Z/n; (3) the element types
  of p3m1, p31m, p6 used in V9(b).


