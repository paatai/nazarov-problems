# AUDIT — schwartz-interpolation (N163 / P138-Q1)

## Hostile auditor 2 — hard analysis (Lemma A, Lemma B, Lemma 5.1, Theorem 5.2)

Curated by Paata Ivanisvili

Date: 2026-12-07.
- Version audited: `constructor_A.md` as of 2026-12-07 09:48 (first pass), §3–§5, together with their interface with §2 (the Definition of
  K-closedness, Prop. 2.5, Cor. 2.6) and §6.
- Checked line by line against KNS (arXiv:2306.14013, `data/src/P138/main.tex`): §3 Lemmas 3.1/3.3, §4.1, §6.1–§6.3.
- Done independently of auditor 1: I did not read `audit_hostile_1.md`. Full report: `audit_hostile_2.md`.

| Item | Verdict | Statement is exactly what §2 / §6 need? |
|---|---|---|
| Lemma A (§3: uniform weighted lower frame bound over $\mathfrak C_\theta$; with Lemma 3.1 and (P1)–(P6)) | **VALID** | Yes |
| Lemma B (§4: $K(\tau,u;H_{k_0},H_m)\le C\,N_\tau(u)$ via the phase-space box cutoff) | **VALID** | Yes |
| Lemma 5.1 (§5: convex model $\Phi_\tau\in\mathfrak C_{\theta_1}$, $\tau$-free constants $1,\theta_1/\theta_0$) | **VALID** | Yes |
| Theorem 5.2 (§5: $(k_0,m)$-K-closedness for all $s_0\le k_0<m$) | **VALID** | Yes: exactly the §2 Definition consumed by Prop. 2.5 / Cor. 2.6 / §6 |

**No fatal gap.**
- In Lemma A every constant depends only on $(\Lambda,M,p,\theta,F)$ and never on $\Phi$. KNS's additive constant is replaced by
  $D_\delta\Phi(1)$ and absorbed through (P2) and (K1). Convexity is used only in the tangent-line inequality, in (1a), in (P2) and in
  (P6). There is no compactness, contradiction or limit step.
- Lemma B controls both tails, of $u$ and of $\hat u$. It uses moderate-weight convolution bounds and a different decomposition of
  $u_0$ for the space side and for the Fourier side. The box balance $W_0(R)=V_0(R')$ holds automatically.
- The only non-quantitative input is Duffin–Schaeffer, through KNS Theorem 2. It enters at the single level $k_0$ as a fixed
  constant, and nothing needs it to be uniform in $\tau$.

**Issues (all cosmetic; none changes a statement or a proof step; details in report §7):**
- (c1) In (K3), state that $K$ also forces gaps $\le1$ and $|j|\ge j_0$.
- (c2) Lemma A Step 2: the sharp constant is $C_1'=(1+K^{-1})^{2\theta}(1-K^{-1})^{-b}$.
- (c3) In (1c), "a.e. $\xi$" can be "every $\xi$".
- (c4) Lemma B: the suppressed factors of 2 give $C_B=\max(\tau_*^{-1},\sqrt{2C})$.
- (c5) State that $C_4$ depends on $\#(F_\Lambda\cup F_M)$.
- (c6) Note that KNS themselves use Lemma 3.3(i) in the localized form.
- (c7) Optional: record the inclusion $\mathfrak C_\theta\subset\mathfrak C_{\theta'}$.

**Numerics (evidence only; `code_audit2/`, every file under 10 kB):**
- Lemma B: the ratio is $\le1.09$; with $p\ne q$ the decompositions need an enlarged subspace.
- The min-weight frame constant $c(\tau)$ is bounded below uniformly in $\tau$. The infimum is the smaller single-level constant,
  or a bounded dip that is stable in $N$ (0.669 against 0.956 for $(k_0,m)=(1,3)$, unchanged up to $N=640$). An adversarial locally
  near-critical window shows no dip.
- Lemma 3.1 is nearly sharp and never violated. Lemma 5.1 holds to machine precision.
- The critical control $a=1$ (the Radchenko–Viazovska nodes) degenerates, as it must.

**Scope.** Hard analysis only (§3–§5). The splitting theorem (Thm 2.4) and Lemmas 2.1–2.3 are not certified here; they are auditor
1's scope. I re-derived Prop. 2.5 as a consumer check and agree with it. The main theorem still needs the §2 audit and a blind
reconstruction before it counts as proved.
