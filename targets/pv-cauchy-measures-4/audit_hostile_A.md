Curated by Paata Ivanisvili

# Hostile audit A: which rectifiable sets carry a positive solution? (N054, fourth target, main part)

**Object:** `constructor_A.md`, md5 ec2ae517065da217c9180bdcc15eb6c6 (Theorems 1, 2, Corollary 3). The supplement (Theorem 4, Corollary 5) has its own report, `audit_hostile_supplement_A.md`. Audit started 22 December 2026, 10:39 PT. First version 11:05 PT; **FINAL, 11:19 PT.** Of the `blind_*` files only `blind_statements_A.md` and `blind_statements_supplement_A.md` were opened. The results of `pv-cauchy-measures-2` and `-3` are used as verified. My programs: `code_audit_A/`.

## 1. Verdicts

| Claim | Validity | Novelty, as far as I can tell |
|---|---|---|
| Theorem 1, completion of a short circular arc | **VALID** | new |
| Theorem 1, no finite union of c-arcs carries a positive solution | **VALID**; also for full circles | new, elementary |
| Theorem 2 (a) length of the closure | **VALID** | new |
| Theorem 2 (b), both directions | **VALID** | new |
| Theorem 2 (c), the map T → K_T is Borel | **VALID**; it is even continuous and injective (Section 6, S1) | – |
| Corollary 3: P is analytic, complete, not Borel; also among sets of finite length on countably many concentric circles | **VALID** | new |
| "So the question *which rectifiable sets carry positive solutions* has no answer by an explicit criterion" | **ACCEPTED** with "explicit" = Borel, and only for *sets*, not for measures (Section 8) | – |

I found no gap and no error in a proof. The required fixes concern the comments in Section 10 of the text and the proposed text for the sheet (Section 7).

## 2. The points named in the task

**1. Existence of the principal value on K_T, also at accumulation points of the arcs and on K_0.** No problem. The measure ν is the limit *in total variation* of the measures ν_n, which are absolutely continuous on the finite unions K_n. So ν is absolutely continuous with respect to length on the union of the K_n, and the points of the closure outside this union have measure 0. On each fixed arc the principal value of *every* finite measure on ℂ exists almost everywhere (Mattila and Melnikov 1994); it does not matter that other arcs accumulate there. The value is 0 because C(ν−ν_n) → 0 in measure on K_j by the weak type inequality, while x·C(ν_n)(x) = n_n(x) is real with ∫_{K_j}|n_n| ≤ η_{n−1} → 0. I checked that this is the only place where a limit is interchanged with a principal value.

**2. Positivity.** On the arcs L_j that appear at the step j the density changes later by the terms χ_k|n_k|/π and η_kg_k. The first ones have the sum at most (|n_j|+Ση_k)/π by the telescoping inequality χ_k|n_k| ≤ |n_k|−|n_{k+1}|+η_k, which is (iii). With |n_j| ≤ (π/8)g_j this gives g_n ≥ (1−1/8−1/(16π)−1/8)g_j > 0.73 g_j. Correct. The hypothesis |n| ≤ (π/2)g of Lemma 6.1 is preserved at every step.

**3. Convergence, and ν ≥ cH¹ on K_0.** ‖ν_{n+1}−ν_n‖ ≤ (2/π)∫|n_n|+η_n(1+ν_n(ℂ)) and ∫_{K_n}|n_n| ≤ η_{n−1}: summable. The lower bound holds with c = 1/(4πb).

**4. No finite union of c-arcs.** Lemma 4.1 is correct. For x on the circle |z| = r the real part of x/(x−y) is 1/2 for all y ≠ x on the same circle, so arcs, several arcs on one circle, end points and full circles are treated in the same way. The function n is real-analytic on the *whole* circle if the other charges stay away from it. It vanishes at uncountably many points, because ν has no atoms, hence everywhere. But its mean over the circle is ν(|y|<r)+½ν(|y|=r) > 0. (I checked the mean for |y| < r, |y| > r and y = 0.) The lemma holds for every positive solution, with no other hypothesis.

