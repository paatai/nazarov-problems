Curated by Paata Ivanisvili

# N114: interface between the planar bounds (P) and the certificate (Q)

22 December 2026, 11:00 PT, version 1 (numbers fixed). Notation of `NOTE_A4.md`, Sections 5 and 6, and `ERRATA_A4.md`. All three parts use the numbers below; they are in machine-readable form in `code_A4/planar_tables.txt`.

## 1. Constants and region

- $\mu_*=0.63$ (Lemma M, Section 4; the proved value so far is $0.56$), $M_*=\sqrt{\pi^2/4-1}=1.2113637\ldots$ (proved).
- $b(\nu)=\sqrt{\pi^2/4-\nu^2}$, $\beta(\nu)=b\cos\alpha$, $\alpha-\sin\alpha=\frac\pi2(1-\frac1b)$ ($\beta$ is used only for $\nu\ge1$; it is increasing).
- (Q) has to hold for $\mu_*\le\rho\le M_*$ and $0<X\le\min\{\rho^2/\mu_*^2-1,\ \rho^2/\beta(\rho)^2\}$ (the second bound only for $\rho\ge1$; ERRATA, item 2).

## 2. The class of curves

$\mathcal S(\rho_0)$: planar, convex, $S=-S$, perimeter $2\pi$, $\mu_*\le\rho_S\le M_*$, $A_0=(0,\rho_0)\in S$, and for every $V\in S$ with $|V|\ge1$: $\beta(|V|)\le\rho_S(V^\perp)\le b(|V|)$ (section of $K$ by $V^\perp$; (6.1)). $a(S)=\int_{-\pi/2}^{\pi/2}(\rho_S-\rho_0)\frac{dr}{|\sin r|}$.
A support slope at $A_0$ is a number $x$ with $\rho_S(r)\le\rho_0/(\cos r-x\sin r)$ wherever the denominator is positive.

## 3. The functions $L$ and $U$

Nodes $\rho_1<\dots<\rho_{26}$ and $t_1<\dots<t_{25}$ ($t=x^2$), tables $L_{\rm table}(\rho_i)$, $U_{\rm table}(\rho_i,t_j)$ in `planar_tables.txt`.
- $L(\rho_0)=$ (linear interpolation of $L_{\rm table}$ in $\rho_0$) $-\,0.02$.
- $U(\rho_0,x)=$ (bilinear interpolation of $U_{\rm table}$ in $(\rho_0,t)$, $t=x^2$) $+\,0.01$.

**To prove (P):** $L(\rho_0)\le a(S)\le U(\rho_0,x)$ for all $\rho_0\in[\mu_*,M_*]$, $S\in\mathcal S(\rho_0)$ and support slopes $x$ of $S$ at $A_0$ with $x^2\le\min\{\rho_0^2/\mu_*^2-1,\rho_0^2/\beta(\rho_0)^2\}$.

*Why other safety margins than 0.04 and 0.02.* The lower table of the note was wrong for $\rho_0>1.09$ (ERRATA, item 1). With the correct one the margin of (Q) is small, so the unused room in (P) is needed there. The new tables are converged values, and the smaller safety is enough:
- *Lower bound.* `code_A4/lower_cells.c` (floating point; adaptive cells in $\rho_0,\rho_e,\kappa,R^*,r^*$; convexity in $\rho_0$ and $\rho_e$; vertices at 90 rays) verifies $a(S)\ge L(\rho_0)$ with additional slack $0.002$ on the whole range in 35 seconds: `gcc -O3 -DMU=0.63 lower_cells.c -lm`, `RHO_TABLE=1 ./a.out table 0.02 90` (table = first two columns). The program can be made rigorous: outward rounding in the edge integrals $\sigma\ln(z_2/z_1)$ and lengths, and the second-order error of moving a vertex to a node.
- *Upper bound.* $U_{\rm table}$ is the minimum of the closed formula of 6.2 over a grid of $(\lambda,m_+)$, $m_-=\pi-m_+$. For fixed $(\lambda,m_\pm)$ the bound is linear in $\rho_0$, so the minimum is concave in $\rho_0$ and exceeds the chord between two nodes by at most about $0.002$; the room is $0.01$. The formula was compared with a dynamic program and with a direct maximization (agreement to $0.01$ or better).

