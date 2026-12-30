Curated by Paata Ivanisvili

# Paper audit 1 (hostile) of paper/dilation-transport, version 5 (problem N105)

- Object: `paper/dilation-transport/main.tex`, md5 cbb6b07102099aa45d44afae49049a4a (49 pages). Only the new parts: Section 13 (pp. 37-48), abstract, end of Section 1.6, Sections 1.8 and 1.9, Problem 12.1, four references.
- Started: 2026-12-29 16:48 PST. Independence: no `audit_*`, `blind_reconstruction_*`, `AUDIT.md` or `n105_AUDIT_paper_2.md` was opened.
- Programs: folder `n105_code_audit1/` (four tests, one script that applies all fixes below to a copy of `main.tex`).

## 1. Verdict

**ACCEPT WITH FIXES.** No fatal and no major issue. All theorems, propositions, lemmas, corollaries and remarks of Section 13 are true as stated (in Corollary 13.6 with K = supp mu, see issue 5), and all printed proofs are complete up to three routine half-sentences (issues 7, 8). In particular

- Theorem 13.1 is proved for every Borel probability measure (atoms, mass on the boundary of K, singular measures); the random shift in Lemma 13.9(c) is a correct replacement for the density, and it is really needed;
- Propositions 13.17 and 13.18 (the parts read by one person only) are correct; I recomputed every number and tested both by linear programming.

The fixes concern the prose. Four of them are minor (issues 1-4): at some places the text says a little more than the theorems do. The other ones are cosmetic. With all fixes the paper still has 49 pages, no label changes its number, and the abstract has 1914 characters.

Numbering used here: 13.1 duality, 13.2 plans, 13.3 full information, 13.4 forced needles, 13.5 maps, 13.6 existence, 13.7 identity, 13.8 fractional parts, 13.9 densities to sets, 13.10 averages, 13.11 Hahn-Banach, 13.12 closed sets, 13.13 extremal pairs, 13.14 the set A_0, 13.15 explicit set, 13.16 Borel sets, 13.17 crossing, 13.18 rotation, 13.19 flat pair, 13.20 classical maps.

## 2. Table: place - what was checked - result

| Place | What was checked | Result |
|---|---|---|
| Lemma 13.8 | foot point r_0, middle piece 2 sqrt(eps), each side 3/2 sqrt(eps), partial intervals, J far from 0, J very short or a point, n = 1; own proof with 2.25 sqrt(eps) (D1); numerical test, 188,816 random cases, largest value 0.70 sqrt(eps) | correct |
| Lemma 13.9 | (a) openness; (b) bound uniform in tau and J, order eps then h; (c) joint measurability, Tonelli, values f = 0 and f = 1, atoms | correct |
| Theorem 13.1, step P <= beta_c | order of choice: f, eta, d, then R, omega, h, eps, then tau; short segments, degenerate pairs, A closed because K is closed; no density used; mu(boundary of K) > 0 | correct |
| Lemma 13.7 | identity term by term, all terms finite, Borel measurability of (x,z) -> mes(A cap [x,z]) | correct |
| Lemma 13.10 | pairs near the diagonal, pairs at infinity for unbounded K, closedness in R^n x R^n | correct |
| Lemma 13.11 | Q finite and sublinear, Q(0) = 0, positivity, mass at most P, domination mu <= nu + lambda_m, Borel version of theta; second proof by separation (D3) | correct |
| Lemma 13.12, Cor. 13.2, 13.3 | Fatou, pairs with x = z, Z closed, supp gamma in Z iff (I_gamma) iff condition on F_gamma | correct |
| Text of 13.1, 13.2 | passage from K_0 to its closure, use of Theorem 1.1, the mass (b - mu(C))/(1 - delta), superposition along Monge's plan | correct |
| Lemma 13.13 | all cases, all parts; p on the boundary (j not continuous at p, only interior points are used), sigma > 0 on open sets, common formula mu(h <= lambda) = Q(lambda), kappa-concavity | correct |
| Lemma 13.14 | equality case, continuity of g only on (0,1) | correct |
| Theorem 13.4 | value of the superposition, three slackness relations, t -> 0, support, (a) both directions, (b) step from F_gamma to supp gamma | correct |
| Cor. 13.5, 13.6 | neighbourhoods, ball with p = 0 on the boundary, parameters s, a, S | correct; K undefined in 13.6 (issue 5) |
| Remark 13.15 | bounded segments, limit pair not degenerate, continuity of h at the limit points | correct |
| Remark 13.16 | (a); (b): T measure preserving, support contains N, inequality for all x in C, t_0 < 1 - delta(1 - s) | correct; wording (issue 6) |
| Prop. 13.17 | k_1, k_2, tuning of ell, plan (disjointness, marginals, masses), four families of segments, both cases at the end; linear programme gives k_1 and k_2 exactly | correct; two half-sentences missing (issue 7) |
| Prop. 13.18 | support, both bounds, coordinates (alpha, t), limit; linear programme agrees with the formula to 5 digits | correct |
| Remark 13.19 | end points in K, bijection, g increasing for 2 eps (1 + a) < a, value | correct |
| Remark 13.20 | push-forward, Knothe, Brenier, Monge (Prop. 11.5(b)) | correct |
| 13.4, 1.6, 1.8, 1.9, 12.1, abstract | every sentence against the theorems | issues 1-4, 9 |
| Literature | [AHKM, Sect. 2] opened: Kellerer's Corollary 2.18 gives nu* = tau*; [AS, Theorem 1.3] opened: the stated duality; Tsuji 2021 and 2024 opened; data of the four new entries compared with the bibliographic registry | correct |
| Build and versions | three runs of pdflatex: 49 pages, no undefined references, no bad boxes; difference to version 4 (md5 ed7e60a7...) only at the announced places | correct |

