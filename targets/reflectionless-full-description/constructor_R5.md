Curated by Paata Ivanisvili

# Reflectionless measures that minimize the energy: rigidity (N060)

Problem N060. Constructor R, fifth report, 30 December 2026. Independent of `constructor_R.md` - `constructor_R4.md`, except for the formula (K1) of `constructor_R4.md` ([R4]).

**Status: PARTIAL for N060; a complete classification under one natural hypothesis.** Reflectionless measures are the critical points of the renormalized Riesz energy under displacements of mass. Proved: the local MINIMIZERS of this energy are only c m_d and, up to a rigid motion, the half-space measures c (x_d)_+^{(s-d+1)/2} m_d. So rigidity, which is false for all reflectionless measures (`constructor_R.md`), holds for the minimizers; every other reflectionless measure (hyperplanes, their periodic families, spheres, undulated layers) is a critical point that is not a local minimizer.

## 1. Claims

d >= 2, d-1 < s < d, u(x) = |x|^{1-s}, sig = (d-s+1)/2 in (1/2,1), beta = s-d+1 = 2-2sig. Let mu be a diffuse measure with restricted growth, int(1+|x|)^{-1-s}dmu < infinity. Since u(x-y) = u(y)-grad u(y).x+O(|x|^2|y|^{-1-s}) for |y| >= 2|x|, the renormalized potential
V(x) = int [u(x-y)-1_{|y|>1}(u(y)-grad u(y).x)]dmu(y) in (-infinity,infinity]
is well defined, lower semicontinuous and in L^1_loc(dx) and L^1_loc(mu). For signed measures eta with compact support, int d eta = 0 and int x d eta = 0 the number int V d eta does not depend on the normalization of V by affine functions.

**Definition.** mu is a *local minimizer* if int V d eta + (1/2)int int u(x-y)d eta(x)d eta(y) >= 0 for all signed measures eta with compact support, mu+eta >= 0, int d eta = 0, int x d eta = 0, |eta| of finite energy int int u d|eta|d|eta|, and int|V|d|eta| < infinity. (This is the energy of mu+eta minus the energy of mu. The conditions on eta fix the mass and the centre of mass; they are needed because only mu, not its potential, is given.)

**Theorem M.** For a diffuse measure mu != 0 with restricted growth the following are equivalent.
(i) mu is a local minimizer.
(ii) There is an affine function l with V >= l on R^d and V = l on supp mu.
(iii) mu = c m_d, or mu = c((x-x_0).e)_+^{beta/2}m_d for some c > 0, x_0 in R^d and a unit vector e.
These measures are reflectionless.

**Corollary.** A reflectionless measure that is singular, or whose support is neither R^d nor a half-space, is not a local minimizer: its energy can be lowered by a compactly supported change that keeps mass and centre of mass.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| (i) <=> (ii) (Section 3) | [proved] |
| v = V-l is convex (Section 4) | [proved]; uses the extension to R^{d+1} (Caffarelli-Silvestre) and the local maximum principle for subsolutions with the A_2 weight abs(y)^a (Fabes-Kenig-Serapioni) |
| Contact set contains a cone with interior, power gain in the growth (Section 5) | [proved] |
| (ii) => (iii) (Section 6) | [proved]; uses the classification of convex global solutions of the obstacle problem, Caffarelli, Ros-Oton, Serra, Invent. Math. 208 (2017), Theorem 4.1 |
| (iii) => (ii), reflectionless | [proved]; the second part is sheet item (8) |

Nobody else has checked the text.

## 3. First variation

*(ii) => (i).* Let eta = eta^+-eta^- be admissible. Then eta^- <= mu, so int(V-l)d eta^- = 0 and int V d eta = int(V-l)d eta = int(V-l)d eta^+ >= 0; and int int u d eta d eta >= 0, because u is a positive definite kernel (0 < s-1 < d).

