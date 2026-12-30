Curated by Paata Ivanisvili

# N149, third paper ("one critical point of any order"): second independent hostile audit of the paper

Paper: `paper/simon-one-critical-point/main.tex`, md5 17a60f4e9055729e758b1bad5843afb2 (29 pages, DRAFT).
Auditor 2 (order of work: Lemma 2.6, Propositions 11.1 and 11.2, Lemma 2.3, then the main theorems, then introduction, abstract, credits). The report of auditor 1 and the audit and blind files of the target were not read. Numbers of formulas are those of the PDF. Programs: `EX/n149_code_audit2/`.

## 0. Verdict

**ACCEPT WITH FIXES. No fatal and no major issue; 3 minor and 7 cosmetic ones, and 1 optional improvement. No theorem, lemma or proof has to be changed.**

- Theorems 1.1, 1.2, 1.4, 1.5, Corollary 1.3 and Propositions 11.1, 11.2 are proved. I recomputed every step by hand; no step fails.
- The two propositions with the fewest previous checks (11.1, 11.2) and the two proofs written new for the paper (Lemma 2.3 Step 2, Lemma 2.6) are correct as they stand.
- One claim is stated more strongly than it is proved: abstract, Section 1.4 and the paragraph after Proposition 8.4 say that the scaling limit on the line *is* a conserved energy of the KdV equation; the paper proves only E >= c * (scattering expression). The claim is true. A complete proof with the exact constant is given as fix 1. No theorem depends on it.
- The other minor points are credits (fix 2) and a missing sentence on a withdrawn preprint (fix 3).
- All quoted theorems that I could open (16 sources and the companion papers I, II) are quoted correctly.
- All replacement texts below were inserted into a copy of `main.tex` outside the repository and compiled (three runs, 30 pages, no errors, warnings, overfull or underfull boxes). The same texts as a tested patch: `n149_code_audit2/fixes_1_to_11.diff`.

## 1. Table: place - what was checked - result