## 3. Issues, with the complete text of every fix

`n105_code_audit1/apply_fixes.py` contains the same replacements and applies them to a copy of `main.tex` (every old text occurs exactly once; the result builds without warnings).

**Issue 1 (minor). "The strictly convex extremal cases" sounds like all of them.** The abstract ("in the strictly convex extremal cases"), the end of 1.6 ("in the extremal pairs that are strictly convex"), the first paragraph of Section 13 ("in the strictly convex cases of equality in (1.4)") and Problem 12.1 say that every sufficient family contains the needles. Theorem 13.4 proves this for three families of pairs. There is no classification of the equality cases in the paper, and the three families are not all of them. Example: K, C as in (E_0), density c e^{t-V(y)} with V continuous and convex on D and not affine. This measure is log-concave, a shift by -(1-lambda)a multiplies masses by e^{-(1-lambda)a}, so mu({h <= 1-delta}) = e^{-delta a} = mu(C)^delta, and {h <= 1-delta} satisfies (13.1) on C x K. So this is a strictly convex case of equality, and no affine map turns it into a pair (E_0). (Theorem 13.4 and its proof remain true for it.) Fix, five places:

(1a) Abstract, replace `In the strictly convex extremal cases every` by
```latex
In certain strictly convex extremal cases every
```
(1b) End of 1.6, replace `In the extremal pairs $(\mu,C)$ that are strictly convex, the needles are` by
```latex
In three families of strictly convex extremal pairs $(\mu,C)$ the needles are
```
(1c) First paragraph of Section 13, replace the sentence `In the strictly convex cases of equality in \eqref{eq:main} every sufficient family contains, ...` by
```latex
For three families of strictly convex pairs $(\mu,C)$ with equality in \eqref{eq:main}, every sufficient family contains, up to closure, the needles of the localization method (Theorem~\ref{thm:forced}).
```
(1d) Problem 12.1: see (3b).

(1e) Section 13.3, new paragraph after the list (E_+), (E_0), (E_-), before `Let $\cN\subset C\times K$ be the set ...`:
```latex
These are not all strictly convex cases of equality. For instance, replace the density $c\,e^t$ in (E$_0$) by $c\,e^{t-V(y)}$ with a continuous convex function $V$ on $D$. Then \eqref{eq:main} is still an equality for some set $A$, and Theorem~\ref{thm:forced} is still true, with the same proof (at the end of the proof of Lemma~\ref{lem:seg-pairs} the logarithm of the density is then concave and not affine). We consider only the three families above.
```

