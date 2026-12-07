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

## Hostile auditor 1 — architecture (§1, §2, §6, §7) and literature novelty

Curated by Paata Ivanisvili

Date: 2026-12-07.
- Version audited: `constructor_A.md` at c3b7b8b (unchanged since), read in full together with `NOTE.md`.
- Scope: §1, §2, §5 as it feeds §2, §6 and §7; whether the statements of Lemma A, Lemma B, Lemma 5.1 and Thm 5.2 match their use;
  literature novelty. Full report: `audit_hostile_1.md`.
- Independence: the report was finalized before I read auditor 2's block above. I did not read `audit_hostile_2.md`.

| Claim (NOTE numbering) | Verdict |
|---|---|
| C1 = Prop. 2.2 (complemented ⟹ Schwartz formula) | **VALID** |
| C2 = Lemma 2.3 (quotient nuclear Fréchet–Hilbert, $q_s$ norms, $X\in(\Omega)$) | **VALID WITH FIXES** (F5) |
| C3 = Thm 2.4 (Vogt–Wagner / Meise–Vogt splitting theorem, applied) | **VALID WITH FIXES** (F3) |
| C4 = Prop. 2.5 (two-level K-closedness ⟹ (DN) of $E/X$) | **VALID** |
| C5–C7 as used (Lemma A, Lemma B, Lemma 5.1 feeding Thm 5.2) | **VALID as used** |
| R1 (KNS Claim 1), R2 (symmetry $p\leftrightarrow q$) | **VALID** |
| C8 = Main Theorem | **VALID WITH FIXES** (F1–F5) |
| Novelty | **NEW AS FAR AS WE CAN TELL** |

For C5–C7: the statements match their use; Lemma B, Lemma 5.1 and the assembly of Thm 5.2 were re-checked in full, and Lemma A for
constant dependence only.

**Key checks.**
- **Splitting theorem.** The wording was checked against the sources: Vogt's survey Thm 6.1 ("one of which is nuclear") and Thm 6.2,
  and Meise–Vogt 30.1 ($E,F,G$ Fréchet–Hilbert).
  - Hypotheses hold: $0\to X\to E\to E/X\to0$ is exact, all three spaces are nuclear and Fréchet–Hilbert, the kernel $X\cong\mathfrak s$
    has (Ω), and (DN) is required of the quotient in the quotient norms $q_s$.
  - The theorem is used in the right direction.
  - (DN) of $E/X$ is also necessary, since $E$ has (DN). So the reduction is sharp.
- **Prop. 2.5.** No hidden uniformity: the constants may depend on $k$.
  - The only uniformity needed is in $\tau=\alpha/\beta$ at fixed $(k_0,m)$, and that is exactly Thm 5.2.
  - The fact that the $q_s$ are norms (the "moreover" clause of KNS Thm 2) is essential, and it was verified in the source
    (KNS l. 487–489, 1754–1758).
- **[CR] example $\mathcal D([0,2\pi])$.** The proof fails there exactly at two steps, and both hold on $\mathbb R$:
  1. the "moreover" clause, so the $q_s$ are not norms and $E/X\cong\mathbb C^{\mathbb N}$;
  2. the analogue of Lemma B, because of a boundary layer: the K-closedness constant is $\asymp\tau^{-1/2}$, numerically $0.7\,\tau^{-1/2}$.
  The false [FFS] route, (DN) of the range, is never used.
- **R1 and [CR] Cor. 4.2.** KNS Claim 1 was re-checked. Prop. 2.2 proves the needed direction of [CR] Cor. 4.2 directly.
- **Numerics (evidence only).** In a $p=q=2$ KNS model the K-closedness ratio stays bounded for $N\le200$ ($\le1.07$ for $c=0.7$, $\le3.27$
  for $c=0.9$), with no bump at intermediate $\tau$. The [CR] control grows like $\tau^{-1/2}$.

**Fixes** (all minor; fully specified in report §V):
- F1: align the ledger numbering of NOTE and the constructor.
- F2: NOTE §3, "2005 paper" → Pilipović–Stoeva–Teofanov, Bull. Cl. Sci. Math. Nat. Sci. Math. 32 (2007) 69–84.
- F3: Thm 2.4, replace "wording not checked" by the checked wording.
- F4: §7 Remark 2: (F1) is used at every level, not only at $k_0$.
- F5: (S3), nuclearity via $\sum(w_s/w_{s+2})^{1/2}<\infty$ or via Hilbert–Schmidt inclusions.

**Literature.**
- The KNS question is unchanged in the journal version (J. Math. Phys. Anal. Geom. 21 (2025)). The [CR] conjecture "KNS-frame"
  (arXiv:2503.15733, the only version) is open.
