Curated by Paata Ivanisvili

# N165, target sqg-gradient-growth-7, constructor A: log

Started 29 December 2026, 21:29 PT. Read: brief, sheet, NOTE.md of folder 5, the log and part1-part3 of the other constructor (folder 6).

Units: kappa = 1/M, amplitude 1, initial gradient 1, dissipation kappa*Lambda.

## Entry 1: map (heuristic counts, no theorems)
- [heuristic] e^{cM} is probably the truth (cascade with constant amplitude, loss O(kappa) per generation). So a polynomial UPPER bound is probably false. A lower bound beyond every power needs unboundedly many generations of stronger strains (Prop. 4 of folder 6), that is, a discretely self-similar inviscid cascade with constant amplitude. No small parameter; not a target for a short run.
- [heuristic] Data with log(1/kappa) scales and gradient 1 at every scale (strain ~ log 1/kappa at once): model d_j d_t A = e^{-A}, A = 2 log(1+jt/2). Gives only (log M)^2 in time O(1). FAILS for powers.
- [heuristic] Why 2/3: the jump b lies on the whole separatrix net, it comes back after 2/lambda*log(1/b), and its L^2 size is b^{3/2}. IDEA A: put the jump only in a small box (size ~ b*log) at the saddle, on a steady state that VANISHES near the separatrices. Then L^2 size ~ b^2, return time ~ 7/lambda*log(1/b): count gives 7/8, and every exponent < 1 if the fluid never returns.
- [heuristic] Beyond 1: a second saddle made of fronts has one unstable direction (shift); shooting (one parameter) could remove the loss "b/mu". Count up to 2. Long proof.
Next: read the published proof (paper version 3) and find the exact place of every condition b^3 << kappa.

## Entry 2: MAIN IDEA of this run (no front stability needed)
Put at a hyperbolic point O (strain lambda) a smooth bump phi_0 of amplitude b, size K*b (K = large constant or log) in a pi-rotation symmetric class (O is fixed, NO jump, NO plateau, NO monotone front). Use strained coordinates X = x/R, Y = y R, R = e^{lambda t}. Then Phi_t + J(Lambda_R^{-1}Phi, Phi) = 0 with Lambda_R^{-1} = (R^{-2} xi^2 + R^2 eta^2)^{-1/2}; the velocities are O(b/R) and O((b/R)|d_X|): INTEGRABLE in time. So for data analytic (or Gevrey < 2) in X the bump is only stretched, for ever: theta ~ Phi_0(x/R, yR), until the viscosity acts at R ~ b/kappa.
[heuristic, model with exact linear strain: should be a short complete proof] gradient growth ~ b/kappa with b = small constant or kappa^eps: every exponent < 1, perhaps c M/(log M)^C.
What is left: a background flow with a saddle that survives the time T ~ C log(1/kappa), and theta = 0 (or nice) for the fluid that arrives at O along the stable manifold. b may be kappa^{eps} with any eps > 0.