**5. Theorem 2(b): T without infinite branch ⇒ no positive solution on K_T.** The proof treats an arbitrary positive solution ν on K_T, not only the constructed ones. It uses one fact about ν: it does not charge sets of length zero (verified in `pv-cauchy-measures-2`; for positive measures Tolsa). So ν lives on the arcs. Let s be a node with ν(K_s) > 0 that has no extension t with ν(K_t) > 0. By the choice of ρ_n and by (8.2) all other charged circles have a distance greater than ρ_n from the charged circle of s: nodes that come earlier in the enumeration by the choice of ρ_n, later ones by (8.2), the other circles of s by the choice of ρ_n. So Lemma 4.1 applies and gives a contradiction. Correct.

**6. The reduction.** Tr is closed in the compact space of all subsets of ℕ^{<ℕ}. The set IF of the ill-founded trees is Σ¹₁-complete (Kechris, Theorem 27.1; statement checked). T ↦ K_T is Borel, and IF = {T: K_T ∈ P}. Correct.

**7. P is analytic.** The set of all pairs (K,ν) ∈ K(ℂ)×M with ν(K) = 1, ν without atoms and C(ν) = 0 ν-almost everywhere is Borel: (K,ν) ↦ ν(K) is upper semicontinuous; ν has no atoms iff (ν×ν)(diagonal) = 0; (ν,x) ↦ C_rν(x) is Borel for every r > 0; r ↦ C_rν(x) is continuous from the right, so that existence and value of the limit are decided by rational r; and ν ↦ ν(B_ν) is Borel for Borel sets B ⊂ M×ℂ (Kechris, Theorem 17.25; statement checked). P is the projection of this set. Correct.

## 3. Sections 3 and 5, line by line
* (3.1), (3.2): recomputed. The sign: a layer of density a on the outer side lowers Re A by πa.
* (5.2): this is the inversion formula for the airfoil equation; constants checked with f = const and with f = 0. The bound by the C¹ norm: write f(y) = f(t)+(f(y)−f(t)) and use p.v.∫(b²−y²)^{1/2}dy/(t−y) = πt.
* Lemma 5.1(1): the substitution gives (½)cot((θ−φ)/2)dφ = (1/(t−y)+y/(1+y²))dy. e = 1−(1+b²)^{−1/2} < 1, so k_0 is determined; the mass determines c_0 because yE is odd. (2): the interaction is compact from X_K to C¹(K), also for two arcs on one circle, because the arcs are disjoint. (3): dU/dθ = −Sg; energy argument. Correct.

## 4. Lemma 6.1, line by line
| Step | What I checked | Result |
|---|---|---|
| 1 | a−b = χn/π, χ|n|/π ≤ a+b ≤ χ|n|/π+ε_1; both functions are smooth, non-negative and vanish near the end points | correct |
| 2 | expansion for |1+δ| > 1 and for |1−δ| < 1; p.v.∫cot((θ−φ)/2)e^{ikφ}dφ = −2πi sgn(k)e^{ikθ}; both limits in (6.2), including k = 0; convergence with all derivatives on the whole circle, so also at the end points of the arcs and on other arcs of the same circle | correct |
| 3 | the limit is n−π(a−b) = (1−χ)n; it is real, so its tangential part is 0; the excluded δ are finitely many; cells and distinct points p_j | correct |
| 4 | Lemma 5.1 for the difference g_2−g_1 with masses 0 | correct |
| 5 | the bootstrap N ≤ C+O(lN): the constants depend on K, δ, p_j, but not on l; the rescaled equation on l_j has the right side O(lN) in C¹[−1,1]; |Re A_{g′}| ≤ F on L uniformly in l | correct |
| 6 | w g′ ≥ q/2−Cε_1−o(1) > 0; (ii), (iii) on K; on L |n_{g′}| ≤ F ≤ η m_j/(2πl) ≤ ηg′ for small l; (iv) | correct |

The order of the choices is right: δ_0 depends on (K,g), η, but not on λ. Two conditions are not written: δ_0 has to be so small that the new arcs stay in {1/2 < |z| < 2}, and l so small that I′ ⊂ I_i. Both are trivial.

*Numerical test* (`general_step.py`), for a balanced pair with four arcs, two of them on one circle, with n of both signs and max|n|/((π/2)g) = 0.90. For δ = 0.004, 0.002, 0.001 the error in (ii) is 0.120, 0.073, 0.041, the error in (iii) on K is 3.6, 2.1, 1.2 (max|n| = 11.5), all densities are positive, the masses on the new arcs have the predicted density up to 1 %, and |n_{g′}|/g′ ≤ 0.12 there. So the errors tend to 0 with δ, as claimed.

