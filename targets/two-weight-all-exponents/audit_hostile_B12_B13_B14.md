Curated by Paata Ivanisvili

# Hostile audit of n017 B12, B13, B14 (N017): kernels of constant sign with zeros of finite order

**Verdict: all theorems and corollaries of the three texts are correct; I found no gap in a proof.** To be fixed, outside the theorems: one sentence of B13.0 (what B13 contains) is false for n ≥ 3; the title of B14 claims more than is proved; credit to Sawyer (1988) is missing in B14 and imprecise in B13. The exact texts are in Section 5.

Texts audited: n017_B1213_audit_version/constructor_B12.md (md5 d4d6b6443dc6ae9bc88f176330d5a7a3), constructor_B13.md (md5 1fe613d12ba2ef6f2ccb0456b42b76d9), n017_B14_audit_version/constructor_B14.md (md5 c2e7e4a84109ab1a2cf77caffd651139). Used: [B] = n017_B_audit_version.md, Corollary B3, and [B5], Theorem B12 (constructor_B5.md, md5 0b49557c…; both audited by me before). No blind report opened. Automated reader. Started Wed Dec 30, 15:54 PT 2026; finished: see the last line.

## 0. Claims and verdicts

| Claim | Verdict |
|---|---|
| **B12, Proposition 1** (positive dyadic operators with shifted A_P, B_P, p = 2) | **VALID** (also contained in B13, Lemma 2 with μ₀ = 0) |
| **B12, Theorem B23** and its Corollary (p = 2, tests on 1_R\|q\|) | **VALID**, given [B], Corollary B3; cosmetic J1 |
| **B13, Proposition 1**, Lemma 2, Lemma 3 | **VALID** |
| **B13, Theorem B24** (all p, all pairs) and its Corollary (kernel \|x_i−y_i\|\|x−y\|^{−n−1}) | **VALID** |
| B13.0, "This part contains Theorem B23 of B12" | **FALSE for n ≥ 3** (curved zero sets), true for n = 2; fix I1 |
| **B14, Theorem B25 (a)** (sums of powers) | **VALID** |
| **B14, Theorem B25 (b)** (regular flat zero) | **VALID**, given [B5], Theorem B12 |
| **B14, Corollary B26** | **VALID**; the title of B14 is too strong: fix K1 |
| **B14, Theorem B27** (finitely many sign blocks) | **VALID**; the constant can be improved (K3) |
| **B14, Corollary B28** | **VALID**; for hyperplanes it follows from a known theorem: fix K2 |

## 1. B13: order of the constants; step table

n, p, (H) → M (admissible pairs) → c₁ = c₁(p) (1.1) → C₃ = 2/c₁ → C₀ = 2^{m+1}4^{m+1}C₃ → A = A(p,m) → C. No circle; C does not depend on the number of the κ_P ≠ 0, on σ, w, or on the common atoms.

| Step | What I checked | Result |
|---|---|---|
| finitely many κ_P, one Q₀ | positivity: parts of T₀ inherit all tests; monotone convergence | correct |
| (1.1) | Σ_j(2B)^{−j}M^jf, B the norm of the dyadic maximal operator for σ (for w) | correct, for arbitrary locally finite measures |
| (1.2), medians | only the triangle inequality in E: gain ½·¾ against loss ¼; d_S = c trivial | correct, constant ⅜−¼ > 0 |
| (1.3), (1.4) | r > 0 arbitrary; the third inequality of (1.3) needs (1.1); (1.4) with r/2 and the maximal theorem on L² | correct |
| (1.5) | integrate (1.3) in the other variable | correct, also for μ₀ = 0 |
| Lemma 2 | F, G, P nested in pairs; the three cases are all cases; every G occurs for ≤ M+1 cubes F (F = π_f(G) or F = π_f(P), P one of M ancestors of G) | correct; uses (t1), (t1*) only |
| 1.3 | the third sum is the first one for (T₀*, w, σ, p′); (t2) and (t2*) are exchanged | correct |
| 𝓔, τ_S | E_S > 0 on 𝓔; E_S < ∞ (X bounded on bounded sets); 𝓔 finite; for μ₀ = 0 𝓔 is empty | correct |
| Lemma 3 | see Section 2 | correct |
| (1.7) | φ_G ∈ L^{p′} with ‖φ_G‖^{p′} = τ_G^{p′}E_G since (p−1)p′ = p | correct |
| 1.4, two alternatives | D = 0 leads to the second one; on {\|X−d_S\| > 2D} \|X−d_G\| ≥ ½\|X−d_S\| | correct |
| (α), (β), (γ) | (β) uses (t2*) for Q = G, c = d_G only; multiplicities M+1, M+1, M; all cases | correct |
| B13.2, grids | one-third trick with (−1)^j: nested, ℓ(S) ≤ 6ℓ(R); \|(x′−y′)−(x−y)\| ≤ 12√n2^{−M}\|x−y\|; admissibility depends only on the positions | correct |
| (2.1) | uses only the two inequalities in (H), never continuity or smoothness of Ω | correct |
| kernel ≤ C Σ, and ≥ | for given x′, y′ ≤ log₂(12√n)+1 cubes P of one system | correct |
| half-open cubes | increasing unions of closed cubes; monotone convergence | correct |

