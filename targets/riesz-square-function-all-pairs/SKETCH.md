Curated by Paata Ivanisvili

# Extending the Riesz square-function identity to all pairs (s,d) (notes, 21 December 2026, 21:10 PT)

Background: `targets/riesz-square-function/SKETCH.md`. There the L^2 norm of the s-Riesz transform is written as (1/(2(s-1))) int dmu(x) iint B_x(y,z)dmu(y)dmu(z) with an explicit kernel B_x, which is positive definite in (y,z) for every x when (s,d) is "good":
min(s,d-s)<=3, or d<=11. For d>=12 and s near d/2 the form is NOT positive: the multiplier at spherical degree l=0 and small frequency tau is negative (d=12, s=6: Im k_0(tau)<0 for small tau; critical condition psi(s/2)+psi((d-s)/2) < psi(-1/2)+psi((d+1)/2)).
A complete solution for all 1<s<d would settle N037, N041, N045, N050, N056 (and give a new proof for N046) in full generality.

## What is needed

Notation: p=|x-y|, q=|x-z|, r=|y-z|, K(u)=u|u|^{-s-1}, P_x=K(x-y).K(x-z), p_s=P_x+P_y+P_z. For a kernel B_x(y,z) (a function of a triangle with a marked vertex, symmetric in the other two vertices) let Sym B = B_x(y,z)+B_y(x,z)+B_z(x,y).
Since iiint p_s dmu^3 = 3 int |R^s mu|^2 dmu, any B with Sym B = c p_s (c>0) gives an identity int |R^s mu|^2 dmu = (1/c) int dmu(x) iint B_x dmu dmu for smooth compactly supported densities (absolute convergence must be checked).

Find B with
(i) Sym B = c p_s, c>0;
(ii) for every x, the quadratic form mu -> iint B_x dmu dmu is >=0 for all positive measures mu. Sufficient: B_x = (positive definite kernel) + (pointwise non-negative kernel) + (products f(y)g(z)+g(y)f(z) with f,g>=0);
(iii) non-degeneracy in degree l=1: the positive definite part has multiplier b_1(tau) >= c(1+|tau|)^{-N} for all real tau. This suffices: the square function of Jaye–Nazarov–Tolsa (Adv. Math. 2018) is of degree l=1 with a smooth compactly supported profile, and their Theorem 1.3 then gives the Wolff energy and Jones energy conditions
(see Section 0.1 of `catalog/recheck/sweep2_B.md`). Better: b_l(tau)>0 for all l and tau != 0.

Trap: B_x = P_x satisfies (i) and (ii) but is the trivial identity (|R^s mu(x)|^2); its multiplier is a delta at l=1, tau=0, so (iii) fails. Blind numerical fits (non-negative least squares on sample triangles) find only this trivial solution; impose (iii) with a margin and validate on independent triangles.

## Structure

- Kernel of Sym: B_x(y,z)=F(x,y;z)+F(x,z;y) with F antisymmetric in its first two arguments, F(x,y;z)=-F(y,x;z). Homogeneity -2s and invariance under isometries.
- Radial family: F=|x-y|^{-sigma}(|y-z|^{-gamma}-|x-z|^{-gamma}), sigma+gamma=2s. The good kernel is B0=(s-1)(P_y+P_z)+[p^{-s-1}(r^{1-s}-q^{1-s})+q^{-s-1}(r^{1-s}-p^{1-s})], i.e. gamma=s-1.
- Vector family: F=|x-y|^{-sigma-1}(x-y).[V(z-y)+V(z-x)] with V odd, e.g. V(w)=w|w|^{-gamma-1}; P_y+P_z is of this type (sigma=gamma=s).
- More general F(x,y;z)=H(p,q,r)-H(p,r,q).
- Multipliers. For kernels homogeneous of degree -2s and rotation invariant about x, B_x=(pq)^{-s}beta(t,c), t=log(p/q), c=cos(angle), and
  b_l(tau)=int beta_l(t)e^{-i tau t}dt, beta_l(t)=|S^{d-2}| int_{-1}^1 beta(t,c)G_l(c)(1-c^2)^{(d-3)/2}dc, G_l normalized Gegenbauer polynomial. For the kernel p^{-sigma}r^{-gamma}+q^{-sigma}r^{-gamma} (sigma+gamma=2s):
  b_l(tau)=2 Re{ pi^{d/2} Gamma((d-gamma)/2)/Gamma(gamma/2) * Gamma((l+s-i tau)/2)Gamma((l+gamma-s+i tau)/2) / [Gamma((l+d-s+i tau)/2)Gamma((l+d+s-gamma-i tau)/2)] },
  valid when l+gamma-s>0 (otherwise after subtraction of the leading terms at infinity, by analytic continuation). Verify numerically (code_sketch/check_mult.py does this for B0).
- Subtracting the rank-one term -p^{-sigma}q^{-gamma}-q^{-sigma}p^{-gamma} for gamma<s removes the l=0 divergence; for gamma<s-1 the l=1 term must be subtracted as well (this is where the vector family helps).
- At tau=0, B0 has b_l(0)=0 for l != 1. A correction must not make b_l(0) negative for any l.
- For large d with s fixed (d->infinity) the condition for positive definiteness in every dimension is: beta(t,c)=sum_l c^l beta_l(t) with all beta_l positive definite functions of t. If such a B exists for a given s it works for all d.

## Ideas to try
1. Linear programming over finite families (several gamma's, vector terms, angular modifications such as F=|x-y|^{-sigma} C(angle at z)...) with exact Gamma-function multipliers, constraints on a grid of (l,tau) plus asymptotics for large l and large tau; maximize the margin in (iii). An infeasibility certificate (a dual functional) is also informative; it would tell what kind of measure defeats the approach.
2. Positive measures only: pointwise non-negative parts help (for s<=1, p_s>=0 pointwise: Menger curvature). For which s near 1 or in the middle can a pointwise non-negative part repair l=0?
3. Other monotonicity formulas: polyharmonic or higher-order extension for d-s+1>2; Weiss functionals with a homogeneity parameter; averages over slices or projections onto subspaces of dimension k with s in (k-1,k] (the pair (s,k) is good), using Fubini for |x|^{1-s} on slices.
4. Prove the JNT square function bound in another way, e.g. a perturbative argument with B0 and an absorption of the negative l=0 part by the l=1 part or by the growth condition (the bad set of (l,tau) is compact: l=0, |tau|<tau_0(s,d)).
