# Hostile audit C — fiid-matchings / N196: audit of `constructor_C.md`

Role: hostile auditor (audit C). Started 2026-12-20, 11:10 PM PST; final version 2026-12-20, 11:41 PM PST (Pacific time).
Status: COMPLETE.

* **Audited file:** `targets/fiid-matchings/constructor_C.md`, 580 lines, md5 `1287da4902da8ed85cb22299f1baea8e`
  (commit c6f745f7).
* **Audited code:** `targets/fiid-matchings/code_C/`.
* **Independent code:** `targets/fiid-matchings/code_hostile_C/`.
* **Sources:** third-party papers were read from copies in `/tmp` only. `blind_reconstruction_C.md` was not read.
* **Project results relied on:**
  - J1, Proposition 1 of `constructor_A.md` (VALID in `AUDIT.md`).
  - Constructor B's Theorem 3.1, Proposition 4.1, Theorem 6.4 and Corollary 6.5. Hostile audit B found them VALID and blind
    reconstruction B passed; the sheet `problem.tex` marks them as verified.

Below, "B" means `constructor_B.md` and "BKS" means Bowen–Kun–Sabok, arXiv:2106.01988v2.

---

## 0. Verdict summary

**Overall: no theorem of constructor C is wrong.** Every [proved] claim checks out, with these exceptions:

* **C4.1(b)** omits the hypothesis B ≠ 1. As literally stated, the trivial case B = 1 is false.
* **Two parenthetical side remarks** ("the graphing is even Borel bipartite", in C1 and C4(v)) are false. Neither is used.
* **The E4 parenthetical** about the lattice index is inaccurate. The claim E4 itself holds.
* **The citation for (FC)** should be made precise.
* **One novelty sentence in §3** is overstated.

All of these are cosmetic, apart from the missing hypothesis in C4.1(b), which is a one-word fix. The results that rest on B
(C2(b) for p3, the negative half of C2.1(2), C5(b),(c) and C6) are unconditional now that B is verified.

| id | claim (short) | verdict | notes |
|---|---|---|---|
| 1.1 | Cay(Γ,S) bipartite ⟺ homomorphism f: Γ → Z/2 with f(S) = 1 | VALID | |
| L0 | S has an element of finite even order ⇒ FIID PM | VALID | Folklore; the same argument is in the proof of BKS Prop. 9.7. |
| C1 | b₁(Γ) ≥ 2 ⇒ every Cayley graph | VALID | Fix F1: an unused remark is false. |
| C2 | infinite Γ ↠ (Z/2)² ⇒ every Cayley graph | VALID | The four-homomorphism argument is correct. |
| C2(a), (c) | C1 is a special case; finite Γ is trivial | VALID | |
| C2(b) | threshold 2 is sharp (Z × Z/3); p3 has dim 0 and all S work | VALID | The p3 part is B Cor. 6.5 (verified). |
| C2.1(1) | abelian Z^d × ∆ (d ≥ 2, or d = 1 with \|∆\| even) | VALID | This is the PM content of Wei Thm 2(2),(3) (statement checked). |
| N(a), N(b) | nilpotent: not virtually cyclic ⇒ b₁ ≥ 2; virtually cyclic with even torsion ⇒ dim ≥ 2 | VALID | |
| C2.1(2) | nilpotent dichotomy | VALID | The negative half is B Prop. 4.1 (verified). |
| C2.1(3) | BS(1,n), n odd, n ≠ 1 | VALID | |
| C2.1(4) | D_∞ or Z² quotient, products, lamplighters with \|B^{ab}\| even, Z² ⋊_A Z with det(A−I) even | VALID | |
| C2.1(5) | 13 wallpaper groups | VALID | The table was recomputed by two methods (§6). |
| C2.1(6) | 8 of the 10 flat 3-manifold groups; partial coverage of the tricosm and hexacosm | VALID | All ten H₁ values were recomputed from the Conway–Rossetti presentations. |
| §3 "which were not known" | no published result covers non-bipartite Cayley graphs of non-abelian amenable groups | OVERSTATED | Fix F5. |
| C3 | parity criterion, and its b₁ = 1 form | VALID | |
| C3-fail | for BS(1,2) with {a^±, t^±}, C3 and C4 do not apply | VALID | Correct as a statement about the methods. |
| Crit | combined criterion (T)/(A)/(B) | VALID | (B) is B Thm 3.1 / Thm 6.4 (verified). |
| C4 | odd-coset contraction theorem | VALID | Every step (i)–(vii) checked. A need not be normal. Fix F2: an unused remark is false. |
| C4-FC, C4 Rem. (i) | (FC) holds whenever T ∩ A generates A | VALID | Fix F3: precise citation. |
| C4 Rem. (ii), (iii) | f(A) = 0; A = {1} is the one-ended case of BKS 1.4 | VALID | |
| C4′ | lift via J1; CL in the non-amenable case | VALID | |
| C4.1(a) | p3m1/p31m: rotation of order 3 plus glide | VALID | |
| C4.1(b) | lamplighters B ≀ Z, \|B\| odd | VALID after F4 | The literal statement is false for B = 1, where K = Z. |
| C4.1(c) | crystallographic, odd A plus orientation-reversing T′ | VALID | |
| C5 | every Cayley graph of p3m1 and p31m | VALID | The case analysis (a)–(d2) is complete. (b) and (c) are B Thm 3.1 and B Thm 6.4 exactly. |
| C6 | every Cayley graph of all 17 wallpaper groups | VALID | Rests on B (verified). The p6 argument is correct. |
| D | dim H₁(Γ;F₂) table and explicit homomorphisms | VALID | Every homomorphism was checked by hand. Two independent recomputations agree. |
| pg, p2 items | | VALID | |
| E1 | enumeration counts; C4 needed for 147 / 1235 sets | VALID | Reproduced exactly; independent re-implementation agrees (§7). |
| E2 | machine check of the C5 case analysis | VALID | Reproduced exactly. |
| E3 | finite-torus check of C4 | VALID | Reproduced exactly. |
| E4 | in p3m1 no (rotation of order 3, glide) pair in the windows generates | VALID | Fix F7: the stated lattice index "3" is inaccurate (it is 3, 12, 27 or 48). |
| R | Remark R (via BKS Thm 3.3) | VALID | |
| O1 | the listed open examples are not covered by any of the results | VALID (descriptions correct) | |
| §8 | novelty verdicts | VALID, with the nuances in §9 below | |