## 5. Section 8, line by line
* (8.1) is (7.1) for the chain of the initial segments of s_n. So every chain is admissible, although the numbers η, δ_n, λ depend on the whole enumeration.
* (8.2) can be satisfied: R_n arises from radii r ∈ R_l with s_l < s_n. If s_m is not an initial segment of s_n, it is none of s_l, and r lies outside the closed intervals around R_m: for l < m by the choice of ρ_m, for l > m by (8.2) for l. So all small δ_n are admissible, except finitely many.
* (a): in the chain u_0 > u_1 > … the numbers in the enumeration decrease. With the first index at which the number is at most p one gets |z_k−y_{i−1}| ≤ Σ_{n>q}2δ_n ≤ κ_q and |z_k−y_i| ≤ 2^{−q}. Either q_k → ∞ along a subsequence, and z lies in one of finitely many closed sets K_s, s ∈ T; or some q > p occurs infinitely often, and z ∈ V_q. The sum of the diameters of the discs that cover V_q, q > p, is at most 2^{−p}. Correct.
* (b), T with an infinite branch: the branch gives an admissible sequence, and the solution lives on the union of its sets, which is contained in K_T.
* Test of the conditions (8.2), (8.3) in exact rational arithmetic for a tree with 31 nodes and 1037 circles (`tree_code.py`): no violation of the separation; the chain estimate holds.

## 6. Additions (auditor; checked by nobody else)

**S1. The map T ↦ K_T is continuous and injective, and T ↦ H¹|_{K_T} is continuous in total variation.** For p ≥ 0 let T^p be the set of the s_n ∈ T with n ≤ p; it is a tree. By the chain in the proof of (a) every point of K_{s_n}, s_n ∈ T, n > p, has a distance of at most Σ_{j>p}2δ_j ≤ 2^{−p−3} from a set K_t, t ∈ T^p. So the Hausdorff distance of K_T and K_{T^p} is at most 2^{−p−3}, and two trees that agree on s_0,…,s_p have sets K_T at a distance of at most 2^{−p−2}. If s ∉ T, then K_s has positive length and is disjoint from all K_t, t ∈ T, so by (a) it is not contained in K_T. By (a) H¹|_{K_T} = Σ_{s∈T}H¹|_{K_s}, and H¹(K_{s_n}) < 2^{−n−3}. ∎
*Consequences.* (1) Tr is homeomorphic to the compact family {K_T}, and P is Σ¹₁-complete in the usual sense, with continuous reductions. (2) The objection at the end of Section 10 of the text is answered completely: also in terms of the length measure of the set there is no Borel criterion.

**S2. The comparison with complex solutions, made exact.** The compact sets that carry a non-zero *complex* solution without atoms form an F_σ set in K(ℂ). By `pv-cauchy-measures-2`, Theorem 5, these are the sets that are not purely unrectifiable. A compact K is not purely unrectifiable if and only if for some N ∈ ℕ and one of the four rotations ϱ by multiples of π/4 it belongs to the set F_{N,ϱ} of all K ⊂ {|z| ≤ N} for which there is a function γ:[−N,N] → [−3N,3N] with Lipschitz constant 1 and |{x: ϱ(x+iγ(x)) ∈ K}| ≥ 1/N (cover a rectifiable curve by C¹ arcs, and these by short graphs). The set of all such pairs (K,γ) is closed, because the measure is upper semicontinuous, and the space of the functions γ is compact. So F_{N,ϱ} is closed. ∎
So the difference between complex and positive solutions is the difference between F_σ and complete analytic.

## 7. Required fixes (none touches a proof)

