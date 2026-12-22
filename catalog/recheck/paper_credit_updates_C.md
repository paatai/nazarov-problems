Curated by Paata Ivanisvili

# Status sentences and credits in older papers and sheets, part C

Tuesday 22 December 2026, 00:06 to 00:29 PT. Order: five items (N064/N078; N147; N199–N202; N046, N086, N106, N158, N169; N215 and N049). Only status sentences and credits were changed: no theorem, proof or number. All papers build without warnings, undefined references, overfull or underfull boxes. In every paper the acknowledgment is the prescribed sentence, and version number and date are printed on the first page. **The new sentences were not read by the paper auditors**; every `STATUS.md` says so.

## 1. Papers

| Paper | Sheet | Version | Pages | `main.tex` md5 | `main.pdf` md5 |
|---|---|---|---|---|---|
| gradient-curve-tail | N064 | 2.1 | 23 | `5d03a52ef1cda1dde27bce5a13a30aba` | `a35427bc5a03c7b254ffaf128b18e514` |
| gef-deviations | N078 | 2.1 | 25 | `f7da614e565ae626093e489143507dbe` | `ba15e55293b2520f77bb423bb499bdb9` |
| tsirelson-moderate | N077 | 1.1 | 15 | `994bba9535433371382395c82f38ffde` | `c84fd657bdbd07a2a9dd055de23ba6ed` |
| disc-capacity | N147 | 1.2 | 12 (version 1: 11) | `454531e23b04aaa07b1c672614cb32b5` | `9ff57913cdb5343409593fbf0cde3625` |
| sublevel-logarithmic-potentials | N146 | 1.1 | 12 | `bd288f777b535d9d055f91abf015f6d3` | `c123a46b7121e4a392875bde25f1ec2c` |
| continuous-factorization | N215 | 1.1 | 12 | `5c16ff2e15ba917f5043f457f3422e22` | `3b4d706f64bcc3b8a58fa290681c9dbd` |
| sqg-gradient-growth | N165 | 1.1 | 15 | `c298a207fe5145f01176eb02fbdff34a` | `2edb35d5b32502779cff7c0ab7ba9a42` |
| riesz-max-principle | N047 | 1.1 | 16 | `d45f5bf1b5b4b7c8e22a0d8bcdee7516` | `2b86d6793a4ac13b2aa06b28746adb2b` |

The versions before this change are in commit 14bc9a61. (Version 1.1 of `disc-capacity` was in place from 00:20 to 00:22 PT only; it is not in the history.)

### 1.1 `paper/gradient-curve-tail`, version 2.1

Why: third pass on N064 (`targets/gradient-curve-tail-3/AUDIT.md`): P{ℓ_z > R} ≤ exp(−cR^{3/2}/log R) for large R. The new sentences leave the power of log R to the sheet, because a proof of the exact order is under audit.

1. **Abstract, last sentence.**
   - Old: `The order of decay remains open: we expect that $-\log\P\{\ell_z>R\}=R^{3/2+o(1)}$, but we do not know whether it grows faster than linearly.`
   - New: `The methods of this paper do not show that $-\log\P\{\ell_z>R\}$ grows faster than linearly. The lower bound $cR^{3/2}/\log R$ for large $R$ has been proved since, so that $-\log\P\{\ell_z>R\}=R^{3/2+o(1)}$ (see the note in Section~\ref{sec:gap}).`
2. **Section 1.2, after Corollary 1.1.**
   - Old: `Thus $\Lambda(R)$ grows at least linearly and at most like $R^{3/2}(\log R)^{1/4}$. We do not know its order, and Question~12.2 remains open; Section~\ref{sec:gap} discusses what is missing.`
   - New: `Thus, by the results of this paper, $\Lambda(R)$ grows at least linearly and at most like $R^{3/2}(\log R)^{1/4}$. It has been proved since that $\Lambda(R)\ge cR^{3/2}/\log R$ for large $R$ \cite{N064}, so that $\Lambda(R)=R^{3/2+o(1)}$; see the note in Section~\ref{sec:gap}.`
3. **Section 8, first paragraph, and note.**
   - Old: `and the order of decay of $\P\{\ell_z>R\}$ remains open. What is missing is a superlinear lower bound.`
   - New: `and the methods of this paper give no superlinear lower bound for $\Lambda$. \emph{Note added in version 2.1 (December 2026).} Such a bound has been proved since. There are absolute constants $c>0$ and $R_0$ with \[ \P\{\ell_z>R\}\le\exp\Bigl(-\frac{c\,R^{3/2}}{\log R}\Bigr)\qquad(z\in\C,\ R\ge R_0) \] \cite{N064}. Together with Theorem~D this gives $\Lambda(R)=R^{3/2+o(1)}$, the order predicted at the end of this section. These two bounds do not determine the power of $\log R$; for the present state of this question see \cite{N064}. The rest of this section is the text of version~2, apart from the sentences that refer to \cite{N064} or to this note.`
4. **Section 8, expected order, first sentence.**
   - Old: `\emph{The expected order.} We expect that $\Lambda(R)=R^{3/2+o(1)}$, but the following argument is heuristic. Let $\ell_z>2R$`
   - New: `\emph{The expected order.} The following heuristic argument predicts $\Lambda(R)=R^{3/2+o(1)}$, which is now a theorem \cite{N064}. Let $\ell_z>2R$`