| Place | What was checked | Result |
|---|---|---|
| Lemma 2.6 | K^2-2 on the odd sites against (2.17); recursions (2.19) and elimination of R_n; w_n and K w = (zeta+1/zeta) w; limits at both ends; ground state w_n > 0 at zeta = 1 and K <= 2; J_x-J_0 of finite rank; expansion (2.18) | correct; numerically a_x = a pointwise to 1e-14 and H_A(Gamma(alpha)) = H_W(alpha)/2 to 12 digits |
| Prop. 11.1, Step 1 | group argument; index 1 or 2 of 2G; one and two points; Delta, 2Delta not 0 | correct for non-empty Omega (issue 4) |
| Prop. 11.1, Step 2 | normal form (which terms of order eps, eps^2, eps^3 survive, parity, dependence on lambda), size of the cross terms, sums by parts, list of resonant triples, case 3Delta = 0, sign of beta | correct; amplitude confirmed for 4 pairs of points, among them 3Delta = 0 |
| Prop. 11.1, Step 3 | exponents eps^5 against eps^{2m+1}, m >= 3; summability; use of Lemma 2.2 | correct |
| Prop. 11.2, Step 1 | U_n and its range; identity for -<Ju,u>-2\|u\|^2; test function g(1+tau U), all error terms; constant delta; choice C_1, then eta; number of test functions; min-max; F_A near -2 | correct; bulk edge shift = eta^2 mu^2/32 and number of eigenvalues proportional to Lambda eta mu confirmed |
| Prop. 11.2, Step 2 | b divisible by (z-1)^{2k}; exponents for eta = mu^2, Lambda = mu^{-11}, k >= 3 | correct |
| Lemma 2.3, Step 1 | recursion for v_n, v_n(0), (1-z^2)a, Wronskian, zeros of a and eigenvalues in both directions | correct |
| Lemma 2.3, Step 2 | determinant = Pi y_{-R-1}; error O(\|z\|^{2R+2}); traces for fixed k and bound C k rho^k | correct |
| Lemma 2.3, Step 3 | W_0 = c_A; W dz/z = A sqrt(E^2-4) dE, branch, orientation; semicircle integral; relation to Phi | correct |
| Lemma 2.3, Step 4 | Blaschke factors, gamma_0, gamma_j, singularities at +-1, K' = W/zeta, K = F_A for both signs | correct; both sides of (2.13) agree to 1e-13 (5 weights, 2 eigenvalues) |
| Lemmas 2.1, 2.2 | Schur recursion, invariance under phases, Taylor remainder, weak semicontinuity, boundary terms | correct |
| (2.8), (2.9) | against NPVY v3: Definition 1.1, (10), (11), Theorem 1.4, Corollary 2.3 | quoted correctly |
| Lemma 2.5, (2.16) | localization, constants uniform in n; comparison of weights; Denisov's theorem; H_2 re-derived from Lemma 2.6 | correct |
| Theorem 3.1 | (V1)-(V6); existence and finiteness of the cells; (3.4)-(3.8); use of homogeneity; (R) is applied only to v_j in H^M_c; compactness | correct (own derivation in 3.1) |
| Lemma 4.1 | cancellation for odd alternating sums, count (C/t)^{j-1}/(j-1)!, range of l, uniformity in s | correct (second proof in 3.2); r <= 4, N <= 3 tested |
| Lemma 4.2 | (a) Poisson summation, comparison of the two expansions, t-dependent zeta; (b) polarization with antilinear places, both resonance sets of type (R), test functions chi(delta x)e^{-i xi x} | correct |
| Lemma 4.3 | reduction on Pi, all exponents after each step | correct |
| Lemma 4.4, Cor. 4.5 | s-polynomial argument, orders 2m+2-2j, weight 2m+2, at most m+1-j <= m-1 derivatives, extension to H^m_c | correct |
| Lemma 4.6 | gauge transformation, Euler limit, region R_X, tail with r = m+1, Fatou | correct; limit confirmed for N = 1, 2, 3 and m = 1, 2 (the waves decouple) |
| Section 5 | (5.1)-(5.3), (S1), (S2), Lemma 5.1 (weak-* limits of boundary values, analytic = antianalytic, two values of xi) | correct |
| after Prop. 5.2 | densities for m = 1, 2 re-derived from the Riccati recursion | correct |
| Section 6 | table of parameters for m = 1 too; closedness under resonances; (6.2)-(6.8); choice of i_0 and exponents with sum 1; order of constants: delta_*, then delta_0, then delta | correct; the constants in front of delta_0 N do not depend on delta_0 |
| Section 7 | well-defined integral, Rakhmanov, truncation, boundary entries | correct |
| Lemma 8.1 | Step 1 exponents; W_A = 2^{2m+1}(1-cos 2 theta)^{2m+1}; G_e, G_o, (8.3); Euler-Lagrange argument; prescribed derivatives; Step 4 | correct; H_A(x^t)/t^{4m+3} converges for m = 1, 2 |
| Lemma 8.2 | reflection x_j -> (-1)^j x_j; V_+ = -u_+/2 from the three coefficients; Euler limit; trial function; F_A(2+r) | correct |
| (W1)-(W3), Lemma 8.3 | Wronskians, Im m_+-, arg g; variational bounds with IMS localization; Herglotz representation of log g; ratio K_2/K_1; Riccati system for s_i, r_i | correct |
| Prop. 8.4 and the text after it | (R) from Lemmas 8.2, 8.3 | proposition correct; text: issue 1 |
| Section 9 | comparison of weights, Wiener's lemma, boundary entries; (9.1), W_A for Corollary 1.3 | correct |
| Section 10 | (10.2); amplitudes A_n, B_n; removal of (-1)^n terms; data at the right end; gauge; constant 4^{2k}/pi; (10.5) for k >= 2; construction of J | correct; the gauge phase and the constant confirmed numerically (k = 2) |
| Remark 11.3 | Hoelder step, scaling of the parameter | consistent; the text says clearly that only the idea is described |
| Section 1, abstract | every sentence against the theorems | issues 1-3, 5, 6 |
| Section 1.4, preprint 2605.06722v1 | Prop. 8.4 there, its proof, Thms 8.5, 8.6, 9.1; the two counterexamples | description correct, counterexamples correct (issue 5: choose k >= 3) |
| Credits | Lukic 2013, 2016; Simon-Zlatos Thms 1.3, 1.4; Golinskii-Zlatos Thm 1.4; Breuer-Simon-Zeitouni Thm 7.1; Yan 2018 Thm 4, Lemma 5; Yan 2026; Du Thm 4.52; Denisov-Kupin Thm 2.3; Kupin 2005 Thm 3, Cor. 4, Sect. 6.2; Kupin 2004 Thm 0.1; Laptev-Naboko-Safronov Thm 1.2; NPVY Cor. 3.3, 3.4, Thm 6.4, Sect. 6.3, Lemma 6.8; Laurens (2.7); papers I (Thms 1, 6, Props 7.2, 7.3, Lemma 4.3), II (Thms 1, 2, 5, 6, Prop. 4.1) | all correct; the remark on Kupin's further series is right (his Cor. 4 asks only for convergence, which follows by summation by parts) |
| References, labels | all \ref, \eqref, \cite; journal data of 16 entries against Crossref | correct |

