Curated by Paata Ivanisvili

# N054, target cauchy-transform-zero-5: hostile audit of Theorem C

Audited text: `EX/n054_5C_audit_version.md` (md5 2a08fe22dfa526ca3a605d8668a44e79). Started 30 December 2026, 03:54 PT; finished 04:10 PT.
Not read: `n054_5C_blind_reconstruction.md` and other reports on Theorems A, B, C. Theorems A and B and Lemmas 9–12 of [B] are taken as given (they are audited by others); all verdicts below are conditional on them. Read: DEFINITIONS, [A], [B], the statements and Section 5 of target −6 ([6]), the sheet.

## 0. Verdict per claim (given A and B)
- **(a) VALID.** Both compositions and the behaviour under z → az+b are right.
- **(b) VALID.** No counterexample is possible in the direction suggested in my task: components of C∖Γ on which U is constant do not exist (Lemma 3; a second, shorter proof in D1). No theorem on conformal removability is used, and f need not be known to be a homeomorphism: f is in SBV, it has no jump, so it is entire. The word "connected" in the hypothesis is essential: D3.6 sketches a solution with a support of finite length for which the comb is not enough.
- **(c) VALID WITH FIXES.** The map f and its properties are right (measurability to be added, Issue 2). The example is stated with a wrong normalization: the comb is H = 0, J = 0 only for sets N of one fixed capacity (Issue 1).
- **Corollary (lines): VALID.**
- Remark 2 of Section 6 claims more than is proved (Issue 4); the claim is true, a proof is given.
- Quotations of [A], [B], [6] and of the textbooks are correct, with one inequality that is needed as an equality (Issue 3). No fatal issue.

## 1. Table of steps
| step | what I checked | result |
|---|---|---|
| §1, both compositions | ν → (comb,Z) → e_*(dv/2π) = ν is (L2); (comb,Z) → ν → (comb,Z) is (B2); injective by uniqueness in A | ok |
| §1, similarities | U' = U+m log\|a\|, Cν' = a^{−1}Cν; (E5), (L1) for Z' = aZ+b on (u+m log\|a\|, v+mα); every rotation and every constant occurs | ok |
| §2, f = Z_2∘Z_1^{−1} | Z_1 injective off a null set, null sets correspond by (L3); e_1(v) = e_1(w) only for w = v, τ(v) on a set of full length, so f(e_1(v)) = e_2(v) is well defined and injective | ok; measurability not said |
| Lemma 1, lines | in D a line is V_1 = const over all of (u1,u2), once; c → p(c) is defined a.e. and preserves length | ok |
| Lemma 1, level curves | all lines that meet D are in one class; ds/dλ = 1; one visit, else a.e. injectivity fails; [p(c),p(c')]∩C = p((c,c')) with the right orientation | ok |
| Lemma 1, end | (E2) for Z_2 becomes g_c = ig_u, g_u in L²; Weyl; zeros of F_1 removable | ok |
| 3.1, 3.2 | free cones from connectedness; L¹ blow-up and q^± = C(ν_1) ± πg·conj(n); non-tangential limits by the mean value property | ok |
| Lemma 2 | sawtooth domain: slopes 1/20 < 1/10, D inside the cones (angle > 0.04 > 1/100), limit 0 also when the cone changes | ok |
| Lemma 3 | see D1 | ok |
| §4, SBV | Ambrosio–Fusco–Pallara, Prop. 4.4, needs f bounded, ∇f in L¹, Γ closed, H¹(Γ) < ∞: all true | ok |
| Lemma 4 (i) | both embeddings have the same windows; images of small sets are small; all radii | ok |
| Lemma 4 (ii) | see D2; Evans–Gariepy 2.4.3 is used correctly with s = 1 | ok |
| 5.1 | ∂̄f = 0 a.e. and Df has no singular part ⇒ entire, f(z)/z → 1 | ok |
| 5.2 | (C1)–(C5), (E1)–(E4) for f_N(e^{u+iv}); (E5) only if f_N'(∞) = 1 | fix, Issue 1 |
| 5.3, "⇒" | conj Z(u,−v) is a system of lines; uniqueness | ok |
| 5.3, "⇐" | monotonicity from (C4) twice, H* = H a.e., (T) for H*, J from H* by a finite chain, then (C)(b) of the sheet and part (b) | ok |

