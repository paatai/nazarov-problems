# Hostile audit (with literature-novelty duty) — dirichlet-convex (N137 / P006-Q3)

Curated by Paata Ivanisvili. Hostile auditor's report, 2026-12-07. Audited version: `constructor_A.md` "Version 2 (2026-12-07; adds §6A,
Theorem G ...)", ledger `NOTE.md` §6 (D1–D9). Scratch code: `code_audit/`. Status: IN PROGRESS (saved incrementally).

## 0. Summary of verdicts (filled at the end)

(pending)

## 1. Theorem B (centred ellipses) — line-by-line

Working notes (first full pass done; no error found so far):
- Lemma S(a): Poisson with $G(x)=g(x)e(x\cdot\xi)$, $\widehat G(n)=\widehat g(n-\xi)$, $\widehat g=\widehat{\chi_{\lambda W}}\,\widehat\varphi(\varepsilon\cdot)$, $\widehat{\chi_{\lambda W}}(\eta)=\widetilde{\mathcal D}_\lambda(-\eta)$, $n\to-n$, $\widehat\varphi$ even. OK.
- Lemma S(b): Parseval; $g(k)=\chi(k)$ off the $\varepsilon$-neighbourhood of $\partial\lambda W$; graph count ($|n-f(m)|<2\varepsilon$ since $|F'|\le1$; end
  integers $\le2$; $4\varepsilon\le\frac12$ so $\le1$ admissible $n$); Erdős–Turán as in Kuipers–Niederreiter Thm 2.5 (extreme discrepancy; constants
  $6/(H+1)$, $4/\pi$, harmless $1/h-1/(H+1)\le1/h$); van der Corput Titchmarsh Thm 5.9 needs $f''$ of constant sign (true: $F''$ continuous,
  $|F''|\ge\kappa_->0$) and $\beta\ge\alpha+1$ (true for large $\lambda$); $r=\ell\kappa_-/\lambda$, $\kappa=2^{3/2}\kappa_+/\kappa_-$; $H=\lceil\lambda^{1/3}\rceil$. OK.
- Lemma U(a),(b): OK (Fejér means uniform on compact $K\times\mathbb T^N$; only frequencies in $\mathcal C$; (a) for each $c\in\mathcal C\setminus0$).
- Lemma B0: $\widetilde{\mathcal D}_\lambda=\lambda^2\widehat{\chi_E}(-\lambda\xi)$; (F3) via $E=M^{-1/2}B$; constants $\frac{\lambda|E|}{\pi h}\sqrt{\frac{2}{2\pi^2\lambda h}}=\lambda^{1/2}\frac{|E|}{\pi^2}h^{-3/2}$. OK.
- Lemma B3: $\Omega$ connected (plane minus finitely many points); analytic continuation argument; $h$ not differentiable at $0$. OK.
- Theorem B(i),(ii),(iii): see §1.5 (written below).

## 2. Corollary C — constants recomputed
All constants recomputed with 30-digit arithmetic (`code_audit/constants.py`, output `constants_out.txt`): $B(\frac12,\frac14)=5.244115$,
$\frac2{\pi^2}2\sqrt2B=3.005713$, $\frac{4\sqrt2}\pi=1.800633$, $\frac2{\pi\sqrt6}=0.259899$, ratio $0.0864683\ge0.0864$, $\frac{16\zeta(3)}{\pi^2}=1.948701$,
$\frac{32\zeta(2)}{\pi^2}=\frac{16}3$, $\sqrt{16/3}=2.309401$, $2\sqrt{16\zeta(3)/\pi^2}=2.791918$, $\frac{2\sqrt3}\pi=1.102658$, $\frac\pi{2\sqrt2}=1.110721$,
$\frac{5.101319}{\sqrt2\cdot1.800633}=2.003283$, sum $3.114004\le3.12$, $\frac{1.102658}{\sqrt2\cdot1.800633}=0.433013\le0.434$. All correct.

## 3. Numerics (evidence only)
Independent code `code_audit/direct.py` (column sums + FFT; $\widetilde L$ by a radial 1D formula), validated against brute force
(`brute_check.py`, agreement $10^{-4}$). Exact aspect ratio, $\lambda=Y+0.37$, $b=1$:

| $a/b$ | $L/\widetilde L$ at $\lambda=25.37,50.37,100.37,200.37$ | $L/\sqrt\lambda$ at $\lambda=100.37,200.37$ |
|---|---|---|
| 1 | 1.0988, 1.0937, 1.0905, 1.0887 | 2.0153, 2.0308 |
| 4 | 1.1578, 1.1528, 1.1511, 1.1488 | 2.7374, 2.7519 |
| 16 | 1.3037, 1.2981, 1.2945, 1.2923 | 3.4478, 3.4642 |
| 64 | 1.4936, 1.4854, 1.4803, 1.4767 | 4.1549, 4.1702 |

Oversampling 4 vs 8: $\le0.05\%$. Model (independent method, `model.py`; $n=0$ phase integrated exactly, rest Monte Carlo + Gaussian
tail; nodes 6, $M=8000$): $\widetilde\Lambda=1.9049,2.4343,2.7192,2.8624$; $\Lambda=2.0707,2.7927,3.5026,4.2086$; ratios $1.0870,1.1472,1.2881,1.4703$.

## 4. Interpretation of (P)
(pending) Source checked in the draft (/tmp/kkr.tex lines 444–460, 1555–1567).

## 5. Other items: Proposition D, Theorem E, Theorem G, Remark F, Theorem A
(pending)

## 6. Literature / novelty
Key finding so far: Liflyand–Podkorytov–Skopina, "Matrix summation of Fourier series", J. Math. Sci. (open access, published
22 Oct 2026, doi 10.1007/s10958-026-08673-z): Prop. 1 (continuous constant of diagonally dilated balls $\asymp\sqrt{R_1\cdots R_{d-1}}$), Corollary 2
(Podkorytov 1977 / Yudin–Yudin 1977: $L_B\le C\sqrt{R_1}(1+\ln\frac{R_2}{R_1})$ in 2D), and the explicit statement that a sharp lower estimate is open
even for the ball with diagonal matrices (whether the log factor is necessary). (more pending)
