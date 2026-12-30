Curated by Paata Ivanisvili

# Ideas for (F2), m = 2, n >= 2 (index i = 1, 2) - working notes, 29 December 2026, evening

Goal: for a cube R and nu >= 0 on R with almost all mass on a set of small measure (children), show that the
fields T_i^k(nu,nu)+const (k in L) are not small at most points of R (soft version is enough, constants irrelevant).

1. (Escape.) Look at a Lebesgue-typical point x. theta(x,s) = density of nu at scale s goes from 1 (s = 1) to ~0 (s -> 0).
   V_s(x) = field from scales >= s. After a stopping time with density theta_1 the rest of the field is O(theta_1^m)
   with high probability (weak type). So it is enough that for most x there is ONE scale s with |V_s(x)| >= C' theta(x,s)^m,
   C' a large constant. Each "round" (theta goes down by a factor 2) needs only a probability c(C') > 0 of escape,
   because the number of rounds is as large as we like (nu is almost singular). Loss: only a constant.
2. (Non-escape is rigid.) If |V_s| <= C' theta_s^m for all scales and most points: for m = 1 V would be a measure b nu with |b| <= C',
   and the theorem of De Philippis and Rindler (blow-up at nu-typical points + ellipticity + positivity) excludes it without subharmonicity.
   For m >= 2: b_s = V_s/theta_s^m is bounded; robust convexity: functional theta^a phi(b), a < 1, phi(b) = 1+K|b|^2 or exp(K|b|^2), K large;
   for small steps f = 1+eps h: E|X-m b h|^2 >= c E h^2 because the symbol i xi/|xi| is not a real multiple (ellipticity). So K large wins.
   To do: large steps; non-separated scales.
