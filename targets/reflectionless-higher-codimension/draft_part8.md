# 10. Bearing on the question, and what stays open

**10.1.** N051 asks whether every measure in 𝓡(d,n,c_0,C_0) is flat; N052(b) is the same question inside the classification problem. The case n=1 is known (Jaye–Nazarov), n=d-1 is Theorem 1 of `targets/constant-potential-flat`. For 2<=n<=d-2 this file reduces the question, for good pairs, to the exclusion of large singular sets at infinity:

**Missing lemma.** *There is no μ in 𝓡(d,n,c_0,C_0), 2<=n<=d-2, with 0 in S(μ) and H^{n-1}(S(μ)∩B(x,r))=∞ for all x in S(μ), r>0.*

For good pairs the missing lemma is equivalent to a positive answer (Theorem 6(c),(d)). Any of the following would be enough (good pairs):
- (L1) a bound μ({x in B(0,1): dist(x,S)<δ})<=Cδ for all δ>0 and all μ in 𝓡 (this gives H^{n-1}(S∩B)<∞). The porosity (7.6) gives only the power δ^{c} with a small c>0;
- (L2) the boundary modulo 2 of Σ is always zero, or always of locally finite mass;
- (L3) at every point x of S some affine function supports u|_Σ from below at x along one sequence of scales tending to 0 or ∞ (Theorem 5 applied to a limit).

**10.2. Picture of a hypothetical counterexample.** By Theorem 6 its blow-downs are "foams": regular sheets of all sizes, on each of which u is constant, which are attached along (n-1)-dimensional edges to a closed set S of dimension in [n-1,n); every edge is an accumulation set of sheets with other values of u; the total mass of the edges is infinite near every point of S; and from every point of S one can descend inside S at a linear rate, at all scales. Seen from a point of S the measure is not close to a cone at any scale (Lemma 7.5 and Theorem 5).
In dimension n=1 such a set does not exist, because then H^1(S)=0 while 9.5(d) gives H^1(S∩B)>0.

**10.3. What was tried and why it fails.**
1. *A maximum principle for |∇u|^2.* For n=d-1 this function is subharmonic across Reg and gives the theorem. For m=d-n>=2, (1/2)Δ|∇u|^2=|D^2u|^2+(m-1)∇u.∇∫|X-y|^{-n-1}dμ has no sign; the corresponding quadratic form in μ, with centre X off Σ, is not positive on positive measures.
2. *Extremal densities.* P(x,r)=r∫(|x-y|^2+r^2)^{-(n+1)/2}dμ(y)=∂_ru(x,r) (u extended to R^{d+1}) satisfies Δ_TP+P_rr<=0 for every n-plane T ⊂ R^d, with equality only for flat μ supported in T. So P has no interior minimum on T×(0,∞). On Σ×(0,∞) there is the additional term H.∇P, H the mean curvature of the sheet, and its sign at an extremal point is not controlled.
The same happens for the maximum of (u(x,r)-u(x))/r. A proof by a quadratic certificate "positive semidefinite + pointwise non-negative kernel" is impossible for such one-sided extremal problems when n>=2, because any two points lie in an n-plane through the centre.
3. *Averages over Σ of the identity (7.4)* are circular: by antisymmetry the first term disappears, and one obtains only the Carleson condition behind Lemma 7.6.
4. *Exit times.* By Theorem 1 u(x)<=E u(X_τ) for (n+1)-dimensional controlled diffusions. This contradicts 9.1 if from every x in S the set {u<=u(x)-cr} is hit before leaving B(x,r) with probability >=1-o(1); the known geometry of S gives only a positive probability.
5. *Energy identity with two exponents* (`targets/reflectionless-square-function`): at density dimension n the main term diverges and the finite part has no sign.
6. *Counterexamples.* Products with R^{n-1} reduce to n=1 and are flat. Cones are flat (good pairs). For n=2, d=4 unions of orbits {|z_1|=a_i,|z_2|=b_i} of the torus, periodic under a dilation: the two scalar force components on each orbit were computed with elliptic integrals (`code_A/torus_forces.py`, `code_A/torus_search.py`); with 1 to 4 orbits per period and densities bounded below no equilibrium was found, the forces always point outward. [numerical, not a proof]
