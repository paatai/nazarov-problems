Curated by Paata Ivanisvili

# N054, target cauchy-transform-zero-2, supplement: statements for a blind reconstruction (setting and claims only)
**Setting.** As in `blind_statements_A.md` (solution, U, D_t(x), h_t(x)); its Theorems 1–4 may be used, and also: every solution is a sum of point masses and of a density on countably many rectifiable curves.
For disjoint Borel sets E,F ⊂ ℝ let ξ=½·1_E+1_F, φ_x=ξ−1_{(x,∞)}, L(x)=∫_ℝ|φ_x(t)|dt/|t−x| ∈ [0,∞] for x ∈ ℝ.
**Theorem L.** Let ν ≥ 0 be a measure on ℝ, 0<m=ν(ℝ)<∞. ν is a solution if and only if there are disjoint Borel sets E,F with
(i) ∫_{|t|>1}|ξ(t)−1_{(0,∞)}(t)|dt/|t|<∞;
(ii) ν=g dx+Σ_{x∈Z}me^{−L(x)}δ_x, Z={x : L(x)<∞}, g=0 off E and g(x)=(m/(π|x|))exp(p.v.∫(ξ(t)−1_{(0,∞)}(t))dt/(t−x)) for a.e. x ∈ E;
(iii) ∫g dx+Σ_{x∈Z}me^{−L(x)}=m;
(iv) C(ν)(x)=0 for every x ∈ Z.
E,F are determined by ν up to null sets. For all m>0 and all E,F with (i) the right side of (ii) has a total mass ≤ m. For x ∈ Z: ∫_{w≠x}dν(w)/|w−x|<∞ if and only if ∫|φ_x(t)|dt/(t−x)²<∞, and in this case (iv) at x is equivalent to
(iv') ∫_{−∞}^x ξ(t)dt/(x−t)²=∫_x^∞(1−ξ(t))dt/(t−x)².
**Corollary 6.** Let ν be a finite positive measure on ℂ with ∫_{w≠z}dν(w)/|w−z|<∞ at every atom z, and let a_L(x,t)=A((D_t△(2x−D_t))∩B(x,Lh_t))/h_t², Θ(x,r)=ν(B(x,r))/r. Then ν is a solution if and only if for ν-a.e. x and every L ≥ 1: (1+Θ(x,h_t))a_L(x,t)→0 as t↓U(x) (at atoms: as t→−∞ outside a set T with |T∩[−s−1,−s]|→0).
