Curated by Paata Ivanisvili

# N130 (wave 2): obstruction report for the doubly distributional problem

**Dated note, 29 December 2026, 23:47 PT:** see also `targets/one-sided-distribution-4/AUDIT.md`: a uniqueness theorem with both conditions in distribution and only on a half-line, with one more exponential. This report stays correct for the questions (a) to (c) themselves.

Constructor, wave 2; 00:48 PT, Tuesday 22 December 2026. Backup problem, attempted after N127 was blocked
(`targets/lambda-p-log-integrability-2/NOTE.md`).
**Status: OBSTRUCTION.** Questions (a)-(c) stay open; no new theorem is claimed. The verified results of
`targets/one-sided-distribution-uncertainty/` (Theorem M, localized versions) are not repeated here.

Notation: f in L^2(R), f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0); |f| has order p on R_- if
|{x < 0 : |f(x)| > C e^{-eps t^p}}| <= t for t >= t_0; the same for f^. Question (c): orders p, q with 1/p + 1/q < 1
on R_- for f and f^ imply f = 0.

## Small facts used below [proved]

(F1) If f^ has order q > 1 on R_- and f vanishes a.e. on some half-line (left or right), then f = 0. Proof: if f = 0 on
(-infinity,-R) (resp. (A,infinity)), then e^{-2 pi i R xi} f^ (resp. e^{2 pi i A xi} f^) is a boundary value of an H^2
function of the lower (resp. upper) half-plane, so int log|f^| dxi/(1+xi^2) > -infinity unless f = 0; but order q > 1 on
R_- gives int_{R_-} log^-|f^| dxi/(1+xi^2) >= int_{t_0}^infinity (eps t^q - log C)_+ dt/(1+t^2) = infinity by
rearrangement (the weight decreases in |xi|, and log^-|f^| is less than eps t^q - log C only on a set of measure <= t).
[] So a counterexample to (c) must have f and f^ (exchange the roles) with unbounded support in both directions, and by
Proposition 4.1 of the earlier report its exceptional sets on both sides must not stay within K t of finitely many fixed
centres, for any K.

(F2) No linear localization in phase space preserves the hypotheses of (c). Precisely: let 1/p + 1/q < 1, p, q > 1.
There is no function phi with |phi| <= C e^{-eps x^p} for x > 0, |phi - 1| <= C e^{-eps |x|^p} for x < 0 and
|phi^(xi)| <= C e^{-eps |xi|^q} for |xi| >= 1. Proof: phi^ is a distribution of compact support in [-1,1] plus a function
decaying super-exponentially, so phi is entire, of at most polynomial growth on |Im z| <= 1 (Paley-Wiener-Schwartz).
By the two-constants theorem in the upper and lower half-discs of radius 1 around a real point x (the diameter carries
the bound C e^{-eps (|x|-1)^p} for phi, resp. for phi - 1 when x < 0) the decay persists, with a smaller eps, on the disc of
radius 1/4 around x, so by Cauchy's estimates |phi'(x)| <= C' e^{-eps' |x|^p};
and phi'^(xi) = 2 pi i xi phi^(xi) is O(e^{-eps' |xi|^q}) for |xi| >= 1 and bounded for |xi| <= 1. By Morgan's theorem
(two-sided orders p, q with 1/p + 1/q < 1, any constants) phi' = 0; but phi'^(0) = int phi' = -1. []
In particular one cannot cut f near a far exceptional piece and apply the semi-one-sided theorem (N93, Theorem 2.4):
compactly supported cut-offs leak f^ from R_+ to R_- with sub-exponential tails, Gaussian ones with tails of order 2.

