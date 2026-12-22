Curated by Paata Ivanisvili

# N130, form (a) with both conditions in distribution: obstruction report

Constructor, 22 December 2026, 04:17-05:20 PT.
**Status: OBSTRUCTION.** The question "is there a finite C such that the two conditions in distribution force f = 0?" is not
decided here, in either direction. No new theorem is claimed; the facts below are short and serve only to locate the
difficulty. The attempts, with where each one stops, are in the section "Ideas tried".

Notation. f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), alpha_f(a) = inf { int_{R_- \ E} |f|^2 : E in R_-,
|E| <= a }, beta_f(b) = the same for f^, sigma_f(b) = int_{-infinity}^{-b} |f^|^2, tau_f(a) = int_{-infinity}^{-a} |f|^2.
(a)_C: for every f != 0 in L^2(R), liminf_{a,b -> infinity} e^{C a b} (alpha_f(a) + beta_f(b)) > 0.
"Theorem 1" is the theorem of `targets/distributional-uncertainty-2/` (verified): for f != 0,
limsup_{a,b -> infinity} (1/(ab)) log 1/(alpha_f(a) + sigma_f(b)) <= 4 pi^2, and the same with tau_f(a) + beta_f(b).

## 1. The question contains the open problem N134  [proved, elementary]

N134 (removal of the logarithm in Nazarov's semi-one-sided uniqueness theorem, N93, Theorem 2.4) asks for an absolute C with:
if Phi majorizes |f| in distribution on all of R, Psi majorizes |f^| in distribution on R_-, and
liminf e^{C a b} (int_a^infinity Phi^2 + int_b^infinity Psi^2) = 0, then f = 0.

**Fact 1.** If (a)_C holds for some C, then N134 has a positive answer with the same C.
Proof. If Phi majorizes |f| on R, it majorizes |f| on R_-, so alpha_f(a) <= int_a^infinity Phi^2; and
beta_f(b) <= int_b^infinity Psi^2. The hypothesis of N134 therefore gives liminf e^{Cab}(alpha_f(a)+beta_f(b)) = 0, and
(a)_C gives f = 0. []

So a proof of form (a) with any finite constant must in particular remove the logarithm in Nazarov's Theorem 2.4. That is open:
three passes on N134 (sheet N134, items (4)-(7)) reduced it to a Turan-type lemma for H^2 functions with few low coefficients
that are small on a set of measure at least 1/2. That lemma is known for several structured cases and open in general
(for example, low coefficients spread over many scales without arithmetic structure, and nowhere dense small sets).
Conversely, a negative answer to N134 would give a negative answer to (a) for every C.

For arbitrary exceptional sets no quantitative form of the doubly one-sided theorem is known at all, not even with a rate
such as e^{C a b log(ab)}: N93, Section 2.5 proves only that supp f and supp f^ cannot both meet R_- in finite measure.

## 2. What a counterexample must look like  [proved from Theorem 1]

**Fact 2.** Let f != 0 and a_k, b_k -> infinity with alpha_f(a_k) + beta_f(b_k) <= e^{-C a_k b_k}. Then for every fixed
K with 4 pi^2 K < C,
  int_{-infinity}^{-K b_k} |f^|^2 >= e^{-(4 pi^2 + o(1)) K a_k b_k},   int_{-infinity}^{-K a_k} |f|^2 >= e^{-(4 pi^2 + o(1)) K a_k b_k}.
Proof. Theorem 1 with (a_k, K b_k) gives alpha_f(a_k) + sigma_f(K b_k) >= e^{-(4 pi^2 + o(1)) K a_k b_k}, and
alpha_f(a_k) <= e^{-C a_k b_k} is smaller, since C > 4 pi^2 K. The second bound is the symmetric statement. []
Consequently, if f violates (a)_C for every C, then for every K the exceptional sets of both functions must reach beyond
distance K a_k and K b_k (and the part of the mass beyond these distances lies in the exceptional sets up to e^{-C a_k b_k}).
Both exceptional sets are then spread out and far from 0 at the same time, which is exactly the case that Theorem 1 does not
reach (it covers one exceptional set of the form (-K b, 0) with the constant 4 pi^2 K).

**Fact 3.** If |f(x)| <= A e^{-c x^2} for x < 0 and |f^(xi)| <= A e^{-c xi^2} for xi < 0 (any A, c > 0), then f = 0 as soon as
liminf e^{C a b} (alpha_f(a) + beta_f(b)) = 0 for some C > 8 pi^4 / c.
Proof. Let R = sqrt(C' a b / (2c)) with C' > C close to C; then tau_f(R) and sigma_f(R) are O(e^{-C a b}) along the sequence.
If a_k >= b_k, Theorem 1 with tau_f(R_k) + beta_f(b_k) gives C a_k b_k <= (4 pi^2 + o(1)) R_k b_k, hence
C <= (8 pi^4/c)(b_k/a_k)(1+o(1)) <= 8 pi^4/c (1+o(1)), after C' -> C. If a_k <= b_k, use alpha_f(a_k) + sigma_f(R_k). []
So the open case is exactly that of heavy tails on R_-, in time and in frequency, that lie in the exceptional sets.

## 3. Ideas tried, and where each one stops

1. *Analyticity in one variable* (the method of Theorem 1). It needs f (or f^) to be negligible beyond a distance comparable to
   the measure of the exceptional set. For an exceptional set of measure b that reaches to distance D >> b, one has to shift
   by D before the H^2 argument applies, and Jensen's inequality then gives only the rate e^{-4 pi^2 a D}. For far, fragmented
   sets D/b is unbounded. Smoothing or multipliers that kill far pieces spread every component of a fragmented set by a fixed
   length, so they increase its measure without bound.
2. *Random periodization, as in the two-sided theorem* (N93, Theorem 2.2) *and in the semi-one-sided one* (N93, Theorem 2.4).
   There the smallness on a set of positive measure comes from restricting f to an exceptional set of finite measure, whose
   periodization misses at least half of the circle; the few remaining frequencies are then handled by a Turan-type lemma.
   Here f is free on (0,infinity), whose periodization covers the circle. In Zak-transform form (period T with T >> a), for most
   x the function of zeta has only nonnegative (or only nonpositive) frequencies, and for every zeta the function of x has
   about T b frequencies of the wrong sign. Both conditions are structural; neither produces a set where the function is small,
   so there is nothing to feed into Jensen's inequality or into a Turan-type lemma.
3. *Dual form* (interpolation). (a)_C follows if for every phi in a total set and all E, Sigma in R_- with |E| <= a, |Sigma| <= b
   (a, b large) there is u with u^ small in L^2(R_+ + Sigma), phi - u small in L^2(R_+ + E), errors tending to 0, and
   ||u|| = o(e^{C a b / 2}). For near sets such u come from the extremal functions of Theorem 1; for fragmented far sets I found
   no construction with an exponent proportional to ab.
4. *Opposite direction: a counterexample for every C.* By Baire category it would suffice to spoil one pair of levels at a
   time near a given f; by Fact 2 this needs far pieces in both variables. I tested whether scattered exceptional sets can beat
   intervals. In a finite model (discrete Fourier transform on 144 to 192 points, up to 400 bits) the best exponent for given
   measures was always attained by intervals next to 0: with |E| = |Sigma| = 1, intervals give 44.1, two pieces of length 1/2
   with gaps 1/2 and 1 give 40.0 and 25.9, and an exchange search started from random sets either stopped at much worse sets or
   ended at intervals next to 0 (up to one grid cell). [heuristic; small scale only, so no evidence about asymptotics]

## 4. Smallest missing statements

(M1) N134's missing lemma, or any other way to remove the logarithm in N93, Theorem 2.4: necessary for (a) with a finite C
by Fact 1.
(M2) Even granting (M1), a mechanism that turns the free half-line x > 0 into smallness on a set of positive measure (or an
analytic substitute for it) for exceptional sets that are far and fragmented in both variables.

I do not know whether (a) holds; the finite model and Fact 3 suggest that it does, with 4 pi^2 as a natural guess for the
threshold, but Fact 1 shows that a proof must first settle N134.

References: N93 = F. L. Nazarov, St. Petersburg Math. J. 5 (1994), 663-717. Sheets N130, N134.
Numerics: /tmp only (not part of the record); the numbers above are a guide, not a claim.
