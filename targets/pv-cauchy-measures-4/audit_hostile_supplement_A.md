Curated by Paata Ivanisvili

# Hostile audit of the supplement: positive solutions on real-algebraic curves (N054, fourth target)

**Object:** `supplement_A.md`, md5 98425b432334849516086c3f631bed00 (Theorem 4, Corollary 5). Audit 22 December 2026, 10:57 PT – 11:19 PT. **FINAL.** Of the `blind_*` files only the two statements files were opened. The main part has its own report, `audit_hostile_A.md`; the opinion on the status of N054 is there (Section 8) and takes both results into account. My program: `code_audit_A/curves_lp.py`.

## 1. Verdicts

| Claim | Validity | Novelty, as far as I can tell |
|---|---|---|
| Theorem 4, "only if": ν = p^*ν_0 | **VALID WITH FIXES**: three places in Lemmas S3 and S7 are not correct or not proved as written (G1–G3). All three are repaired in Section 3; the repairs are mine, short, and change no statement | new |
| Theorem 4, converse | **VALID** | elementary |
| Corollary 5 (a), (b) | **VALID**, given Theorem 4 | new |
| Corollary 5 (c), conics | **VALID**, given Theorem 4; for ellipses and parabolas there is also a direct argument (Section 4) | new |

No fatal and no major error. The repairs G1–G3 need a second reader, because without them the proof is incomplete.

## 2. Line by line

**S0, setting.** In a large disc A is a finite set and finitely many disjoint open analytic arcs (closed ovals: remove a point). Every S_j satisfies an algebraic equation: the polynomial Q((z+w)/2,(z−w)/(2i)) is not 0, and a factor that depends on z only cannot vanish on an arc.

**Lemma S1.** Correct. Only N = 0 on γ_j is used (the tangential field), and N = 0 at *all* points of the open arc γ_j, because N is real-analytic there. The lemma is claimed and used on open arcs only.

**(S1.1), end points.** The sign and "constant exactly on the sides of the gaps" are correct. The continuity of V at the prime ends over P_0 is only asserted. Proof: inside a small disc B(w_0,r) the set T consists of finitely many analytic arcs that end at w_0; so along paths in one sector the change of arg(z−w) is bounded for w ∈ T∩B(w_0,r), uniformly in w, and this part of V varies by at most Cν(B(w_0,r)), which tends to 0 because w_0 is no atom.

**Lemma S2.** (a) correct. So T contains no closed curve; in particular *no closed real-analytic curve is charged all around*. (b) correct. In the graph argument choose at every further critical point *one* descending line for all paths; then all edges are different, and the number of edges exceeds or equals the number of vertices if n+n′ ≥ l. The rest (one-sided increments with the sum 0, then V constant on each boundary component, single-valued, flux 0) is right.

**Lemma S3.** Definition of F_1: G1. "So ν-almost every point of every side is reached": G2. (b), (c) and the statement H(v) = U(x(v)) are correct. In (c) add the finitely many critical points in W themselves.

**Lemma S4.** All four cases checked, with the signs. In case (2) the equation C(ν) = 0 enters a second time: the tangential derivative of U* is Re(τC(ν)) = 0 on a set of positive length near z_0, because z_0 is a density point of {g > 0}. "These cases suffice": correct; if G maps γ_j into γ_{j′}, then by (S3.1) the densities correspond, so points of E go to points of E. End of the path: near infinity G^{−1}(T) consists of finitely many curves that divide a neighbourhood of infinity into finitely many sectors, each of which reaches infinity; so the sign is − in every sector if the limit w_0 is finite, and an atom at w_0 follows. Correct. The last statement (no poles at finite points) follows from this for the inverse germ.

**Lemma S5.** Recomputed in both orders of the two events; T_v is right. The exceptional case a+h = b on a set of positive measure is case (4), because then G maps infinitely many points of γ_j into γ_{j′}.