**Issue 2 (minor). The extremal needles are not the needles of Section 11, but their parts outside C.** In 13.3 the text says of the transport rays "so they are the needles of the localization argument". A needle of Section 11 is a whole ray, for example [p,e], with a probability measure that gives C the mass mu(C); the pair in N is the segment [p+s(e-p),e]. Abstract, 1.6, 1.9 and 12.1 use "the needles of localization" for the elements of N, so the sense has to be fixed once. Replace `These are the transport rays of Monge's map from $\mu_C$ to $\mu$ (Remark~\ref{rem:seg-samemap}), so they are the needles of the localization argument of \S\ref{sec:monge}.` by
```latex
The intersections of $K$ with these rays and lines are the transport rays of Monge's map from $\mu_C$ to $\mu$ (Remark~\ref{rem:seg-samemap}), that is, the needles of the localization argument of \S\ref{sec:monge}. So an extremal needle is the closure of the part outside $C$ of such a needle. In this sense the extremal needles are the needles of localization.
```
(Section 4, D7 shows that this name is justified for every decomposition into needles, not only for Monge's.)

**Issue 3 (minor). "Carries a superposition of needles" is an empty condition without the cost.** By the definition in 13.1 every closed family carries one (m = 0 and nu_0 = mu on G, with value 1 - mu(C)). The theorem, the abstract and 1.6 mention the cost, two other places do not.

(3a) First paragraph of Section 13, replace `Theorem~\ref{thm:duality} gives a criterion: the family has to carry a superposition of needles.` by
```latex
Theorem~\ref{thm:duality} gives a criterion: the family has to carry a superposition of needles whose cost is small enough.
```
(3b) Problem 12.1, replace the sentence `By Corollary~\ref{cor:seg-plans} the segments of every plan ... (Theorem~\ref{thm:forced}).` by (contains fix 1d; "there is also a proof by needles" becomes "the bound also follows by integration", because the existence of the needles is deduced from the bound)
```latex
By Corollary~\ref{cor:seg-plans} the segments of every plan that is sufficient for all closed sets $A$ carry a superposition of needles whose cost is small enough, so for such a plan the bound also follows by integration over needles; and in the strictly convex extremal pairs of \S\ref{sec:seg-extremal} the support of the plan contains the needles of localization (Theorem~\ref{thm:forced}).
```

**Issue 4 (minor). 13.4(c): "if strict convexity is dropped in (E_0), then the needles are not forced".** Remark 13.19 proves this for psi = 0. As a general statement it is false. Example: n = 3, D a small disc around 0 in R^2, psi(y) = y_2^2(1+y_1^2). This function is convex for |y_1| < 3^{-1/2} and affine on the chord {y_2 = 0}, so it is not strictly convex. But every pair with equality in (13.1) for A_0 is an extremal needle or lies over this chord; the segments over the chord fill a Lebesgue null set, so by theta = 1 on B_0 in (13.17) they are a null set of m, and the rest of the proof of Theorem 13.4 is unchanged. So here all needles are forced. Fix: replace `then the needles are not forced (Remark~\ref{rem:seg-flat}).` by
```latex
then the needles need not be forced (Remark~\ref{rem:seg-flat}).
```
(The sheet `problems/N105-*/problem.tex` has the same words, "without strict convexity the needles are not forced"; the same change is needed there.)

**Issue 5 (cosmetic). Corollary 13.6 speaks of K, which is not introduced there** (for K = R^n the statement would be false). Replace the second sentence by
```latex
There are a $\kappa$-concave probability measure $\mu$ on $\R^n$ with a density and, in its support $K$, a closed set $C$ with $\mu(C)=u$ for which the following is true.
```

**Issue 6 (cosmetic). "True for closed families only"** (Remark 13.16, first sentence) would mean that (i) and (ii) differ for every family that is not closed. The same holds for "for other families it does" in 13.1. Replace `is true for closed families only, and` and `it does (Remark~\ref{rem:seg-borel})` by
```latex
can fail if the family is not closed, and
```
```latex
it can make a difference (Remark~\ref{rem:seg-borel})
```

**Issue 7 (cosmetic). Proof of Proposition 13.17: two facts are used and not said.** (i) V(x) has to lie in K; this is the reason for L >= 2R + 4. (ii) The formula for the first marginal needs that the S_i do not meet F. Both are true.

(7a) Replace `So $[x,V(x)]\subset C$ and $V(x)\in F$ for $x\in N_0$.` by
```latex
If $x\in N_0$, then the distance between $x$ and $G$ is less than $R$; so $|x_2|<R+1$, and $V(x)\in K$ because $L\ge2R+4$. Hence $[x,V(x)]\subset C$ and $V(x)\in F$ for $x\in N_0$.
```
(7b) Replace `The first marginal of $\gamma$ is $\mu|_C+q(\ldots)=\mu_C$,` by
```latex
The points of $S_i$ have a distance less than $\eta<R$ from $G$, so $C$ is the disjoint union of $N_0$, $S_1$, $S_2$, $S_3$ and $F$. Therefore the first marginal of $\gamma$ is $\mu|_C+q(\mu|_{N_0}+\sum_i\mu|_{S_i}+\mu|_F)=\mu_C$,
```

**Issue 8 (cosmetic). 13.3: "for which (1.4) is an equality for some set A".** Inequality (1.4) contains mu(A_delta) and not mu(C), and the text never says why mu(A_delta) = mu(C) for A = A_0. After Theorem 13.4 replace `So in these cases a family or a plan` by
```latex
The first statements imply that \eqref{eq:main} is an equality for $A=A_0\cap K_0$, where $K_0$ is the interior of $K$: we have $C\cap K_0\subset A_\delta$, so Theorem~\ref{thm:BN} gives $b=\mu(A)\ge\varphi_{\kappa,\delta}(\mu(A_\delta))\ge\varphi_{\kappa,\delta}(\mu(C))=b$. In these cases a family or a plan
```

**Issue 9 (cosmetic). 13.4(a): "the density of A on the segments of a plan".** In this paper the difference between whole segments (H_T) and initial pieces (I_T) is essential; the information (I_gamma) is about initial pieces. Also the direction of the argument should be visible: the existence of the needles is deduced from the bound. Replace the two sentences `Suppose that the density of $A$ on the segments of a plan ... (Corollary~\ref{cor:seg-plans}).` by
```latex
Suppose that the density of $A$ on the initial pieces of the segments of a plan implies the sharp bound for closed sets $A$. Then these pieces carry, up to closure, a superposition of needles with value at most $1-\varphi_{\kappa,\delta}(\mu(C))$, and integration over these needles gives the bound (Corollary~\ref{cor:seg-plans}). Here the existence of the superposition is deduced from the bound.
```

**Optional (no fix required).** (O1) In 13.17(b) one gets more: in every superposition with value at most 1 - b the needles (B_1) with z_1 > c l and the needles (B_2) with z_2 > c l have each at least the mass c v_1/(2(1-c)) (D6). So the crossing pairs have positive measure for m x m. (O2) The remark in D7.

## 4. Own derivation of the decisive steps

**D1. Lemma 13.8 (uniform bound, all tau, all segments).** Let r be the arc length on J, q = ((r-r_0)^2+c_0)/eps + tau, and g(t) = 1_{0<{t}<a} - a. Let Gamma be the primitive of g with Gamma(0) = 0. It has period 1 (the mean of g is 0), Gamma(t) = (1-a)t on [0,a] and a(1-t) on [a,1], so 0 <= Gamma <= a(1-a) <= 1/4. On r - r_0 >= sqrt(eps) put k = dr/dq = eps/(2(r-r_0)), which decreases in q and is at most sqrt(eps)/2. If q runs from q_1 to q_2, then
int g dr = Gamma(q_2)k(q_2) - Gamma(q_1)k(q_1) + int Gamma |dk|, and this lies between -k(q_1)/4 and k(q_2)/4 + (k(q_1)-k(q_2))/4 = k(q_1)/4. So each side contributes at most sqrt(eps)/8 and the middle at most 2 sqrt(eps). Total 2.25 sqrt(eps) <= 5 sqrt(eps). Neither tau nor c_0 (the distance of the line from 0) nor the length of J enters. For short J the bound is absolute and not relative to mes(J); this is enough, because in the proof of Theorem 13.1 only segments of length at least d = dist(supp f, C) matter.

**D2. Theorem 13.1, step P <= beta_c, for every Borel probability measure.** Given f admissible, f not 0, and eta in (0,1). Fix d = dist(supp f, C) > 0. Then fix eps with rho_eps <= eta delta d, where rho_eps is the supremum over all tau and all J for the function (1-eta)f; this is possible because D1 is uniform in tau. Only then choose tau with mu(E_{eps,tau}) >= (1-eta) int f dmu. Such a tau exists: for fixed w the numbers {|w|^2/eps + tau}, 0 <= tau < 1, are uniformly distributed, so the measure of the good tau is (1-eta)f(w), and Tonelli gives int_0^1 mu(E_{eps,tau}) dtau = (1-eta) int f dmu. Nothing about mu is used; an atom at w is in E_{eps,tau} for a set of tau of measure (1-eta)f(w). For (x,z) in F with |x-z| < d the segment misses supp f, since x is in C; for |x-z| >= d we get mes(E cap [x,z]) <= (1-eta) delta |x-z| + eta delta d <= delta |x-z|. E is relatively open in K and K is closed, so A = K \ E is closed; whether mu charges the boundary of K plays no role.
The shift is necessary: if mu on G is the uniform measure of a sphere |w| = r_0 and r_0^2/eps is an integer, then E_{eps,0} does not meet the sphere and mu(E_{eps,0}) = 0.

**D3. Lemma 13.11 by separation (second proof).** Let S be the set of all measures nu + lambda_m on G with nu >= 0 on G, m >= 0 on F' and nu(G) + delta m(F') <= P. By Lemma 13.10 the map (nu,m) -> nu + lambda_m is continuous for the weak-* topologies of C_0(X)* and C_0(G)* on bounded sets (test with f in C_c(G); then Mf is in C_0(F')). So S is convex and weak-* compact. The set U of the finite measures >= mu|_G is convex and weak-* closed. If S and U were disjoint, there would be f in C_0(G) with sup_S <., f> < inf_U <., f>. The right side is -infinity unless f >= 0, and then it is int f dmu; the left side is P max{sup f, sup Mf/delta}. After normalization f is admissible (up to an approximation by functions in C_c(G)) and int f dmu > P, a contradiction. So mu|_G <= nu + lambda_m for some (nu,m), and theta, nu_0 = theta nu are obtained as in the text.

**D4. Lemma 13.13, one formula for the three cases.** For 0 <= lambda <= 1 let phi_lambda be the map w -> p + rho(w-p) with rho = s + lambda(1-s) in (E_+), the shift by -(1-lambda)a in the last coordinate in (E_0), and w -> rho w with rho = (1-lambda)S + lambda in (E_-). In all cases phi_lambda maps K onto {h <= lambda}, it maps every ray (line) of the family into itself, and mu(phi_lambda(E)) = c_lambda mu(E) for all Borel sets E in K, with c_lambda = rho^{1/kappa}, e^{-(1-lambda)a}, rho^{1/kappa} (homogeneity of degree 1/kappa - n, plus n for the volume). For lambda = 0: u = c_0, so s = u^kappa, a = -log u, S = u^kappa, and then c_lambda = ((1-lambda)u^kappa + lambda)^{1/kappa} = Q(lambda) (u^{1-lambda} for kappa = 0). Applied to E = K_M this is (13.11), and (13.10) follows. In (E_+) with p on the boundary j is only lower semicontinuous at p (for example j = |w|^2/(2w_2) for the disc |w - e_2| <= 1 and p = 0); the proofs use closedness of {j <= rho}, convexity along segments, and continuity in the interior of K only. sigma(M) > 0 for open M: the midpoint w_0 of p and a point of M is interior by (13.13), e(.) is continuous there, and the density is positive near w_0.

**D5. Theorem 13.4(c), (a), (b).** Let S = (nu_0, m, theta) have value w <= 1-b = mu(B_0). Identity (13.5) with beta = 1_{B_0} has a left side <= 0 and three terms >= 0 on the right (the third by h((1-r)x+rz) <= r). So m-almost every pair has mes(B_0 cap [x,z]) = delta|x-z|, hence is in N (Lemma 13.14). On the needle of omega the measure mu has the density Q'(lambda) sigma(d omega) d lambda and lambda_m has the density m~(d omega) d lambda. Below the level 1-delta we have mu = theta lambda_m <= lambda_m, above it mu >= lambda_m. Since Q' is continuous at 1-delta, both inequalities at this level give m~ = Q'(1-delta) sigma. This is the whole uniqueness; monotonicity of Q' is needed only for the existence (value 1-b). (a): a sufficient F gives, by Theorem 13.1 for its closure, a superposition of value <= 1-b on the closure; its m has full support N. (b): (I_gamma) for closed A is (13.1) on F_gamma; and a pair of N in F_gamma is a limit of (x_k,z_k) with z_k in [x_k,y_k], (x_k,y_k) in supp gamma; since the needle cannot be prolonged beyond z in K and K is closed, |y_k-x_k|/|z_k-x_k| -> 1, so (x_k,y_k) has the same limit.

**D6. Proposition 13.17.** With c = (1-delta)/2: k_1 - delta = (1+2delta-3delta^2)/4 = (1-delta)(1+3delta)/4 > 0, k_2 - k_1 = c(1-delta-c) = c^2. With y = sqrt(u): 1-(1-delta(1-y))^2 = delta(1-y)(2-delta(1-y)) = delta(1-y^2) + delta(1-delta)(1-y)^2, which is (13.19). The tuning uses only that (1-sqrt u)^2 is of order v_2^2 and v_1 of order v_2 for l = 1/2, and that (1-sqrt u)^2 stays positive for l -> 0.
Plan: C = N_0 + S_1 + S_2 + S_3 + F (disjoint; the S_i are closer than eta to G). First marginal: (mu - zeta) + q mu|N_0 + q sum mu|S_i + (q mu|F + zeta) = (1+q)mu|C. Second: (mu|C - zeta) + zeta + xi + (mu|G - xi) = mu. Masses in gamma_4: q mu(F) + q mu(N_0) = q mu(C) - q sum mu(S_i) = mu(G) - xi(G) > 0.
Segments: supp gamma_4 is contained in F x closure(G), so its pairs have x in F and satisfy (A) when they meet G. The segments of gamma_2 are limits of segments in the closed set C. (V jumps at x_2 = 0, but a point of C with x_2 > 0 has no point of G above it, so also the limits stay in C.) gamma_3 gives exactly x + t a_i, x in the closure of S_i.
(a) Value: (1-c)^2 v_1 + delta(c v_1 + c v_1 + v_2) = k_1 v_1 + delta v_2 = 1-b. The density beta_* = 1 on [cl,l)^2, 0 on (0,cl)^2, delta/(1-c) on the two remaining rectangles and delta on G_2 is admissible with the same integral, so 1-b is the smallest value: gamma gives exactly the sharp bound.
(b), quantitative: let beta = 1 on (0,l) x (cl,l) and delta on the rest of G. Then int beta dmu - w >= (k_2-k_1)v_1 = c^2 v_1. By (13.5) this is at most the integral of (average of beta - delta)^+ over m. The average exceeds delta only for the pairs (B_2) with z_2 > cl, and then by at most (1-delta)(1-c). So these pairs have the mass at least c^2 v_1/((1-delta)(1-c)) = c v_1/(2(1-c)) > 0. By symmetry the pairs (B_1) with z_1 > cl have at least this mass. Every segment of the first kind crosses every segment of the second kind. This is (b), without an argument by contradiction.
Linear programme on a 40 x 40 grid: maximum of int beta over G_1 (area 1) with all pieces 0.8125, 0.5200, 0.9700 for delta = 0.5, 0.2, 0.8, equal to k_1; with (B_2) only up to cl 0.8750, 0.6800, 0.9800, equal to k_2.

**D7. "The needles of localization" (supports issue 2; optional remark).** Let (mu,C) be a pair of 13.3 and let mu = int mu_I drho(I) be any decomposition into kappa-concave probability measures on segments or half-lines I in K with mu_I(C) = mu(C) = u for almost every I. Then almost every I contains the segment of a pair in N. Proof: A_0 satisfies (13.1) on C x K, so Theorem 1.1 on I gives mu_I(A_0) >= b; the integral is mu(A_0) = b, so mu_I(A_0) = b for almost every I. By Corollary 13.3 for (I, mu_I, C cap I) there is a superposition on I with value at most 1-b = mu_I(B_0). As in D5 its needles are in N, and m is not 0, because otherwise the value would be 1-u > 1-b. So in these pairs every localization of this kind, by bisection or by transport, uses the same needles.

**D8. Proposition 13.18.** On the needle of alpha we have |w|^2 = v(t) = |(1-t)s + t e^{i eta}|^2, a quadratic polynomial with v'(0) = 2s(cos eta - s) > 0 and v'' > 0. mu = (2 pi)^{-1} d(angle) d(|w|^2) gives the density v'(t)/(2 pi) in (alpha,t). The superposition with the constant weight v'(1-delta) has the value 1 - v(1-delta). Conversely {|w|^2 <= v(1-delta)} satisfies (13.1), because |x + t(T x - x)|^2 = (|x|/s)^2 v(t). So the infimum is v(1-delta) = |delta s + (1-delta)e^{i eta}|^2 exactly; a linear programme over radial densities gives 0.55133, 0.87690, 0.21242 for three parameter sets, equal to the formula.

## 5. The eight points of STATUS.md, and whether the text claims more than it proves

1. *Lemma 13.9(c).* Correct; uniformity in tau, atoms, mu(boundary of K) > 0: D1, D2.
2. *Constant 5 sqrt(eps).* Correct, far from the origin and for very short segments (D1; the bound is absolute, and short segments are treated separately in the proof of Theorem 13.1).
3. *Lemma 13.13.* Correct in all cases (D4).
4. *Theorem 13.4(b), from F_gamma to supp gamma.* Correct (D5). The point that is needed is Lemma 13.13(c): a needle has no prolongation in K.
5. *Proposition 13.17.* Correct (D6): marginals, zeta <= q mu|F, the list of segments, both cases at the end.
6. *Claims about proofs.* The careful sentences in 13.4(a), (d), (e), at the end of 1.6 and in Problem 12.1 ("about the information, not about the way in which a proof uses it"; "a proof that never mentions needles is not excluded") are correct and well placed. In particular it is right that Corollary 13.3 makes the existence of needles a consequence of the truth of (1.4). What goes too far is listed in issues 1, 3, 4 and 9. The wider meaning of "needle" is explained in 1.6 and 13.1 and signalled in the abstract by "possibly crossing"; the only unclear use is "needles of localization" for the elements of N (issue 2).
7. *Remark 13.16(b).* Correct for every x in C, x = 0 included (T(0) = 0). The inequality needs t_0 >= max{0, 1 - delta(1+s)} r and |x| >= s r only.
8. *Literature.* The sentences on [AHKM], [AS], [Tsu], [Tsu24] agree with the sources; the sentence on [Kel] says only what the title and [AHKM] say. The credit is fair: the duality is called well known, and novelty is claimed only for the dilation inequality.

**The question of the sheet.** Bobkov and Nazarov ask whether sharp dilation inequalities can be reached by transference plans. Section 13 does not answer this for n >= 2 beyond Theorem 1.7, and it says so. What it adds is exact: a criterion for families of segments, and three families of pairs in which every plan that suffices for closed sets A contains the extremal needles. Open remain a proof by a plan without a decomposition into needles, and which segments have to be added to those of the Knothe or the Brenier map.

**Novelty.** Three searches (sharp dilation inequality with transference plans, needles and duality; packing and covering by segments; equality cases for s-concave measures) found nothing beyond the works that the paper quotes. In particular I found no description of the equality cases of (1.4) for n >= 2; this is one more reason for issue 1.

**Not checked.** The parts of version 4 that did not change (Theorems 1.1 and 1.7 and Proposition 11.5 were used as they stand); the full text of [Kel]; the sheet, except for the sentence named in issue 4. ([BN, p. 57] was opened: the argument quoted in Lemma 13.12(a), upper semicontinuity of the density of a closed set on [x,y], is there.)

*Finished: 2026-12-29 17:13 PST.*
