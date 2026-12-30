Curated by Paata Ivanisvili

# Revisions: paper/averaged-wave-operators

## Final version (09:33 PT, 22 December 2026), from draft 1 (`main.tex` md5 589bbee4e3a89502b32f40df75ed4efd)

Sources: `AUDIT_paper_1.md` (7 minor findings) and `AUDIT_paper_2.md` (14 minor findings). "1.k" is finding k of audit 1, "2.k" is finding k of audit 2. All 21 are applied. No theorem was weakened, and no step of a proof was changed; Theorem 6 is now stated for every scale.

| Finding | Subject | Treatment |
|---|---|---|
| 1.1, 2.7 | μ_(1/3) is the classical Cantor measure only up to the scale | applied, and put into Theorem 6 itself: law of σΣω_iλ^i with 0 < σ < 2π; so the sentences on the classical Cantor measure in the abstract, in Section 1.3 and in Remark 16.1 are now literally covered. One paragraph at the beginning of Section 16 says why the scale does not matter |
| 1.2, 2.9 | credit after Corollary 8 (Bessonov; Bessonov–Kapustin) | applied, one combined sentence |
| 1.3, 2.11 | the letter M in Section 8.4 | applied; the index is q |
| 1.4 | N_0 in condition (4) of Section 8.3 | applied |
| 1.5, 1.6 | references to Kapustin 2012 and Bessonov in Section 1.5 | applied |
| 1.7, 2.1 | Clark measures only for singular μ; credit to Liaw and Treil for Lemma 5.1 (a) | applied, in the same paragraph; new reference |
| 2.2 | the kernel form in Remark 17.2 is elementary | applied |
| 2.3–2.6, 2.8, 2.10, 2.13, 2.14 | wording and small additions | applied |
| 2.12 | the letter e in Section 13 | applied |
| O1, O2 of audit 1 | optional additions | not applied (not part of the order). Both were checked at the merge by the author of audit 2 and are correct |

In the reference to the companion paper the version is now 1.2.

## Exact changes (line of the final file; old → new)

**Line 36** (2.3)
- Old: `Bessonov proved this for commutators of rank at most two, and it is known that for every rank $r\ge3$ the conjecture is false for some $\mu$.`
- New: `Bessonov proved this for commutators of rank at most two. In an earlier preprint it was shown that for every rank $r\ge3$ the conjecture is false for some $\mu$.`

**Line 81** (2.4)
- Old: `If this is the case, the past and the future agree for all bounded operators, and no condition on the commutator is needed. If it is not, they already disagree for some commutator of rank three.`
- New: `If this is the case, the past and the future agree asymptotically for all bounded operators, and no condition on the commutator is needed. If it is not, they already disagree for some commutator of rank at most three.`

**Line 100** (2.5)
- Old: `For the Lebesgue measure and the Riesz projection $P_+$ we have $\rank(P_+U-UP_+)=1$, $W_N^-(P_+)\to0$ and $W_N^+(P_+)\to I$.`
- New: `Let $\mu$ be the Lebesgue measure and let $P_+$ be the Riesz projection, that is, the orthogonal projection onto the closed linear span of the functions $e^{inx}$, $n\ge0$. Then $\rank(P_+U-UP_+)=1$, $W_N^-(P_+)\to0$ and $W_N^+(P_+)\to I$.`

**Line 109** (2.6)
- Old: `It is important that the logarithms of these ratios are incommensurable.`
- New: `It is important for our proof that the logarithms of these ratios are incommensurable.`

**Line 122** (1.1, 2.7)
- Old: `Let $0<\lambda\le\frac13$ and let $\mu_\lambda$ be the law of $\sum_{i\ge1}\omega_i\lambda^i$ with independent $\omega_i$, $P(\omega_i=0)=P(\omega_i=1)=\frac12$.`
- New: `Let $0<\lambda\le\frac13$ and $0<\sigma<2\pi$, and let $\mu_\lambda$ be the law of $\sigma\sum_{i\ge1}\omega_i\lambda^i$ with independent $\omega_i$, $P(\omega_i=0)=P(\omega_i=1)=\frac12$, regarded as a measure on $\T$. For $\lambda=\frac13$ and $\sigma=2$ this is the classical Cantor measure.`

**Line 129** (1.1, 2.7)
- Old: `For the classical Cantor measure, $\lambda=\frac13$, there are no such gaps, and a different argument is needed. In fact no set $A$ of positive measure satisfies \eqref{eq:C1} for this measure (Remark~\ref{rem:notsuff}).`
- New: `For $\lambda=\frac13$ there are no such gaps, and a different argument is needed. In fact no set $A$ of positive measure satisfies \eqref{eq:C1} for $\mu_{1/3}$ (Remark~\ref{rem:notsuff}).`

**Line 129** (1.1, 2.7)
- Old: (nothing)
- New: `The scale $\sigma$ plays no role in the proofs.`

