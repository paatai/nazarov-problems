# Literature check — target `abn-constant` (AB2), by Constructor A

Question: has anyone noted that the exponent constant in the Amrein–Berthier–Nazarov inequality is $\pi$ for intervals, not Nazarov's conjectured $\pi/2$? Has anyone discussed the conjecture, or computed $C(E,\Sigma)$ for intervals? The same check is done for the side results in `constructor_A.md`.

Normalization throughout is $\hat f(\lambda)=\int f e^{-2\pi i\lambda x}$, for which $1-\lambda_0\approx e^{-\pi|E||\Sigma|}$. In the angular normalization ($e^{-ix\xi}$, Slepian's $c$) the same fact reads $e^{-2c}$.

Tags:

- [read]: full text checked by us;
- [abstract/snippet]: only an abstract, search snippet or citing work was seen;
- [not accessed].

## 1. Verdicts

**V1. Main AB2 verdict: NEW AS FAR AS WE CAN TELL.** The claim is that Nazarov's conjectured $C\le A_\delta e^{(\pi/2+\delta)\mu(E)\mu(\Sigma)}$ is false, and that for intervals $C(E,\Sigma)=1/(1-\sqrt{\lambda_0(\frac\pi2|E||\Sigma|)})=e^{\pi|E||\Sigma|+O(\log|E||\Sigma|)}$, with sharp exponent $\pi$. No source found states the refutation, mentions Nazarov's $\pi/2$ remark, or gives the sharp interval exponent of the constant $C(E,\Sigma)$.

The result is, however, an **immediate corollary of classical facts**: the angle formula $C=1/(1-\cos\alpha)$, which is in Nazarov's paper itself, plus Fuchs's 1964 asymptotics $1-\lambda_0(c)\sim4\sqrt\pi c^{1/2}e^{-2c}$. A referee may consider it folklore. Closest references:

- **A. Kulikov**, *Sharp estimates for eigenvalues of localization operators before the plunge region*, arXiv:2603.07407v1 (8 Mar 2026), Remark 6.2 [read]. Kulikov uses Nazarov's normalization and $c=|I||J|$, and remarks of his truncated-Gaussian trial function: "the exponential $e^{-\frac{\pi TW}{2}}$ corresponds to $e^{-\frac\pi2c}$, which is twice worse than the estimate of Fuchs which gives $e^{-\pi c}$." This is the eigenvalue form of exactly our observation. It is not connected there to $C(E,\Sigma)$, to Amrein–Berthier constants, or to Nazarov's conjecture; Nazarov appears only in the acknowledgments.
- **Ph. Jaming**, habilitation *Contributions à l'analyse harmonique réelle et complexe et à ses applications* (Univ. d'Orléans, 2007; HAL tel-00161488), §2 on annihilating pairs, around p. 32 [read]. Quote: "En prenant $S=\Sigma=B(0,R)$ une boule centrée en 0 et $f$ une gaussienne, on voit que la constante optimale est de la forme $C(S,\Sigma)=ce^{\pi(|S||\Sigma|)^{1/d}}$. Cette question est encore ouverte en toute généralité. Mais, en dimension 1, Nazarov a démontré que $C(S,\Sigma)\le ce^{c|S||\Sigma|}$, ce qui donne la croissance optimale à la constante $c$ près." In $d=1$ the exponent written, $\pi$, coincides with the true value. But the stated reason (Gaussians on intervals) gives only $\pi/2$; prolates are not used; Nazarov's $\pi/2$ remark is not mentioned. So this is a loose statement, not a proof or a refutation.
- **S. Nitzan, J.-F. Olsen**, *A quantitative Balian–Low theorem*, J. Fourier Anal. Appl. 19 (2013); arXiv:1205.0163, eq. (2) [read]: $\int_{|t|\ge R}|g|^2+\int_{|\xi|\ge L}|\hat g|^2\ge Ce^{-ARL}\|g\|^2$, "This follows from [Fuchs]". The interval case is derived from Fuchs with an unspecified $A$.
- **V. Katsnelson**, *The truncated Fourier operator. I*, arXiv:0901.2555 (2009), Remark 1.5 [read]. He links Nazarov's inequality and Fuchs's asymptotics for $E=[-l,l]$. But he writes $1-\lambda_0\approx4\sqrt\pi\,l^{1/2}e^{-2l}$ and claims $\|F_E\|\le1-A(\varepsilon)e^{-(1+\varepsilon)\operatorname{mes}E}$. With both time and frequency restricted to $E$, the sinc parameter is $c=l^2$, so this is a scaling slip: it would contradict $1-\lambda_0(l^2)\approx e^{-2l^2}$. There is no discussion of $\pi/2$.
- **F. L. Nazarov**, the source paper, §2.2 (`data/pdf/arch_paper.tex` lines 1856–1968) [read]. It contains the angle formulas $C'=\cot^2\alpha$, $C=1/(1-\cos\alpha)$ and the Slepian–Pollak image of the unit ball, but no use of the prolate eigenvalue asymptotics.