**Fixes** (details in §10):

* **F1.** C1 hypothesis check: delete "here the graphing is even Borel bipartite (via f)". It is false.
* **F2.** C4(v): delete "(It is even Borel bipartite, via η ↦ the f-colour of its site, but BKS do not need this.)". It is
  false.
* **F3.** Make the (FC) citation precise.
* **F4.** C4.1(b): add the hypothesis B ≠ 1.
* **F5.** Tone down the §3 novelty sentence.
* **F6.** Update "blind reconstruction pending" for B.
* **F7.** Correct the E4 parenthetical.

---

## 1. Item 1: L0, C1, C2, C2(b); BKS Theorem 1.4 hypotheses; use of J1

**(1.1) — VALID.**
* ⇐: a closed walk of length k satisfies s₁⋯s_k = 1, so k ≡ f(1) = 0 (mod 2).
* ⇒: c(γ·) is again a proper 2-colouring, so it equals c or 1 − c. Evaluating at 1 gives c(γx) = c(γ) + c(x).

**L0 — VALID (folklore).**
* The left cosets x⟨s⟩ partition Γ, and each carries the even cycle x, xs, …, xs^{2m−1} (a single edge if m = 1).
* "The perfect matching of the cycle containing {h, hs}, where h has the largest label" is unique, measurable and equivariant.
* The same device (match along an element of even order) is used in the D_∞ case of the proof of BKS Prop. 9.7.

**C1 — VALID.**
* *Step 1.* π(S) spans V = Γ^{ab} ⊗ Q, so two elements of S with Q-independent images exist.
* *Step 2.*
  - Torsion elements have π = 0, so s and t have infinite order.
  - s ≠ t^{±1}, so |T| = 4 and T contains no involution.
  - ψ: H → Z² is well defined and onto, because π(H) = Zπ(s) ⊕ Zπ(t).
* *Step 3.* f = ψ₁ + ψ₂ mod 2 equals 1 on T.
* *Step 4.*
  - H is infinite, and since H ↠ Z², H is not virtually cyclic.
  - Every Z ⋉ ∆ with ∆ finite is virtually cyclic, so H ≇ Z ⋉ ∆.
  - BKS Thm 1.4 (second bullet) applies. It has no amenability or one-endedness hypothesis; its proof uses LN for
    non-amenable H and BKS Cor. 1.2 for amenable H, which is one-ended by E1.
* *Step 5.* J1 is applied to the symmetric subset T ⊆ S. This is exactly J1's hypothesis: T symmetric and nonempty, and
  Cay(⟨T⟩,T) has a ⟨T⟩-FIID PM.

*Defect (F1).* In the hypothesis check, "here the graphing is even Borel bipartite (via f)" is false.
* Suppose c were a measurable proper 2-colouring of the Bernoulli Schreier graphing of (H,T).
* On each orbit, c(h^{-1}ω) = f(h) + ε(ω), because each component is a connected bipartite copy of Cay(H,T), whose only proper
  2-colourings are f and f + 1. Hence c(kζ) = c(ζ) + f(k).
* So c is invariant under ker f, an infinite subgroup. The Bernoulli shift restricted to an infinite subgroup is ergodic
  (indeed mixing), so c is a.e. constant.
* This contradicts c(kζ) = c(ζ) + 1 for f(k) = 1.

BKS's "bipartite" means "no odd cycle" (BKS §1: "bipartite graphs, i.e. graphs which admit no odd cycles"), so the error does
not affect the proof.

**C2 — VALID.**
* ev: Γ → F* is onto, and ev(S) spans F*.
* Elements of odd order have ev = 0, so the chosen s and t have infinite or even order (L0 in the even case).
* Since ev(t^{-1}) = ev(t) ≠ ev(s), we get s ≠ t^{±1}.
* f ↦ (f(s), f(t)) is onto F₂², so some f₀ has f₀(s) = f₀(t) = 1. Then Cay(H,T) is bipartite.
* *The four-homomorphism argument is correct.*
  - Let G = Z ⋉ ∆ with |∆| odd. Any homomorphism G → Z/2 kills ∆, since the image of ∆ has odd order in Z/2. So it factors
    through G/∆ ≅ Z, and Hom(G, Z/2) has exactly two elements.
  - The restrictions to H of the four elements of F with prescribed values on (s,t) are pairwise distinct, since they differ
    on s or t. So |Hom(H, Z/2)| ≥ 4.
  - Hence H ≇ Z ⋉ ∆. H is infinite because s has infinite order.
  - BKS Thm 1.4 (second bullet) and J1 finish.
* The proof also works for finite Γ (then s has even order, and L0 applies), so the hypothesis "Γ infinite" is only cosmetic.

**C2(b) — VALID.**
* S = {(±1,0), (±1,±1)} generates Z × Z/3, is symmetric, and is bipartite via the first coordinate.
* Hom(Z × Z/3, Z/2) = Z/2, so dim H₁ = 1. Z × Z/3 = Z ⋉ (Z/3), so the first bullet of BKS Thm 1.4 says no FIID PM exists.
* p3: H₁(p3) = (Z/3)², so dim H₁(p3;F₂) = 0; recomputed in §6. That all S work is B Cor. 6.5 (verified).

---

## 2. Item 2: C2.1, Lemma N, the nilpotent dichotomy, BS(1,n), item 4, flat 3-manifolds

**C2.1(1) — VALID.**
* dim(Z^d × ∆) ⊗ F₂ = d + dim(∆ ⊗ F₂), and ∆ ⊗ F₂ ≠ 0 iff |∆| is even.
* The citation is checked: Weilacher, Theorem 2 (`/tmp` copy, line 86). (2) covers d = 1: χ′_B = |S| iff |∆| is even. (3)
  covers d ≥ 2: χ′_B = |S|. Each colour class of a Borel |S|-edge-colouring of an |S|-regular graph is a Borel perfect
  matching.

