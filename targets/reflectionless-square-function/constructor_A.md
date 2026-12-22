Curated by Paata Ivanisvili

# Reflectionless measures for the s-Riesz transform: N052(a), N055, N047 (constructor A)

Started Monday 21 December 2026, 21:04 PT. EARLY SAVE 22:20 PT (outline; the full proofs are being written).

**Status (preliminary): PROVED (to be written in full): N052(a) for 1<s<4/3 in every dimension d>=3.** Independent of the results of `targets/riesz-square-function` (same technique, but a new identity).

## Main idea

For 0<kappa<2 and s'=s+kappa<d+1 put J(rho)=int R^s rho . R^{s'} rho drho, rho>=0 smooth with compact support. Exact identity: J(rho)=int Q_x(rho) drho(x), where for each centre x

  Q_x(rho)=int [ (y-x).grad w(y) - (1-kappa/2)(w(y)-w(x)) ] |y-x|^{-s-1} drho(y),   w=|.|^{1-s'}*rho/(1-s'), grad w=R^{s'}rho

(the second term integrates to 0 by antisymmetry). Q_x is a diagonal quadratic form in the Mellin–spherical coefficients of rho about x with the multiplier xi Im k_l(xi) (times a positive constant),
k_l=Gamma((l+s+kappa/2+i xi)/2)Gamma((l-1+kappa/2-i xi)/2)/[Gamma((l+d-s-kappa/2-i xi)/2)Gamma((l+d+1-kappa/2+i xi)/2)], and this is >0 for all l and xi != 0 if 1<s<=3, in every dimension.

For a reflectionless mu, R^s mu=0 on supp mu, so J(chi_R mu) is only a boundary term. It is O( E^{1/2} (R^{-kappa} mu(B_{2R}))^{1/2} ) at infinity, where E=iint (mu(B(x,r))/r^s)^2 r^{-kappa} dr/r dmu, plus a term at the small-scale end.
If s+t/2 is not an integer for 0<=t<=kappa, the small-scale end is removed by an induction on kappa (in small steps, starting below 0). Result: E(chi_R mu) <= C R^{-kappa} mu(B_{2R}) <= C R^{s-kappa}.
If kappa>s is allowed, R->infinity gives mu=0. The conditions are s<kappa<min(2, 2(2-s)), that is 1<s<4/3.

Growth: for non-integer s in (1,3), mu != 0: mu(B(0,R)) >= c R^kappa for every kappa < 2(ceil(s)-s). This exceeds s/2 (Question 10.4) for s in (1,8/5) and (2,12/5).
