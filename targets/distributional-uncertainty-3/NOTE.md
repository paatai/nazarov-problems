Curated by Paata Ivanisvili

# N130, form (a) with both conditions in distribution: obstruction report (with a by-product for N131)

Constructor, 22 December 2026, 04:17-05:55 PT.
**Status for N130(a): OBSTRUCTION.** The question "is there a finite C such that the two conditions in distribution force
f = 0?" is not decided here, in either direction. Facts 1-3 below are short and serve only to locate the difficulty.
By-product for the fallback problem N131: two structural theorems with complete proofs in `constructor_A.md` (not yet audited):
spectral pieces that are far apart decouple, and fragmentation of one set is harmless when the other has few pieces.

## Claim ledger

| Claim | Tag |
|---|---|
| Fact 1: form (a) with a finite C implies a positive answer to N134 with the same C | [proved, elementary] |
| Fact 2: necessary size of the far tails in a counterexample to (a) | [proved, from Theorem 1 of `distributional-uncertainty-2`] |
| Fact 3: (a) with C > 8 pi^4/c under Gaussian decay e^{-c x^2} of f and f^ on R_- | [proved, from Theorem 1] |
| N131: Theorems A and B | [proved], see `constructor_A.md` |
| Table in Section 3 | [numerical, guide only] |
| (a) itself; N131 for two general sets | [open] |

Notation. f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), alpha_f(a) = inf { int_{R_- \ E} |f|^2 : E in R_-,
|E| <= a }, beta_f(b) = the same for f^, sigma_f(b) = int_{-infinity}^{-b} |f^|^2, tau_f(a) = int_{-infinity}^{-a} |f|^2.
(a)_C: for every f != 0 in L^2(R), liminf_{a,b -> infinity} e^{C a b} (alpha_f(a) + beta_f(b)) > 0.
"Theorem 1" is the theorem of `targets/distributional-uncertainty-2/`: for f != 0,
limsup_{a,b -> infinity} (1/(ab)) log 1/(alpha_f(a) + sigma_f(b)) <= 4 pi^2, and the same with tau_f(a) + beta_f(b).

## 1. The question contains the open problem N134

