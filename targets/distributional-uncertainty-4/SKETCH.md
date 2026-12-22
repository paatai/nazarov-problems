Curated by Paata Ivanisvili

# N130, fourth pass (distributional-uncertainty-4): sketch

Started 09:13 PT, 22 December 2026 (rules `/tmp/coord/WAVE3.md`). **Main problem: N130**, questions (a)-(c) with both conditions
in distribution. No second problem. Read: sheet N130, `paper/distributional-uncertainty-tail`, the NOTEs of
`distributional-uncertainty-3`, `one-sided-distribution`, `one-sided-distribution-uncertainty`, and the status of N134
(`semi-one-sided-5`).

Notation: alpha_f(a) = inf over E in R_-, |E| <= a, of int_{R_- \ E} |f|^2; beta_f(b) = alpha of f^; E_t, Sigma_t the
exceptional sets of the majorants (measure t). Phase space: the conditions say that f lives in the product set
R = (R_+ u E) x (R_+ u Sigma).

## 0. Which question can be settled at all (09:40)

- (a) with some C implies N134 with the same C (Fact 1 of `distributional-uncertainty-3`): a majorant on R is one on R_-.
- (b) with some K(p) implies the Morgan-level form of N134: Phi two-sided e^{-B x^p}, Psi one-sided e^{-B' x^{p'}},
  B^{1/p} B'^{1/p'} large  =>  f = 0. Same proof (a two-sided majorant is a one-sided one). Nazarov's Theorem 2.4
  (e^{97 ab log ab}) does not give it: with b = (B a^p/B')^{1/p'} the factor log(ab) wins. The project results on N134 give
  it only when one side is pointwise. So (b) also contains an open problem.
- (c): its semi-one-sided analogue is Nazarov's "intermediate statement" (known). So (c) is the only question that does not
  contain a known open problem. Decision: aim at (c), both directions.

## 1. Opposite direction: counterexamples by rearrangement (09:40-10:20)

Idea: the conditions see only the distributions of |f|, |f^| on R_-, so blocks can be moved.
- Gaussian atoms (time-frequency shifts with arbitrary coefficients and random signs, well separated): an atom in the
  third quadrant Q3 costs measure ~ w (log 1/s)^{1/2} in time and ~ w^{-1} (log 1/s)^{1/2} in frequency at level s. For
  orders p, q one needs w^2 log(1/s)^{...}: precisely, time leak e^{-pi (d/w)^2} <= e^{-eps t^p} and frequency leak
  e^{-pi (w d')^2} <= e^{-eps t^q} with d, d' <= t force t^2 >= d d' >~ t^{(p+q)/2}, i.e. p + q <= 4. But
  1/p + 1/q < 1 means p + q < pq <= ((p+q)/2)^2, so p + q > 4. **No atom can sit in Q3 at deep levels**, whatever the
  arrangement; atoms in Q2/Q4 leak Gaussian tails across the axes. So rearranging atoms cannot beat order 2 on both sides.
  [elementary; it only excludes constructions without cancellation]
- Far islands for (a) at one scale: with E = (-a,0) u E_1, Sigma = (-b,0) u Sigma_1, the leak of the near corner (-a,-b)
  runs along the hyperbola (x+a)(xi+b) = ab, branch x < -a, xi < -b (this is the phase of (1+z/a)^{i lambda} used in the
  paper's sharpness proof). A product set of finite measure covers only a bounded part of this branch, and the parts near
  the asymptotes carry a fixed fraction of the leak in Mellin (log) measure. Far islands E_1 x Sigma_1 are cut off from
  the quadrant by forbidden bands, so they behave like two-sided boxes (ABN: leak e^{-c |E_1||Sigma_1|}).
  Conclusion: no mechanism for beating e^{-4 pi^2 ab}; consistent with the finite model of the third pass (intervals next
  to 0 were best). **No counterexample.**

## 2. Positive direction for (c) (10:20-10:50)

- Necessary escape (from Theorem 1 of the paper with a tail on one side): in a counterexample to (c), Sigma_t must carry
  mass beyond distance ~ t^{q/p'} >> t and E_t beyond ~ t^{p/q'} >> t (both exponents > 1 iff 1/p + 1/q < 1). Below
  these distances the localized theorem (`one-sided-distribution-uncertainty`, Cor. 2.6) already rules things out.
- Hybrid special case (|supp f cap R_-| < infinity, f^ of order q on R_-): necessary for (c). Nazarov's proof of the
  one-sided AB theorem (N93, Section 2.5) needs a spectral set of measure <= 1/7 after modulation. With Sigma_t of measure
  t one needs modulation sigma(t) with |Sigma_t cap (-inf,-sigma)| small; the modulation enters the sawtooth two-constants
  argument as e^{2 pi sigma(t) Im z}, against the gain e^{-eps t^q}. The argument closes iff Sigma_t escapes slower than
  about t^q (times the tooth height). The escape bound above gives sigma(t) >~ t^{q/p'} only, so fast escape is not
  excluded. [heuristic race; same obstruction as D3 of the 2026-12-10 NOTE]
- Peeling the farthest piece: if E_t lies in finitely many intervals and the mass of f beyond the farthest one is
  negligible, then e^{-2 pi i R xi} f^ is in H^2 of the lower half-plane, and Jensen at xi_0 - i eta (eta ~ s) shows that
  f^ restricted to the farthest piece, weighted by e^{-2 pi (x+R) eta}, is pointwise <= e^{-c s^q} on R_-. This controls
  only the far edge of the piece (the weight), and pieces at positive local frequency (vertical half-strips in Q2) are
  untouched. With infinitely many escaping pieces there is no farthest piece. [partial; not a proof]
- Phase-space heuristic: boxes in Q3 are excluded (p + q > 4); isolated half-strips (far E-piece x R_+) leak at most
  exponentially into xi < 0 (Cartwright), which an order q > 1 forbids unless the leak is absorbed by an interval next to
  0 of length >> t. So everything hinges on whether the transforms of time-separated pieces (chirps e^{2 pi i X_k xi}
  times entire functions of small type) can cancel each other on most of R_-, or be cancelled by f^ of the part on R_+
  (cost e^{2 pi^2 |x xi|} by the Mellin formula). For n pieces Turan's lemma (Nazarov) excludes it with constants
  (C/rho)^n; the open case is n -> infinity, exactly as for the heads in N134.

## 3. Decision (11:00)

No proof and no counterexample. Result: `NOTE.md` (one page) with the exact obstruction: a Turan-type lemma for sums of
time-separated pieces, uniform in the number of pieces. The three ideas above, with the points where they stop, are the
content.
