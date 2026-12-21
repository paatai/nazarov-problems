Curated by Paata Ivanisvili

# Audit record — target `fiid-mapping-tori` (N196: finite-order mapping tori Zⁿ ⋊_ρ Z with det(I − ρ) odd)

## Constructor A (bc-4fcf4f7a; ninth pass, rank 4; final 2026-12-21 07:25 PT)
`constructor_A.md` (md5 75265e9d…, 768 lines) and `code_A/` (common.py, group_facts.py, gadget_check.py, coverage.py,
torus_TQ.py, logs/). STATUS: COMPLETE.

**Setting (R):** ρ ∈ GL_n(Z), n ≥ 2, of finite order k ≥ 2, no eigenvalue 1, det(I − ρ) odd; Γ_ρ = Zⁿ ⋊_ρ Z. For ρ of finite
order, (R) is exactly dim_{F₂} H₁(Γ_ρ; F₂) = 1, the case that sheet item (4)(a) leaves open. Examples: the companion matrices
of Φ₅, Φ₁₀, Φ₁₂ (n = 4), Φ₇, Φ₉ (n = 6), block sums such as Φ₃ ⊕ Φ₆, and for n = 2 the tricosm and hexacosm groups.

**Claims:**
- Lemma 2.1 (group facts): H₁(Γ_ρ) = Z ⊕ Zⁿ/(ρ − I)Zⁿ; (R) ⟺ dim_{F₂} H₁ = 1; under (R) ρ has no real eigenvalue, so U and
  ρU are independent for every U ≠ 0; a^k = t^k for h(a) = 1; Γ_ρ torsion-free.
- I1 (import): every free Borel action of Γ_ρ has asymptotic separation index ≤ 1 (CJMST Theorems 1.3 and 4.8(a)).
- Lemma TQ: constructor D's switching Lemma T with finite groups of columns and "gadgets" (perfect matchings of one hole per
  column) in place of pairs of columns and switch edges.
- **Theorem 1** (targets (i), (ii)): if S contains a with h(a) = ±1 and an even b ∉ ⟨a⟩ (for instance a translation), S is
  Borel-matchable, hence Cay(Γ_ρ, S) has an FIID perfect matching.
- Corollary 1a: {t^{±1}, e^{±1}} is Borel-matchable for every cyclic vector e, with explicit constants for comp(Φ₅)
  (D = 8, ℓ = 6, R = 40) and comp(Φ₁₂) (D = 16, ℓ = 13, R = 79).
- **Theorem 2**: an odd element and a translation in S give Borel-matchability.
- Proposition P: if J_e = {j : ρ^j e = ±e} ⊆ 2Z, all edges between two t-columns for {t^{±1}, e^{±1}} lie at heights of one
  parity, so constructor D's pairs cannot be used; this holds for every e ≠ 0 when ρ = comp(Φ_m), 4 | m (e.g. Φ₁₂). The plan's
  route (2) fails as stated.
- **Corollary 3** (target (iii)): if ⟨S_odd⟩ is not cyclic, Cay(Γ_ρ, S) has an FIID perfect matching (BKS Theorem 1.4 with the
  coset lift); so (5)(c) holds verbatim, and for n = 2 it covers e.g. {(e₁t³)^{±1}, (t³)^{±1}, (t⁴)^{±1}}, a set in the class
  of (5)(d). FIID only.
- Lemma 4: S is covered by none of Theorems 1, 2 and Corollary 3 iff it has no translation, no element of t-exponent ±1, and
  ⟨S_odd⟩ is infinite cyclic; every S with an element of t-exponent ±1 is covered.
- Examples: S_e = {(et³)^{±1}, (et⁴)^{±1}} generates and is uncovered for every cyclic vector e; Γ_ρ is not 2-generated when
  Zⁿ is not a cyclic Z[ρ]-module (Φ₃ ⊕ Φ₆, Φ₃ ⊕ Φ₁₂, Φ₃ ⊕ Φ₃), with an uncovered 6-element set.