**Lemma N — VALID.**
* *(a)*
  - The commutator maps γ_i/γ_{i+1} × Γ^{ab} → γ_{i+1}/γ_{i+2} are biadditive with generating image; this is standard
    (Robinson 5.2.5).
  - For i = 1 the map is alternating, so γ₂/γ₃ is a quotient of Λ²Γ^{ab}.
  - With b₁ ≤ 1, Λ²(Z^b ⊕ F) = (Z^b ⊗ F) ⊕ Λ²F is finite.
  - Inductively each γ_{i+1}/γ_{i+2} is a quotient of (finite) ⊗ (f.g.), hence finite. So γ₂ is finite.
  - Γ is then finite-by-(Z^b ⊕ F) with b ≤ 1, hence virtually cyclic.
* *(b)*
  - The torsion subgroup τ is finite and normal, and Γ/τ is torsion-free and virtually Z, hence ≅ Z.
  - P (the 2-Sylow subgroup of τ) and O (the odd part) are characteristic in τ, hence normal in Γ.
  - Q = Γ/O ≅ P ⋊ Z, and Q^{ab} = Z ⊕ (P^{ab})_t.
  - t − 1 acts nilpotently on P^{ab} ≠ 0, because its iterates land in images of γ_k(Q), which is eventually 1. So the
    coinvariants are a nonzero 2-group, and dim ≥ 2.

**C2.1(2) — VALID.**
* Γ not virtually cyclic: N(a), then C1.
* Γ virtually cyclic:
  - There is no D_∞ quotient (D_∞ is not nilpotent), so Γ/τ ≅ Z and the extension splits.
  - |τ| even: N(b), then C2.
  - |τ| odd (including τ = 1, Γ = Z): B Prop. 4.1, which covers every Cayley graph of Z ⋉ (odd).

**C2.1(3) — VALID.**
* BS(1,n)^{ab} = Z ⊕ Z/|n − 1|. For n odd and n ≠ 1 this is Z ⊕ (nonzero even cyclic), so dim = 2.
* BS(1,−1) is the Klein-bottle group pg, consistent with §6.

**C2.1(4) — VALID.**
* D_∞^{ab} = (Z/2)².
* Products: each factor contributes an independent homomorphism to Z/2.
* Γ ↠ Z² gives Γ ↠ (Z/2)².
* (B ≀ Z)^{ab} = B^{ab} × Z: the shift coinvariants of ⊕_Z B^{ab} are B^{ab}.
* (Z² ⋊_A Z)^{ab} = Z ⊕ coker(A − I). This cokernel has even order when det(A − I) is even and nonzero, and is infinite when
  det(A − I) = 0.

**C2.1(6) — VALID.** Done independently in `code_hostile_C/h1_platycosms.py`.
* I re-entered the Table 6 presentations of Conway–Rossetti (arXiv:math/0311476, §7; `/tmp` copy) and computed Smith normal
  forms. Results:
  - c1: Z³.
  - c2: Z ⊕ (Z/2)².
  - c3: Z ⊕ Z/3.
  - c4: Z ⊕ Z/2.
  - c6: Z.
  - c22: (Z/4)².
  - +a1: Z² ⊕ Z/2.
  - −a1: Z².
  - +a2: Z ⊕ (Z/2)².
  - −a2: Z ⊕ Z/4.
* These are the constructor's values. The F₂-dimensions are 3, 3, 1, 2, 1, 2, 3, 2, 3, 2, so exactly the tricosm (c3) and the
  hexacosm (c6) have dim 1.
* For these two:
  - Hom(Γ, Z/2) = {0, ψ mod 2}, and the b₁ = 1 form of C3 applies, since Γ^{ab} has no 2-torsion.
  - Because ⟨X,Y⟩ is torsion-free, "⟨S_odd⟩ ∩ ⟨X,Y⟩ ≠ 1" implies "infinite". So the C3 coverage statement is right.
  - The BKS + J1 coverage statement (T bipartite and ⟨T⟩ non-cyclic, hence not Z ⋉ (odd) in a torsion-free group) is right.
  - S = {t^{±1}, X^{±1}} is correctly reported as uncovered. It generates (tXt^{-1} involves Y), it is non-bipartite (every
    f kills X), and its proper symmetric subsets generate Z. The group is torsion-free, so neither L0, C4 nor B Thm 3.1
    applies.

**§3 "Which of these were not known" — OVERSTATED (F5).** "No published result found covers non-bipartite Cayley graphs of
non-abelian amenable groups" is too strong.
* The folklore L0 (used in BKS Prop. 9.7) covers every S containing an element of finite even order.
* BKS Thm 1.4 plus the standard coset lift covers every S containing a symmetric T with Cay(⟨T⟩,T) bipartite and ⟨T⟩ not
  ≅ Z ⋉ (odd). Constructor A shows this lift is routine.
* What is new is the uniform "every S" statement. The new instances are the generating sets S without such a T, or the
  statement for all S at once.

---

## 3. Item 3: C3 and the combined criterion

**C3 — VALID.**
* Finite ⟨T⟩: f maps ⟨T⟩ onto Z/2, so |⟨T⟩| is even. Finite connected regular bipartite graphs have perfect matchings
  (König–Hall). Choosing per coset the lexicographically largest one with respect to the labels is measurable and
  equivariant.
* Infinite ⟨T⟩: BKS Thm 1.4 plus J1.

**b₁ = 1 form — VALID.**
* With Γ^{ab} = Z ⊕ (odd), Hom(Γ, Z/2) = {0, ψ mod 2}.
* For K = ⟨S_odd⟩, K/(K ∩ ker ψ) ≅ ψ(K) ≅ Z.
* So K is virtually cyclic iff K ∩ ker ψ is finite. In that case K ∩ ker ψ is the unique maximal finite normal subgroup:
  every finite normal subgroup maps to a finite subgroup of Z, which is trivial.
* So when K ∩ ker ψ has even order, K ≇ Z ⋉ (odd).
* The two warning examples (t = s³, and t = sc with c central of order 3) are correct.

**C3-fail — VALID.**
* BS(1,2)^{ab} = Z, and T_f = {t^{±1}}.
* The relator tat^{-1}a^{-2} has length 5, so the graph has an odd cycle.
* The group is torsion-free, so C4 gives nothing.