## 1b. B12: step table

| Step | What I checked | Result |
|---|---|---|
| Prop. 1, (1.1) and cases (1)–(5) | F, P and G, P nested; π_f(G) = F in (1); π_g(P) = G in (3); multiplicities 1, 1, M, M, M; the five cases are all cases | correct |
| Step 1, comparison k₁ ≤ Ck | Ω_m(z)\|z\|^{−n−m} = Ω_m(z/\|z\|)\|z\|^{−n} ≤ c^{−1}k by the lower half of (H) | correct |
| Step 1, tests | \|T_{1;a,b}(1_Rq)\| ≤ T₁(1_R\|q\|) ≤ CT(1_R\|q\|); real and imaginary part; degree n+2m as in [B], B3 (Ω′ = 1; common atoms allowed there) | correct, needs Ω_m ≢ 0, m ≥ 1: J1 |
| Step 2, comparison | on admissible pairs the direction is in U, so k ≥ c\|z\|^{−n} ≥ c′ℓ(P)^{−n}; k₂ ≤ CΣ; disjoint A, B, so no diagonal terms | correct |
| End | k ≤ C(k₁+k₂) by the upper half of (H) | correct |
| Corollary | Ω_m = Π(\|z\|²−(z·ϑ_j)²)^{m_j/2} has degree Σm_j, vanishes only at ±ϑ_j with the right order; U′ about the points −θ_i with Ω > 0 | correct |

## 1c. B14: step table

| Step | What I checked | Result |
|---|---|---|
| (1.1), (1.2) | compactness of Z; all pairs of one neighbourhood have the same U_i, U′_i; Ω ≥ c > 0 near the complement | correct |
| (1), (2) in B25 (a) | T₀ ≤ Ck needs only Ω ≥ c\|L_iθ\|^{m_i} on U_i; k ≤ CΣ needs only the sum over the i with direction in U′_i; one P serves all i | correct |
| c ∈ E | E = L_i(ℝⁿ), medians are taken in E | correct |
| B25 (b) | (F) is the same condition as in [B5]; Theorem B12 there holds for real continuous Ω of any sign and every p, one pair σ, w for all D | correct |
| B26, constant sign | S^{n−1} minus finitely many points is connected for n ≥ 3 | correct |
| B26, exclusion | on a great circle L_jθ = sin t·L_je, so \|Ω\| ≥ ct^m or Ω = 0 on an arc; both contradict (F) | correct |
| B26, even exponents | superfluous j can be omitted all at once (induction on m_j); for the others Ω ≍ \|t\|^{m_j} on one great circle; Taylor's formula | correct |
| B27 | \|T_{a,b}\|f = Σ_js_{ij}T_{a,b}(1_{F_j}f) a.e. on E_i (Fubini, σ-finite measures); the truncation does not change signs; monotone convergence (χ nondecreasing) | correct |
| B28 | sign of x_i−y_i on {x_i = ξ_l}×{ξ_j ≤ y_i < ξ_{j+1}}: ≤ 0 for j ≥ l, > 0 for j < l; \|θ_i\| is of power type at every zero | correct |