## 2. Issues, each with the complete text of the fix

### Issue 1 (to be fixed; (c), last sentence, and 5.2: normalization of the example)
[6], Theorem 3 gives for every N a conformal map f_N of X onto (C ∪ {∞})∖N and U_{ν_N} = u∘f_N^{−1}+**const**. By (E5) the comb is H = 0, J = 0 only if f_N'(∞) = 1; this fixes the capacity of N. For "every N … a solution with this comb" and "U = 0 on N and on the arcs" are false as written; the conclusion (f is not z+b) is right. *Text (replace the last sentence of (c), and use it in 5.2).*
> In general f is not of the form z+b. Let C_0, τ, X be as in [6], Theorem 3, and let f_0 be the conformal map of X onto {|z| > 1} ∪ {∞} with f_0(z) = z/t_0+O(1) at ∞, t_0 > 0, in the coordinate z = e^{u+iv}. For every compact connected set N with more than one point, connected complement and *capacity t_0* there is a solution with the comb H = 0, J = 0, τ, whose arcs accumulate exactly at the boundary of N. (If N has the capacity t, the solution of [6] has the comb H = J = log(t/t_0), τ, which is equivalent.) For the closed disc N of radius t_0 and N' = [−2t_0,2t_0] the map is f(z) = z+t_0²/z on {|z| > t_0}. These two solutions have the same comb, and no map z → az+b carries one into the other.

### Issue 2 (to be completed; (c): f is measurable)
f_*ν_1 = ν_2 needs a measurable f. *Text to insert in Section 2.*
> Let E be a set of area 0 with ν_1(C∖E) = 0, and let K ⊂ S be compact such that e_1, e_2 are continuous on K, e_1(K) ⊂ E, and e_1(v) = e_1(w) implies e_2(v) = e_2(w) for v, w in K. The graph {(e_1(v),e_2(v)) : v ∈ K} of f on e_1(K) is compact, so f is continuous on e_1(K). By Lusin's theorem countably many such sets K cover S up to a null set (take them increasing, inside the intersection of the sets S_3 of [A], Proposition 4, for Z_1 and for Z_2). So f is a Borel function on a σ-compact set of full ν_1-measure and of area 0. In the same way f = Z_2∘Z_1^{−1} is a Borel function on a σ-compact set of full measure in {F_1 ≠ 0}, disjoint from the first one.

### Issue 3 (to be completed; Lemma 4 (ii): the flux through E_2 must be known from below)
(5.1) of [A] is an inequality, "≤". For parallel segments equality holds. *Text to insert.*
> For parallel segments σ_t with unit normal n that fill a strip T, t_1 < t < t_2:
>  ∫_{t_1}^{t_2}∫_S #(g_v ∩ σ_t)dv dt = ∫∫_{Z_1(u,v)∈T}|∂_u Re(Z_1 n̄)|du dv = ∫_T|Re(nF_1)|dA = ∫_T|∂_nU_1|dA.
> The first step is Banach's indicatrix formula for the absolutely continuous functions u → Re(Z_1(u,v)n̄), the second one is (L3) with ∂_uZ_1 = 1/F_1. For level curves the same holds with i/F_1 and the derivative of U_1 along σ_t. In the cones there are no charges; there, by Lemma 1, the lines are the curves V_1 = const and v ↔ V_1 preserves length, so the flux through E_2 is ∫_{E_2}|∂_nU_1|ds for every t_2.

