Curated by Paata Ivanisvili

# AUDIT_paper_2_v2: `paper/bm-energy-real-variable`, version 2

Paper: *A real-variable proof of the Beurling–Malliavin energy theorem*, 15 pages. Paper audit number 2, 22 December 2026, 02:03–02:47 PT.

| | md5 |
|---|---|
| `main.tex` at the start | 3c787c1e06275e42922874860520dbb2 |
| `main.tex` at the end | 3c787c1e06275e42922874860520dbb2 |
| `main.pdf` | 62f9827ee89fd8b1b4c67b545e8b44c9 |
| `code_audit2_v2/fixes.diff` | 685dc8e314c95de5efcf684ec6ad9085 |
| `code_audit2_v2/optional_growth.diff` | a0afa8f16be5f71c819c88dfea1447f0 |

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 5.

All theorems, lemmas and formulas are correct, and all printed proofs are complete. I read every proof line by line twice, Sections 4 and 6.2 three times. I did not read the report or the code of the other paper audit of version 2. The five minor points are one missing reason (an example in the introduction) and four inaccuracies in the description of other people's results. No statement or proof changes.

Separate from the verdict: the question at the end of Section 1 (faster growing phase) has a positive answer by the method of Section 6. A complete proof is in `optional_growth.diff` (Section 7 below).

## 2. Statements and proofs

| Statement | Proof complete and correct? | What I checked |
|---|---|---|
| (2.1)–(2.4), (h1)–(h3) | yes | signs, constants, the bound CB·P for functions with (2.2), P_(1+r) ≤ 2P, the kernel (1+xt)/((x−t)(1+t²)) |
| Lemma 2.1 | yes | (i)⇒(ii) through β(x/T)θ_ε with bounds uniform in T; (iii)⇒(i) by (2.4); only u ∈ L¹(P) is used |
| Lemma 2.2 | yes | boundary term O(log\|x\|/\|x\|) |
| Lemma 2.3 (a)–(e) | yes | (d), new: P_ε(x−t) ≤ C_ε(1+x²)P(t) and Jensen give C_ε + 4 log(2+\|x\|); (e): test functions ψ with ψ̂ supported in (−∞,0) |
| Theorem 1.3 | yes | K = M+6 is enough (K−4 = M+2); hw = −πσx + πn + c₀; reflection of the spectrum; exponents in (b) |
| Lemma 4.1 | yes | see 2.1 |
| Lemma 4.2 | yes | see 2.1 |
| Theorem 1.4 | yes | k₁ = (Ω(x)+Ω(−x))/x, E(k₁) ≤ 4E(k), b ≤ 2η, no hypothesis near 0 is needed |
| Lemma 5.1 | yes | constants; supermartingale argument |
| Theorem 1.1 | yes | cut-off (5.2): inner integral ≤ 4/N, ≤ 16N/y² for \|y\| ≥ 4N, ≤ 16/\|y\| always; (i) with θ = 1/(q+1) |
| Corollary 1.2 | yes | E(k) ≤ 2(8Λa+2a²); loss (2Λ/π)log(2+\|x\|) + C, compensated by M |
| Lemma 6.1 | yes | see 2.2 |
| Lemma 6.2 | yes | see 2.2 |
| Theorem 1.5 | yes | see 2.2 |
| Second proof of Theorem 1.1 (6.3) | yes | factor 3 for \|I\| ≤ ε and A ≥ 3; Cauchy–Schwarz with exponent 2p, 2p²κ_j² ≤ ½; k ∈ L²_loc |
| Theorem 1.6 | yes | (7.1) with 8∫₀¹log²(1/s)(B+log(1/s))(1−s)⁻²ds; E(k_j) ≤ Cj⁻²; disjoint supports; 17\|t−ξ_j\|; final constant 1/(160C₁j) |
| Remarks 3.1, 6.3, 7.1 | correct | 7.1 needs Smirnov's theorem as cited |

### 2.1 Section 4 (new combination)

