Curated by Paata Ivanisvili

# Statements-only brief for a second check: supplement to `reflectionless-liouville` (problems N052, N051)

Source of the claims: hostile audit A, Sections 4 and 5 (do not open that file before the reconstruction is finished). Statements only; no hints.

**Setting.** 0 < s < d, K(x) = x/|x|^{s+1} on R^d, mu a nonnegative locally finite Borel measure on R^d, E = supp mu nonempty. For f in Lip_0(R^d) (Lipschitz, compact support) with int f dmu = 0 and a unit vector e put, with any psi in Lip_0(R^d) equal to 1 in a neighbourhood of supp f,

  P_e(f) = int int <K(x-y),e> (1/2)[f(y)psi(x) - psi(y)f(x)] dmu(x)dmu(y) + int [ int <K(x-y),e> f(y) dmu(y) ] (1 - psi(x)) dmu(x)

(the pairing of Jaye and Nazarov, J. Eur. Math. Soc. 21 (2019), Section 2.3). mu is *reflectionless in direction e* if P_e(f) = 0 for all such f, and *reflectionless* if this holds for every e. mu is *s-AD-regular* if c_0 r^s <= mu(B(x,r)) <= C_0 r^s for all x in E and all r > 0, with 0 < c_0 <= C_0.

**Claim S1 (slabs, weak assumptions on the mass).** Suppose mu(B(x,r)) <= C_0 r^s for all x in R^d and r > 0, and mu(B(x_0,r)) >= a_0 r^s for one point x_0 and all r >= r_0, where a_0, r_0 > 0. If mu is reflectionless in direction e and <x,e> is bounded on E, then <x,e> is constant on E.

**Claim S2 (half-space theorem).** Let mu be s-AD-regular and reflectionless in direction e. If <x,e> is bounded below on E, then <x,e> is constant on E.

**Claim S3 (no holes).** Let n >= 1 and let mu be an n-AD-regular measure on R^n that is reflectionless for the kernel x/|x|^{n+1} in R^n (here s = n = dimension of the space; the pairing is defined by the same formula). Then supp mu = R^n, and mu is a constant multiple of Lebesgue measure.

**Claim S4 (convex hull).** Let mu be s-AD-regular and reflectionless.
(i) The closed convex hull of E is an affine subspace V of R^d.
(ii) If s = n is an integer, then either dim V = n and mu = c H^n|_V with c > 0, or dim V >= n+1. In particular, for n = d-1, mu is flat if E lies in a half-space; and for every n, mu is flat if E stays within bounded distance of an affine n-plane.
(iii) If s in (1,d-1) is not an integer, then dim V >= floor(s)+2.

**May be quoted:** Jaye-Nazarov, loc. cit., Proposition 3.3 (if s in (m-1,m), the only measure on R^m with mu(B(x,r)) <= Cr^s for all balls that is reflectionless for the s-Riesz transform is 0); standard facts on the Hardy space H^1(R^n) and the Riesz transforms.

**Report for each claim:** VALID (independent proof found), INVALID (counterexample or gap), or INCONCLUSIVE.