Not opened: Simon's two books, Denisov 2004, Molchanov-Novitskii-Vainberg 2001 (quoted correctly as far as other papers report them); Koch-Tataru 2018 only the introduction.

## 2. Issues

### Issue 1 (minor): the limit on the line "is" a conserved KdV energy - asserted, not proved
Places: abstract ("The scaling limits of the functionals are conserved energies of ... the Korteweg-de Vries equation"), Section 1.4 "Energies of integrable equations", and the paragraph after the proof of Theorem 1.5(b) (line 1051: "Proposition 8.4 is a statement about conserved energies of the Korteweg-de Vries equation. Indeed, ... the right side of Lemma 8.2 is such an energy ... we do not use this").
Lemma 8.2 gives only E(u) >= c * (right side). So Proposition 8.4 says something about the conserved energy only if E is also at most a multiple of it, and this is not shown. (On the circle there is no such gap, because (4.8) is an equality.) The statement is true with equality. Replace the paragraph at line 1051 by the following remark; abstract and Section 1.4 can then stay as they are.

```latex
\begin{remark}\label{rem:kdv}
The limit energy \eqref{eq:ElimitR} is a sum of two conserved energies of the Korteweg--de Vries equation. For $u\in C_c^\infty(\R;\R^2)$ let $V_\pm=-\frac12u_\pm$, and let $-\vk_i(V_\pm)^2$ be the negative eigenvalues of $-\frac{d^2}{dx^2}+V_\pm$. Then $E(u)=K(u)$ with
\begin{equation}\label{eq:kdvid}
K(u):=2^{8m+4}\sum_\pm\Bigl(\frac1\pi\int_0^\infty k^{4m+2}\log|a(k;V_\pm)|^2\,dk+\frac2{4m+3}\sum_i\vk_i(V_\pm)^{4m+3}\Bigr).
\end{equation}
By the trace formulas of Zakharov and Faddeev, see \cite[(1.5), (2.7)]{La}, the sum over $\pm$ in \eqref{eq:kdvid} is $2^{-4m-2}\sum_\pm E_{2m+1}(V_\pm)$, where $E_n(V)=\int\bigl(\frac12(V^{(n-1)})^2+\cdots\bigr)dx$ are the polynomial conserved energies of the equation $V_t=6VV_x-V_{xxx}$ in the notation of \cite{La}.

We prove that $E=K$. Both functionals are integrals of polynomials in the derivatives of $u$ all of whose monomials have degree at least $2$. Let $g,h\in C_c^\infty(\R;\R)$ and $u=\cM(g,h)$ as in \eqref{eq:miura}. So $V_+=g^2-g'$ and $V_-=h^2+h'$. The operators
\[
-\tfrac{d^2}{dx^2}+V_+=\bigl(\tfrac d{dx}+g\bigr)^*\bigl(\tfrac d{dx}+g\bigr),\qquad-\tfrac{d^2}{dx^2}+V_-=\bigl(\tfrac d{dx}-h\bigr)^*\bigl(\tfrac d{dx}-h\bigr)
\]
are nonnegative, so there are no eigenvalues in $K(u)$. Let $\alpha^t$ be as in Step~2 of the proof of Lemma~\ref{lem:ordersR}, and $x^t=\Gamma(\alpha^t)$. By Lemma~\ref{lem:ger} $\fra_{x^t}=\fra$ on the circle. For $k>0$ and $t\to0$ we have $|\fra_{x^t}(\pm e^{-2itk})|\to|a(k;V_\pm)|$ by Steps~1 and 2 of the proof of Lemma~\ref{lem:scatterR} (they remain valid if $u$ in \eqref{eq:packetR} depends smoothly on $t\in[0,t_0]$). Step~1 of the proof of Lemma~\ref{lem:scatter}, with $N=2$ and $\theta_0=0$, gives the limits $|a(-2k;g)|$ and $|a(-2k;h)|$ of the same numbers. Since $g$ and $h$ are real, complex conjugation of \eqref{eq:ZS} shows that $|a(\xi;g)|$ and $|a(\xi;h)|$ are even in $\xi$. Hence $|a(k;V_+)|=|a(2k;g)|$ and $|a(k;V_-)|=|a(2k;h)|$. By Lemma~\ref{lem:ger}, by Step~1 of the proof of Lemma~\ref{lem:ordersR} (now with $w=D$ and $E$ in place of $E_0$) and by Lemma~\ref{lem:scatter} for $N=2$, $\theta_0=0$ and $2m+1$ in place of $m$, where $w_0=2^{2m+1}$,
\[
E(u)=\lim_{t\to0}\frac{H_{W_A}(\alpha^t)}{2\,t^{4m+3}}=\frac{2^{2m+1}}2\cdot\frac{2^{2m+1}}{2\pi}\int_\R\xi^{4m+2}\bigl(\log|a(\xi;g)|^2+\log|a(\xi;h)|^2\bigr)d\xi=K(u);
\]
in the last step put $\xi=\pm2k$. So $E-K$ vanishes on the image of $\cM$. Step~3 of the proof of Lemma~\ref{lem:ordersR} uses only that $E_0$ is an integral of a polynomial of this kind and vanishes on the image of $\cM$. So it shows that $E-K=0$.

By \eqref{eq:kdvid}, Proposition~\ref{prop:coerciveR} says that $E_{2m+1}(V)\ge c\int(|V^{(2m)}|^2+|V|^{2m+2})\,dx$ for all real $V\in H^{2m}(\R)$. For $m=1$ we have $E(u)=32\sum_\pm\int(V_\pm''^2+10V_\pm V_\pm'^2+5V_\pm^4)\,dx$. Here the second term has no sign; for this case Proposition~\ref{prop:coerciveR} was proved by another method in \cite[Lemma~4.3]{I}.
\end{remark}
```
Checks: `d_limit_line.py` (m = 1: limit 351.2426 predicted, 350.26 at t = 0.025 with error O(t^2); m = 2 consistent), `f_kdv_identity.py` (both sides of the identity for three potentials with 0, 2 and 3 eigenvalues: 6 digits).

