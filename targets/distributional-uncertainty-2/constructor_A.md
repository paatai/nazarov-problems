Curated by Paata Ivanisvili

# N130: the sharp rate in the e^{Cab} form of the one-sided uncertainty principle, when one of the two conditions is a tail condition

Problem N130 (P004-Q6 / P005-Q6). Constructor, wave 2. Started 02:14 PT, Tuesday 22 December 2026; this version 04:02 PT.

**Status: PARTIAL.** Question (a) of the sheet asks for an absolute constant C with liminf e^{Cab}(alpha(a) + beta(b)) > 0 for every f != 0, where alpha and beta are the best rearranged L^2 tails of f and f^ on the half-line R_- = (-infinity, 0). Proved here:
- If ONE of the two conditions is a tail condition (the mass of f^ on (-infinity,-b), or of f on (-infinity,-a)) and the other stays in distribution, the answer is yes for every C > 4 pi^2 and no for every C < 4 pi^2. The rate 4 pi^2 is attained by generic f.
- In the original form, with both conditions in distribution, every admissible C is at least 4 pi^2. (Before: C > 2 pi, from the Gaussian.)

Not claimed: the original form (a) for any C; the forms (b), (c) with both conditions in distribution; the value C = 4 pi^2 itself.

## 1. Claims

Notation. f^(xi) = int_R f(x) e^{-2 pi i x xi} dx; g^v(x) = int_R g(xi) e^{2 pi i x xi} dxi. |.| is Lebesgue measure. For f in L^2(R) and a, b > 0:
- alpha_f(a) = inf { int_{R_- \ E} |f|^2 dx : E in R_- measurable, |E| <= a }; this is int_a^infinity (f_-^*)^2, where f_-^* is the decreasing rearrangement of f 1_{R_-}. If Phi majorizes |f| in distribution on R_-, then alpha_f(a) <= int_a^infinity Phi^2, with equality for Phi = f_-^*.
- tau_f(a) = int_{-infinity}^{-a} |f|^2 dx. So alpha_f <= tau_f.
- beta_f(b) = alpha_{f^}(b) and sigma_f(b) = tau_{f^}(b) = int_{-infinity}^{-b} |f^|^2 dxi. So beta_f <= sigma_f.

**Theorem 1.** Let f in L^2(R), f != 0. Then
limsup_{a,b -> +infinity} (1/(ab)) log ( 1 / (alpha_f(a) + sigma_f(b)) ) <= 4 pi^2,
and the same holds with tau_f(a) + beta_f(b) in place of alpha_f(a) + sigma_f(b). Consequently, for every C > 4 pi^2 and every f != 0, e^{Cab}(alpha_f(a) + sigma_f(b)) -> +infinity as a, b -> +infinity.

**Theorem 2.** There is a residual set R of L^2(R) (a set containing a dense G_delta) such that for every f in R, f != 0,
limsup_{a,b -> +infinity} (1/(ab)) log ( 1 / (tau_f(a) + sigma_f(b)) ) = 4 pi^2,
and the same limsup is 4 pi^2 for alpha_f(a) + sigma_f(b) and for tau_f(a) + beta_f(b). In particular, for every C < 4 pi^2 the set of f with liminf_{a,b -> +infinity} e^{Cab}(tau_f(a) + sigma_f(b)) = 0 is residual.

**Corollary 3.** (i) In question (a) with beta_f replaced by sigma_f (or alpha_f by tau_f), a constant C is admissible if C > 4 pi^2 and not admissible if C < 4 pi^2. (ii) In question (a) itself, no C < 4 pi^2 is admissible.

**Corollary 4 (localized exceptional sets).** Let K >= 1, C > 4 pi^2 K, a_k, b_k -> +infinity and Sigma_k in (-K b_k, 0) with |Sigma_k| <= b_k. If alpha_f(a_k) + int_{R_- \ Sigma_k} |f^|^2 <= e^{-C a_k b_k} for all k, then f = 0. The same with the roles of f and f^ exchanged.

