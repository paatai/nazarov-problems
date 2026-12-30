Curated by Paata Ivanisvili

# N054, target cauchy-transform-zero-7: hostile audit of Theorem D (all finite positive solutions)

Audited text: `EX/n054_7D_audit_version.md` (md5 11e95874bd33d9cf2157cc1e9907804d, version 1.1). Definitions: `EX/n054_7_DEFINITIONS_V2.md` ("Def."). Started 30 December 2026, 04:51 PT; finished 05:02 PT.
Not read: other reports on A2, B2, D. Theorems A' ([A2]) and B' ([B2]) are taken as given; I read both texts and checked every quotation, the hypotheses, and that the mutual use of [A2] and [B2] is not a circle ([A2], 4.4 needs (N) = Lemma 13'; its proof in [B2], 3.2 uses only [A2], Lemma B, which does not need (N)).

## 0. Verdict: VALID WITH FIXES (given A' and B')
- **(a), (b), (c), (d), (e) and the Corollary: the statements are right and the proofs are complete** up to the small completions 2 to 5 below. (e) (Section 6), which nobody else had read: VALID; own derivation in D1.
- **One false sentence, in the summary after the Corollary (line 17):** "every choice occurs" is true for solutions off their atoms, but false for solutions (Fix 1). This matters, because it is the sentence that would be used for presentation.
- **Non-circular?** Yes, in the exact sense of Section 4; at the atoms the condition is the equation itself in other coordinates.

## 1. Table of steps
| step | what I checked | result |
|---|---|---|
| 1.1, pair → solution | (B2'), Lemma 13', Lemma 2' with k_0; atoms and masses; (T) ⇒ (T0), also on A by (G6) | ok |
| 1.1, well defined, injective | equivalent pairs give the same ν; Prop. 4' (needs (T0), (N), k_0 = 0: all true) gives one rotation for lines, τ and J | ok |
| 1.1, onto; balance | Theorem A' has exactly the hypothesis "solution off its atoms"; 5.1 of [A2] | ok |
| 1.1, z → az+b | (E3) and (E5') for aZ+b; no rotation of S is needed now, because (E5) is gone | ok |
| 1.2, all four parts of (d) | J(v_0,w) < t ⟺ e(w) ∈ D_t; both inclusions for D_t; see D2 | ok |
| 2, f | definition at atoms (same index), measurability | ok |
| 2.1 | B(0,R) lies in one component of {U_1 < u_R}; the lines through it form one class; Lemma B for Z_2 | ok |
| 2.2 | [C], Lemma 1 is local; "g is bounded" is replaced by 2.1 | ok |
| 3.1 | locally finite length, unbounded Γ; atoms have density 0 at H¹-a.e. x ∈ Γ | ok, Fix 3 |
| 3.2, 3.3 | BV argument with "χ = 1 ⇒ ν_1 = 0"; [C], Lemma 4 never uses compactness of supp ν_1; flux equality | ok |
| 3.4 | f entire and injective ⇒ affine; transport of C_r | ok |
| 4.1 | (L4) for conj Z(u,−v): two reversals of the orientation; r removed by v → v+r/2 | ok |
| 4.2, monotonicity | (G4), and (G5) if v or w is in A_j; H* = −∞ on whole intervals between points of A_j | ok |
| 4.2, Z_R | (E2) with classes I ∪ (−I), also for I adjacent to 0 or πm; (E4') at the channels; (E5') | ok, Fix 2 |
| 5.1 | (G3)–(G5), (T) for the comb with one atom | ok |
| 5.2, 5.3 | involution, Y a disc, Y hyperbolic, f² = g: both coverings send both generators to 1 ∈ Z/2 | ok, Fix 4 |
| 5.4 | the curves are in the support; 2k bounded components | ok |
| 6.1 | (G2), (G6), (E1)–(E5'), Lemma J for an arbitrary system of lines | ok, Fix 5 |
| 6.2–6.6 | see D1 | ok |

## 2. Fixes

**Fix 1 (necessary; line 17, "In the words of the sheet", and 7.1).** The sentence speaks of the measures with C(ν) = 0 ν-a.e., so of solutions, and says of the data (1), (2) "every choice occurs". With atoms this is false: for S = A_1 ∪ A_2 (two arcs, J = h on A_1×A_2) every embedding gives two point masses, which are never in equilibrium; and by [B2], Theorem F(b), no comb in which an isolated A_j is one arc of S, A_j ≠ S, has a balanced embedding. *Text:*
> (2) levels H, J with the rules (G1)–(G6) and the condition (T). *Every choice of (1) and (2) occurs for a solution off its atoms.* If there are atoms, it occurs for a solution if and only if the comb has a balanced embedding. This is a real restriction: two atoms alone do not have one, nor does a comb in which an isolated A_j is one arc of S and not all of S ([B2], Theorem F(b)). For finite combs it is the vanishing of n complex numbers that the comb determines ([B2], Theorem F(a)); in general no condition on the comb is known that decides it.

In 7.1 write "τ, H, J are chosen freely, up to the rules and (T), if only the equation off the atoms is asked for".

**Fix 2 (to be completed; 4.2, last paragraph).** ν_R is first the measure of the sheet, then e_*(dv/2π). *Text:*
> Let ν' = e_*(dv/2π), e the end map of Z_R. By [A2], Lemma 1', Cν' = 1/∂_uZ_R∘Z_R^{−1} = W' = Cν_R a.e. in the upper half-plane, and by reflection in the lower one. So ν' = π^{−1}∂̄Cν' = ν_R.

**Fix 3 (to be completed; 3.1).** The bound "length ≥ s" for unbounded Γ uses the boundary bumping theorem, which is for compact connected sets. *Text:*
> If Γ is unbounded, Γ ∪ {∞} is a compact connected subset of the sphere. So for x ∈ Γ and every s with Γ ⊄ B(x,s) the component of x in Γ ∩ cl B(x,s) meets the circle |z−x| = s, and its length is at least s. (If Γ is one point, ν is a point mass, and (b) is trivial.)

**Fix 4 (to be completed; 5.2, "Y is simply connected").** The homotopy argument for infinitely many foldings at once is only asserted; the I_k are open, not closed. *Text:*
> Let I_1, I_2, … be the components of B^+∖C^+, Y_0 = Y∖⋃(I_n/τ), Y_n = Y_{n−1} ∪ (I_n/τ). Y_0 consists of two discs, about P and about Q, glued along one open arc; it is simply connected. I_n/τ has in Y an open neighbourhood V_n that is a disc, the folded image of a one-sided neighbourhood of I_n, and V_n ∩ Y_{n−1} is this one-sided neighbourhood without I_n, again a disc. By van Kampen's theorem Y_n is simply connected. Y is the union of the increasing open sets Y_n, so it is simply connected. It is not compact, since C^+ is left out.

**Fix 5 (to be completed; 6.1).** "Z has (E1)–(E3) …" and "[A2], Lemma J holds" are right, but Lemma J is stated in [A2] for an embedding of a comb with (N), and its proof quotes Lemma 2'. For a measure "about which nothing else is known" the inputs should be listed. *Text:*
> (i) By (L1) Z_u = 1/F(Z) is finite and not 0 a.e. on Ω. (L3), applied to φ|F|^{−2}1_{F≠0}, gives ∫∫φ(Z)|Z_u|²du dv = ∫φ1_{F≠0}dA ≤ ∫φ dA, that is (E3); (L3) also gives F = 0 a.e. off Z(Ω). (ii) (E5') with K = 0 is U ≤ m log(1+|z|), as U(Z(u,v)) = u. (iii) By (T) and (G6) (T0) holds. So 2.1 of [A2] applies: there are the level curves c_{t,C}, and Z is injective off a null set. (iv) U = t on c_{t,C}, because U(Z(t,v)) = t. (v) By the definition of J_U a class of level t is C = {w : e(w) ∈ D}, D a component of {U < t}; for v ∈ C the line below the level t is connected, lies in {U < t} and tends to e(v) ∈ D; so it lies in D. Besides (i)–(v) the proof of Lemma J uses only (Q3)(b) and |{U = t}| = 0, which holds for all but countably many t.

**Fix 6 (cosmetic).**
1. There is no "Theorem B2'" in [B2]; write "(B2') of Theorem B'" and "Lemma 13'".
2. (a): add "pairs that agree a.e. are identified".
3. (d): "bounded from above" means: J ≤ B for a.e. (v,w). In 1.2 say that the statements do not change if a constant is added to J.
4. 6.5: "so their interiors are disjoint": as the sides do not cross and the corners are different, all three corners of the second triangle lie in one component of S without the corners of the first one.
5. Summary, (3): "(E1)–(E3)" should be "(E1)–(E3), (E4'), (E5')": the gluing and the growth at ∞ are part of the definition.
6. After (e) a remark is useful: *none of the first, third and fourth condition can be omitted.* First: the natural measure of a Cantor set on a line with 2^n intervals of length l_n, Σ2^{−n}log(1/l_n) = ∞; it has no atoms, U = −∞ on its support, it has a system of lines, S∖A is empty, so the third and fourth condition are void, and it is no solution. Third: the uniform measure on a circle. Fourth: a measure on a line with H > −∞ a.e. whose comb-like domain does not have (T).

## 3. The points that decide the validity (own derivations)

### D1. Section 6: one crossing lemma gives (G3), (G4), (G5)
**Lemma.** Let (H,Z) be a system of lines with (T0), J = J_U(e(·),e(·)). Let v, v', w, w' be different typical numbers, {v,v'} separating w and w'. Suppose that v, v' have the same end, or lie in one class C_1 of a level u; that w, w' have the same end, or lie in one class C_2 of the level u; that C_1 ≠ C_2, respectively v ∉ C_2; and that J = s on {v,v'}×{w,w'}. *Then a closed line of v or v' and a closed line of w or w' pass through one and the same point at the level s.*
*Proof.* Let t > s be a good level. All four numbers lie in one class of level t; its curve c is a Jordan curve around the component D, and the four points Z(t,·) lie on c in the cyclic order of S. Join Z(t,v), Z(t,v') in D by the two lines below t and, in the class case, by an arc in the component D_1 of {U < u}, reached at a level below u; the same for w, w' (D_2). The two sets meet, since cl D is a closed disc. They do not meet on the arcs in D_1, D_2: D_1 ∩ D_2 = ∅, and a line that has a point in D_2 below the level u ends in D_2. So two lines meet at a level u_0 ≤ t, and u_0 ≥ s because J ≤ u_0 for lines with a common point at the level u_0. Let t ↓ s along good levels; the closed lines are continuous at s, since all ends have levels ≤ s. ∎
*(G4)* (v' = τ(v), same end; w, w' in C_2): for fixed v the common point is Z(s,v) or Z(s,τ(v)), and a.e. line avoids two given points. *(G5)* (both in classes, J = s on C_1×C_2): by Fubini there would be a fixed w such that lines of a set of positive length pass through Z(s,w). *(G3)* (both with the same end): for fixed v either |{w : J(v,w) = s}| > 0, which happens for countably many s, and then the point is again fixed; or H(w) = s by (T0), the common point is e(w), and a.e. closed line of v avoids e(w), because ∫ν(g_v)dv = ∫|{v : p ∈ g_v}|dν(p) = 0. The same with τ∘τ in place of τ; if τ∘τ ≠ id on a set of positive length, there would be infinitely many disjoint inscribed triangles of area ≥ c > 0. So (G1) holds. ∎
Nothing in this argument uses C(ν) = 0. (T) enters only through (T0), and then in (B2').

### D2. Theorem D(d): what J says about distances
Let k_0 = 0, v_0 typical, y = e(v_0), D_t the component of {U < t} that contains y.
*Key equivalence:* J(v_0,w) < t ⟺ e(w) ∈ D_t. (⇒ is the definition. ⇐: join y and e(w) in D_t by a curve; U is upper semicontinuous, so its maximum there is some t' < t.) So (d) is a statement about the size of D_t:
- *t → ∞:* B(0,e^{t/m}−1) ⊂ D_t if t > m log(1+|y|), from U ≤ m log(1+|z|); and D_t ⊂ B(0,2e^{4t/m}) for large t, from the capacity estimate. Hence ν(ℂ∖D_t) = 0 for some t ⟺ supp ν compact, and ∫^∞ν(ℂ∖D_t)dt < ∞ ⟺ ∫log^+|w|dν < ∞; the left integral is (2π)^{−1}∫(J(v_0,w)−t_0)^+dw.
- *t → −∞, v_0 ∈ A_j:* B(x_j,e^{(t−b)/m_j}) ⊂ D_t for t ≤ b always; D_t ⊂ B(x_j,b''e^{t/m_j}) for small t if ∫_{w≠x_j}dν(w)/|w−x_j| < ∞ (∫log^+(1/|w−x_j|)dν < ∞ over w ≠ x_j is enough). The first inclusion gives |e(w)−x_j| ≥ min(1,e^{(J−b)/m_j}), so ∫_{S∖A_j}e^{−J/m_j}dw < ∞ ⇒ ∫_{w≠x_j}dν(w)/|w−x_j| < ∞. The second one gives |e(w)−x_j| ≤ b''e^{J/m_j} where J is small, that is, the converse.
The exponent 1/m_j is right, since D_t is a disc of radius e^{(t−const)/m_j}(1+o(1)) if x_j is isolated. By the ultrametric inequality one v_0 decides for a.e. v (J(v,v_0) < ∞; for v, v_0 ∈ A_j J(v,·) = J(v_0,·)).

### D3. Why (b) survives atoms and unbounded supports
In the audit of Theorem C compactness of supp ν was used only for "Z_2 is bounded on {u ≤ c}", so that f is bounded on bounded sets. Now {u ≤ c} is replaced by one *class*: U_1 ≤ m log(1+|z|) puts B(0,R) into one component of {U_1 < u_R}, all lines through B(0,R) belong to one class C* of J, and Z_2 is bounded on C*×{u ≤ u_R}, because the level curve of Z_2 for C* is compact and U_2 is bounded above by its value there on the part below (Lemma B). This uses that J, not only H, is common to ν_1 and ν_2. At an atom nothing is needed: a point has length 0, and f is bounded near it. The normalization f(z)/z → 1 at ∞, which is lost, is replaced by "entire and injective ⇒ affine".

## 4. Is the description of all solutions non-circular? (short neutral answer)
**Yes: no condition in the list refers to ν, to its potential, or to any measure that is already known to be a solution (only length on S and area in ℂ occur).**
- *Comb:* Def., lines 6–11, (G1)–(G6), (T), (T0). Only measurable functions H, J on S, S×S and the map τ.
- *Embedding:* Def., lines 12–15, (E1), (E2), (E3), (E4'), (E5'). Only Z, the comb, and area in ℂ. [(C3)–(C5), (E1), (E3) are quoted from version 1 of the definitions; there they do not mention a measure either.]
- *Balance:* Def., lines 22–23. Only the end map e of Z and the points x_j.
- ν is defined afterwards, ν_P = e_*(dv/2π) (D, line 9). That ν_P is a solution is a theorem ((B2')); that every comb has an embedding is (B1'); that nothing is missing is Theorem A'. The notions "system of lines" and "comb of ν" (Def., lines 18–21) do refer to a measure and its potential; they are used in the proofs that the map P → ν_P is onto and injective, and in (b)–(e), not in the list.
- *(e)* (D, line 13) has conditions on an *arbitrary* finite ν ≥ 0: U finite, lines, τ, (T). C(ν) = 0 does not occur among them, except as balance at the atoms.

**Three facts that a presentation should not hide.**
1. *At the atoms the condition is the equation itself:* ∫_{|e(v)−x_j|>r}dv/(x_j−e(v)) = 2πC_r(ν)(x_j) ([A2], 5.1). For purely atomic measures the theorem contains nothing else (D, 7.3, line 77). Off the atoms the equation has been replaced by τ and (T).
2. *The embedding contains the measure:* ν is read off Z. (b) says when the comb alone is enough; its hypothesis is on supp ν, not on the comb. Otherwise the set of the embeddings of a given comb is not described ((c) compares two of them).
3. *Which combs with atoms occur for solutions is not decided* (Fix 1; [B2], "Not claimed", line 145).

## 5. Tests, credit, not checked
*Numerical test* (`EX/n054_7D_audit_hostile_code/atoms_check.py`; the case that is new here). Random positive point masses, n = 3, …, 7; 720 lines of steepest descent from ∞ each; saddles and merging levels. |A_j| = 2πm_j up to the grid; J is ultrametric; at every merging level the classes on S do not cross ((G5)): no exception.
*Answers to the points in 7.4.* (1) 2.1 is right. (2) The local parts of [C] do not use compactness, see D3. (3) Monotonicity at the atoms and (E2) for Z_R are right. (4) Section 5 is right, with Fix 4. (5) The limit t → s is right, see D1; Lemma J holds for every system of lines, with Fix 5.
*Credit.* The criterion (e), the bijection (a) with atoms and unbounded supports, (d) and the example of Section 5 are new as far as I can tell (no new search was made; see the credits in the audits of Theorems A to C). In words, (e) is a measure-theoretic form of the S-property (Stahl; Gonchar–Rakhmanov): "the two sides of the support carry the same flux" is the length preserving τ, and "zero tangential force" is (T). This should be said in a paper. The conformal centre of a cell: Haegi 1951, sheet (G).
*Not checked.* Theorems A' and B' themselves; [B2], Theorems E and F (only quoted in 7.2 and in Fix 1; the example of two atoms is elementary); the items (1), (2), (C)(b), (G), (H)(c) of the sheet; [6], Theorem 3 (quoted for the case without atoms; Section 5 does not depend on it).