### Issue 4 (to be fixed; Section 6, Remark 2 claims more than is proved)
The remark says that only H¹(supp ν_1) < ∞ and the non-vanishing of F_1 and of its one-sided limits are used. But the proof of Lemma 4 (ii) uses the free cones of 3.1 (f and F_1 are holomorphic on E_1, E_2, the limits are uniform), and these come from the *connected* set Γ. The remark is true; a proof has to be added, or the remark weakened to "for Γ connected". *Text.*
> **2. What is used of Γ.** Let ν_1 be a solution, Σ = supp ν_1, H¹(Σ) < ∞, Σ' the rectifiable part of Σ, and suppose: (α) F_1 is not identically 0 on any component of C∖Σ; (β) C(ν_1)(x) ≠ 0 for H¹-a.e. x ∈ Σ' with g(x) = 0. Then (b) holds for ν_1. (If Σ lies on a continuum of finite length, (α) and (β) hold by Lemma 3.)
> *Proof.* As in Section 4 f is holomorphic off Σ, f ∈ SBV_loc, and S_f ⊂ Σ' up to length 0. Lemma 4 (i) does not use Γ. Let x ∈ S_f, g(x) = 0, be typical. 3.2 needs only the approximate tangent, ν_1(B(x,ρ)) = o(ρ) and the existence of C(ν_1)(x): F_1(x+ρy) → q = C(ν_1)(x) ≠ 0 in L¹_loc, and f(x+ρy) → f^± in L¹ on the two sides. So there are η_ρ → 0 and, for small ρ, numbers t_1, t_2, s_1, s_2 as in (ii) such that E_1, E_2 meet Σ in finitely many points, ∫_{E_j}|F_1−q|ds ≤ η_ρρ, and |f−f_j| ≤ η_ρ, |U_1−h_ρ−ρRe(q(t+is)d)| ≤ η_ρρ on E_j off a set B_j of length ≤ η_ρρ. For a.e. t_j the flux through a Borel set B ⊂ E_j is ∫_B|∂_nU_1|ds (Issue 3). So all crossings of E_1 ∪ E_2 in B_1 ∪ B_2, or in the wrong direction, have a flux O(η_ρρ). The other pieces have ends at which f is continuous and close to f_j, and U_1 > −L on them. The rest of (ii) is unchanged; for level curves the same. ∎

### Issue 5 (cosmetic)
1. (a): add "combs and embeddings that agree a.e. are identified".
2. §4, first sentence: "Γ has no inner points, so every component of C∖supp ν_1 contains a component of C∖Γ; by Lemma 3 U_1 is not constant on it, and Lemma 1 applies."
3. Lemma 3: for a fixed sequence of components the set A must be measurable (it is the graph of a measurable function over an analytic set of half-lines). The proof in D1 avoids this.
4. Lemma 4 (i), "covers up to o(1)": by (5.8) for the radius R+1 the part of {|w| < R} that is not in Y^r(A_r) has an area ≤ π(2(R+1)a+a²)+o(1) for every a > 0; and |Y^r(E)| ≤ 2|E|+2∫_{A_r}|Y^r_x−1|² ≤ 2|E|+2π(2(R+1)a+a²)+o(1) for E ⊂ A_r. Let r → 0, then a → 0.
5. Corollary: "every solution with an *equivalent* comb".
6. Section 6, Remark 3 has no proof; mark it as a remark.

## 3. The points that decide the validity (own derivations)

### D1. In (b) there are no components of constancy (second proof of Lemma 3)
Let I_0 be the set of the components O_i of C∖Γ with F_1 ≡ 0, E_0 their union and χ its indicator function. χ is locally constant off Γ and bounded, and H¹(Γ) < ∞; so χ ∈ SBV_loc, S_χ ⊂ Γ up to length 0, Dχ = (χ^+−χ^−)n H¹|_{S_χ} (the proposition used in §4). Suppose H¹(S_χ) > 0. At a.e. x ∈ S_χ 3.1 and 3.2 hold; one cone at x lies in E_0, the other one in some O_j with j ∉ I_0. In the first cone F_1 = 0, so one of q^±(x) is 0. For a.e. x with g(x) > 0 both are ±πg n̄ ≠ 0; hence g(x) = 0, and then both are equal, so 0. As there are countably many j, Lemma 2 gives F_1 = 0 in some O_j, j ∉ I_0: a contradiction. So Dχ = 0, χ is constant, and χ = 0 near ∞. So E_0 is empty. ∎
This replaces the half-lines and needs no measurability of the sets A.
*In general* (without a condition on the support) a component O of C∖supp ν with U = const on O contains no hidden part of the support: for a Jordan curve in O the flux ∮∂_nU ds = 2πν(inside) is 0. So O is simply connected, and "an inner solution inside a component of constancy" does not exist for any finite positive ν. This answers the question of the task: the case cannot occur, neither in (b) nor in (c). In (c) f is not defined on O, and the text says so; there it may be extended in many ways or not at all ([6]: a disc O can be exchanged for a segment).