## 2. Ledger
| claim | tag |
|---|---|
| Theorem 1 | [proved] |
| Theorem 2 | [proved] |
| Corollaries 3, 4 | [proved] |
| numerical check of the multiplier of Section 4 | [numerical], not used |

## 3. Proof of Theorem 1

**3.0 Standard facts.** P_y(s) = y/(pi(s^2+y^2)) for y > 0.
(P) If H in H^2(C_+), H not identically 0, and z = x + iy with y > 0, then log|H(z)| <= int_R log|H(t)| P_y(x-t) dt, where H(t) are the boundary values. (Inner-outer factorization: the inner factor is at most 1 in modulus, and equality holds for the outer factor.)
(Q) If nu is a positive measure of total mass m in (0,1] and g >= 0 is nu-integrable, then int log g dnu <= m log( (1/m) int g dnu ). (Jensen.)

**3.1 Reductions.** Let g be the complex conjugate of f^. Then g^ is the complex conjugate of f, so alpha_g = beta_f and sigma_g = tau_f. So the statement for tau_f(a) + beta_f(b) is the statement for alpha_g(b) + sigma_g(a). It is enough to treat alpha_f(a) + sigma_f(b).

Suppose the limsup is larger than 4 pi^2. Then there are delta > 0 and a_k, b_k -> +infinity with alpha_f(a_k) + sigma_f(b_k) <= eps_k^2, where eps_k := e^{-M_k} and M_k := (2 pi^2 + delta) a_k b_k. Choose E_k in R_- with |E_k| <= a_k and int_{R_- \ E_k} |f|^2 <= 2 eps_k^2, and put G_k := R_- \ E_k.

**3.2 The analytic function.** Let h_k := (f^ 1_{(-b_k, infinity)})^v. Then ||f - h_k||_2 = sigma_f(b_k)^{1/2} <= eps_k, so (int_{G_k} |h_k|^2)^{1/2} <= sqrt2 eps_k + eps_k <= 3 eps_k. Put
H_k(z) := int_0^infinity f^(xi - b_k) e^{2 pi i z xi} dxi, Im z > 0.
This is a function of H^2(C_+) with boundary values H_k(x) = e^{2 pi i b_k x} h_k(x). So |H_k| = |h_k| on R, int_{G_k} |H_k|^2 <= 9 eps_k^2, and |H_k|^2 -> |f|^2 in L^1(R), because h_k -> f in L^2. H_k is not identically 0 for large k, since ||H_k||_2 = ||h_k||_2 -> ||f||_2 > 0.

**3.3 Values just above the real line.** Let y_k := 1/b_k. Substituting xi = eta + b_k,
H_k(x + i y_k) = e^{2 pi i b_k x} e^{-2 pi} int_{-b_k}^infinity f^(eta) e^{2 pi i x eta} e^{-2 pi eta/b_k} deta = e^{2 pi i b_k x} e^{-2 pi} (f^ w_k)^v(x),
where w_k(eta) = 1_{(-b_k,infinity)}(eta) e^{-2 pi eta/b_k}. Here 0 <= w_k <= e^{2 pi} and w_k -> 1 pointwise. By dominated convergence f^ w_k -> f^ in L^2, so
(3.1) e^{2 pi} |H_k(. + i y_k)| -> |f| in L^2(R).
Also
(3.2) |H_k|^2 * P_{y_k} -> |f|^2 in L^1(R),
because ||(|H_k|^2 - |f|^2) * P_{y_k}||_1 <= || |H_k|^2 - |f|^2 ||_1 -> 0 and P_{y_k} is an approximate identity (y_k -> 0).
Pass to a subsequence along which both (3.1) and (3.2) converge almost everywhere. Since f != 0, there is x_0 with f(x_0) != 0 at which both converge. Put X_k := (|H_k|^2 * P_{y_k})(x_0) -> |f(x_0)|^2 > 0 and z_k := x_0 + i y_k. By (3.1),
(3.3) log|H_k(z_k)| -> -2 pi + log|f(x_0)|.

