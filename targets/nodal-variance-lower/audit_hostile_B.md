Curated by Paata Ivanisvili

# Hostile audit of `constructor_A2.md` (Theorems B and B′: explicit lower bounds for the variance of the nodal count)

Audit 21 December 2026, 23:15 PT – 22 December 2026, 01:22 PT (final version). Audited version: `constructor_A2.md`, md5 `6299a3b94f34f7e184f2835462605bd4` (23:30 PT, 21 December 2026). No `blind_*` file was read. Code: `code_audit_B/` (numerics only; no verdict depends on it).

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 4.1–4.5 (kernel, sup norm, one and two points, Kac–Rice bounds) | VALID |
| Lemmas 5.1–5.5 (no degenerate near-critical points; $N$ as a function of signs; private saddles) | VALID |
| Lemmas 6.1, 6.2 (Gaussian vectors with few linear constraints) | VALID |
| Lemmas 7.1, 7.2 (positive density of private saddles) | VALID |
| **Theorem B:** $\operatorname{Var}N(f_n)\ge c\,n/\log n$, $n\ge n_0$ | **VALID** |
| **Theorem B′:** $\operatorname{Var}N(R;F)\ge c\,R/\log R$, $R\ge R_0$ | **VALID** |
| Section 10 (why the method stops at order $n$) | heuristic, correctly marked "no claim" |
| Sections 12, 13 and the sheet text (Section 15) | VALID WITH FIXES (F1–F6 below, wording and credit only) |
| Novelty | new as far as I can tell (Section 5) |

I found no error in the proofs. The order is really $n/\log n$, and all constants can be fixed in the stated order.

## 1. Required fixes (all minor; no proof is affected)

**F1 (credit; Section 13 item (1), Section 15 "Credit").** The additive term at a saddle whose outer nodal arc returns to itself is not new. It is the mechanism of Nazarov–Sodin 2020, §12.6–12.8 ("good marked cycles", $N(\Gamma(\sigma))=N(\Gamma(\sigma^*))+\sum\eta_v$ with independent Bernoulli variables), and the factor $2$ for the pair $\pm p$ is their §14.3.3. New are: (a) such saddles are produced by a *local* construction, with a positive density among the near-critical saddles and without fixing the states of other saddles; (b) the conditioning on the exact values at all other saddles (Lemma 6.1) with the chaos argument (Lemma 6.2), which replaces independence and so allows about $n/\log n$ saddles instead of $n^{c\varepsilon}$. The wording in Section 6 below contains this.

**F2 (scope).** The sheet N096 asks goal (b) also "for every regular ensemble of [NS20]". Theorem B treats the spherical harmonics only. So: "for the spherical harmonics goal (b) holds with every $\sigma<1$; general regular ensembles are not treated".

**F3 (Section 12).** "any exponent larger than $1$" is open: replace by "any exponent $\sigma\ge1$" ($\sigma=1$ is not reached either).

**F4 (Section 15).** "The constants are not effective" is itself a claim that was not examined. Replace by "No values of the constants are given."

**F5 (Section 15, proof in brief).** (a) "according to the sign of $\alpha f_1(p)+\delta f_2(p)$" → "according to the sign of the critical value, which is $\alpha f_1(p)+\delta f_2(p)$ up to a negligible error". (b) "The method cannot give more than order $n$" is the heuristic of Section 10: replace by "The method seems to be limited to the order $n$". (c) "$O(\delta^2n^4\log n/n)$" → "$O(\delta^2n^3\log n)$".

**F6 (consistency of the sheets).** When Theorem B is recorded, these sentences become false or misleading and have to be changed:
- N096: headline "Our progress"; "*Analogue of (b)* … at level $0$ only the unquantified $\sigma$ of [NS20] is available"; "Open: … any unconditional quantitative lower bound (goal (b))"; title of the Remark "(… no new unconditional lower bound)"; "It is open, so goal (b) is not reached; the best unconditional lower bound is still that of [NS20]".
- N088: "only $n^\sigma\lesssim\operatorname{Var}N(f_n)\lesssim n^{4-2/15}$ … In this collection the upper bound is improved"; "No unconditional progress; a conditional remark follows".
- N225: "At the nodal level only $\operatorname{Var}\ge cR^\eta$ … is known"; "before our work, the order … between $R^\eta$ and $R^{7/2}$; our result lowers the upper bound"; "What remains: … the nodal level is unclear".
- N094: "$\operatorname{Var}N(f_L)\ge L^\sigma$ with a small unquantified $\sigma>0$ for … spherical harmonics".

