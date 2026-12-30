# Literature check — target `abn-constant` (AB2), by Constructor A

Question: has anyone noted that the exponent constant in the Amrein–Berthier–Nazarov inequality is $\pi$ for intervals, not Nazarov's conjectured $\pi/2$? Has anyone discussed the conjecture, or computed $C(E,\Sigma)$ for intervals? The same check is done for the side results in `constructor_A.md`.

Normalization throughout is $\hat f(\lambda)=\int fe^{-2\pi i\lambda x}$, for which $1-\lambda_0\approx e^{-\pi|E||\Sigma|}$. In the angular normalization ($e^{-ix\xi}$, Slepian's $c$) the same fact reads $e^{-2c}$.

Tags:

- [read]: the relevant passage was checked by us in the full text;
- [abstract/snippet]: only an abstract, search snippet or citing work was seen;
- [not accessed].

## 1. Verdicts

**V1. Main AB2 verdict: NEW AS FAR AS WE CAN TELL.** The claim is that Nazarov's conjectured $C\le A_\delta e^{(\pi/2+\delta)\mu(E)\mu(\Sigma)}$ is false, and that for intervals $C(E,\Sigma)=1/(1-\sqrt{\lambda_0(\frac\pi2|E||\Sigma|)})=e^{\pi|E||\Sigma|+O(\log|E||\Sigma|)}$, with sharp exponent $\pi$.

We found no source that refutes the conjecture or mentions Nazarov's $\pi/2$ remark. The prevailing statement in the literature is that Gaussians on balls show the optimal form, and in $d=1$ Gaussians give only exponent $\pi/2$. The one source that writes exponent $\pi$ for the one-dimensional constant (Jaming's habilitation) justifies it by Gaussians.

The result is, however, an **immediate corollary of classical facts**: the angle formula $C=1/(1-\cos\alpha)$, which is in Nazarov's paper itself, plus Fuchs's 1964 asymptotics $1-\lambda_0(c)\sim4\sqrt\pi c^{1/2}e^{-2c}$. A referee may consider it folklore. Closest references:

- **A. Kulikov**, *Sharp estimates for eigenvalues of localization operators before the plunge region*, arXiv:2603.07407v1 (8 Mar 2026), Remark 6.2 [read]. Kulikov uses Nazarov's normalization and $c=|I||J|$. About his truncated-Gaussian trial function he writes: "the exponential $e^{-\frac{\pi TW}{2}}$ corresponds to $e^{-\frac\pi2c}$, which is twice worse than the estimate of Fuchs which gives $e^{-\pi c}$." This is the eigenvalue form of exactly our observation. It is not connected there to $C(E,\Sigma)$, Amrein–Berthier constants or Nazarov's conjecture; Nazarov appears only in the acknowledgments.
- **Ph. Jaming**, habilitation *Contributions à l'analyse harmonique réelle et complexe et à ses applications*, Univ. d'Orléans (2007), HAL tel-00161488, p. 31 [read]. Quote: "En prenant $S=\Sigma=B(0,R)$ une boule centrée en 0 et $f$ une gaussienne, on voit que la constante optimale est de la forme $C(S,\Sigma)=ce^{\pi(|S||\Sigma|)^{1/d}}$. Cette question est encore ouverte en toute généralité. Mais, en dimension 1, Nazarov a démontré que $C(S,\Sigma)\le ce^{c|S||\Sigma|}$, ce qui donne la croissance optimale à la constante $c$ près." In $d=1$ the exponent written, $\pi$, happens to be the true value. But the stated reason (Gaussians on intervals) gives only $\pi/2$, prolates are not used, and Nazarov's $\pi/2$ remark is not mentioned. It is a loose statement, not a proof or a refutation.
- **S. Nitzan, J.-F. Olsen**, *A quantitative Balian–Low theorem*, J. Fourier Anal. Appl. 19 (2013); arXiv:1205.0163, eq. (2) [read]. They state $\int_{|t|\ge R}|g|^2+\int_{|\xi|\ge L}|\hat g|^2\ge Ce^{-ARL}\|g\|^2$, "This follows from [Fuchs]". This is the interval case derived from Fuchs, with unspecified $A$.
- **V. Katsnelson, R. Machluf**, *The truncated Fourier operator. I*, arXiv:0901.2555 (2009), Remark 1.5 [read]. They link Nazarov's inequality and Fuchs's asymptotics for $E=[-l,l]$, with both time and frequency restricted to $E$. They write $1-\lambda_0(l)\approx4\sqrt\pi\,l^{1/2}e^{-2l}$ and deduce (1.19), $\|\mathscr F_E\|\le1-A(\varepsilon)e^{-(1+\varepsilon)\operatorname{mes}E}$. Their kernel $\frac1\pi\frac{\sin l(t-\tau)}{t-\tau}$ on $[-l,l]$ has sinc parameter $c=l^2$, not $l$. So this is a scaling slip, and (1.19) is false for large $l$, since $1-\lambda_0(l^2)\approx4\sqrt\pi\,l\,e^{-2l^2}$. There is no discussion of the exponent constant.
- **F. L. Nazarov**, the source paper, §2.2 (`data/pdf/arch_paper.tex` lines 1856–1968) [read]. It contains the angle formulas $C'=\cot^2\alpha$ and $C=1/(1-\cos\alpha)$, but does not use the prolate eigenvalue asymptotics.