- φ_m ∈ L²: 𝓔_ε(F_m) ≤ J₀ gives ρ ∈ L² by Cauchy–Schwarz, and 0 ≤ φ_m ≤ |ρ| on X. F_m itself need not be in L², and this is never used. F_(m+1) ∈ 𝓞 because εη/x ≤ |ρ| where φ_m > 0.
- The cross term is (1/ε)∫φ_mρ, and 𝓔_ε(φ_m) = (1/ε)∫_X φ_m(φ_m − P_ε∗φ_m). With (4.6) the change of J_ε is exactly −(1/ε)∫_X(φ_m² + φ_m P_ε∗φ_m) ≤ 0.
- The limit is the least element of 𝓞 with (4.7). By (4.2) a function with (4.7) for ε has (4.7) for 2ε, so F^(2ε) ≤ F^ε. The kernel K_ε is symmetric, so P_ε∗ maps 𝓞 into 𝓞. (4.4) is J₀/(2η), and E(g) < ∞ follows from Fatou's lemma.
- (4.8) holds for odd ψ that do not vanish near 0, because ∫_X ψ dx/x is finite and g ∈ L¹(P).
- The bound Hg ≥ −C(η+b): Hg + η log x is nondecreasing on X; the averaging function β_(x/2) lives in (x/2, x), and |Hβ_z(t)| ≤ C/|t| for all z.
- (4.9): |D|(xφ) = H(φ + xφ′) = Hφ + xHφ′, since ∫φ′ = 0. The sign is right.

### 2.2 Section 6 (simplified construction)

- Lemma 6.1: z(t) exists and is unique, t + z(t) is nondecreasing, z is nonincreasing and 1-Lipschitz; the equality in (6.1) where μ(I) > 0 gives Σμ(Q)² = Σμ(I)V(I).
- Lemma 6.2: Φ₀ = π∫₀¹P_y dy; Φ−Φ₀ equals log 4 − ½log(1+x²) on [−1,1] and −½log(1+x⁻²) for |x| ≥ 2, so (2.2) holds. The scaling is right.
- (6.4), (6.5): every maximal heavy cell has a parent that is not heavy, since |c| ≤ 2⁻⁶|J|. Heavy cells shorter than 2⁻ⁿ|J| that lie in no c ∈ 𝓐_J are ignored; they lie in light cells I of length 2⁻ⁿ|J|, where ⟨Ω⟩_I + e_I < κ_j, and the constant 1 in (6.11) takes care of them.
- (6.7): 2^(3/2) ≤ 3 and 2^(3/5) ≤ 3. (6.8): both ranges give absolute constants. (6.9): r_c ≥ |c|, ¼r_c ≤ ℓ ≤ 2r_c on c, factors 5, 20, 4, 16.
- 𝓛 is a partition: a cell of length 2⁻ⁿ|J| is contained in one c ∈ 𝓐_J or disjoint from all of them. The leaves satisfy |I| ≤ κ_j and e_I ≤ κ_j.
- Ω₁ ≥ ⟨Ω⟩_I: i+1 common cells give Φ ≥ (i+2) log 2, and |x−t| ≤ r_c, so the cut-off is 1.
- (hΩ₁)′ ≥ −Cη: far blocks give at most 256 s_J; at most two blocks have dist(x,J) < ¼|J|, because this forces |J| to lie between 4|x|/9 and 4|x|/3.

## 3. Issues (all MINOR)

**M1 (MINOR), Section 1.2, example after Theorem 1.1, line 81.** The example is correct, but the text gives no reason why the energy of Ω/x is finite. With y = sx, 0 < s < 1, the inner integral in the formula for E(v) (as in the proof of (7.1)) is at most log²(1/s)(1 + log(1/s)), because ∫_0^{1/e} dx/(x log²(1/x)) = 1. So E(v) ≤ 8(π²/3 + 6ζ(3)) < ∞.

Old text (occurs once):
```latex
This $\Om$ satisfies the hypotheses of the theorem, but it tends to infinity at every point $r_n$.
```
New text:
```latex
This $\Om$ satisfies the hypotheses of the theorem. Indeed, for $x>0$ and $0<s<1$ we have $0\le v(sx)-v(x)\le\log\frac1s\min\{1,1/\log_+\frac1x\}$, and the difference is $0$ if $x\ge\frac1{es}$. So $E(v)<\infty$ by the proof of \eqref{eq:mB} below, and hence $E(\Om)<\infty$ and $E(\Om/x)<\infty$, because $E^{1/2}$ is a seminorm and $1/x$ is Lipschitz near the support of $\Om$. But $\Om$ tends to infinity at every point $r_n$.
```

**M2 (MINOR), Section 1.4, One-sided majorants, line 151.** The reason given in brackets is incomplete. From ∫|f|^p e^{λpΩ} < ∞ with p < 1 and λ = q/p one gets ∫|f|^q e^{qΩ} < ∞ only if f is bounded. This holds (Plancherel–Pólya), but it has to be said.

Old text (occurs once):
```latex
for exponents $p<1$ (this is no restriction, since $\Om$ can be replaced by its multiples)
```
New text:
```latex
for exponents $p<1$ (this is no restriction, since entire functions of exponential type that belong to $L^p(\R)$ are bounded on $\R$, and $\Om$ can be replaced by its multiples)
```