**V2. Two-projection identity: KNOWN.** That is, $C=1/(1-\|P_EP_{\hat\Sigma}\|)$ and $C'=\gamma^2/(1-\gamma^2)$. It is in Nazarov 1993 §2.2 ("a simple exercise in geometry"), which also attributes the image of the unit ball to Slepian–Pollak; it is classical as the Landau–Pollak angle (1961). Our contributions are only the precise attainment statements in Proposition 2.1(e,f).

**V3. Explicit non-asymptotic bound $1-\lambda_0(c)\le10c\,e^{-2c}$ for $c\ge2$ (Kaiser–Bessel trial function): NEW AS FAR AS WE CAN TELL** as a stated inequality. The rate $e^{-2c}$ is classical asymptotically (Fuchs), and the Kaiser window and its closed-form transform are classical in signal processing. Known non-asymptotic bounds:

- Bonami–Jaming–Karoui 2021 give only $7c^{-1/2}e^{-c}$, i.e. exponent $\pi/2$ in Nazarov's normalization. This is insufficient for the refutation.
- Kulikov 2026, Theorems 1.6–1.7, gives two-sided bounds $1-\lambda_n\approx\exp(-\Theta(\frac{c-n}{\log(2c/(c-n))}))$ for $c>c_0$, with non-explicit constants.

**V4. Lower bound $1-\lambda_0(c)\ge e^{-2c}/(20(c+1))$ for $c\ge1$: KNOWN in substance.** An unrefereed 2026 preprint deposited on Zenodo (DOI 10.5281/zenodo.23261743, *Weil positivity on the window of width log 12, and a lower bound for the prolate eigenvalue defect*) proves in its Theorem N that $1-\lambda_0(c)\ge e^{-2(c+1)}/(4(c+1)(c+4))$ for all $c>0$ [read]. Its method is Slepian's identity $\lambda_0'=2\lambda_0\varphi_0(1)^2/c$ plus a comparison with $x^{-1/2}I_0(c\sqrt{1-x^2})$. It says "We do not claim that Theorem N is new". Fuchs's asymptotics give the same for $c\ge c_0$. Our harmonic-measure proof (Lemma 6.1 / Proposition 6.2) is different, but the statement is not new.

**V5. Corrected conjecture when one set is an interval: NEW AS FAR AS WE CAN TELL** as a stated corollary, conditional on an unrefereed preprint. The sharp statement is $C(E,\Sigma)\le C(I,J)$, hence $O((1+L)e^{\pi L})$. It follows in two lines from L. D. Abreu, M. Speckbacher, *Optimal concentration in the Paley–Wiener space*, arXiv:2607.19192v1 (21 Jul 2026), Theorem 1.1 [read], together with the angle formula. Their theorem resolves Donoho–Stark's 1989 interval-extremality conjecture; the previous range was $|\Omega||E|\le0.8$ (Donoho–Stark 1993) and $\le1$ (Baeza-Guasch 2023, arXiv:2307.04558). Their text contains no occurrence of "Nazarov", "Amrein" or "annihilat" (grep of the full text).

**V6. Unconditional exponent $2\pi$ when one set is an interval: NEW AS FAR AS WE CAN TELL.** This is Nazarov's periodization with the Turán lemma replaced by Erdélyi's Remez inequality for trigonometric polynomials: T. Erdélyi, *The sharp Remez-type inequality for even trigonometric polynomials on the period*, arXiv:1809.07466, published 2019 in the series Applied and Numerical Harmonic Analysis (DOI 10.1007/978-3-030-12277-5_9), Theorems 2.1 and 2.3 [abstract/snippet: statements read from the arXiv abstract and HTML page]. No source found combines the two.

**V7. Misprint in Nazarov's small-product display: NEW AS FAR AS WE CAN TELL.** The display reads "$\|f\|\le(1-m)^{-1/2}(\dots)$", which is inhomogeneous and false even when squared; the correct constant is $1/(1-\sqrt m)$. We found no correction in print. The same display is reproduced in an online mathematics Q&A thread (question no. 425190) [read, earlier session].

**V8. Implication from Jaming's 2011 Conjecture 1 ($d=1$) to the sharp corrected conjecture: NEW AS FAR AS WE CAN TELL**, but it is a trivial implication. Jaming states Conjecture 1 ⇒ Conjecture 2 only with unspecified constants, $C_de^{C_d(|S||\Sigma|)^{1/d}}$ [read].

## 2. Sources examined