**Crit — VALID.**
* (T) is C3 and L0.
* (A) is C4 plus J1. (A) correctly requires only ⟨T ∩ A⟩ = A, which gives (FC); see §4.4.
* (B) is B Thm 3.1, and B Thm 6.4 plus J1; both verified.
* The group-level statement is correct: CL for non-amenable Γ, C2, and B Prop. 4.1. It is correctly called "not a
  characterisation", by C2(b).

---

## 4. Item 4: Theorem C4 in full

The hypotheses are:
* K is f.g., infinite, amenable and not virtually cyclic.
* T is a finite symmetric generating set with 1 ∉ T.
* A ≤ K is finite of odd order and satisfies (FC).
* f: K → Z/2 has f(T ∖ A) = 1.

**4.1 The site graph Λ — VALID.**
* *(i)* ut ∈ uA iff t ∈ A. So the T∩A-edges stay inside cosets and the T∖A-edges join distinct cosets.
* *(ii) Bipartite.*
  - f is constant on left cosets (f(xa) = f(x), since f(A) = 0 for |A| odd).
  - Every Λ-edge comes from a T∖A-edge, so c(xA) = f(x) is a proper 2-colouring.
* *(iii) Regular.* K acts transitively on left cosets by left multiplication, and preserves Λ. The degree is at most
  |A|·|T∖A| < ∞.
* *(iv) One-ended.*
  - p(x) = xA is onto, and d_Λ(p(x),p(y)) ≤ d_T(x,y).
  - The reverse bound d_T ≤ (δ+1)·d_Λ + δ, with δ = max_{a∈A} d_T(1,a), is correct: ℓ crossings plus ℓ+1 in-coset moves, each
    of length ≤ δ.
  - So p is a quasi-isometry, and by E1 and E2, Λ is one-ended. The constants need not be tracked.

**4.2 The graphing G_D — VALID; exactly the hypotheses of BKS Cor. 1.2.** BKS Cor. 1.2 reads: "Every regular hyperfinite
one-ended bipartite graphing admits a measurable perfect matching." A graphing is "a Borel, locally countable probability
measure preserving graph on a standard probability space" (BKS §2).
* *Orbit picture.*
  - K acts freely on Ω₀ (injective labellings).
  - x ↦ x^{-1}ω is a bijection K → Kω. It maps xA onto A·(x^{-1}ω), because (xa)^{-1}ω = a^{-1}x^{-1}ω.
  - It maps {x, xt} to {η, t^{-1}η}, so Cay(K,T) is isomorphic to the G_T-component of ω.
* *Transversal.*
  - (aη)_b = η_{a^{-1}b}, so aη ∈ D iff η_{a^{-1}} is the strict maximum of η over A.
  - Labels are injective, so exactly one point per A-orbit lies in D.
  - D is Borel, and μ(D) = 1/|A| by exchangeability of the |A| labels (η_a)_{a∈A}.
* *Borel and locally finite.* The neighbours of η are the D-representatives of t·a·η (a ∈ A, t ∈ T∖A): finitely many Borel
  maps composed with the Borel projection to D.
* *Standard probability space.* (D, μ_D), with μ_D = |A|·μ|_D, is a Borel subset of a standard Borel space with a probability
  measure.
* *pmp.*
  - Λ is connected, so the connectedness relation of G_D is E|_D, the restriction of the orbit relation of a pmp action of a
    countable group.
  - Every partial Borel injection whose graph lies in E preserves μ, so every one with graph in E|_D preserves μ_D.
  - The normalisation |A| does not matter.
* *Hyperfinite.* E is μ-hyperfinite on an invariant conull set (Ornstein–Weiss, Connes–Feldman–Weiss), and restricting the
  finite increasing union to D keeps it finite and increasing.
* *Regular, one-ended, bipartite.* Every component of G_D is isomorphic to Λ, by (i)–(iv).
* So G_D satisfies the hypotheses of BKS Cor. 1.2.
* *(vi)* Removing the E-saturation of a null set keeps a conull invariant set. Correct.

*Defect (F2).* The parenthetical "(It is even Borel bipartite, via η ↦ the f-colour of its site, but BKS do not need this.)"
is false.
* "The f-colour of its site" depends on the base point: replacing ω by γω shifts it by f(γ).
* Suppose c were any measurable proper 2-colouring of G_D. Extend it constantly over A-orbits:
  c̃(ζ) := c(D-representative of ζ). As in §1, c̃(kζ) = c̃(ζ) + f(k) for all k ∈ K.
* So c̃ is invariant under the infinite subgroup ker f, and by ergodicity it is a.e. constant. This contradicts
  c̃(kζ) = c̃(ζ) + 1 when f(k) = 1.
* BKS Cor. 1.2 needs only "no odd cycle", so the error is harmless.

**4.3 The lift (vii) — VALID.**
* Root labels: (x^{-1}ω)_1 = ω_x. So distinct points of one K-orbit in Ω₀ have distinct root labels, distinct edges give
  distinct (max, min) pairs, and the "lexicographically largest edge" rule is well defined.
* There are finitely many T∖A-edges between two A-orbits, at most |A|·|T∖A|.
* Each η ∈ D lies in exactly one M_D-edge, so each A-orbit has exactly one outward-matched point ζ_η.
* Inside A·η the G_T-edges are exactly {ζ, tζ} with t ∈ T ∩ A. The map aη ↦ a^{-1} is an isomorphism onto Cay(A, T∩A),
  since taη ↦ a^{-1}t^{-1}.
* A·η ∖ {ζ_η} is a copy of Cay(A, T∩A) with one vertex deleted. By (FC) and vertex-transitivity it has a perfect matching;
  choosing the lexicographically largest one is Borel.
* The union is a perfect matching of G_T on a conull invariant set.
* The equivariance formula M(ω) = {{x, xt} : {x^{-1}ω, t^{-1}x^{-1}ω} chosen} is correct. With y = γ^{-1}x:
  {x, xt} ∈ M(γω) ⟺ {y^{-1}ω, t^{-1}y^{-1}ω} chosen ⟺ {y, yt} ∈ M(ω). So M(γω) = γM(ω).

**4.4 (FC) via Gallai–Edmonds — VALID; precise source (F3).**
* The argument is correct: |A| is odd, so every maximum matching misses a vertex, and by transitivity every vertex is missed
  by some maximum matching.