**M3 (MINOR), Section 1.4, Real-variable tests, line 153.** In [BaHa] and [MNH, § 3.5.4] the oscillation condition (3.5)/(3.6) is imposed on the phase φ = 2(πσx + hu) and on φ′, not on hu. For long intervals this is different: if |I_n| is large and φ increases by O(1) on I_n, then hu decreases by about πσ|I_n| and has large oscillation.

Old text (occurs once):
```latex
and on which $hu$ and, at least on average, $(hu)'$ have bounded oscillation.
```
New text:
```latex
and on which this function and, at least on average, its derivative have bounded oscillation.
```

**M4 (MINOR), Section 1.4, Real-variable majorants, line 155.** [JZ, Theorem 3.2] is a quantitative form of the test (Theorem 1 of [MNH]), with the hypothesis ‖(HΩ)′‖_∞ ≤ πσ/2; it constructs no majorant. The authors say this themselves. The sentence stands in the paragraph on majorants and reads as if it were one.

Old text (occurs once):
```latex
Quantitative versions for regular weights are in \cite[Theorem~3.2]{JZ} and in the unrefereed preprint \cite[Theorem~1.3]{Lis}.
```
New text:
```latex
Quantitative versions are in \cite[Theorem~3.2]{JZ} (of the test, for weights whose Hilbert transform has a small Lipschitz constant) and in the unrefereed preprint \cite[Theorem~1.3]{Lis} (of the theorem, for H\"older continuous $\Om$).
```

**M5 (MINOR), Section 1.4, The energy theorem, line 149.** Theorem 7.17 of [Li] is only the part 1 ≤ p < ∞; the part on the weights ω_ε is Theorem 7.18. The paper calls the two parts together the energy theorem.

Old text (occurs once):
```latex
Recent lecture notes \cite[Theorem~7.17]{Li} state the energy theorem without proof.
```
New text:
```latex
Recent lecture notes \cite[Theorems~7.17 and~7.18]{Li} state the energy theorem without proof.
```

The five replacements are in `code_audit2_v2/fixes.diff` (`patch -p1` in the paper folder). Tested on a copy: applies cleanly, three runs of pdflatex, 15 pages, no errors, no warnings, no overfull or underfull boxes.

## 4. Sources

| Reference | Opened? | Result |
|---|---|---|
| [MNH] §§ 0.2, 0.5–0.7, 1.8, 1.11, 1.14, 1.18, (2.14), Theorem 2, 3.1, 3.4, 3.5.4 | yes | The quotations of § 0.5, § 0.7 and § 3.4 (pp. 729, 730) agree word for word. "Ω ≡ 0 near the origin" is assumed there without loss of generality. § 1.11 says that any upper bound of (hΩ)′ is enough, and only the lower bound depends on σ. § 1.18 and [BeHa1] as described. |
| [Ko1] § 2, Lemma 5; § 5 | yes | As described (w even, continuous, ≥ 0). |
| [MP] §§ 5.1–5.2, Theorem 64 of [dB] as the source of the idea | yes (arXiv version) | Functional, weak compactness, first variation (5.1), Lemma 5 of § 2 for the passage to \|x\|g, exponents p < 1, κ ≥ 0: as described. |
| [Th] § 9 | yes | Iteration of Q_t f = max(f, P_t f), dyadic t → 0; credited there to Dynkin and to Grigelionis and Shiryaev. As described. |
| [Coh] Section 2.2 | yes | Obstacle problem with obstacle ω(x) + 2πσ\|y\|. As described. |
| [Li] Theorem 7.17 | yes | See M5. |
| [JZ] Theorem 3.2, [Lis] Theorem 1.3 | yes | See M4. |
| [HM] | yes | Mainly increasing functions; see M3. |
| [Va] | abstract and record | As described. |
| [BaHa] Theorems 1.2 and 1.4 | **no** (closed; the server of the Russian version did not deliver it) | The content agrees with [MNH, § 3.5.4], where both results are stated; the two theorem numbers are not verified. |
| [BM], [dB], [Du], [HJ], [Ko2], [CWW], [Ma] | not opened in this audit | Used for credit and for standard facts only. |

Bibliographic data (volume, year, pages, DOI) of all 12 items with a DOI agree with Crossref; the handle of [Coh] resolves; [BeHa1] agrees with zbMATH.

## 5. Abstract, introduction, credit, form

