# Second check: N044 (P069-Q3), a direct proof that A_2 implies Helson–Szegő

Independent second check of the proposed change UNCLEAR → SOLVED (preprint). Done Dec 21, 2026 (03:48–04:20 UTC), read-only; the preprint, its TeX source and all test scripts were kept in `/tmp` only.

## Verdict: CONFIRMED SOLVED (preprint)

- **Proof read, no gap.** The whole preprint was read from its TeX source and checked line by line: Lemma 2.1, Lemma 2.2, Lemmas 2.5–2.7, Proposition 2.8, Proposition 3.1. I found no mathematical gap; the problems I did find are typos and one routine step that is only sketched (the transfer to the line, see §2.9).
- **Direct: yes.** No step uses boundedness of H on L²(w) or any other weighted norm inequality for H. That rules out the Hunt–Muckenhoupt–Wheeden theorem, the Coifman–Fefferman good-λ inequality, Muckenhoupt's maximal theorem, the Helson–Szegő theorem and the Treil–Volberg argument (§2.8).
- **Constructive: no.** u and v come from the Hahn–Banach theorem. The result is quantitative, though: ‖v‖∞ ≤ α([w]_{A2}) < π/2 and ‖u − ∫_T log w dm‖∞ ≤ 2C([w]_{A2}), with every constant explicit. The margin π/2 − α is of the optimal order 1/[w]_{A2} (§2.12).
- **Provenance.** All three authors are identifiable human mathematicians: Michigan State University PhDs (2020–21) in weighted harmonic analysis, with refereed papers in that area. The preprint does not disclose any AI assistance. Only v1 exists; it is unrefereed. No citing paper, comment or dispute was found.

Five-line summary:
1. arXiv:2610.32922v1 (Grigoriadis, Paparizos, Psaromiligkos; 23 Oct 2026; 15 pp.) was read completely. Each step of Lemma 2.1, 2.2, 2.5–2.7 and Propositions 2.8 and 3.1 holds.
2. The proof is direct. Its key estimate |∫ f log w| ≤ M‖f‖₁ + (π/2+η)‖Hf‖₁ comes from an explicit superharmonic function, built by gluing harmonic pieces in the style of Pichorides and Essén. Reverse Hölder then gives a coefficient α < π/2, and Hahn–Banach gives ‖v‖∞ ≤ α < π/2 (a strict inequality).
3. The proof is not constructive, because of the Hahn–Banach step. All bounds are explicit in [w]_{A2}, and π/2 − α ≍ 1/[w]_{A2} is optimal.
4. The paper works on the circle T. Its transfer to ℝ (Cayley map, Poisson form of A2, H on L^∞(ℝ) modulo constants) takes three sentences in §1.1, but it is routine, and the argument is written out in §2.9 below.
5. The authors are humans with refereed records in this field. There is no AI-assistance disclosure and no citing, commenting or disputing work, and as of Dec 21, 2026 there is no v2 or journal version.

## 1. The claim checked

- C. Grigoriadis, M. Paparizos, G. Psaromiligkos, *A direct proof of the equivalence of the A2 and the Helson–Szegő conditions*, arXiv:2610.32922v1 [math.CA, cross-listed math.AP], submitted 23 Oct 2026, 15 pages, MSC 42A50. There is no journal reference. Its only DOI is the arXiv DOI 10.48550/arXiv.2610.32922. zbMATH Open has a preprint record for it, 903225469.
- **Theorem 1 (p. 2).** Let 0 < w < ∞ a.e. on T. Then w ∈ A2(T) (meaning w, w⁻¹ ∈ L¹ and the supremum is taken over all arcs, including T itself) if and only if w = e^{u+Hv} a.e. for some real u, v ∈ L^∞(T) with ‖v‖∞ < π/2. Here H is the periodic Hilbert transform, with Fourier multiplier −i sgn n.
- The direction N044 asks about (A2 ⇒ HS) is **Proposition 3.1** (pp. 12–13). Proposition 3.2 (pp. 13–14) is the converse; it is the classical argument in the style of García-Cuerva and is not needed for N044.
- The structure matches what the first-pass worker reported. Lemma 2.1 is self-improvement (reverse Hölder, pp. 3–4) and Lemma 2.2 is the Poisson form of A2 (pp. 4–6). Definitions 2.3–2.4 and Lemma 2.5 (p. 6) cover superharmonicity via local harmonic upper supports. Lemma 2.6 is the "entropy" function (pp. 7–8) and Lemma 2.7 is the glued superharmonic function (pp. 8–11). Proposition 2.8 is the key estimate (pp. 11–12) and Proposition 3.1 is the Hahn–Banach step.