*(i) => (ii).* Let CC be the set of the vectors (int d eta, int x d eta, int V d eta) in R^{d+2}, eta = t(sigma-tau), t >= 0, sigma >= 0 with bounded density and compact support, 0 <= tau <= mu|_B for some ball B. It is a convex cone. If (0,0,-1) in CC, take such an eta; for small q > 0, q eta is admissible and changes the energy by -q+O(q^2) < 0, a contradiction. So a hyperplane separates (0,0,-1) from CC: there is (a_0,b,lam) != 0, lam >= 0, with int(a_0+b.x+lam V)d eta >= 0 for all these eta. With tau = 0: a_0+b.x+lam V >= 0 almost everywhere; with sigma = 0: a_0+b.x+lam V <= 0 mu-almost everywhere. If lam = 0, then b = 0 and a_0 >= 0 by the first and a_0 <= 0 by the second inequality (mu != 0), which is impossible. So lam > 0; put l = -(a_0+b.x)/lam. V >= l almost everywhere, hence everywhere, since V(x) is the limit of the means of V over B(x,r), r -> 0. V <= l mu-almost everywhere, hence on supp mu, since V is lower semicontinuous. QED

From now on (ii) holds, v = V-l, so v >= 0, and v = 0 on supp mu. C denotes constants independent of R. a(R) := int_{|y|>R}|y|^{-1-s}dmu -> 0, mu(B_R) = o(R^{1+s}).

*V is locally bounded.* For x in B_R, V(x)-u*mu|_{B_R}(x) >= -C_R (for |y| > 2R the integrand is O(R^2|y|^{-1-s}), for R < |y| < 2R it is >= -C_R, and the affine terms with |y| < R are bounded). So u*mu|_{B_R} <= C_R on supp mu cap B_R, and by the maximum principle for Riesz potentials u*mu|_{B_R} <= 2^{s-1}C_R everywhere. As V <= u*mu|_{B_{2R}}+C_R on B_R and V >= l, V is locally bounded.

## 4. v is convex

*Extension.* Let a = 1-2sig = s-d in (-1,0), X = (x,y) in R^{d+1}, L_af = div(|y|^a grad f). |X|^{1-s} is a multiple of the fundamental solution of L_a (d+1+a = s+1). Let
U(X) = int [|X-z|^{1-s}-1_{|z|>1}(|z|^{1-s}-grad u(z).x)]dmu(z), z in R^d x {0}, and Ut = U-l(x).
Then Ut(x,0) = v(x), Ut in H^1_loc(|y|^a) (mu|_{B_R} has a bounded potential, hence finite energy), and L_aUt = -c_0mu on {y = 0}, c_0 > 0, that is
int|y|^agrad Ut.grad phi dX = c_0int phi(x,0)dmu  for bounded phi in H^1(|y|^a) with compact support.   (1)
*|Ut| is a subsolution.* Let psi_j be smooth, odd, nondecreasing, psi_j -> sign. As psi_j(Ut) = 0 on supp mu, (1) with phi psi_j(Ut), phi >= 0, gives int|y|^apsi_j(Ut)grad Ut.grad phi = -int|y|^aphi psi_j'(Ut)|grad Ut|^2 <= 0, and j -> infinity. By the local maximum principle, m(R) := sup_{B_R}|Ut| satisfies
m(R) <= CR^{-s-1}int_{B_{2R}}|y|^a|Ut|dX <= C[R^2a(4R)+R^{1-s}mu(B_{4R})+int_{1<|z|<4R}(|z|^{1-s}+R|z|^{-s})dmu(z)+1+R].   (2)
(For |z| < 4R, int_{B_{2R}}|y|^a|X-z|^{1-s}dX <= CR^2.) All terms are o(R^2), the integral because int_{1<|z|<4R}|z|^{-1-s}|z|^qdmu = o(R^q) for q = 1, 2. So m(R) = o(R^2).
*Differences.* For h in R^d let D_hf(x,y) = f(x+h,y)-f(x,y), and let mu^h be the image of mu under x -> x-h, so L_a(Ut(.+h)) = -c_0mu^h. Let |h| <= R/16 and let eta be a cut-off function.
- (1) with phi = eta^2Ut: the right side is 0, so int_{B_R}|y|^a|grad Ut|^2 <= CR^{-2}int_{B_{2R}}|y|^aUt^2 <= CR^{s-1}m(2R)^2.
- (1) for D_hUt with phi = eta^2D_hUt: the right side is c_0int eta^2D_hv d(mu^h-mu) <= 0, because D_hv = -v <= 0 on supp mu^h (there v(x+h) = 0) and D_hv = v(.+h) >= 0 on supp mu. So int_{B_{R/2}}|y|^a|grad D_hUt|^2 <= CR^{-2}int_{B_{3R/4}}|y|^a|D_hUt|^2 <= CR^{-2}|h|^2int_{B_R}|y|^a|grad Ut|^2.
- For w = Ut(.+h)+Ut(.-h)-2Ut = [D_h D_hUt](.-h) it follows that int_{B_{R/4}}|y|^aw^2 <= |h|^2int_{B_{R/2}}|y|^a|grad D_hUt|^2 <= C|h|^4R^{s-3}m(2R)^2.
*w^- = max(-w,0) is a subsolution.* w = v(.+h)+v(.-h) >= 0 on supp mu. Let phi >= 0 and let psi_j(t), t >= 0, increase from psi_j(0) = 0 to 1 as j -> infinity (t > 0). Then
int|y|^agrad w.grad(phi psi_j(w^-)) = c_0int phi psi_j(w^-)d(mu^h+mu^{-h}) - 2c_0int phi psi_j(w^-)dmu >= 0,
since the last integral is 0. The left side is -int|y|^apsi_j(w^-)grad w^-.grad phi-int|y|^aphi psi_j'(w^-)|grad w^-|^2. So int|y|^agrad w^-.grad phi <= 0.
By the local maximum principle sup_{B_{R/8}}w^- <= C(R^{-s-1}int_{B_{R/4}}|y|^aw^2)^{1/2} <= C|h|^2R^{-2}m(2R) -> 0 as R -> infinity. So w >= 0, in particular v(x+h)+v(x-h)-2v(x) >= 0 for all x and h. As v is locally bounded, v is convex and continuous. QED