## 2. The deciding points, own derivation

**D1. Medians (1.2), (1.3).** Let δ = |d_S−c| > 0 and suppose |X−c| < δ/4 on V ⊂ S, w(V) > ¾w(S). On V |X−d_S|−|X−c| ≥ δ−2|X−c| > δ/2, on S∖V it is ≥ −δ. So ∫_S(|X−d_S|−|X−c|)dw > (⅜−¼)δw(S) > 0, against the choice of d_S. Hence δ^rw(S) ≤ 4^{r+1}∫_S|X−c|^rdw for every r > 0. With g: δ^rg(S) = δ^rw(S)⟨g⟩_S ≤ 4^{r+1}∫_S|X−c|^r⟨g⟩_Sdw ≤ (4^{r+1}/c₁)∫_S|X−c|^rg dw; here (1.1) is indispensable (without it g could live where X = c).

**D2. The packing lemma, with constants.** Write a_r = 4^{r+1}, b = 2^m(1+a_m/c₁), so that H(G′) ≤ b∫_{G′}|X−d_G|^mg dw. For G ∈ 𝒮_τ with children G′:
  (i) ΣE_{G′} ≤ Σ H(G′)/(Aτ_G) ≤ (b/A)H(G)/τ_G = (b/A)E_G.
  (ii) H(G) ≤ ∫_{G*}|X−d_G|^mg dw+2^mΣH(G′)+2^mΣD_{G′}^mg(G′).
  (iii) No jump, ⟨g⟩_{G′} ≤ C₃⟨g⟩_G: 2^mΣD_{G′}^mg(G′) ≤ 2^mC₃a_m⟨g⟩_GJ_G ≤ (2^mC₃a_m/C₀)H(G) = ½H(G) for C₀ = 2^{m+1}C₃a_m, *because G ∈ 𝓔*, that is H(G) > C₀⟨g⟩_GJ_G. This is what the set 𝓔 is made for.
  (iv) Hölder's inequality with E_G^{1/p} for the three other terms, and ΣD_{G′}^{mp}w(G′) ≤ a_{mp}E_G:
   F_G ≤ 2‖1_{G*}g‖_{p′}+2^{m+1}(b/A)^{1/p}(ΣF_{G′}^{p′})^{1/p′}+2^{m+1}a_{mp}^{1/p}(Σ_{jumps}⟨g⟩_{G′}^{p′}w(G′))^{1/p′}, F_G^{p′} = τ_G^{p′}E_G.
  (v) p′-th powers, sum over G: the G* are disjoint, every G′ has one parent, all sums are finite; for A with 3^{p′−1}2^{(m+1)p′}(b/A)^{p′/p} ≤ ½ the middle term is absorbed. Along a chain of jumps the averages at least double: the parent of the next jump lies in the previous jump G′, and g ≥ c₁⟨g⟩_{G′} there. So the last term is ≤ C‖Mg‖_{p′}^{p′}. ∎
So C₀ depends on p, m, and A on p, m; neither depends on the other in a circle.

**D3. The end of the proof in one line.** For S = A_P ∈ 𝓔, G = π_τ(S): H(S) ≤ C[J_S⟨Ψ⟩_S+|c_P−d_P|^m∫_SΦ dw+∫_S|X−c_P|^mφ_Gdw]. The first two terms are scalar and go into Lemma 2 (with Ψ, Φ ∈ L^{p′}(w) in place of g). In the third one φ_G = τ_G|X−d_G|^{m(p−1)}1_G is a multiple of a test function on the cube G, and Σ‖φ_G‖^{p′} ≤ C‖g‖^{p′}; so for G ⊋ F the test (t2*) is applied once for each G, and for G ⊆ F the test (t1) once for each F (pairs with F, G ⊊ P occur at most M times for each F and each G). That is why one cube at a time suffices for all p. I checked (α)–(γ) for P = F, P = G, F = G and M = 0.

