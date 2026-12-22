Curated by Paata Ivanisvili

# Hostile audit A2 of `constructor_A2.md` (N058, s > 1)

Audited text: `constructor_A2.md`, md5 **266623ee0c39c1dd0711210fda02c67c** (frozen version), with `MAIN_READY_A2.txt`. The versions db82e6c5… and 6c6fe2c4…, which I read first, differ from it only in the closing question of 8.8(1). `constructor_A.md` and `AUDIT.md` (part 1) and the input `targets/riesz-square-function/constructor_A.md` were read; no blind file of this target was opened. `constructor_A3.md` (a later addition) is not part of this audit.
Times: 22 December 2026; started 04:47 PT, verdict 05:27 PT. Code: `code_audit_A2/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem A (angles bounded below), identities (3.1), (3.2) | **VALID** |
| 4.1, 4.2, Lemma 4.3, Corollary A | **VALID WITH FIXES** (F2, F3) |
| Lemma 5.1, Lemma 5.2, Theorem B | **VALID** as stated; the summary in `MAIN_READY_A2.txt` claims more (F4) |
| Proposition C | **VALID** (simple) |
| Lemma D | **VALID** (F8) |
| Theorem A′, Lemma 7.2, Corollary A′ | **VALID WITH FIXES** (F5, F7) |
| Theorem G(a), (b) | **VALID WITH FIXES** (F1, F3, F7) |
| Corollary H(i), (ii) | **VALID WITH FIXES** (F6, F9) |
| "Direct": no Wolff or Jones energy, planes, rectifiability, compactness | **CORRECT**, for the inputs too |
| The question of the sheet for s > 1 | **NOT ANSWERED by this text**, partial result (Section 3) |

All fixes are minor. No estimate, exponent or hypothesis of a theorem has to be changed.

## 2. What was checked

**Section 2, Theorem A.** (2.1)–(2.3) and div L_v = 0 by hand. Step 1: the mean over the plane is h″ with h of compact support because of the two moment conditions; the rest is a divergence of a compactly supported field, and L_x, L_y, L_z span the tangent plane everywhere. Step 3: −e^{−|W|/2} is the fundamental solution of ∂²−1/4; the brackets in (3.1), (3.2) stand on the right of E²−L_v², which is the order needed. (3.1), its two cyclic images and (3.2) were proved again with an own exact program: both sides are differential operators of order ≤ 5 with polynomial coefficients, and they agree on all monomials P^aQ^bR^c of degree ≤ 6. This is a proof, not a sample. (b)⇒(a): two integrations by parts.

**Good pairs (4.2, 4.3).** The list is the verified one (`riesz-square-function/AUDIT.md`). What is used is Theorem 2′ there: the identity ∫Q_{x,δ}dν = 2(s−1)∫|R^s_δν|²dν + O(Λ²ν(ℝ^d)) and, for good pairs, the *equality* (5.4) between Q_{x,δ}(ν) and Σ∫b_l|A_{lm}|² for the truncated measure, for every x and δ. Their proofs use an antisymmetry argument, growth, mollification and Plancherel; no energy and no compactness. Lemma 4.3: both differences a−b are −κ/2, the 1/ζ terms give Im log k_l = κ(s+1)τ/(8|ζ|²), the error is O(τ|ζ|^{−3}); correct. Numerically b_l(τ)(1+l+τ)^{d+3−s}τ^{−2} is bounded below for l ≤ 60, 10^{−3} ≤ τ ≤ 10³ for ten good pairs, and negative for the pair (6,12), which is not good.

**Lemma 5.1, Theorem B.** Ratio of the Fourier coefficients 1−(s−1)/(k+β/2); square roots log-convex, hence convex, decreasing to 0, hence σ₀ ≥ 0 in L¹. Step 2: the integral is 2π(s′−1)^{−1}D^{(s′−2)/2}. The regularization is dominated because |sin δ|^{s−2} is an A₁ weight; its growth constant depends on ε, and the text lets R/δ → ∞ before ε → 0, which is the right order. S_ν(0) = 0 by symmetry of ν. Lemma 5.2(b) also gives the finiteness of φ₀ for relabelled forms (apply it to |F|).

**Theorem A′.** (7.1) by hand and symbolically (54 functions, 3 fields). Step 1: V^η = η^{s+1}ρ, ρ = O(e^{2(s−1)Λ}); this is the only place where s > 1 is needed for the decay, and it is used correctly. η∂_η = (ξ−1)L_x+ξL_y. The cut-off term has the same mean over the plane as F̃, so its two moments vanish. Return to the vertices: at y the factor |w−1|^s gives the decay for z → y; at z one has w = 1/(1−1/w′), smooth because |w| ≥ a/b. The identity holds on collinear triples by continuity, and {y = z} is a null set because ν has no atoms.

**Theorem G.** The pairs of scales, the antisymmetrization, the scaling e^{−(k+iσ)μ}, the telescoping of the finer average, the error C(1+μ)Λ² when the t-integral is completed, the size e^{(s+2N′−K₀−1)μ} of the remainder at the vertex y (N′ is fixed before K₀) and the absorption in 8.7 (∫|R_δν|² < ∞) are correct. All constants are polynomial in n and σ: C^N norms of the profiles, D_n, l ≤ n+K₀, Lemma 4.3.

*8.4: a second, direct proof (mine).* Let u = x−y, v = x−z. The k-th Taylor term is a constant times 𝖣^kG, where G(u,v) = Σ_mκ_m(u)κ̄_m(v) (scales omitted) and 𝖣 = v·∇_u = (P+Q−R)∂_P+(P−Q−R)∂_R. Then div 𝖣 = 0 with respect to dPdQdR and 𝖣(Area) = 0. So ∫𝖣^kG·w(Area)dPdQdR = 0 for k ≥ 1 and w = Area^{s−3} or Area^{s−3}log Area. Hence Φ₀ and Φ₁ vanish on every Taylor term, for all pairs of profiles, without expansion in μ and without oddness. This confirms 8.4 and the statement on Φ₁ in 8.8(1).

**Corollary H.** The growth argument of part 1 works for every s > 0. T1 theorem: Tolsa, Adv. Math. 164 (2001), Theorem 1.3 (every real growth exponent, no doubling condition): weak boundedness is trivial since ⟨T_ε1_Q,1_Q⟩ = 0; T_ε1 ∈ BMO_ρ follows from testing and growth. The norm depends linearly on the kernel and testing constants, so the weights in n and σ are right. The formula for ψ of bounded variation is exact.

## 3. Points of attack

1. **List of good pairs:** the verified one; two exceptional values for each d ≥ 12, not one (F3).
2. **Hidden energy, rectifiability, compactness:** none.
3. **Restricted measures → L²(μ):** correct (above; F9).
4. **Convergence and dependence on n, σ:** correct.
5. **What is answered.** The source asks for (iii)⇒(ii) or (ii)⇒(i), where (ii) has all ψ with |ψ^{(k)}| ≤ C_kt^{−k} and (i) all smooth odd kernels. For s > 1 the text proves (iii)⇒(R^s bounded) and (R^s bounded)⇒(odd kernels of homogeneous type), for good pairs. Neither implication is proved for the full classes; the text says so in 8.8. The sentence "for s > 1 the source's question is answered for the Riesz transform and for homogeneous kernels" (Status) should not be used on the sheet.
6. **Theorem B, is the class natural?** Yes, for this purpose: the form used for s < 1 in part 1 belongs to 𝒟⁺, and Theorem B is exactly the failure of that step. It excludes only control *at every vertex x separately*. Control after integration in x is not excluded, and cannot be: for good pairs and non-integer s the energy itself is controlled in that sense (Theorem G(a) with `riesz-square-function`, Theorem 4(a)).

## 4. Required fixes

- **F1 (8.3).** R_{μ,t} contains K_{m,t}(z−y); so its support is in |x−y| ∈ (t/4, 9t/4), |y−z| ∈ (t/4, 9t/4), not |x−y| ∈ (t/2, 2t). The class 𝒮(t/4,4t) at y is right.
- **F2 (4.1).** The window (1/16,16) in 𝒰_{l,i} does not contain p/t_i, q/t_i for every support of G. Add: "a(u) is cut into finitely many pieces, each derivative has integral 0, and i is shifted by a number bounded in terms of the support."
- **F3 (Section 4, Corollaries A, A′, Theorem G, `MAIN_READY_A2.txt`).** "Not exceptional" means s ≠ s_d **and** s ≠ d−s_d (d ≥ 12).
- **F4 (Theorem B).** Write "homogeneous of degree −2s in the distances". `MAIN_READY_A2.txt` ("whatever forms … are used") rests on 5.3(e), which is only a sketch: without a bound for |F| the limit of the averages need not exist. Either omit it or use Section 5 below.
- **F5 (Theorem A′).** Only "⇒" is stated, but the summaries say "if and only if". Add: "Conversely Φ₀ and Φ₁ vanish on ((E+s)²−L_v²)G_v, G_v ∈ 𝒢_v: at v it is (ℓ₁ℓ₂)^{−s}∂_u∂_{u′}g_v; integrate by parts in u and u′ (log Area = u+u′+log(½ sin θ))."
- **F6 (Corollary H, Section 11).** "All homogeneous odd kernels" → "all smooth homogeneous odd kernels" (Ω ∈ C^M(S^{d−1})).
- **F7 (Sections 7, 8).** Forms are symmetric in y, z by definition (Section 1), those of Section 8 are not. Add: "The symmetry in y, z is not used in Sections 3, 4 and 7."
- **F8 (Lemma D).** It is applied to a measure without compact support. Add: "It is enough that ν is finite, has growth, and vanishes near x" (then V_t is bounded and O(t^{−s}), and Plancherel applies).
- **F9 (Corollary H(ii)).** The T1 theorem quoted is for real kernels. Add: "applied to the real and imaginary parts; since ν is real, |T_{Re K}ν|, |T_{Im K}ν| ≤ |T_Kν|."

## 5. Theorem B for forms that are not homogeneous (repair of 5.3(e), mine; one check only)

*Let F be a measurable form, |F| ≤ F₀, F₀ homogeneous as in 5.1 (φ₀(F₀) < ∞), and let F satisfy (5.1). Let T be as in Theorem B. Then Sym F ≥ T a.e. is impossible.*
Proof. By Lemma 5.2(b) we may take F₀ symmetric in the three vertices. Let dm = Area^{s−3}dPdQdR and ν = ν_s^ε restricted to {1/N < |y| < N}. By (5.1) at 0, ∬F dνdν ≤ CΛ(ν_s^ε)². Replacing h_ε by c₀(1−c²)^{(s−3)/2} changes the left side by at most 2 log N·∬f₀|h_ε−c₀(1−c²)^{(s−3)/2}|dc dt = log N·o(1) as ε → 0, uniformly in N. Hence limsup_N (log N)^{−1}∫_{1/N<p,q<N}F dm ≤ 0. The triangles with 1/N < p,q < N and r ∉ (1/N,N) contribute at most C∬f₀(1−c²)^{(s−3)/2}min(log N, |log(r/p)|+|log(r/q)|)dc dt = o(log N). So limsup_N (log N)^{−1}∫_{U_N}F dm ≤ 0 with U_N = {1/N < p,q,r < N}. But U_N is symmetric, so ∫_{U_N}F dm = ⅓∫_{U_N}Sym F dm ≥ ⅓∫_{U_N}T dm ≥ c log N, c > 0. ∎

## 6. Novelty

- **Statements of Corollary H:** KNOWN through (iv) ([JNT18] with Mateu–Prat–Verdera and Girela-Sarrión; for R^s alone: d−1 < s < d Jaye–Nazarov–Reguera–Tolsa, s = d−1 Tolsa and Dąbrowski–Tolsa, other good pairs `riesz-square-function`).
- **The direct proofs (Theorem G), Theorems A, A′, B, Lemma 5.1:** NEW AS FAR AS WE CAN TELL. Farag (1999) concerns the symmetrization of the Riesz kernels only. Lemma D is a standard multiplier computation. Proposition C is simple.
- *Search (05:12–05:21 PT):* the 8 works that Semantic Scholar lists as citing [JNT18], the 11 citing [JNRT20], the 13 citing Girela-Sarrión, the 2 citing Chousionis–Prat–Tolsa (titles); 14 arXiv queries; abstracts of arXiv:2606.24461, 2607.16457, 2512.14534, 2509.26547; Crossref; two web searches; Hexagon and the local index of World Research State. No direct proof for s > 1 and nothing like Theorem B. OpenAlex did not answer (rate limit).

## 7. Accepted wording for the sheet

*Head line:* "partial: for 0 < s ≤ 1 direct proofs of (iii)⇒(i) and (ii)⇒(i). For 1 < s < d and many pairs (s,d) (for instance s ≤ 3, or s ≥ d−3, or d ≤ 11) direct proofs that (iii) implies the boundedness of the s-Riesz transform, and that the latter implies the boundedness of all SIOs with smooth homogeneous odd kernels, and of superpositions of such kernels. For s > 1 and the full classes in (i) and (ii) the question is open."
*Theorem:* the two inequalities of Section 11, for good pairs that are not exceptional.
*Obstruction:* "For no s ∈ (1,d) is there a form F, homogeneous of degree −2s in the distances, with ∬F(x;y,z)dν(y)dν(z) ≤ C(S_ν(x)²+Λ²) for all x and all ν with growth Λ, whose symmetrization is at least cL^{−2s}, c > 0. So the step that gives the Wolff energy for s < 1 has no analogue for s > 1."
*Status:* N058 stays partial; literature status UNCLEAR unchanged.

## 8. Numerics (evidence, except the first item)

- `aud1_identities.py`: (2.1), (3.1) with its cyclic images, (3.2); exact, complete (proof).
- `aud2_taylor_moments.py`: Φ₀ and Φ₁ of the Taylor terms k = 1,…,5 for two different random profiles, (d,s,n) = (3,2,3), (2,1.7,1), (3,2.5,3), (4,2.7,5): with the finer step all are ≤ 2·10^{−7} of the integral of the absolute value, and each one that was above the rounding level decreases by a factor of at least 10⁵ when the step is halved. (A first run of mine with too few nodes in the angle gave values that were not small; this was a quadrature error.)
- `aud3_pieces.py`: 𝖣 above; (7.1); multipliers of ten good pairs and of (6,12); b₀ ~ τ⁴ at both exceptional values s = 5.3547… and 6.6452… for d = 12; Lemma 5.1; Lemma D (8 digits).
- `aud4_endtoend.py`: W(μ) for the four corner Cantor measure of dimension 1.5 in the plane (1024 points), n = 1, 3, σ = 0, 1: |W(μ)|e^μ(1+μ)^{−2}/𝒬 stays bounded (at most 0.35, 0.10, 0.10, attained at μ = 0) and falls below 0.01 for μ ≥ 3.1; for n = 1 it is monotone, for n = 3 it is not. The same sum without cancellation is up to 16 (n = 1) and 220 (n = 3) times larger. There are only five generations, so this says nothing about large μ.