The belief that Gaussians are extremal is repeated in the following [read]. None of them gives a value of the 1-D exponent constant except where noted.

- Jaming 2007: "the expected optimal which is thought to be obtained by taking $S,\Sigma$ balls of radius $R$ and $f$ a Gaussian function, which gives $C(S,\Sigma)=Ce^{CR^2}=e^{C(|S||\Sigma|)^{1/d}}$".
- Havin's 2001 survey: the Gaussian $e^{-x^2/2}$ on $S=\Sigma=[-N,N]$ gives $c\ge\exp(A_0|S||\Sigma|)$.
- Jaming's 2010 talk slides: "Optimal: $C(S,\Sigma)\le ce^{(2\pi+\varepsilon)(|S||\Sigma|)^{1/d}}$", obtained from the Gaussian bound $ce^{(2\pi+\varepsilon)R^2}$ by identifying $R^2$ with $(|S||\Sigma|)^{1/d}$. Read literally in $d=1$, its exponent $2\pi$ is compatible with our $\pi$.
- The online Q&A thread of V7: "One can check the sharpness of $C$ by choosing $f$ Gaussian and $S,\Sigma$ balls".

**V2. Two-projection identity: KNOWN.** That is, $C=1/(1-\|P_EP_{\hat\Sigma}\|)$ and $C'=\gamma^2/(1-\gamma^2)$. It is in Nazarov 1993 §2.2 ("a simple exercise in geometry"); the angle between the two subspaces is classical (Landau–Pollak 1961). Our only additions are the precise attainment statements in Proposition 2.1(e,f).

**V3. Explicit non-asymptotic bound $1-\lambda_0(c)\le10c\,e^{-2c}$ for $c\ge2$: KNOWN IN SUBSTANCE, with a sharper power, in an unrefereed preprint.** The source is an unrefereed 2026 preprint deposited on Zenodo (DOI 10.5281/zenodo.23282841, version 2 of 10 Oct 2026, *A non-asymptotic bound with the sharp power of c for the eigenvalue defect $1-\lambda_n(c)$ of time and frequency limiting*), Theorem 1 [read]. In our normalization (kernel $\sin c(x-y)/(\pi(x-y))$ on $[-1,1]$) it states: for $n\in\{0,\dots,4\}$ and $c\ge10\pi$, $1-\lambda_n(c)\le C_nc^{n+1/2}e^{-2c}$, with $C_0=18.34$.

- Its constants are established with ball arithmetic (computer-assisted).
- It states "We did not find a rigorous non-asymptotic bound with the rate $e^{-2c}$ in the literature."
- It does not mention Nazarov, Amrein–Berthier or annihilating pairs (grep of the full text).

So our §5 bound is not new as an $e^{-2c}$ bound. What remains ours is a one-page, computer-free proof with a single explicit trial function, the Kaiser–Bessel window, valid from $c\ge2$, with power $c$ instead of $c^{1/2}$ [NEW AS FAR AS WE CAN TELL as a proof; minor]. The Kaiser window and its closed-form transform are classical in signal processing.

Earlier non-asymptotic bounds are weaker:

- Bonami–Jaming–Karoui 2021 give $7c^{-1/2}e^{-c}$, exponent $\pi/2$ in Nazarov's normalization, which is insufficient for the refutation;
- Kulikov 2026, Theorems 1.6–1.7, gives two-sided bounds $\exp(-\Theta(\frac{c-n}{\log(2c/(c-n))}))$ for $c>c_0$, in his normalization, with non-explicit constants.

**V4. Lower bound $1-\lambda_0(c)\ge e^{-2c}/(20(c+1))$ for $c\ge1$: KNOWN IN SUBSTANCE.** An unrefereed 2026 preprint by the same author (Zenodo DOI 10.5281/zenodo.23261743, *Weil positivity on the window of width log 12, and a lower bound for the prolate eigenvalue defect*) proves in its Theorem N that $1-\lambda_0(c)\ge e^{-2(c+1)}/(4(c+1)(c+4))$ for all $c>0$ [read]. Its method is Slepian's identity plus a comparison of the ground state with $x^{-1/2}I_0(c\sqrt{1-x^2})$, and it says "We do not claim that Theorem N is new". Fuchs's asymptotics give the same for $c\ge c_0$. Our harmonic-measure proof (Lemma 6.1 / Proposition 6.2) is different, but the statement is not new.

**V5. Corrected conjecture when one set is an interval: NEW AS FAR AS WE CAN TELL**, as a stated corollary, conditional on an unrefereed preprint. The sharp statement is $C(E,\Sigma)\le C(I,J)$, hence $O((1+L)e^{\pi L})$. It follows in two lines from the angle formula and L. D. Abreu, M. Speckbacher, *Optimal concentration in the Paley–Wiener space*, arXiv:2607.19192v1 (21 Jul 2026), Theorem 1.1 [read].

Their theorem confirms Donoho–Stark's interval-extremality conjecture of 1989. The previous ranges were $|\Omega||E|\le0.8$ (Donoho–Stark 1993) and $|\Omega|\operatorname{diam}(E)\le1$ (Baeza-Guasch, arXiv:2307.04558v2, August 2026; version 1 claimed $|\Omega||E|\le1$, but version 2 says that a lemma in its proof is false). Their text has no occurrence of "Nazarov", "Amrein" or "annihilat" (grep of the full text).

**V6. Unconditional exponent $2\pi$ when one set is an interval: NEW AS FAR AS WE CAN TELL.** The method is Nazarov's random periodization with his Turán lemma replaced by Erdélyi's Remez inequality for trigonometric polynomials. The inequality is in T. Erdélyi, *The sharp Remez-type inequality for even trigonometric polynomials on the period*, arXiv:1809.07466; published 2019 in the series Applied and Numerical Harmonic Analysis, DOI 10.1007/978-3-030-12277-5_9, Theorems 2.1 and 2.3 [abstract/snippet: statements read from the arXiv abstract page]. No source found combines the two.

**V7. Misprint in Nazarov's small-product display: NEW AS FAR AS WE CAN TELL.** The display reads "$\|f\|\le(1-m)^{-1/2}(\dots)$", which is inhomogeneous; the squared form is also false (`constructor_A.md` §11), and the correct constant is $1/(1-\sqrt m)$. We found no correction in print.

The squared form, $\|f\|_2^2\le(1-|S||\Sigma|)^{-1/2}(\int_{S^c}|f|^2+\int_{\Sigma^c}|\hat f|^2)$, is reproduced as Nazarov's in the answer to an online mathematics Q&A thread, *Constant in Amrein-Berthier uncertainty principle* (question no. 425190, asked 2022) [read]. That thread asks for the behaviour of $C-1$ as $|S||\Sigma|\to0$. For intervals the answer is $C-1\sim\sqrt{|S||\Sigma|}$, by `constructor_A.md` §11(iii).

**V8. Jaming's 2011 Conjecture 1 ($d=1$) implies the sharp corrected conjecture: NEW AS FAR AS WE CAN TELL**, but the implication is trivial. Jaming shows Conjecture 1 ⇒ Conjecture 2 only with unspecified constants, $\|\varphi\|^2\le C_de^{C_d(|S||\Sigma|)^{1/d}}(\dots)$ [read].

## 2. Sources examined