**D4. From the kernel to the dyadic model; one-sided zeros; no regularity.** The whole reduction rests on one remark: if k ≤ CΣ_ik_i with finitely many k_i ≥ 0 and k_i ≤ Ck for each i, then all tests pass from k to every k_i, and boundedness passes back. For k_i one takes the dyadic kernels that belong to (α, i, two positions). Let z = x′−y′ with x′ ∈ A_P, y′ ∈ B_P, (P;A_P,B_P) i-admissible. Then ℓ(P)/12 ≤ |z| ≤ √nℓ(P), z/|z| ∈ U_i, and k(x′,y′) = Ω(z/|z|)|z|^{−n} ≍ |π_iz|^{m_i}|z|^{−n−m_i} ≍ κ_P|π_ix′−π_iy′|^{m_i}. Only the two inequalities of (H) are used; Ω may be multiplied by any Borel function with values in [c,C]. The direction −z/|z| does not occur in this piece: the pair (B_P,A_P) belongs to another piece, with its own index and order. T₀* has the same κ_P and the same m_i, so (0.2) with the order m_i is what (t1*), (t2*) need. So nothing couples θ_i with −θ_i. *Common point masses:* A_P and B_P have a distance > 0, so points x = y never meet in a piece; k(x,x) = 0 costs nothing, and Proposition 1 itself has no condition on σ, w.

**D5. Sums of powers (B25 (a)).** By D4 it is enough that Ω ≥ c|L_iθ|^{m_i} on U_i for every single i (lower half of (P)) and Ω ≤ CΣ_i|L_iθ|^{m_i}, i with θ ∈ U′_i (upper half). A comparability with one power is not needed. This is correct, and it is the reason why |Ω| ≍ u₁²+u₂⁴ is covered.

**D6. From |T| to T (B27).** For w-a.e. x ∈ E_i the function k(x,·) has the sign s_{ij} σ-a.e. on F_j (Fubini). As χ ≥ 0, k_{a,b} has the same sign; f1_{F_j} ∈ L^p(σ), and the truncated integrals converge absolutely, since |k_{a,b}| ≤ Ca^{−n}1_{|x−y|<b} and σ is locally finite. So for f ≥ 0, w-a.e.
  |T_{a,b}|f(x) = Σ_js_{ij}T_{a,b}(1_{F_j}f)(x) ≤ Σ_{j≤d}|T_{a,b}(1_{F_j}f)(x)|,
and therefore ‖|T_{a,b}|f‖_p ≤ ‖T_{a,b}‖Σ_j‖1_{F_j}f‖_p ≤ d^{1/p′}‖T_{a,b}‖‖f‖_p. This is better than d²; the number of the sets E_i does not enter. a → 0, b → ∞ by monotone convergence. Some dependence on d is unavoidable: for B21, p < 2 (notation of [B10]), R₁ has the norm ≈ J^{1/p′} on the J-th configuration, while |R₁| is ≥ cK^{1/2}J^{−(1/p−1/2)} (test on 1_R: Σ_Sν_S(∫_S|t_S|dσ)^p = θ^pΣ_Sσ(S)(E|t|)^p ≥ cθ^pK). So there the number of sign blocks must grow with J, as the text says.

**D7. B12 against B13.** *n = 2: (H) of B12 implies (H) of B13.* Let θ₀ ∈ S¹. If Ω_m(θ₀) > 0 or θ₀ ∈ U, then Ω ≍ 1 near θ₀. Otherwise θ₀ ∉ U ⊃ U′, so Ω ≤ C₀Ω_m and Ω ≥ cΩ_m near θ₀, and Ω_m ≍ |θ−θ₀|^{m₀} there with the order m₀ of the zero (Ω_m ≢ 0). *n ≥ 3: no.* Ω = Ω₄ on S², Ω₄(z) = (z₁²+z₂²−z₃²)², satisfies (H) of B12 with U = U′ = ∅. If (H) of B13 held, the zero set would be V_i ∩ S² near each of its points, an arc of a great circle or a point; but it is an arc of the small circle z₃ = ±2^{−1/2}. So the sentence "This part contains Theorem B23" is false for n ≥ 3 (I1).