## 2. Mathematical check

Notation: [w] = [w]_{A2}, σ = w⁻¹, ρ = 1 − 1/(4[w]), and P is the Poisson extension with respect to dm = dt/2π.

### 2.1 Lemma 2.1 (pp. 3–4): self-improvement
Claim. Let δ = −log ρ/(2 log 4) and D = 2^δ/(1 − 4^δρ). Then ⟨w^{1+δ}⟩_I ≤ D⟨w⟩_I^{1+δ}, the same holds for σ, and [w^{1+δ}] ≤ D²[w]^{1+δ}.
- Take E ⊂ I with |E| ≤ |I|/2, where E is any measurable set, so a union of stopping arcs is allowed. Cauchy–Schwarz gives |I|²/4 ≤ w(I∖E)σ(I) ≤ [w]|I|²·w(I∖E)/w(I), hence w(E) ≤ ρw(I). Correct.
- Stopping time. Let Q run over the maximal dyadic subarcs of J with ⟨w⟩_Q > 2⟨w⟩_J. Their total length is at most |J|/2, so w(∪Q) ≤ ρw(J). The bound on the parent arc gives ⟨w⟩_Q ≤ 4⟨w⟩_J. Dyadic Lebesgue differentiation gives w ≤ 2⟨w⟩_J a.e. off ∪Q. Correct.
- Iterating gives w(G_n) ≤ ρⁿw(I), and w ≤ 2·4ⁿ⟨w⟩_I a.e. on G_n∖G_{n+1}, with |∩G_n| = 0. Summing, ∫_I w^{1+δ} ≤ 2^δ⟨w⟩_I^δ w(I) Σ(4^δρ)ⁿ, where 4^δρ = ρ^{1/2} < 1. Correct.
- This is the classical reverse Hölder inequality. It is a statement about the weight alone, involves no operator, and is proved from scratch.

### 2.2 Lemma 2.2 (pp. 4–6): Poisson form of A2
Claim. 1 ≤ Pw·Pσ ≤ (512/3)[w]² on D. Conversely, if Pw·Pσ ≤ K on D then [w] ≤ (1+π²)²K.
- The lower bound is Cauchy–Schwarz with respect to the probability measure P_z dm.
- Upper bound for |z| ≤ 1/2: there P_z ≤ 3.
- Upper bound for |z| = r > 1/2. Use the arcs I_k of normalized length 2^{k−N}, with I_N = T. From |ζ−z|² ≥ d² + 8t² (where d = 1−r) one gets Pg(z) ≤ 4Σ_{k≤N}2^{−k}⟨g⟩_{I_k}. From w(I_k) ≤ ρw(I_{k+1}) one gets ⟨w⟩_{I_k}⟨σ⟩_{I_l} ≤ [w](2ρ)^{|k−l|}. Finally Σ_{k,l}4^{−min(k,l)}ρ^{|k−l|} = (4/3)(1+ρ)/(1−ρ) ≤ (32/3)[w], which gives (512/3)[w]². Correct.
- Converse. Take z_I = (1−ℓ)e^{it_I}; then P_{z_I} ≥ 1/((1+π²)ℓ) on I. For ℓ > 1/2 use z = 0 instead. Correct.
- The only problems are typos on p. 5 (listed in §2.11).

### 2.3 Lemma 2.5 (p. 6): local harmonic upper supports imply superharmonicity
This is the standard maximum-principle argument. Set q_ε = q + ε(|z−c|² − R²). Suppose q_ε − B had an interior positive maximum at z_0. Then q_ε − S would have a local maximum at z_0, yet its circle means exceed its value at the centre by εr², a contradiction. The super-mean inequality then follows from the Poisson extension of B on ∂D(c,R). Correct.

### 2.4 Lemma 2.6 (pp. 7–8): the entropy function
Definition: E(R;ζ) = p log(R/p) + Re(ζ log ζ), where ζ = p + iq and p > 0.
- Harmonic support. Apply log t ≤ t − 1 with t = p₀R/(R₀p). For all R, p > 0 this gives p log(R/p) ≤ (p₀/R₀)R + (log(R₀/p₀) − 1)p, with equality at (R₀, p₀); indeed (R,p) ↦ p log(R/p) is concave and 1-homogeneous. So E(R(z);Z(z)) ≤ S(z) with S harmonic, and equality holds at z₀. Correct.
- Pointwise bounds. E − p log R = (p/2)log(1+q²/p²) − q arctan(q/p) = pψ(q/p), where ψ(t) = ½log(1+t²) − t arctan t ≤ 0. Hence p log R − (π/2)|q| ≤ E ≤ p log R. Correct.
- Continuous extension to p = 0. E(R;iq) = −(π/2)|q| and E(R;0) = 0, provided R is locally bounded above and below. Correct.