### Issue 2 (minor, credit): the third wave was predicted by Lukic
Section 1.4, "Several critical points" (line 166). Lukic writes at the end of Section 1 of [Lu13] that for sums of slowly decaying waves the set of possible exceptional points grows with p and can contain points that are not critical, and that then (1.2) of his paper "would be false" for large m_k. This is the mechanism of Proposition 11.1; companion paper I gives this credit, the present paper does not. Replace the last sentence of the paragraph by

```latex
Our Proposition~\ref{prop:polygon} has the same mechanism as the example of Yan \cite{Yan26}: two waves produce a third one. That slowly decaying waves at the critical points can create new exceptional points of the measure, outside the set of the critical points, was pointed out by Lukic; for this reason he wrote at the end of \cite[Section~1]{Lu13} that he was not confident that his modified conjecture is true.
```

### Issue 3 (minor, literature): a withdrawn claim should be mentioned
Section 1.4 discusses two preprints of D. Piao in detail and says "So we do not know a complete proof of => in the literature for any m >= 3". A third, earlier preprint of the same author, arXiv:2601.12332 (January 2026), claimed the modified conjecture for all critical points and multiplicities, which would contain Theorem 1.1. It was withdrawn (version 2, 25 January 2026, comment "The proofs of Theorem 3.9 and Lemma 4.1 are incorrect"). A reader who searches will find it first. Add at the end of the paragraph (line 164):

```latex
(An earlier preprint of the same author, arXiv:2601.12332, which claimed the modified conjecture of \cite{Lu13} for all critical points and all multiplicities, was withdrawn by him. By \cite{Yan26} and Proposition~\ref{prop:polygon} this claim is false in general.)
```

