Curated by Paata Ivanisvili

# N054, supplement to constructor_A.md: positive solutions on a line, atoms allowed (a formula)

Constructor A, target `cauchy-transform-zero-2`. Notation as in `constructor_A.md`. Part (C)(a) of the sheet treats measures without atoms.

## 1. Statement
For disjoint Borel sets E,F ⊂ ℝ let ξ=½·1_E+1_F, and for x ∈ ℝ
  φ_x=ξ−1_{(x,∞)}, L(x)=∫_ℝ|φ_x(t)|dt/|t−x| ∈ [0,∞].
(φ_x ≥ 0 on the left of x and ≤ 0 on the right of x, so φ_x(t)/(t−x) ≤ 0.)
**Theorem L.** Let ν ≥ 0 be a measure on ℝ, 0<m=ν(ℝ)<∞. ν is a solution if and only if there are disjoint Borel sets E,F with
 (i) ∫_{|t|>1}|ξ(t)−1_{(0,∞)}(t)|dt/|t|<∞;
 (ii) ν=g dx+Σ_{x∈Z}me^{−L(x)}δ_x, where Z={x : L(x)<∞}, g=0 off E and g(x)=(m/(π|x|))exp(p.v.∫(ξ(t)−1_{(0,∞)}(t))dt/(t−x)) for a.e. x ∈ E;
 (iii) ∫g dx+Σ_{x∈Z}me^{−L(x)}=m;
 (iv) every x ∈ Z is balanced: C(ν)(x)=0.
