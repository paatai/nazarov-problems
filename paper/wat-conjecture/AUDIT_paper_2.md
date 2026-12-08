# Paper audit 2: `paper/wat-conjecture/main.tex` (The WAT conjecture for composition operators)

**Status: IN PROGRESS** (verdict to be filled in)

Auditor: paper auditor 2 (independent; the other paper audit was not read).
Audited files: `paper/wat-conjecture/main.tex`, `main.pdf`, `STATUS.md` (as found on 2026-12-08).

## Referee read of the main proof (paper alone) — complete, no gap found so far

Every step below was re-derived independently from the paper's text and the stated classical theorems.

- (1.1)–(1.2), WAT iff all diagonals tend to 0: entries are \(\widehat{\varphi^{n+\alpha}}(n+\beta)=\widehat{\varphi^N}(N-k)\), \(N=n+\alpha\), \(k=\alpha-\beta\); uniform bound \(\|S^{*n}C_\varphi S^n\|\le\|C_\varphi\|\) plus density. Correct.
- Lemma 3.1 (identity \(\widehat{\varphi^n}(n-k)=\int_E\psi^n\zeta^k\,dm+o(1)\)): a.e. \(\varphi^n\bar\zeta^n=\psi^n\); the \(\mathbb T\setminus E\) part tends to 0 by dominated convergence since \(|\psi|<1\) a.e. there; \(\int_E\psi^n g\,dm=\int w^n d\lambda_g=\widehat{\lambda_g}(-n)\). Correct.
- Proposition 3.3 (Rajchman reduction): (i)⇔(ii) by positivity of \(\lambda_0\); (ii)⇒(iii) via \(\lambda_g\ll\lambda_0\), density of trigonometric polynomials in \(L^1(\lambda_0)\), \(\widehat{p\lambda_0}(j)=\sum a_i\widehat{\lambda_0}(j-i)\). Correct.
- Lemma 2.1: (a) contradiction argument gives \(J>c\) on a full neighbourhood; lower semicontinuity and openness of \(O_>\) follow. (b) \(E_{fin}\subset E\), formula \(\varphi'(\zeta)=\beta\bar\zeta\varphi(\zeta)\) (Julia–Carathéodory with the *unrestricted* lower limit, as in the cited form), \(E_{fin}=\bigcup_N\{\beta\le N\}\) is \(F_\sigma\), Borel measurability of \(\varphi'\). (c) trivial. Correct.
- Lemma 4.1 (null critical set): \(G=z\varphi'-\varphi\) has nontangential limit \((\beta-1)\varphi(\zeta)\) at every point of \(E_{fin}\); Lusin–Privalov needs only: \(F\) holomorphic (even meromorphic) in \(\mathbb D\), nontangential limit 0 at each point of a measurable set of positive measure. Hypotheses met (\(Z\) Borel). \(G\equiv0\Rightarrow\varphi=cz\), \(|c|=1\) from \(Z\subset E\neq\emptyset\). Correct.
- Lemma 4.2 (relative differentiability): \(\omega_j\) Borel (sup over rational \(r\)), finite, decreasing, \(\to0\); Lusin + Egorov + inner regularity give \(K\). The point \(z=(1-h)\zeta\) satisfies \(|z-\zeta_0|\le2h<3(1-|z|)\), so \(z\in\Gamma_3(\zeta_0)\); radial integral \(\varphi(\zeta)-\varphi(z)=\int_{1-h}^1\varphi'(r\zeta)\zeta\,dr\) is legitimate (bounded integrand, radial limit exists); the bound \(h(\Omega(h)+|\varphi'(\zeta)-\varphi'(\zeta_0)|)\) uses \(\zeta\in K\) and continuity of \(\varphi'|_K\). \(2h/\pi\le|\zeta-\zeta_0|\le h\) for \(h<1/2\). Correct.
- Lemma 4.3 (lower-Lipschitz push-forward): \(K_j\) closed (checked: limit of \(\zeta_0^{(i)}\in K_j\), each \(\zeta\in K\cap D(\zeta_0,1/j)\) eventually lies in \(D(\zeta_0^{(i)},1/j)\)); inverse on \(K_j\cap I\) is \(j\)-Lipschitz; the covering estimate (a set of chordal diameter \(d\le1\) lies in an arc of normalized length \(\arcsin(d/2)/\pi\le d/4\)) checked. Correct.
- Theorem 4.4: expansion \(\psi(\zeta)-\psi(\zeta_0)=(\beta_0-1)\varphi(\zeta_0)(\zeta\zeta_0)^{-1}(\zeta-\zeta_0)+o(|\zeta-\zeta_0|)\) re-derived; \(\varepsilon\)-argument correct.
- Lemma 5.1 (boxes/lenses where \(|\varphi(z)|<|z|\)): \(1-|\varphi(z)|>c(1-|z|)\ge1-|z|\) with \(c>1\) on \(\mathbb D\cap D(\zeta_0,\delta)\), \(\delta\le1/2\Rightarrow|z|>1/2\). Correct.
- Lemma 5.2 (conformal map of the lens): Möbius map to a sector of opening \(\alpha\in(0,\pi)\), power \(\pi/\alpha\) injective on the widened sector since \((\alpha+2\varepsilon)\pi/\alpha<2\pi\); extra part goes to arguments in \((-\varepsilon\pi/\alpha,0)\cup[\pi,\pi+\varepsilon\pi/\alpha)\), which avoids \(-i\) (pole of the Cayley map) because \(\varepsilon\pi/\alpha<\pi/2\); Taylor argument for (b) gives ratio \(\to1<2\). Correct.
- Lemma 5.3 (local Löwner): \(V=u\circ g\), \(V(0)=\int V^*\,dm\ge\int_{\tilde\Lambda^{-1}(L')}V^*\,dm\); at \(\zeta\in(E\cap L')\setminus N\) the radial limit of \(V\) at \(t=\tilde\Lambda^{-1}(\zeta)\) is \(f(\psi(\zeta))\) (nontangential approach by 5.2(b), nontangential limit = radial limit); change of variables with \(|\tilde\Lambda'|\le M(L')\) on the compact subarc; Harnack bound \(P(g(0),\xi)\le(1+|g(0)|)/(1-|g(0)|)\). Step 2: continuous \(f\) ⇒ open sets (monotone convergence) ⇒ Borel sets (outer regularity of \(m\)). Correct.
- Theorem 5.4: compact cover by half-radius arcs, \(L'_j\subset L_j\); (b) \(\sigma\)-compactness of \(O_>\). Correct. It states only the per-compact (source-side) bound; Remark 5.5(i) correctly explains that a locally bounded target density is false (automorphism example re-derived: \(\Theta_\psi'=\beta-1\), simple zero at \(\theta_+=\arccos a\), density \(\gtrsim|w-w_+|^{-1/2}\) on one side).
- Covering \(E\subset E_{fin}\cup(E\cap O_>)\) and proof of Theorem A: correct.
- Corollary B: maximum principle split (unimodular constant / self-map); rotation gives \(\omega^n\). Correct.

