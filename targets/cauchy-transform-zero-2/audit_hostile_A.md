Curated by Paata Ivanisvili

# Hostile audit: N054, finite measures ν in the plane with C(ν) = 0 ν-a.e. (second pass)

Started: Tuesday 29 December 2026, 22:55 PT. Audited texts (md5 checked at the start, all agree with the task):
constructor_A.md 56fc418c564079e1e1d01a991c4b4d99; supplement_A.md 3c7af2d31d1f04a2cdef376eb8999cb4; supplement_A2.md 8404c0b3f876cde99862971e09cfeb87.
STATUS: FINISHED, Tuesday 29 December 2026, 23:15 PT. I read the three texts twice; Issues 1 and 9 were found only on the second reading.

## 1. Verdicts
| Claim | Verdict |
|---|---|
| Theorem 1 | VALID WITH FIXES (through Theorem 2(a)) |
| Theorem 2(a), "⇐" | VALID WITH FIXES (Issue 1: one false sentence in Step A, repaired in two lines) |
| Theorem 2(a), "⇒" | VALID |
| Theorem 2(b), Lemma 7 | VALID (one cosmetic sentence, Issue 5) |
| Theorem 3(a), 3(b) | VALID |
| Theorem 4, Corollary 5 | VALID |
| Theorem L, Corollary 6 | VALID |
| Theorem 8, Corollary 9 | VALID WITH FIXES (Issues 2 and 3: two false sentences in the proof; the statements do not change) |

I found no fatal error.

**Not checked.** The proofs of [PS] and [P0] (I compared only the statements with the two papers). The proofs of S1–S5 were read, but not rederived line by line; I checked that their hypotheses hold where Theorem 8 uses them. `code_A/check_constants.py` was read, not run; I wrote my own test instead. Theorem 8 was not tested numerically.

## 2. Table: step – what I checked – result
| Step | What I checked | Result |
|---|---|---|
| [PS], [P0] | statements in the TeX of both papers | quoted correctly, no hypothesis on ν; [P0] has a wrong number (Issue 6) |
| Lemmas 1, 2 | U(x) = −∞, semicontinuity of h_t, measurability of the suprema over t, Egorov | correct; U = +∞ cannot occur |
| Lemma 3 | direction of Hartogs' lemma, convergence of areas | correct; only one inclusion of domains is needed |
| Lemma 4 | the types {0}, ℓℤ, ℝ; reconstruction of u | correct |
| Lemma 5 | growth 5/2 < 3, limit not constant, also for μ = 0 | correct |
| Lemma 6, Steps A–E | K-doubling radii without a density hypothesis, no isolated clusters, iteration | correct (Section 4.1), except for one false sentence in Step A, repaired (Issue 1) |
| Theorem 2(a), "⇒" | Lemma 8; all levels t > U(x); domains that leave B(x,Lh) | correct; only areas inside B(x,Lh) enter |
| Theorem 2(b) | normal form, sign, independence of the level | correct |
| Theorem 3(a) | order type, maximum of the energy, absolute convergence | correct |
| Theorem 3(b) | linear algebra, density real and positive, implicit functions; own numerical example | correct |
| Theorem 4 | constant 8 rederived and tested numerically with charge accumulating at the atom | correct (Section 4.2) |
| Theorem L | infinitely many atoms, both Fubini identities, Examples 1 and 2; own numerical test of (ii), (iii) | correct; Remark 3 claims too much (Issue 9) |
| Corollary 6 | common good levels t in the two density statements | correct |
| Theorem 8, "if" | S1 for measures with atoms | correct |
| Theorem 8, "only if" | order of the constants, (C1)–(C3), (G1), S2, S3 with poles | two false sentences, repaired (Issues 2, 3) |

## 3. Issues (fatal / to be fixed / cosmetic)
**Fatal:** none.