5. **Section 8, expected order, last sentence.**
   - Old: `We can prove neither the packing statement nor the large deviation bound for regions of large area.`
   - New: `We prove neither the packing statement nor the large deviation bound for regions of large area; the proof in \cite{N064} is based on the same balance and replaces both by estimates that lose powers of $\log R$.`
6. **Section 8, open problems.**
   - Old: `\emph{Open problems.} Is $\Lambda(R)/R\to\infty$, that is, is the tail of $\ell_z$ lighter than every exponential? Is $\Lambda(R)=R^{3/2+o(1)}$, and is the factor $(\log R)^{1/4}$ in Theorem~D needed?`
   - New: `\emph{Open problems.} Version~2 asked whether $\Lambda(R)/R\to\infty$, that is, whether the tail of $\ell_z$ is lighter than every exponential, and whether $\Lambda(R)=R^{3/2+o(1)}$. By the bound in the note above both answers are positive. It also asked whether the factor $(\log R)^{1/4}$ in Theorem~D is needed; the bound in the note does not answer this.`

References added: [N064].

### 1.2 `paper/gef-deviations`, version 2.1

Why: third pass on N078 (`targets/gef-linear-statistics-2/AUDIT.md`): the limits at t = cr³ exist and are the values of a variational problem.

1. **Section 1.2, last sentence.**
   - Old: `Still open are the exact rate function for $t\asymp r$ and the limits for fixed $c$ at $t=cr^3$ (Problems~\ref{prob:rate} and~\ref{prob:macro}).`
   - New: `Still open is the exact rate function for $t\asymp r$ (Problem~\ref{prob:rate}). The limits for fixed $c$ at $t=cr^3$ are not determined in this paper; they have been found since \cite{N078} (see the note after Problem~\ref{prob:macro}).`
2. **Section 7, first paragraph.**
   - Old: `by Corollary~3 and Theorem~2 there; Problems~\ref{prob:rate} and~\ref{prob:macro} remain open.`
   - New: `by Corollary~3 and Theorem~2 there. Problem~\ref{prob:macro} has been answered in \cite{N078}; see the note after it. Problem~\ref{prob:rate} remains open.`
3. **Problem 7.3.**
   - Old: `for intermediate $c$ we only know that they are positive and finite.`
   - New: `for intermediate $c$ this paper shows only that they are positive and finite.`
4. **Note after Problem 7.3.** Added: `\emph{Note added in version 2.1 (December 2026).} The limits exist \cite{N078}. Let $h\not\equiv0$ be real-valued, continuous and compactly supported, and let $c>0$; if $h\le0$, let $c<\frac1\pi\|h\|_{L^1}$. Then \[ \lim_{r\to\infty}r^{-4}\log\Prob\{r\,\nbar(r,h)>cr^3\}=-J_h(c), \] where $J_h(c)$ is the infimum of $\frac1{2\pi}\int_\C|\nabla v|^2\dd m+\frac2\pi\int_\C|v|\dd m$ over all compactly supported $v\in W^{1,2}(\C)$ with $v\le0$, $\Delta v\ge-2$ in the sense of distributions and $\frac1{2\pi}\int h\,\Delta v\ge c$. On this range of $c$ the function $J_h$ is finite, positive, convex, continuous and strictly increasing. For lower deviations replace $h$ by $-h$. No closed formula for $J_h$ is given there.`

References added: [N078].

### 1.3 `paper/tsirelson-moderate`, version 1.1

Why: not in the order; found by the search: the paper called the same Problem 7.3 of `gef-deviations` open.

1. **Section 1.3, last sentence of the paragraph on the companion paper.**
   - Old: `Problems~7.1 and~7.3 of \cite{Iva26} (the rate function for fixed $\kappa$, and macroscopic and larger deviations) remain open.`
   - New: `Problem~7.1 of \cite{Iva26} (the rate function for fixed $\kappa$) remains open. Its Problem~7.3 (macroscopic deviations, $t=cr^3$) has been answered since: the limits $\lim_{r\to\infty}r^{-4}\log\Prob\{\pm r\,\nbar(r,h)>cr^3\}$ exist for fixed $c>0$ (unless the probabilities are zero) and are given by a variational problem \cite{N078}. For $t/r^3\to\infty$ see \cite[Section~6]{Iva26}.`

References added: [N078].

### 1.4 `paper/disc-capacity`, version 1.2

Why: second pass on N147 (`targets/disc-capacity-2/AUDIT.md`). While I was working, the prepared version 1.1 was installed by another worker (00:20 PT); it left the two false sentences and several outdated ones. Version 1.2 is built on it. The list below has the changes from 1.1 to 1.2; those from 1 to 1.1 are in `REVISIONS.md`.