### Issue 4 (cosmetic): Omega must not be empty
Section 11.1, line 1170. For Omega empty we have W = 1, b = 1, and Proposition 11.1 would contradict the theorem of Szego and Verblunsky; Step 1 also needs a point of Omega. Write

```latex
We regard one point and two opposite points as regular polygons. For $m\ge3$ let $\Omega\subset\R/2\pi\Z$ be finite and not empty, and let
```

### Issue 5 (cosmetic): choose k >= 3 in the counterexample to (1.8)
Lines 160-164. The paper says that Proposition 8.4 of [Pi] excludes "certain terms with k = 2", and then gives M_n for every k. For k = 2 the reader has to check that M_n is not excluded (it is not: the excluded block has 2m-2 differences, M_n has m-1). It is simpler to avoid k = 2. Replace "Let $\alpha_n=a\,e^{ian}$ with $0<a<1$ and" by

```latex
Let $m\ge3$ and $3\le k\le m$, so that the excluded terms play no role. Let $\alpha_n=a\,e^{ian}$ with $0<a<1$ and
```

### Issue 6 (cosmetic): "under the additional assumptions" is ambiguous
Section 1.4, line 158: it reads as if both assumptions were needed together. Replace the second sentence by

```latex
For all $m$, \eqref{eq:one} was known under each of two additional assumptions: $\alpha\in\ell^4$ (Golinskii and Zlato\v{s} \cite[Theorem~1.4]{GZ}, also for several critical points), and $(S-e^{-i\theta_0})\alpha\in\ell^2$ (Lukic \cite[Theorem~1.1]{Lu16}). The implication ``$\Leftarrow$'' was known without additional assumptions (Yan \cite[Theorem~4]{Yan18}).
```

### Issue 7 (cosmetic): the letter Theta in Remark 11.3
From Section 4 on, Theta is the set of critical points; in Remark 11.3 (line 1267) it is a number. Replace by

```latex
If $H_{m-1}\ge c\,N_{m-1}$ is known, one obtains with interpolation inequalities that $N_m(x)\le C(1+\varrho)\,H_m(x)$ for all small $x$ with support in an interval of $L$ sites, where $\varrho$ is a small power of $L\norm x_2^2$ in the case (a) and of $L^3\norm x_2^2$ in the case (b). The numbers $L\norm x_2^2$ and $L^3\norm x_2^2$ are invariant under the scaling of the problem.
```

### Issue 8 (cosmetic): eigenvalues "below" -2-delta/3
Section 11.2, line 1246. The quadratic form gives <J_x u,u> <= -(2+delta/3)|u|^2, so the eigenvalues are at most -2-delta/3. Replace "eigenvalues below $-2-\delta/3$" by

```latex
eigenvalues in $(-\infty,-2-\delta/3]$, because $\ang{J_xu,u'}=0$ for two different sequences of this kind
```

### Issue 9 (cosmetic): spurious space after (W2)
Line 1002: the display of (W2) ends with `\]}` and a line end, so the next paragraph starts with a blank (visible on page 22). Write `\]}%` there.

### Issue 10 (cosmetic, optional credit): value functions
Section 3.2. The functions -V_+ and V_- are variants (with the state 0 at the far end) of the "available storage" and the "required supply" of the theory of dissipative systems, and (V4) is the dissipation inequality there. What is new here is the use of homogeneity in Step 2. One sentence would be fair to readers from control theory; add after (V6)

```latex
In the theory of dissipative systems functions like $-V_+$ and $V_-$ are called the available storage and the required supply, and (V4) is the dissipation inequality; see \cite{Wi}.
```
```latex
\bibitem{Wi}
J.~C.~Willems, \emph{Dissipative dynamical systems. Part I: General theory}, Arch. Rational Mech. Anal. \textbf{45} (1972), no.~5, 321--351.
```

### Issue 11 (optional improvement): the assumption (R) cannot be omitted
Remark 3.2 says which properties the proof uses. A reader may ask whether (P) alone is enough. It is not, and an example of the simplest kind is short. Add to Remark 3.2:

```latex
The assumption (R) cannot be omitted. For $V=\R$, $M=2$, $\nu=1$ the functional
\[
E(u)=\int_\R(u''+2u^3)^2\,dx=\int_\R(u''^2-12u^2u'^2+4u^6)\,dx
\]
has the form \eqref{eq:density} and satisfies (P). Let $U\ne0$ be a periodic solution of $U''=-2U^3$, let $\lambda\in C_c^\infty(\R)$, $0\le\lambda\le1$, $\lambda(0)=1$, and for $L\ge1$ let $v_L(x)=\lambda(x/L)\,U\bigl(\int_0^x\lambda(y/L)\,dy\bigr)$. Then $v_L''+2v_L^3=O(1/L)$ and $v_L(x)=0$ for $|x|\ge CL$. So $E(v_L)=O(1/L)$, while $\int v_L^6\,dx$ is of the order $L$.
```

## 3. Own derivations of the decisive steps

### 3.1 Theorem 3.1: why an almost free cell can be continued without energy
Let u on [0,1] have bounded jets, ||u^{(M)}||_2 <= 1 and 0 <= e^+-(u;[0,1]) <= d. Write z^0, z^1, z for the jets at 0, 1, 1/2, P_0 = V_+ + V_-.
(i) e^+(u;[1/2,1]) <= d and e^-(u;[0,1/2]) <= d add up to E(u) + V_+(z^1) + V_-(z^0) <= P_0(z) + 2d. (E = energy on [0,1].)
(ii) Let phi be supported inside (0,1) with jet y at 1/2, |phi^{(i)}| <= C|y|. Then u-phi has the same end jets as u, so e^+(u-phi) >= 0 gives E(u-phi) >= V_+(z^0)-V_+(z^1) = E(u)-e^+(u) >= E(u)-d. The density is a polynomial, quadratic in the top derivative with constant coefficients, so E(u+phi)+E(u-phi)-2E(u) <= 2C|y|^2. Together E(u+phi) <= E(u)+d+2C|y|^2. (No Euler-Lagrange equation is needed, and u need not be a minimizer.)
(iii) u+phi on the two halves is a competitor for V_+(z+y) and V_-(z+y): P_0(z+y) <= E(u+phi)+V_+(z^1)+V_-(z^0) <= P_0(z)+3d+2C|y|^2.
(iv) P_0(Lambda_s z) = s^kappa P_0(z). Take s = 1+d^{1/2}, y = Lambda_s z - z = O(d^{1/2}): (s^kappa-1)P_0(z) <= Cd, so 0 <= P_0(z) <= C d^{1/2}.
By (i) the energy of the best continuation of u to the whole line is at most P_0(z)+4d -> 0, and (R) applies. The sum V_+ + V_- is essential: only P_0 is nonnegative, only e^+ + e^- controls both halves, and s must be larger than 1 (s < 1 gives a trivial inequality).
The selection of the cell: the cells have N(U;I) = |I|^{-kappa}, the sum of (e^+ + e^-)(U;I_i) is 2E(U) because V_+-(0) = 0 at both ends, and the number of cells is finite, because an infinite sequence of cells would have lengths tending to infinity. All this is as in the paper.

### 3.2 Lemma 4.1 by differences instead of coefficients
Let B[alpha](z) be the (1,2) entry of the ordered product of the matrices D_n M_n D_{n+1}^{-1} = (1-|alpha_n|^2)^{-1/2}(1, alpha_n z^n; conj(alpha_n) z^{-n}, 1); |B| = |b| on |z| = 1. Two exact rules: B[S^N alpha] = z^{-N} B[alpha] (shift of the summation indices and conjugation by a diagonal matrix), and B[c alpha] = c B[alpha] for |c| = 1. For the packet alpha^{t,h} with zeta(.+h) in place of zeta we have S^N alpha^{t,0} = conj(omega) alpha^{t,tN}, because N theta_k = N theta_0 for all k. Hence (omega z^{-N})^i B[alpha^{t,0}] = B[alpha^{t,itN}], and
  (omega z^{-N}-1)^r B[alpha^{t,0}] = r-th difference with step tN of the function h -> B[alpha^{t,h}] at h = 0.
The term of degree j of B has the L^2(T) norm at most C||alpha||_2 ||alpha||_1^{j-1}/(j-1)! (fix n_2 < ... < n_j and use Parseval in n_1), also for the multilinear form with different entries. Here ||alpha||_2 = O(t^{1/2}) and ||alpha||_1 = O(1), and the same holds for the h-derivatives. So the r-th difference is O(t^r t^{1/2}) in L^2, that is, int |z^N-omega|^{2r}|b|^2 dm = O(t^{2r+1}). This is Lemma 4.1. It shows where the assumption is used: all critical points must have the same N-th power, and equal multiplicities are needed to turn the bound into H_W = O(t^{2m+1}).