* A precise citation is Lovász–Plummer, *Matching Theory* (1986), **Theorem 5.5.24(a)**: "If G is connected, has p points and
  is point transitive, then (a) if p is odd, G is factor-critical". Its one-line proof is "by the Gallai–Edmonds Theorem and
  transitivity" (checked in a copy of the book).
* Equivalently: ν(G − v) = ν(G) for all v, so G is factor-critical by **Gallai's lemma** (T. Gallai, Magyar Tud. Akad. Mat.
  Kutató Int. Közl. 8 (1963) 135–139; Lovász–Plummer Theorem 3.1.13). The Gallai–Edmonds structure theorem is Theorem 3.2.1.
* Cay(A, T∩A) is connected iff T ∩ A generates A, and it is vertex-transitive with |A| odd. Remark (i)'s two special cases
  (cliques and cycles) are also correct. A = {1} is the trivial case.

**4.5 Must A be normal? — No (VALID).** Nothing uses normality:
* Λ is defined on left cosets, and K acts on them by left multiplication.
* The A-orbits A·(x^{-1}ω) correspond to left cosets xA.
* f is constant on left cosets because f(A) = 0.
* D is a transversal for the left action of A on Ω₀.

So C4 genuinely goes beyond Weilacher's Corollaries 1–2, which pass to a quotient by a finite *normal* subgroup, and do so for
edge colourings.

**C4′ — VALID.**
* C4 applied to K = ⟨T⟩, then J1.
* If ⟨T⟩ is non-amenable, Γ is non-amenable and CL applies to Cay(Γ,S) directly.

---

## 5. Item 5: Corollary C4.1

**(a) — VALID.**
* g² is the translation by twice the glide vector w ≠ 0.
* rg²r^{-1} is the translation by Rw, and the rotation R by ±120° has no real eigenvector. So ⟨r,g⟩ contains a rank-2 lattice
  and has finite index: it is infinite, amenable and not virtually cyclic.
* A = ⟨r⟩ = {1, r^{±1}} ⊆ T ∪ {1}, so (FC) holds (K₃ minus a vertex).
* f = det is a homomorphism. T ∖ A = {g^{±1}} has det −1.
* C4 plus J1 finish.
* The side remarks are correct: the graph has triangles, so it is non-bipartite; the proper symmetric subsets generate Z/3 or
  Z; in p31m, ⟨r,g⟩ = p31m for the §7 example (rechecked in §7).

**(b) — VALID after F4.**
* The proof uses "⊕_Z B is an infinite torsion subgroup" to show that K is not virtually cyclic. This needs B ≠ 1.
* For B = 1 the statement reads "Cay(Z, {t^{±1}}) has an FIID perfect matching", which is false.
* With |B| ≥ 3 (B odd, nontrivial) everything checks:
  - T ∩ A = S_B generates A = B, so (FC) holds.
  - The exponent of t mod 2 is 1 on t^{±1} and 0 on S_B.
  - K is locally finite-by-Z, hence amenable.
  - Not virtually cyclic: a finite-index C ≅ Z meets every torsion subgroup trivially, so torsion subgroups inject into K/C.
* For B = Z/m (m odd ≥ 3) with S = {a^{±1}, t^{±1}}:
  - K^{ab} = Z × Z/m, so dim H₁(F₂) = 1.
  - The relator a^m has odd length.
  - The proper subsets generate Z/m or Z.
  - So none of the previous criteria apply. "New" is correct.

**(c) — VALID.**
* f = det is a homomorphism on a crystallographic group.
* Elements of odd order have det = 1, so T′ ∩ A = ∅ and T ∖ A = T′, which has det −1.
* T ∩ A = T_A generates A, so (FC) holds.
* Crystallographic of dimension ≥ 2 gives infinite, amenable and not virtually cyclic (it contains Z^n).

---

## 6. Item 6: Theorem C6 and Proposition C5

**The H₁ table (D) — VALID, by two independent methods** (`code_hostile_C/h1_wallpaper.py`, run time 0.08 s).
* *Method 1:* Smith normal forms of the classical Coxeter–Moser presentations of the 17 groups.
* *Method 2:* dim_{F₂} Hom(Γ, Z/2), computed from affine models built from the general-position coordinate triplets of the
  International Tables. Γ/2L is finite, and every homomorphism to Z/2 kills 2L (squares of translations), so a BFS spanning
  tree of the Cayley graph of Γ/2L and the rank of the constraint vectors give the dimension.
* Results:

| group | H₁ | dim H₁(F₂) |
|---|---|---|
| p1 | Z² | 2 |
| p2 | (Z/2)³ | 3 |
| pm | Z ⊕ (Z/2)² | 3 |
| pg | Z ⊕ Z/2 | 2 |
| cm | Z ⊕ Z/2 | 2 |
| pmm | (Z/2)⁴ | 4 |
| pmg | (Z/2)³ | 3 |
| pgg | Z/2 ⊕ Z/4 | 2 |
| cmm | (Z/2)³ | 3 |
| p4 | Z/2 ⊕ Z/4 | 2 |
| p4m | (Z/2)³ | 3 |
| p4g | Z/2 ⊕ Z/4 | 2 |
| p3 | (Z/3)² | 0 |
| p3m1 | Z/2 | 1 |
| p31m | Z/6 | 1 |
| p6 | Z/6 | 1 |
| p6m | (Z/2)² | 2 |

  Both methods agree with each other and with the constructor's column. `code_C/wallpaper.py` reproduces the same column.

* *The explicit homomorphisms were checked by hand.*
  - cm: f₂(M,v) = v₁ + v₂ is additive because swap preserves v₁ + v₂. It is independent of det on {swap, e₁}.
  - pg: f₁ = 2v₂ is additive because M fixes the second coordinate. f₂ = v₁ mod 2 is additive because (Mv′)₁ = ±v′₁ with
    v′₁ ∈ Z. The values on g and e₁ are (1,0) and (0,1).
  - p4: f₂ = v₁ + v₂ mod 2 is additive because R₄ preserves the parity of the sum. Together with the point-group parity this
    gives dim ≥ 2.
  - p2 and pm: P acts trivially on Z²/2Z².
  - The D₂, D₄ and D₆ groups: the point group abelianises to (Z/2)².

**p6 — VALID.**
* The linear parts of S generate the point group Z/6, and the odd-order elements of Z/6 generate only Z/3. So some s ∈ S has
  linear part of order 2 or 6.