**Lemma S6.** Correct. All levels of G(z) stay above u_2 after the first crossing: 2H(v)+h−u_2 > u_2+2(b_2−b_0)+1. The gain 2(H(v)−H(y)) ≥ 2(b_2−b_1) > 0 is the same in every round, and near infinity one can move from the line κ(y) back to the line v, since G_{T′} is a single-valued germ there.

**Lemma S7.** Case 1: correct. Case 2: U > 0 off K, so the cases (2), (3) of Lemma S4 cannot occur. (i) is correct (the mean value argument, then invariance under a rotation of infinite order). (ii): correct for exceptional lines; for gaps see G3. (iii): correct; I checked the two inequalities with r_− and r_+, the claim H(v″) ≥ s at a flip, and the contradiction (a closed set of measure 0 that contains a dense orbit). One point is used silently: G(z_s) ∉ K. It is true, and not only for generic z_s: in Case 2 the relation U(G(z)) = U(z) holds for almost every z near z_s, so U is equal almost everywhere near G(z_s) to the function U∘G^{−1}, which is harmonic there because z_s ∉ K; so U is harmonic near G(z_s), and G(z_s) ∉ supp ν. (iv): correct, because the sum of the two angles is locally constant, so y may be computed with the one-sided limits.

**S4 (the polynomial).** Correct: the germs G_t, t ∈ R_1, are permuted; the symmetric functions have no poles by Lemma S4; the Laurent series in b = e^{Φ/m} contains only powers of b^q. U = M∘p holds almost everywhere and so everywhere, since both sides are subharmonic. ν_0 = q^{−1}p_*ν. The map Λ is anti-affine with infinitely many fixed points, so they form a line.

**Converse, Corollary 5(a), (b).** Correct. In (b) the set {t ∈ ℝ: p^{−1}(t) ⊂ A} is semi-algebraic (Tarski–Seidenberg).

## 3. Three repairs

**G1 (Lemma S3, definition of F_1).** As written, the claim "on a component of J∖F_1 the end point x(v) stays on one side of one arc" is not justified. *What can go wrong:* suppose that a gap contains a point c_2 at which U restricted to the gap has a local minimum, between two local maxima c_1, c_3. An exceptional line λ starts at c_2 downwards into W. The line v_1 that ends at c_1 comes from infinity. The lines on one side of v_1 end on γ_j, those on the other side run along the gap from c_1 to c_2 and then follow λ to another arc. But v_1 ∉ F_1, since c_1 is not the upper end of an exceptional line.
*Repair.* Add to F_1 the angles of all lines that end at a point of a *closed gap which contains the upper end of an exceptional line of Lemma S2(b)*. These are finitely many angles. There are at most l−1 such gaps. At a critical point of order k ≥ 2 in a gap there are k+1 ≥ 3 descending directions, at most two of them along the gap, so an exceptional line ends there from below; the same holds at a local minimum along the gap. So all other critical points in the gap are simple local maxima along the gap, and between two of them there is an upper end. Hence every such gap has finitely many critical points, and at most l lines end at one prime end.
*With this F_1 the claim is true.* Let v_0 ∉ F_1, let the line v_0 end at the prime end x_0, and let v_n → v_0. The lines v_n pass near x_0. If x(v_n) does not tend to x_0, take a limit of the pieces of these lines below the level at which they pass x_0. It is a continuum that begins at x_0 and on which V = v_0 (V is continuous up to T). It either enters W at once: then it is a gradient line with the upper end x_0, so v_0 ∈ F_1. Or it runs along a gap whose closure contains x_0. If it leaves this closed gap into W, the gap contains an upper end, and v_0 ∈ F_1. Otherwise x(v_n) tends to the other end of the gap. (Two gaps have no common end, because K has no isolated points.) So x(v) is monotone and jumps only over gaps. ∎

