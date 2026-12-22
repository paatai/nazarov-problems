Curated by Paata Ivanisvili

# Paper audit 2: `paper/barker-larman-counterexample/main.tex` (problem N116, draft 2)

Audited file: `main.tex`, md5 `cb33d1031f1ee5b1569c01d0ace60dc4` (914 lines, 20 pages). Date: 22 December 2026 (Pacific time), start 00:30.
The other audit of this paper was not opened.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL: 0. MAJOR: 0. MINOR: 4 (Section 5; `code_audit2/fixes.diff`, 5 replacements, tested).

Every proof in the paper is complete as printed and correct for the general parameters N >= 4 even, 1 <= p < N/2, p coprime to N, beta = pi p/N. Remark 11.1 is correct and its proof is complete. It can be promoted to the main theorem (Section 6).

## 2. Statement by statement

I read the paper as a referee without another source, in the order Lemma 2.2, Section 3, Lemma 4.1, Sections 5-8, 9, 10, Remark 11.1. For the four key steps (reduction to an invariant graph, linear order of one correction, quadratic error, gluing) I wrote down my own derivation before reading the printed one. All computations were done with N and p as letters.

| Statement | Proof complete and correct for general (N,p)? | Points that I recomputed |
|---|---|---|
| Lemma 2.1 | yes | x' = e^{iu}(-R+i(1+R')), omega', the numbers 0.22/1.62 < 1/2 and 1-0.2/1.81, second intersection point (1-iR_1)e^{iv} |
| Lemma 2.2 | yes | l(u+2b) = R(u)+R(u+2b)+D(u), l(u) = R(u)+R(u-2b)+D(u-2b); R(u+2b) = R(u-2b) since 4b = 2p varpi; "period 2b iff period varpi" for functions of period 2 varpi uses only that p is odd |
| Theorem 2 | yes | special case; D[R](u-pi/2) = D[R(.-pi/2)](u) |
| (3.1)-(3.6), standard form | yes | Gamma_+''(0) = tan b; conjugacies Phi_+, Phi_- |
| (3.7)-(3.11), reversal, leaving curve, potentials | yes | sign change sigma -> -sigma under time reversal; (3.10) for both signs |
| Lemma 4.1 | yes | d_k = (1-l^{k-1})(1-l^{k+1}); mu_k/d_k <= 2/kappa; contraction in the norm nu; estimate of Y_+ - Y_-; coefficient (4.2) |
| (4.4)-(4.8), Lemma 4.2 | yes | a(0) = 2c_sigma/kappa -> (2/3) sigma tan b |
| Lemma 5.1 (a)-(f), Lemma 5.2 | yes | the counting argument in (c): m! prod i!^{m_i} <= k!; sup (2/x)^k e^{-2/(9x)} = (9k/e)^k |
| Lemmas 6.1, 6.2, window condition | yes | dJ_n = -r_{n+1}dy' + s_n dy; (ii) implies invariance and exactness |
| Proposition 7.1 | yes | Step 3: V_1 has compact support; Step 5: index shift, exact cancellation of alpha(x+n'+4), size of L without a remaining negative power of kappa; E(x+1)-E(x) = O_2 because of (ii); Step 6: independence of (n,x), new part (ii) |
| Proposition 8.1 | yes | e_{j+1} = delta e^{-2 kappa j} e_j; the three inequalities; locality; the factor e^{-kappa j^2} gives flatness |
| Lemma 9.1 | yes | exactness of Q dy, Lie derivative, single-valued h |
| Lemma 9.2 | yes | all margins of Steps 3 and 4 (tau_0-1.1, tau_3-0.8, tau_3-1.3, tau_3-1.7, distance 1/(10 delta), disc 2|Im xi|); constant 0 in (d) |
| Proposition 9.3 | yes | (9.8), induction (9.9): exponents 7, 14, 15, 17, 18, 22, 23 with A >= 31 |
| Section 10, Proposition 3.1 | yes, after the one-line addition M2 | (10.1)-(10.4) for both signs; gluing at 0 and at varpi; exponent A = 8(k+a)+21 |
| Theorem 1 | yes | see M1 for the wording of (2) |
| Remark 11.1 with (i), (ii) and the last paragraph | yes | see Section 6 |

**The four key steps in my own words.**
1. *Reduction.* The chord on L_v is R(v)+R(theta). If the period of R is 4b mod 2 varpi, the difference l(u+2b)-l(u) telescopes to D(u)-D(u-2b), so equality of the chords of K and of its rotation means that D[R] has the smaller period varpi. If D[R] = f, then the graph of R is invariant under F_f, a twist map which has the period varpi. So one needs an invariant graph with less symmetry than the map.
2. *Linear order of one correction.* A change of the leaving curve by b changes the potential by b(M(y))-b(y). Along the arriving curve the sum of these differences does not vanish, because the two time coordinates differ by psi(x) = x+theta(x); after the index shift the sum is -sum alpha(x+i) b'(x+i+1). With b' = chi (E+c)/alpha this is -E-c, because sum chi = 1 and E is periodic up to quadratic errors.
3. *Why the rest is quadratic or has the factor zeta.* The replacement of psi(x) by x costs one derivative of b' and gives a factor zeta (the size of theta). All other errors contain e^2: the change of the orbits, J_n, and E(x+1)-E(x), where part (ii) of the window condition (exactness) is needed. Without (ii) the mean value of E' would remain and the scheme would fail; the paper carries (ii) through all steps.
4. *Gluing.* At u = 0 both parts of R are the stable curve w^0_+(-u) up to flat functions, at u = varpi both are the analytic function w^0_+ + phi_0 (the unstable curve) up to flat functions.

## 3. Numerical tests (own code, `code_audit2/`)

| File | Test | Result |
|---|---|---|
| `geometry_and_curves.py` | (2.3), (2.4) with chords from the geometry, random R; conjugacy (3.6); recursion (4.3), (4.1), (4.2), drift; (3.9), (3.10), Lemma 9.2(a), (10.3), gluing at 0 and varpi. Pairs (4,1), (6,1), (8,1), (8,3), (10,3), (12,5), (12,3) | all identities hold to 40 digits; drift/(2/3 sigma tan b) = 0.99834 for delta = 0.05 in all cases |
| `one_correction.py` | one full step of Proposition 7.1 with the exact nonlinear maps, delta = 0.02, both signs; pairs (6,1), (8,3), (12,3) | new error/old error = 5.80 zeta for (6,1), 24 zeta for (8,3), 10 zeta for (12,3), with zeta = 0.004, 0.001, 0.00025; new error = -L' up to a relative error 1e-13 to 3e-7; (3.10) for the corrected leaving curve to 1e-56; if b has the wrong sign the error doubles (ratio 2.00) |
| `bodies_newton.py` | the statement of Remark 11.1 itself, without the construction of the paper: R is computed by a Newton iteration, the chords by root finding | for the nine cases tested max |l_K(v+varpi)-l_K(v)| is between 3e-13 and 7e-12, while R(varpi/2) > tan b > R(3 varpi/2) and l_K is not constant; all bodies are convex. The Fourier coefficients of R decay geometrically, see Section 7 |

The pair (12,3) is not coprime; it shows that only the oddness of p is used.

## 4. Literature, credit, style

* Bibliographic data of ANRY23, BG94, BT19, BL01, FS90, MM16, MS03, XMC08, Yas11, YY15, YZ17, Mat26 agree with the publishers' records; the four 2026 preprints and the unrefereed three-dimensional preprint exist with the stated authors and titles.
* Checked in the sources: the abstract of BL01 contains the conjecture for a general inner body; YZ17, abstract: uniqueness for two discs, none of which contains the other; HR26, Section 1: the variants proved in BL01, and the credit to Santalo for the case of a disc; FRSY26, Section 1: "remains open even in the plane"; BT19, Section 5: the second link is restored by a function supported in a strip that does not meet the first link, exactly as described in Section 1.4. The content of BL01 about closed polygons and the credit to Rogers could not be checked by me (no access to the text).
* A search on 22 December 2026 found no other planar counterexample. The claim "As far as we know, Theorem 1 is new" is justified.
* House style: author line, pdfauthor, acknowledgment sentence (exactly once) and "as far as we know" are correct. No claim goes beyond the theorems. The notation is consistent; no symbol is used with two meanings that could be confused.
* The file compiles in three runs without warnings and without overfull boxes.
* Note for the coordinator (outside this paper): the companion `paper/barker-larman-planar` still says that the question remains open, and `targets/ROLES.md` still contains an older acknowledgment sentence.

## 5. Issues (all MINOR), exact replacements

The replacements are in `code_audit2/fixes.diff` (`patch -p1` in the paper folder). Each old text occurs exactly once. Tested on a copy: 20 pages, no warnings.

**M1. Theorem 1(2).** The inclusion B in int K is asserted only for eps < sqrt2-1, but (3) and Problem 5 need it for every eps. It always holds by Lemma 2.1.
Old: `\item[(2)] $\nr{\rho_K-\sqrt2}{C^k}<\eps$; in particular $B\subset\inte K$ if $\eps<\sqrt2-1$.`
New: `\item[(2)] $B\subset\inte K$ and $\nr{\rho_K-\sqrt2}{C^k}<\eps$.`
In the proof, old: `(1) This is contained in Lemma~\ref{l:body}, since $R$ is $C^\infty$ and has period $\pi$.`
New: `(1) This and the inclusion $B\subset\inte K$ are contained in Theorem~\ref{thm:reduction} and Lemma~\ref{l:body}, since $R$ is $C^\infty$ and has period $\pi$.`

**M2. Section 10.2, between X_o and X_0.** The text says that the curve is a graph there "by (9.9)". But (9.9) bounds the deviation of each image; that images with different n do not overlap has to be said. (In Section 7 this is done in Step 6, in Section 8 it is mentioned.) One sentence is enough.
Old: `At the positions between $X_\circ$ and $X_0$ this curve is a graph with a deviation of size at most $\delta^{20}$, by \eqref{prop} with $\bar e\le\delta^{30}$.`
New: `At the positions between $X_\circ$ and $X_0$ this curve is a graph. Indeed, in the notation of the proof of Proposition~\ref{prop:window} we have $x_{n+1}=x_n\circ x_1$ on the initial curve, so the increasing map $x_n$ sends $[X_\circ,x_1(X_\circ)]$ onto $[x_n(X_\circ),x_{n+1}(X_\circ)]$, and these intervals follow each other. The deviation is at most $\delta^{20}$, by \eqref{prop} with $\bar e\le\delta^{30}$.`

**M3. Conventions.** The general setting starts in Section 2, not in Section 11.
Old: `Constants are \emph{absolute} if they do not depend on anything except, in the general setting of Section~\ref{s:other}, on the disc.`
New: `Constants are \emph{absolute} if they depend at most on the numbers $N$ and $p$ in \eqref{par}, which are fixed throughout; for Theorem~\ref{thm:main} these are $N=4$ and $p=1$.`

**M4. Lemma 9.2.** Part (a) and Section 10.4 use m_sigma(v) and bounds of its derivatives for v <= eps_1, so eps_1 has to be small compared with c_0 from (4.5).
Old: `There are absolute constants $\eps_1,c_2>0$, $\eps_1\le c_1/8$, such that for small $\delta$ there is`
New: `There are absolute constants $\eps_1,c_2>0$, $\eps_1\le\min\{c_0,c_1/8\}$, such that for small $\delta$ there is`

## 6. Can Remark 11.1 be promoted to the main theorem?

**Yes**, in the following form.

> Let N >= 4 be even, 1 <= p < N/2, p coprime to N, r_0 = sec(pi p/N). For every k >= 2 and eps > 0 there is a convex body K in the plane such that (1) its boundary is C^infinity with positive curvature, and K is invariant under the rotation by 4 pi/N; (2) B is contained in int K and ||rho_K - r_0||_{C^k} < eps; (3) l_K has the period 2 pi/N, that is, K and its rotation K' by 2 pi/N have equal chords on every tangent line of the unit circle; (4) K' is different from K.
>
> Corollary. For every r_0 >= 1, every k and every eps > 0 there are two different centrally symmetric convex bodies with C^infinity boundaries of positive curvature, with B in their interiors, with equal chords on every tangent line of the unit circle, and with ||rho - r_0||_{C^k} < eps.

Remarks. (a) K itself is centrally symmetric exactly when 4 divides N; for N = 2 mod 4 one has K' = -K, which differs from K. So "centrally symmetric" must not be claimed for all N. The corollary uses only powers of 2. (b) delta_0 depends on N and p, so nothing uniform in N is claimed; none is needed. (c) Only the oddness of p is used in Lemma 2.2, nowhere is coprimality needed. For p odd and gcd(p,N) = d > 1 one gets, near the same disc, bodies with d times as many symmetries. This is an optional addition.