* An affine map whose linear part is a rotation R ≠ I has a fixed point, since R − I is invertible. So it is a rotation of the
  same order, which is even. L0 applies.

**p3** is B Cor. 6.5 (verified).

**C5 — VALID; the case analysis is complete and correct.**
* *Element types.* Point group D₃: an element is a translation, a rotation of order 3 (linear part R₃^{±1}), or has a
  reflection as linear part, in which case it is a reflection or a glide.
* *Γ⁺ ≅ p3.* Both groups have Γ⁺ = L ⋊ C₃ with L the hexagonal lattice, and the extension is symmorphic. The affine
  identification maps rotations to rotations and translations to translations.
* *(a) A reflection lies in S:* L0.
* *(b) Two rotations r, r′ with different centres:*
  - If the linear parts are equal, rr′^{-1} is a translation, nontrivial because r ≠ r′.
  - If they are inverse, rr′ is a translation, nontrivial because r′ ≠ r^{-1} (r^{-1} has the same centre as r).
  - {r^{±1}}, {r′^{±1}} ⊆ S. This is exactly the hypothesis of B Thm 3.1 with A = ⟨r⟩ and B = ⟨r′⟩.
* *(c) A rotation and a translation lie in S:* exactly B Thm 6.4. Transport it through Γ⁺ ≅ p3, then apply J1. (B Cor. 6.5 is
  the same input.) So **(c) reduces to B Thm 6.4**, as claimed.
* *(d) Otherwise.* The rotations in S share one centre, so they are among {r^{±1}}.
  - *(d1)* S ∖ {r^{±1}} consists of glides (no reflections, no translations, no other rotations) and is nonempty, since
    ⟨r⟩ ≠ Γ. Then C4.1(a) plus J1.
  - *(d2)* S has no rotation, so S consists of translations and glides.
    + The linear parts generate D₃, so two glides g, h with different reflection parts exist. Then g ≠ h^{±1}, because
      h^{-1} has the same linear part as h, and |T| = 4.
    + det makes Cay(⟨g,h⟩, T) bipartite.
    + gh has linear part a product of two distinct reflections, a rotation of order 3, so gh is a rotation of order 3.
      Conjugating g² ≠ 1 by it gives a second independent translation. So the rank is 2, and ⟨g,h⟩ is infinite and not
      virtually cyclic, hence not Z ⋉ (odd).
    + BKS Thm 1.4 plus J1.

**C6 — VALID.** The count is right: 13 groups by C2, p6 by L0, p3 by B, and p3m1/p31m by C5.

---

## 7. Item 7: numerics

**Reruns of `code_C/`.** Each ran with at most 2 cores (`taskset`, one core per job) under `nice -n 10`; logs are in
`/tmp/hostC/`. All exited 0 and reproduce the constructor's §7 numbers exactly.

* `wallpaper.py` reproduces the dim column above and the |H₁(Γ/nZ²)| lists.
* `enumerate_gensets.py` (R = 1):
  - 64 625 generating sets, of which 64 478 are covered by known results and 147 by C4 only. All 147 are in p31m: 103 of type
    (glide, rot3) and 44 of type (glide, glide, rot3). 0 are uncovered.
  - Per group: p1 9, p2 145, pm 77, pg 122, cm 108, pmm 0, pmg 884, pgg 1350, cmm 832, p4 953, p4m 4664, p4g 11 267, p3 468,
    p3m1 3864, p31m 4267, p6 4923, p6m 30 692.
* `run_R2.py p31m p3m1` (R = 2):
  - p31m: 88 510 sets, 1235 by C4 only (745 + 490).
  - p3m1: 66 805 sets, all covered by known results.
  - 0 are uncovered.
* `check_C5_cases.py` (R = 1 and R = 2): the case counts are exactly the constructor's, for example p31m at R = 1: (a) 1620,
  (b) 649, (c) 552, (d1) 921, (d2) 525. 0 failures.
* `torus_check.py`: on p31m/nZ² for n = 2, 3, 4, 6 and both examples, the site graph is bipartite and regular, a site
  perfect matching exists, and the lift is a perfect matching of the non-bipartite quotient Cayley graph. ALL OK.

**Independent code (`code_hostile_C/`).**
* *`h1_wallpaper.py`.* The two H₁ methods of §6. ALL AGREE.
* *`h1_platycosms.py`.* Smith normal forms of the ten Conway–Rossetti presentations. ALL MATCH (§2).
* *`enum_independent.py`.* Independent subgroup machinery:
  - point-group closure;
  - Schreier generators from a BFS transversal;
  - Hermite normal form of the lattice;
  - the generation test;
  - homomorphism existence via 2-colouring of the finite quotient K/2L_K (every homomorphism to Z/2 kills squares of
    translations);
  - involution and abelian tests.

  It also has independent implementations of the criteria E, B31, BKS, WEI, BP3, C4 and "known". The coordinates of the group
  generators were copied from code_C's tables, but these models are cross-checked by the H₁ agreement above. Results:
  - *R = 1, generating-set counts for all 17 groups:* exactly code_C's per-group counts (total 64 625). Run time 190 s.
  - *R = 1, full classification for p31m and p3m1:* p31m has 4267 sets, 147 C4-only (44 + 103) and 0 uncovered; p3m1 has 3864
    sets, all known. Run time 85 s.
  - *R = 2, full classification for p31m:* 88 510 sets, 87 275 covered by known results, 1235 C4-only (745 of type
    (glide, rot3) and 490 of type (glide, glide, rot3)), 0 uncovered. This is exactly the constructor's result. Run time
    934 s on one core.
* *`check_E4.py` (claim E4).* Over all (rotation of order 3, glide) pairs in the windows:
  - **p3m1:** no pair generates the group, at R = 1 (324 pairs) or R = 2 (3000 pairs). All the subgroups have point group of
    order 6, and the lattice index is 3 or 12 at R = 1, and 3, 12, 27 or 48 at R = 2.
  - **p31m:** for contrast, 308 pairs at R = 1 and 2068 at R = 2 generate.

  So E4 holds, but the constructor's parenthetical "(they generate a subgroup whose lattice has index 3)" is inaccurate; the
  index is always a multiple of 3 (F7).

---

## 8. Item 8: Remark R — VALID

