Curated by Paata Ivanisvili

# Confirmation — `paper/local-asymmetry-sharp` (N081, N083; target `targets/local-asymmetry-sharp`)

- **Read:** `main.tex`, md5 `51e8a621b89a969a282ab3e7de79b6ac`, 1029 lines, all of it. The md5 values of `main.tex` and `main.pdf` in `STATUS.md` agree with the files.
- **Times (PT, 21 December 2026):** start 17:30; first version 17:42; this version: see the last line.

## Verdict: CONFIRMED WITH CORRECTIONS

Theorems A, B, C, E, Corollary D and all lemmas are correct as printed, and I can justify every step of the proofs. All demanded fixes are in the text, and none of them damaged anything.
The corrections concern three passages of Section 1 and one new reference; no theorem, proof or number changes. They are in `code_confirm/corrections.diff` (`patch -p0` in the paper folder).

1. **C1, necessary.** Section 1.7, item "Higher dimensions": it says that it is not known how small the ratio can be for n ≥ 3. The companion paper `positivity-volume-analytic` proves the sharp bound for all real-analytic metrics. The item has to be replaced.
2. **C2, small.** Section 1.1: [DF, p. 182] does not state the result for a fixed ball; Corollary 7.10 there is about the whole manifold (I looked at the page). The companion paper says this correctly, so the two papers now describe the same source differently.
3. **C3, small.** Section 1.7, first item: "We do not know whether Theorem C is sharp when R√λ → ∞ and R → 0" is too wide. For real-analytic metrics the quoted result shows that Theorem C is not sharp also when R → 0 slowly: the constant a in [NPS, (1.3)] does not depend on the ball, only the threshold Λ does.

## Corrections: exact texts

Every old text occurs exactly once.

**C1a**, line 186. Old:

```latex
\emph{Higher dimensions.} It is not known how small the ratio can be for eigenfunctions on manifolds of dimension $n\ge3$ \cite[\S7.4]{NPS}. For balls centred at zeros, Mangoubi \cite{Ma} proved a lower bound by a negative power of $\lambda$. For harmonic functions $u$ with $u(0)=0$ in a ball of $\R^n$, $n\ge3$, an unrefereed preprint of Wang \cite{Wa} claims a lower bound of the form $c_n(\log(1+N))^{1-n}$, where $N$ is a doubling exponent of $u$, and that its order is optimal. Both of our proofs use holomorphic functions and are restricted to dimension two.
```

New:

```latex
\emph{Higher dimensions.} How small can the ratio be for eigenfunctions on manifolds of dimension $n\ge3$? This is asked in \cite[\S7.4]{NPS}. For closed manifolds with a real-analytic metric the companion paper \cite{Iv2} gives the answer: the ratio is at least $a(\log\lambda)^{1-n}$, where $a>0$ depends only on the manifold and its metric, for every $\lambda\ge3$ and every geodesic ball of radius less than the injectivity radius whose concentric ball of half the radius meets $\{f>0\}$, and examples on round spheres show that this order is optimal for this class of manifolds. For metrics that are smooth but not real-analytic the question is open, as far as we know. The best lower bound known to us in this case is due to Mangoubi \cite{Ma}; it is $a\lambda^{-(n-1)/2}$, for balls whose concentric ball of half the radius contains a zero of $f$. For harmonic functions $u$ with $u(0)=0$ in a ball of $\R^n$, $n\ge3$, the sharp lower bound for the fraction of the ball that is filled by $\{u>0\}$ has the order $(\log(1+N))^{1-n}$, where $N$ is a doubling exponent of $u$. This bound and its sharpness were first claimed in an unrefereed preprint of Wang \cite{Wa}; the proofs in \cite{Iv2} use no statement of that preprint. The two proofs of Theorem~\ref{thm:B} given here use holomorphic functions of one variable and are restricted to dimension two.
```

**C1b**, bibliography, after the item `[Iv]` (line 989) insert:

```latex
\bibitem[Iv2]{Iv2}
Curated by Paata Ivanisvili, \emph{The sharp local asymmetry bound for {L}aplace eigenfunctions on real-analytic manifolds of dimension at least three}, companion paper, 2026.
```

**C2**, line 64. Old:

```latex
Donnelly and Fefferman \cite[p.~182]{DF} proved, for real-analytic metrics and in every dimension, that on a fixed ball this fraction is bounded from below by a positive constant depending only on the metric, as soon as $\lambda$ is large enough. This property
```

New:

```latex
For real-analytic metrics, in every dimension, the argument of Donnelly and Fefferman \cite[p.~182]{DF} shows that on a fixed ball this fraction is bounded from below by a positive constant depending only on the metric, as soon as $\lambda$ is large enough; see \cite[(1.3)]{NPS}. (Their own statement \cite[Corollary~7.10]{DF} is about the whole manifold in place of the ball.) This property
```