1. **Section 1.1, last sentence.**
   - Old: `by a factor at least of order $(\log(1/|E|))^{1-c}$, and, as far as we know, the asymptotic bound $|E|^{c+\eps}$ has not been proved \cite[\S2, Theorem~2.2 and Corollary~2.3]{Iv}.`
   - New: `by a factor at least of order $(\log(1/|E|))^{1-c}$ \cite[\S2, Theorem~2.2 and Corollary~2.3]{Iv}. The asymptotic bound $|E|^{c+\eps}$ has been proved since, and for fixed $\delta$ the sharp order of the best lower bound is $|E|^c(\log(1/|E|))^{-2(1-c)}$ \cite[Theorem~1.1 and Corollary~1.2]{Iv2}.`
2. **Section 1.2, last sentence.**
   - Old: `We also state a stronger, logarithmically corrected conjecture \Qlog.`
   - New: `We also state a stronger, logarithmically corrected form \Qlog, which is now a theorem (see the note in Section~\ref{sec:open}).`
3. **Section 3, last sentence.**
   - Old: `and all three are false; \Qlog\ is a strengthening proposed here.`
   - New: `and all three are false; \Qlog\ is a strengthening proposed here, and it is true (see the note in Section~\ref{sec:open}).`
4. **Remark after Theorem A, last sentence.**
   - Old: `It settles the variant \QG\ completely, but not the question \Qdelta: it ignores the mass bound and gives nothing in logarithmic capacity near $\T$, where Proposition~\ref{prop:C} shows a genuine loss.`
   - New: `It settles the variant \QG\ completely, but by itself it does not answer \Qdelta: it does not use the mass bound and gives nothing in logarithmic capacity near $\T$, where Proposition~\ref{prop:C} shows a genuine loss.`
5. **Section 8, note.**
   - Old: `\emph{Note added in version 1.1 (December 2026).} Both statements have been proved since. There is an absolute constant $k>0$ with \[ \cpt A_{c\delta}\ge k\,(\cpt E)^c\min\Bigl\{1,\frac\delta{\log(1/\cpt E)}\Bigr\}^{1-c} \] for all $c\in(0,1)$ and all $(u,E,\delta)\in\cA$ \cite{N147}. This is \Qlog\ with a constant that does not depend on $c$, and it implies \Qdelta\ (Lemma~\ref{lem:relations}). It answers Problems~\ref{prob:main} and~\ref{prob:log}, also for sets $E$ near $\T$. The proof compares $u$ with the logarithmic equilibrium potential of $E$ on a slightly larger disc and does not need Problems~\ref{prob:ML} and~\ref{prob:stop}. The rest of this section is the text of version~1.`
   - New: `\emph{Note added in December 2026.} Problems~\ref{prob:main} and~\ref{prob:log} have been solved since, both positively. There is an absolute constant $k>0$ with \[ \cpt A_{c\delta}\ge k\,(\cpt E)^c\min\Bigl\{1,\frac\delta{\log(1/\cpt E)}\Bigr\}^{1-c} \] for all $c\in(0,1)$ and all $(u,E,\delta)\in\cA$ \cite{N147}. This is \Qlog\ with a constant that does not depend on $c$, and it implies \Qdelta\ (Lemma~\ref{lem:relations}), also for sets $E$ near $\T$. The proof compares $u$ with the logarithmic equilibrium potential of $E$ on a slightly larger disc. It uses only the total mass of $\mu$, through the inequality $u\le\log^+|z|$, and it does not need Problems~\ref{prob:ML} and~\ref{prob:stop}. Version~1 of this paper said that the mass near $E$ must enter any proof and that a proof near $\T$ has to interpolate between small and large mass near $E$; both statements are wrong and have been corrected below. Otherwise the rest of this section is the text of version~1, with a few sentences brought up to date.`
6. **Section 8, after Problem 1.**
   - Old: `So the open case is that of sets $E$ near $\T$: sets in discs $\overline D(a,\eta/2)$ with $\eta\ll(\cpt E)^{\eps/(1-c)}$, and sets whose diameter is large compared with their distance to $\T$. Heuristically, in the last case the sublevel sets near an atom close to $\T$ resemble half-discs, and the question contains a circle analogue of the interval question \cite[\S2]{Iv}.`
   - New: `So the case that is not covered by these results is that of sets $E$ near $\T$: sets in discs $\overline D(a,\eta/2)$ with $\eta\ll(\cpt E)^{\eps/(1-c)}$, and sets whose diameter is large compared with their distance to $\T$.`
7. **Section 8, after Problem 2.**
   - Old: `Even the separated case $E\subset\overline D(a,\eta/2)$ with $\eta\ll\delta/\log(1/\cpt E)$ is open.`
   - New: `The results of this paper do not give \Qlog\ even in the separated case $E\subset\overline D(a,\eta/2)$ with $\eta\ll\delta/\log(1/\cpt E)$.`
8. **Section 8, false sentence 1.**
   - Old: `The mass near $E$ must enter any proof. In the M\"obius family`
   - New: `The loss depends on the mass near $E$. In the M\"obius family`
9. **Section 8, false sentence 2.**
   - Old: `A proof of \Qdelta\ near $\T$ therefore has to interpolate between the regime of small mass near $E$`
   - New: `One way to prove \Qdelta\ near $\T$ would be to interpolate between the regime of small mass near $E$`