### 3.3 Lemma 2.6 without the auxiliary variables
With P_n = A_n+B_n, R_n = A_n-B_n the recursion is tau_n^{-1}P_n = A_{n+1}+zB_{n+1}, tau_n R_n = A_{n+1}-zB_{n+1}. So 2A_{n+1} and 2zB_{n+1} are the sum and the difference of tau_n^{-1}P_n and tau_n R_n, which gives both formulas after (2.19); eliminating R_n gives tau_{n-1}^{-1}P_{n-1}+z tau_n^{-1}P_{n+1} = (1+z)P_n/(1+alpha_n). For w_n = zeta^{n+1}(1+alpha_n)^{-1/2}P_n the three coefficients become sqrt((1-alpha_{n-1})(1+alpha_n)), sqrt((1-alpha_n)(1+alpha_{n+1})) and zeta+1/zeta: this is Kw = (zeta+1/zeta)w. Products and sums of squares of neighbouring a_n: a_{2l-2}^2 a_{2l-1}^2 = (1-alpha_{2l-3})(1-alpha_{2l-2}^2)(1+alpha_{2l-1}) = p_l^2 and a_{2l-1}^2+a_{2l}^2-2 = (1-alpha_{2l-1})alpha_{2l}-(1+alpha_{2l-1})alpha_{2l-2} = q_l. At the left end u_l = z^l a + (beta z) z^{-l}; so b_x = beta z, a_x = a.

### 3.4 Proposition 11.2: size of the effect and range of k
In the gauge u_n = (-1)^n v_n the form -<J_x u,u>-2|u|^2 is <Uv,v> - sum p_n(v_n-v_{n-1})^2 with U_n = -eta theta cos mu(2n+1), theta = 1-cos mu. U has mean 0 and the two frequencies +-2mu with the coefficients eta theta/2. Second order perturbation theory gives the constant 2 (eta theta/2)^2/(2-2cos 2mu) = eta^2 theta^2/(8 sin^2 mu) = eta^2 mu^2/32 (1+O(mu^2)). This is the number delta of the paper up to 1+O(mu^2); so the trial function g(1+tau U), tau = 1/(4mu^2), is the first order ground state, and delta cannot be improved. On an interval of l sites the first order term contributes at most C eta mu (partial sums of U) and the kinetic energy of g at most C/l; compared with delta*l this requires l >= C_1/(eta mu), as in the paper. (Numerically: bulk edge at 1.00 * eta^2 mu^2/32; number of eigenvalues below -2-delta/3 about 0.046 Lambda eta mu for six pairs (mu, eta); quotient of the form for the trial function positive for C_1 >= 20.)
Hence H_A(x) >= c Lambda eta mu (eta mu)^3. Against it stands N_b(x) <= C(Lambda eta^2 mu^{4k} + Lambda eta^{2k+2} + eta^2). With eta = mu^a the quotient is large if and only if 4a+4 < 2a+4k and 4a+4 < (2k+2)a, that is, 2/(k-1) < a < 2k-2. Such a exist exactly for (k-1)^2 > 1, that is, for k >= 3, and a = 2 is always admissible then. For k = 2 the inequality eta^4 mu^4 <= (eta^2 mu^8+eta^6)/2 holds for all eta, mu. So the restriction k >= 3 is the natural limit of this example, as the paper says.

