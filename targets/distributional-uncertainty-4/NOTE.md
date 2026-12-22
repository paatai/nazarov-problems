Curated by Paata Ivanisvili

# N130, fourth pass: obstruction report (questions (a)-(c), both conditions in distribution)

22 December 2026, 09:13-11:14 PT. **Status: OBSTRUCTION.** No theorem, no counterexample. Notation as on the sheet;
E_t, Sigma_t are the exceptional sets (measure t) on R_- of the majorants of |f| and |f^|; "Theorem 1" is Theorem 1 of
`paper/distributional-uncertainty-tail` (verified).

**1. Only (c) is free of known open problems.** (a) with a constant C implies N134 with C (known). (b) with a constant
K(p) implies the Morgan-level form of N134: if Phi majorizes |f| on all of R with Phi = O(e^{-B t^p}), Psi majorizes |f^| on
R_- with Psi = O(e^{-B' t^{p'}}), and B^{1/p}B'^{1/p'} is large, then f = 0 (a majorant on R is one on R_-). As far as we can
tell this is not known: Nazarov's bound e^{97 ab log ab} does not give it (the factor log(ab) wins for b = (B a^p/B')^{1/p'}),
and the project results on N134 need a pointwise condition on one side or keep a factor log log(ab). The semi-one-sided form of
(c) is Nazarov's "intermediate statement".

**2. Counterexamples by rearrangement do not exist in the form suggested.** The conditions are invariant under moving
well-separated blocks, but 1/p + 1/q < 1 forces max(p,q) > 2. Every Gaussian packet, of any width and position, has level
sets {|f| > s} and {|f^| > s} on R_- of measure ~ c (log 1/s)^{1/2} (its bulk or its tail), which exceeds (log 1/s)^{1/max(p,q)}
on the side of order max(p,q). So sums of separated packets, with any signs and positions, fail at deep levels [elementary, for
finite sums]: a counterexample needs cancellation between overlapping pieces. For (a) at one scale: far islands
E_1 x Sigma_1 are cut off from the quadrant (-a,inf) x (-b,inf) by forbidden bands, and the leak of the corner runs along the
hyperbola (x+a)(xi+b) = ab, of which a product set of finite measure covers only a bounded part. I found no mechanism that beats
e^{-4 pi^2 ab}, in line with the finite model of the third pass.

**3. The smallest open case.** (c) contains the hybrid statement
(H) if |{x<0 : f(x) != 0}| < infinity and |{xi<0 : |f^(xi)| > e^{-eps t^q}}| <= t for large t, some q > 1, then f = 0,
an extension of Nazarov's one-sided Amrein-Berthier theorem (N93, Section 2.5). From Theorem 1 [proved, two lines]: in a
counterexample to (H), the support E of f on R_- is unbounded with int_{E cap (-inf,-a)} |f|^2 >= e^{-C a^{q'}}, and Sigma_t
meets (-inf, -c t^q) in positive measure for all large t (Theorem 1 with alpha_f(a) = 0 gives sigma_f(b) >= e^{-Cb}). (H) holds
when the Sigma_t are localized (sheet, item (iii) with roles exchanged). For escaping Sigma_t the modulation in Nazarov's
proof must grow faster than about t^q and then enters the sawtooth estimate as e^{2 pi sigma Im z} (heuristic race).

**4. Where the dual approach stops.** For psi in L^2(R_-): |<f^ 1_{R_+}, psi^>| <= ||f|| (||psi 1_{E_s}|| + ||psi^ 1_{Sigma_t}||)
+ (e^{-eps s^p} + e^{-eps t^q}) ||psi||. So (c) follows if, for a dense set of phi in L^2(R_+), there are psi with psi^ ~ phi on
R_+, small on E_s and on Sigma_t, and ||psi|| = e^{o(min(s^p, t^q))} (then f^ = 0 on R_+, and f = 0 by the log-integral, as
p > 1). [proved, elementary] The frequency side alone is cheap [heuristic: local time shifts and the Mellin formula]: the outer
function O with |O| = e^{-K} on Sigma_t, |O| = 1 elsewhere, twists the phase on [xi, 2xi] by K Q(xi), Q the conjugate function
of 1_{Sigma_t}. Undoing the twist from R_- needs content at times a(xi) = (K/2 pi^2) int_{Sigma_t} d eta/(xi+|eta|)^2 > 0 and costs
e^{2 pi^2 a xi} = e^{rho K} with rho = xi int_{Sigma_t} d eta/(xi+|eta|)^2 <= t/(t+xi) < 1; so a fixed suppression costs norm
e^{O(t)}. The time side alone is symmetric (it is the log-integral case (T1)). **The obstruction is the interaction:** the
construction for Sigma_t puts content of size e^{O(t)} on an interval of length O(t) next to 0, where it must avoid E_s, and
conversely. For sets that escape on both sides neither effect is controlled. For n time-separated pieces the cancellations
between their transforms e^{2 pi i X_k xi} gamma_k(xi) are of Turan type (for constant coefficients Nazarov's lemma, cost
(C/kappa)^n, kappa the relative measure of the small set). What is missing is a version uniform in n, the analogue of the head
lemma (L*) of N134. The precise smallest statement remains (R) of `targets/one-sided-distribution/NOTE.md`: if f != 0 and f^ has order q > 1 on R_-, then
limsup_{s->0} |{x<0 : |f| > s}| (log 1/s)^{-1/q'} > 0. (R) implies (H) and (c).

**Evidence.** For (c) and (H): every heuristic (phase-space boxes, half-strips, the dual cost rho < 1) points to "true".
Against: none. Files: `SKETCH.md` (ideas, times).
