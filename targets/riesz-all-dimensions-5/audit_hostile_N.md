Curated by Paata Ivanisvili

**VERDICT: Theorem N is VALID. The compactness sentence in the paragraph "Meaning" is VALID ONLY WITH A FIX (tails uniformly small at infinity, not only bounded).** STATUS: FINAL, 05:53 PT, 30 December 2026.

# N041/N045/N050, energy decay for measures with zero or bounded s-Riesz transform (text EN): hostile audit

Target: `n050_EN_audit_version.md`, md5 563a855e3ac2169b0ae6e2dd58f685a2. Started: Wed 30 December 2026, 05:42 PT. No other report on this target was opened.

## 1. Verdicts

| Item | Verdict |
|---|---|
| **Theorem N** (non-integer s in (1,d), all d; constants z_0, C_1 depend on s, d only) | **VALID.** Every line of Sections 0 to 5 was derived again; no gap. |
| Lemmas 1, 2, 3, 4, conventions (T), (V) | VALID |
| Paragraph "Meaning": compactness of reflectionless measures | **TO BE FIXED (Fix 1).** With *bounded* tails it is false (explicit example in 4-2). It is true if the tails are *uniformly small at infinity* (complete proof in 4-3). |
| Hypothesis (n2) in the intended use | satisfied, with a bound by local energy, local mass and tail; proof in 4-1 (it is missing in the text) |
| "For integers s the statement is false" | not proved by the example given (Fix 2) |

Order of the constants, no circle: s, d → c_m, e = g_0/8 → N → e', e_2, m' → m'' and the grids → C_* → C_2, c_3 → L_0 → z_0 → C_1. K = 1.

## 2. Step table, Sections 0 to 2

| Step | What I checked | Result |
|---|---|---|
| (T) | \|z\|^{1−s}I−(s−1)zz^T\|z\|^{−s−1} = (3−s)^{−1}∇²\|z\|^{3−s}; its Fourier transform is a positive multiple of ξξ^T\|ξ\|^{s−3−d} for 1 < s < d, s ≠ 3, below and above s = 3 | correct |
| (V) | Fubini, balls of radius r/2 | correct |
| Lemma 1, limit | normalization M_j(B(0,1)) = 1, M_j(B) < c_mN^m; t_{0,j} bounded, since the cubes in B cover B(0,1); T_j → tM by uniform continuity of g; tr t = 1; M(B(0,1)) ≥ 1 (closed ball) | correct |
| rank | (ii) gives t ≤ (s−1)^{−1}I, so 1 ≤ rank(t)/(s−1); s−1 > m−1 gives rank ≥ m | correct |
| invariance | t∇M = 0 in int B; the balls B(τw,1), 0 ≤ τ ≤ 1, stay in B(0,2N+1) ⊂ int B(0,4N); atoms of M do no harm | correct |
| packing | a lattice of spacing 2.01 in an m-dimensional subspace of W: c_m does not depend on N; closed balls at centre distance > 2 are disjoint; 2c_mN^m ≤ M(int B) ≤ c_mN^m is a contradiction | correct |
| Lemma 2(a) | φ²X is admissible in (n1); symmetrization; e_j = pairs with 2^j < \|z\| ≤ 2^{j+1}, so \|z\| ≤ 2^{k−K} is j < k−K, the middle range is k−K ≤ j < k, \|z\| > 2^k is j ≥ k; x outside of B' forces y ∈ B and \|z\| ≥ 2^k; second part with J and U_1 | correct |
| Lemma 2(b) | all terms of (T) with far pairs are ≥ 0 on the left side, so they can be dropped; the weights of e_j, k ≤ j ≤ k+n+2, are ≥ 2^{−n−3}, hence C_N; 2^k8N ≤ 1 because k ≤ −n−3 | correct |
| (2.1) | rescaling of X, f; (iii) by Cauchy–Schwarz from "not (B2)"; x ∈ supp M_k | correct |