## 3. Attack points of the task

1. *Median lemma:* D1, correct in every Euclidean space E, every r > 0. 2. *Packing lemma:* D2, correct. 3. *Common point masses:* D4. 4. *One-sided zeros, different orders at θ, −θ:* D4. 5. *Dyadic model:* step table; the grids are nested because of the sign (−1)^j; the constants 6, 12, M are right. 6. *(H) without regularity:* enough, D4. 7. *B12, comparison of the kernels:* step table, correct; k₁ and the cone kernel are both ≤ Ck, and k ≤ C(k₁+k₂). 8. *Sign blocks, truncations, |T| → T:* D6. 9. *Finite sums of powers:* D5; superfluous terms in B26: correct. 10. *Flat zero:* −|θ−θ₀|^{−α} = −(2 sin(t/2))^{−α} is concave for small t (second derivative −α(α+1)t^{−α−2}(1+O(t²))), and divided by log(1/t) it tends to −∞; (F) holds.

*Examples that could contradict.* (i) The blocks of [B4], [B5] (norm K^{1/2}, not seen by 1_R): their extremal functions |y₁|^{m(p′−1)} are test functions of (0.1) with c = 0. (ii) The trees of [B10], which defeat all single-cube tests for R₁: for |R₁| already 1_R sees the norm (D6). (iii) [B5], Theorem B13 (zeros of order m with m(p−1) or m/(p−1) not an integer: polynomials do not decide): no conflict, |π_i(y−c)|^{m(p′−1)} is not a polynomial then. (iv) σ = w = Σδ_v, v ∈ ℤⁿ: T is unbounded for every Ω with (H) (logarithm), and 1_R on large cubes shows it. (v) σ or w on a hyperplane: Sawyer's theorem, see K2.

## 4. Numerics (search for a counterexample; no proof value; programs in n017_B1213_audit_code/)

*Proposition 1* (binary trees, M = 1, X_i, Y_j, κ_P, σ_j, w_i arbitrary, hill climbing for norm/tests). Largest ratios for 4+4, 8+8, 16+16, 32+32 points: p = 2, m = 1: 1.15, 1.28, 1.34, 1.34; p = 1.5, m = 1: 1.15, 1.19, 1.24, 1.24; p = 3, m = 2: 1.22, 1.23, 1.23, 1.25; p = 1.2, m = 1: 1.10, 1.15, 1.23, 1.25. No growth.

*Theorem B24, n = 2, true kernels* (tests over squares spanned by pairs of points, which overestimates the ratio): |x₁−y₁||x−y|^{−3}; one-sided zero Ω = 1−cos t; order 1 at e₂ and order 3 at −e₂. 3+3, 6+6, 10+10 points, p = 1.5, 2, 3: all ratios between 1.21 and 1.37.

*Control:* does such a search see a failure? For the blocks of [B5] and the tests on 1_R alone the ratio is 1.22, 1.73, 2.31, 2.89 (p = 2; K = 4, 9, 16, 25), 1.63, 2.46, 3.28 (p = 1.5; K = 4, 9, 16), 1.13, 1.53, 2.16 (p = 3): it grows like K^{1/2}. With all tests of (0.1), (0.2) it is ≤ 1.08 for all these blocks, and hill climbing from them does not get beyond 1.36.

## 5. Issues, with the exact text of the fixes

**I1 (B13.0, to be fixed: false sentence).** "This part contains Theorem B23 of `constructor_B12.md` (p = 2) with other test functions and goes further: all p, zeros of any real order, different orders at θ and −θ." is false for n ≥ 3 (D7). Replace it by:
> "For n = 2, and for the Corollary of Theorem B23 for all n, this part contains the results of `constructor_B12.md` (p = 2) with other test functions, and it goes further: all p, zeros of any real order, different orders at θ and −θ. For n ≥ 3 Theorem B23 itself is not contained here: the zero set of its polynomial Ω_m may be curved, for example Ω_m(z) = (z₁²+z₂²−z₃²)², while (H) below allows only zero sets that are locally linear."