**C3**, line 182. Old:

```latex
For fixed $R$ and real-analytic metrics it is not, by the theorem of Donnelly and Fefferman quoted in Section~\ref{ss:problem}.
```

New:

```latex
For real-analytic metrics it is not sharp if $R$ is fixed or tends to $0$ sufficiently slowly, by the result of Donnelly and Fefferman quoted in Section~\ref{ss:problem}.
```

The corrected file has md5 `1bbf9d0a4a85cb88a33687352ced3b05` and compiles in three passes: 21 pages, no error, no undefined reference, no overfull or underfull box.

## 1. The demanded fixes

The audited file (md5 `49ae6c61…`) with `code_audit1/fixes.diff` and then `code_audit2/fixes_after1.diff` gives md5 `28dca349…`. The final file differs from it in exactly one line, the abstract (line 51), which was shortened. So all fixes outside the abstract are in the text word for word. I read each of them in its place.

| Fix | Line(s) | Result |
|---|---|---|
| Audit 1, M1a (abstract: log², all λ ≥ 3, Theorem E) | 51 | in, shortened: the equation div(A∇u) = 0 is named, quasiregular maps are not; correct |
| M1b (Theorem C) | 109–114 | in, correct |
| M1c (Corollary D(i)) | 119–121 | in, correct |
| M1d (outline, Section 1.5) | 168–170 | in, correct |
| M1e (caps of radius c/n, Section 1.7) | 182 | in, agrees with Remark 6.7 |
| M1f (threshold 64) | 529 | in; 64 is used consistently, no 128 is left |
| M1l (scope of λ ≥ λ_*) | 527 | in, correct |
| M1g (forest, duality, forest lemma, counting) | 656–728 | in, correct |
| M1h, M1i (end of the proof of Theorem C) | 731–735 | in, correct |
| M1j (proof of Corollary D(i)) | 738 | in, correct |
| M1k (Remark 6.7) | 745 | in, correct |
| M2a (Theorem E) | 129–142 | in, correct |
| M2b, M2c (pointers in Sections 1.4 and 1.8) | 165, 189 | in, correct |
| M2d–M2g (headings and opening of Section 7) | 750–761, 899 | in, correct |
| M2h (proof of Theorem E, second proof of Theorem B) | 914–948 | in, correct |
| M3a (credits: Alessandrini–Nesi, Balister et al.) | 175, 177 | in, agrees with the sheets |
| M3b (two references) | 964, 967 | in |
| M3c (list of new results) | 179 | in, wording "as far as we can tell" |
| m1 (Theorem C not sharp for fixed R) | 182 | in; see C3 |
| m2 (β* = ∞) | 104 | in, correct |
| m3 (finiteness of ν) | 862 | in, correct |
| m4 (the harmonic depends on r) | 127 | in, agrees with [Iv, Theorem B_k] |
| m5 ("for all large i") | 119 | in, correct |
| m6 (who asked the question) | 51 | in |
| Audit 2, M1 (log² in Theorem C) | — | settled by audit 1, M1 |
| Audit 2, m1 (the question that is not answered) | 182 | in, correct; [Iv, Corollary D] says what is quoted |
| Audit 2, m2 (announced work of Logunov and Nazarov) | 179 | in, agrees with the companion paper |
| Audit 2, m3 (openness "as far as we know", twice) | 150, 184 | in |
| Audit 2, m4 ("is replaced by a sector") | 161 | in |
| Audit 2, m5 (general K is used) | — | settled by Theorem E(i) |
| Audit 2, m6 (log⁺) | 198 | in |
| Audit 2, m7 (reference for (Q3)) | 769 | in |
| Audit 2, m8 (form of [Iv]) | 989 | in |
| Audit 2, n1 ("uniformly elliptic" in the abstract) | 51 | in |
| Audit 2, n2 (log²x = (log x)²) | 116 | in |

## 2. Statements compared with the sheets and the verified reports

| Statement | Compared with | Result |
|---|---|---|
| Theorem A | N081, theorem; constructor A, Theorem 3 | the same |
| Theorem B, (1.4) | N081, Schrödinger form; constructor A, Theorem 2 | the same |
| Theorem C | N083 (F); hostile audit B, Theorem E2 | the same for λ ≥ λ_0; all λ ≥ 3 by Remark 4.1 there |
| Corollary D | N083 (G); constructor A, Corollary 5 | the same; n_i ≥ 1 and r_i ∈ (0, π) are stated |
| Theorem E(i), (ii) | N081, further result; hostile audit B, Theorem E1, Corollary E1.1 | the same |
| Theorem E(iii) | N081; hostile audit B, Corollary E1.2 | the sheet has ‖q‖ ≤ ε(Λ); the paper has the number 2/(3Λ), with a complete proof that both paper audits checked and that I derived again. `STATUS.md` does not list this number as new; it should |
| Remark 6.7, Section 1.7 (caps of radius c/n) | N083 (D), (G), "Still open" | the same |
| Abstract and introduction | the theorems | nothing stronger than the theorems |