10. **Section 8, before Problem 3.**
   - Old: `The following lemma, if true, would be the key local step. For $z_0\in\D$`
   - New: `The following lemma, if true, would be the local step of such a proof. For $z_0\in\D$`
11. **Section 8, after Problem 3.** Added: `In \cite{N147} this difficulty is met for the whole set $E$: the part of an extremal measure that lies outside $\D$ is moved into $\D$ at a bounded cost.`
12. **Section 8, last sentence.**
   - Old: `a step of the same kind would be needed in the interval version.`
   - New: `in the interval version a stopping time of this kind is used in \cite{Iv2}.`

References added: [Iv2].

### 1.5 `paper/sublevel-logarithmic-potentials`, version 1.1

Why: N147 answers Question 4 of the paper.

1. **Section 1.4, scope.**
   - Old: `and we do not consider the version of the Problem for the disc suggested in~\cite[p.~58]{BNS}. See Section~\ref{sec:questions}.`
   - New: `and we do not treat the version of the Problem for the disc suggested in~\cite[p.~58]{BNS}, which has been solved since~\cite{N147}. See Section~\ref{sec:questions}.`
2. **Note at the end of Section 7.** Added: `\emph{Note added in version 1.1 (December 2026).} The last question has been answered~\cite{N147}. Let $\mathbb D$ be the open unit disc, let $u=U^\mu+C$ with $\mu(\C)\le1$ and $u\le0$ on $\mathbb D$, let $\delta>0$, and let $E\subset\mathbb D$ be a Borel set of positive logarithmic capacity with $u\le-\delta$ on $E$. Then \[ \operatorname{cap}\{z\in\mathbb D:u(z)\le-c\delta\}\ \ge\ k\,(\operatorname{cap}E)^c\,\min\Big\{1,\frac{\delta}{\log(1/\operatorname{cap}E)}\Big\}^{1-c} \] for all $c\in(0,1)$, with an absolute constant $k>0$ (the minimum is $1$ if $\operatorname{cap}E=1$). For fixed $c$ and $\delta$ this order is sharp as $\operatorname{cap}E\to0$. So the power of the logarithm is $1-c$ for the capacity in the disc, against $2(1-c)$ for the length on the interval. The difference comes from the growth of $u$: at distance $R$ from the disc the upper bound for $u$ is of order $R$, and at distance $R$ from the interval it is of order $\sqrt R$.`

References added: [N147].

### 1.6 `paper/continuous-factorization`, version 1.1

Why: N215: exact credit to Vargas (2006), and the Poisson environment is settled with rates (`targets/polymer-factorization-poisson/AUDIT.md`). The paper already cited Vargas; what was missing is what follows from his theorem.

1. **Abstract, last sentence.**
   - Old: `and the annealed point-to-point kernel must replace the heat kernel, non-Gaussian fields, and weak disorder beyond the $L^2$ region remain open.`
   - New: `and the annealed point-to-point kernel must replace the heat kernel, non-Gaussian fields (see the note in Section~\ref{sec:open}), and weak disorder beyond the $L^2$ region are not treated.`
2. **Section 1.3, scope.**
   - Old: `\emph{Fields correlated in time, non-Gaussian fields, and the part of the weak-disorder region outside the $L^2$ region are not treated here and remain open} (Section~\ref{sec:open}).`
   - New: `\emph{Fields correlated in time, non-Gaussian fields, and the part of the weak-disorder region outside the $L^2$ region are not treated here} (Section~\ref{sec:open}); for the Poisson environment see the note after Problem~\ref{prob:nonG}.`
3. **Section 1.5, credit to Vargas.**
   - Old: `Vargas \cite[Theorem~2.9]{Va06} proved a local limit theorem at the diffusive scale, without a rate, in the whole $L^2$ region, for the Brownian polymer in a Poisson environment.`
   - New: `Vargas \cite[Theorem~2.9]{Va06} proved a local limit theorem in the whole $L^2$ region for the Brownian polymer in a Poisson environment, $d\ge3$: the factorization for $|y-x|\le A\sqrt{t-s}$, for every $A>0$, without a rate. Together with the shear invariance of the Poisson environment \cite[(4.1.3)--(4.1.5)]{CC18} and the Cameron--Martin formula this gives in a few lines, still without a rate and in the $L^2$ region, the tilted factorization for all endpoints and the untilted one for $|y-x|=o(t-s)$.`
4. **Section 1.5, what is new.**
   - Old: `its analogue for the Poisson environment, without a rate, is in \cite{Sh26}.`
   - New: `its analogue for the Poisson environment, without a rate, follows in the same way from the theorem of Vargas quoted above (see also \cite{Sh26}).`
5. **Section 7, first paragraph.**
   - Old: `in the whole open $L^2$ region and for $d\ge3$. The following cases are open.`
   - New: `in the whole open $L^2$ region and for $d\ge3$. The following cases are not covered.`
