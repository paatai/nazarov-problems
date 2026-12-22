Curated by Paata Ivanisvili

# Statements for a blind reconstruction (distributional-uncertainty-3, N131)

Definitions. For f in L^2(R), f^(xi) = int f(x) e^{-2 pi i x xi} dx; the spectrum of f is the closed support of f^ (up to null sets:
f has spectrum in Sigma if f^ = 0 a.e. outside Sigma). |.| is Lebesgue measure. For measurable E, Sigma in R of finite measure,
P_E is multiplication by 1_E, P_Sigma the Fourier multiplier by 1_Sigma, and
  delta(E,Sigma) = 1 - ||P_Sigma P_E||^2.
(Equivalently, delta(E,Sigma) is the least value of int_{R \ E} |f|^2 over f with ||f||_2 = 1 and spectrum in Sigma, and the best constant C(E,Sigma)
in ||f||^2 <= C (int_{R \ E} |f|^2 + int_{R \ Sigma} |f^|^2) satisfies 1/C <= delta <= 2/C.)

**Theorem A.** For every integer q >= 1 and every eta in (0,1] there are constants K, C depending only on q and eta such that the
following holds. Let b > 0 and let Sigma be a measurable set contained in a union of at most q intervals, each of length at most b,
whose pairwise distances are at least K b. Then for every measurable E in R with |E| < infinity,
  delta(E,Sigma) >= C^{-1} exp(-(pi+eta) b |E|).
Moreover, if Sigma contains an interval of length b, then for intervals E one has delta(E,Sigma) <= C_0 (1+b|E|)^{1/2} exp(-pi b |E|)
with an absolute constant C_0.

**Theorem B.** For every integer q >= 1, every eta in (0,1] and every kappa in (0,1/4] there are Q_0, C depending only on q, eta and
kappa such that the following holds. Let b > 0 and let Sigma be contained in a union of at most q intervals of length at most b, at
arbitrary positions. Then for every measurable E in R with 0 < |E| < infinity there is a set E*, a union of at most Q_0 intervals, with
|E*| <= |E|/(1-kappa) and
  delta(E,Sigma) >= C^{-1} exp(-eta b |E|) delta(E*,Sigma).

Both statements also hold with the roles of E and Sigma exchanged.