## 5. The contact set

Let Lam = {v = 0}, a closed convex set that contains supp mu.

**Lemma 1.** Lam contains a set x_1+Gam, Gam a convex cone with nonempty interior.

Proof. *Lam is unbounded.* Otherwise mu is finite with compact support and v = u*mu+l_1 with an affine l_1. As v >= 0 and u*mu -> 0 at infinity, l_1 is a constant >= 0; but on supp mu, l_1 = -u*mu < 0, a contradiction.
*Its asymptotic cone Lam_inf has nonempty interior.* Suppose not; then Lam_inf is orthogonal to some unit vector e, and for every eps > 0 there is C_eps with |x.e| <= eps|x|+C_eps on Lam. We may assume 0 in supp mu. For h = He, H > 0,
0 <= v(h)+v(-h)-2v(0) = int k_h dmu, k_h(y) = u(h-y)+u(h+y)-2u(y).
Let |y| >= r_0 := C_eps/eps, y in Lam, t = H/|y|, y.e = kap|y|, |kap| <= 2eps. Then k_h(y) = |y|^{1-s}[f(kap)+f(-kap)-2], f(kap) = (1+t^2-2t kap)^{-(s-1)/2}. If t >= 8eps, then t^2-4eps t >= t^2/2 and f(+-kap) < 1. If t <= 8eps, Taylor's formula gives f(kap)+f(-kap)-2 <= -(s-1)t^2+Ct^2(t+eps)^2 < 0 for eps small. So k_h(y) < 0 for all y in supp mu with |y| >= r_0 and all H, while int_{|y|<r_0}k_hdmu -> -2int_{|y|<r_0}u dmu < 0 as H -> infinity. This is a contradiction.
Since Lam is closed and convex, Lam+Lam_inf is contained in Lam. QED