E, F are determined by ν up to null sets. For x ∈ Z we have ∫_{w≠x}dν(w)/|w−x|<∞ if and only if ∫|φ_x(t)|dt/(t−x)²<∞, and then (iv) at x is the condition
 (iv') ∫_{−∞}^x ξ(t)dt/(x−t)² = ∫_x^∞(1−ξ(t))dt/(t−x)².
For all m>0 and all E,F with (i) the right side of (ii) has a total mass ≤ m.
So, if the atoms are isolated, the solutions of mass m are given by two sets E,F with the explicit integral conditions (i), (iii), (iv').

## 2. Proof
*The function.* Let 𝓕(z)=−𝒞ν(z)=∫dν(t)/(t−z), Im z>0, and ξ=π^{−1}arg 𝓕(·+i0) ∈ [0,1] a.e. *Claim:* (i) holds and
 (2.1) 𝓕(z)=−(m/z)exp∫(ξ(t)−1_{(0,∞)}(t))dt/(t−z).
Let θ=ξ−1_{(0,∞)}. B(z)=log(−z𝓕(z)/m) has the bounded imaginary part π·(Poisson integral of θ), so B(z)=c+∫θ(t)(1/(t−z)−t/(1+t²))dt, c ∈ ℝ, and B(iy)→0 as y→∞. As tθ(t) ≤ 0, Re B(iy)=c+∫|tθ|(y²−1)/((t²+y²)(1+t²))dt; by monotone convergence ∫|tθ|dt/(1+t²)=−c<∞. This gives (i) and (2.1). Conversely, if ξ: ℝ→[0,1] satisfies (i), then (2.1) defines a function with arg 𝓕=π·(Poisson integral of ξ) ∈ [0,π] and −iy𝓕(iy)→m; so 𝓕(z)=∫dν(t)/(t−z) with a positive measure ν of mass m.
*Atoms.* For ν=δ_x, m=1, (2.1) reads −1/(z−x)=−(1/z)exp∫(1_{(x,∞)}−1_{(0,∞)})dt/(t−z). Divide:
 (2.2) (z−x)𝒞ν(z)=m e^{A(z)}, A(z)=∫φ_x(t)dt/(t−z).
For z=x+iy, y↓0: Re A=−∫|φ_x||t−x|/((t−x)²+y²)dt decreases to −L(x), and Im A=∫φ_xy/((t−x)²+y²)dt→0 if L(x)<∞ (dominated convergence). The left side tends to ν({x}). Hence ν({x})=me^{−L(x)} for every x ∈ ℝ.
*The density.* For a.e. x ∈ ℝ 𝓕(x+i0)=−C(ν)(x)+iπg(x), g the density of the absolutely continuous part of ν. By (2.1) |𝓕(x+i0)|=(m/|x|)exp(p.v.∫(ξ−1_{(0,∞)})dt/(t−x)), and arg 𝓕(x+i0)=πξ(x).
*"Only if".* Let ν be a solution. For a.e. x with g(x)>0 C(ν)(x)=0, so ξ(x)=½. For a.e. x with g(x)=0 𝓕(x+i0) is real and not 0, so ξ(x) ∈ {0,1}. Thus ξ=½·1_E+1_F, and the formulas for the density and for the atoms hold. A solution is a sum of atoms and of a density on rectifiable curves (structure theorem, item (2) of the sheet); so ν has no singular part without atoms, and this is (ii), (iii). (iv) is a part of the definition.
*"If".* Let E,F with (i) be given and let ν be the measure that belongs to ξ by (2.1). Its density is g, its atoms are me^{−L(x)}δ_x, x ∈ Z, and its mass is m; so the total mass in (ii) is ≤ m, and (iii) says that ν has no other part. On E C(ν)=−Re 𝓕(·+i0)=0 a.e., and (iv) is the equation at the atoms. So ν is a solution. The uniqueness of E,F is clear, since ξ is determined by ν.
*The balance at an atom.* Let x ∈ Z, m_x=ν({x}), ν'=ν−m_xδ_x, z=x+iy, 0<y ≤ 1, P(y)=−Im 𝒞ν'(z)=∫y dν'(t)/((x−t)²+y²), and R(y)=Re A(z)+L(x)=∫|φ_x|y²dt/(|t−x|((t−x)²+y²)) ≥ 0. By (2.2)
 (2.3) m_x+iy𝒞ν'(z)=m_xe^{R(y)+i Im A(z)}.
By Fubini's theorem ∫_0^1P dy/y is finite if and only if ∫_{w≠x}dν(w)/|w−x| is, and ∫_0^1R dy/y² is finite if and only if ∫|φ_x|dt/(t−x)² is.
If ∫|φ_x|dt/(t−x)²<∞, then R ≤ Cy, and the real part of (2.3) gives yP ≤ m_x(e^R−1) ≤ CR; so ∫_0^1P dy/y<∞. Conversely, if ∫_{w≠x}dν/|w−x|<∞, then 𝒞ν'(z) is bounded for z=x+iy, |e^{R+i Im A}−1| ≤ Cy, so |Im A|, R ≤ C'y, and the real part of (2.3) gives R ≤ C(yP+y²); so ∫_0^1R dy/y²<∞.
In this case 𝒞ν'(x+iy)→C(ν)(x) (dominated convergence), and A(x+iy)+L(x)=iy∫φ_x(t)dt/((t−x)(t−x−iy))=iy(J+o(1)) with J=∫φ_x(t)dt/(t−x)². By (2.3) C(ν)(x)=m_xJ. So C(ν)(x)=0 if and only if J=0, and this is (iv'). ∎

## 3. Examples and remarks
1. The solution with one atom on the sheet, (F)(c), 𝒞ν(z)=(z²−e)/(z((z²−a²)(z²−b²))^{1/2}), 0<e<a²<b², has E=[−b,−a]∪[a,b] and F=(−a,−e^{1/2})∪(0,e^{1/2})∪(b,∞) (sign of 𝒞ν on each interval). ξ jumps from 0 to 1 at the atom 0 and from 1 to 0 at the zeros ±e^{1/2} of 𝒞ν. (iv') at 0 holds because φ₀ is odd.
2. *Purely atomic solutions on a line.* Then |E|=0 and ξ=1_F. If all atoms x_j are isolated in supp ν, F is near each x_j an interval that starts at x_j; it ends at the next zero l_j of 𝒞ν. Then (iv') at x_j is a condition on the components I of F only: Σ_I∫_I dt/(t−x_j)²=1/(l_j−x_j), the sum over all components I ≠ (x_j,l_j).
3. *The criterion uses only the equipotential lines.* Conditions (S) and (K) of `constructor_A.md` depend only on the family of the domains D_t(x), not on the values of U. So equilibrium can be read off from the shape of the equipotential lines.

## 4. One condition for all points
For x ∈ supp ν, t>U(x), L ≥ 1 let a_L(x,t)=A((D_t△(2x−D_t))∩B(x,Lh_t))/h_t², D_t=D_t(x), h_t=h_t(x): the *asymmetry* of the level domain at the scale of its inner radius. Θ(x,r)=ν(B(x,r))/r.
**Corollary 6.** Let ν be a finite positive measure on ℂ with ∫_{w≠z}dν(w)/|w−z|<∞ at every atom z. Then ν is a solution if and only if for ν-a.e. x and every L
 (1+Θ(x,h_t))·a_L(x,t)→0 as t↓U(x)
(at atoms: as t→−∞ outside a set of t of density 0, as in Theorem 4).
So one geometric law holds at atoms and at the points of the density: *asymmetry of the level domain times density of the charge tends to 0.*
*Proof.* Points without mass: if ν is a solution, then a_L(x,t)→0 by Theorem 2(a), and Θ(x,·) is bounded at ν-a.e. such x (structure theorem); if the law holds, then a_L(x,t)→0, and Theorem 2(a) applies. Atoms: let m=ν({z}). By the proof of Theorem 4, B(z,(1−o(1))r_t) ⊂ D_t ⊂ B(z,3r_t/2+o(r_t)); hence h_t/r_t stays between two positive constants, Θ(z,h_t)=(m+o(1))/h_t, and for L ≥ 2 the ball B(z,Lh_t) contains D_t and 2z−D_t for small h_t. So the law at z says A(D_t△(2z−D_t))=o(r_t³), and by Theorem 4 this is C(ν)(z)=0. For L<2 a_L ≤ a_2. ∎