### D2. The inequality that excludes a jump, and which part of the comb it uses
Let x ∈ S_f, g(x) = 0, q = C(ν_1)(x) ≠ 0. For a rectangle P of side ≈ ρ at x, whose sides E_1, E_2 are crossed by the lines (if grad U_1 is transversal to Γ at x) or by the level curves (otherwise),
 (|q|ρ/8−o(ρ))·(|f^+(x)−f^−(x)|−o(1)) ≤ ∫_{P∩{U_1>−L}}|f'||F_1|dA ≤ (∫_P|f'|²)^{1/2}(∫_{P∩{U_1>−L}}|F_1|²)^{1/2} = o(ρ).
The first factor is the measure (dv or du) of the curves that run from one cone to the other; the second one is a lower bound for the length of their images under f, *provided the image curve is absolutely continuous across Γ*. This is where the common comb enters:
- lines: Z_2(·,v) is absolutely continuous on (H(v),∞) with the **same H** as for Z_1; so f does not break along a line at a point where the line does not end;
- level curves: by (E2) for Z_2 the points Z_2(u,·) over a class form one closed curve, with the **same classes, i.e. the same J**, and the same parameter;
- points of positive density: there the lines end, and f does not jump because the two half-planes over v_0 and τ(v_0) are glued for Z_1 and for Z_2, with the **same τ** (Lemma 4 (i)).
All three parts are needed. Example: f(z) = (z+(z²−1)^{1/2})/2 maps the outside of [−1,1] onto the outside of the disc {|ζ| ≤ ½}, it is injective, holomorphic, z+O(1/z) at ∞, and it carries the arcsine measure to the uniform measure on the circle. H = J = −log 2 is the same for both, τ is not; f has a jump on [−1,1].
Finite length of Γ is used for f ∈ SBV; connectedness only for the cones; q ≠ 0 (Lemma 3) for the first factor.