## 3. Step table, Sections 3 to 5

| Step | What I checked | Result |
|---|---|---|
| Lemma 3, reduction | M_a ≤ M_k for k ≥ a; (V) with (M_k, E_k, r = 2^k, l = 8N) and with (M_k, \|A−A\|²M_k, r = 2^k4N, l = 1) | correct |
| (B1), sums over k | first: Σ_kΣ_{j<k−K}2^{j−k}g_j ≤ Σ_{j<b}g_j = G(2^b) ≤ 8g (here G(0+) = 0 is used); second: every j is counted at most K times; third: 2G(2^{b+1})+Σ_{j>b}2^{b−j+1}·8·2^{z_0(j+1−b)}g, convergent for z_0 ≤ 1/2; last: 2^{b+1}N_0 ≤ 2g | correct |
| (B2), telescoping | Ψ_{k−m'}(k)−Ψ_{k+m''}(k) is the orthogonality of conditional means for nested cubes; T_{k+1}−T_k ≥ 0 has the trace M_{k+1}−M_k, so its norm is ≤ the trace; subadditivity of \|T\|²/M; the sum runs along the diagonal (k+i,k) → (k+1+i,k+1); result ≤ \|M_a\|+\|M_{b+1}\|; M_{b+1} is defined, since b ≤ −n−4 | correct |
| grids | finitely many adjacent dyadic systems (shift by 1/3), nested for all l ∈ Z | correct |
| Lemma 4, (y1) to (y3) | Chebyshev: (y1) by Lemma 3; (y2) by (V) with ν (restricted to a large ball) and M_b, l = 1; (y3) ∫(U_{2^b}/u)dM_a ≤ G(2^b); x ∈ supp M_a ⊂ supp M_k | correct |
| growth | steps k_i = a+i(n+2), k_I ≤ b, (n+2)I ≥ L−n−1; at most e'L of the k_i are bad; bad steps lose nothing by monotonicity | correct |
| (4.1) | ν(B(x,2^b)) ≤ 2^{b(s−1)}U_{2^b}(x); three factors L; exponent −(m−2e)+(s−1) = −(g_0−2e) | correct |
| below a | on A, \|x−y\|^{1−s} ≤ 2^{(a−K−l)(1−s)}; ν{y: f(y) ≥ f(x)} ≤ M_a(B)/f(x); the part f(y) < f(x) by exchange, error 2∫∫_A\|φ−φ'\|²\|x−y\|^{1−s} ≤ 2·4^aN_0; f(x) = 0 gives 0 | correct |
| (5.1) | 2^{l(s−1)} ≤ C2^{(g_0−2e)L/4}; L³2^{−3(g_0−2e)L/4} ≤ C/L | correct |
| choice of r_* | S ≤ r_0^{−z_0}N_0 < ∞; r_*^{z_0} ≤ 2/C_1; (3.1): the factor is 2·2^{z_0(K+L_0+1)} = 2^{3/2} ≤ 8 for every a ≤ a_0; 2^bN_0 ≤ 2^{K+L_0+2}C_1^{−1}r_*^{1−z_0}g ≤ g | correct |
| induction | L_{i+1} ≥ (1+c_3)L_i; the same g and b for all a_i; Σ_iC_2/L_i ≤ 1/8; 8Σ_i4^{a_i}N_0 ≤ 16·4^{a_0}N_0 ≤ g/4, since 4^{a_0}N_0 ≤ 2^{a_0}·2^bN_0 ≤ 2^{−6}g; so G(2^{a_i−K}) ≥ g/2 for all i, against G(0+) = 0 | correct |

All sets of bad points are Borel sets, and M_k-null sets where a cube has mass 0 do no harm.

## 4. The intended use: (n2), and what compactness really says

**4-1. Hypothesis (n2) is satisfied (this lemma is missing in the text).** Let ν have finite energy E(q) = ∫∫_{B_q×B_q}|x−y|^{1−s}dνdν on every ball B_q = B(0,q), and τ = ∫(1+|y|)^{−s−1}dν < ∞. For Lipschitz ψ with support in B_{q+1} and R = 2q+4 put
> 𝓡(ψ) = ½∫∫_{B_R×B_R}K(x−y)(ψ(x)−ψ(y))dνdν+∫ψ(x)∫_{|y|>R}(K(x−y)−K(−y))dν(y)dν(x).

*Reflectionless* means 𝓡(ψ) = 0 if ∫ψdν = 0; then 𝓡(ψ) = c∫ψdν with a constant vector c.
> **Lemma A.** Let ν be reflectionless, supp φ ⊂ B_q, F(x) = ∫_{|x−y|>1,|y|≤R}K(x−y)dν(y)+∫_{|y|>R}(K(x−y)−K(−y))dν(y). Then (n1) holds in Ω = int B_{q+1} with the field F−c, and N_0 ≤ C(φ)[E(q+2)+ν(B_q)(1+ν(B_R)+(1+q)^{s+2}τ)].

*Proof.* The pairs with |x−y| > 1 give ∫F·X dν; this is (n1). |F| ≤ ν(B_R)+C(1+q)^{s+2}τ on B_{q+1}. The only danger is a large c. But |c|∫φ²dν = |𝓡(φ²)| ≤ ½∫∫_{|x−y|≤1}|x−y|^{−s}|φ²−φ'²|dνdν+∫φ²|F|dν ≤ sup φ·Lip φ·2E(q+2)+∫φ²|F|dν. The other terms of N_0 are ≤ C(φ)E(q+2)+∫φ²dν. QED

No lower bound for the mass is needed. If 𝓡(X) = ∫h·X dν with a bounded field h (bounded transform), take F−h.

**4-2. Bounded tails are not enough: example.** Let e be a unit vector normal to an m-plane V (possible, since m ≤ d−1). For R > 1 let ν_R be the sum of H^m on the planes V+(2kR±h/2)e and of ρH^m on V+(2k+1)Re, k ∈ Z, ρ = R^{s−m+1}. Every plane exerts on a parallel one at the distance t a normal force ~ t^{m−s}. The heavy planes are planes of symmetry, so no force acts on them. The two light planes near 0 repel each other with h^{m−s}; the heavy planes push them together with ≈ C_shρR^{m−s−1} = C_sh, C_s > 0 (far planes at ±(2k+1)R, k ≥ 0, expanded at 0). By continuity there is an h = h_R with exact balance (`check.py`: s = 1.5, h → 1.1194; s = 2.3, h → 1.3149). So ν_R is reflectionless, the energies on every fixed ball are bounded, and ∫_{|y|>1}|y|^{−s−1}dν_R is bounded. For R → ∞, ν_R → H^m on V±(h_∞/2)e: two planes that repel each other. The field on them is ±c h_∞^{m−s}e, **not constant: the weak limit is not reflectionless.**

**4-3. The correct statement.**
> **Corollary C.** Let ν_j → ν weakly, sup_jE_j(q) < ∞ for every q, and **sup_j∫_{|y|>R}|y|^{−s−1}dν_j(y) → 0 for R → ∞**. If all ν_j are reflectionless, so is ν. Moreover ∫∫g(x,y)|x−y|^{1−s}dν_jdν_j → ∫∫g(x,y)|x−y|^{1−s}dνdν for all continuous g with compact support.

*Proof.* ν_j(B_q)² ≤ (2q)^{s−1}E_j(q), so the masses of balls are bounded, and so are the tails. Take φ = min(1,(q+1−|x|)^+) and Lemma A: N_0(ν_j) ≤ C(q). Theorem N gives ∫∫_{x∈B_q,|x−y|≤r}|x−y|^{1−s}dν_jdν_j ≤ C(q)r^{z_0} for all j. For ν the same bound follows by lower semicontinuity; so ν has finite energy and no atoms. Hence the parts |x−y| ≤ r of all integrals with a kernel ≤ C|x−y|^{1−s} are small, uniformly in j, and off the diagonal the kernels are continuous. This gives the convergence of the energies, and also of the first part of 𝓡_j(ψ), if B_R is replaced by a continuous cut-off (for ∫ψdν = 0 the value of 𝓡(ψ) does not depend on the cut-off). The part |y| > R is ≤ C_ψ sup_j∫_{|y|>R}|y|^{−s−1}dν_j. So 𝓡_j(ψ_j) → 𝓡(ψ) if ψ_j → ψ in the Lipschitz norm with supports in one ball. Let ∫ψdν = 0, ν ≠ 0. Choose ψ_0 ≥ 0 with ∫ψ_0dν = 1 and ψ_j = ψ−(∫ψdν_j/∫ψ_0dν_j)ψ_0. Then ∫ψ_jdν_j = 0, so 𝓡_j(ψ_j) = 0, and 𝓡(ψ) = 0. QED

*If the tails are only bounded,* the energies still converge, and for a subsequence the limit satisfies 𝓡(ψ)+∫ψ(x)Ax dν(x) = 0 whenever ∫ψdν = 0, with the constant matrix A = lim_{R→∞}lim_j∫_{|y|>R}DK(−y)dν_j(y) (tidal field of masses that go to infinity; next term of the expansion: O(|x|²/R)). In 4-2, Ae = −C_se.

*Consequence for the project.* With a bound ν_j(B(0,ϱ)) ≤ Λϱ^s for ϱ ≥ 1 the tails are automatically uniformly small, and compactness holds without any condition on small balls. In blow-up arguments **without** a growth bound at large distances, the smallness of the tails must be arranged by the choice of the scale; Theorem N does not give it.

*Literature for 4-3.* Jaye and Nazarov (Reflectionless measures I, arXiv 1409.8556, Section 8) prove that weak limits of reflectionless measures are reflectionless under two hypotheses: the sequence is *uniformly diffuse* (their (8.1): the energy of the pairs at distance < r in every ball is uniformly small) and has *uniformly restricted growth* (their (8.2): this is the tail condition of Corollary C). So the exact meaning of Theorem N is: **for non-integer s > 1 and reflectionless measures the first hypothesis is automatic, if the energies of balls and the tails are bounded.** Example 4-2 shows that the second one is not automatic and cannot be dropped.

## 5. Tests on examples

| Measure | Energy at distance ≤ r | N_0 | Result |
|---|---|---|---|
| H^m on an m-plane | c r^{g_0} | ~ 1 | consistent; so z_0 ≤ g_0 is necessary |
| H^{m+1} on an (m+1)-plane, smooth densities | c r^{1+g_0} | ~ 1 | consistent |
| stack of parallel m-planes with the spacing δ | r^{g_0}(1+r/δ), relative to (1+1/δ) | ≥ energy at 1 | consistent, ≤ r^{g_0} |
| m-plane with the density concentrated in bumps of width δ | q²δ^{1−s} per bump of mass q | tangential forces qδ^{−s} | N_0 ≥ c·energy/δ, consistent |
| δ-neighbourhood of an n-plane, n ≤ m−1 | δ^{n+1−s} per unit area, all at distance ~ δ | see below | N_0 ≥ c·energy/δ, consistent |
| lattice with fine clusters of size δ | energy inside of the clusters | see below | N_0 ≥ c·energy/δ, consistent |
| Cantor measure of dimension t ∈ (s−1,s), smoothed at δ | r^{t+1−s}, exponent as small as one likes | ∫φ²\|G\|dν ~ δ^{−(s−t)} | consistent: the weight \|G\| in (n2) cannot be dropped |
| Cantor measure of dimension t > s | r^{t+1−s}, exponent > 1 | bounded field | consistent |

*Why isolated pieces are harmless.* If a piece Q of ν of size δ has no other mass within distance δ, take X(x) = x−x_Q near Q in (n1): half of the energy of Q is ≤ δ∫_Q(|G|+far forces)dν. So energy at the distance δ without support by a larger structure costs N_0 ≥ c·energy/δ. The dangerous case are extended structures with balanced forces; Lemma 1 says that they are at least m-dimensional, and then the energy grows like r^{g_0}.

`check.py` also tests Lemma 2(a) on 40 random clustered measures (d = 2, s = 1.5, K = 1): |∫DX:dT_k| ≤ 0.006 E_k(B').

## 6. Decisive points, own derivation in short

1. **Lemma 1** is the heart: in the limit T = tM with a constant t, so 1 = tr t ≤ rank(t)/(s−1), and div(tM) = 0 makes M invariant along range t. Everything happens in one ball of radius 4N (N fixed), so only finitely many constants enter; c_m comes from a lattice in an m-plane and does not see N. Errors are measured against M(B(0,1)), and the contradiction hypothesis M(B) < c_mN^mM(B(0,1)) bounds the rest.
2. **Why the bad scales are few:** the errors E_k are sums of g_j with weights that are summable in k, and the orthogonal increments of Ψ telescope along the diagonal, with the total loss |M_{b+1}|. Both need only G(2^b) ≤ 8g and slow growth above b.
3. **Why it closes:** from (2.1), M_a(B(x,2^a)) ≤ C_*2^{−(m−2e)L}M_b(B(x,2^b)), and M_b(B(x,2^b)) ≤ L φ²U·ν(B(x,2^b)) ≤ L^3φ²u²2^{b(s−1)}. The gain is 2^{−(m+1−s−2e)L}, positive exactly because m > s−1. The new window is longer by the factor 1+c_3, so the losses C_2/L_i form a convergent series. I looked for a circle in the constants and found none.

## 7. Fixes (numbered)

**Fix 1 (to be fixed).** *Replace in "Meaning" the last sentence by:* "So reflectionless measures with bounded energies on balls and bounded tails are uniformly diffuse, and their energies converge under weak convergence. If moreover the tails are uniformly small at infinity, sup_j∫_{|y|>R}|y|^{−s−1}dν_j → 0 for R → ∞, then weak limits are reflectionless (Jaye–Nazarov I, Corollary 8.5; Corollary C). Bounded tails are not enough: Example 4-2."
**Fix 2 (small).** "For integers s the statement is false …" is not proved by (s−1)-planes: they have infinite energy, and a δ-neighbourhood of such a plane has ∫φ²|G|dν ≥ c/δ, so N_0 is not bounded. *Replace by:* "For integers s this proof does not work: rank t = s−1 is possible, and an (s−1)-plane has the same energy at each scale."
**Fix 3 (addition).** Insert Lemma A (Section 4-1) after Theorem N; otherwise (n2) remains unproved in the application.
**Fix 4 (cosmetic).** G is a vector field in (n1), (n2) and a function G(r) later: rename the field.
**Fix 5 (cosmetic).** Lemma 1(iii): "cubes **contained** in B". Lemma 2(b): the range is j ≤ k+n+2. Section 5: "S ≤ r_0^{−z_0}N_0 < ∞; N_0 > 0".

## 8. N041, N045, N050; novelty; not checked

(1) Theorem N is a tool and answers none of the three questions alone. It removes the hypothesis on small balls (comparable masses, growth) from the compactness step for all non-integer s; the tail condition must come from the choice of the scale. N050 (integer dimension) is not touched. (2) Compactness of reflectionless measures is due to Jaye and Nazarov under "uniformly diffuse"; a short search (30 December 2026) found no result that derives uniform diffuseness from the equation. (3) Not checked: Lemma 7 of `constructor_C.md` beyond the Fourier argument in Section 2, Theorems H5 and W, Remark 3.
