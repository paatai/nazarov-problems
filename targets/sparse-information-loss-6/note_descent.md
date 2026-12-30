Curated by Paata Ivanisvili

# Descent: the L log L inequality for (n+1, m) implies the one for (n, m). So the case n = m = 2 follows from n = 3, m = 2

30 December 2026, by the integrator. **Status: complete proof, half a page; not yet read by a second reader.** It matters for A4 (`../sparse-information-loss-5/constructor_A4.md`, n = m = 2), which has passed a hostile audit but has no blind reconstruction.

**Notation.** f ≥ 0 bounded on ℝⁿ, f ≢ 0; T(f) = (R_1^{(1)}(f,…,f), …, R_n^{(1)}(f,…,f)), where R_j^{(1)} has the kernel (x−y_1)_j|(x−y_1,…,x−y_m)|^{−mn−1}. I^* is the cube with the centre of I and twice the side. *Claim 1 for (n,m):* for all cubes I ⊂ ℝⁿ and all f with f = 0 outside I^*
 ∫_I f log(e+f/⟨f⟩_{I^*})dx ≤ C(∫_{I^*}|T(f)|^{1/m}dx+∫f dx), C = C(n,m).

**Lemma.** *Let n ≥ 1, m ≥ 2. Claim 1 for (n+1,m) implies Claim 1 for (n,m).*

*Proof.* Let ℓ be the side of I, J an interval of length ℓ, and F(x,u) = f(x)1_{J^*}(u) on ℝⁿ×ℝ. Then F = 0 outside (I×J)^* = I^*×J^*, ⟨F⟩_{(I×J)^*} = ⟨f⟩_{I^*} and ∫F = 2ℓ∫f. Let T′ be the operator T in ℝ^{n+1}. Claim 1 for F and I×J says
 ℓ∫_I f log(e+f/⟨f⟩_{I^*})dx ≤ C(∫_{I^*×J^*}|T′(F)|^{1/m}dxdu+2ℓ∫f). (1)
Let x ∈ I^* and u ∈ J^*, s = dist(u, ℝ∖J^*) > 0, and write |x−y|² = Σ_i|x−y_i|², |u−v|² = Σ_i|u−v_i|². For almost every (x,u) the principal values are the limits for ε → 0 of the integrals in which |·|² is replaced by |·|²+ε² in the kernel (the difference is the convolution with the dilations of an odd integrable kernel, and tends to 0 at the Lebesgue points). For ε > 0 we have, for j ≤ n,
 T′_j(F)(x,u) = ∫Πf(y_i)(x−y_1)_j∫_{(J^*)^m}(|x−y|²+|u−v|²+ε²)^{−(mn+m+1)/2}dv dy.
If the inner integral is taken over ℝ^m, it is c_*(|x−y|²+ε²)^{−(mn+1)/2} with c_* = ∫_{ℝ^m}(1+|a|²)^{−(mn+m+1)/2}da. So, for ε → 0,
 T′_j(F)(x,u) = c_*T_j(f)(x)−E_j(x,u) (j ≤ n), T′_{n+1}(F)(x,u) = −E_{n+1}(x,u), (2)
where E_j is the integral over v ∉ (J^*)^m with ε = 0 (it converges, because then |u−v| ≥ s); for j = n+1 the kernel has the factor u−v_1, and the integral over all v ∈ ℝ^m is 0, because the integrand is odd in u−v. In all cases the numerator is at most the root of |x−y|²+|u−v|². Hence
 |E_j(x,u)| ≤ ∫Πf(y_i)∫_{|a|≥s}(|x−y|²+|a|²)^{−m(n+1)/2}da dy ≤ C∫Πf(y_i)(|x−y|+s)^{−mn}dy ≤ C(∫f(y)(|x−y|+s)^{−n}dy)^m,
because |x−y| ≥ |x−y_i| for every i. (In the last term y ∈ ℝⁿ.) For y ∈ I^* and 0 < s ≤ ℓ we have ∫_{I^*}(|x−y|+s)^{−n}dx ≤ C(1+log(ℓ/s)). Therefore
 ∫_{J^*}∫_{I^*}|E_j|^{1/m}dxdu ≤ C∫f(y)dy·2∫_0^ℓ(1+log(ℓ/s))ds = 4Cℓ∫f. (3)
By (2) and (3), and since (a+b)^{1/m} ≤ a^{1/m}+b^{1/m}, ∫_{I^*×J^*}|T′(F)|^{1/m} ≤ C(ℓ∫_{I^*}|T(f)|^{1/m}dx+ℓ∫f). Insert this in (1) and divide by ℓ. ∎

**Consequence for n = m = 2.** Claim 1 for (3,2) is proved (A6: hostile audit VALID; blind reconstruction, Sections 18 to 20, level 2). By the lemma Claim 1 holds for (2,2). This is Theorem 5 of A4. The other statements follow with results of `blind_reconstruction.md` that are proved there for all n and m (level 1):
* Corollary 2 of A4 (packing, Σ_{R∈𝒮,R⊂Q}σ(R) ≤ C max_j‖R_j^{(1)}‖^{1/2}σ(Q)): Proposition 13 and "Claim 2 from Claim 1" (Section 16); the latter uses only Hölder's inequality and N_* ≥ c.
* Theorem 6 of A4 (the exponents for 1 < p < 2): "Claim 3 from Claim 2" (Section 16), that is Section 13(b) with m = 2, which uses the dimension only through the packing estimate. Sharpness: Theorem 2(c) of the paper `sparse-information-loss-multilinear`, for all n.

So the results of A4, except its criterion (Proposition 5) and its own certificate (Lemma 4), have a second proof that does not use A4. In the same way (2,2) gives (1,2), which is known.

(Numerical control of the constant c_* and of the bound for E_1, n = 1, m = 2: `code_integrator/descent_check.py`; no part of the proof.)

**What a second reader should check:** (2), that is, the constant c_* and the vanishing of the last component; the bound for E_j near the end points of J^*, where s → 0; that Section 16 and Section 13(b) of the blind report are valid for n = 2.