## Entry 3: what can be reused from the paper (version 3)
- Lemma "The large values stay away from the grid" (moving truncation levels, n steps, each step gains a power of kappa) works for ANY power: if W = ||Theta - steady||_2 <= kappa^c and b = kappa^{c'}, then |Theta| <= C b near the separatrices up to T ~ log(1/kappa). So "no leaks" is available for b = kappa^eps. Only L^2 stability with a power is needed.
- The paper's own steady state has two growing modes (rate 0.18*lambda), not good for b = kappa^eps. The second proof (targets/sqg-gradient-growth-4/blind_reconstruction_A.md) has a steady state that vanishes near the walls and is stable up to translations. Next: read its Sections on the steady state and stability.

## Entry 4: the bump idea needs care
- [heuristic] The stretched bump (a filament, not monotone across) is UNSTABLE at wave length ~ width h(t), rate ~ a/h(t). In the analytic category nothing happens (seeds e^{-c/h^2}), but every non-analytic error of relative size e grows like e*exp(c a/h). Leaks from the core are only <= exp(-kappa^{-c}); so the bump alone cannot be followed down to h ~ kappa. FAILS as it stands (Entry 2), unless all errors near the front are analytic.
- So one needs a MONOTONE front with plateaus +-a on both sides that are supplied during the whole time T (robust: noise grows only like a power).
- Geometry: on a cylinder (period 2 pi in x1, kink between two opposite shear flows, stable, no return of fluid) the plateaus +a and -a would come along the same line x1 = pi: impossible without a jump on the incoming line. The quadrant flow on R^2 (Theorem 3 of folder 6) has separate supplies.

## Entry 5: PLAN for "every alpha < 1" (limit of one compression)
The second proof (folder 4, blind_reconstruction_A.md, Sections 4-8) stops at 2/3 for two reasons: (1) a second front on x1 = pi comes near O when e^{sigma t} = a^{-2}; (2) rare large jumps give a term a(kappa a)^{1/2}, which comes only from the ends of the local region. (2) looks removable (put the sharp front a*sgn(x1), which has v_1 = 0 exactly, into the reference flow; control the outer part by the next cut-off). (1) is geometry. So a = kappa^eps should be possible in a flow WITHOUT return.

GEOMETRY: cylinder C_D = (R/2DZ) x R, D = log^C(1/kappa), class "odd in x1". Steady kink psi_*(x1,x2), odd-odd, Lambda psi_* = F(psi_*), F(s) = max(-1,min(1,s)), between two opposite shear flows (x2 -> +-infinity). Strain O(1) at O, fluid speed <= C log, so nothing returns before T ~ log(1/kappa) << D/log.
STABILITY without spectral gap [new, short]: A(Theta) = int Gamma(Theta) - 1/2<Theta,Lambda^{-1}Theta>, J(psi) = 1/2<psi,Lambda psi> - int Phi(psi). Then A(Theta) - A(Theta_*) >= J(psi) - J(psi_*) + 1/2 |Theta - F(psi)|_2^2, psi = Lambda^{-1}Theta. If psi_* minimises J (sliding argument, as d_2 psi_* > 0 for 0 < x1 < D), then |Theta - F(psi)|_2 stays small, and Theta_t = -J(psi, Theta - F(psi)) gives |Theta(t)-Theta_*|_2 <= C t log * (initial excess)^{1/2}: linear growth only.
Order of work: Part II (front, a = kappa^eps) first, since it decides; then Part I in detail.

## Entry 6 (tools found by hand, each to be written out and checked)
T-A [derived] WAVE ACTIVITY WITH A NON-PARALLEL REFERENCE. B(x,t) any function increasing in x1, B_t + U.grad B + kappa Lambda B = E (residual), Z(q,x2) its inverse in x1, p = int_B^eta (Z(q,x2)-x1) dq. If eta_t + u.grad eta + kappa Lambda eta = 0, v = u-U, w = eta-B, then
 p_t + u.grad p + kappa Lambda p <= int_B^eta [U_1(Z,x2)-U_1(x) - (U_2(Z,x2)-U_2(x)) d_2Z] dq - w v_1 + v_2 int_B^eta d_2Z dq - int_{x1}^{Z(eta)} E(s,x2) ds.
 The dissipation part is EXACT for every B (convexity of the x1-primitive of B at the other point). So the reference may be curved.
T-B [derived] MINIMALITY of the kink by a non-local calibration: translates psi^t = psi_*(x1,x2+t) and, above the limit shear flow, supersolutions of the monotone iteration. Pair inequality: (psi^s(x)-psi^t(y))^2 against the integral along the leaves, uses only k^->0 and monotonicity in t.
T-C [derived] STABILITY with a weight rho(x2): pointwise duality Gamma(Th)+Phi(psi)-Th*psi >= 1/2|Th-F(psi)|^2. F has a dead zone |s|<=s0 (fixed s0) built in.
SIZES for the front (a = kappa^eps, width h(t) >= kappa^{1-}, box |x2| <= rho0, |x1| <= H(t) = h^{(1+eps)/3}): plateau mismatch w ~ kappa*a gives P ~ kappa a H^3 << a h^2; coupling front/height H costs a kappa^{1/2} H^{-3/2} << 1; both hold exactly because a = kappa^eps is a small power. (In the paper the box was a square of side >= b; this gave b^3 << kappa.)

## Entry 7: a third obstruction, and the structure that avoids all three
[fails: why] Energy functional + simple (parallel or linear) reference: the front functional P decays only like e^{-sigma t}, the target a h(t)^2 like e^{-2 sigma t} (errors may sit near the stagnation point). So an error of relative size d at time s must satisfy d^2 e^{sigma(T-s)} << 1. With d ~ a this is a^3 << kappa: 2/3 AGAIN. So the reference must be accurate to kappa^{1/2+}, not to a.
[plan] Make the reference accurate to kappa^K for every K, then a crude stability estimate (growth kappa^{-C}) is enough:
 1. Stop at width h(T) = kappa^{1-c}. Then viscosity (rate kappa/h <= kappa^c), self-velocity (a) and the change of the background (kappa^c) are ALL small perturbations of the steady transport d_t + u_*.grad near the axes. Build B = sum_{n<=N} B^(n) by solving transport equations along the explicit steady flow; each step loses derivatives (good fields x1 d_1, h d_1, d_2) and gains kappa^c. Error kappa^K.
 2. Initial front with algebraic tail, eta_0 = a(2/pi)arctan(x1/r): all terms are bounded by one transported barrier G = (x1 d_1 eta_0) o flow^{-1}, and b = d_1 B >= G/(x1 log^C) > 0 everywhere near the axes (no transition zone; the tail a r beats the viscous tail kappa a).
 3. Only the SHORT-RANGE parts (|z| <= log^{-3}) of the velocity kernel and of the dissipation are treated as self-interaction; the long-range parts act on the true eta and give smooth given fields.
 4. Stability: W = int omega w^2/(2b), w = eta-B; convexity of w^2/b makes the dissipation exact; the kernel of v_1 is odd; |d_2 B| <= log^C x1 b. Rate O(1), so w stays <= kappa^{K-C}.
Consequence if all is right: G(M) >= c_alpha M^alpha for EVERY alpha < 1 (the limit of a single compression).

## Entry 8 (23:40 PT): all steps closed on paper; writing starts (proof_A.tex)
Simplifications found: (i) no leak lemma beyond |Theta| <= C a near the axes, the weight omega (kappa^{K1} at the boundary) does the rest; (ii) estimates of v^(1): d_1 v_1 = -d_2 v_2 and oddness give |v_1| <= C a log |x1| at once; (iii) flow estimates from one 2x2 ODE in scaled variables, because d_1 u_*1 <= 0 on both axes.
- 23:55 PT: parts s0, s1a, s1b, s2a, s2b written (Sections 0, 1, Lemma of minimality, first half of the stability proof). [written, not yet re-read]
- 23:44 PT: s1c (exponential convergence, periodic background), s3 (size near the axes) written.

## Entry 9: the functional for Section 5 (replaces w^2/(2b) and T-A)
p(x,t) = sup_{|e|<=d} { e Theta(x,t) - int_0^e B(x1+s,x2,t) ds }, d = log^{-C}. (Displacement e of the level line, cut at d.)
- Dissipation: test p(x+z) with the same e: Lambda_1 p <= e Lambda_1 Theta - int_0^e Lambda_1 B ds. One line, exact, no smallness of w needed (the linear functional w^2/2b fails in the zone where the weight is tiny but w is not).
- Transport: differentiate with e fixed: D_t p = e D_t Theta - int_0^e (B_t + u(x).grad B)(x1+s,x2) ds. No boundary terms.
- 23:58 PT: s4a, s4b, s4c written (localization, flow lemma, classes, transport lemma).
- 00:00 PT: s4d, s4e (approximate front), s5a, s5b (functional, evolution) written.

## Entry 10 (30 Dec, 00:01 PT): proof_A.tex complete (13 pages, compiles). [written once, NOT yet re-read]. Next: own audit, step by step, and numerical tests of the kink and of the minimality lemma.
- 00:05 PT: own audit, first pass: no gap; repairs: weight in Lemma 2.3 (decays beyond 2R), V defined with Theta_b, 3a -> 4a, remark on kernels. Next: numerical tests of the kink and of Lemma 3.1.

## Entry 11 (30 Dec, 00:22 PT): numerical tests and second repair
- [numerical] code_A/kink.py: the kink exists for D >= 12 (F with dead zone), strain 0.13, 0.19, 0.23, 0.25, 0.27 for D = 12, 16, 24, 32, 64 (converges); d_1 psi >= 0, d_2 psi >= 0, phi_* and U_0 increasing, as in Proposition 2.1.
- [numerical] J >= 0 (Lemma 3.1 with weight 1), minimum over descent from large perturbations: -3.5, -1.0e-2, -3.2e-4 for D2/D = 2, 4, 6: the interaction with the antikink (factor about e^{-pi D2/D}); on the cylinder it disappears. Consistent with the lemma.
- Repair: the leaf psi_0^infinity has a logarithmic singularity of the gradient at the walls; the proof of Lemma 3.1 now uses only Hoelder continuity 3/4 of the leaves.

## Entry 12 (30 Dec, 00:53 PT): direct simulation (code_A/evolve.py, evolve.out; illustration only)
- [numerical] D = 16, D2 = 48, kappa = 0.01, a = 0.0125, 0.05, 0.1, time 20: |Theta-Theta_*|_2 grows linearly and slowly (0.7 -> 2.8, 2.7 -> 4.7, 5.3 -> 7.5; a good part is dissipation, kappa*t = 0.2), the strain at O stays between 0.15 and 0.19, the half width of the front follows r*exp(-int strain) until it reaches about 0.1 (kappa/strain = 0.05, grid 0.06). In the last lines the front is lower than a/2 near O (dissipation; kappa*t is not small against a here), so no width is printed. Nothing contradicts Propositions 3.2, 4.1, 5.4. The parameters are far from the regime of the theorem.
- 00:54 PT: MAIN_READY.txt written; coordinator informed. Next obstacle: exponent above 1.

## Entry 13 (30 Dec, 00:56 PT): above the exponent 1 (all [heuristic])
Setting: class odd in x1, thin front on x1 = 0 with outer values +-A(x2,t) and width h(x2,t), slowly varying in x2 (scale delta >> h).
1. Velocity along the front: u = U_ext + (2/pi) A log(delta/h) + O(A). Thin-front system: A_t + u A_x = 0, h_t + (u h)_x = 0 (x = x2). (More exactly every level line x1 = gamma(q,x,t) moves by gamma_t + (int_0^gamma u_2 dx1)_x = 0: long-wave equations of Benney type.)
2. Speeds: u (contact wave, carries A) and u - (2/pi)A (width waves, genuinely non-linear: flux (2/pi) A h log(1/h) is concave in h).
3. Small slow changes of A alone do NOT steepen: the width follows, h'/h = log(1/h) A'/A, and u stays constant. So the "Burgers equation for the jump" (log of folder 6, Entry 6) is suppressed by the width.
4. Changes of h of relative size 1 on the scale 1 steepen in the time ~ 1/A, while h ~ kappa^{1-}: a shock in the WIDTH. At the end delta ~ h, the strain is ~ A/h ~ kappa^{-1+}, stronger by a power than everything before. This is a source of a second strain that needs no seed at time 0. Such changes of h are easy to produce: h = r exp(-int strain) at O, so a slow change of the strain or of the initial width r along the incoming axis is enough.
5. What is missing for a proof of an exponent > 1: (i) the solution up to the time when delta ~ h: accessible to the method of proof_A (approximate solution to all orders, stability by the functional p, monotone front); before that time the gradient does not exceed A/h; (ii) the flow after delta ~ h, on the scale h, for C log(1/kappa) turnover times h/A: one needs a stagnation point in the frame of the wave (a travelling wave with closed streamlines, or a head of the front). No idea yet for a proof. Count if (ii) works: up to kappa^{-2}.
6. Refinement that looks routine but technical: a = log^{-C}(1/kappa) instead of kappa^eps, N ~ l/log l steps with Gevrey bounds of the derivatives: G(M) >= c M/(log M)^C.