**3.4 Harmonic measure of G_k.** Let omega_k := int_{G_k} P_{y_k}(x_0 - t) dt. Claim: omega_k >= (1 + o(1)) / (pi a_k b_k).
The kernel P_{y_k}(x_0 - t) decreases in |t - x_0|. Among all E in R_- with |E| <= a_k, the integral over R_- \ E is therefore smallest when E is the subset of R_- of measure a_k that is closest to x_0. This subset is contained in {t : |t - x_0| < a_k + |x_0|}, because {t < 0 : |t - x_0| < a_k + |x_0|} has measure at least a_k. Hence, with A_k := a_k + |x_0|,
omega_k >= int_{A_k}^infinity P_{y_k}(s) ds = (1/pi) arctan(y_k/A_k) >= (1/pi)(y_k/A_k)(1 - (y_k/A_k)^2/3).
Since A_k/a_k -> 1 and y_k/A_k -> 0, the claim follows from y_k = 1/b_k.

**3.5 Jensen.** Apply (P) to H_k at z_k and split the integral over G_k and R \ G_k. Let u_k := 1 - omega_k; this is positive, because R \ G_k contains (0, infinity).
On G_k, (Q) and P_{y_k} <= 1/(pi y_k) = b_k/pi give
int_{G_k} log|H_k| P_{y_k}(x_0-t) dt <= (omega_k/2) log( 9 eps_k^2 b_k / (pi omega_k) ) = -omega_k M_k + (omega_k/2) log( 9 b_k/(pi omega_k) ).
By 3.4, omega_k >= 1/(2 pi a_k b_k) for large k, so log(9 b_k/(pi omega_k)) <= log(18 a_k b_k^2). Since M_k >= 2 pi^2 a_k b_k and a_k, b_k -> infinity, log(18 a_k b_k^2) = theta_k M_k with theta_k -> 0. So this part is at most -(1 - theta_k) omega_k M_k.
On R \ G_k, (Q) gives int log|H_k| P <= (1/2) phi_k, where phi_k := u_k log(X_k/u_k) = u_k log X_k + u_k log(1/u_k). Since X_k -> |f(x_0)|^2 > 0 and 0 < u_k <= 1, the numbers phi_k are bounded, and if u_k -> 1, then (1/2) phi_k -> log|f(x_0)|.
Together with (3.3):
(3.4) (1 - theta_k) omega_k M_k <= (1/2) phi_k - log|H_k(z_k)|.
The right-hand side is bounded and M_k -> infinity, so omega_k -> 0, that is, u_k -> 1. Then the right-hand side tends to log|f(x_0)| - (-2 pi + log|f(x_0)|) = 2 pi. Hence limsup omega_k M_k <= 2 pi, and by 3.4
M_k <= (2 pi + o(1)) pi a_k b_k = (2 pi^2 + o(1)) a_k b_k.
This contradicts M_k = (2 pi^2 + delta) a_k b_k. So the limsup is at most 4 pi^2.
The last statement: for C > 4 pi^2 let eta := (C - 4 pi^2)/2. For all large a, b, alpha_f(a) + sigma_f(b) >= e^{-(4 pi^2 + eta) ab}, so e^{Cab}(alpha_f(a) + sigma_f(b)) >= e^{eta ab} -> infinity. QED

*Remark.* Step 3.4 is the only place where the exceptional set E_k enters, and only through its measure. The frequency condition must be a tail condition, because it produces the analytic function H_k.

## 4. Proof of Theorem 2