*Cosmetic, no action needed.* $\|\cdot\|_{C^k}$ is a supremum of components, so $|\nabla v|\le\sqrt2\,\mathsf M$ and in Lemma 5.2(iii) $|\partial G(0)|\le\sqrt2\,\varepsilon'$ instead of $\varepsilon'$. The stated bounds stay true: $|y_s|\le1.45\,\varepsilon'/m$ and $|G(y_s)-G(0)|\le5\varepsilon'^2/m$.

## 2. What was checked, by attack point

**2.1 Splitting, and which saddles can change the topology.** $f=\alpha f_1+\delta f_2$ with $\alpha^2+\delta^2=1$ is an exact equality in law, and $\operatorname{Var}N\ge\mathbb E\operatorname{Var}(N|f_1)$.
- *Range of $|f_1(p)|$.* If $F_s=\alpha f_1+s\delta f_2$ has a singular zero $x$ for some $s\in[0,1]$, then $|f_1(x)|,|\nabla f_1(x)|\le2\varepsilon'$, $\varepsilon'=\delta A\sqrt{\log n}$. As $x$ is not $h$-degenerate, the fixed point argument gives a critical point $p$ of $f_1$ with $d(x,p)\le4\varepsilon'/(\Lambda h)$ and $|f_1(p)|\le3\varepsilon'$. I redid the estimates: Lipschitz constant $\le C\mathsf M\varepsilon'm^{-2}\le C\varepsilon'h^{-2}\to0$, because $\varepsilon'\approx n^{-1}(\log n)^{-1/2}$ and $h^2=n^{-2/3+2\kappa}$.
- *Saddles close together.* Two points of $T$ at distance $<10h$ do not exist on the good event. The good event fails with probability $\le C\Lambda^5n^2h^7=C\Lambda^5n^{-1/3+7\kappa}\le n^{-1/4}$: near an $h$-degenerate point the bounds of order $h^3$, $h^2$, $h$ for $f_1$, $\nabla f_1$, $M_{f_1}$ (probability of order $h^9$ at one point) persist in a disc of radius $h$. Checked, including the powers of $\Lambda$. Pairs at distance between $10h$ and $1$ are counted with the density $\varrho^{-5}$ of Lemma 4.4, which gives $C\varepsilon_1^2n^2h^{-3}\le n^{1-3\kappa}$. This is the only place where $h\gg n^{-1/3}$ is needed; $h\ll n^{-2/7}$ is needed for the good event. The window is not empty.
- *Extrema.* A maximum or minimum of $f_1$ with $|f_1|\le\varepsilon_1$ would be $h$-degenerate, since the trace of the Hessian is $-f_1$. So no component is born or dies at an extremum. This agrees with the area bound for nodal domains.
- *Antipodal pairs.* $T=-T$, $c_{-p}=\sigma c_p$, and all two-point estimates are in terms of $\bar d$. So $p$ and $-p$ are never treated as independent.
- *Lemma 4.4.* I rederived the formula for $A_3$ (error of the trapezoidal rule), $\det\Sigma=\varrho^{10}D_n/144$, the independence for $\varrho>0$ (continuation to $\zeta=\frac\pi2+it$) and for $\varrho=0$, and the bound $|w|\le25$ for $\varrho\ge\varepsilon^{1/3}$.

**2.2 "$N$ is a function of the signs", and additivity.**
- Outside the discs $\{F_s=0\}$ stays regular and transversal to the circles $\partial D_p$ for all $s\in[0,1]$. So the outer arcs are isotopic to those of $f_1$, and their pairing does not depend on $f_2$. Inside $D_p$ the Hessian of $F_s$ is indefinite, so there are no closed curves, and the two arcs are determined by the sign of the critical value. The identity $N(F_s)=\Psi_u(\text{signs})$ is exact, not only true with high probability.
- *Can the loop at a private saddle meet another near-critical saddle?* No. The arc $a_p$ is an arc of the zero set outside *all* discs $D_q$, $q\in T$. If the loop passes through some $D_q$, then it is cut there and $p$ is not private by this loop. The two other ends $k,l$ of $D_p$ may be joined to other discs, to $D_{-p}$, or to each other. Lemma 5.4 covers all these cases, because the surgery (delete $D_p$ and $a_p$, insert the edge $\{k,l\}$) is local in the graph and can be done for all $p\in I\cup(-I)$ simultaneously.
- *Parity.* The ends joined by $a_p$ have different parity, so they are neighbours, and exactly one of the two resolutions closes the loop. $\beta_{-p}=\sigma\beta_p$ is right for even and odd $n$. For even $n$ no component is symmetric and $N$ is even; for odd $n$ exactly one component is symmetric and $N$ is odd. So $N$ changes by even numbers, in agreement with the factor $2$ in Lemma 5.4.
- *Test on real spherical harmonics* (Section 3): the formula was compared with an independent count in 155 cases, without a single deviation.