**Issue 1 (to be fixed, harmless). Theorem 2(a), Step A, last paragraph.** For c=0 the text says of u=const−Re(βy)−½Re(γy²): "such a function is not periodic unless it is constant". This is false: Re(βy) is invariant under every translation v with Re(βv)=0. The conclusion "c=0 only in type (A)" is true, and it is needed, because Step B uses c>0 in type (B). *Replace the sentence by:*
> Since 0 ∈ S, u is even by Lemma 4; so β=0, and γ≠0 because u is not constant. In type (B) u is also invariant under the translation by 2ℓ, and Re(γ(y+2ℓ)²)=Re(γy²) for all y gives γ=0, a contradiction. In type (C) μ≠0.

**Issue 2 (to be fixed, harmless). Theorem 8, "(C3) still holds".** The reason "since |P| ≤ 2/r₀ ≤ 1/s" is false on the added segments: they have the distance ϱ < r₀ from z_j, so |P| is about m_j/ϱ there. *Replace the first sentence of that paragraph by:*
> For small segments l_k|ext_k| ≤ Cκ|m_k|. Without P this is S4. On the segments of the cells |P| ≤ 2/r₀, since their distance from the z_j is ≥ r₀/2 and Σm_j ≤ 1. On the added segments |P| ≤ 2/ϱ, since their distance from every z_j is ≥ ϱ/2. For s<ϱ<r₀ both bounds are ≤ 2/s. A small segment of a cell has l_k=κs|m_k|/V, and an added one has l_k=κsa₀/(2V) ≤ κsa_{jq}/V. As V ≥ 1, l_k|P| ≤ 2κ|m_k| in both cases.