- The abstract and Section 1 claim nothing beyond the theorems. "As far as we know" is present. The credit to Koosis, de Branges and Makarov–Poltoratski for one-sided majorants is fair and prominent.
- Is the proof real-variable in the sense of [MNH, §§ 0.5–0.6]? Yes for the proof through Theorem 1.5. The proof through Theorem 1.4 estimates an approximate energy of the iterates; the paper says so.
- Novelty: searches on arXiv, zbMATH, Crossref, HAL and Zenodo. Recent related papers (arXiv:2611.35593, 2512.07271, 2509.21229, 2507.03452; Vasilyev, Dokl. Math. 107 (2023)) contain no real-variable proof of the energy theorem and no version of Theorem 1.6, as far as their abstracts and a keyword search of the texts show.
- House style: author line and `pdfauthor` correct; one unnumbered Acknowledgments subsection with the prescribed sentence; no internal vocabulary; no creator or producer in the PDF. The PDF agrees with the source. No warnings.

## 6. Own numerical checks (`code_audit2_v2/`, evidence only)

| File | Result |
|---|---|
| `check_sec4.py` | Galerkin scheme with exact kernels, 7 examples, ε = 1,…,1/16. The identity for J_ε(F_(m+1)) − J_ε(F_m) holds up to 6·10⁻¹⁵; (4.4) holds with ratio ≤ 0.87; F^(2ε) ≤ F^ε; (hu)′ ≥ −1.3(η+b). |
| `check_sec62_scales.py` | (6.7)–(6.9) for families on up to 53 scales and for families found by a hill climb: ratio in (6.7) ≤ 0.63, integral in (6.8) ≤ 3.8, sum in (6.9) ≤ 4.1. |
| `check_sec62_tree.py` | Six functions Ω on a block, up to 919 heavy cells: (6.1) with equality up to 10⁻¹⁴, μ(c) ≤ w(c) ≤ 4η\|c\|, e_I ≤ κ, Ω₁ − ⟨Ω⟩_I ≥ 1.7. |
| `check_test13.py` | Theorem 1.3 with jumps of hu of size 2.6π: v + hs agrees with −log of the canonical product over the jumps of n (spread 3·10⁻³, truncation); (3.3) holds for ε = 1, 0.1, 0.01. |
| `check_formulas2.py` | (4.2), (4.9), Lemma 6.2 (quotient at most 6.7 in the tests), (7.1), j²E(k_j) bounded, energy of log log(1/\|x\|). |
| `check_optional_growth.py` | See Section 7. |

## 7. Optional: the question in Section 1.5 (`optional_growth.diff`)

Section 1.5 asks for a real-variable proof of the theorem of Makarov and Poltoratski with a phase τ, τ′ ≥ δ|x|^ν near infinity, ν > 0 (their κ). The construction of Section 6.2 gives one. The optional diff replaces Section 1.5 by Theorem 1.7, adds its proof as Section 6.4 (a little more than one page; the paper then has 16 pages) and mentions the result once in the abstract, in Section 1.3 and in Section 1.4. The numbers of the present statements and formulas do not change.

**Theorem 1.7.** Let ν ≥ 0, L(Ω) < ∞, E((1+|x|)^(−1−ν/2)Ω) < ∞, τ ∈ C¹(ℝ), τ′(x) ≥ δ|x|^ν for |x| ≥ x₀, σ > 0, 1 ≤ q < ∞.
(a) For every p < 1 there is an outer function f = e^(−(w+ihw)) with ∫|f|^p e^(qΩ) < ∞ and f̄e^(iστ) = γf, |γ| = 1.
(b) If also τ′ = O((1+|x|)^d), there is a nonzero f ∈ L²(ℝ) with f̂ = 0 on (−∞,0), f̄e^(iστ) = f and ∫|f|^p e^(pΩ) < ∞ for all p ∈ [1,q].

Idea. In the block J the threshold η is replaced by η|J|^ν. The energy condition gives Σ_J|J|^ν s_J < ∞, the geometry of Step 3 does not change, and the result is (hΩ₁)′ ≥ −C_νη(1+|x|)^ν. For p < 1 no upper bound for |f| is needed. For (b) one uses the inequality w ≥ P_ε∗w − C on (l,l+1) with ε = (2+|l|)^(−d−1); this loses only a multiple of log(2+|x|).

Status: written and checked twice by me, seen by nobody else. **It needs a check by another person before it is printed.** Part (a) is, in substance, the theorem of Makarov and Poltoratski; the real-variable proof is new as far as I can tell. Numerical test (ν = 1, two large jumps of hu): the fraction of the L² norm squared of f on negative frequencies is 3·10⁻⁷ (truncation at |x| = 26). The diff is to be applied after `fixes.diff`; tested: 16 pages, no warnings.