**2.3 The Gaussian lemmas.**
- *Lemma 6.1.* $S\ge\frac12(1-Q)$ with $Q$ the projection onto $P_IB$; $(B+\mathbb R^J)^\perp=(P_IB)^\perp\cap\mathbb R^I$; $\operatorname{tr}Q\le\dim B\le4\mathcal E$. Correct, also when $\Gamma_{JJ}$ is singular. This case occurs: for $\#T_+>2n+1$ the values $f_2(p)$ are linearly dependent. For the chosen $\delta$ we have $\#T_+\approx n/\sqrt{\log n}<2n+1$.
- *Lemma 6.2.* The terms with $j\notin I^*$ and small $v_j$ are harmless, because $\sum_{i\ne j}Q_{ij}^2=Q_{jj}v_j$. The restriction to chaoses of order $\ge2$ is necessary: the first chaos can be cancelled by one linear constraint (one constraint $\sum G_i=0$, $b_i=0$, equal signs give exactly the constant $\frac14-\frac1{2\pi}$ per variable; the code confirms it).
- *Randomness of order $1$.* For $p\in\mathcal I$, $|\theta_p|\le1$; $|Y_p|\le2$ with probability $\ge\frac34$; $\operatorname{Var}G_p\ge\frac12$ except for at most $2\operatorname{tr}Q$ points. So a positive proportion of the private signs stays undecided with probabilities bounded away from $0$ and $1$. The constant $c_2(3\sqrt2)=\Phi(6)\Phi(-6)-\phi(6)^2\approx10^{-9}$ is tiny but absolute.
- *Dependence on $c_1$.* $\mathbb E\mathcal E\le Cc_1^2n/L$ against $\mathbb E\#\mathcal I\ge2c_4c_1n/L$; $c_2,c_4,C_5,C_7$ do not depend on $c_1$. Correct.

**2.4 Density of private saddles.** The model $\cos y_2-\cos y_1$ perturbed by a finite sum of plane waves of the same frequency; the interpolation argument by different double exponential rates; the arc $a_0$; the stability in $C^3$; the Kac–Rice formula with marks; the support theorem for the regression field; the second moment by Lemma 4.5(b): all correct. The bound is uniform in $n$, because the regression field converges in law in $C^3(\{|y|\le10\})$, uniformly for $|s|\le\delta$. The loss on the bad event is at most $C\delta n^2\,n^{-1/8}$.

**2.5 The last step.** $\operatorname{Var}N\ge\frac32c_2c_4c_1\frac nL-\frac12C_5C_7c_1^2\frac nL-Cn^{1-3\kappa}-Cn^{2/3}$; all errors are $o(n/L)$. So the result is $n/\log n$ and not smaller. For $n=1$, $N=1$; for $n=2$, $N=2$ almost surely; the theorem is for $n\ge n_0$. The upper bound $C_\gamma n^{10/3+\gamma}$ and the numerical value $\approx0.12n^2$ are far above.

**2.6 The plane wave.** Rechecked: conditions (c), (d); $\det\operatorname{Cov}(F,\partial_1F,\partial_1^2F)=\frac1{16}$; cases 1 and 2 of Lemma 9.1, total failure probability $O((\log R)^{-1/2})$; transversality to $\partial B_R$ for all $s$; paths that end on $\partial B_R$ do not disturb the counting argument; Faber–Krahn bound $CR^2$ for the number of closed curves; the loss $C\delta R^2L^{-1/4}$ on the bad event. Correct.

## 3. Numerical tests (`code_audit_B/`)