**Key idea:** b = (U,0)a^{h(b)} acts on the cosets (v,0)⟨a⟩ by v ↦ v + ρ^jU at position j. The cosets are grouped in fours,
v ∈ c + {0, U, ρU, U + ρU}. At positions in kZ two b-edges match a group in one pair of pairs, at positions in 1 + kZ in the
other pair of pairs; the two gadgets have opposite parities and each switches all four cosets at once.

**Numerics (evidence only):** group facts for 17 matrices (n = 2, 4, 6, 8); 9303 gadgets, 0 failures (negative control 9618/9618
caught); the whole Lemma TQ construction on finite quotients Γ_ρ/(4Zⁿ × ⟨t^H⟩): 30 instances, 3.9 million vertices, 4,224 phase
switches, 0 failures (negative control 25,600 failures). A first run with smaller H failed through a wrap-around artifact,
disclosed in §8.

**Literature, by the constructor:** TQ, Theorems 1 and 2, Corollary 1a (n ≥ 4) and Proposition P NEW AS FAR AS WE CAN TELL
(arXiv keyword searches; OpenAlex citers of BKS, Weilacher and CJMST; three web searches). Corollary 3 KNOWN in substance (a
direct consequence of BKS Theorem 1.4). A web-search summary claiming that BKS Question 1.5 is settled in the amenable case was
traced to a talk on bipartite graphings and not used.

**Not generalised:** constructor D's t^{±2} and four-phase results; open for n ≥ 4.

**Checks launched 07:27 PT:** hostile audit A (bc-7903e2a2; `audit_hostile_A.md`, `code_audit_A/`) and blind reconstruction A
(bc-ab13ee08), level 1, from `blind_statements_A.md` (claims M0–M6).

## Blind reconstruction A (bc-ab13ee08; level 1, claims M0–M6; final 2026-12-21 08:06 PT)
`blind_reconstruction_A.md` (md5 5437c4f5…, 729 lines) and `code_blind_A/` (common.py, check_algebra.py, check_transition.py; both
checkers print ALL CHECKS PASSED; evidence only).

**Verdicts:** M0, M1, M2, M3, M4(a)–(c) and M5 VALID, with its own proofs; M6 VALID as far as a literature search can establish it.
- M1, its own proof; the only black box is the asymptotic separation index of Conley–Jackson–Marks–Seward–Tucker-Drob (CJMST Theorem 1.3
  / 6.4 with the series {1} ◁ ℤⁿ ◁ Γ, then Theorem 4.8(a), Lemma 3.1(2′) and Definition 3.2): a Borel partition X = U ⊔ V in which all
  components of G^{≤N}[U] and G^{≤N}[V] are finite. Then a toggle lemma on a-columns, a block system with gadgets of each parity in
  every window, a transition lemma, a gluing lemma with N = 2r + 2, and blocks of four columns {q, q+U, q+ρU, q+U+ρU}; U and ρU are
  independent because ρ has no real eigenvalue (M0). For the complement of Φ₁₂ with e = e₁: W = 24, D = 8 (exact search), r = 33,
  N = 68. Four columns are needed because of M5, which is also why Lemma T (H2) of constructor D fails here.
- M2 by sheets of h mod |m| (blocks of four, or pairs in the eigenvector case, which occurs); M3 from Bowen–Kun–Sabok Theorem 1.4
  applied to ⟨S_odd⟩, then a coset lift.
- M6: no source for M1, M2 or M5 found (Weilacher Theorems 1–2 and Problem 4, BKS Theorem 1.4 and Question 1.5, all 101 OpenAlex citers
  of BKS, Weilacher and CJMST, 11 arXiv queries); the n = 2 cases exist only in the repository's verified item (5).

**Weakest points (blind):** the CJMST import, including their unproved remark that asdim_B does not depend on τ (Corollary 5.5 is
an alternative route); the measurability in Step 3 of the gluing lemma is sketched; M3 uses BKS as a black box; M6 is a negative
literature claim.

**Incident (recorded in the blind's file):** at 08:04:35 PT a move of the blind's cached web pages from the shared tool-output folder
(outside the repository) into /tmp also took four files written there by other workers; the blind saw about 110 characters of each
(none about this target or a forbidden file) and restored them at 08:05:51 PT.

**Open:** hostile audit A (bc-7903e2a2).