### 3.5 Proposition 11.1: the amplitude of the third wave
On |z| = 1, z = e^{i(omega_*+eps lambda)}, b is up to a factor of modulus 1+O(eps) the sum of T_1, T_3, T_5, ... with T_3 = sum_{n_1<n_2<n_3} u_{n_1} conj(u_{n_2}) u_{n_3}, and u_n = eps(phi_1 e^{i Delta n}+phi_2 e^{2i Delta n})e^{i eps lambda n}. T_1 is O(eps^K) for every K, because Delta and 2Delta are not 0. In T_3 the sums over n_1 and n_3 oscillate and give u_{n_2}-type terms divided by e^{ij Delta}-1 and e^{-ij Delta}-1; the remaining sum over n_2 is of order 1/eps exactly for the triples with j_1-j_2+j_3 = 0 mod 2pi/Delta, that is, (1,2,1), and (2,1,2) if 3Delta = 0. So T_3 = eps^2 int beta e^{i lambda x}dx + O(eps^3) with the beta of the paper. T_5 and higher terms are O(eps^3): in the normal form they need at least one factor eps^2 P (whose sum is O(eps)) besides eps^3 R. The sign: (e^{i Delta}-1)(e^{-i Delta}-1) = |1-e^{i Delta}|^2 > 0 for (1,2,1), and |1-e^{2i Delta}|^2 = |1-e^{i Delta}|^2 for (2,1,2). There is no cancellation, since phi_1, phi_2 >= 0. (Numerically: |b|/eps^2 at eps = 0.0025 agrees with |int beta e^{i lambda x}| to 3-4 digits for {0, pi/2}, {0, 1}, {0, 2pi/3}, {0, 2.6}.)
Consistency with Theorem 1.1: for a regular polygon omega_* is again a vertex, so W vanishes there and the third wave costs only O(eps^{2m+5}).

### 3.6 Attempts to refute the theorems
- Theorem 1.1 against the third wave, against constant waves a e^{i a n} (the terms of degree 2j are then all of the size a^{2m+2}; the energy density is a positive integral over the gap) and against several waves at the vertices (N = 2, 3): no contradiction; the limit energies decouple.
- Theorem 1.2 against the mechanism of Proposition 11.2: with a zero of multiplicity 2k at -2 as well, the new eigenvalues contribute Lambda eta mu (eta mu)^{4k+3} <= Lambda eta^{2k+2}; no contradiction.
- Theorem 1.4 against [I, Theorem 1(b)] for k = 1: the right side of (10.3) is then controlled by N_b; no contradiction.
- Theorem 3.1 without rigidity: E(u) = int (u''+2u^3)^2 dx = int (u''^2-12u^2u'^2+4u^6) dx for real u has the form (3.1) with M = 2, nu = 1, and (P) holds. It vanishes on the periodic solutions lambda U(lambda x) of u'' = -2u^3. If lambda varies slowly from 0 to 1 and back on a length L, one gets functions with compact support and E = O(1/L), N of order L, which do not tend to 0 on [0,1]. So (R) and the conclusion both fail, as they must; the assumption (R) cannot be omitted (`h_abstract_example.py`).

## 4. Programs (folder `n149_code_audit2/`, own code; evidence only)

| Program | What | Result |
|---|---|---|
| a_sumrule_geronimus.py | Lemmas 2.1, 2.3, 2.6 | agreement to 10-13 digits |
| b_prop11.py | Prop. 11.1, amplitude of the third wave | converges to the predicted value |
| c_oneedge_bulk.py | Prop. 11.2, bulk edge, number of eigenvalues, trial function | as in the paper |
| d_limit_line.py | Lemma 8.1, limit energy on the line, m = 1, 2 | converges, O(t^2) |
| e_gauge.py | Lemma 10.1, k = 2: H_A(f,g)-H_A(f,0) over t^5 | tends to 2043.3 (with the phase e^{-iF}), not to 654.3 (without it) |
| f_kdv_identity.py | identity of fix 1, Miura relation of the transmission coefficients | 6 and 9 digits |
| g_circle_limit.py | Lemmas 4.1, 4.6 for N = 1, 2, 3, m = 1, 2 | converges, O(t^2) |
| h_abstract_example.py | issue 11 | E/N -> 0 |

## 5. Order of the work, what is left
Started 29 December 2026, 04:48 PM PT; this version 29 December 2026, 05:34 PM PT. Order: whole paper once; Lemmas 2.6, 2.3 and Propositions 11.1, 11.2 with full recomputation; Theorem 3.1; Sections 4-10; sources; numerical checks; abstract and introduction sentence by sentence; replacement texts and test build.
After the fixes the statement table in `STATUS.md` can say for Propositions 11.1 and 11.2 that they have one more independent check of the final text (this report).
Not checked: the proofs of the quoted theorems, and the proof that is only sketched in Remark 11.3 (the paper does not claim to give it). No open point of the audit remains.
