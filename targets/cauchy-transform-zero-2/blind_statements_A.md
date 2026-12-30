Curated by Paata Ivanisvili

# N054, target cauchy-transform-zero-2: statements for a blind reconstruction (setting and claims only)
**Setting.** ν ≠ 0 is a finite positive Borel measure on ℂ, A is area, B(x,r) a closed disc, C_rν(x)=∫_{|x−w|>r}dν(w)/(x−w), C(ν)(x)=lim_{r→0}C_rν(x), Θ(x,r)=ν(B(x,r))/r. ν is a *solution* if C(ν)(x) exists and equals 0 for ν-a.e. x. U(z)=∫(log|z−w|−log⁺|w|)dν(w) ∈ [−∞,∞) (subharmonic, ΔU=2πν). For t>U(x) let D_t(x) be the component of the open set {U<t} that contains x (it is simply connected and ≠ ℂ), h_t(x)=dist(x,ℂ∖D_t(x)).
**(S)** Let ν({x})=0. ν is *balanced at x* if for every L ≥ 1, with D_t=D_t(x), h_t=h_t(x): A((D_t△(2x−D_t))∩B(x,Lh_t))/h_t²→0 as t↓U(x).
**(K)** For a simply connected domain D ≠ ℂ and z ∈ D let f: 𝔻→D be conformal, f(0)=z, f'(0)>0, κ(D,z)=f''(0)/(2f'(0)²). Let z be an atom of ν. For r>0 let ν_r be ν without the charge in {0<|w−z|≤r}, and D the level domain of ν_r that contains z, at any level so low that its closure lies in {|w−z|<r}. κ_r(z)=κ(D,z) (it does not depend on the level). (K) at z: κ_r(z)→0 as r→0. (z isolated in supp ν: z is a critical point of the inner radius of its level domains D_t(z), t small.)
**May be used without proof** (earlier papers of this project).
[PS] Call x tame if there is M<∞ with max(|C_rν(x)|−M,0)/Θ(x,r)→0 as r→0. The restriction of ν to the tame points is Σa_jδ_{z_j}+Σg_iℋ¹|_{Γ_i}+μ₀, countable sums, Γ_i rectifiable curves, 0 ≤ g_i ∈ L¹(ℋ¹|_{Γ_i}), Θ(x,r)→0 at μ₀-a.e. x.
[P0] The set of all x with Θ(x,r)→0 and C(ν)(x)=0 is ν-null.

**Theorem 1.** ν is a solution if and only if (S) holds at ν-almost every x with ν({x})=0 and (K) holds at every atom.
**Theorem 2.** (a) For every finite ν ≥ 0: C(ν)=0 ν-a.e. on {x : ν({x})=0} if and only if (S) holds ν-a.e. on this set. In this case, for ν-a.e. x without mass the sets h_t^{−1}(D_t(x)−x) converge, locally in area, to a strip {|Im(e^{−iα}y)|<1} as t↓U(x). (b) At every atom κ_r(z)=−C_rν(z)/ν({z}).
**Theorem 3.** (a) A finite or infinite sequence of positive numbers m_j with Σm_j<∞ is the sequence of masses of a purely atomic solution Σm_jδ_{x_j} (distinct points) if and only if it has one element or is infinite; in the infinite case one can take x_j ∈ (−1,1), all isolated in supp ν. (b) For distinct z₁,…,z_J ∈ ℂ, m_j>0 and ε>0 there is β ≥ 0 without atoms, β(ℂ)<ε, carried by 3J analytic arcs in the ε-neighbourhood of {z_j}, such that Σm_jδ_{z_j}+β is a solution.
**Theorem 4.** Let z be an atom, m=ν({z}), ∫_{w≠z}dν(w)/|w−z|<∞, D_t=D_t(z), A(D_t)=πr_t². As t→−∞ outside a set T with |T∩[−s−1,−s]|→0 (s→∞): A(D_t△(2z−D_t))/r_t³→8|C(ν)(z)|/m.