| Source | What it says about the exponent / conjecture | Status |
|---|---|---|
| Nazarov 1993, Algebra i Analiz 5:4, 3–66 (St. Petersburg Math. J. 5 (1994) 663–717) | Constant $130e^{66\mu\mu}$; remark: $w<10.6$, conjecture $\pi/2$, Gaussian example | [read] (draft tex) |
| Ph. Jaming, *Nazarov's uncertainty principles in higher dimension*, J. Approx. Theory 149 (2007) 30–41; math/0612367 | Constant written as $Ce^{C\lvert S\rvert\lvert\Sigma\rvert}$; no prolates, no $\pi$ | [read] |
| Jaming, habilitation 2007 (HAL tel-00161488) | "constante optimale … $ce^{\pi(\lvert S\rvert\lvert\Sigma\rvert)^{1/d}}$" from Gaussians (quoted in V1) | [read] |
| Jaming, talk slides, 2010 workshop at Marne-la-Vallée, *Some annihilating pairs in Harmonic Analysis* | "Optimal: $C(S,\Sigma)\le ce^{(2\pi+\epsilon)(\lvert S\rvert\lvert\Sigma\rvert)^{1/d}}$", a loose identification of $R^2$ with $(\lvert S\rvert\lvert\Sigma\rvert)^{1/d}$ | [read, earlier session] |
| Jaming, *On the Fourier transform of the symmetric decreasing rearrangements*, Ann. Inst. Fourier 61 (2011); arXiv:0809.0604 | Theorem 5.1 (with a constant $\kappa_d$); Conjectures 1–2; constants unspecified | [read] |
| Bonami–Jaming–Karoui, J. Math. Phys. 62 (2021) 033511; arXiv:1804.01257 | (1.2)/Thm 3.2: $\lambda_n(c)\ge1-\frac7{\sqrt c}\frac{(2c)^n}{n!}e^{-c}$, for all $c>0$ and $n\le c/2.7$; (2.9) quotes Fuchs; cites Nazarov's 2000 Turán lemma, not the 1993 paper | [read] |
| W. H. J. Fuchs, J. Math. Anal. Appl. 9 (1964) 317–330 | $1-\lambda_n(c)\sim4\sqrt\pi8^nc^{n+1/2}e^{-2c}/n!$ (as quoted by BJK (2.9)) | [not accessed]; statement via BJK and Kulikov |
| D. Slepian, J. Math. and Phys. 44 (1965) 99–140 | Asymptotic expansions of prolates | [not accessed] |
| Kulikov 2026, arXiv:2603.07407 | Remark 6.2 (V1); Theorems 1.6–1.7; states Fuchs in Nazarov's normalization with $e^{-\pi c}$ | [read] |
| Kulikov–Larsen 2026, arXiv:2603.23832 | Eigenvalue counting, general sets $A=cA_0$, area laws; mentions Amrein–Berthier/Benedicks only for $\lambda_1<1$ | [read] (grep) |
| Kulikov 2023, arXiv:2306.12430 | Exponential closeness for $n<(1-\delta)c$; non-explicit rate | [read, earlier session] |
| Abreu–Speckbacher 2026, arXiv:2607.19192 | Theorem 1.1 (V5); same Fourier normalization | [read] |
| Zelent, arXiv:2610.01299 (2026); Garrido et al., arXiv:2609.02541 (2026) | Cite Abreu–Speckbacher's theorem | [abstract/snippet] |
| Katsnelson 2009, arXiv:0901.2555 | Remark 1.5 (V1), scaling slip | [read] |
| Nitzan–Olsen 2013, arXiv:1205.0163 | eq. (2) from Fuchs, unspecified $A$ | [read] |
| Lederman–Steinerberger, Integral Equations Operator Theory 87 (2017); arXiv:1605.03866 | Quotes Nazarov in the form $e^{-133\lvert S\rvert\lvert\Sigma\rvert}/133$ | [read] |
| Iosevich–Jaming–Mayeli, Acta Math. Hungar. (2026), DOI 10.1007/s10474-026-01589-9; arXiv:2502.13786 | Only $Ce^{C\lvert S\rvert\lvert\Sigma\rvert}$ | [read] |
| Ghobber–Jaming, *Strong annihilating pairs for the Fourier–Bessel transform*, J. Math. Anal. Appl. 377 (2011) | Calls Nazarov's estimate "optimal" (form only) | [read, earlier session] |
| arXiv:2010.11901 (2020 preprint) | "optimal up to the universal constant $c$" (form only) | [read, earlier session] |
| V. P. Havin, *On the uncertainty principle in harmonic analysis*, survey in *Twentieth Century Harmonic Analysis — A Celebration* (NATO Sci. Ser. II, 2001) | Nazarov's $c=A\exp(A\lvert S\rvert\lvert\Sigma\rvert)$; Gaussian $e^{-x^2/2}$ on $[-N,N]$ gives $c\ge\exp(A'\lvert S\rvert\lvert\Sigma\rvert)$; no value of $A'$ | [read, earlier session] |
| Havin–Jöricke, *The Uncertainty Principle in Harmonic Analysis*, Ergebnisse 28 (1994) | Predates or is contemporaneous with Nazarov 1993; checked only via 33 citing works that mention "prolate" | [not accessed] |
| Donoho–Stark, IEEE Trans. Inform. Theory 39 (1993) 257–260 | Rearrangement result for small products | [abstract/snippet] |
| Unrefereed 2026 preprint, Zenodo DOI 10.5281/zenodo.23261743 | Theorem N (V4); remarks that a bound $C^{-1}e^{-2Cc/\pi}$ follows from Nazarov–Jaming; no $\pi/2$ discussion | [read] |
| Online Q&A thread no. 425190 | Reproduces Nazarov's small-product display (V7) | [read, earlier session] |
| Erdélyi, arXiv:1809.07466 | Remez inequalities (V6); the sharp $T_{2n}(\sec(s/4))$ is open for general complex trigonometric polynomials | [abstract/snippet] |
| Gaillac–Gautier (stability/inverse problems) | Only use the Turán–Nazarov lemma | [read, earlier session] |
| Lissy (?), J. Differential Equations (2025), half-heat equation via prolates (OpenAlex W3183263451); Jaming–Powell math/0606396; Kovrijkine, Proc. AMS 129 (2001) (Logvinenko–Sereda) | Not examined in detail; topics unrelated to the exponent constant | [abstract/snippet] |
| Local repository: `data/pdf/*.txt` | No file mentions "prolate" | [read] |