**Line 146** (2.8)
- Old: `The functions $b_j$ and $\alpha_j$ are determined by the commutator, and only the function $m$ is free.`
- New: `If the commutator is given in the form $\sum_j(\cdot,a_j)b_j$, then the functions $b_j$ and $\alpha_j$ are known, and $m$ is unique up to a bounded function.`

**Line 154** (1.2, 2.9)
- Old: `The proof does not use that $\mu$ is singular. For one term the corollary is also contained in \cite[Theorem, part~1]{BK}.`
- New: `The corollary also follows from Theorem~\ref{thm:Be}, because the commutator of each of the operators $b_j(U)\alpha_j(V)$ with $U$ has rank at most two. We give a direct proof, which does not use that $\mu$ is singular; for one term and measures without atoms compare also \cite[Theorem, part~1]{BK}.`

**Line 161** (1.6)
- Old: `(Bessonov \cite[Lemmas~4 and~5]{Be}).`
- New: `(compare Bessonov \cite[Lemmas~4 and~5]{Be}; there the Fej\'er kernel takes the place of $G_N$, with an error of norm $O(1/N)$).`

**Line 161** (1.5)
- Old: `(Kapustin \cite[Section~4]{K12}, \cite[Section~2]{K13} used bounded functions of $V$ in place of $T$;`
- New: `(Kapustin \cite[Sections~3 and~4]{K12}, \cite[Section~2]{K13} used bounded functions of $V$ in place of $T$;`

**Line 179** (2.10)
- Old: `is a special case of Theorem~\ref{thm:crit}.`
- New: `follows from Theorem~\ref{thm:crit} and Corollary~\ref{cor:ex}(ii).`

**Line 306** (1.7)
- Old: `The measures $\mu$ and $\nu$ belong to the family of Clark measures of one inner function \cite{Cl,PS};`
- New: `If $\mu$ is singular, then $\mu$ and $\nu$ belong to the family of Clark measures of one inner function \cite{Cl,PS};`

**Line 306** (2.1)
- Old: (nothing)
- New: `The formula in Lemma~\ref{lem:6.1}(a) below is the representation theorem of Liaw and Treil \cite[Theorem~8.1 of the arXiv version]{LT}, applied to the perturbation $V$.`

**Line 654** (1.4)
- Old: `\item[(4)] $|(D_N(\Phi T_m\Phi^*)1,1)|\le2^{-m}$ for $1\le N\le N_{m-1}$.`
- New: `\item[(4)] $|(D_N(\Phi T_m\Phi^*)1,1)|\le2^{-m}$ for $1\le N\le N_{m-1}$, where $N_0=0$.`

**Line 659** (1.3, 2.11)
- Old: `Let $\alpha^{[M]}=\sum_{m\le M}\alpha_m$ and $\beta^{[M]}=\sum_{m\le M}\beta_m$.`
- New: `Let $\alpha^{[q]}=\sum_{m\le q}\alpha_m$ and $\beta^{[q]}=\sum_{m\le q}\beta_m$, $q\ge1$.`

**Line 661** (1.3, 2.11)
- Old: `T^{(M)}:=T_{\alpha^{[M]},\beta^{[M]}}=\sum_{m\le M}T_m+\sum_{l\ne m;\ l,m\le M}T_{\alpha_l,\beta_m}.`
- New: `T^{(q)}:=T_{\alpha^{[q]},\beta^{[q]}}=\sum_{m\le q}T_m+\sum_{l\ne m;\ l,m\le q}T_{\alpha_l,\beta_m}.`

**Line 663** (1.3, 2.11)
- Old: `By (3), $\|T_m\|\le C_0$ and the lemma of Cotlar and Stein \cite[Chapter~VII, Section~2]{St} the first sum converges strongly to a bounded operator as $M\to\infty$.`
- New: `By (3), $\|T_m\|\le C_0$ and the lemma of Cotlar and Stein \cite[Chapter~VII, Section~2]{St} the first sum converges strongly to a bounded operator as $q\to\infty$.`

**Line 663** (1.3, 2.11)
- Old: `So $T^{(M)}\to T$ strongly with a bounded operator $T$.`
- New: `So $T^{(q)}\to T$ strongly with a bounded operator $T$.`

**Line 663** (1.3, 2.11)
- Old: `$\alpha^{[M]}\to\alpha$ and $\beta^{[M]}\to\beta$ in $L^2(\nu)$, and Lemma~\ref{lem:6.3}(a)`
- New: `$\alpha^{[q]}\to\alpha$ and $\beta^{[q]}\to\beta$ in $L^2(\nu)$, and Lemma~\ref{lem:6.3}(a)`

**Line 684** (2.14)
- Old: (nothing)
- New: `As $\mu(B(x,r))$ is monotone in $r$, this proves the first assertion.`

**Line 832** (2.12)
- Old: `e_\ell(\omega)=\int_{\ell(\omega,\omega')=\ell}\mathcal K(\omega,\omega')\,dP(\omega'),\qquad e_\ell^*(\omega)=\int_{\ell(\omega,\omega')=\ell}\mathcal K(\omega',\omega)\,dP(\omega'),`
- New: `\mathsf e_\ell(\omega)=\int_{\ell(\omega,\omega')=\ell}\mathcal K(\omega,\omega')\,dP(\omega'),\qquad \mathsf e_\ell^*(\omega)=\int_{\ell(\omega,\omega')=\ell}\mathcal K(\omega',\omega)\,dP(\omega'),`