* **F1 (header, Sections 10 and 13).** "The last open item" is wrong. The sheet has a second open item, the solutions with atoms, and it is untouched. It has to stay under "What remains".
* **F2 (wording of the consequence).** Corollary 3 excludes *Borel* criteria for *sets*. The sentence "no condition that is built with countably many operations from the set … decides" is right if such conditions define Borel sets of compact sets; say so. It must also be said that the statement does not concern the measures: the positive solutions form a Borel set in the space of measures (this is part of the proof that P is analytic), and the equation itself is a test for a given measure.
* **F3 (Section 10, precedents).** Bishop does not call his theorem an answer to the characterization problem. He writes that it "partially explain[s] the difficulty" (abstract and first page). The sheet should not say more about our theorem.
* **F4 (Section 10, "not contained in one simple arc: by Lemma 4.1 the small arcs must accumulate at interior points").** Lemma 4.1 gives accumulation at *some* points of the circle only. The statement is true by the construction, if χ is taken positive at a fixed interior point of K_0 in every step. Correct the reason or delete the sentence.
* **F5 (Section 10, "dual form").** No proof is given, and I did not check it. It must not go to the sheet.
* **F6 (sheet text).** "…is real-analytic on the whole circle and vanishes, but its mean is … > 0" describes a contradiction as a fact. Use the wording in Section 9.
* **F7 (Lemma 6.1).** Add: δ_0 so small that the new arcs stay in {1/2 < |z| < 2}, and l so small that I′ ⊂ I_i.
* **F8 (optional).** Replace "Borel" by "continuous" in Theorem 2(c), and "with respect to Borel reductions" by "Σ¹₁-complete" (S1), after a second check.

## 8. Status of N054 after this theorem and after the supplement

**What is settled now about the item "which rectifiable sets carry a non-zero positive solution without atoms?"**
In general: there is no Borel criterion. In special classes there are explicit answers: on a line, the sets of positive length; on the boundary of a convex set, only sets that have a part of positive length on a line; on a real-algebraic curve, the sets that contain a full polynomial preimage of a set of positive length on a line (supplement); on one real-analytic arc, only if the arc is a segment (three proofs by three readers, see the audit of the supplement, Section 5; no formal audit yet).

**Which part of the question of the source is still open?** Jaye and Nazarov ask for a characterization of the *measures*, for positive measures, and they do not exclude atoms.
1. *Solutions with atoms.* Untouched by both results. For a purely atomic measure we have only the equation itself.
2. *Positive measures without atoms in the plane, off algebraic curves.* They are the limits of explicit ones (`pv-cauchy-measures-3`, Theorem 5). Corollary 3 does **not** show that no better description exists, for two reasons. (i) It is about the sets. The positive solutions themselves form a Borel set of measures; a simpler criterion for the measures is not excluded. (ii) Also for sets it excludes only Borel criteria. A criterion of the form "K carries a positive measure with a certain geometric property" is not excluded, and answers of this form are accepted by specialists: a compact set is not removable for bounded analytic functions if and only if it carries a positive measure of linear growth and finite Menger curvature (Tolsa).
3. *Smooth sets.* The sets K_T that carry positive solutions are never finite unions of arcs. For one C^∞ arc, for finite unions of C¹ arcs and for two analytic arcs that are not algebraic no criterion is known, only examples. This is not in the source, but it is the natural next question.

**How specialists treat such a theorem.** The closest precedent is Bishop's theorem that the conformally removable sets are not a Borel family. He says that it partially explains the difficulty of the characterization problem; he does not say that it solves it.

**My opinion: PARTIAL remains the honest label** (certainty about 70 %). The formula "no explicit (Borel) criterion exists in general; explicit answer on algebraic curves" describes correctly what is known about the *carriers*, and I would put it into the first lines. It is not a characterization of the measures, and it says nothing about atoms.
*For a new vote* speaks that two readers of the panel named in advance what would change their votes: reader 1 "an answer to (i) [the sets], or a theorem that no better description exists", reader 3 "a condition on the set, already for finite unions of C¹ arcs, or a proof that there is none". Corollary 3 comes close to both conditions but meets neither literally: see 2(i), (ii) for the first and 3 for the second.
If the question is restricted to measures without atoms, and if the answer to "which sets" is what counts, I would vote SOLVED (no Borel criterion in general, explicit on lines and algebraic curves). In my audit of `pv-cauchy-measures-3` I had recommended "solved" with a qualification; the arguments of the panel and Bishop's own reading of his theorem have made me more cautious.

## 9. Accepted wording for the sheet