N134 (removal of the logarithm in Nazarov's semi-one-sided uniqueness theorem, N93, Theorem 2.4) asks for an absolute C with:
if Phi majorizes |f| in distribution on all of R, Psi majorizes |f^| in distribution on R_-, and
liminf e^{C a b} (int_a^infinity Phi^2 + int_b^infinity Psi^2) = 0, then f = 0.

**Fact 1.** If (a)_C holds for some C, then N134 has a positive answer with the same C.
Proof. If Phi majorizes |f| on R, it majorizes |f| on R_-, so alpha_f(a) <= int_a^infinity Phi^2; and
beta_f(b) <= int_b^infinity Psi^2. The hypothesis of N134 therefore gives liminf e^{Cab}(alpha_f(a)+beta_f(b)) = 0, and
(a)_C gives f = 0. []

So a proof of form (a) with any finite constant must in particular remove the logarithm in Nazarov's Theorem 2.4. That is open:
three passes on N134 (sheet N134, items (4)-(7)) reduced it to a Turan-type lemma for H^2 functions with few low coefficients
that are small on a set of measure at least 1/2. That lemma is known for several structured cases and open in general (for
example, for low coefficients spread over many scales without arithmetic structure and nowhere dense small sets). Conversely,
a negative answer to N134 would give a negative answer to (a) for every C. For arbitrary exceptional sets, no quantitative
form of the doubly one-sided theorem is known at all: N93, Section 2.5 proves only that supp f and supp f^ cannot both meet
R_- in finite measure.

## 2. What a counterexample must look like

**Fact 2.** Let f != 0 and a_k, b_k -> infinity with alpha_f(a_k) + beta_f(b_k) <= e^{-C a_k b_k}. Then for every fixed K > 0
with 4 pi^2 K < C,
  int_{-infinity}^{-K b_k} |f^|^2 >= e^{-(4 pi^2 + o(1)) K a_k b_k}  and  int_{-infinity}^{-K a_k} |f|^2 >= e^{-(4 pi^2 + o(1)) K a_k b_k}.
Proof. Theorem 1 for the pairs (a_k, K b_k) gives alpha_f(a_k) + sigma_f(K b_k) >= e^{-(4 pi^2 + o(1)) K a_k b_k}, and
alpha_f(a_k) <= e^{-C a_k b_k} is of smaller order, since C > 4 pi^2 K. The second bound is the symmetric statement. []
If f violates (a)_C for every C, then for every K there are such pairs, and any near-optimal exceptional sets E_k, Sigma_k
must carry this much mass beyond the distances K a_k and K b_k. So both exceptional sets are spread out and far from 0 at the
same time, which is exactly the case that Theorem 1 does not reach (it covers Sigma in (-K b, 0) with the constant 4 pi^2 K).

**Fact 3.** Suppose |f(x)| <= A e^{-c x^2} for a.e. x < 0 and |f^(xi)| <= A e^{-c xi^2} for a.e. xi < 0 (A, c > 0). If
liminf e^{C a b} (alpha_f(a) + beta_f(b)) = 0 for some C > 8 pi^4 / c, then f = 0.
Proof. Suppose f != 0, and let (a_k, b_k) -> infinity be pairs with alpha_f(a_k) + beta_f(b_k) <= e^{-C a_k b_k}. Let C' > C and
R_k = (C' a_k b_k / (2c))^{1/2}; then tau_f(R_k) and sigma_f(R_k) are O(e^{-C' a_k b_k}). Passing to a subsequence, assume first
a_k >= b_k. Theorem 1 for tau_f(R_k) + beta_f(b_k) gives C a_k b_k <= (4 pi^2 + o(1)) R_k b_k, that is,
C^2 <= (8 pi^4 + o(1)) (C'/c) (b_k/a_k) <= (8 pi^4 + o(1)) C'/c. As C' > C was arbitrary, C <= 8 pi^4/c, a contradiction. If
a_k <= b_k, use alpha_f(a_k) + sigma_f(R_k) in the same way. []
So the open case is that of heavy tails on R_-, in time and in frequency, that lie inside the exceptional sets.

## 3. Ideas tried, and where each one stops

1. *Analyticity in one variable* (the method of Theorem 1). It needs f or f^ to be negligible beyond a distance comparable to
   the measure of its exceptional set. An exceptional set of measure b that reaches to distance D forces a shift by D before
   the H^2 argument applies, and Jensen's inequality then gives only the rate e^{-4 pi^2 a D}; for far, fragmented sets D/b is
   unbounded. Multipliers that kill far pieces spread every component of a fragmented set by a fixed length and so increase its
   measure without bound.
2. *Random periodization* (N93, Theorems 2.2 and 2.4). There the smallness on a set of positive measure comes from restricting f
   to an exceptional set of finite measure, whose periodization misses at least half of the circle; the remaining frequencies are
   handled by a Turan-type lemma. Here f is free on (0,infinity), whose periodization covers the circle. In Zak-transform form
   (period T >> a), for most x the function of zeta has frequencies of one sign only, and for every zeta the function of x has
   about T b frequencies of the wrong sign. Both conditions are structural; neither gives a set where the function is small, so
   there is no input for Jensen's inequality or for a Turan-type lemma.
3. *Dual form* (interpolation). (a)_C follows if, for every phi in a total set and all E, Sigma in R_- with |E| <= a, |Sigma| <= b
   (a, b large), there is u with u^ small in L^2(R_+ union Sigma), phi - u small in L^2(R_+ union E), errors tending to 0, and
   ||u|| = o(e^{C a b / 2}). For sets near 0 such u come from the extremal functions of Theorem 1; for fragmented far sets I found
   no construction with an exponent proportional to ab.
4. *Opposite direction: a counterexample for every C.* By Baire category it would suffice to spoil one pair of levels at a time
   near a given f; by Fact 2 this needs far pieces in both variables. In a finite model (discrete Fourier transform on 192 points
   of a half-integer grid, 400-bit arithmetic, `code_A/rate_hp.py`) the exponent M = -log of the smallest deficit, for
   f with <f, Gaussian at 0> = 1 and ||f|| <= 10, was always largest for intervals next to 0:

   | exceptional sets (both variables) | product of measures | M |
   |---|---|---|
   | (0,.7) | 0.49 | 26.3 |
   | (0,1) | 1 | 44.1 |
   | (0,.5) + (1,1.5) | 1 | 40.0 |
   | (0,.5) + (1.5,2) | 1 | 25.9 |

   An exchange search over all sets of 12 grid points each (144 points, `code_A/exchange_search.py`), started from intervals and
   from three random pairs of sets, found nothing better than intervals next to 0 (up to one grid cell). [numerical; small
   scale, so no evidence about the asymptotic question]

## 4. Smallest missing statements for (a)

(M1) N134's missing lemma, or any other way to remove the logarithm in N93, Theorem 2.4: necessary for (a) with a finite C by Fact 1.
(M2) Beyond (M1), a mechanism that turns the free half-line x > 0 into smallness on a set of positive measure (or an analytic
substitute), for exceptional sets that are far and fragmented in both variables.

I do not know whether (a) holds. The finite model gives no sign of a counterexample, and Theorem 1 makes 4 pi^2 the natural guess
for the threshold; but by Fact 1 a proof has to settle N134 first.

## 5. By-product for N131

See `constructor_A.md`. In short: let Sigma lie in at most q intervals of length at most b. (B) Every measurable E can be replaced by a
union of boundedly many intervals of total length at most |E|/(1-kappa), at the cost of a factor C e^{eta b|E|}. (A) If the q intervals
are at mutual distance at least K(q,eta) b, then C(E,Sigma) <= C e^{(pi+eta) b|E|} for every measurable E, and pi b|E| is the right exponent
when Sigma contains an interval of length b. So widely separated pieces never beat one interval. Open for N131: gaps comparable to b,
and unboundedly many pieces.

## 6. Proposed sheet text

Sheet N130, end of "Our progress" (no audit needed, elementary):

\noindent\emph{Relation to N134.} A positive answer to question~(a) with some constant $C$ would give a positive answer to N134 with the
same $C$, because a majorant of $|f|$ in distribution on $\R$ is also one on $\R_-$. So a proof of (a) must in particular remove the
logarithm in Nazarov's Theorem~2.4; conversely, a negative answer to N134 would refute (a) for every $C$.

Sheet N134, end of "Our progress": the same sentence with the roles exchanged.

Sheet N131: see `constructor_A.md`, Section 8 (after an audit).

References: N93 = F. L. Nazarov, St. Petersburg Math. J. 5 (1994), 663-717. Sheets N130, N131, N134.