6. **Note after Problem 7.2.** Added: `\emph{Note added in version 1.1 (December 2026).} For the Poisson environment of \cite{Va06,CC18}, with unit intensity and balls of volume one, this has been written out \cite{N215}, and the answer is positive for $d\ge3$ in the whole $L^2$ region. For $t-s\ge1$ the tilted factorization holds for all endpoints with $L^1$ error at most $C(t-s)^{-(d-2)/(d+2)}$. The untilted one holds for $|y-x|\le t-s$ with $L^1$ error at most $C(t-s)^{-(d-2)/(d+2)}+C(|y-x|/(t-s))^{(d-2)/d}$, and for $\beta\ne0$ it fails along every ballistic ray. Other non-Gaussian environments are not treated there.`

References added: [N215].

### 1.7 `paper/sqg-gradient-growth`, version 1.1

Why: N169 is solved in the literature (blow-up for the inviscid equation), and this gives the hypothesis of Theorem D. The paper did not call the blow-up problem open; the credit was missing.

1. **Abstract.**
   - Old: `which is contained in an unrefereed 2026 revision of their published paper. Moreover,`
   - New: `which is contained in an unrefereed 2026 revision of their published paper. The same conclusion follows from the recent theorem of Silvestre (unrefereed) that smooth periodic solutions of the inviscid equation can blow up in finite time. Moreover,`
2. **Section 1.3, before Theorem D.** Added: `A second source for its hypothesis is the theorem of Silvestre \cite[Theorem~1.1]{Sil26} on finite-time blow-up for the inviscid equation on $\T^2$, an unrefereed manuscript of December 2026; see the note after the proof of Theorem~\ref{thm:D}.`
3. **Section 1.4, the inviscid equation.**
   - Old: `Only the result of \cite{DEJ} concerns the gradient in a norm that controls $\|\nabla\Theta\|_\infty$ from below on the torus, and only in a qualitative form.`
   - New: `Among these results only that of \cite{DEJ} concerns the gradient in a norm that controls $\|\nabla\Theta\|_\infty$ from below on the torus, and only in a qualitative form. In December 2026 Silvestre \cite[Theorem~1.1]{Sil26} (unrefereed manuscript) proved that there is a smooth datum on $\T^2$ whose inviscid solution has a finite maximal time $T^*$, with $\int_0^{T^*}\|\nabla\Theta(s)\|_\infty\dd s=\infty$.`
4. **Section 1.5, what remains open.**
   - Old: `$\lim_{M\to\infty}G_\T(M)=\infty$ is proved only conditionally (Theorem~\ref{thm:D}), and`
   - New: `$\lim_{M\to\infty}G_\T(M)=\infty$ rests on unrefereed theorems on the inviscid equation (Theorem~\ref{thm:D} and the note after its proof), and`
5. **Note after the proof of Theorem D.** Added: `\emph{Note added in version 1.1 (December 2026).} Hypothesis~\ref{hyp:H} also follows from the theorem of Silvestre \cite[Theorem~1.1]{Sil26}: there is a function $\Theta_0\in C^\infty(\T^2)$ with zero average whose inviscid solution $\Theta$ has a finite maximal time $T^*$ of smooth existence, and $\int_0^{T^*}\|\nabla\Theta(s)\|_\infty\dd s=\infty$. So $\sup_{s<T^*}\|\nabla\Theta(s)\|_\infty=\infty$, and Theorem~\ref{thm:D} gives $\lim_{M\to\infty}G_\T(M)=\infty$ independently of \cite{DEJ}. The manuscript is unrefereed; two readers of our project have checked its complete proof independently of each other and found no gap \cite{N169}. It gives no information on the growth of the norms before $T^*$. Hence it gives no rate for $G_\T$, and it does not verify the hypotheses of Corollary~\ref{cor:E}. For the plane, two further unrefereed preprints, which we have not checked, claim blow-up from compactly supported smooth data (see \cite{N169}); by Remark~\ref{rem:plane} this would give $\lim_{M\to\infty}G_\R(M)=\infty$.`

References added: [N169], [Sil26].

### 1.8 `paper/riesz-max-principle`, version 1.1

Why: N046 is solved in the literature and N045 in part by this project; the introduction quoted both as questions that wait for a maximum principle.

1. **Section 1.1, end of the paragraph on the motivation.** Added: `Since version~1 of this paper, progress on both extensions has been made without a maximum principle. For AD-regular measures and all integers $1<n<d-1$ the David--Semmes question is answered positively in an unrefereed preprint \cite[Theorem~1.3]{UR26}. The extension to noninteger $s$ to which the first quotation refers is proved in part in \cite{N045}. Neither result settles the maximum principle.`

References added: [N045], [UR26].

## 2. Sheets

Built again, 0 overfull, 0 undefined. No change of a status word, so there are no files for `problems.yaml`.

- **N064.**
  - Old: `Paper on the first two passes: version~2 final (passed two independent paper audits).`
  - New: `Paper on the first two passes: version~2.1, final (version~2 passed two independent paper audits).`
- **N064.**
  - Old: `(\texttt{paper/gradient-curve-tail/main.pdf}, version 2, 23~pp.; passed two independent paper audits, both for version 1 and for version 2). The theorem above replaces the lower bound for $\Lambda$ given there and confirms the exponent $3/2$ predicted there.`
  - New: `(\texttt{paper/gradient-curve-tail/main.pdf}, version~2.1, 23~pp.; versions~1 and~2 passed two independent paper audits each; version~2.1 only adds a note on the theorem above and changes the sentences on what is open). The theorem above replaces the lower bound for $\Lambda$ given there and confirms the exponent $3/2$ predicted there.`