**I2 (B13.3, Sources, to be fixed: credit).** Replace the paragraph *Sources* by:
> "*Sources.* For μ₀ = 0 Proposition 1 is the theorem on positive dyadic operators (Sawyer; Nazarov, Treil, Volberg for p = 2; Lacey, Sawyer, Uriarte-Tuero, arXiv:0911.3437). If Ω ≍ 1 and there are no common point masses, Theorem B24 is Sawyer's theorem (Trans. Amer. Math. Soc. 308 (1988), 533–545, Theorem 1); for operators of potential type see also Sawyer, Wheeden, Zhao (Potential Analysis 5 (1996)). Their condition K(x,y) ≤ CK(x′,y) for |x′−y| ≤ C′|x−y| fails as soon as Ω has a zero. If w or σ lives on a hyperplane {x_i = ξ}, the Corollary follows from Sawyer's theorem on the Poisson integral (loc. cit., Theorem 2): on each side of the hyperplane |x_i−y_i||x−y|^{−n−1} is a constant times P_t(x′−y′), where P_t is the Poisson kernel of ℝ^{n+1}_+, x′, y′ are the projections to the hyperplane and t is the distance of the other point from it; so one measure lives on an (n−1)-plane of ℝⁿ, the other one on an n-dimensional half-space. He needs only two of the four tests: indicators on the side of the hyperplane, and t^{p′−1}1_R (for T) or t^{p−1}1_R (for T*) on the other side. For two measures in the whole space we know no earlier result."

**I3 (B13, cosmetic).** (i) In (1.4) and in the definition of Ψ add "S with w(S) > 0" (for c_S: σ(S) > 0). (ii) After "(0.1), (0.2) hold with C = 1" add: "(Dyadic cubes are half-open; they are increasing unions of closed cubes, so it does not matter which cubes R are used in the tests.)" (iii) In the Corollary and in (0.1), (0.2) the tests on 1_R may be omitted, see R1.

**J1 (B12, cosmetic).** In (H) replace "a homogeneous polynomial Ω_m ≥ 0 of degree m" by "a homogeneous polynomial Ω_m ≥ 0, Ω_m ≢ 0, of degree m ≥ 1 (then m is even)", since [B], Corollary B3 assumes this, and add after (H): "(If Ω ≍ 1, Step 2 below with U = U′ = S^{n−1} gives the result with the tests on 1_R alone. If U = ∅, Step 2 is void.)"

**J2 (B12.0, to be added: relation to B13).** After *Not claimed* add:
> "For n = 2, and in the Corollary, `constructor_B13.md` gives a stronger result: all 1 < p < ∞, different orders at θ and −θ, and only the functions 1_R, 1_R|π_i(y−c)|^{m_i(p′−1)} and their duals. Theorem B23 is needed for p = 2 and n ≥ 3, when the zero set of Ω_m is not linear (curved, or with crossings as for Ω = θ₁²θ₂²), or when an isolated zero is not of the form |θ−θ_i|^{m_i}."

**K1 (B14, title and B14.3, to be fixed: too strong).** The title says "for n ≥ 3 all real kernels with isolated zeros". Proved is this only if every zero is of power type or a regular flat zero (so B26 is stated correctly). There are other isolated zeros, also of finite order and for smooth Ω: n = 3, |Ω| ≍ (u₁−u₂²)²+u₂⁶, u the coordinates in θ₀^⊥. *Not of power type:* on the line u = (0,s) |Ω| ≍ s⁴, so some L_j has L_je₂ ≠ 0 and m_j ≤ 4; then on the curve u = (s²,s) the sum in (P) is ≥ cs⁴, but |Ω| ≍ s⁶ there. *Not flat:* on every great circle through θ₀ |Ω| ≥ ct⁴ for small t, c depending on the circle. Crossings of zero sets are not of power type either: if |u₁u₂| were comparable with Σ|L_ju|^{m_j}, all L_j would vanish on both axes, so L_j = 0. Replace the title by:
> "# N017, Part B14: consequences of Theorem B24: a dichotomy for kernels of constant sign whose zeros are of power type or regular flat zeros (all p; for n ≥ 3 a real kernel with finitely many zeros has a constant sign), and one Riesz transform for all p for pairs of measures with finitely many changes of sign"