* *⇒:* τ = 1_M, and P_τ = M has only single-edge components.
* *⇐:*
  - P_τ, transported to the Bernoulli shift, is a Borel subgraph of the Schreier graphing. Its connectedness relation is a
    subrelation of a pmp, a.e. hyperfinite relation, so it is a locally finite graphing.
  - It has no odd cycle, so it is bipartite in the BKS sense.
  - τ is a measurable perfect fractional 1-matching of it: the edges with τ = 0 were removed, so the vertex sums are unchanged.
* *BKS Def. 3.2.* supp(τ, c) = {e : 0 < τ(e) < c(e)}. For c ≡ 1 this is P_τ minus the edges with τ = 1. Such an edge has τ = 0
  on all other edges at its endpoints, so it is a whole component of P_τ.
* Hence supp(τ,1) is a union of components of P_τ, so it is hyperfinite and nowhere two-ended (by hypothesis on P_τ).
* The hypotheses of BKS Thm 3.3 are met:
  - G = P_τ is bipartite;
  - f ≡ 1 is integrable;
  - c ≡ 1 is measurable;
  - the quoted text matches BKS.
* The resulting σ is N-valued, bounded by 1, and has vertex sums 1, so it is a measurable perfect matching. BKS p. 6 converts
  it into an FIID one.
* The deterministic-F remark is correct: Γ-invariant edge sets are unions of generator classes. The remark about the equal
  density of the colour classes is a heuristic and is tagged as such.

---

## 9. Item 9: novelty and credit

**Search.**
* *Full texts (`/tmp` copies):*
  - BKS, LN, CL, Weilacher.
  - Bencs–Hrušková–Tóth (arXiv:2101.12577).
  - Kun–Tóth (2512.17071).
  - Bernshteyn–Bowen–Weilacher (2606.11558).
  - Murray (2501.07352 and 2612.10338).
  - Bowen–Girão–Jardón-Sánchez–Terlov (2509.15000).
  - Bowen–Poulin–Zomback (2210.14300).
  - Thornton (2011.14604): Aut-FIID Cayley diagrams; its Theorem 4.4 on torsion-free nilpotent groups concerns Aut-factors
    and is unrelated to Γ-FIID matchings.
  - Bowen–Chan–Weilacher on measurable regular subgraphs.
* *arXiv keyword searches.* Abstracts for "perfect matching" combined with "factor of iid", "Cayley", "graphing", "Borel",
  "measurable" and "one-ended", 2009–2026.

**Findings.**
* No source states C1, C2 or the (Z/2)² criterion, the nilpotent dichotomy, or the coset contraction C4.
* Weilacher's Corollaries 1–2 contract a finite *normal* subgroup, and only for edge colourings (in Corollary 2, Cay(∆,S₁)
  must be class 1, which forces |∆| even).
* Bencs–Hrušková–Tóth give FIID perfect matchings only for Z^d-lattices (their Cor. 5.2, §4, Prop. 5.5).
* I found no FIID or measurable perfect matching for a non-bipartite Cayley graph of p31m, p3m1 or a lamplighter with odd
  lamps.

**Proposed credit lines.**
* **L0:** folklore; the same device appears in the proof of BKS Prop. 9.7.
* **C1, C2:** not found in print as stated, but routine: short consequences of BKS Theorem 1.4 and the coset lift J1. The
  four-homomorphism argument is the only extra step. The abelian case is contained in Weilacher's Theorem 2.
* **Nilpotent dichotomy C2.1(2):** new as stated. The ingredients are standard (Lemma N), C1/C2, and the odd two-ended
  obstruction (BKS Thm 1.4 for bipartite S; B Prop. 4.1 for all S, known in substance from BKS Lemma 9.1(i) / Prop. 9.7 and
  Weilacher Prop. 1).
* **C4:** new as far as we can tell. The finite combinatorics is classical: removing one vertex from each factor-critical
  piece, as in Gallai–Edmonds and the shrinking of factor-critical blossoms. The measurable input is BKS Cor. 1.2, applied to a
  graphing on a Borel transversal of the orbits of a possibly non-normal finite subgroup of odd order.
* **C4.1(a)–(c), C5, C6:** new applications. C6 combines C2, L0, C4 and B. All are partial positive answers to BKS
  Question 1.5.
* **Remark R:** a direct specialisation of BKS Theorem 3.3, to be credited to BKS.

---

## 10. Fixes for `constructor_C.md`

* **F1 (§2, hypothesis check, "Bipartite?").** Delete "here the graphing is even Borel bipartite (via f)". It is false: a
  measurable 2-colouring would be invariant under ker f, hence constant (§1). Harmless.
* **F2 (§5, proof of C4, step (v), last bullet).** Delete "(It is even Borel bipartite, via η ↦ the f-colour of its site, but
  BKS do not need this.)". It is false for the same reason (§4.2). Harmless.
* **F3 (§5, Remark (i), and ledger C4-FC).** Replace "Lovász–Plummer, *Matching Theory*, §3.2" with: Lovász–Plummer,
  *Matching Theory* (1986), Theorem 5.5.24(a) (a connected point-transitive graph of odd order is factor-critical);
  equivalently Gallai's lemma (Gallai 1963; Lovász–Plummer Theorem 3.1.13), with the Gallai–Edmonds theorem as Theorem 3.2.1.
* **F4 (§5, C4.1(b), and ledger).** Add "B ≠ 1" (that is, |B| odd and ≥ 3). For B = 1 the statement is about
  Cay(Z, {t^{±1}}), which has no FIID perfect matching, and the proof's step "⊕_Z B is infinite" fails.
* **F5 (§3, "Which of these were not known").** Replace the first sentence with something like:

  > Known results already cover many non-bipartite Cayley graphs of non-abelian amenable groups: any S containing an element
  > of finite even order (L0, folklore), or containing a symmetric T with Cay(⟨T⟩,T) bipartite and ⟨T⟩ not ≅ Z ⋉ (odd)
  > (BKS Thm 1.4 plus the coset lift). What is new is that for these groups such a T exists for *every* S.

  Then call the listed instances "new as uniform statements over all S".
* **F6 (lines 8, 117 and 380).** Replace "blind reconstruction pending" with "blind reconstruction B passed". Then mark C2(b)
  for p3, the negative half of C2.1(2), C5 and C6 as resting on verified project results rather than "conditional".