- **N077.**
  - Old: `(Problem~7.1 of the companion paper; its Problem~7.3 is also open)`
  - New: `(Problem~7.1 of the companion paper; its Problem~7.3 is answered on the sheet of problem N078)`
- **N077.**
  - Old: `(\texttt{paper/tsirelson-moderate/main.pdf}, 15~pp.; paper final, passed two independent paper audits)`
  - New: `(\texttt{paper/tsirelson-moderate/main.pdf}, version~1.1, 15~pp.; paper final, passed two independent paper audits; version~1.1 only changes a sentence on the companion paper)`
- **N078.**
  - Old: `Paper on the first two passes: version~2 final (passed two independent paper audits).`
  - New: `Paper on the first two passes: version~2.1, final (version~2 passed two independent paper audits).`
- **N078.**
  - Old: `(\texttt{paper/gef-deviations/main.pdf}, version~2, 25~pp.; passed two independent paper audits, both for version~1 and for version~2). The theorem above answers the question on macroscopic deviations in its list of open problems.`
  - New: `(\texttt{paper/gef-deviations/main.pdf}, version~2.1, 25~pp.; versions~1 and~2 passed two independent paper audits each). The theorem above answers the question on macroscopic deviations in its list of open problems; version~2.1 only adds a note on this and changes the sentences on what is open.`
- **N146.**
  - Old: `(\texttt{paper/sublevel-logarithmic-potentials/main.pdf}, 12~pp.; paper final, passed two independent paper audits)`
  - New: `(\texttt{paper/sublevel-logarithmic-potentials/main.pdf}, version~1.1, 12~pp.; paper final, passed two independent paper audits; version~1.1 only adds a note on the disc version, problem N147)`
- **N147.**
  - Old: `version~1.1, 12~pp.; paper final, passed two independent paper audits; version~1.1 only adds a note on the results above)`
  - New: `version~1.2, 12~pp.; paper final, passed two independent paper audits; the later versions add a note on the results above and correct two false sentences on what a proof needs)`
- **N165.**
  - Old: `(\texttt{paper/sqg-gradient-growth/main.pdf}, 15~pp.; paper final, passed two independent paper audits)`
  - New: `(\texttt{paper/sqg-gradient-growth/main.pdf}, version~1.1, 15~pp.; paper final, passed two independent paper audits; version~1.1 only adds the second route)`
- **N215.**
  - Old: `(\texttt{paper/continuous-factorization/main.pdf}, 12~pp.; paper final, passed two independent paper audits)`
  - New: `(\texttt{paper/continuous-factorization/main.pdf}, version~1.1, 12~pp.; paper final, passed two independent paper audits; version~1.1 only adds the credit to Vargas and a note on the Poisson environment)`
- **N047.**
  - Old: `This does not settle the maximum principle itself, and for measures with vanishing lower density a substitute for it is still missing (problems N045 and N050).`
  - New: `This does not settle the maximum principle itself. For measures with vanishing lower density the unboundedness of the Riesz transform, for which the principle was to be used, is now proved without it in the cases listed on the sheets N045 and N050 (results of this project); the other cases are open.`
- **N047.**
  - Old: `(\texttt{paper/riesz-max-principle/main.pdf}, 16~pp.; paper final, passed two independent paper audits; it covers (A)--(E))`
  - New: `(\texttt{paper/riesz-max-principle/main.pdf}, version~1.1, 16~pp.; paper final, passed two independent paper audits; it covers (A)--(E); version~1.1 only adds a remark on related questions)`

Why: new versions of the papers; N077 called Problem 7.3 of the companion paper open (answered on N078); N047 said that nothing replaces the maximum principle for measures with vanishing lower density (see now N045 and N050).

## 3. Search for the other problems

Searched: all `paper/*/main.tex` and all sheets, by problem number and by words (reaction networks, persistence, permanence, attractor; David–Semmes, rectifiability, codimension; Yau, nodal length, nodal volume, doubling index, quasi-symmetry; Mahler, volume product; SQG, blow-up; local smoothing, Bochner–Riesz, restriction, Kakeya; local Tb, Hofmann, accretive).

| Problem | Papers | Sheets |
|---|---|---|
| N199–N202 | none mentions the conjectures (one title in the bibliography of `energy-chain` contains the words "global attractor"; unrelated) | only the four sheets |
| N046 | none calls it open; `riesz-max-principle` quotes it as a question: corrected | N037, N047, N050–N052 were corrected by the recorder; N047 once more (Section 2) |
| N086 | none | N081, N084 corrected by the recorder |
| N106 | none | none |
| N169 | `sqg-gradient-growth`: corrected | N164, N165 corrected by the recorder |
| N158 | none | N157, N159, N160, N219 still call the theorem a claim in some sentences; not touched, because their recorder is changing them now |
| N215 | `continuous-factorization`: corrected | – |
| N049 | none quotes Hofmann's local Tb problem | none |

## 4. Catalogue