**Line 834** (2.12)
- Old: `$s_n=\sum_{\ell\le n}e_\ell$ and $s_n^*=\sum_{\ell\le n}e_\ell^*$, $n\ge0$.`
- New: `$s_n=\sum_{\ell\le n}\mathsf e_\ell$ and $s_n^*=\sum_{\ell\le n}\mathsf e_\ell^*$, $n\ge0$.`

**Line 851** (2.12)
- Old: `\mathbb E_ms_m(vi)-\mathbb E_{m-1}s_{m-1}(v)=\mathbb E_me_m(vi)+\sum_{\ell<m}\bigl(\mathbb E_me_\ell(vi)-\mathbb E_{m-1}e_\ell(v)\bigr).`
- New: `\mathbb E_ms_m(vi)-\mathbb E_{m-1}s_{m-1}(v)=\mathbb E_m\mathsf e_m(vi)+\sum_{\ell<m}\bigl(\mathbb E_m\mathsf e_\ell(vi)-\mathbb E_{m-1}\mathsf e_\ell(v)\bigr).`

**Line 853** (2.12)
- Old: `gives $4\,\mathbb E_me_m(vi)=\sum_{j\ne i}K_{ij}(z_v)+O(\delta)$.`
- New: `gives $4\,\mathbb E_m\mathsf e_m(vi)=\sum_{j\ne i}K_{ij}(z_v)+O(\delta)$.`

**Line 853** (2.12)
- Old: `the $\ell$th term of the last sum is at most $\operatorname{osc}_{m-1}e_\ell\le C\delta^{m-\ell}$.`
- New: `the $\ell$th term of the last sum is at most $\operatorname{osc}_{m-1}\mathsf e_\ell\le C\delta^{m-\ell}$.`

**Line 875** (2.12)
- Old: `Since $\mathbb E_{m-1}e_m=\mathbb E_{m-1}s_m-\mathbb E_{m-1}s_{m-1}=0$ for all $m\ge1$, we have for every word $v$`
- New: `Since $\mathbb E_{m-1}\mathsf e_m=\mathbb E_{m-1}s_m-\mathbb E_{m-1}s_{m-1}=0$ for all $m\ge1$, we have for every word $v$`

**Line 919** (2.13)
- Old: `So for these $t$`
- New: `By \eqref{eq:tau} we have $|t|\le20\kappa\le\frac15$ for all pairs. So`

**Line 1017** (1.1, 2.7)
- Old: `The support of $\mu_\lambda$ is contained in $[0,\frac\lambda{1-\lambda}]\subset[0,\frac12]$; we regard $\mu_\lambda$ as a measure on $\T$.`
- New: `The support of $\mu_\lambda$ is contained in $[0,\frac{\sigma\lambda}{1-\lambda}]\subset[0,\frac\sigma2]$, and $\frac\sigma2<\pi$. So the distances of its points on $\T$ and on $\R$ are the same. We write the proofs for $\sigma=1$. In the general case all distances and all radii in this section are multiplied by $\sigma$, and nothing else changes except for constants, because the proofs use only the quotients of distances and radii.`

**Line 1068** (1.1, 2.7)
- Old: `\emph{For the classical Cantor measure $\mu$ and every $K>1$ there are $\varepsilon,\theta>0$ such that for every Borel set $A$}`
- New: `\emph{For $\mu=\mu_{1/3}$, in particular for the classical Cantor measure, and for every $K>1$ there are $\varepsilon,\theta>0$ such that for every Borel set $A$}`

**Line 1140** (2.2)
- Old: (nothing)
- New: `In this form the formula is elementary and holds for every $\mu$: apply $XU^n-U^nX=\sum_{j=0}^{n-1}U^j(XU-UX)U^{n-1-j}$, $n\ge1$, and the corresponding identity for $n\le-1$ to the function $1$.`

**Line 1216** (2.1)
- Old: (nothing)
- New: `\bibitem{LT}
C.~Liaw and S.~Treil, \emph{Clark model in the general situation}, J. Anal. Math. \textbf{130} (2016), 287--328; arXiv:1308.3298.`

**Line 1226** (merge)
- Old: `Curated by Paata Ivanisvili, \emph{Almost intertwiners of singular unitary operators and a conjecture of Kapustin}, version~1.1, December 2026, unrefereed preprint.`
- New: `Curated by Paata Ivanisvili, \emph{Almost intertwiners of singular unitary operators and a conjecture of Kapustin}, version~1.2, December 2026, unrefereed preprint.`

## Dated notes (29 December 2026, 23:00 PT)

29 December 2026, 23:00 PT: one dated note in open question (1) and one reference (paper `matrix-two-weight-cauchy`). No theorem and no proof changed. `main.tex` md5 4277c262c505af954ceb924d25667afe.