### 2.5 Lemma 2.7 (pp. 8–11): the glued superharmonic function (core of the paper)
Hypotheses: U, V > 0 harmonic and h harmonic on D, with −log V ≤ h ≤ log U and 1 ≤ UV ≤ K; F = x + iy holomorphic. Parameters: 0 < ε < 1/4 with ε log K + d_ε < η, where d_ε = arctan 2ε + ε log(1 + 1/(4ε²)), and M = (π/2+η+1)/(2ε). Then M > (log K)/2.

I checked every claim:
- **The function O.** O = E(U;F) − Mx on {x>0}, O = E(V;−F) + Mx on {x<0}, and O = −(π/2)|y| on {x=0}. O is continuous by Lemma 2.6 and has harmonic supports on {x≠0}. Everywhere O ≥ xh − M|x| − (π/2)|y|, using x log U ≥ xh for x > 0 and (−x)log V ≥ xh for x < 0. Correct.
- **The cone.** Let 𝒞 = {|x| < 2ε|y|}, let τ = sgn y (locally constant on 𝒞), and let Z_± = (±½ − iτε)F. Then p_± = ε|y| ± x/2 > 0 and p_+ − p_− = x. Since |εx| < |y|/2, the imaginary parts q_± have opposite signs and |q_+| + |q_−| = |y|. Correct.
- **The function Q.** Q = E(U;Z_+) + E(V;Z_−) − η|y| has harmonic supports on 𝒞. It satisfies Q ≥ p_+log U + p_−log V − (π/2+η)|y| ≥ xh − (π/2+η)|y|, because p_+(log U − h) + p_−(log V + h) ≥ 0. Correct.
- **On the axis** {x = 0, y ≠ 0}, with t = |y|: Q − O = t(ε log(UV) + d_ε − η) < 0, using π/2 − arctan(1/(2ε)) = arctan 2ε. I recomputed this identity independently. Correct.
- **On the cone edges** {|x| = 2ε|y| > 0}: one of p_± vanishes, so Q ≥ |x|log R_x − (π/2+η)|y| while O ≤ |x|log R_x − M|x|. Hence Q − O ≥ (2εM − π/2 − η)|y| = |y| > 0. Correct.
- **Definition of B and its local behaviour.** B = min(O,Q) on 𝒞 and B = O off 𝒞. Near the axis B = Q; near the edges B = O; elsewhere B is the minimum of two functions that both have harmonic supports, so the support of whichever branch attains the minimum works.
- **At zeros of F.** At a zero z₀ of F we have B(z₀) = 0. B is continuous there by the squeeze xh − M|x| − (π/2+η)|y| ≤ B ≤ |x|(|log U| + |log V|). Put c = (log U(z₀) − log V(z₀))/2. Then the harmonic function c·Re F is a support at z₀, because near z₀ we have log U − M < c < M − log V (this follows from M > (log K)/2 and UV ≤ K). Correct.
- **Conclusion.** B is continuous and has a local harmonic upper support at every point, so it is superharmonic by Lemma 2.5. Moreover B ≥ hx − M|x| − (π/2+η)|y|, B = 0 on F⁻¹(0), and M = M(K,η). Correct.
- **The cone correction is necessary.** As |x| → 0, O + (π/2)|y| behaves like |x| log(1/|x|), which is a convex cusp along {x=0}. So O alone is not superharmonic, as the remark before the proof says. (With the paper's large M this defect only shows at scales around e^{−M}.)

### 2.6 Proposition 2.8 (pp. 11–12): the key estimate
Claim: |∫ f log w dm| ≤ M‖f‖₁ + (π/2+η)‖Hf‖₁ for every real mean-zero trigonometric polynomial f, with M = M([w], η).
- Set h = P(log w), U = Pw, V = Pσ. Jensen's inequality for the probability measure P_z dm gives −log V ≤ h ≤ log U, and Lemma 2.2 gives 1 ≤ UV ≤ K = (512/3)[w]².
- The polynomial F = 2Σ_{n≥1} f̂(n)zⁿ has boundary values f + iHf and F(0) = 0, so B(0) = 0. The super-mean inequality on |z| = r then gives ∫(h_r x_r − M|x_r| − (π/2+η)|y_r|) dm ≤ 0.
- Let r → 1. Then h_r → log w in L¹, while x_r → f and y_r → Hf uniformly because the sums are finite. Applying the same argument to −f gives the absolute value. Correct.
- M depends only on K and η, that is, only on [w] and η.

### 2.7 Proposition 3.1 (pp. 12–13): the duality step (question (b))
- **Coefficient below π/2.** By Lemma 2.1, w^{1+δ} ∈ A2 with [w^{1+δ}] ≤ D²[w]^{1+δ}. Apply Proposition 2.8 to w^{1+δ} with η = πδ/4 and divide by 1+δ. This gives |∫ f log w| ≤ C‖f‖₁ + α‖Hf‖₁ with α = π(δ+2)/(4(δ+1)) and π/2 − α = πδ/(4(δ+1)) > 0. I checked the arithmetic.
- **Hahn–Banach.** Work in X = L¹(T;ℝ) ⊕ L¹(T;ℝ) with the norm C‖g‖₁ + α‖k‖₁. The functional Λ(f,Hf) = ∫ f log w on the graph subspace Y is bounded by this norm; Y need not be closed. Extend Λ by the real Hahn–Banach theorem. Its restrictions to the two coordinates are given by u₀, a₀ ∈ L^∞ with ‖u₀‖∞ ≤ C and ‖a₀‖∞ ≤ α, since the dual of L¹ is L^∞ on a finite measure space. Correct.
- **From the functional to the representation.** By Parseval in unweighted L²(T), ∫a₀Hf = −∫(Ha₀)f. So q = log w − u₀ + Ha₀ ∈ L¹ annihilates every real mean-zero trigonometric polynomial, and q equals a constant c a.e. (by Fejér means). Therefore log w = (u₀ + c) + H(−a₀) a.e.
- **Strict inequality.** ‖v‖∞ = ‖a₀‖∞ ≤ α < π/2. The inequality is strict, with explicit margin πδ/(4(δ+1)).
- **What "Hv" means.** On T, H is the L²(T) Fourier multiplier and v ∈ L^∞ ⊂ L², so Hv ∈ L²(T) is a genuine function and log w = u + Hv holds a.e.; the free constant of the conjugate function is absorbed into u. On ℝ, where Hv for v ∈ L^∞ is only defined modulo constants (in BMO), see §2.9.
- **Bound on u.** u − ∫_T log w dm = u₀ − ∫u₀, so ‖u − ∫log w‖∞ ≤ 2C([w]). The paper does not state this, but it follows at once from the proof.

### 2.8 Directness audit (question (a))
The proof of the forward direction uses exactly the following:
- the A2 inequality, Cauchy–Schwarz and Jensen;
- dyadic Lebesgue differentiation;
- elementary Poisson-kernel estimates and L¹ convergence of Poisson integrals;
- basic facts about harmonic and holomorphic functions (mean value property, Poisson formula on discs);
- the explicit function B;
- the real Hahn–Banach theorem and L¹–L^∞ duality;
- H as an unweighted L²(T) multiplier (Parseval, skew-adjointness);
- Fejér means.

No weighted norm inequality for H, or for any singular or maximal operator, appears anywhere. In particular the proof does not use L²(w)-boundedness of H, Hunt–Muckenhoupt–Wheeden, the Coifman–Fefferman good-λ inequality, Muckenhoupt's maximal theorem, the Helson–Szegő theorem, or the Treil–Volberg proof. Those works, and the sharp-weight papers, are cited only in the historical introduction (pp. 1–3).

Two possible concerns about hidden uses:
- **Reverse Hölder.** Lemma 2.1 is the reverse Hölder inequality; one of its classical sources is a 1974 paper of Coifman and Fefferman. But it is a property of the weight alone and is proved in the paper from scratch. It is not the Coifman–Fefferman weighted inequality for singular integrals.
- **The key estimate.** Proposition 2.8 is linear in log w and involves only unweighted L¹ norms of f and Hf. It is strictly weaker than (W). For w(e^{it}) = |1 − e^{it}|, the circle analogue of |t|, one has log w = Hv with ‖v‖∞ = π/2, so the estimate holds with η = 0 and M = 0, yet this w is not in A2. So it is not (W) in disguise.

### 2.9 Circle-to-line transfer (question (c))
The paper's justification is three sentences in §1.1 (p. 2): the Cayley transform relates the two settings, the A2 conditions correspond via their Poisson formulations, and harmonic conjugates correspond up to a constant that is absorbed into u. The details are not written out, but the reduction is routine. Here it is in full.
1. **A2 on the line in Poisson form.** Let w ∈ A2(ℝ). The proof of Lemma 2.2 works verbatim on the upper half-plane ℍ, using the intervals I_k = [x₀ − 2^k y₀, x₀ + 2^k y₀], k ≥ 0. There are now infinitely many of them, but the double sum still converges because ⟨w⟩_{I_k}⟨σ⟩_{I_l} ≤ [w](2ρ)^{|k−l|}. This gives sup_ℍ P_ℍ[w]·P_ℍ[w⁻¹] ≤ c[w]²_{A2(ℝ)}, and in particular ∫(w + w⁻¹)(1+t²)⁻¹dt < ∞. The converse half gives [w]_{A2(ℝ)} ≤ π² sup P_ℍ[w]P_ℍ[w⁻¹].
2. **Moving the weight to the circle.** Let C(z) = (z−i)/(z+i) and W = w∘C⁻¹. Harmonic measure is conformally invariant, so P_D[W](C(z)) = P_ℍ[w](z). The converse half of Lemma 2.2 then gives W ∈ A2(T) with [W]_{A2(T)} ≤ (1+π²)²c[w]²_{A2(ℝ)}.
3. **Moving the representation back.** Theorem 1 gives log W = U + H_T V with ‖V‖∞ ≤ α([W]) < π/2. Put v = V∘C and u₁ = U∘C. The function P_D[V] + i·(its harmonic conjugate), composed with C, is holomorphic on ℍ with real part P_ℍ[v]. The imaginary part has a.e. boundary values (H_T V)∘C, because C is conformal up to the boundary away from ∞, preserves null sets and preserves non-tangential approach.
   On the other hand, for v ∈ L^∞(ℝ), Hv is defined modulo constants as the modified Hilbert transform, with kernel 1/(x−t) + t/(1+t²). It is the a.e. boundary value of a harmonic conjugate of P_ℍ[v]. Two harmonic conjugates differ by a constant, so Hv = (H_T V)∘C + c₀. Hence log w = u + Hv with u = u₁ − c₀ ∈ L^∞ and ‖v‖∞ = ‖V‖∞ < π/2, and all bounds depend only on [w]_{A2(ℝ)}.
4. **Signs.** H_T has multiplier −i sgn n, so f + iH_T f extends holomorphically into D. The line transform with kernel 1/(π(x−t)) satisfies H cos = sin, so f + iHf extends holomorphically into ℍ. C maps ℍ onto D preserving orientation, so the conventions agree.

Assessment: no gap. This is an omission in the exposition, fixable in one paragraph.

### 2.10 Independent numerical sanity check of Lemma 2.7
The test scripts are in `/tmp` and are not part of the repository.
- **Setup.** B was built exactly as in the paper, with U = P[w], V = P[1/w] and h = P[log w]. Three random weights w = exp(trigonometric polynomial) were used, with K = 1.05·sup UV between 2.0 and 15.7. F was a random analytic polynomial of degree 6 with F(0) = 0. I took η ∈ {0.4, 0.15}, with ε chosen by the paper's rule; this gives M between 29 and 123.
- **Super-mean test.** I tested avg over ∂D(c,r) of B ≤ B(c) on 41,760 circles of radius 10⁻⁵ to 0.9. The centres were random, on the axis {x = 0}, on the cone edges, and at the zeros of F. The largest value of avg − B(c) was −2.8·10⁻¹³: never positive.
- **Pointwise bounds.** hx − M|x| − (π/2+η)|y| ≤ B ≤ |x|(|log U| + |log V|) held at 200,000 random points. The integrated inequality ∫_{|z|=r} B ≤ 0 held for r = 0.5, 0.9 and 0.99.
- **Negative controls (to show the test can detect failures).** O alone with M = 0 gives avg − O(c) = +0.06 for centres on {x = 0}. B with M = 2 instead of the required 35.4 gives +0.11 just inside the cone edges. The same centres with the paper's M give −1.4·10⁻⁷.

### 2.11 Minor issues found (none affects correctness)
- p. 5, proof of Lemma 2.2:
  - "w(I_{j+1}∖I_j) ≥ 1/(4A)" should read "≥ w(I_{j+1})/(4[w])"; the symbol A is never defined in this proof and means [w].
  - In "w(I_k) = w(I_{k+1}) − w(I_{k+1}∖I_k) ≤ ρw(I_{j+1})", the index j should be k.
  - "(1+ρ)/(1−ρ) ≤ 8A" means 8[w].
- p. 10, proof of Lemma 2.7: "|x(x)|" should be "|x(z)|".
- p. 2, §1.1: the transfer to the line is asserted but not written out (§2.9 above).
- Proposition 3.1 does not state the bound on u; ‖u − ∫ log w‖∞ ≤ 2C([w]) follows from the proof (§2.7 above).

### 2.12 Is it constructive? Is it quantitative?
- **Not constructive.** u and v come from a Hahn–Banach extension, which is not unique and is not given by a formula in w.
- **Everything else is explicit.** B is a formula in Pw, Pw⁻¹, P(log w) and F. The constants are:
  - δ = −log(1 − 1/(4[w]))/(2 log 4), η = πδ/4 and α = π(δ+2)/(4(δ+1));
  - ε and M = (π/2+η+1)/(2ε), both explicit in K_δ = (512/3)[w^{1+δ}]² ≤ (512/3)D⁴[w]^{2+2δ};
  - C = M/(1+δ).
- **Resulting bounds.** ‖v‖∞ ≤ α([w]), with π/2 − α ≈ 0.071/[w] as [w] → ∞, and ‖u − ∫ log w‖∞ ≤ 2C([w]).
- **The order of the margin is optimal.** For w = |t|^a with a ↑ 1 one has [w] ≍ 1/(1−a). Every representation of this weight must have ‖v‖∞ ≥ aπ/2: otherwise, by the easy direction HS ⇒ A2, w^s ∈ A2 for some s > 1/a, which is false. So π/2 − ‖v‖∞ ≤ (1−a)π/2 ≍ 1/[w].
- **Against the sheet's wish.** The sheet's "ideally constructive … with bounds depending only on Q_w" is met for the bounds but not for an explicit construction of u and v.

## 3. Provenance

### 3.1 AI-assistance disclosure
There is none. I checked:
- the full PDF text;
- the complete TeX source, including all comment lines and the one `comment` environment (which only hides a draft theorem statement), plus an unused colour macro;
- the arXiv comments field ("15 pages, no figures");
- the acknowledgements (p. 3), which thank I. Uriarte-Tuero "for bringing this problem to their attention".

There is no statement about software or automated tools, and nothing in the source points to machine generation. Undisclosed assistance cannot be ruled out from a text alone, but there is no evidence for it. Under the catalog policy this is a human-authored preprint.

### 3.2 Authors
Sources: OpenAlex author records, Crossref and DataCite DOI records, and university pages. No contact addresses are reproduced here.
- **Christos Grigoriadis** (OpenAlex A5087309270).
  - PhD in Mathematics, Michigan State University, 2021. Dissertation: "The necessary and sufficient conditions in weighted inequalities for singular integrals and a local Tb theorem with an energy side condition" (DataCite DOI 10.25335/gx4d-mn67).
  - The University of Cyprus directory lists him as teaching staff (Special Scientist) in the Department of Mathematics and Statistics since 2022. The preprint itself gives a private, non-university address in Nicosia.
  - Papers: Colloq. Math. (2022, with Paparizos; DOI 10.4064/cm8405-1-2021); arXiv:2009.12091 (2020); arXiv:2011.05637 (2020, with Paparizos, E. Sawyer, C.-Y. Shen and I. Uriarte-Tuero).
- **Michail Paparizos** (OpenAlex A5039860500).
  - PhD in Mathematics, Michigan State University, 2021. Dissertation: "A two weight local Tb theorem for fractional singular integrals and refined constants for the averaging Hardy operator" (DataCite DOI 10.25335/01tk-8m03).
  - Listed as Specialist, Department of Mathematics, Michigan State University (research area: harmonic analysis).
  - Papers: Colloq. Math. 2022; arXiv:2011.05637; arXiv:2611.29082 (Nov 2026, with Psaromiligkos).
- **Georgios Psaromiligkos** (OpenAlex A5026759464).
  - PhD, Michigan State University, supervised by A. Volberg. Dissertation: "Two weighted Carleson embeddings on multi-trees and multi-disk" (DOI 10.12681/eadd/55785).
  - Postdoctoral fellow at Virginia Tech 2021–2023 (department page). Teaching in the Department of Mathematics, University of Thessaly (Lamia); the department page confirms the position, and a second faculty profile gives 2024 as the start.
  - Refereed papers: Rev. Mat. Iberoam. 38 (2022) (DOI 10.4171/rmi/1378); Canad. J. Math. (2024) (DOI 10.4153/s0008414x24000117); two notes in C. R. Math. (2020).

Assessment: three identifiable human mathematicians. They are early-career (PhDs 2020–21) and have refereed publications in weighted and two-weight harmonic analysis, which is exactly the area of the problem. They are not anonymous; they are not senior. I take this to satisfy "established human researchers" in the sense of the policy (identifiable researchers with a refereed track record in the field). The coordinator should decide whether a stricter reading, such as senior researchers only, was intended.

### 3.3 Citations, comments, disputes
None were found as of Dec 21, 2026:
- OpenAlex work W7223708930 has cited-by count 0, and the `cites:` filter returns 0 works.
- A second public citation-graph index also lists 0 citing papers.
- OpenAlex full-text search for "2610.32922" returns 0 works.
- OpenAlex title/abstract search for "Helson-Szego" since 2026-10-01 returns 1 work, the preprint itself.
- Among the 3 arXiv API hits for all:"Helson-Szego", the preprint is the newest.
- Four web searches about the paper or the question (one aimed at MathOverflow) returned only the arXiv pages, a few aggregator or mirror pages that reproduce the abstract or PDF, and one automatically generated (machine-written) summary page. There is no human commentary, critique or dispute, and no MathOverflow thread.

### 3.4 Versions
Only v1 exists (23 Oct 2026; the abs page for v2 returns 404). There is no journal reference and no DOI other than the arXiv DOI.

### 3.5 Prior art and openness context
- The question was recorded as open in the source (Nazarov–Treil–Volberg, arXiv:1003.1596, §2, p. 5). C. Pérez, S. Treil and A. Volberg (arXiv:1006.2630, 2010) also write: "Till nowdays nobody knows how to obtain directly Helson–Szegö condition from Hunt–Muckenhoupt–Wheeden condition."
- N. J. Kalton and C. Le Merdy (arXiv:math/9910163, §2) give a self-contained equivalence of Helson–Szegő type. However, they define "A2 weight" as boundedness of the Riesz projection on L²(w), which is condition (W) itself, so this is not a direct proof from the Muckenhoupt condition and does not anticipate the preprint.
- I found no earlier direct proof. This is consistent with the preprint's own literature statement, which cites García-Cuerva's 1982 survey and the notes to Chapter VI of Garnett's book.

## 4. Recommendation for the catalog
- Change the literature status of N044 to **SOLVED (preprint)**. Citation: Grigoriadis–Paparizos–Psaromiligkos, arXiv:2610.32922 (2026), Theorem 1, forward direction = Proposition 3.1 (on T); §1.1 for the transfer to ℝ.
- Suggested note for the sheet: "Direct but not constructive. u and v are obtained by the Hahn–Banach theorem from the estimate |∫ f log w| ≤ M‖f‖₁ + (π/2+η)‖Hf‖₁ (Prop. 2.8), which is proved with an explicit superharmonic function. The bounds are explicit in Q_w: ‖v‖∞ ≤ α(Q_w) < π/2 with π/2 − α ≍ 1/Q_w. The paper works on the circle; the line case follows by the Cayley transform (routine, sketched in §1.1 of the paper). The 'ideally constructive' refinement (explicit u, v) is not addressed."
- `catalog/papers/P069.md` and `catalog/openness/B_riesz.md` paraphrase the question as "direct, constructive". The verbatim source asks only for a direct proof, and the sheet says only "ideally constructive". Keeping a constructive version as a separate open item would be a reclassification decision, not a literature finding.

## 5. Searches done (Dec 21, 2026)
| Query | Tool | Hits |
|---|---|--:|
| `id_list=2610.32922` | arXiv API | 1 (v1 only) |
| abs pages `2610.32922v1`, `v2` | arXiv | v1 200, v2 404 |
| "direct proof equivalence A2 Helson-Szego conditions" | OpenAlex works search | 17 (1 relevant: the preprint) |
| `cites:W7223708930` | OpenAlex | 0 |
| `fulltext.search:2610.32922` | OpenAlex | 0 |
| `fulltext.search:"Helson-Szego condition"`, year 2026 | OpenAlex | 0 |
| `title_and_abstract.search:Helson-Szego`, from 2026-10-01 | OpenAlex | 1 (the preprint) |
| authors "Christos Grigoriadis" / "Michail Paparizos" / "Georgios Psaromiligkos" | OpenAlex authors | 4 / 1 / 2 profiles (1 relevant each) |
| works of A5087309270 / A5039860500 / A5026759464 | OpenAlex | 4 / 4 / 13 |
| `search_string=2610.32922` | zbMATH Open API | 1 (record 903225469; later requests returned 502) |
| author and keyword searches | zbMATH Open API | server errors (502); not completed |
| citations of arXiv:2610.32922 | second citation-graph index | 0 |
| `all:"Helson-Szego"`, newest first | arXiv API | 3 (the preprint is newest) |
| `au:Paparizos_M` | arXiv API | 1 (other author queries rate-limited, 429; covered by OpenAlex) |
| "direct proof" "Helson-Szego" A2 Grigoriadis Paparizos Psaromiligkos 2026 | web search | 5 (arXiv pages, mirrors, machine summary) |
| "arXiv 2610.32922" | web search | 5 (arXiv pages, listing, aggregators) |
| A2 implies Helson–Szegő direct proof … superharmonic Hahn–Banach | web search | 5 (preprint; Kalton–Le Merdy 1999; Pérez–Treil–Volberg 2010; others irrelevant) |
| direct proof A2 ⇒ HS ‖v‖ < π/2 (aimed at MathOverflow) | web search | 5 (preprint; NTV; Pérez–Treil–Volberg; no Q&A thread) |
| one query per author (name + institution) | web search | identity and position pages found |

## 6. Links (HTTP status on Dec 21, 2026; titles and authors checked against each page or record)
- https://arxiv.org/abs/2610.32922: 200. Title "A direct proof of the equivalence of the A2 and the Helson--Szego conditions"; authors Christos Grigoriadis, Michail Paparizos, Georgios Psaromiligkos; v1 23 Oct 2026; comments "15 pages, no figures"; math.CA, math.AP; MSC 42A50.
- https://arxiv.org/abs/2610.32922v1: 200. https://arxiv.org/abs/2610.32922v2: 404 (no v2).
- https://arxiv.org/pdf/2610.32922: 200 (15 pages).
- https://arxiv.org/e-print/2610.32922: 200 (redirects to the source; single file `helsonszego.tex`, 1209 lines).
- https://arxiv.org/html/2610.32922v1: 200.
- https://export.arxiv.org/api/query?id_list=2610.32922: 200.
- https://arxiv.org/list/math/2026-10?show=100&skip=7200: 200 (entry [7226] is the preprint).
- https://doi.org/10.48550/arXiv.2610.32922: 200.
- https://api.openalex.org/works/W7223708930: 200 (type preprint, cited-by count 0; same title and authors).
- https://api.openalex.org/works?filter=cites:W7223708930: 200 (0 results).
- https://api.openalex.org/authors/A5087309270, …/A5039860500, …/A5026759464: 200 each.
- https://api.zbmath.org/v1/document/_search?search_string=2610.32922: 200 at 04:01 UTC (record 903225469: same title and authors; source "Preprint, arXiv:2610.32922 [math.CA] (2026)"); 502 on later requests (server errors).
- https://doi.org/10.4064/cm8405-1-2021: 502 at the publisher (temporary). https://api.crossref.org/works/10.4064/cm8405-1-2021: 200 ("Counterexample to the off-testing condition in two dimensions", Grigoriadis, Paparizos, Colloquium Mathematicum, 2022).
- https://doi.org/10.4171/rmi/1378: 200 ("Carleson embedding on the tri-tree and on the tri-disc", Mozolyako, Psaromiligkos, Volberg, Zorin-Kranich, Rev. Mat. Iberoam., 2022).
- https://doi.org/10.4153/s0008414x24000117: 200 ("On restricted Falconer distance sets", Gaitan, Greenleaf, Palsson, Psaromiligkos, Canad. J. Math., 2024).
- https://doi.org/10.12681/eadd/55785: 200 (Psaromiligkos dissertation).
- https://doi.org/10.25335/gx4d-mn67 and https://doi.org/10.25335/01tk-8m03: 403 at the library landing page (blocks scripted access). https://api.datacite.org/dois/10.25335/gx4d-mn67 and https://api.datacite.org/dois/10.25335/01tk-8m03: 200 (Grigoriadis and Paparizos dissertations, Michigan State University, 2021).
- https://arxiv.org/abs/2009.12091, https://arxiv.org/abs/2011.05637, https://arxiv.org/abs/2004.06207, https://arxiv.org/abs/2611.29082: 200 each (earlier and later works of the authors).
- https://www.ucy.ac.cy/directory/el/profile/cgrigo01: 403 to scripted requests; the content was retrieved with a page-fetch tool (University of Cyprus directory entry for C. Grigoriadis).
- https://math.uth.gr/academp/psaromiligkos/?lang=en: 200 (University of Thessaly department page for G. Psaromiligkos).
- https://directory.natsci.msu.edu/directory/Directory/Department/3?group=7&page=2: 200 (MSU Department of Mathematics directory listing M. Paparizos).
- https://arxiv.org/abs/1003.1596: 200 (source of N044). https://arxiv.org/abs/1006.2630: 200 (Pérez–Treil–Volberg). https://arxiv.org/abs/math/9910163: 200 (Kalton–Le Merdy).