*First lines* (replace the last sentence "Open: …" of the present ones):
```latex
Which compact sets carry a non-zero positive solution without atoms? In general there is no Borel criterion: these sets form a complete analytic family in the space of compact sets, even among the sets of finite length on countably many concentric circles. On a real-algebraic curve there is an explicit answer: the positive solutions with compact support are exactly the pull-backs of solutions on the line under polynomials. Open: a characterization of the solutions with atoms, and explicit answers for other classes of sets, for example one smooth arc.
```
*Item (10):*
```latex
\item[(10)] \emph{The sets that carry positive solutions: no Borel criterion.} Let $\mathcal P$ be the family of all compact sets $K\subset\C$ that carry a non-zero positive solution without atoms. In the space of non-empty compact sets with the Hausdorff metric $\mathcal P$ is a complete analytic set; in particular it is not a Borel set. The same holds for the compact sets of finite length that lie, up to a set of length zero, on countably many circles with the centre $0$: no Borel set of compact sets separates those that carry a non-zero positive solution without atoms from those that do not. So no condition on $K$ that is built by countably many operations, and therefore defines a Borel set of compact sets, is equivalent to $K\in\mathcal P$. This partly explains why no geometric description of these sets is known. It is a statement on the sets and not on the measures: the positive solutions form a Borel set in the space of measures. For complex solutions the situation is different, see (4).\\
\emph{Completion.} For every $\varepsilon>0$ and every sufficiently short arc $K_0$ of a circle there are countably many disjoint arcs of concentric circles, of total length less than $\varepsilon$ and in the $\varepsilon$-neighbourhood of $K_0$, such that $K_0$ and these arcs together carry a positive solution $\nu$ without atoms with $\nu(K_0)\ge(1-\varepsilon)\nu(\C)$. A finite union of arcs of concentric circles never carries a non-zero positive solution without atoms.\\
\emph{Idea of the proof.} Suppose that a positive solution $\nu$ without atoms charges the circle $|z|=r$ and that no other charge accumulates at this circle. For $|x|=r$ let $n(x)=\frac12\nu(\C)+\frac12\int_{|y|\ne r}\frac{r^2-|y|^2}{|x-y|^2}\,d\nu(y)$. This function is real-analytic on the whole circle and equal to $\operatorname{Re}(x\,C(\nu)(x))=0$ at $\nu$-almost every point of the circle. So it is $0$ everywhere. But its mean over the circle is $\nu(|y|<r)+\frac12\nu(|y|=r)>0$, a contradiction. So other charges must accumulate at every charged circle. Conversely the function $n$ can be cancelled, up to a small error, by small positive masses on short arcs next to the given ones, and this can be repeated. For every tree $T$ of finite sequences of natural numbers this gives a compact set $K_T$ of finite length that carries a non-zero positive solution without atoms if and only if $T$ has an infinite branch. The set of the trees with an infinite branch is complete analytic.
```
*Item (11):* see `audit_hostile_supplement_A.md`, Section 8.
*What remains:*
```latex
\item \emph{A characterization of the solutions with atoms.} [unchanged]
\item \emph{Explicit answers for other classes of sets.} By (10) there is no Borel criterion for all compact sets. Which $C^\infty$ arcs, and which finite unions of smooth arcs, carry a non-zero positive solution without atoms? For real-algebraic curves see (11). A characterization of a different kind, by the existence of a measure with a geometric property, is not excluded by (10).
```
*Index:* `progress: partial`, `result: partial` (unless a panel decides otherwise).

## 10. Sources and limits of this audit
*Opened:* Bishop, *Conformal removability is hard* (author's version of December 2025: abstract, Sections 1, 2, first part of 3; published online 29 October 2026, doi 10.4171/emss/123, according to Crossref); Kechris, *Classical Descriptive Set Theory*, Theorems 17.25 and 27.1 and Exercise 12.11 (excerpts). *Known from the earlier audits:* Mattila–Melnikov 1994. *Searches:* non-Borel families of compact sets in potential theory and complex analysis; Cauchy transforms, reflectionless and critical measures with descriptive set theory; arXiv listings. Nothing on carriers of measures with vanishing principal values. The text of the older public copy of this repository did not appear.
*Not checked:* the "dual form" in Section 10 of the text; the claims there about sets of uniqueness (standard, from memory).
*Times (PT):* start 10:39; first version 11:05; supplement read from 10:57; second reading and corrections until 11:19.