**4.1 The multiplier.** Let a, b > 0 and L := 2 pi^2 ab. For zeta in the closed lower half-plane, zeta != -b, let arg(zeta + b) be the argument in [-pi, 0], and put
O_1(zeta) := exp( -(iL/pi) ( log|zeta + b| - log b + i arg(zeta + b) ) ), O(xi) := e^{2 pi i a xi} O_1(xi) for real xi != -b.
Then |O_1(zeta)| = exp( (L/pi) arg(zeta + b) ) <= 1, so O_1 in H^infinity(C_-). On the real line:
(i) |O(xi)| = 1 for xi > -b and |O(xi)| = e^{-L} for xi < -b.
(ii) If 0 < R <= b/2, then |O(xi) - 1| <= 2 pi a R^2 / b for |xi| <= R. Indeed |O| = 1 there and its phase is 2 pi a xi - 2 pi ab log(1 + xi/b). Since |log(1+u) - u| <= u^2 for |u| <= 1/2, the phase is at most 2 pi ab (R/b)^2 in modulus.
(iii) If g in L^2(R) vanishes a.e. on (-infinity, -A), then (g^ O)^v vanishes a.e. on (-infinity, -A - a). Indeed g(x - A) vanishes for x < 0, so e^{-2 pi i A xi} g^(xi) is in H^2(C_-). Then e^{-2 pi i (A+a) xi} g^(xi) O(xi) = e^{-2 pi i A xi} g^(xi) O_1(xi) is in H^2(C_-), so ((g^ O)^v)(x - A - a) vanishes for x < 0.