(F3) The case p = 1 of the mixed theorem, sharp; so p > 1 cannot be dropped in (c). Let eta > 0 and let psi >= 0 be
nondecreasing on (0,infinity).
(i) If int_{R_-} |f(x)| e^{2 pi eta |x|} dx < infinity, |f^| has distribution majorant e^{-psi} on R_- and
int_0^infinity psi(t) e^{-pi t/eta} dt = infinity, then f = 0.
(ii) If int_0^infinity psi(t) e^{-pi t/eta} dt < infinity, there is f not 0 in L^2(R) with |f^(-t)| <= C e^{-psi(t)} for
a.e. t > 0 and |f(x)| <= C_{eta'} e^{-2 pi eta' |x|} for x < 0 and every eta' < eta.
So with exponential decay of f on R_-, every order q of f^ on R_- is possible, even e^{-c exp(pi t/w)} for w > eta.
Proof. (i) As in Theorem M, G(zeta) = int conj(f(x)) e^{2 pi i x zeta} dx is analytic in the strip 0 < Im zeta < eta,
|G| <= A + C (Im zeta)^{-1/2} there (A the integral in (i)), and G = conj(f^) a.e. on R. If f is not 0, then G is not
identically 0 and G(ib) is not 0 for some 0 < b < eta. The harmonic measure of the strip at ib has on R the density
P(xi) = (1/2 eta) sin(pi b/eta) / (cosh(pi xi/eta) - cos(pi b/eta)), which decreases in |xi| and is comparable to
e^{-pi |xi|/eta}. By Jensen's inequality log|G(ib)| <= int log^+|G| - int_{R_-} log^-|f^| P dxi. The first integral is
finite (log^+|f^| <= |f^|^2 on R, |G| bounded on Im zeta = eta), and by the rearrangement lemma the second is
>= int_0^infinity psi(t) P(t) dt - C = infinity. Contradiction. (ii) Let H be the outer function of the strip with
|H| = e^{-psi(|xi|)} on R_- and |H| = 1 on R_+ and on Im zeta = eta; it exists because psi P is integrable, and |H| <= 1.
Put f^(xi) = conj(H(xi) (xi + 2 i eta)^{-2}). Then f^ is in L^2, not 0, and |f^(-t)| <= (2 eta)^{-2} e^{-psi(t)}. The
function conj(H(conj zeta) (conj zeta + 2 i eta)^{-2}) is analytic in -eta < Im zeta < 0, bounded by |conj zeta + 2 i eta|^{-2},
with boundary values f^; moving the line of integration of f(x) = int f^ e^{2 pi i x xi} dxi to Im zeta = -eta' gives
|f(x)| <= C_{eta'} e^{-2 pi eta' |x|} for x < 0. [] [proved; log-integrals in a strip are classical, so (F3) is new at
most in form]

## Where each approach stops

1. **Counterexample in the hybrid case** (supp f cap R_- of finite measure, f^ of order q > 1 on R_-; a nonzero f would
   refute (c), (b) and (a)). A nonzero function g with pointwise |g^(xi)| <= C e^{-eps |xi|^q} on R_- has
   |{x < 0 : |g| > s}| >= c (log 1/s)^{1/q'} for a sequence s -> 0 [proved: Theorem M with the roles exchanged and
   arbitrarily large time constants], more than the budget (log 1/s)^{1/p}, since 1/p < 1/q'. So every single wave packet
   breaks one of the two conditions at deep levels, and a counterexample needs infinitely many packets whose tails cancel
   to every depth. The only cancellations I found (alternating combs of overlapping Gaussians, i.e. theta identities)
   need overlapping packets, that is, the position-type regime of Theorem M. Quantitative constraints from truncation and
   Jensen's inequality on the masses of the far pieces are satisfiable, so they do not decide the hybrid case. [heuristic]
2. **Far time pieces as "heads" in the frequency variable.** On a frequency window where |f^| <= delta outside a set of
   relative measure kappa, a two-constants argument (harmonic measure is insensitive to the fragmentation of the bad set)
   can extract the farthest of finitely many separated far time pieces and shows that its Fourier transform is at most
   delta^{1-small} there: far pieces at -Y look analytic (positive frequencies) up to |xi| ~ c Y^{1/(q-1)}. [heuristic,
   for finitely many pieces] It does not pass to infinitely many pieces: their masses have no a priori rate, the upward
   continuation of f^ does not exist, and extracting pieces one at a time loses a power of delta at every step. The
   region |x| ~ |xi| -> infinity of the third quadrant stays uncontrolled.
3. **Removing the free half-line x > 0.** Multipliers from H^infinity of the upper half-plane keep "f^ small on R_-", but
   they can be small on R_+ only up to log-integrability (order < 1), so they never produce two-sided time decay of order
   p > 1; multipliers of exponential type (Beurling-Malliavin) fatten every component of the scattered exceptional sets
   (route F6 of the earlier note).

## Smallest missing statement

(R) Let f in L^2(R), f not 0, and let f^ have order q > 1 on R_-. Then limsup_{s -> 0} |{x < 0 : |f(x)| > s}| /
(log 1/s)^{1/q'} > 0, q' = q/(q-1).
(R) says that the far pieces of f cannot conspire to beat the time cost (log 1/s)^{1/q'} of a single wave packet. It is
known if the level sets L_s = {x < 0 : |f| > s} stay within K |L_s| of finitely many fixed centres as s -> 0 (Proposition 4.1
and Theorem M with arbitrarily large time constants), so it is open only for escaping pieces. (R) implies (c): order p on R_- with 1/p < 1/q'
gives |{x < 0 : |f| > s}| = O((log 1/s)^{1/p}) = o((log 1/s)^{1/q'}). Conversely (b) with a finite constant K(q') implies
(R). Evidence for (R): the packet count above and Remark 4.4 of the earlier report (p = 2); evidence against: none found.

References: N93 = F. L. Nazarov, St. Petersburg Math. J. 5 (1994), 663-717. Morgan's theorem as quoted on the sheet N130.