**Issue 3 (to be fixed, harmless). Theorem 8, "Configuration".** "The other atoms of ν lie in cells of type (b)" need not be true: atoms outside {z_1,…,z_J} can lie on Γ, even densely. Then they lie in cells of type (a), and (G1) must be checked again. *Replace the parenthesis by:*
> (Atoms of ν outside {z_j} that lie on Γ belong to cells of type (a). Let σ be the sum of these atoms and of the part of ν°−Σm_jδ_{z_j} off Γ, so that on Γ the rest is g̃ℋ¹. The atoms on Γ form a finite measure carried by a set of length 0, so σ(B(x,r))/r→0 at ℋ¹-almost every x ∈ Γ, hence at ν-almost every x ∈ K; we choose K without atoms. So (G1) holds for these x and small s, with σ(B(x,4Ns)) in place of |ν_R|(B(x,4Ns)∖Γ). The proofs of (C2) and (C3) use only m_k, v_k and this bound, and do not change. The atoms on Γ have a total mass <ε, so the final estimate becomes ‖Ψ_*ν'−ν‖ ≤ 18ε.)

**Issue 4 (cosmetic). Theorem 8.** In S4 V bounds the sum of all masses. With the added segments this sum is ≤ 1+6Ja₀ ≤ 2. *Add:* "We use S4 with V=2."

**Issue 5 (cosmetic). Lemma 7** is stated for t<min_{|y−z|=r/2}U_r, but the cell in (K) is defined with all t for which D̄ ⊂ {|y−z|<r}. The proof covers them. *Replace the statement by:* "Let D be the component of {U_r<t} that contains z, and let D̄ ⊂ {|y−z|<r}; this holds for all t<min_{|y−z|=r/2}U_r. Then κ(D,z)=−C_rν(z)/m, for every such t."

**Issue 6 (cosmetic). [P0]** is "Theorem 1" of `cauchy-pv-zero-density`, not "Theorem 1.1" (the counter has no section number). [PS] is correctly "Theorem 2".

**Issue 7 (to be fixed before the text is used outside). Credit.** The conformal centre is classical, and the text gives no reference. See Section 6 for the sentence to add.

**Issue 8 (presentation, important for the sheet). What (K) and Theorem 8 say about atoms.** See Section 5. The sheet must not present the approximation of Theorem 8 as a condition on the atoms. *Add after Corollary 9, and on the sheet:*
> The condition (K) cannot be dropped, and it is equivalent to C(ν)(z)=0 by the identity κ_r(z)=−C_rν(z)/ν({z}). By Theorem 3(b) every finite or countable sum Σm_jδ_{z_j} with m_j>0, Σm_j<∞, is a limit in total variation of positive solutions. So the approximation describes only the part of ν without atoms; for purely atomic measures Theorems 1 and 8 say no more than the definition.

**Issue 9 (to be fixed; a remark, no theorem is affected). Supplement, Section 3, Remark 3** says that (S) and (K) depend only on the domains D_t(x), so that "equilibrium can be read off from the shape of the equipotential lines". This is proved for (S), and for atoms with ∫_{w≠z}dν(w)/|w−z|<∞ (Theorem 4). At the other atoms (K) uses the level domains of ν_r, not those of U. Such atoms exist. *Example (from Theorem L, m=1):* E=⋃_{k≥1}±[2^{−k},2^{−k}(1+k^{−2})], F=(0,∞)∖E. Then φ₀ is odd, L(0)=Σlog(1+k^{−2})<∞, ∫|φ₀|dt/t²=∞. Off 0 the intervals are locally finite, so there is no other atom and no singular part, and ν is a solution. Its atom at 0 has the mass π/sinh π=0.27203, and the mass of the density must be 0.72797; I computed it from (ii): 0.72797. *Replace the remark by:* "Condition (S), and at atoms with ∫_{w≠z}dν(w)/|w−z|<∞ the condition of Theorem 4, depend only on the domains D_t(x), not on the values of U."

## 4. The points that decide the validity, own derivations
**4.1. From (S) to C(ν)=0 without any hypothesis on ν** (the hard direction). The danger is a hidden use of tameness or of finite density. There is none.
1. *A good scale exists at ν-a.e. x.* Put a_i=2^{5i/2}ν(B(x,2^{−i})). If (a_i) is bounded, then ν(B(x,r))=O(r^{5/2})=o(r²), and this happens only on a ν-null set. At a running maximum of (a_i) the radius is K-doubling with exponent 5/2.
2. *Why 5/2.* It has to be >2 for point 1, and <3 so that the terms of order ≥3 of log|1−y/w| converge: Σ_j2^{5j/2}2^{−3j}<∞. The terms of order 1 and 2 are not assumed to be small: they are part of the normalization N(x,r). So no cancellation is presupposed.
3. *Limits.* The limit u is not constant, and its level domains are symmetric about each point of S, where 0 ∈ S and supp μ ⊂ S. Two such points give a translation; two independent translations of a simply connected domain give ℂ. So S' is {0}, ℓℤ or a line.
4. *{0} and ℓℤ do not occur.* Take the largest scale r̃ at which ν(B(x',8r̃)) ≥ (1+ε)ν(B(x',r̃/8)) for some x' in the cluster. It exists: otherwise two points x',x'' of the cluster at the distance d would give ν(B(x',8d)) ≥ ((1+ε)^{−1}+(1+ε)^{−2})ν(B(x',8d)), which is false. Above this scale ν(B(x',Rr)) ≤ 2R^εν(B(x',r)). A line needs growth R, a lattice needs c'R, and {0} gives the quotient 1<1+ε. (In the lattice case one needs c>0; see Issue 1.)
5. *All smaller scales.* On a line ν(B(x,r/2)) ≥ 0.49ν(B(x,r)), and 2^{−5/2}/0.49=0.361<1. So r/2 is again K-doubling with the same K, and all smaller radii are 3K-doubling (1/0.49<3). The limit is even, hence r|C_rν(x)|=o(ν(B(x,r))): this is (5.1).
6. [PS] and [P0] enter only now. Their hypotheses (x tame; Θ→0 and C_rν→0) are consequences of (5.1).

**4.2. The constant in Theorem 4.** Let z=0, c=C(ν)(0). Then 2∂U'(0)=c, so U=m log|Y|+U'(0)+Re(cY)+H(Y). For t=U'(0)+m log r and H=0 the boundary is ρ(φ)=r(1−(r/m)Re(ce^{iφ})+O(r²)), and
 A(E△(−E))=½∫_0^{2π}|ρ(φ)²−ρ(φ+π)²|dφ=(2r³/m)∫_0^{2π}|Re(ce^{iφ})|dφ+O(r⁴)=8|c|r³/m+O(r⁴).
H is small only in the mean, ∫_{|Y|≤2r}|H|dA=o(r³), if charge accumulates at 0. One inclusion follows from Hartogs' lemma for all t. For the other one, a fixed Y lies in D_t∖E_t only for t in an interval of length ≤ H^−(Y), so ∫A(D_t∖E_t)dt=o(r³) by Fubini. Hence the exceptional levels, which cannot be avoided by this method, have density 0. My test with charge accumulating at the atom gives 12.13, 14.86, 15.76, 16.05, 16.14 for r=10^{−1},…,10^{−5}; predicted 16.18.

**4.3. Theorem 8: why the atoms can be kept exactly.** The fields at the atoms are affine in the masses a_{jq}=a₀(1+b_{jq}), a₀=ϱε₃^{1/2}. The equal parts cancel, since Σ_qe^{−2πiq/3}=0, so the equation at z_j is
 ε₃^{1/2}Σ_qb_{jq}e^{−2πiq/3}+O(a₀+s)|b|=O(ε₃).
The map b ↦ Σ_qb_{jq}e^{−2πiq/3} from ℝ³ to ℂ is onto, so |b|=O(ε₃^{1/2})<½, and all masses stay positive. The half-lengths of the added segments do not depend on a; otherwise the system would not be affine.

## 5. Does this answer the question of the sheet? What is missing?
**Short answer.** Not completely. Positive measures without atoms: yes, by a criterion with real content. Positive measures with atoms: there is now a criterion and an approximation theorem, but at the atoms the condition is the equation itself in other words. Complex measures without atoms: these texts add nothing to the sheet. A panel can be asked, but as three separate questions, with the limits below in the text of the question. I would not change the status of the sheet to "answered".

| Class | Now available | Limit |
|---|---|---|
| positive, no atoms | (S): no hypothesis on ν; rectifiability, finite density and existence of C(ν) are conclusions. (B) of the sheet: approximation. On a line: formula and (T) | (S) is a condition on the potential, not on ν or its support; no formula off a line |
| positive, atoms allowed (the class of [JN18]) | Theorem 1; Theorem 8; Theorem 3 (which masses occur); Theorem L (formula on a line) | (K) is the equation at the atoms, by an identity; see 1 and 2 below |
| complex, no atoms (the class of [MPoV08]) | only the sheet: criterion (3), approximation in total variation (A), sets (4), parametrizations (C), (D) | Theorem 1 has no analogue: it needs U subharmonic |
| complex or signed, with atoms | (A)(b), (F) of the sheet | open; outside both sources, but inside the problem as stated on the sheet |

**What is missing.**
1. *Purely atomic measures.* By Lemma 7, κ_r(z)=−C_rν(z)/ν({z}), so (K) at z is the statement C_rν(z)→0, multiplied by a constant. For a purely atomic ν condition (S) is empty, and Theorem 1 is the definition of a solution. Theorem 4 is a true statement about shapes, but at an isolated atom it only says that the linear term of U−m log|y−z| vanishes.
2. *The approximation says nothing about atoms.* By Theorem 3(b) every finite or countable sum Σm_jδ_{z_j}, m_j>0, is a limit in total variation of positive solutions. (My example: two equal atoms, never in equilibrium alone; added mass 0.711, 0.358, 0.180, 0.090 for ϱ=0.04, 0.02, 0.01, 0.005.) So in Theorem 8 the hypothesis (K) cannot be dropped, and it carries all the information about the atoms. The sheet says of its own (A)(b) that it "keeps the equation at the atoms as a hypothesis; so it says nothing about purely atomic measures". The same sentence applies to Theorem 8.
3. *Atoms with ∫dν(w)/|w−z|=∞* (they exist, Issue 9): no condition in terms of the level domains of U itself.
4. *Positions of the atoms:* no description, except on a line through (iv'). Theorem 3(a) gives existence for all masses, no classification.
5. *Off a line* there is no parametrization, and the third open item of the sheet (special classes of sets) is not touched.

**Effect on the open list of the sheet** (after an independent check of the texts). Item 1: delete "the approximation by positive elementary solutions, as in (B), is not established", and add Theorems 1, 3, 8, L; keep the item open for purely atomic measures and for complex measures. Item 2: add the criterion (S). It goes beyond (3), because rectifiability is no longer a hypothesis and only shapes of domains enter; that it is "a description beyond approximation" is a matter of judgement, and this is a fair question for a panel. Item 3: unchanged.

## 6. Novelty and credit
**Novelty.** Five web searches, no review database. I found no earlier statement of Theorems 1, 2(a), 3, 4, L or 8. The recent papers of Koide and Li are already on the sheet; I saw only the abstract of the first and did not open the second.

**Credit to add.**
1. *Conformal centre* (Issue 7). Add to (K): "Critical points of the inner radius are classical: H. R. Haegi, Compositio Math. 8 (1951), 81–111; S. Ogawa, On functions convex in the unit circle (1957), uses the name conformal center for convex domains and proves f''(0)=0 there; C. Bandle, M. Flucher, SIAM Rev. 38 (1996), DOI 10.1137/1038039, treat harmonic centers." New is only the use for measures with many atoms.
2. *Theorem 3(a), infinite case.* [MPoV08], Introduction: "Examples of infinite discrete measures with vanishing Cauchy transforms can also be constructed with little effort." No construction is given there (the paper mentions discrete measures only in this place). The sentence is not on the sheet and has to be quoted; new is that all summable sequences of masses occur. The maximum of the energy over ordered configurations is the classical argument of Stieltjes; say so.
3. *Theorem L.* (2.1) is the exponential representation of Aronszajn and Donoghue, [AD57] on the sheet; the supplement does not cite it.
4. *Theorem 8.* The outline is Remark A of the earlier audit; the text says so.
5. *Related, not on the sheet:* X. Tolsa, arXiv:2512.14534 (New criteria for the rectifiability of Radon measures in terms of Riesz transforms), Corollary 1.4: if the Riesz transform is bounded in L²(μ) and constant μ-a.e., and dim μ is close to n, then the points of positive upper density form a rectifiable set that is dense in supp μ. The hypotheses are different, and there is no overlap with Theorem 1.

---
# Appendix: working notes

### Working notes: quotes and Lemmas 1–4
- [PS], [P0] compared with the TeX of the two papers. [PS] = Theorem \ref{thm:structure}(b) of pv-cauchy-structure: X(ν) = {|C_rν| ≤ M + o(Θ)}; same as "tame"; parts and μ₀ as quoted. [P0] = Theorem \ref{thm:zero} with h = 0, Ω = ℂ: exact. Neither has a hypothesis on ν. OK.
- Lemma 1: (a)–(d) checked; U = −∞ at x is allowed (if h_t ≥ h_0 for all t then U ≡ −∞ on a disc, impossible for U ∈ L¹_loc). OK.
- Lemma 2: h_t(x) lsc jointly (closed disc inside D_t, compactness + (d)); increasing + lsc = left-continuous; {t : h_t ≤ η} = (U(x),t*]; sup over rational t; e_L ≤ πL²; Egorov for countably many L. OK.
- Lemma 3: only Q ⊂ D^k (Hartogs), c_Q ≤ h^k ≤ C, uniform integrability of u_k; maximum principle. OK, no convergence of domains needed.
- Lemma 4: (i) lattice argument OK; (ii) z₀ ∈ ∂D∩Ω₀ is not in Σ since D ⊃ Σ; ∂D has no isolated point (simply connected); reconstruction of u from D_s(p), s > s₀, in a coordinate rectangle OK; (iii) S' is a closed subgroup (R_pR_0R_q = R_{p+q}). OK.

### Working notes: Theorem 2(a), 2(b)
- Lemma 5: growth ν_k(B(0,R)) ≤ CKR^{5/2} makes the cubic remainder O(|y|³R^{-1/2}); the kernel log|y−w| − log⁺|w| is continuous across |w| = 1, so only μ(∂B(0,R)) = 0 is needed; β_k^R, γ_k^R bounded through N_k. u not constant: checked in the three cases, also μ = 0. OK.
- Lemma 6: a_i unbounded because limsup ν(B(x,r))/r² > 0 ν-a.e.; K ≥ 1. OK. No density hypothesis on x.
- Sets F_0 ⊃ … ⊃ F_3: density theorem for the full ν (atoms included), F_i contain no atoms. OK.
- Step A: Lemma 3 is applied to every p ∈ S (p = lim p_k with x_k + r_kp_k ∈ F_0). c = 0 only in type (A): true, but the reason given is false (Issue 1; I missed this on the first reading and found it on the second). Type (C): λ(B(0,1)) = 1 because λ has no mass on the circle. OK.
- Step B: d ≤ 2δ_kρ_k ≤ ρ_k/20; s/8 ∈ (r*_k, ρ_k/20]; (1+ε)^{log_64 R}·(1+ε) ≤ 2R^ε; K'' independent of k; q(x'_k, r_k/16) = λ_k(B(0,1/2))/λ_k(B(0,1/128)) → 1 in type (A). OK.
- Step C: type (B): x'_k ∈ F_2 with (x'_k−x_k)/r_k → q exists since λ_k(B(q,η) ∖ (F_2−x_k)/r_k) → 0; K'' depends on the sequence only through ℓ, λ({q}), K'. OK.
- Step D: 2^{-5/2}/0.49 = 0.361 ≤ 1; 1/0.49 < 3. OK. Step E OK: finite upper density ℋ¹-a.e. on Γ_i.
- Order of constants: ε' → F_0..F_3 → K (Lemma 6 for F_0) → K' = 3K, η → r_0. Consistent.
- "⇒": Lemma 8 rederived (disc mean formula, Vitali); (β) uses only v Lipschitz with constant πg and a path in D^r; t = U(x)+r runs through all t > U(x). U(x) = −∞ happens only on a ν^c-null set in this direction, and is harmless in the other one. OK.
- Lemma 7: normal form f^{-1}(y) = (y−z)e^{H/m}, H'(z) = 2∂a(z) = C_rν(z), κ = −C_rν(z)/m, independent of t. ∂_ζ log R formula rederived. OK.

### Working notes: Theorems 3, 4
- Theorem 4: claim r^{-1}H(ry) → 0 in L¹_loc rederived (1+log X ≤ X for X ≥ 1; dominated convergence with ∫dν'/|w| < ∞); (i) Lemma 8 with v = max(log|y|,−1); (ii) Hartogs, star-shapedness for |c|·2r < m; (iii) Fubini in t: {t : Y ∈ D_t∖E_t} ⊂ (U(Y), U(Y)−H(Y)], uses (i). Area of E_t △ (−E_t) = ½∫|ρ(φ)²−ρ(φ+π)²|dφ = 8|c|r³/m. OK.
  MY NUMERICAL TEST (atom 1 at 0, density x^{1/2}dx on (0,1] accumulating at the atom, mass 0.3 at i; |c| = |−2+0.3i|): asym/r_t³ = 12.130, 14.863, 15.760, 16.046, 16.137 for r = 1e-1..1e-5; 8|c|/m = 16.179; error ~ r^{1/2}. The constant 8 is right also when the charge accumulates at the atom.
- Theorem 3(a): order type (sum of copies of ℤ) and finite energy checked; S usc on the compact 𝒦; x_{j±} are neighbours in ≺, so x_j moves alone in (x_{j−}, x_{j+}) and the sum of m_{j'}/(x_j−x_{j'}) converges absolutely. OK. Necessity (finite, > 1 atoms: extreme point) OK.
- Theorem 3(b): Λ_ϱ onto, a_{jq} = ϱ(C+b_{jq}) > 0; at λ = 0 the K+J residues determine F; I odd, I(π) = π from the mass; the arc {I ∈ [0,π]} is a graph over the segment; sign of the density fixed by its total mass a_k > 0; constant term of F at z_j is C(ν)(z_j); implicit function theorem on a complement of ker Λ_ϱ. OK.

### Working notes: Theorem L, Corollary 6
- (2.1): Im log(−z𝓕/m) = πP[θ], tθ ≤ 0, monotone convergence in y gives (i) and the constant; converse by the Herglotz–Nevanlinna representation (sup y|𝓕(iy)| < ∞). OK.
- Atoms: ν({x}) = m e^{−L(x)} holds for EVERY x (L = ∞ gives 0), so Z is exactly the set of atoms and is countable automatically; no assumption on the number or the position of the atoms is used. The a.e. statements on E are not affected by Z. "If": the measure of ξ has density |𝓕| sin(πξ)/π and atoms m e^{−L}; (iii) excludes a singular part. OK.
- (iv) ⟺ (iv'): both Fubini identities rederived (factor arctan(1/|t−x|)); R ≤ (y/2)∫|φ_x|/(t−x)²; from (2.3) C(ν)(x) = m_xJ. OK. If ∫dν/|w−x| = ∞ at an atom, (iv) stays the equation itself (the text says so).
- Example 1: signs of 𝒞ν on all intervals checked (the root is −ab at 0): F as stated. Example 2: identity Σ_I ∫_I dt/(t−x_j)² = 1/(l_j−x_j) rederived.
- Corollary 6: E_t^- ⊂ D_t ⊂ B(z,3r/2) gives h_t ~ r_t; the two exceptional sets of t (Theorem 4 and the law) have density 0, so common good t exist. OK.

### Working notes: Theorem 8 and its use of S1–S5 (pv-cauchy-measures-3/supplement_A.md read completely)
- "If": S1 for measures with atoms: (T1) and the weak type of D_{n,*} are stated for all finite measures; the finitely many atoms of μ_n have positive distance from a.e. x, so the annulus estimate is unchanged; ν restricted to the complement of all atoms (of ν and of all μ_n) is the limit in variation of the densities. OK.
- Order N, ε_3, R, r_0, ϱ, s: consistent (M, τ, Γ, K before N; a_0 = ϱε_3^{1/2}).
- |C(ν°)(z_j)| ≤ 3ε_3 rederived. Good cells: 1/(32MN)+1/(8MN)+o(1) < 1/(2MN) ≤ m_k/(Ns). (C1) for the added segments: distances √3ϱ, r_0/2−ϱ. (C2): their contribution 6Ja_0s/dist² ≪ 1/(MN) for small s. V has to be ≥ all masses, so V = 2 instead of 1. OK.
- Lemma S3 with poles: dimension (number of segments)+J, injectivity by Lemma S2 with r = 0; P is holomorphic in all N_k. OK.
- F is affine in a because the half-lengths κsa_0/(2V) do not depend on a. Linear part = Λ_ϱ+O(s): checked with Lemma S2 (own segment: r = lattice field ≤ C/s times l ≤ κsa_0; regular cells: l_j/|m_j| ≤ CM). Solution |b| ≤ Cε_3^{1/2}: matrix ε_3^{1/2}E + O(a_0+s) with a_0 ≤ ε_3^{3/2}. OK.
- FIX 8a (wrong sentence, harmless): "since |P| ≤ 2/r_0 ≤ 1/s" is false on the added segments, where |P| ~ m_j/ϱ. FIX 8b: atoms outside {z_j} may lie on Γ, so "the other atoms lie in cells of type (b)" is not always true.

### Working notes: numerical test of Theorem 3(b)
Two atoms of mass 1 at 0 and 1 (never balanced alone: C = ∓1), ϱ = 0.04, six cuts of half-length λ. The linear system for (P,A) and the equation E = 0 give the six positive masses 0.085, 0.135, 0.135, 0.157, 0.099, 0.099; C(ν) at both atoms, computed directly from the density, is 0 up to 2e-8 (up to 2.3e-10 after the square root at the cut ends was computed without cancellation, for all ϱ below).
The total mass of the arcs is 0.7114, 0.3581, 0.1796, 0.0899 for ϱ = 0.04, 0.02, 0.01, 0.005 (λ = ϱ²/20): it tends to 0 like ϱ.
On the straight cuts the density is not real; its relative imaginary part (points with |x−p| < 0.9λ) is 0.360, 0.196, 0.103, 0.0529, 0.0268 for λ = 2e-3, 1e-3, 5e-4, 2.5e-4, 1.25e-4, i.e. about 214·λ in the limit: linear decay, as the proof says: the cuts have to be moved to the trajectories. One needs λ ≪ ϱa ~ ϱ².