## 3. Search log

### OpenAlex

About 31 requests in total, within the shared $0.10/day budget. **Nazarov 1993 is not indexed in OpenAlex**: it is absent from the 13 referenced works of Jaming 2007, and the Russian- and English-title searches return 0 hits. So "citing works of Nazarov 1993" were approximated by citing works of Jaming 2007, Havin–Jöricke, Fuchs 1964 and Slepian 1965.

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
| Fuchs 1964 (W2017465632) `cited_by` / Slepian 1965 (W18961980) `cited_by` | 109 / 287 | — |
| `cites:` Fuchs + "Nazarov" / + "annihilating" | 7 / 2 | Nitzan–Olsen, Katsnelson, BJK |
| `cites:` Slepian + "Nazarov" / + "annihilating" | 6 / 5 | same family |
| `fulltext.search` "Amrein Berthier prolate" | 23 | Kulikov 2026 ×2, Kulikov–Larsen, Lederman–Steinerberger, Jaming habilitation, Iosevich–Jaming–Mayeli, Jaming–Powell |
| `fulltext.search` "annihilating pair Fuchs prolate" | 45 | none (noise) |
| `cites:W2017465632` (Fuchs) + `fulltext.search` "uncertainty principle" | 26 | Nitzan–Olsen, Katsnelson, BJK, Kulikov 2023/2026, Kulikov–Larsen, Lederman–Steinerberger, Lissy 2025 |
| (earlier catalog) `fulltext` "Nazarov's inequality" / "Nazarov's theorem" | 200 / 34 | — |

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
| `ti:sinc AND ti:kernel AND au:Karoui` | 2 (BJK and a companion) |
| `ti:"quantitative Balian" AND au:Nitzan` | 1 (1205.0163) |

The first six rows come from the earlier catalog session (`catalog/openness/E1_uncertainty.md`).

### Web search

Seven queries, about 5 results each; the query strings are paraphrased here.

1. Sharp exponent of the Amrein–Berthier–Nazarov constant for intervals via prolates: no relevant hit.
2. "Nazarov" conjecture "π/2" uncertainty: no relevant hit.
3. Best Amrein–Berthier constant for intervals via $1-\lambda_0$ and the angle: irrelevant hits.
4. Havin–Jöricke, annihilating pairs, Nazarov constant: Havin's survey.
5. "strong annihilating pair" optimal constant intervals: Jaming's slides and habilitation.
6. Donoho–Stark 1993 rearrangement result: led through citing works (arXiv:2610.01299) to Abreu–Speckbacher 2026.
7. Erdélyi sharp Remez inequality for trigonometric polynomials: arXiv:1809.07466.

## 4. Caveats

- The Havin–Jöricke book and the original Fuchs and Slepian papers were not accessed. Russian-language literature after 1993 was not searched beyond OpenAlex title searches.
- A remark in some untraced source (lecture notes, theses) noting the $\pi$-vs-$\pi/2$ discrepancy cannot be excluded. Given Kulikov's Remark 6.2 and Jaming's habilitation, experts are evidently aware of $e^{-\pi|I||J|}$ for the eigenvalue. The novelty is only the explicit refutation of Nazarov's stated conjecture together with the sharp, non-asymptotic interval constant.