**4.2 Density.** *Claim.* Let 0 <= C < 4 pi^2, F in L^2(R), eta > 0, N > 0, eps > 0. There are f with ||f - F||_2 <= eta and a', b >= N with e^{C a' b}(tau_f(a') + sigma_f(b)) < eps.
*Proof.* Choose F_1 != 0 with compact support in (-A, A), A >= 1, and ||F - F_1||_2 <= eta/2. Choose R > 0 with int_{|xi|>R} |F_1^|^2 <= eta^2/64. Choose a >= N with (4 pi^2 - C) a >= 2CA + 1. For b >= 2R let f := (F_1^ O)^v with O = O_{a,b}. By (i), (ii),
||f - F_1||_2 = ||F_1^ (O - 1)||_2 <= (2 pi a R^2/b) ||F_1||_2 + 2 eta/8 <= eta/2 for b large,
so ||f - F||_2 <= eta. By (iii), f = 0 on (-infinity, -A - a), so tau_f(a') = 0 for a' := A + a >= N. By (i), sigma_f(b) = e^{-2L} sigma_{F_1}(b) <= e^{-4 pi^2 ab} ||F_1||_2^2. Hence
e^{C a' b}(tau_f(a') + sigma_f(b)) <= e^{-((4 pi^2 - C) a - CA) b} ||F_1||_2^2 <= e^{-b/2} ||F_1||_2^2 (if C = 0, the exponent is -4 pi^2 ab), which is < eps for b large. QED

**4.3 Baire category.** For 0 <= C < 4 pi^2 and N = 1, 2, ... let U_{C,N} be the set of f for which there are a, b >= N with e^{Cab}(tau_f(a) + sigma_f(b)) < 1/N. The functions f -> tau_f(a)^{1/2} = ||f 1_{(-infinity,-a)}||_2 and f -> sigma_f(b)^{1/2} are 1-Lipschitz on L^2(R), so U_{C,N} is open; by 4.2 it is dense. Let C_j increase to 4 pi^2 and let R be the intersection of all U_{C_j,N}. This is a dense G_delta. If f is in R, then liminf e^{C_j ab}(tau_f(a) + sigma_f(b)) = 0 for every j, hence for every C < 4 pi^2. In particular there are a, b -> infinity with log(1/(tau_f(a) + sigma_f(b))) >= C_j ab, so the limsup in Theorem 2 is at least 4 pi^2 for f in R, f != 0. Since alpha_f <= tau_f and beta_f <= sigma_f, the limsup for alpha_f + sigma_f and for tau_f + beta_f is at least 4 pi^2 as well. By Theorem 1 all three are at most 4 pi^2. QED

**4.4 Proof of the corollaries.** Corollary 3 (i) is Theorems 1 and 2 (question (a) with optimal majorants is a statement about alpha_f and beta_f; see Section 1). (ii) alpha_f + beta_f <= tau_f + sigma_f, so for C < 4 pi^2 and f in R the liminf in question (a) is 0. Corollary 4: Sigma_k in (-K b_k, 0) gives sigma_f(K b_k) <= int_{R_- \ Sigma_k} |f^|^2; if f != 0, Theorem 1 with (a_k, K b_k) gives log(1/(alpha_f(a_k) + sigma_f(K b_k))) <= (4 pi^2 + o(1)) K a_k b_k, a contradiction for C > 4 pi^2 K. The case with the roles exchanged follows as in 3.1.

## 5. What this says about the question, and what stays open

- The Gaussian e^{-pi x^2} has rate 2 pi for tau + sigma (take a = b), so it is not extremal: along sparse sequences of scales, generic functions achieve twice as much.
- There is no uniform inequality behind Theorem 1. For fixed a, b the ratio (tau_f(a) + sigma_f(b))/||f||^2 can be arbitrarily small (e.g. f(x) = e^{2 pi i N x} g(x) with g supported in (0, infinity), N -> infinity). The theorem is an asymptotic statement for each fixed f. This is why the constant can differ from the two-sided one.
- Relation to Theorem M (targets/one-sided-distribution-uncertainty): Theorem M has decay at all scales with the sharp Morgan constant b_2(p) <= pi; Theorem 1 uses only one sequence of scales, and its constant is larger. For the mixed Morgan form (b) with one side a tail condition, Theorem 1 gives only the constant 2 pi^2, which is weaker than Theorem M. Neither implies the other.
- Open: question (a) for alpha_f + beta_f with any C >= 4 pi^2; questions (b), (c) with both conditions in distribution; the case C = 4 pi^2 in the mixed form. A natural question: is 4 pi^2 also the sharp constant when both conditions are in distribution? Evidence for: by Theorem 1 no rate above 4 pi^2 is possible when one of the two exceptional sets is an interval at the origin, however scattered the other one is. No example with a larger rate was found.
- Where the method stops: with beta_f in place of sigma_f there is no analytic function. f is close to a function with spectrum in Sigma_k u (0, infinity), and this does not extend to a half-plane when Sigma_k is scattered. Corollary 4 shows that localization of Sigma_k within K b_k of the origin is enough.

## 6. Literature

Methods are classical: the log-integral of H^2 functions, outer functions, Baire category. The modulation-and-height trick of 3.3 (evaluation at height 1/b) and the phase-compensating multiplier of 4.1 are elementary. Searched: two web searches (one-sided Fourier tails at rate e^{-c ab}; joint concentration on two half-lines). The nearest results found concern pointwise one-sided decay at all scales (Hardy- and Morgan-type theorems; H. Helfgott, one-sided statement via the Bargmann transform; MathOverflow 433831), and one-sided tail conditions with a different conclusion (B. Malman, arXiv:2310.20188, spectral clumping). No statement of the form of Theorems 1 and 2 was found. The arXiv search interface was rate-limited during this run (04:00 to 04:10 PT), so a systematic arXiv and citation search has NOT been done; it is needed before a claim of novelty.
Verdict: **no prior result found, search incomplete.** Within this project, the earlier report had only "C > 2 pi" for the fully distributional form.

## 7. The steps to attack hardest

1. 3.4, when E_k contains points near x_0 or x_0 > 0: the claim uses only that P_{y_k} decreases in |t - x_0|.
2. 3.5: omega_k -> 0 is deduced, not assumed; otherwise the term on R \ G_k would not converge to log|f(x_0)|.
3. 3.3: the choice of x_0 after passing to a subsequence; f(x_0) != 0 is needed so that the constants cancel.
4. 4.1 (iii): the sign of the phase of O_1 and the direction in which the support moves.
5. 4.3: openness of U_{C,N} (the map f -> tau_f(a)^{1/2} is 1-Lipschitz).

## 8. Proposed sheet text (LaTeX)

(to go into Section "Our progress" of N130, after the existing items)

\item[(iv)] \emph{The $e^{Cab}$ form with one tail condition.} For $f\in L^2(\mathbb R)$ put $\alpha_f(a)=\inf_{E\subset\mathbb R_-,\,|E|\le a}\int_{\mathbb R_-\setminus E}|f|^2$, $\sigma_f(b)=\int_{-\infty}^{-b}|\hat f|^2$. For every $f\not\equiv0$,
\[\limsup_{a,b\to\infty}\frac1{ab}\log\frac1{\alpha_f(a)+\sigma_f(b)}\le4\pi^2,\]
and equality holds for all $f$ in a residual subset of $L^2(\mathbb R)$, even with $\int_{-\infty}^{-a}|f|^2$ in place of $\alpha_f(a)$. So form (a), with one of the two conditions replaced by a tail condition, holds for every $C>4\pi^2$ and fails for every $C<4\pi^2$. In form (a) itself every admissible constant is therefore at least $4\pi^2$ (before: more than $2\pi$). Proof: if $\hat f$ is small on $(-\infty,-b)$, then $e^{2\pi ibx}f$ is almost an $H^2(\mathbb C_+)$ function; Jensen's inequality at height $1/b$ above a point where $f\ne0$. Sharpness: multiply $\hat f$ by an outer function whose phase slope is compensated by a translation. (New as far as we can tell; the search is not complete.)

## 9. Second problem N131 (short look only)

N131 asks for the sharp exponent kappa* in C(E,Sigma) <= A e^{(kappa*+delta)|E||Sigma|}; known: pi <= kappa* < 10.6, and intervals are optimal when one set is an interval. A lower bound above pi would refute the conjecture that two intervals are the worst case. Estimated by hand (heuristic, not a proof): combs of short intervals with matching periods in E and Sigma concentrate far worse than intervals of the same measures (deficit e^{-2 pi u} against a product 4u^2), and adding far pieces to an interval pair cannot raise the exponent, because the tails of the extremal function decay only like 1/|x|. No new idea; no result is claimed for N131.

## Errata after the audit

22 December 2026, 04:20 PT. Hostile audit A (`audit_hostile_A.md`) and blind reconstruction A (`blind_reconstruction_A.md`, level 1): all claims VALID. Nothing in the proofs changes.
- E1. Notation: the letter R stands for the real line, for a radius (4.1, 4.2) and for the residual set (Theorem 2, 4.3, 4.4). Read "the residual set G" in the last three places and "the radius r" in 4.1 and 4.2.
- E2. Theorem 1 and Theorem 2: a and b tend to infinity independently of each other.
- E3. Corollary 4: the hypotheses K >= 1 and |Sigma_k| <= b_k are not used; every K > 0 is allowed.
- E4. Theorem 2 holds along prescribed sequences: for any given a_k, b_k -> +infinity the limsup along (a_k, b_k) is 4 pi^2 for generic f. This does not follow from 4.2, where b must be large in terms of a. It follows from the second proof of the density statement (blind reconstruction, Section 3 and Section 7 (a); Mellin transform), which gives approximants for all a, b >= B.
- E5. Section 6 (literature): the search was completed by the audit (its Section 4) and by the blind reconstruction (its Section 8). The verdict is now "new as far as we can tell; short, by classical means". Malman's paper arXiv:2310.20188 is accepted by Amer. J. Math. (2026).
- E6. Section 8 (sheet text): the sheet has a later version of this text.