* **F7 (§7, E4 parenthetical).** Replace "(they generate a subgroup whose lattice has index 3)" with "(the lattice of ⟨r,g⟩
  has index divisible by 3: 3 or 12 at R = 1; 3, 12, 27 or 48 at R = 2)".

---

## 11. Files

* `code_hostile_C/h1_wallpaper.py`: H₁ of the 17 wallpaper groups, by two methods.
* `code_hostile_C/h1_platycosms.py`: H₁ of the 10 platycosms.
* `code_hostile_C/enum_independent.py`: independent enumeration.
  - Usage: `python3 -B enum_independent.py R group…` or `python3 -B enum_independent.py R --count-only`.
* `code_hostile_C/check_E4.py`: the E4 check.

All scripts use exact integer and rational arithmetic and only the Python standard library.

---

## Suggested sheet wording

This section states only what this audit found VALID, with fix F4 applied. It is LaTeX for `problems/N196-…/problem.tex`.

**New item (4)**, after item (3) in the list under "Answer (partial)":

```latex
\item[(4)] \emph{Groups with a $(\Z/2)^2$ quotient, odd finite subgroups, and all wallpaper groups.}
(a) If an infinite finitely generated group $\Gamma$ surjects onto $(\Z/2)^2$ (that is,
$\dim_{\mathbb{F}_2}H_1(\Gamma;\mathbb{F}_2)\ge2$), then every Cayley graph of $\Gamma$ has an FIID perfect matching. Hence:
for an infinite finitely generated nilpotent group $\Gamma$, every Cayley graph has one unless $\Gamma\cong\Z\ltimes\Delta$
with $|\Delta|$ odd, in which case none has. Every Cayley graph of each of the following has one: $BS(1,n)$ for odd
$n\neq1$; $13$ of the $17$ wallpaper groups; and $8$ of the $10$ closed flat $3$-manifold groups (all but the tricosm and
hexacosm groups).
(b) Let $K=\langle T\rangle$ be infinite, amenable and not virtually cyclic, let $A\le K$ be a finite subgroup of odd order
generated by $T\cap A$ (not necessarily normal), and let $f\colon K\to\Z/2$ be a homomorphism with $f\equiv1$ on
$T\setminus A$. Then $\mathrm{Cay}(K,T)$, and hence every $\mathrm{Cay}(\Gamma,S)$ with $S\supseteq T$, has an FIID
perfect matching. Examples: $\mathrm{Cay}(\langle r,g\rangle,\{r^{\pm1},g^{\pm1}\})$ for a rotation $r$ of order $3$ and a
glide reflection $g$ in $p31m$ or $p3m1$; and the lamplighters $B\wr\Z$ with $B\neq1$ of odd order and generators
$S_B\cup\{t^{\pm1}\}$, for instance $\Z/3\wr\Z$ with $\{a^{\pm1},t^{\pm1}\}$, which is non-bipartite and has
$\dim H_1(\,\cdot\,;\mathbb{F}_2)=1$.
(c) Every Cayley graph of every one of the $17$ wallpaper groups has an FIID perfect matching.
```

**Proof in brief and credit**, appended after the proof of (3):

```latex
(4): for (a), choose $s,t\in S$ whose images in $\mathrm{Hom}(\Gamma,\Z/2)^*$ are independent. If one of them has finite
order, that order is even and one matches along it. Otherwise $\mathrm{Cay}(\langle s,t\rangle,\{s^{\pm1},t^{\pm1}\})$ is
bipartite. Moreover $\langle s,t\rangle$ has four homomorphisms to $\Z/2$, while $\Z\ltimes(\text{odd})$ has two, so
\cite[Theorem~1.4]{BKS} and the coset lift apply. For nilpotent groups: if $b_1\le1$ the group is virtually cyclic; a
virtually cyclic nilpotent group whose torsion has even order surjects onto $(\Z/2)^2$; and the odd case is (3).
For (b), contract the left cosets of $A$: the coset graph is vertex-transitive, bipartite via $f$ and one-ended. Realise it
as a graphing on a Borel transversal of the $A$-orbits of the Bernoulli shift; \cite[Corollary~1.2]{BKS} gives a
measurable perfect matching of it. Each coset minus one point has a perfect matching, because a connected
vertex-transitive graph of odd order is factor-critical \cite[Theorem~5.5.24]{LP}.
For (c), (a) covers $13$ groups, and in $p6$ every generating set contains a rotation of even order. $p3$ is (2). In $p3m1$
and $p31m$ a case analysis reduces every $S$ to one of: a reflection; (1), via two rotations with different centres; (2),
via a rotation and a translation; (b), via a rotation and a glide; or two glides with different reflection parts, which
span a subgraph that is bipartite via orientation, so \cite[Theorem~1.4]{BKS} and the coset lift apply.
\emph{Credit for (4).} (a) was not found in print as stated, but it is a short consequence of \cite[Theorem~1.4]{BKS}; its
abelian case is contained in \cite[Theorem~2]{Wei}. (b) and (c) are new as far as we can tell (\cite[Corollaries~1--2]{Wei}
pass to quotients by finite \emph{normal} subgroups, for edge colourings).
```

**Updates elsewhere on the sheet.**

* *Bold answer sentence:* add "every Cayley graph of every wallpaper group, and of every infinite group surjecting onto
  $(\Z/2)^2$, admits one".
* *"Still open" paragraph:* add "smallest uncovered examples include $BS(1,2)$ with $\{a^{\pm1},t^{\pm1}\}$ and the tricosm
  and hexacosm groups $\Z^2\rtimes_\rho\Z$ ($\rho$ of order $3$ or $6$) with $\{t^{\pm1},e_1^{\pm1}\}$".
* *Bibliography:* add
  `\bibitem{LP} L.~Lov\'asz, M.~D.~Plummer, \emph{Matching Theory}, Ann.\ Discrete Math.\ \textbf{29}, 1986.` and
  `\bibitem{CR} J.~H.~Conway, J.~P.~Rossetti, \emph{Describing the platycosms}, arXiv:math/0311476.` The second is the source
  of the flat-manifold $H_1$ values.
* *Audit record line:* add "constructor C and hostile audit C".
