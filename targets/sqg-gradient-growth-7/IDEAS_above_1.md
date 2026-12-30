Curated by Paata Ivanisvili

# N165: ideas for a lower exponent above 1 (30 December 2026, 01:05 PT)

**Everything here is heuristic. No statement is proved.** Background: `proof_A.tex` in this folder (every exponent below 1).

**Why 1 is a barrier.** If the strain stays of the size of the initial gradient, the gradient grows at most by the factor CM. More needs a second strain, stronger by a power of 1/kappa, on a small scale, acting for C log(1/kappa) of its own turnover times.

**Setting.** Data odd in x1. A thin front on the line x1 = 0 with outer values +-A(x2,t) and width h(x2,t), both slowly varying in x2 (scale delta >> h). By oddness the front stays straight.

1. *Thin-front system.* The velocity along the front is u = U_ext + (2/pi) A log(delta/h) + O(A). With x = x2:
   A_t + u A_x = 0, h_t + (u h)_x = 0.
   More exactly, every level line x1 = gamma(q,x,t) moves by gamma_t + (int_0^gamma u_2 dx1)_x = 0 (long-wave equations of Benney type; the profile is monotone, so no Rayleigh instability).
2. *Characteristic speeds.* u (contact wave, carries A) and u - (2/pi)A (width waves). The flux (2/pi) A h log(1/h) is strictly concave in h, so the width waves are genuinely non-linear.
3. *Changes of A alone do not steepen.* If A' is small and slow, the width follows, h'/h = log(1/h) A'/A, and u stays constant. So a scalar Burgers equation for the jump is misleading.
4. *Width shock.* Changes of h of relative size 1 on the scale 1 steepen in a time of order 1/A, while h is already about kappa^{1-}. At the end delta ~ h and the strain is of order A/h ~ kappa^{-1+}. This needs no seed at time 0. Such changes of h are easy to produce: h = r exp(-int strain) at the saddle, so a slow change of the strain, or of the initial width r along the incoming axis, is enough.

**What would have to be proved.**
- (i) The solution up to the time when delta ~ h. Within reach of the method of proof_A: approximate solution to all orders (now of the long-wave system, for monotone profiles) and stability by the functional p. This alone gives no gradient above A/h.
- (ii) The flow on the scale h after that time, for C log(1/kappa) times h/A. Dispersion of width waves with wave length ~ h probably makes a train of waves. One needs a stagnation point in the frame of a wave (a travelling wave with closed streamlines, or a head of the front) that survives. First question to decide numerically: do large travelling width waves of a monotone front have stagnation points? If yes, are they stable in the class odd in x1?
- Count if (ii) works: width kappa/(A/h) ~ kappa^{2-}, gradient up to kappa^{-2+}. Repetition would give every power, but each generation needs its own proof of (ii).

**A refinement below the barrier (technical, looks routine).** a = log^{-C}(1/kappa) instead of kappa^eps, about l/log l iteration steps with Gevrey bounds for the derivatives (l = log(1/kappa)): G(M) >= c M/(log M)^C.