### D3. Attempts to refute (b)
1. *Inner solutions inside a component of constancy:* impossible by D1, for (b) and in general.
2. *A hidden continuum N as in [6] with ∂N ⊂ Γ* (ν(N) = 0, U = k on N, U ≥ k near N). If N has more than one point, ∂N is connected (N is full), so H¹(∂N) > 0. At a.e. x ∈ ∂N g(x) = 0 and U(x+ρy)−U(x) = ρRe(qy)+o(ρ) in the mean, q ≠ 0; this is negative on a half-plane, a contradiction. So the construction of [6] never has its support on a continuum of finite length. The arcs of [6] are "hairs": each has one end at N. So the sum of their lengths is infinite whenever H¹(∂N) < ∞. (Independent check: otherwise there is a free cone at a.e. point of ∂N; ν is here the harmonic measure from ∞, so ν(N) > 0 by a sawtooth domain, which is false.)
3. *A jump at charged arcs* (Joukowski type, example in D2): excluded by the common τ.
4. *A jump at points without charge where small arcs accumulate from both sides:* excluded by D2; I looked for a point at which both families of curves fail, but one of the angles between grad U_1(x) and l_x, or between i·grad U_1(x) and l_x, is always ≥ 45°.
5. *Parts of Γ of positive length that belong to supp ν_1 only as limits of arcs, with q(x) = 0:* excluded by Lemma 2; this is the only place where F_1 could lose the information.
6. *Is "connected" needed?* Yes, as far as I can see; **proof sketch, not a complete proof**: *there is a solution ν with H¹(supp ν) < ∞ that is not determined by its comb.* Let N be the closed unit disc. For n = 1, 2, … choose M_n equally spaced points at the distance s_n ≈ 1/M_n from N and at each of them a pair a, b with |a−b| = ε_ns_n, ε_n = n^{−2}; s_n → 0 fast, chosen one after the other. Among the compact sets that contain N and join a to b for every pair of the first n generations let K_n have the smallest capacity (it exists: finitely many components of diameter bounded below). *S-property:* variations id+th with h = 0 near N and near the points a, b show that F², F = Cω_{K_n}, is holomorphic off N and these points; for small ε the new pairs are joined by nearly straight analytic arcs of length ≤ 2|a−b|, away from N, with opposite boundary values of F. *Flux:* let V be the potential of K_{n−1} minus its value on K_{n−1}. An arc at z_j gets the mass m_j ≈ V(z_j)/(log(1/ε_n)+C), so the n-th generation catches the fraction p_n ≥ c/log(1/ε_n) of ω(N), with c independent of the scale (exact computation for the disc alone, `flux.py`: 0.223, 0.135, 0.075 for ε = 10^{−2}, 10^{−4}, 10^{−8}, the same for 50, 500, 5000 arcs). If s_n is small enough, the earlier arcs and their masses change by less than 2^{−n}. In the limit K = N ∪ (arcs), Σ(lengths) ≤ C Σε_n < ∞, and ω_K(N) = 0 because Σp_n = ∞. So ν = ω_K is a solution, supp ν ⊂ ∂N ∪ (arcs) has finite length, U is constant and minimal on N. As in [6], Theorem 3 (a), h(z) = z+1/z carries ν to a solution with the same comb and N' = [−2,2]. So (b) is false if "a compact connected set of finite length" is replaced by "finite length". There is no conflict with (b): to join the n-th generation to N one needs the length ≈ M_ns_n ≈ 1, for every n. The hypothesis of (b) and condition (α) in Issue 4 are therefore not superfluous.
7. *Tests with known families.* Segment (H = J = −log 2, τ(v) = −v, Z = cosh(u+log 2+iv)): (E5) and the formulas of (a) for z → az+b, a = |a|e^{iα}, give τ'(v) = 2α−v and H' = −log 2+log|a|, as they should. Finite plane trees, sheet (J)(d): the solution is unique up to z → az+b, in accordance with (b). Preimages p^*ν_0 of solutions on a line: the arcs lie on a real-algebraic curve, so (b) applies.

## 4. Do Theorems A, B, C answer the question that the source prints? (arguments for both sides, no vote)
*Printed (sheet, Section 1):* "The description of finite measures ν on ℂ for which the corresponding Cauchy transform C(ν) (understood in the principal value sense) vanishes ν-almost everywhere … The full characterization of them is still unknown". In the source a measure is non-negative; atoms are not excluded, compact support is not assumed.
*Proved (if A and B pass):* ν ↔ (folded comb with (T), embedding) is a bijection for the finite positive ν ≠ 0 with compact support and without atoms.

**For "yes".**
1. *It is complete and exact.* Every such solution occurs once, every pair occurs. The earlier general results are tests ((G)), limits ((B)) or special classes.
2. *The equation has disappeared.* A comb is given by a level function H, a pairing τ and a merging function J with explicit rules (C1)–(C5) and one pointwise condition (T), and every such comb occurs (B1). On a line this is the condition (T) of (C)(b), which the sheet accepts as the answer to the question of Melnikov, Poltoratski and Volberg ("Which comb-like domains correspond to reflectionless measures?"). A and B answer the same question in the plane: all folded combs with (T).
3. *For all solutions on a continuum of finite length the comb alone is a full set of invariants* up to z → az+b: lines, graphs, finite unions of rectifiable arcs, infinitely many arcs if a continuum of finite length contains them.
4. *The second datum is unavoidable.* By [6] no natural data separate the solutions, near any solution; the same comb can belong to as many solutions as there are full continua of a given capacity. So a list by combs alone is impossible, and (a) has the only form that a complete list by such data can have.
5. *It gives consequences,* for example the Corollary: a solution lies on a line if and only if τ is a reflection.