| File | Test | Result |
|---|---|---|
| `signs_topology.py` (with `sph.py`, `charts.py`) | For random $f_1$: near-critical saddles $T$, tracing of all outer arcs, private saddles. For independent $f_2$: $N(\alpha f_1+\delta f_2)$ counted independently (all critical points, Morse theory, two Euler checks) against $c_u$ + number of cycles for the signs of the critical values | $n=24,25,40,61$: 155 comparisons with up to 8 changed signs, 155 agreements (7 further cases were not used, because a saddle outside the chosen range $|f_1(p)|\le3.5\,\delta$ or $4.5\,\delta$ had changed its sign). Lemma 5.4 tested for all (or 2048) symmetric sign vectors for each $f_1$: always additive. Rules for the parity of the ends and for $\beta_{-p}$: always satisfied |
| `two_point.py` | Lemma 4.4 with 40 digits | $\det\Sigma\ge6.6\cdot10^{-7}\min(\varrho,1)^{10}$ for the plane wave and for $n\ge30$ ($2.0\cdot10^{-7}$ for $n=3$); $\max|K|=0.765$ for $\bar d\ge1$; the conditional moments (4.2) are bounded for $\varrho\ge\varepsilon^{1/3}$ (largest for $s'=-s$, as expected) |
| `gauss_lemmas.py` | Lemmas 6.1, 6.2 on matrices $P_n(p\cdot q)$ and random projections | $S-\frac12(1-Q)\ge0$ up to rounding, $\operatorname{tr}Q\le0.2\cdot4\mathcal E$; the smallest variances over the signs are always above the sum of the parts of order $\ge2$ |
| `density.py` | $\#T_+$ and $\mathcal E$ as functions of $\varepsilon$ and $n$ | $\#T_+\approx0.42\,\varepsilon n^2$; $\mathcal E\approx\#T_+(\#T_+-1)/(2n+1)\approx0.09\,\varepsilon^2n^3$, as in Step 3; the same constants for $n=20,40,80$; pairs at distance $<1$ contribute at most a few per cent |
| `small_n.py` | distribution of $N$ for small $n$ | $N=1$ for $n=1$, $N=2$ for $n=2$; the parity of $N$ is that of $n$; $\operatorname{Var}N/n^2=0.10,0.08,0.11,0.12,0.13,0.12$ for $n=3,4,5,6,8,11$ |

In these samples about three quarters of the near-critical saddles are private. So $c_4$ is not small in reality. All outputs are in `code_audit_B/outputs.txt`.

## 4. Comparison with Nazarov–Sodin 2020

I read §§3, 6–9, 12–14 of arXiv:2006.07730. *Theirs:* the resampling $\sqrt{1-\alpha_0^2}f+\alpha_0g$; Lemma 13 (no degenerate Hessian at near-critical points; here Lemma 5.1); Lemma 12 (topology determined by signs; here Lemmas 5.2, 5.3); Lemma 15 (two-point function, at short distances with an unspecified exponent $\Theta$; here Lemma 4.4, with the exact order $\varrho^{-5}$ of the density); good cycles and additive Bernoulli terms (§12). They take $\alpha_0=L^{-2+\varepsilon}$, so that the near-critical set is $L^{1-C\varepsilon}$-separated and has about $L^{c\varepsilon}$ points; then the values $g(p)$ are replaced by independent variables. This gives $L^\sigma$ with a small $\sigma$. *Here:* $\delta=c_1/(n\log n)$, about $n/\sqrt{\log n}$ near-critical saddles, no independence; Lemmas 6.1 and 6.2 use only $\sum K(p,q)^2$. The description in Section 13 of the constructor's file is accurate except for F1. The quotation "$cR^\eta$ … not quantified but is small" from Beliaev–McAuley–Muirhead 2025, §1, is verbatim.

## 5. Novelty

*Searches (21–22 December 2026).* arXiv listings for 17 combinations of words (nodal domains / components, variance, fluctuations, Bogomolny–Schmit, excursion sets, random plane wave, spherical harmonics); recent arXiv papers of eleven authors of the field; works citing Nazarov–Sodin 2020 (14), Beliaev–McAuley–Muirhead 2022 (17) and 2025 (3), Priya (7), Nazarov–Sodin 2009 (234; the 45 most recent ones by title); the full texts of McAuley arXiv:2601.04002, Beliaev–Hegde arXiv:2606.15630, Gass–Peccati–Stecconi arXiv:2606.07842, Gass et al. arXiv:2512.17076, Muirhead–Wigman arXiv:2604.22567, Hegde arXiv:2612.12353; four web searches. No explicit exponent for the variance of the number of nodal components at level $0$ was found, neither for spherical harmonics nor for the random plane wave. McAuley (January 2026) still describes the known bound as "a polynomial lower bound on the variance (with a small exponent)".

*Verdict:* Theorems B and B′ are new as far as I can tell. The result is not trivial: the known general bounds give only $n^\sigma$. The first half of the proof is the strategy of Nazarov and Sodin; the second half (F1 (a), (b)) is new.

## 6. Wording that I accept

**N096, headline:** "partial: $c\,n/\log n\le\operatorname{Var}N(f_n)\le C_\gamma n^{10/3+\gamma}$ for every $\gamma>0$ and all large $n$ (earlier $n^\sigma$ with an unquantified small $\sigma>0$, and $n^{4-2/15}$)".

**N096, theorem:**

```latex
\textbf{Theorem (lower bound).} There are $c>0$ and $n_0$ such that $\operatorname{Var}N(f_n)\ge c\,n/\log n$ for all $n\ge n_0$. The same
holds for the number of nodal domains. So for the spherical harmonics goal (b) holds with every $\sigma<1$. (General regular ensembles are not
treated, and no values of $c$ and $n_0$ are given.)

\noindent\emph{Open:} the conjectured order $n^{2+o(1)}$, and any lower bound $n^\sigma$ with $\sigma\ge1$.

\noindent\emph{Proof in brief.} Write $f_n=\alpha f_1+\delta f_2$ with independent copies $f_1,f_2$ of $f_n$, $\alpha^2+\delta^2=1$ and
$\delta=c_1/(n\log n)$. Given $f_1$, with high probability the topology of the nodal set can change only at saddles $p$ of $f_1$ with
$|f_1(p)|\le C\delta\sqrt{\log n}$, and there it is determined by the sign of the critical value, which is $\alpha f_1(p)+\delta f_2(p)$ up to a
negligible error. By a local construction and the Kac--Rice formula there are on average at least $c\,\delta n^2$ saddles with
$|f_1(p)|\le\delta$ at which one of the two resolutions cuts off a small loop; the signs at these saddles enter $N(f_n)$ additively. Condition on
the values of $f_2$ at all other near-critical saddles. The correlations $P_n(p\cdot q)$ of the values at the near-critical saddles have a sum of
squares with mean $O(\delta^2n^3\log n)=O(c_1\cdot\delta n^2)$. So, by linear algebra, the conditioning costs only a small multiple of
$\delta n^2$ degrees of freedom if $c_1$ is small, and the part of the additive signs in the Wiener chaoses of order at least $2$ still has a
conditional variance of order $\delta n^2=c_1n/\log n$. Nothing about the large components is used. The method seems to be limited to the order
$n$, the dimension of the space of spherical harmonics of degree $n$.

\noindent\emph{Credit.} The resampling, the reduction to the signs at near-critical saddles, and the additive term at a saddle where a nodal arc
returns to itself are due to Nazarov and Sodin \cite{NS20}, who obtain $n^\sigma$ with an unquantified $\sigma>0$. New as far as we can tell: the
local construction, which gives a positive proportion of such saddles, and the conditioning argument, which needs no separation or independence
of the saddles.
```

**N088:** in Section 2 "In this collection the bounds are improved to $c\,n/\log n\le\operatorname{Var}N(f_n)\le C_\gamma n^{10/3+\gamma}$ for every $\gamma>0$ (problems N087 and N096)"; in Section 3 "No progress on (a) and (b) themselves; for two-sided bounds of $\operatorname{Var}N(f_n)$ see problem N096. A conditional remark follows." The label of the sheet does not change: neither (a) nor its weaker form is reached.

**N225, Q2:** "*Lower bound at the nodal level.* For the random plane wave there are $c>0$ and $R_0$ such that $\operatorname{Var}N(R;F)\ge c\,R/\log R$ for all $R\ge R_0$. (Before: $R^\eta$ with an unquantified small $\eta>0$, proved by Nazarov and Sodin for ensembles on the sphere; the extension of their proof to discs is expected in \cite[\S1]{BMM25}.) The proof is that of the lower bound on the sheet N096; two additional conditions control the saddles near the boundary of the disc and the tangencies of the nodal set to it. The order of the variance stays open: it lies between $R/\log R$ and $R^{10/3+\gamma}$."

**N094:** after the sentence on Nazarov–Sodin 2020 add "(for spherical harmonics improved in this collection to $c\,n/\log n$, problem N096)".

*Not accepted:* any formulation that suggests progress on the exponent $2$ or on the constant $b$, "optimal", or "for every regular ensemble".

## 7. Remark (not needed)

For a regular ensemble with $|k_L(d)|\lesssim(1+d)^{-\gamma}$ and a non-degenerate local limit for which private saddles exist, the same proof should work with $\delta$ determined by $\varepsilon_1^2\iint K_L^2\ll\delta L^2$. For $0<\gamma<\frac47$ this suggests the lower bound $L^{2\gamma}/\log L$; for larger $\gamma$ the good event ($\delta\ll h^3$, $h\ll L^{-2/7}$) does not allow more than about $L^{8/7}$. This is not checked and should not be put on the sheet.