| Source | Relevant content | Status |
|---|---|---|
| F. L. Nazarov, Algebra i Analiz 5:4 (1993) 3–66; St. Petersburg Math. J. 5 (1994) 663–717 | Constant $130e^{66\mu\mu}$; remark with $w<10.6$; conjecture $\pi/2$ from the Gaussian | [read] (draft tex) |
| Ph. Jaming, *Nazarov's uncertainty principles in higher dimension*, J. Approx. Theory 149 (2007) 30–41; math/0612367 | Constant in the form $Ce^{C\lvert S\rvert\lvert\Sigma\rvert}$; Gaussians on balls "expected optimal" (V1) | [read] |
| Jaming, habilitation 2007, HAL tel-00161488 | p. 31 quote (V1) | [read] |
| Ph. Jaming, talk slides *Some annihilating pairs in Harmonic Analysis*, Marne-la-Vallée, May 2010 | "Optimal Theorem?" frame (V1) | [read] |
| Ph. Jaming, *On the Fourier transform of the symmetric decreasing rearrangements*, Ann. Inst. Fourier 61 (2011), DOI 10.5802/aif.2597; arXiv:0809.0604 | Theorem 5.1 (constant $\kappa_d$); Conjectures 1–2 (V8); same Fourier normalization | [read] |
| A. Bonami, Ph. Jaming, A. Karoui, *Non-asymptotic behavior of the spectrum of the sinc-kernel operator and related applications*, J. Math. Phys. 62 (2021) 033511; arXiv:1804.01257 | (1.2)/Thm 3.2: $\lambda_n(c)\ge1-\frac7{\sqrt c}\frac{(2c)^n}{n!}e^{-c}$ for $c>0$, $n\le c/2.7$; (2.9) quotes Fuchs | [read] |
| W. H. J. Fuchs, J. Math. Anal. Appl. 9 (1964) 317–330 | $1-\lambda_n(c)\sim4\sqrt\pi8^nc^{n+1/2}e^{-2c}/n!$ | [not accessed]; statement via BJK (2.9), Kulikov 2026, and both Zenodo preprints, which agree |
| D. Slepian, J. Math. and Phys. 44 (1965) 99–140 | Prolate asymptotics | [not accessed] |
| Kulikov 2026, arXiv:2603.07407 | Remark 6.2 (V1); Theorems 1.6–1.7 (V3) | [read] |
| A. Kulikov, M. D. Larsen, arXiv:2603.23832 (2026) | Eigenvalue distribution for $A=cA_0$; Amrein–Berthier/Benedicks cited only for $\lambda_1<1$ | [read] |
| A. Kulikov, arXiv:2306.12430 (2023) | $\lambda_n(c)\ge1-\gamma^c$ for $n<(1-\delta)c$; non-explicit $\gamma$ | [read] |
| Unrefereed 2026 preprint, Zenodo DOI 10.5281/zenodo.23282841 | Theorem 1 (V3) | [read] |
| Unrefereed 2026 preprint, Zenodo DOI 10.5281/zenodo.23261743 | Theorem N (V4); notes that Nazarov–Jaming give $1-\lambda_0\ge C^{-1}e^{-2Cc/\pi}$ with unspecified $C$ | [read] |
| Abreu–Speckbacher, arXiv:2607.19192 (2026) | Theorem 1.1 (V5) | [read] |
| Zelent, arXiv:2610.01299; Garrido et al., arXiv:2609.02541 (2026) | Cite Abreu–Speckbacher | [abstract/snippet] |
| D. L. Donoho, P. B. Stark, IEEE Trans. Inform. Theory 39 (1993) 257–260; O. Baeza-Guasch, arXiv:2307.04558 | Interval extremality for small products (Baeza-Guasch: for sets of small diameter) | [abstract/snippet] |
| Katsnelson–Machluf, arXiv:0901.2555 | Remark 1.5 (V1) | [read] |
| Nitzan–Olsen, arXiv:1205.0163 | eq. (2) (V1) | [read] |
| R. R. Lederman, S. Steinerberger, *Stability estimates for truncated Fourier and Laplace transforms*, Integral Equations Operator Theory (2017), DOI 10.1007/s00020-017-2364-z; arXiv:1605.03866 | Quotes Nazarov as $\ge\frac{e^{-133\lvert S\rvert\lvert\Sigma\rvert}}{133}$ | [read] |
| A. Iosevich, Ph. Jaming, A. Mayeli, *Uncertainty principle, annihilating pairs and Fourier restriction*, Acta Math. Hungar. (2026), DOI 10.1007/s10474-026-01589-9; arXiv:2502.13786 | Nazarov's constant "of the form $Ce^{C\lvert S\rvert\lvert\Sigma\rvert}$" | [read] |
| S. Ghobber, Ph. Jaming, *Strong annihilating pairs for the Fourier–Bessel transform*, J. Math. Anal. Appl. 377 (2011) | "the optimal estimate of $C$ … was obtained by F. Nazarov ($d=1$)" (form only) | [read] |
| M. Egidi, A. Seelmann, *An abstract Logvinenko–Sereda type theorem for spectral subspaces*, arXiv:2010.11901 | Nazarov's $ce^{c\lvert S\rvert\lvert E\rvert}$ "optimal up to the universal constant $c>0$" (form only) | [read] |
| V. P. Havin, *On the uncertainty principle in harmonic analysis*, in *Twentieth Century Harmonic Analysis — A Celebration*, NATO Sci. Ser. II 33 (2001) 3–29 | "c = A exp A\|S\|\|Σ\|"; Gaussian gives $c\ge\exp A_0\lvert S\rvert\lvert\Sigma\rvert$; $c\to1$ as $\lvert S\rvert\lvert\Sigma\rvert\to0$ | [read] |
| A. Bonami, B. Demange, *A survey on uncertainty principles related to quadratic forms*, Collect. Math. Vol. Extra (2006) | Nazarov's $C=C_0e^{C_1\lvert E\rvert\lvert\Sigma\rvert}$; higher dimensions "not yet solved" | [read] |
| V. Havin, B. Jöricke, *The Uncertainty Principle in Harmonic Analysis*, Ergebnisse 28 (1994) | — | [not accessed]; only its 33 citing works mentioning "prolate" were screened |
| Online Q&A thread no. 425190 (2022) | V7 | [read] |
| Erdélyi, arXiv:1809.07466 | Theorems 2.1, 2.3 and open problem (1.2) (V6) | [abstract/snippet] |
| C. Gaillac, E. Gautier, arXiv:1905.06584 and arXiv:1905.11338 | Use only Nazarov's 2000 Turán lemma | [read] |
| P. Lissy, J. Differential Equations (2025), DOI 10.1016/j.jde.2025.113306 (half-heat equation, prolates); the Jaming–Powell hit of the OpenAlex query "Amrein Berthier prolate"; O. Kovrijkine, Proc. AMS 129 (2001) | Topics unrelated to the exponent constant | [abstract/snippet] |
| Local repository `data/pdf/*.txt` | No file mentions "prolate" | [read] |