The entries of these problems still said "open". One note each was added; the quotations are unchanged. `CATALOG.md` was rebuilt with `scripts/build_catalog.py` (this also brought in the earlier notes on N038, N040, N188 and others, which were missing there).

| File | Old | New |
|---|---|---|
| `papers/P034.md` | the upper bound $C\sqrt\lambda$ is still open as far as known (best: Logunov–Malinnikova $C\lambda^{3/4-\varepsilon}$). | the upper bound $C\sqrt\lambda$ was open when this entry was written (best then: Logunov–Malinnikova $C\lambda^{3/4-\varepsilon}$). SOLVED since: yes on closed smooth surfaces; for n ≥ 3 the bound fails for some smooth metrics in every dimension (manuscripts of 23 September 2026 without named human authors, unrefereed; proofs checked twice by this project); see sheet N086. |
| `papers/P034.md` | Logunov–Malinnikova got $\lambda^{3/4-\varepsilon}$ upper bound on surfaces. | added: The upper bound is settled since, see sheet N086. |
| `papers/P067.md` | (Logunov–Malinnikova 2016); see also P034-Q6. | added: SOLVED since: yes on closed smooth surfaces; for n ≥ 3 the bound fails for some smooth metrics in every dimension (manuscripts of 23 September 2026 without named human authors, unrefereed; proofs checked twice by this project); see sheet N086. |
| `papers/P132.md` | upper bound open for $C^\infty$ metrics | added: when this entry was written |
| `papers/P132.md` | note=also catalogued as P034-Q6 and P067-Q13. | added: SOLVED since: yes on closed smooth surfaces; for n ≥ 3 the bound fails for some smooth metrics in every dimension (manuscripts of 23 September 2026 without named human authors, unrefereed; proofs checked twice by this project); see sheet N086. |
| `papers/P132.md` | onjecture for smooth metrics is widely regarded as open; check recent improvements of the polynomial exponent. | added: Settled since, see sheet N086. |
| `papers/P082.md` | note: the David-Semmes conjecture in codimension >1 (\(2\le d\le n-2\)) remains open as far as known. | note: the David-Semmes conjecture in codimension >1 (\(2\le d\le n-2\)) was open when this entry was written. SOLVED since: yes (preprint of 24 September 2026, no human author named, unrefereed; proof checked twice by this project); see sheet N046. |
| `papers/P082.md` | Generally believed OPEN for \(2\le d\le n-2\). | added: Solved since, see sheet N046. |
| `papers/P086.md` | note: contains the codimension-\(>1\) David-Semmes problem as a special case. | note: contains the codimension-\(>1\) David-Semmes problem as a special case (this part, ingredient (a), is solved since, see sheet N046). |
| `papers/P086.md` | - Status: open as far as known. | - Status when this entry was written: open as far as known. For the present state see sheet N050. |
| `papers/P086.md` | - Believed OPEN. | - Believed OPEN when this entry was written; see sheet N050. |
| `papers/P049.md` | remain open even for AD-regular measures (the David-Semmes problem). | added: The case of AD-regular measures is solved since, see sheet N046; for general measures see sheet N037. |
| `papers/P110.md` | note: duplicate of P082-Q1 / P086-Q1 / P091-Q1 / P104-Q1(b). | added: SOLVED since: yes (preprint of 24 September 2026, no human author named, unrefereed; proof checked twice by this project); see sheet N046. |
| `papers/P104.md` | This is the David-Semmes problem in higher codimension; see P082-Q1. | This is the David-Semmes problem in higher codimension; see P082-Q1 (solved since, sheet N046). |
| `papers/P046.md` | note=classical open problem (analogue of 3D Euler blow-up). | added: SOLVED since: finite-time blow-up occurs for smooth periodic data (L. Silvestre, preliminary version of 14 December 2026, unrefereed; proof checked twice by this project); see sheet N169. |
| `papers/P046.md` | - Q1/Q2: see P039 hints (still open as far as I know). | added: Q2 is solved since, see sheet N169. |
| `papers/P071.md` | note=duplicate of P046-Q2. | added: SOLVED since: finite-time blow-up occurs for smooth periodic data (L. Silvestre, preliminary version of 14 December 2026, unrefereed; proof checked twice by this project); see sheet N169. |
| `papers/P039.md` | only slightly supercritical and eventual-regularity results are known. | added: Since then the endpoint $\alpha=0$ is settled: finite-time blow-up occurs (preprint; proof checked twice by this project), see sheet N169. For $0<\alpha<\frac12$ see sheet N164. |
| `papers/P039.md` | - Q1: As far as I know still open (supercritical dissipative and inviscid SQG). | - Q1: As far as I know still open (supercritical dissipative and inviscid SQG; the inviscid case is solved since, see sheet N169). |
| `papers/P066.md` | note=Central open problem of chemical reaction network theory; open in dimension ≥ 3 at the time. | added: SOLVED since: yes, with boundedness and permanence (two manuscripts of 25 September and 5 October 2026 without named human authors, unrefereed; proofs checked twice by this project); see sheet N199. |
| `papers/P066.md` | later work proved it for "strongly endotactic" networks (see hints), leaving the general endotactic case. | added: SOLVED since: yes (M. Mislan, 17 October 2026; second proof by T. Correia, 13 December 2026; unrefereed preprints, proofs checked twice by this project); see sheet N200. |
| `papers/P066.md` | a counterexample in d = 3 for κ-variable endotactic systems would also settle it. | added: SOLVED since: yes, also for power-law systems with real exponents (M. Mislan, 17 October 2026; second proof by T. Correia, 13 December 2026; unrefereed preprints, proofs checked twice by this project); see sheet N201. |
| `papers/P066.md` | claims the full conjecture (check publication/acceptance status). | added: SOLVED since: yes; it follows from the solution of Q1 (proof checked twice by this project), see sheet N202. |
| `attributed/cnp-extended-permanence-conjecture.md` | **Status:** - **Extended Permanence Conjecture** (endotactic networks, time-varying rates): **OPEN**. Partial cases are known: | **Status (22 December 2026): SOLVED, all these conjectures are true (preprints).** The Extended Permanence Conjecture, and with it the Extended Persistence Conjecture: M. Mislan (17 October 2026, doi:10.5281/zenodo.23442568), Theorem 2.2, and, with a second proof, T. Correia (13 December 2026, doi:10.5281/zenodo.25154257), Theorem 1 and Proposition 6.1. Weakly reversible networks with constant rates: two manuscripts without named human authors of 25 September 2026 (doi:10.83295/uqxj-jw3d) and 5 October 2026 (doi:10.83295/22ah-eh9h). None of them is refereed; automated assistance is disclosed by the authors. The complete proofs were checked twice, independently, by this project. See the sheets N199–N202. The rest of this entry describes the state before these checks. **Status before:** - **Extended Permanence Conjecture** (endotactic networks, time-varying rates): **open**. Partial cases are known: |
| `attributed/nps-doubling-index-conjecture.md` | **Status: OPEN, both the strong and the weak form, for \(C^\infty\) metrics.** The weak form holds | **Status (22 December 2026): SOLVED for every closed smooth surface, both the strong and the weak form, with a constant that depends on the metric** (manuscript of 23 September 2026 without named human authors, unrefereed; proof checked twice by this project). A constant that does not depend on the metric is impossible. See the sheet N086. The rest of this entry describes the state before. **Status before: open, both the strong and the weak form, for \(C^\infty\) metrics.** The weak form holds |
| `ATTRIBUTED_INDEX.md` | \| OPEN (quasi-symmetry at fixed scale on smooth surfaces announced by Logunov–Nazarov, to appear) \| | \| SOLVED for closed smooth surfaces, with a constant depending on the metric (preprint of 2026, proof checked twice by this project; see sheet N086). The question on the scales is separate \| |
| `ATTRIBUTED_INDEX.md` | \| OPEN (2 species, strongly endotactic, single linkage class and first-order cases known; 2026 proposed proofs of the weakly reversible versions are unverified) \| | \| SOLVED (yes; preprints of 2026, proofs checked twice by this project; see sheets N199–N202) \| |
| `ATTRIBUTED_INDEX.md` | - **26 entries**: | - **26 entries** (the counts below are those of 6 December 2026; later changes of status are in the table): |
| `ATTRIBUTED_INDEX.md` | - Craciun–Nazarov–Pantea: there are unverified 2026 claims, from machine-generated preprints and Zenodo deposits. | - Craciun–Nazarov–Pantea: there are 2026 claims in unrefereed preprints; their proofs have been checked since, and the conjectures are recorded as solved. |
| `ATTRIBUTED_INDEX.md` | ex: one consequence (quasi-symmetry on smooth surfaces) is announced by Logunov–Nazarov but not yet published. | added: The conjecture itself is recorded as solved since (sheet N086). |