and in B14.3 add to *Open:*
> "zeros that are neither of power type nor regular flat zeros; for n ≥ 3 there are examples of finite order: |Ω| ≍ (u₁−u₂²)²+u₂⁶ near θ₀, u ∈ θ₀^⊥ (isolated, smooth), and |Ω(θ)| = |θ₁θ₂| at the points with θ₁ = θ₂ = 0 (second order Riesz transforms)."

**K2 (B14, Corollary B28, to be added: credit).** For hyperplanes the statement is known. Add after Corollary B28:
> "*Remark.* For measures w on hyperplanes this is a consequence of Sawyer's theorem on the Poisson integral (Trans. Amer. Math. Soc. 308 (1988), Theorem 2). If w lives on {x_i = ξ}, then on each side of the hyperplane R_i is ±c_n times the adjoint Poisson operator of ℝ^{n+1}_+ for a measure on an (n−1)-plane of ℝⁿ and a measure on an n-dimensional half-space with t = |y_i−ξ|; his criterion uses only 1_R (for T*) and 1_R|y_i−ξ|^{p′−1} (for T). Several hyperplanes: split w. New, as far as we know, are Theorem B27 and the case of two measures in opposite half-spaces."

**K3 (B14, Theorem B27, optional: better constant and shorter proof).** Replace "‖T‖ ≤ ‖|T|‖ ≤ d²‖T‖" by "‖T‖ ≤ ‖|T|‖ ≤ d^{1/p′}‖T‖" (by duality also d^{1/p}) and the second sentence of the proof by:
> "So the left side is ≤ Σ_j|T_{a,b}(1_{F_j}f)(x)| for a.e. x, and its L^p(w)-norm is ≤ ‖T_{a,b}‖Σ_j‖1_{F_j}f‖_{L^p(σ)} ≤ d^{1/p′}‖T_{a,b}‖‖f‖_{L^p(σ)}."

## 6. Remarks (mine, not audited)

**R1. Fewer and more local tests in B24, B25.** (i) If s ≥ 1, the tests on 1_R follow from the others: |L_ic|^{−m_i(p′−1)}|L_i(y−c)|^{m_i(p′−1)} → 1 uniformly on R for |L_ic| → ∞; use Fatou's lemma. (ii) Conversely, if 1_R is kept, one point c per cube is enough: a minimizer of c ↦ ∫_R|L_i(y−c)|dσ(y) for T, of c ↦ ∫_R|L_i(x−c)|dw(x) for T*. This is all that 1.4 uses (Q = G, c = d_G). So for each cube and each pair (L_i,m_i) two functions for T and two for T* suffice. (iii) The output is needed only on λR, λ = 2^{M+1}: in Lemma 2 and in (α), (β) on the cube itself, in the third case of Lemma 2 and in (γ) on P ⊂ λB_P, P ⊂ λG. (Compare Sawyer's Remark 2 with Q and 12Q.)

**R2. For p = 2 Theorem B23 of B12 covers all smooth isolated zeros of finite type.** *Let Ω ∈ C^∞(S^{n−1}), Ω ≥ 0, have finitely many zeros θ_i, Ω ≥ c|θ−θ_i|^{N_i} near θ_i, N_i an integer (automatic for real-analytic Ω), and let for every i either Ω(−θ_i) > 0 or Ω(−θ) ≍ Ω(θ) near θ_i. Then (H) of B12 holds; so for p = 2 polynomials decide.* *Proof.* Let g(u) = Ω((θ_i+u)/|θ_i+u|), u ∈ θ_i^⊥, N = N_i, P the Taylor polynomial of g at 0 of degree N. |g−P| ≤ C|u|^{N+1} ≤ ½g for |u| ≤ r. Take 2K > N and Q = P+A|u|^{2K}. For |u| ≤ r Q ≍ g; for |u| ≥ r |P(u)| ≤ C_r|u|^{2K}, so Q > 0 for A > C_r. G_i(z) = (z·θ_i)^{2K}Q(z′/(z·θ_i)), z′ = z−(z·θ_i)θ_i, is a homogeneous polynomial of degree 2K, ≥ 0, equal to A|z′|^{2K} for z·θ_i = 0; it vanishes only on ℝθ_i, G_i(−z) = G_i(z), and G_i ≍ Ω near θ_i. Let Ω_m be the product of the G_i, one for each pair ±θ_i, and U′ ⊂ U small neighbourhoods of the points −θ_i with Ω(−θ_i) > 0. ∎ This contains the example of K1 (for n = 3: G = z₃⁴(z₁z₃−z₂²)²+z₃²z₂⁶+(z₁²+z₂²)⁴; check_example). So B12 should be kept: for p = 2, n ≥ 3 it gives more than B26.