## 3. Proofs

I derived everything again from the printed text, including all constants and radii (these also by a script). The points where a referee would look first:

- **Theorem B.** (2.2) with every constant μ (also symbolically for an explicit pair u, v); |s| ≤ ½; G(0) = 0; the sector |arg G| < π/3 lies in {F > 0} because π/3 + ½ < π/2. Lemma 3.2: m ≥ M/(16π), the contradiction 0.016γ < γ/(8π), summation over k + 1 annuli. Lemma 3.3: 80 + 24π < 160. Lemma 2.3 gives Ω ≤ C(1 + β). The constant is absolute.
- **Theorem A.** Lemma 5.1: 0 ≤ q ≤ 1/16, four doublings. Both cases of Section 5.3 cover every R < inj(S) and every λ ≥ 3; the discs in Case 2 are disjoint and lie in D.
- **Theorem C.** Lemmas 6.1 and 6.2 (1536 steps, three circles, 26t < 1/64). Every path ends outside 𝒬 in a cell that contains a zero, so ℓ_max bounds its total growth. Lemma 6.5: exit indices for ρ ≥ 4; in type (B) the ρ + 1 cells after the exit stay in 𝒬 because 2ρ ≤ κ/4; no scale is counted twice. Proposition 6.6: log²κ ≤ κ for κ ≥ 64. Final factor 1/18.
- **Corollary D.** (i) uses the hypothesis for large i only. (ii) uses [Iv, Theorem B_k] with the right quantifiers (n ≥ n_0(k, c), r ∈ (0, c/n], f depends on r).
- **Theorem E.** Key lemma: generic level with exactly ν simple zeros, disjoint channels, only rays without critical values, Lemma 7.3 in 𝔻(P, 4ρ) ⊂ 𝔻(z_0, r + 5ρ), and a length–area bound that no longer contains x_1, x_2, x_3. K enters only through constants. (ii): K + K⁻¹ = Λ + Λ³ is equivalent to the distortion inequality; symmetry is not used. (iii): ‖T_A‖ ≤ Λ/2, norm 1/3, φ ∈ [½, 3/2]; symmetry is used exactly once.

No step is open. Taken as quoted and not proved again: the doubling estimate (F2), isothermal coordinates, the facts (Q1)–(Q3), Astala's theorem (used only in Section 1.3), and Theorem B_k of [Iv] (used only for the "if" part of Corollary D).

## 4. The companion papers

- `positivity-volume-analytic` quotes this paper three times: Theorem A (all closed surfaces with a smooth metric), Corollary D (wavelength scale on 𝕊²), and the method. The title and the two results are quoted correctly; for the method see correction P1 in its `CONFIRM.md`.
- This paper does not quote `positivity-volume-analytic` at all, and its list of open problems contradicts Theorem 1 there. C1 repairs both. The new text was compared with Theorems 1, 2 and 3 there and with the sheet N084 (hypothesis on the ball, all λ ≥ 3, dependence of a, optimality for the class only, priority of Wang for harmonic functions).
- The other companion paper, [Iv] = `paper/quasisymmetry-scale`, is quoted correctly in all six places: Theorem B_k (constant 8.1k, r ∈ (0, c/n], c < j_{k,1}), Corollary C (k(c) ≤ ⌈c⌉) and Corollary D (radii c_n/n with c_n → ∞ and ratio → 0).
- The remaining open problems agree with the sheets: the exact order on discs of radius κλ^(−1/2) (N083, "Still open"), the scale at which quasi-symmetry breaks, and the bi-Lipschitz factorization (N082: negative for the map of [NPS, Lemma 3.4], open for other maps; the item asks about any map, so it is open).

## 5. Form

Author line exact; the prescribed sentence about the proofs occurs exactly once (line 951); no other mention of tools, no e-mail address; PDF metadata clean. A copy compiled in three passes: 21 pages, 0 errors, 0 undefined references, 0 overfull boxes; its text is identical with the text of `main.pdf`.

## 6. For information, no correction demanded

- `paper/quasisymmetry-scale` ([Iv] here): its abstract still ends with "nor what the slowest admissible rate of decay is" unknown. The note of 21 December 2026 in its introduction and in its list of open questions gives the answer of Corollary D, but the abstract does not.

Last revision: 17:47 PT, 21 December 2026.