## 5. For the coordinator

1. **`gradient-curve-tail`.** If the exact order R^{3/2}(log R)^{1/4} is confirmed, five places have to follow: the last sentence of the abstract; Section 1.2, after Corollary 1.1; in Section 8 the note, the last sentence on the expected order, and the last sentence of the open problems. The present sentences stay true in any case.
2. **`sqg-gradient-growth`.** When the lower bound c(M/log M)^{1/2} for G(M) (second pass on N165, torus and plane) is on the sheet, the paper needs more than a status sentence: Theorem D is then superseded, Problem 8.2 is answered, Problem 8.1 loses its purpose, and the sentences in the abstract ("conditionally on ..."), in Section 1.4 ("We found no lower bound for G beyond G ≥ 1") and in Section 1.5 change.
3. **Further papers with outdated sentences that were recorded by others and are in nobody's order as far as I see:**
   - `jlm-constants` (N076): lines 117, 580, 584 (`targets/jlm-constants-2/AUDIT.md`);
   - `lp-boundary` (N218): lines 48, 154, 767–771 and the remarks around them;
   - `leja-complex` (N162): lines 99, 152, 155, 475–476, 739, 741, 799–804 (list of the recorder, `outdated_N162.md`);
   - `bellman-bump`, line 57, and `mini-observations`, lines 232–240 (N020, N021; `targets/separated-bumps/AUDIT.md`);
   - `lattice-lebesgue` (N223): lines 1061, 1064, 1449 (`targets/quasiperiodic-halos/AUDIT.md`).