| $\rho_0$ | $L_{\rm table}$ | $U_{\rm table}$, $t=0$ | $t=0.2$ | $t=0.5$ | $t=1$ | $t=2.2$ |
|---|---|---|---|---|---|---|
| 0.6300 | 0.7606 | 1.0507 | 0.9782 | 0.8832 | 0.7814 | 0.6604 |
| 0.6400 | 0.6870 | 1.0375 | 0.9638 | 0.8691 | 0.7614 | 0.6334 |
| 0.6500 | 0.6453 | 1.0243 | 0.9494 | 0.8532 | 0.7414 | 0.6065 |
| 0.6700 | 0.5689 | 0.9931 | 0.9187 | 0.8214 | 0.7014 | 0.5527 |
| 0.7000 | 0.4486 | 0.9423 | 0.8677 | 0.7685 | 0.6396 | 0.4719 |
| 0.7300 | 0.3267 | 0.8850 | 0.8102 | 0.7098 | 0.5728 | 0.3856 |
| 0.7600 | 0.2250 | 0.8212 | 0.7464 | 0.6453 | 0.5060 | 0.2981 |
| 0.7900 | 0.0938 | 0.7508 | 0.6758 | 0.5749 | 0.4330 | 0.2080 |
| 0.8200 | -0.0447 | 0.6736 | 0.5987 | 0.4980 | 0.3554 | 0.1145 |
| 0.8500 | -0.1957 | 0.5892 | 0.5153 | 0.4151 | 0.2720 | 0.0195 |
| 0.8800 | -0.3517 | 0.4973 | 0.4248 | 0.3258 | 0.1827 | -0.0796 |
| 0.9100 | -0.5149 | 0.3985 | 0.3274 | 0.2296 | 0.0869 | -0.1803 |
| 0.9400 | -0.6857 | 0.2914 | 0.2224 | 0.1261 | -0.0156 | -0.2846 |
| 0.9700 | -0.8560 | 0.1767 | 0.1097 | 0.0159 | -0.1243 | -0.3933 |
| 1.0000 | -1.0120 | 0.0533 | -0.0109 | -0.1025 | -0.2403 | -0.5088 |
| 1.0200 | -1.1230 | -0.0341 | -0.0961 | -0.1856 | -0.3219 | -0.5890 |
| 1.0400 | -1.2383 | -0.1255 | -0.1857 | -0.2729 | -0.4066 | -0.6723 |
| 1.0600 | -1.3515 | -0.2211 | -0.2789 | -0.3638 | -0.4950 | -0.7586 |
| 1.0800 | -1.4713 | -0.3213 | -0.3768 | -0.4587 | -0.5873 | -0.8482 |
| 1.1000 | -1.5795 | -0.4262 | -0.4786 | -0.5584 | -0.6834 | -0.9413 |
| 1.1200 | -1.6998 | -0.5360 | -0.5859 | -0.6620 | -0.7840 | -1.0380 |
| 1.1400 | -1.8311 | -0.6511 | -0.6985 | -0.7710 | -0.8889 | -1.1386 |
| 1.1600 | -1.9601 | -0.7719 | -0.8163 | -0.8852 | -0.9991 | -1.2432 |
| 1.1800 | -2.0673 | -0.8985 | -0.9396 | -1.0048 | -1.1137 | -1.3525 |
| 1.2000 | -2.1321 | -1.0314 | -1.0693 | -1.1301 | -1.2346 | -1.4665 |
| 1.2114 | -2.1464 | -1.1101 | -1.1458 | -1.2044 | -1.3056 | -1.5331 |

## 4. Lemma M: $\rho_K\ge0.63$ if $\mathrm{per}_K\equiv2\pi$

*Statement to prove.* There is no origin-symmetric convex $K$ with $\mathrm{per}_K\equiv2\pi$ and $\mu':=\min\rho_K\in[0.56,0.63]$. ($\mu'\ge0.56$ is proved.)
*Method.* Let $\rho(x_m)=\mu'$. Then $K\subset\{|\langle x,x_m\rangle|\le\mu'\}$. For $0<y_0\le1$ let $W(r)=\sin r\,\sqrt{(y_0^2-\cos^2r)_+}$, $r$ = angle from $x_m$. From $R\rho\le2\pi$ on the planes tilted against $x_m^\perp$ (weight $b\,db$, $b\in[0,y_0]$ the sine of the tilt, and $\int_y^{y_0}\frac{b\,db}{\sqrt{b^2-y^2}}=\sqrt{y_0^2-y^2}$):
$$\text{mean over the planes through }x_m\text{ of }\ \frac12\int_{-\pi/2}^{\pi/2}\rho_S\,W(|r|)\,dr\ \le\ \frac{\pi y_0^2}4 .$$
Every such section $S$ has perimeter $2\pi$, lies in the strip $|s|\le\mu'$, has at $r=\pi/2$ the radius $a$ with $a\le\beta^{-1}(\mu')$, and every point $V$ of $S$ at the angle $r$ has $|V|\le\min\{M_*,\mu'/\cos r,\beta^{-1}(\mu'/\sin r)\}$ (because $\rho(V^\perp)\le\mu'/\sin r$). Claim: for $y_0=\frac12$ every such $S$ has $\frac12\int\rho_SW>\frac{\pi y_0^2}4$. This is a contradiction.
*Numerics* (`code_A4/inner_radius.c`, same vertex lemma with the weight $W$, see ERRATA, item 3): for $y_0=\frac12$ the minimum over $S$ of $\big(\frac12\int\rho_SW\big)/\frac{\pi y_0^2}4-1$ is $0.028$ for $\mu'=0.62$ and $0.020$ for $\mu'=0.63$.
Until this lemma has a rigorous proof, everything that uses $\mu_*=0.63$ is conditional on it. I will prove it if nobody else is assigned.

## 5. Who proves what

(P) lower bound: bc-d8cd8c1e. (P) upper bound: bc-1bf1b82a. (Q): constructor A. Lemma M: open for assignment (a small change of the program for the lower bound).