## Plan / log
1. Referee read — done (above).
2. Numerical spot checks — next.
3. Items beyond the verified list (from `STATUS.md`).
4. Citations (sources in /tmp only) — partly done (below).
5. Scope and hygiene; clean build in a /tmp copy; md5 values.
6. Comparison with the verified scope in `targets/wat-conjecture/`.

## Citation log (so far)
- All 14 DOIs resolve (registry metadata: titles, authors, volumes, pages match).
- Nazarov–Shapiro preprint (dated December 1, 2005, 21 pp., author-hosted): WAT Conjecture text verbatim on p. 8 immediately after Prop. 2.1; the absolute-continuity sentence verbatim on p. 10 after the proof of Thm 2.2; Thm 2.2 (MWAT, Wiener's mass-point theorem, "no mass point"); Remark (c) (nontrivial rotations not WAT); Prop. 2.1; Prop. 2.3 (stated for an open *subset* \(V\); analytic continuation by reflection in the proof); Cor. 2.4; Prop. 3.1; §3 (Theorems 3.3, 3.4). All match, with two precision points (see fixes C1, C2).
- Nazarov's problem list (archived 2008-08-28): quote of problem 10 verbatim.
- Abi-Khuzam 2019 preprint: p. 2 quote verbatim; (1.2) is attributed there to Shapiro 2007; "only available when k = 0" for Shayya's measure; constants depend on \(\varphi(0)\); Shayya's conjecture statement matches the paper's §9 paraphrase; half-space definition (in \(d=1\) only \(\{\xi>0\}\), \(\{\xi<0\}\)).
- Shapiro's notes (Feb 9, 2012): "Open Problem [NS, page 8]"; \(d_n=O(1/\sqrt n)\) for \(\exp((z+1)/(z-1))\) by van der Corput. Match.
- Harmonic function theory book (2nd ed.): 1.17, Thm 6.13(b), Cor 6.15, Thm 6.39, Thm 6.42 match their uses.
- Lagrange inversion survey (arXiv v1 of the cited journal paper): (2.1.4) is exactly the quoted identity.
- DLMF 18.12.13: Laguerre generating function, matches with \(\alpha=-1\).