**Lemma 2 (power gain).** There are c in (0,1) and C with a(R) <= CR^{-c}, mu(B_R) <= CR^{1+s-c}, sup_{B_R}|v| <= CR^{2-c} and |v(x)-v(x')| <= CR^{1-c}|x-x'| on B_R, for all R >= 1.

Proof. By Lemma 1 there is C_4 such that for every rho >= 1 a ball B(z,2rho) with |z| <= C_4rho is contained in Lam. For x in B(z,rho), V = l on the closed ball of radius rho about x, so the mean of V over its boundary is V(x):
int [W_rho(|y-x|)-|y-x|^{1-s}]dmu(y) = 0,  W_rho(r) = mean of u over a sphere of radius rho whose centre has distance r from 0.
W_rho >= 0, and W_rho(r) >= r^{1-s}+a_1rho^2r^{-1-s} for r > rho, a_1 > 0 ([R4], (K1)). So a_1rho^2int_{|y-x|>rho}|y-x|^{-1-s}dmu <= int_{|y-x|<=rho}|y-x|^{1-s}dmu. Averaging over x in B(z,rho), rho^2int_{|y-z|>2rho}|y-z|^{-1-s}dmu <= C rho^{1-s}mu(B(z,2rho)). So with a constant C_5, R^{1+s}a(R) <= C_6mu(B_R) for all R >= C_5. The function LL(R) = mu(B_R)+R^{1+s}a(R) = int min(1,(R/|y|)^{1+s})dmu satisfies RLL'(R) = (1+s)R^{1+s}a(R) = (1+s)(LL(R)-mu(B_R)) almost everywhere, so R(d/dR)log(R^{-1-s}LL(R)) = -(1+s)mu(B_R)/LL(R) <= -(1+s)/(1+C_6) for R >= C_5. This gives the first two bounds for some c in (0,1). Insert them in (2): int_{1<|z|<4R}|z|^{1-s}dmu <= CR^{2-c} and int_{1<|z|<4R}|z|^{-s}dmu <= CR^{1-c} by dyadic summation (c < 1); so m(R) <= CR^{2-c}. A convex function v with 0 <= v <= m(2R) on B_{2R} has the Lipschitz constant m(2R)/R on B_R. QED

## 6. End of the proof

*mu has a locally bounded density and v is C^1.* Let V_1 = u*mu|_{B_8}, let phi >= 0 be smooth with support in B_1. V-V_1 is C^2 on B_4. Since w_h = v(.+h)+v(.-h)-2v >= 0, V_1(x+h)+V_1(x-h)-2V_1(x) >= -C|h|^2 for |x| <= 1, |h| <= 1, and it is >= -2V_1(x) >= -C for |h| > 1. As (-Delta)^{sig}V_1 = c_1mu|_{B_8}, c_1 > 0,
c_1int phi dmu = int V_1(-Delta)^{sig}phi = -c_2 lim_{eps->0}int phi(x)int_{|h|>eps}[V_1(x+h)+V_1(x-h)-2V_1(x)]|h|^{-d-2sig}dh dx <= C int phi dx.
By translation and dilation mu has a locally bounded density; since |grad u| <= C|x|^{-s} is locally integrable, V is C^1.

*The equation for differences.* For h in R^d, (-Delta)^{sig}D_hv = c_1(mu^h-mu) in the sense of distributions.   (3)
Indeed for mu|_{B_R} in place of mu this is clear. Let phi be a test function, |(-Delta)^{sig}phi| <= C(1+|x|)^{-d-2sig}. D_hV-D_hu*mu|_{B_R}-const is O(|x|a(R)) for |x| < R/2, which contributes O(a(R)) because 2sig > 1; for |x| > R/2, |D_hv| <= C|x|^{1-c} contributes O(R^{1-2sig}), int_{|x|>R/2}|x|^{-d-2sig}int_{|y|<R}|D_hu(x-y)|dmu(y)dx <= CR^{-2sig-s}mu(B_R) = o(R^{1-2sig}), and the constant is O(R) and contributes O(R^{1-2sig}). Let R -> infinity.

*Case Lam = R^d.* Then v = 0, mu^h = mu for all h by (3), so mu = c m_d.

*Case Lam != R^d.* Translate so that 0 is a boundary point of Lam. We apply Theorem 4.1 of Caffarelli, Ros-Oton and Serra to v with the operator L = -(-Delta)^{sig}. Its hypotheses hold: v is C^1, convex, v >= 0, v = 0 on the closed convex set Lam; for x outside Lam (where mu = 0), by (3), L(v-v(.-h))(x) = -c_1mu(x)+c_1mu(x-h) >= 0 in the sense of distributions, and dividing by |h|, L(grad v) = -c_1grad mu = 0 there; finally |grad v| <= CR^{1-c} on B_R, and there is gam in (0,sig) with 1-c <= sig+gam < 1, because sig > 1/2. The theorem says: v = 0, which is excluded, or Lam = {x.e' <= 0} and v = C'(x.e')_+^{1+sig} for a unit vector e' and C' > 0.
*The measure.* Let e = -e' and mu_1 = (x.e)_+^{beta/2}m_d. By sheet item (8) the field of mu_1 is constant on {x.e > 0}. So its potential is V_1' = l_1+g(x.e) with an affine l_1 and g = 0 on [0,infinity) (after a change of l_1); g is C^1. mu_1 is homogeneous, so for q > 0 the function g(qt)-q^{1+sig}g(t) is affine (the exponent is beta/2+2sig = 1+sig), and it vanishes for t > 0; hence g(-t) = g(-1)t^{1+sig} for t > 0. The force at x.e = -t minus its value on the support is, up to a positive factor, int_0^infinity[r^{-beta}-(r+t)^{-beta}]r^{beta/2}dr > 0 in the direction e; so g(-1) > 0. Thus mu_1 satisfies (ii) with v_1 = g(-1)(x.e')_+^{1+sig}, and v = qv_1 with q = C'/g(-1). Apply (3) to mu and to mu_1 (Lemma 2 and (3) hold for mu_1, since it satisfies (ii)): (mu-q mu_1)^h = mu-q mu_1 for all h, so mu-q mu_1 = c'm_d. Both measures vanish on {x.e < 0}, so c' = 0 and mu = q mu_1. This proves (iii).

*(iii) => (ii).* For m_d, D_hV is constant for every h, so V is affine. For the half-space measures this was just shown. That these measures are reflectionless is sheet items (1), (8). QED

*Corollary:* clear from (iii).

## 7. What this says about the question

- The picture for "describe all": reflectionless measures are critical points of the energy under displacements of mass. (a) Minimizers: exactly two, up to similarity (Theorem M). (b) Critical points with a (d-1)-dimensional symmetry: one for every ordered mass datum ([R2], [R4]). (c) Critical points without such a symmetry: families with arbitrarily many parameters (`constructor_R3.md`); no list.
- Theorem M answers the question for which hypothesis the hoped-for rigidity is true: stability. On a layer (positive mass on a hypersurface) the potential has a strict local maximum across the layer, so mass can be moved off the layer with a gain; this is why layers are never minimizers.

## 8. Numerical check (not used)

code_R/halfspace.py: for nu = t_+^{beta/2}dt on the line and beta = 0.3, 0.5, 0.8 the field, normalized to be 0 at t = 0+, vanishes at t = 1, 2 up to quadrature errors, is positive at t = -1, -2 (it points towards the support, so v > 0 outside), and scales like |t|^{1-beta/2} = |t|^{sig}, in agreement with v = C'(x.e')_+^{1+sig}.

## 9. Literature

The obstacle problem for potentials of minimizers is well known; for Riesz-type energies with an attractive part see Carrillo, Delgadino, Mellet, Regularity of local minimizers of the interaction energy via obstacle problems (Comm. Math. Phys. 2016, arXiv:1406.4040), who treat compactly supported local minimizers and mention that non-compact supports are harder. Convexity by the extension is the argument of Athanasopoulos and Caffarelli and of Caffarelli, Salsa, Silvestre. The classification of convex global solutions is due to Caffarelli, Salsa, Silvestre and, in the form used, to Caffarelli, Ros-Oton, Serra. New as far as I can tell (web search 30 December 2026): Theorem M for infinite measures with restricted growth only, in particular Lemmas 1 and 2 (no growth assumption on v is needed), and its meaning for reflectionless measures.

## 10. Steps an auditor should attack

1. The definition of a local minimizer: the two moment conditions; the separation argument (lam > 0).
2. Section 4: signs in the inequality for D_hUt and for w^-; that m(R) = o(R^2) follows from restricted growth alone.
3. Lemma 1: the negative sign of k_h uniformly in H (both ranges of t).
4. Lemma 2: the averaging over x, constants independent of rho; the differential inequality.
5. Formula (3) and the sign convention L = -(-Delta)^{sig} in Theorem 4.1 of the cited paper; the range of gam.
6. The identification of mu from v.

## 11. Proposed sheet text (LaTeX)

\item[(39)] \emph{Minimizers}. Reflectionless measures are the critical points of the renormalized Riesz energy $\frac12\iint|x-y|^{1-s}d\mu\,d\mu$ under displacements of mass. Call $\mu$ a local minimizer if no compactly supported change of $\mu$ that keeps mass and centre of mass lowers the energy. Up to rigid motions and positive factors the only local minimizers with restricted growth are $m_d$ and $(x_d)_+^{(s-d+1)/2}m_d$. So all other reflectionless measures, for instance weighted hyperplanes, concentric spheres and the undulated layers of (36), are critical points that are not minimizers, and rigidity holds exactly under stability. Proof: a local minimizer solves the obstacle problem for $(-\Delta)^{(d-s+1)/2}$ with an affine obstacle; restricted growth implies that the difference of the potential and the obstacle is convex, that the contact set contains a cone with interior, and that the growth is $O(|x|^{2-c})$; then the classification of convex global solutions by Caffarelli, Ros-Oton and Serra applies. New as far as we can tell.