**For "no".**
1. *Scope.* Atoms are excluded (for them only (G), (H)), and so are unbounded supports, although (C)(a), (b) treat these on the line. The second restriction is not small: by [6], Theorem 2 (a), a typical finite positive solution without atoms has the support ℂ, so in this sense the typical solutions are outside of A, B, C; and (E5), the normalization of the lines at ∞, has no meaning for them. Complex measures, which [MPoV08] and the restatement of the sheet include, are not touched.
2. *The embedding is not a free datum.* Z solves a system ((E1)–(E5)) of Cauchy–Riemann type with a gluing, and ν = e_*(dv/2π) is read off from it; so the pair contains ν itself, in other coordinates. Nothing is said about how to find, count or parametrize the embeddings of a given comb. B1 gives one by compactness; (c) compares two, but gives no condition on f under which f∘Z_1 is again an embedding.
3. *No condition on the comb decides whether it determines ν.* The hypothesis of (b) is on the support of the measure. Which combs belong to (b) is known only for finite graphs, for lines and (announced) for finitely many analytic arcs.
4. *It is a list, not a criterion.* For a given ν or a given set the texts give no new test; (G) remains the test, and by (E)(a) no Borel condition decides which compact sets carry a solution. The converse in this form, "a measure that has a comb with (T) in the sense of the definitions is a solution", would be a criterion; it is not stated: (B2) starts from an embedding, and (E2) and (C3)–(C5) would first have to be derived from (L1)–(L3). (I expect that this is possible, but I have not proved it.)
5. *For typical solutions with support in a disc* ([6], Theorem 2 (b): the support is the full disc) comb and embedding are only measurable objects; no example is described explicitly.

## 5. Novelty and credit (short search, 30 December 2026)
- *Uniqueness of a gluing by removability* is a standard argument: two realizations of the same lamination differ by a map that is conformal off the image set; if that set is removable for homeomorphisms, the map is z → az+b. See Jones (1991) and Jones–Smirnov (2000) for the removability of boundaries of John and Hölder domains, and Lin–Rohde, *Conformal welding of dendrites*, for this use. There the map is known to be a homeomorphism of the plane. For sets of finite length and continuous maps this is classical (Painlevé, Besicovitch). In (b) continuity is not known, and the proof replaces it by BV and by the lines and level curves; I found no earlier statement of this kind.
- *Bishop, Conformal welding of rectifiable curves, Math. Scand. 67 (1990):* an isometric gluing of the boundaries of two rectifiable domains can give a curve of positive area, and it need not be unique. So it is right that the hypothesis of (b) is on the glued set Γ and not on the comb. The text should cite this.
- *Combs on a line:* Melnikov–Poltoratski–Volberg (2008), Eremenko–Yuditskii (2012); finite trees: see the credits of (J)(d) on the sheet. Theorem C as a whole: new as far as I can tell.

## 6. Not checked
Theorems A and B (taken as given); (C)(b) and items (2), (3) of the sheet (verified there). [6], Theorem 3 (a): I read the proof and found no gap; it has its own audit. The notes and programs of the constructor were not opened. D3.6 is a sketch: the regularity and the stability of the sets of minimal capacity are only indicated. One small sanity check (`EX/n054_5C_audit_hostile_code/check_f.py`): for the solution on [−2,−1] ∪ [1,2] (preimage of an interval under z², m = 2, two classes below the critical level) the orientation and the restriction to the class in (E2), as used in Lemma 1, agree with direct integration, also when the arc [v1,v2] passes over the other class; the formulas of (a) for a rotated and dilated segment; f(z) = z+t²/z.