**G2 (Lemma S3(a), all points are reached).** The text compares |J| = 2πm with π times the sum of the ν-measures of all sides. This needs that no portion of a side is counted twice. *Proof.* Let two lines end at the same prime end x, and let D(x) be the domain between them that does not contain the component T_x of T with x ∈ T_x. As in the text, D(x) contains a component of T. Let x ≠ x′ be two such prime ends of the same component T_1. Then D(x)∩D(x′) = ∅: the lines do not cross, and D(x′) approaches T_1 only at the prime end x′, so the two lines that end at x are not in D(x′). (This is so also for the two sides of one point.) So on every component there are at most l−1 such prime ends. Hence the images of the intervals I_a overlap in finitely many points only, the total measure is at most π·2m, and equality means that almost every point is reached. ∎

**G3 (Lemma S7(ii), gaps).** "For a gap in γ_j this is Lemma S3(b)" is not enough: near a gap V∘S_j+V is constant, but this constant is one of the θ_a only if lines near z_s end on γ_j close to the gap. If the gap contains an upper end, they may leave it. *Repair.* Use for gaps the argument that the text gives for exceptional lines. Let z_s be a point of a gap that is not critical. The limits of the ascending lines on the two sides of the gap are two curves from z_s to infinity. They consist of finitely many pieces of gradient lines and of gaps (every piece in W that does not reach infinity ends at a critical point in W or is an exceptional line). They meet K in finitely many points. After they have separated, they do not meet again: two such curves between two common points would bound a domain D_0 with ν(D_0) = 0, on whose boundary V is constant, and then U would be constant. So they divide the plane into two domains, κ preserves the corresponding interval I up to a null set, and the integral of sin(q_0(v−θ_1/2)/m) over I is 0. This gives v*−v ∈ R_0 or v*+v ∈ θ_1+R_0. ∎

## 4. The points named in the task

1. *End points, several arcs on one irreducible curve.* See Section 2, (S1.1). Each arc has its own reflection; all of them may be branches of one algebraic function. The proof uses only that each branch is algebraic. That different branches occur is the normal case: the differences θ_a−θ_b come from there.
2. *Monodromy, the multivalued conjugate V.* V is used only near one side of one arc, as an increment along closed curves, and near infinity modulo 2πm. The global angle ang(z) is defined by the lines from infinity, not by V. Both are compared in Lemma S3(b), where V∘S_j+V is locally constant; this is correct with the F_1 of G1. The only place where the comparison is not enough is G3.
3. *Polynomials for which p^{−1}(ℝ) contains the curve.* This is not enough, and the statements say so: the full preimage p^{−1}(I) has to lie in A. Example: the hyperbola with the angle ξ = π/3 lies in T_3^{−1}(ℝ) = {y(12x²−4y²−3) = 0}, but this set contains the real axis as well. By (c) the hyperbola alone contains no bounded carrier; together with the real axis it does.
4. *Multiplicities at critical points.* Harmless: ν_0 has no atoms, so the finitely many critical values have measure 0; M is defined with multiplicities and is subharmonic.
5. *Corollary 5(c).* All steps checked: the parametrization z(s), the Chebyshev expansion, the condition 2nξ/π ∈ ℤ, n_0 = b or b/2, the count kn_0 ≤ 2k, the pairing y ↔ −1/y for even n_0.
 *Ellipses and parabolas without the theorem on convex sets.* By Lemma S3(b) the reflection in a charged arc continues to a germ G_θ at infinity, which is single-valued there and satisfies |G_θ(z)|/|z| → 1. For the ellipse with the foci ±1, z = (w+1/w)/2 on |w| = R > 1, the reflection is asymptotic to R^{±2}·conj z: contradiction. For the parabola y = x² the conjugate of the reflection is −z+i±(−1−4iz)^{1/2}, which has a branch point at infinity: contradiction. This agrees with the text, which quotes the theorem on convex sets.

*Numerical test* (`curves_lp.py`; evidence only). By Lemma S1 the function N vanishes on every charged arc. The program computes the minimum of max|N| over all probability measures on a bounded piece of a curve (30, 60, 120 nodes per branch; the values are stable). Rectangular hyperbola: 0.00000. Hyperbolas with ξ = π/3, π/6, 0.7, 1.0: 0.102, 0.146, 0.041, 0.084. Ellipse with the half axes 1.25, 0.75: 0.588. Parabola: 0.311. Cubic y = x³: 0.115. This agrees with (c). Only clearly positive values are informative: for sets with several branches the minimum can be tiny without being 0, and N = 0 is only a necessary condition.