- Sources checked:
  - works citing KNS (29) and [CR] (3) in OpenAlex, and the same in a second citation index;
  - arXiv searches since 2025, and full-text greps of the closest preprints;
  - Radchenko's 9ECM survey (2026).
- None proves or refutes the conjecture, and none uses the (DN)/(Ω) plus K-closedness mechanism for Fourier interpolation.

**Overall: VALID WITH FIXES. No fatal gap.** Together with auditor 2's VALID on Lemmas A, B, 5.1 and Thm 5.2, both hostile audits pass.
The blind reconstruction is still required before C8 is tagged [proved].

## Blind reconstruction, level 1 (bc-a9d725c9…, `blind_reconstruction.md`), finished 2026-12-07 02:39 PT — recorded by the coordinator
**INCONCLUSIVE (missing step).** Reconstructed: the reduction to separated pairs; the equivalence of the claim with complementedness of T(𝒮) in E
and with (DN) of E/T(𝒮) (Vogt's splitting theorem); two sufficient criteria (two-level projection; Fredholm); exact reconstruction of functions
band-limited in adapted coordinates with uniformly Schwartz-localized duals (Beurling density + Jaffard's lemma); an explicit candidate left
inverse with an exact error identity. Different analytic route (phase-space coordinates u ∝ |x|^p, v ∝ |ξ|^q; AT Fredholm of index 0 at high
Sobolev level). Missing: an Egorov-type lemma (conjugating χ(D) by the coordinate changes gives an SG pseudodifferential operator with symbol
χ(ξ/N′(x)) and remainder of order ⟨x⟩^{−1}⟨ξ⟩^{−1}), checked numerically only, plus routine compact-remainder bookkeeping.
Level 2 launched 2026-12-07 02:39 PT (bc-eaa6c778…, `blind_reconstruction_L2.md`): the reconstructor receives `level2_statements.md` (notation and the
statements of Lemma 2.1–Theorem 5.2 and the Main Theorem, proofs withheld) and must prove each statement independently.

## Blind reconstruction, level 2 (bc-eaa6c778…, `blind_reconstruction_L2.md`), finished 2026-12-07 03:09 PT — recorded by the coordinator
Given `level2_statements.md` (notation and the statements of Lemma 2.1–Theorem 5.2 and the Main Theorem, proofs withheld). **Overall VALID
(reconstructed, level 2)**: Lemma 2.1, Prop. 2.2, Lemma 2.3, the reverse K-closedness inequality, Prop. 2.5 (quantifiers exactly right), Cor. 2.6,
the necessity remark, Lemma 3.1, Lemma A, Lemma B, Lemma 5.1, Theorem 5.2 and the Main Theorem all reconstructed; the (DN)/(Ω) definitions match
Vogt's; Theorem 2.4 correctly cited (Meise–Vogt 30.1) with hypotheses satisfied. Caveats recorded: (i) the class of weights was not defined in
the statements; the reconstructor used C¹, convex, non-decreasing Φ with Φ(0) = 0 and tΦ′ ≤ θΦ — this is exactly the class 𝔠_θ of
`constructor_A.md` §3 (coordinator's check); (ii) KNS Claim 3 cannot be reused verbatim in Lemma A (its additive constant hides a weight
dependence); a homogeneous replacement makes the frame constants uniform (consistent with hostile auditor 2's finding); (iii) the proof uses the
cited results KNS Theorem 2 (resting on Theorem 1-UP), KNS Claim 1, the splitting theorem and 𝒮 ≅ 𝔰; (iv) beyond frame bounds at each level it
uses the regularity clause, Lemma A and Lemma B — the analogue of Lemma B is what fails in the Cassese–Ramos example. Numerics (evidence):
no drop at mixed weights, sharp collapse just past critical density.

## Coordinator's conclusion (2026-12-07 03:09 PT)
- **N163: answer YES — VERIFIED (passed hostile audit and blind reconstruction; blind at level 2).** For every supercritical pair (Λ, M) there are
  a_λ, b_μ ∈ 𝒮, independent of s, with f = Σ f(λ)a_λ + Σ f̂(μ)b_μ converging absolutely in 𝒮 for every f ∈ 𝒮, and the synthesis map E → 𝒮
  continuous (equivalently, for separated pairs, T(𝒮) is complemented in E): this proves the Cassese–Ramos "KNS-frame" conjecture. The proof is
  non-constructive (Vogt–Wagner splitting). Hostile 1 (architecture): VALID WITH FIXES (five minor, applied); hostile 2 (lemmas): VALID.
- Novelty: NEW AS FAR AS WE CAN TELL (hostile 1's literature check). Open: a tame version (controlled loss of levels s′ − s); explicit/constructive
  dual functions.