## 7. The question of the sheet; novelty; what was not checked

**Sheet.** N017 asks for a real-variable necessary and sufficient condition for two-weight estimates of Calderón–Zygmund operators. The kernels in B12, B13, B25 are positive: there is no cancellation, so these are theorems on positive operators, not on singular integrals proper. What they add to the question: (1) zeros of finite order of power type do no harm by themselves; what is hard for one Riesz transform and p ≠ 2 is the change of sign; (2) for one Riesz transform and every p there is a criterion if the kernel has a bounded number of sign blocks on supp w × supp σ. *Open:* p ≠ 2, one Riesz transform, arbitrary pairs; p = 2, change of sign with a zero that is no zero (or one of another order) at the antipode; zeros that are neither of power type nor regular flat (for p = 2 many of them are covered by B12, see R2).

**Novelty and credit** (three short searches). Theorem B24 for two measures in the whole space: I found nothing that contains it. Nearest: Sawyer 1988 (radially decreasing kernels; Poisson integral), Sawyer–Wheeden–Zhao 1996 (operators of potential type; their growth condition excludes zeros), Lacey–Sawyer–Uriarte-Tuero arXiv:0911.3437 (dyadic operators with constant coefficients on cubes), Hänninen arXiv:1404.6933 (operator-valued dyadic operators, but tests on all functions bounded by 1, not on one function). This is no proof of novelty. My opinion: B24 is a natural and complete extension of Sawyer's Poisson theorem, with a short self-contained proof; it deserves to be printed as a theorem on positive kernels. The new point of the proof is the packing lemma for τ_S = H(S)/E_S. B25 (a) is the same theorem with sums; B25 (b) is [B5]; B26 and B27 are short consequences; the hyperplane part of B28 is known (K2).

**Not checked:** [B], Corollary B3, and [B5], Theorem B12, again (audited by me before; for [B5] I compared the version constructor_B5.md, not v2); `constructor_B9_v3.md`, `constructor_B10_v3.md` (only quoted). Sawyer's Theorem 2 was compared through its text and its restatement in arXiv:0807.0246. R1, R2 have no second reader.

## 8. Log
- 15:54 PT. Skeleton saved.
- 15:58 PT. Both texts read completely once; every step of B13.1 (medians, Lemma 2, Lemma 3, 1.4) and of B12.1 followed: no error found so far. To do: exact statement of [B], Corollary B3; own derivation of Lemma 3; comparison of the two hypotheses (H); numerics.
- 16:00 PT. Third text added by the coordinator: n017_B14_audit_version/constructor_B14.md (B25 to B28). [B], Corollary B3 read again: covers Step 1 of B12 if Ω_m ≢ 0, m ≥ 1. Sawyer 1988 (Theorem 2) and Hänninen (arXiv:1404.6933) looked at for the credit.
- 16:20 PT. Numerics finished (Proposition 1 with arbitrary X, Y; true kernels in the plane; control with the tests on 1_R alone; blocks of [B5]): no counterexample. Issues, remarks, novelty written.
- 16:21 PT. Report read once more completely; corrected: reference K3, wording of the Poisson kernel, crossings of zero sets added to K1, J2. Programs cleaned, blocks run again with the same output.
- Finished Wed Dec 30, 16:21 PT 2026.