## 3. Search log

### OpenAlex

About 31 requests in total, within the shared $0.10/day budget. **Nazarov 1993 is not indexed in OpenAlex**: it is absent from the 13 referenced works of Jaming 2007, and both the Russian- and English-title searches return 0. So "citing works of Nazarov 1993" were approximated by the citing works of Jaming 2007, Havin–Jöricke, Fuchs 1964 and Slepian 1965.

| Query | Hits | Relevant hits |
|---|---|---|
| `fulltext.search` "Nazarov local estimates exponential polynomials" | 1480 | (too broad) |
| `title.search` "local estimates exponential polynomials uncertainty" | 0 | — |
| `search` "Nazarov local estimates exponential polynomials uncertainty principle type" | 374 | top hit Jaming 2007 (W2021639831) |
| Jaming 2007 `referenced_works` | 13 | Nazarov 1993 absent |
| `search` "Nazarov exponential polynomials", 1993–1995 | 11 | none |
| `title.search`, Russian title and English variant | 0 / 0 | — |
| `cites:W2021639831` (Jaming 2007) | 113 | — |
| `cites:W2021639831` + `fulltext.search:prolate` | 7 | BJK 2021, Kulikov, Lederman–Steinerberger; none mention $\pi/2$ |
| `cites:W4246486153` (Havin–Jöricke) + `fulltext.search:prolate` | 33 | none on the exponent constant |
| `fulltext.search` "Nazarov prolate" | 131 | none on the exponent constant |
| Fuchs 1964 (W2017465632) / Slepian 1965 (W18961980) `cited_by_count` | 109 / 287 | — |
| `cites:` Fuchs + "Nazarov" / + "annihilating" | 7 / 2 | Nitzan–Olsen, Katsnelson–Machluf, BJK |
| `cites:` Slepian + "Nazarov" / + "annihilating" | 6 / 5 | same family |
| `fulltext.search` "Amrein Berthier prolate" | 23 | Kulikov 2026, Kulikov–Larsen, Lederman–Steinerberger, Jaming habilitation, Iosevich–Jaming–Mayeli, Jaming–Powell |
| `fulltext.search` "annihilating pair Fuchs prolate" | 45 | none (noise) |
| `cites:` Fuchs + `fulltext.search` "uncertainty principle" | 26 | Nitzan–Olsen, Katsnelson–Machluf, BJK, Kulikov 2023/2026, Kulikov–Larsen, Lederman–Steinerberger, Lissy 2025 |
| (earlier catalog) `fulltext.search` "Nazarov's inequality" / "Nazarov's theorem" | 200 / 34 | — |