## 5. Addition: one analytic arc (auditor)

> **Remark.** Let ν ≠ 0 be a positive solution without atoms that is carried by a compact simple real-analytic arc Γ. Then Γ is a segment. No closed real-analytic curve carries a positive solution.

This is the statement of the notes `panel_N054_1_remark.md` and `panel_N054_3_remark.md`. Lemmas S1–S3 (no algebraic hypothesis) give a third, short proof. Here l = 1, so by Lemma S2 there are no critical points in W and no exceptional lines, and Φ is a conformal bijection of W onto {u > H(v)} modulo 2πim. Let T be the smallest compact subarc of Γ that carries ν and N a small neighbourhood of T that is symmetric under the reflection S in Γ. N∖T is connected, so U∘S = U and V∘S+V = θ on N∖T with one constant θ. Every line ends on T, so H(θ−v) = H(v) for all v. Hence Φ^{−1}(conj Φ+iθ) is an antiholomorphic bijection of W onto itself that agrees with S near T. Together with S it is an antiholomorphic bijection of the sphere that fixes ∞, so an anti-affine map. It fixes the points of Γ near T; so Γ is straight. A closed curve cannot be charged all around by Lemma S2(a), so the first part applies to an arc of it. ∎

So this statement has three proofs by three readers. If it is recorded, the open part of the question for smooth sets begins with *one C^∞ arc* and with *two analytic arcs that are not algebraic*.

## 6. Required fixes

* **G1, G2, G3**: Section 3. They have to be added to the text (as errata) and checked by a second reader.
* **F1 (notation).** G_t in S4 means G_{(0,1,t)}, while G_θ at the end of S2 is a reflection. Use different letters.
* **F2 (S6, sheet text).** "The last open item of the sheet" is wrong: solutions with atoms are the second one, and it is untouched.
* **F3 (sheet text).** Say "with compact support" in the first sentence on the solutions, and that p^{−1}(I) is the full preimage.
* **F4 (S6).** "Lemma S3 gives a description for finite unions of analytic arcs" may be kept as a remark; it is no criterion, as the text says.

## 7. Literature
Searched: minimal capacity and S-property on algebraic curves, inverse polynomial images, rational harmonic measures, Schwarz functions and potentials. Known and close: polynomial preimages of intervals have the S-property (Stahl; Schiefermayr; see the introduction of arXiv:2312.12992); on the *line* the finite unions of intervals of the form p^{−1}([−1,1]) are characterized by rational harmonic measures (Peherstorfer, J. Approx. Theory 111 (2001), read in excerpts; others before him). Not found: a statement that a measure of this kind on an algebraic curve is a polynomial pull-back.

## 8. Accepted wording for the sheet
```latex
\item[(11)] \emph{Real-algebraic curves: an explicit answer.} Let $\nu$ be a non-zero positive solution without atoms and with compact support that is carried by a real-algebraic curve, that is, by the zero set of a real polynomial $Q(x,y)\not\equiv0$ in $\C=\R^2$. Then $\nu=p^*\nu_0$, where $p$ is a non-constant polynomial, $\nu_0$ is a positive solution without atoms and with compact support on $\R$, and $p^*\nu_0=\int\sum_{p(w)=t}\delta_w\,d\nu_0(t)$. Conversely all these measures are positive solutions. So a bounded Borel subset $E$ of a real-algebraic curve carries a non-zero positive solution without atoms if and only if it contains, up to a set of length zero, the full preimage $p^{-1}(E_0)$ of a set $E_0\subset\R$ of positive length under a non-constant polynomial $p$. A real-algebraic curve contains such a bounded set if and only if it contains $p^{-1}(I)$ for a non-constant polynomial $p$ and an interval $I\subset\R$ of positive length; among the ellipses, parabolas and hyperbolas exactly the rectangular hyperbolas have this property.
```
*Idea of the proof:* the constructor's text is acceptable.