### arXiv API

| Query | Hits |
|---|---|
| `abs:"annihilating pair"` | 22 |
| `abs:"Amrein-Berthier"` | 10 |
| `abs:Nazarov AND abs:"uncertainty principle"` | 12 |
| `abs:prolate AND abs:annihilating` | 8 |
| `abs:"strong annihilating"` | 12 |
| `ti:Nazarov AND ti:"uncertainty principles"` | 1 (Jaming 2007) |
| `abs:"annihilating pair" AND abs:prolate` | 0 |
| `all:Nazarov AND all:prolate AND all:uncertainty` | 0 |
| `abs:"Amrein-Berthier" AND abs:constant` | 0 |
| `abs:annihilating AND abs:"sharp constant"` | 1 (irrelevant) |
| `ti:sinc AND ti:kernel AND au:Karoui` | 2 |
| `ti:"quantitative Balian" AND au:Nitzan` | 1 (1205.0163) |
| `id_list=0901.2555,2010.11901` (author check) | 2 |

The first six rows come from the earlier catalog session (`catalog/openness/E1_uncertainty.md`).

### Web search and direct fetches

Eight web searches, about 5 results each; the query strings are paraphrased here.

1. Sharp exponent of the Amrein–Berthier–Nazarov constant for intervals via prolates: no relevant hit.
2. "Nazarov" conjecture "π/2" uncertainty: no relevant hit.
3. Best Amrein–Berthier constant for intervals via $1-\lambda_0$ and the angle: irrelevant hits.
4. Havin–Jöricke, annihilating pairs, Nazarov constant: Havin's survey, Jaming's slides.
5. "strong annihilating pair" optimal constant intervals: Jaming's slides and habilitation, Ghobber–Jaming.
6. Donoho–Stark 1993 rearrangement result: led through citing works (arXiv:2610.01299) to Abreu–Speckbacher 2026.
7. Erdélyi sharp Remez inequality for trigonometric polynomials: arXiv:1809.07466.
8. Havin survey, Nazarov constant, Gaussian: the full text of Havin 2001.

Direct fetches:

- the Zenodo API record and PDF of DOI 10.5281/zenodo.23282841, found as reference [12] of the preprint 10.5281/zenodo.23261743;
- the Q&A thread no. 425190.

## 4. Caveats

- The Havin–Jöricke book and the original Fuchs and Slepian papers were not accessed. Russian-language literature after 1993 was searched only through OpenAlex title searches.
- A remark in some untraced source (lecture notes, theses) noting the $\pi$-vs-$\pi/2$ discrepancy cannot be excluded. Given Kulikov's Remark 6.2 and both 2026 Zenodo preprints, experts are evidently aware of the $e^{-\pi|I||J|}$ rate for the eigenvalue. What is new as far as we can tell is only the explicit link to Nazarov's constant: the refutation of his stated conjecture and the sharp, non-asymptotic interval bounds for $C$ and $C'$.
- Both Zenodo preprints and Abreu–Speckbacher are unrefereed. Our main theorem uses none of them; they enter only V3–V5 and the conditional §12.1.
