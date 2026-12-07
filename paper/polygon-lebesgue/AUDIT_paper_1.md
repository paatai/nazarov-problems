# Paper audit 1 — paper/polygon-lebesgue

Auditor: paper auditor 1 (independent; `AUDIT_paper_2.md` not read). Started 2026-12-07 06:00 UTC.
Version audited: `main.tex` md5 53a871c29da705fddd0ffb13862d63a1 (945 lines), `main.pdf` md5 5b7a63464e81863e5b5f6cfe1c710917 (20 pp.).
NP draft: `kkr.tex` fetched into `/tmp/pa1/` from the web archive (the `web/2022` link redirects to the snapshot of
2023-03-22 04:10:41 GMT; 1573 lines; md5 cb6810181e5f0008c6c37b22b01bcee4; all four CDX snapshots have the same digest).

Status: COMPLETE (06:48 UTC). 06:06 UTC: derivations of task 2 written, before reading the paper's proofs of §6 and Remark 5.2 (only the
statements of Definition 6.1, Lemmas 6.2, 6.3(a), Proposition 6.4, Lemmas 6.5, 6.6 and Theorem 6.7 had been read).
06:14 UTC: §§2–5, §6 and the NP checks done (see Detailed checks); §7–§9, references, build and numerics pending.
06:29 UTC: quotations/attribution (T3), references (T4), build and reruns of `checks.py`, `norms.py` (T5) done; numerical
cross-check N1 of Proposition 6.4 running.
06:44 UTC: N1 done except (C2) at λ = 1602.31; Summary, verdict, required changes and optional suggestions written.
06:48 UTC: (C2) at λ = 1602.31 added; audit complete.

## Summary
- **Mathematics (task 1).** Every inequality, constant and quantifier of the verified results was checked line by line: the exact
  formula (Lemma 3.1), the reduction (Lemma 3.2), Proposition 4.1 with Lemmas 4.3–4.7 (case b_k = w_k, window [0, λ]), Theorem 4.2,
  Theorem 1.3, Lemma 5.1, Corollary 1.4 (including NP's statement (4) against NP §2 and its proof in NP §5), Proposition 6.8 and
  Corollary 1.5. No error found; all explicit constants (55, 2.5, 27L, 6L, 6.6L³/c, 33L, …) check out.
- **Beyond the verified list (task 2).** I derived Proposition 6.4 (every polygon, every real λ ≥ 3), Lemma 6.5 (s sides),
  Lemma 6.6, Theorem 6.7 and Remark 5.2 before reading the paper's proofs (D1–D6), then compared. All five are **VALID**; the paper's
  proof of Proposition 6.4 takes a different route from mine in the x-direction (three s-ranges instead of rows), and both work.
  A numerical check (N1) on three non-convex polygons (columns of two intervals, lattice points on a lower side, vertical
  sides, irrational slopes) with non-integer λ up to 1602 is consistent with ∬|R_λ| = O(log λ); for the cleanest of them the ratio
  ∬|R_λ|/log λ stays in [0.69, 0.72] while the boundary sums grow like log²λ.
- **Quotations and attribution (task 3).** Both questions and item 4) are quoted verbatim with correct draft line numbers; the
  credits to NP, Kolomoitsev–Lomako and Kolomoitsev–Liflyand are fair, and novelty is phrased "as far as we can tell". Three
  citation/attribution inaccuracies: a wrong line range (R1), an overstated identification of Corollary 7.8 with NP's formula (R2),
  and an omission of NP's Proposition 2 II in the discussion of Question 9.3 (R3).
- **References (task 4)** correct. **Build (task 5)** clean, committed PDF current, metadata and author line exact, the only
  mention of tools is the prescribed sentence at line 918; `checks.py` and `norms.py` reproduce `checks.txt` and `norms.txt` byte for
  byte, and every number in §8 matches.

## FINAL VERDICT
**PASS WITH MINOR REVISIONS** (R1–R3 below; all three are wording/citation fixes, none affects a result).

## Detailed checks

### T1. Mathematics of the verified results (line by line)
**§2 (lines 151–248).**
- Lemma 2.1 (162–174): (a) |sin πτ| ≥ 2‖τ‖ and 2(1/2 + (1/2)log N) = 1 + log N ✓; (b) 1 − e(τ) = −2i sin(πτ)e(τ/2) gives
  G = 1/2 + (i/2)cot πτ ✓; (c) ✓; (d) Σ v e(vτ) = N D_N − Σ_{u<N} D_u ✓, bound 2N(1 + log(N + 1)) ✓.
- Lemma 2.2 (176–189): 1/sin y − 1/y ≤ (y³/6)/(2y²/π) = πy/12 ≤ π²/24 ✓; |Θ| ≤ 1/2 actually, ≤ 1 as stated ✓; the
  integration by parts and the constant 4/π² ✓.
- Lemma 2.3(a) (194–207): Herglotz function F with Re F > 0, F(e(t)) = i f(t) (checked: (e(φ)+e(t))/(e(φ)−e(t)) = i cot π(t − φ)),
  U = π^{−1}arg(F − is) ∈ (−1/2, 1/2), boundary values ±1/2, U(0) = −π^{−1}arctan(s/A); hence |{f > s}| = 1/2 − π^{−1}arctan(s/A)
  for all real s and |{|f| > s}| = (2/π)arctan(A/s) ✓. (b) |P| ≤ B + (|f_u| + |f_v|)/2 ✓; four-part splitting with Σ ≤ √2 Σ|c_k| and
  the weighted pigeonhole give 8√2/(πσ) ✓; for y ≥ 2B: 2·(8√2/π)·(2B/y) = 14.40B/y < 15B/y ✓.
- Lemma 2.4 (216–226): d_m ≥ mδ/2 in case (a), d_m ≥ (m − 1)δ/2 in case (b) ✓; Σ_{i=2}^{n} 1/i ≤ log n ✓.
- (2.1) and Lemma 2.6 (229–248): the integer representation (d, b) = x(q_m, p_m) + y(q_{m+1}, p_{m+1}), xy < 0 for y ≠ 0, x ≠ 0, the
  sign alternation of q_mβ − p_m, and β_{m+1} ≤ a_{m+1} + 1, q_{m−1} ≤ q_m ≤ d, m + 1 ≤ n ✓ (m = 0 with q_{−1} = 0 and the case
  q_0 = q_1 = 1 also fine).

**§3 (250–288).** Lemma 3.1: ωF = F + q ✓, ĥ(0) = w₀, ĥ(k) = w_k ✓, inversion ✓; (b) bounds and Λ_q ≤ (1 + log q)/2 ✓ (each |k|
at most twice); (c) ✓. Lemma 3.2: |γv| < 1/q for v ≤ λ < q_{n+1} ✓, the two cases q ∤ v, q | v ✓, the identity for the difference ✓;
the final bound (2/q)(1 + log(λ + 1)) + 1 + log λ ≤ 3(1 + log(λ + 1)) holds also for q = 1 (n = 0) ✓.

**§4 (290–449), case b_k = w_k, window [0, λ]; in fact every step uses only |b_k| = |w_k| and N, so the proof as written also covers
arbitrary phases and windows (item 1 of the beyond-the-list statements; for audit 2, but I found no problem).**
- Theorem 4.2 (310–319): w₀ < 1/2, |T_q(λ + 1) − T_q(λ)| ≤ C ✓; additive terms absorbed since (log λ + L)log L ≥ 1.8 ✓.
- Bookkeeping (323–332): Λ ≤ L/2 ✓; J = ⌊log₂(q/2)⌋, |B_j| ≤ 2^{j+1}, J₁ ≤ log₂ q ≤ 1.4427 log q ≤ 1.45L ✓; (4.1): 0 < |k − k′| < q ✓;
  δ_j = c2^{−j−2} ✓.
- Windows (334–357): Y = 8L²/c ≥ 32/c, ρ_k ≤ c/(32|k|) ✓; (4.2): c/(2|k′|) ≥ 2c/(L²|k′|) = 16ρ_{k′} since L² ≥ 4 ✓;
  U_k ∩ U_{k′} ≠ ∅ ⟹ |k′| > 15|k| ✓; (4.3) ✓; sandwich (4.4) ✓.
- Lemma 4.3 (362–368): Lemma 2.4(a) gives (2^{j+3}/c)(1 + (j + 1)log 2) ✓; 16(1 + m log 2) ≤ 27.1m for m ≥ 1 (16 + 11.09 = 27.09) ✓;
  Σ_{m ≤ J₁} m² ≤ J₁³ ✓; with the symmetry factor 2: 54.2 ≤ 55 ✓.
- Lemma 4.4 (372–381): |k′| > 15|k| ✓; at most 2^{j+4−i}/(cY) + 1 indices ✓; log(3·2^{m+1}) ≤ m + 3 ✓; block sum
  (8/(cY) + 2^{i−j−1})(j − i + 3) ✓; Σ_{j ≤ J} Σ_{m ≤ j}(m + 3) ≤ 4J₁³ ✓; Σ_{m ≥ 1} 2^{−m−1}(m + 3) = 2.5 ✓.
- Lemma 4.5 (383–392): both cases k ∉ Π(k′) (‖t − x_{k′}‖ ≥ d/2 on U_k) and k ∈ Π(k′) (V_k ∩ U_{k′} = ∅, ρ_{k′} ≤ ‖t − x_{k′}‖ < 3ρ_k)
  ✓; E_U via (4.3), (4.2) ✓; numerics: (59.5/8)·3.05 = 22.68, 2.5·1.45 = 3.63, so E_B ≤ 26.4L ≤ 27L; (220/120)·3.05 = 5.59 ≤ 6 ✓.
- Lemma 4.6 (397–411): η_j = 2^{−j−1}/Y ✓; Lemma 2.4(b) gives Y/2 + (j + 1)log 2/c per block ✓; log 2·J₁(J₁ + 1)/2 ≤ 0.7J₁² ✓;
  Z₀ ≤ 5.8L³/c + 1.47L²/c ≤ 6.54L³/c ✓; layer-cake with min(1, 15Λ/y) ✓; monotonicity of x(1 + log⁺(Z₀/x)) ✓; 6.6/7.5 < 1 ✓.
- Lemma 4.7 (415–434): replacement cost ≤ (K/q)(1 + log(X/K)) ✓ (both cases; ⌊q/2⌋ ≥ q/3 for q ≥ 2); the q-even term ✓;
  Σ_{k ≤ K}(1/k)log(X/k) = (1/2)(log²X − log²(X/K)) + O(1 + log X) ✓; the comparison of log²(X/K′) with (log⁺(2X/q))² in the cases
  q = 2, X < ⌈q/2⌉, X ≥ ⌈q/2⌉ (1 < q/(2K′) ≤ 2 checked for q = 3 and q ≥ 4) ✓.
- Proof of Proposition 4.1 (436–449): Nρ_k = X/|k| ✓; log 8 ≤ 3 log L ✓; 0 ≤ log²N − log²X ≤ 2 log N log Y ✓; 2X/q ≤ N/q ✓; the
  elementary inequality (log⁺u)² − (log⁺v)² ≤ 2 log⁺u log(u/v) (three cases) ✓; X < 1 case ✓; 27L + 6L = 33L ✓.

**§5 (451–478).** Theorem 1.3: reduction to ⌊λ⌋ changes the main term by ≤ (4/π³)log λ/⌊λ⌋ ✓; L ≤ 2 log λ and
log L ≤ 2 log log λ for λ ≥ 8 (log log 8 = 0.732 > log 2) ✓. Lemma 5.1 ✓ (q_{n+1} ≤ (a_{n+1} + 1)q_n). Corollary 1.4: (a) q_n = 1 ⟹
q_{n+1} ≤ A + 1 ✓; (b) q_2 ≥ 2 ✓; (c) see T2; (d) p > −q^{1−M} > −1 and p < q + q^{1−M} < q + 1 give 0 ≤ p ≤ q ✓, Borel–Cantelli-type
covering ✓.

**§6 verified parts.** Proposition 6.8 (648–661): sides, signs ε = −1 (bottom), +1 (hypotenuse) ✓; β_{Γ₀} = −(1/2)Σ_{0<m<λ}e(mτ) ✓;
‖β_{Γ₁} − S_λ‖₁ ≤ 1 + (1/2)(1 + log λ) ✓; M_λ ≤ I_λ + C log λ ✓; I_λ(α) ≤ C_α log²λ (rational, integer and irrational cases, Lemma 3.2
with ⌊λ⌋) ✓; Lemma 6.5 with three distinct slopes ✓. Corollary 1.5 (663–665) ✓ (λW_α ∩ Z² depends only on ⌊λ⌋; 6/π³ + 2/π³).

### T2. Corollary 1.4(c) and NP's statement (4)
NP §2, item 4) (draft lines 662–664): "if α ∉ Q and |α − p/q| ≤ 1/q^M with some M > 2 for infinitely many rationals p/q, then no limit
… exists". The paper's use (line 470): μ(α) > 2, 2 < M < μ(α) ⟹ |α − p/q| < q^{−M} infinitely often ✓ (hypothesis matches; NP allow
arbitrary rationals). NP's proof in §5 (lines 1044–1202) checked line by line: reduction |I_λ(α) − I_λ(p/q)| ≤ C log λ for
λ ≤ q^{M−1} (γλ ≤ 1/q) ✓; λ = ℓq − 1, 1 ≤ ℓ ≤ q^{M−2} ✓; |φ̂(k) − 1/(2πik)| = 1/(2q) + O(|k|/q²) for 0 < |k| ≤ q/2 ✓; replacement
of F by the step function f, ∫|F − f| = O(1) ✓; on Δ_j the substitution β = q(t − j/q) gives |e(ℓβ) − 1|·|−1/(4π²k_jβ) + b_j| with
b_j independent of ℓ ✓; Σ|b_j| ≤ (π/4)I_{q−1}(p/q) + O(log q) ✓ (evenness); first term (1/|k_j|)((2/π³)log ℓ + O(1)) ✓; min-integral
≤ (2/|k_j|)(1 + log⁺(|k_j||b_j|)) ✓; log⁺x ≤ εx + 2 log(1/ε) ✓, ε = 1/log q gives O(log q log log q) ✓; so
I_{ℓq−1}(p/q) = (4/π³)log q log ℓ + const(q) + o(log²q), which contradicts L(α)(log q + log ℓ)² + o(log²q) on
log ℓ ∈ [0, (M − 2)log q] (strict convexity, also when L(α) = 0) ✓. (Harmless typo in NP line 1131: "j ≠ 0" should be "j = 0".)
**Corollary 1.4(c) and the "only if" part of Corollary 1.5 are correctly derived and correctly attributed.**

### T3. Quotations and attribution
Sources in `/tmp/pa1/`: the NP draft (above) and the arXiv sources of [KL18] (1801.00608) and [KLi21] (2004.12236); line numbers
are those of the files, counted with `awk`.
- NP §0 item 3) (paper lines 70–72): verbatim against draft lines 478–484; the quotation starts in the middle of line 478, as the paper
  says; only macros differ (`\build{\int\!\!\int}` → `\iint`, `\wt{\Dc}` → `\widetilde{\mathcal D}`) ✓.
- NP §2 question (lines 80–86): verbatim against draft lines 692–702, starting in the middle of line 692 with "If we denote";
  `\underline{\lim}`, `\overline{\lim}` rendered as `\varliminf`, `\varlimsup` ✓.
- Item 4) (line 80): verbatim against draft lines 662–664 (final semicolon dropped) ✓. Main proposition at 639–672 ✓; the paraphrases
  of items 1), 2), 3), 5) match ✓; "proved in [NP, §5]" ✓ (lines 1044–1202, see T2).
- §0 items 1)–3) at 443–484 ✓; formula (*) at 464–474 ✓; its reference is blank (`[]`) in the draft ✓, and "presumably [Po]" is
  hedged ✓.
- Method and credits (line 139): Lemma 3.2 ↔ NP §3 lines 785–807 (Dirichlet's theorem, the two signs of γ) ✓; NP's infinite expansion
  Σ φ̂(k)D_λ(t + kα) at 739–781 ✓; isolating a single peak ↔ the lower bound of NP §4 ✓. Line 141: §6 outline at 1206–1290, property
  5) and the shear inequality ✓. Line 544: NP §1 lines 496–624 (derivation of (*)) and §6 lines 1210–1245 (trapezoids T(Γ), "small
  terms") ✓. Line 669 (1246–1279) ✓. Line 757: the shear inequality is stated without proof at 1258–1265 ✓.
- **Line 723**: "these are proved in \cite[\S3, lines 785--834]{NP}" — item 1) (= (iv)) is proved at lines 739–781 (ending "proving
  (1)"); the upper half of item 2) at 785–807 and item 5) at 811–834. → R1.
- **Line 791**: "Corollary 7.8 is the formula of [NP, §6, lines 1269–1279]" — NP's formula reads
  L_λ = ∬|D̃_{W,λ}| + Σ_α ∬|Σ_{Γ: α_Γ = α} ε(Γ) e^{2πiν_Γλs} Σ_{a_Γλ ≤ m ≤ b_Γλ} {αm + λν_Γ} e^{2πim(t+αs)}| + o(log²λ), i.e. the
  boundary sums are already split into groups of parallel sides, whereas Corollary 7.8 has the single term ∬|Σ_Γ ε_Γ B_Γ|. Corollary
  7.8 is the separation of D̃_λ from the boundary sums (NP lines 1256–1257); the separation of slopes (1257–1265) is carried out in
  the paper only for polygons without parallel sides (Theorem 7.9). → R2.
- **Line 905** (after Question 9.3): NP §6, Proposition 2, part II (lines 1521–1532) asserts that the quantities I′_λ(α_j) "satisfy
  (1)-(4) and two-dimentional analog of (5)", in particular item 4). For a side Γ without parallel partner, 𝓜_α I′_λ(α) = ‖β_Γ‖₁ +
  O(log λ) (𝓜_α = 4/π; {·} versus ψ and closed versus open ranges cost Dirichlet kernels). So, granting NP's assertion, Question 9.3
  has a positive answer whenever exactly one slope of W has μ > 2 and the other slopes are rational (NP's Proposition 2 alone) or have
  exponent 2 (with Theorems 7.3 and 7.9). The paper mentions part II only for Question 9.4 (line 913) and says at line 905 that
  "one would need a version of item 4) of [NP] for the sums f_{α,θ,N}, uniform in θ", which hides that NP assert such a statement
  (with the sketchy §6 proof that the paper itself calls an outline, line 141). → R3.
- [KLi21]: Theorem C (source lines 286–301) restates NP's results with norms over [−π,π]² and [−π,π]: factors 4π² and 2π ✓; the
  common value 2π·2/π³ = 4/π² (line 121) ✓. The quotation at line 93 is verbatim from the remark at source lines 484–488, the first
  remark of §2 (Remark 2.1 in the arXiv numbering) ✓. The two-dimensional formula (source lines 333–340) and line 915 ✓ (see O2).
- [KL18]: "does not hold in general" (line 93) is verbatim from source line 201 ✓. Line 70 says that the rational-slope asymptotics
  "is derived in [KL18, §1] from a result of Skopina"; KL18 (lines 195–199) only state that it "follows from the result of Skopina
  [Sk] (see also [NP], [P2])" → O1.
- Novelty: line 93 "As far as we can tell, neither question has been answered."; line 143 "As far as we can tell, … are new." ✓,
  consistent with `targets/polygon-lebesgue/AUDIT.md`; the "only if" parts and the rational cases are credited to NP and the work
  recalled there ✓.

### T4. References
All seven entries agree with Crossref (the five DOIs re-resolved during this audit: authors, title, journal, volume, issue, pages,
year) and with zbMATH Open for the Russian originals:
[Bo] Philos. Trans. R. Soc. Lond. 147 (1857) 745–803, doi:10.1098/rstl.1857.0037 ✓; [Kh] Khinchin, *Continued fractions*, Univ. of
Chicago Press, 1964 ✓; [KL18] Trans. Amer. Math. Soc. 370 (2018), no. 10, 6909–6932, doi:10.1090/tran/7225, arXiv:1801.00608 ✓;
[KLi21] Proc. Amer. Math. Soc. 149 (2021), no. 7, 2911–2926, doi:10.1090/proc/15438, arXiv:2004.12236 ✓; [NP] Algebra i Analiz 7
(1995), no. 4, 214–238; St. Petersburg Math. J. 7 (1996), no. 4, 663–680; the archive URL (timestamp 20230322041041) is the snapshot
audited ✓; [Po] Zap. Nauchn. Sem. LOMI 149 (1986) 142–149; J. Soviet Math. 42 (1988), no. 2, 1640–1646, doi:10.1007/BF01665052 ✓;
[Sk] Zap. Nauchn. Sem. LOMI 125 (1983) 154–165; J. Soviet Math. 26 (1984), no. 6, 2404–2411, doi:10.1007/BF01680022 ✓.
No company names in the bibliography ✓.

### T5. Build, writing rule, numerics
- Three `pdflatex` passes of a copy in `/tmp/pa1/build`: exit 0; final log without warnings, undefined references or citations, and
  without overfull/underfull boxes; 20 pages ✓.
- The committed `main.pdf` is current: `pdftotext` of the committed PDF and of the fresh build are identical, and `main.pdf`
  (05:54:46) is newer than `main.tex` (05:53:53) ✓.
- Metadata (`pdfinfo`): Title = paper title, Author "Curated by Paata Ivanisvili", Creator, Producer, Subject, Keywords empty, no XMP
  stream; all 29 fonts embedded ✓. Line 5 (`\hypersetup`) and line 36 (`\author{\NoCaseChange{Curated by Paata Ivanisvili}}`) ✓.
- The last line before the bibliography (line 918, under `\subsection*{Acknowledgments}`) is exactly the prescribed
  acknowledgment sentence, character for character (not repeated here because of the writing rule) ✓. A case-insensitive search of
  `main.tex`, the PDF text, `STATUS.md` and `code/` for company, product and AI-lab names and email domains finds nothing else ✓.
- `code/checks.py` rerun (copy in `/tmp`, 2 threads, 14 s): output byte-identical to `checks.txt` ✓. `code/norms.py` rerun (67 s):
  byte-identical to `norms.txt` ✓. Every number in §8 and Tables 1–3 matches: D ∈ [1.6066, 1.7596], log²λ from 54.4 to 227.3, mean of
  the last eight second differences 0.0286 against (4/π³)log²φ = 0.0299; (I − T)/log λ from 0.353 to 0.246 (not monotone),
  (2/π³)log²λ − I = 4.73 and I/log²λ = 0.0449 at 5.5·10⁶; inhomogeneous differences in [1.828, 1.943] with spread 0.029, 0.042, 0.038
  < 0.05 per N; Δ/Δ_{9.2} from 0.177 to 0.666 ("between 18% and 67%"), |Δ_{1.3}| ≤ 0.0098 < 0.01; largest grid discrepancy
  5.7·10⁻³ < 6·10⁻³; λ/Q² < 4.6·10⁻¹⁸ < 10⁻¹⁷ ✓. (The scripts use α = [0; 1, 1, …] = φ − 1, which gives the same sums as φ.)

## Derivations for the statements beyond the verified list (task 2)

Written before reading the paper's proofs of Proposition 6.4, Lemmas 6.2, 6.5, 6.6, Theorem 6.7 and Remark 5.2. Notation of the
paper: ψ(x) = {x} − 1/2; non-vertical side Γ = graph of y = α_Γ x + ν_Γ over [a_Γ, b_Γ]; ε_Γ = +1 (int W below Γ) or −1;
y_Γ(x) = α_Γ x + λν_Γ; B_Γ(t,s) = Σ_{m ∈ Z ∩ (λa_Γ, λb_Γ)} ψ(y_Γ(m)) e(mt + y_Γ(m)s); Q = [−1/2, 1/2]². I write N for the number
of sides (the paper's s, which clashes with the variable s).

### D1. Column formula (Lemma 6.2) — VALID (my derivation)
For f ∈ C¹[y₁, y₂], Stieltjes integration against ⌊y⌋ = y − 1/2 − ψ(y) over (y₁−, y₂] gives
Σ_{n ∈ Z ∩ [y₁,y₂]} f(n) = ∫_{y₁}^{y₂} f − ψ(y₂)f(y₂) − ψ(y₁−)f(y₁) + ∫_{y₁}^{y₂} ψ f′, and ψ(y₁−) = −ψ(−y₁) for every real y₁
(both cases y₁ ∈ Z and y₁ ∉ Z checked). With f(y) = e(ys) and ψ(y) = −Σ_{r≠0} e(ry)/(2πir) (boundedly convergent, so termwise
integration is legitimate on [y₁, y₂]) one gets ∫ψ f′ = −Σ_{r≠0} c_r(s)(e(y₂(r+s)) − e(y₁(r+s))), c_r(s) = s/(2πi r(r+s)).
Moreover Σ_{r≠0}|c_r(s)| = (|s|/π)Σ_{r≥1} 1/(r² − s²) = 1/(2π|s|) − cot(π|s|)/2, which increases on (0, 1/2] (derivative
−1/(2πx²) + π/(2 sin²πx) ≥ 0), so it is ≤ 1/π < 2 log 2/π for |s| ≤ 1/2. This is exactly the paper's statement (its constant is
slightly generous).

### D2. Proposition 6.4 for every polygon and every real λ ≥ 3 — VALID (my derivation; different route for the x-direction)
*Regular columns.* Let m ∈ Z \ λX_W. The line x = m avoids the vertices, hence meets ∂(λW) only at relative-interior points of
non-vertical sides, each in exactly one side (relative interiors are disjoint and the point is not a vertex). By the half-disc
argument after Definition 6.1, int(λW) lies on exactly one side of λΓ near the crossing, so λW ∩ {x = m} is a finite disjoint union of
nondegenerate closed intervals [y_{Γ⁻}(m), y_{Γ⁺}(m)] with Γ⁺ upper and Γ⁻ lower; the sides crossed are exactly those with
λa_Γ < m < λb_Γ. Applying D1 to each interval and using −ψ(−y) = ψ(y) + 1_Z(y):
Σ_{n:(m,n)∈λW} e(ns) = C_m(s) − Σ_{Γ crossed} ε_Γ ψ(y_Γ(m)) e(y_Γ(m)s) + Σ_{Γ lower crossed} 1_Z(y_Γ(m)) e(y_Γ(m)s)
− Σ_{Γ crossed} ε_Γ Σ_{r≠0} c_r(s) e(y_Γ(m)(r+s)),  where C_m(s) = ∫_{λW ∩ {x=m}} e(ys) dy.
Summing e(mt)·(…) over regular m:
- the ψ-terms give −Σ_Γ ε_Γ B_Γ up to at most v_W missing terms per side, each of modulus ≤ 1/2;
- for each side and r the c_r-terms give e(λν_Γ(r+s)) Σ_m e(m(t + α_Γ(r+s))) over Z ∩ (λa_Γ, λb_Γ) minus ≤ v_W terms; the
  L¹(dt) norm of this Dirichlet kernel is ≤ C log(λ(b_Γ − a_Γ) + 2), and Σ_r |c_r(s)| ≤ 1/π, so these contribute ≤ C_W log λ;
- the lattice points on lower sides (term Z): for irrational α_Γ at most one m; for α_Γ = p/q they form an arithmetic progression
  m₀ + qj, the sum is e(m₀t + y_Γ(m₀)s) D_J(q(t + α_Γ s)) with J ≤ λ(b_Γ − a_Γ)/q, whose L¹(dt) norm over a unit interval is
  ‖D_J‖₁ ≤ C log(J + 2), uniformly in q.
*Irregular columns* (m ∈ Z ∩ λX_W, at most v_W): the actual column sum is a sum over at most C_W integer intervals of length ≤ Cλ plus
isolated points, so its L¹(ds) norm is ≤ C_W log λ; C_m(s) has L¹(ds) norm ≤ C_W(1 + log(1 + λ diam W)) (Lemma 6.3(a)-type bound).
Hence D_λ = Σ_{m∈Z} e(mt) C_m(s) − Σ_Γ ε_Γ B_Γ + R′ with ∬_Q |R′| ≤ C_W log λ.
*The x-discretization* H(t,s) = Σ_m e(mt)C_m(s) − D̃_λ(t,s) = ∫ e(ys)[Σ_{m} e(mt) 1_{λW}(m,y) − ∫ e(xt)1_{λW}(x,y) dx] dy.
For a.e. y (all y except vertex ordinates) the row λW ∩ {y = const} is a finite disjoint union of closed intervals whose endpoints
are x_Γ(y) on non-horizontal sides; apply the row version of D1 with frequency t (|t| ≤ 1/2 on Q). Each non-horizontal side Γ
contributes, over its y-range, ±∫ e(ys) ψ(±x_Γ(y)) e(x_Γ(y)t) dy and ±Σ_r c_r(t) ∫ e(ys) e(x_Γ(y)(r+t)) dy.
- Vertical side x = λx₀: the terms are ψ(±λx₀)e(λx₀t)K(s) and Σ_r c_r(t)e(λx₀(r+t))K(s) with K(s) = ∫ e(ys) dy over an interval
  of length ≤ Cλ, so ∫|K| ≤ 1 + log(1 + Cλ): contribution ≤ C_W log λ.
- Oblique side (slope α ≠ 0, ∞): substituting y = αx + λν, the first term is |α| e(λνs)∫_{λa}^{λb} ψ(x) e(x(t + αs)) dx
  = −|α| e(λνs) Σ_{r≠0} (2πir)^{−1} K(t + αs + r), |K(u)| ≤ min(λ(b − a), 1/(π|u|)). For fixed s, ∫_{−1/2}^{1/2} min(L, 1/(π|t + c|)) dt
  is ≤ C(1 + log L) and ≤ C/|c| for |c| ≥ 1; so ∬_Q ≤ C|α|(log(2 + |α|) log λ + 1). The c_r(t)-terms are bounded the same way
  with weights |c_r(t)| ≤ C/r². Horizontal sides meet only one row (measure zero) and contribute nothing.
So ∬_Q |H| ≤ C_W log λ, and R_λ = H + R′ satisfies ∬_Q |R_λ| ≤ C_W log λ. Nothing used integrality of λ; C_W depends on N_W, v_W,
A_W, the side lengths and diam W only (not on the denominators of rational slopes).
*Second claim.* For x ∉ λX_W, ∫_{λW∩{x}} e(ys)dy = (2πis)^{−1} Σ_{Γ crossed} ε_Γ e(y_Γ(x)s), so
D̃_λ(t,s) = (2πis)^{−1} Σ_{Γ non-vertical} ε_Γ e(λν_Γ s) K_Γ(t + α_Γ s), K_Γ(τ) = ∫_{λa_Γ}^{λb_Γ} e(xτ) dx, and
∫_{−1/2}^{1/2}|D̃_λ(t,s)| dt ≤ (2π|s|)^{−1} Σ_Γ (1 + log(1 + λ(b_Γ − a_Γ))) ≤ C_W log λ/|s|.
**Verdict D2: VALID.** (Numerical cross-check below, item N1.)

### D3. Lemma 6.5 for general N (no two sides parallel) — VALID (my derivation)
Divergence theorem: F_W(ξ) = Σ_Γ φ_Γ(ξ), φ_Γ(ξ) = (ξ·n_Γ)/(2πi|ξ|²) · ℓ_Γ e(m_Γ·ξ) sinc(πℓ_Γ u_Γ·ξ) (n_Γ outward normal, u_Γ unit
tangent, ℓ_Γ length, m_Γ midpoint), so |φ_Γ(ξ)| ≤ |ξ·n_Γ|/(2π|ξ|²) · min(ℓ_Γ, 1/(π|u_Γ·ξ|)). No two sides parallel ⟹ the N lines Rn_Γ
are distinct; choose δ = δ_W so that the double sectors S_Γ = {|u_Γ·ξ| ≤ δ|ξ|} are disjoint off 0 and |u_Γ′·ξ| ≥ c_W|ξ| on S_Γ for
Γ′ ≠ Γ. Off ∪S_Γ and for Γ′ ≠ Γ on S_Γ: |φ| ≤ C_W|ξ|^{−2}, contributing O(log R) on [−R,R]² ∩ {|ξ| ≥ 1}; |ξ| ≤ 1 contributes O(1).
On S_Γ, with ξ = a n_Γ + b u_Γ, |b| ≤ δ′|a|: replacing |a|/(a² + b²) by 1/|a| costs ≤ ∫∫ |b|/(2π²|a|³) = O(log R); then
∫_{|b|≤δ′|a|} |sin πℓb|/(π|b|) db = (2/π)∫_0^{πℓδ′|a|}|sin z|/z dz = (4/π²) log|a| + O_W(1), and
∫_{1≤|a|≤R′} (2π|a|)^{−1}((4/π²)log|a| + O(1)) da = (2/π³)log²R′ + O(log R′), where the a-range inside the square has
R ≤ R′ ≤ √2R up to a boundary layer [cR, CR] contributing O(log R). Summing over the N sides:
∬_{[−R,R]²}|F_W| = (2N/π³)log²R + O_W(log R), and ∬_Q|D̃_λ| = ∬_{[−λ/2,λ/2]²}|F_W| = (2N/π³)log²λ + O_W(log λ) (λ ≥ 4).
**Verdict D3: VALID.** (Parallel sides would put two φ's in the same sector; this is where NP's constants 𝓜_α enter.)

### D4. Lemma 6.6 for every polygon — VALID (my derivation)
With δ = 1/log λ: on |s| ≤ δ, ||D̃ − Φ| − |D̃| − |Φ|| ≤ 2|Φ| and ∬_{|s|≤δ}|Φ| ≤ 2δM; on |s| > δ, ||D̃ − Φ| − |D̃| − |Φ|| ≤ 2|D̃| and,
by D2, ∬_{|s|>δ}|D̃| ≤ 2C_W log λ · log(1/(2δ)) = 2C_W log λ log(log λ/2). Total ≤ 4C_W log λ log log λ + 4M/log λ for λ ≥ e²
(log(log λ/2) ≥ 0 there). Only the second claim of D2 is used, which holds for every polygon.
**Verdict D4: VALID.**

### D5. Theorem 6.7 for every polygon, every real λ ≥ 3 — VALID (my derivation)
Φ = Σ_Γ ε_Γ B_Γ satisfies ∫_{−1/2}^{1/2}|Φ(t,s)| dt ≤ Σ_Γ ‖β_Γ‖₁ = M_λ for every s (β_Γ has integer frequencies, so a shift by α_Γ s
does not change its L¹ norm over a period). L_λ = ∬|D̃_λ − Φ + R_λ| differs from ∬|D̃_λ − Φ| by ≤ C_W log λ (D2); apply D4. For
3 ≤ λ < e² every quantity is O_W(1) (L_λ ≤ #(λW ∩ Z²), ∬|D̃_λ| ≤ λ² area W, ‖β_Γ‖₁ ≤ (λ(b_Γ − a_Γ) + 1)/2), while
log λ log log λ ≥ log 3 · log log 3 > 0.1, so the inequality holds after enlarging C_W.
**Verdict D5: VALID.**

### D6. Remark 5.2 — VALID (my derivation from Theorem 1.3)
Hypothesis: ε > 0 and an infinite set 𝒩 of n with log a_{n+1} ≥ ε log q_n and log A_n/log q_n → 0 along 𝒩.
(i) λ = q_n (n ∈ 𝒩, large): Theorem 1.3 with the same n gives I_{q_n} = (2/π³)log²q_n + O(log q_n(log log q_n + log(A_n + 2)))
= (2/π³)log²q_n + o(log²q_n).
(ii) λ_n = q_n^{1+ε}: q_{n+1} = a_{n+1}q_n + q_{n−1} > a_{n+1}q_n ≥ q_n^{1+ε} = λ_n, so q_n ≤ λ_n < q_{n+1} and Theorem 1.3 applies
with the same n (only A_n enters). Main term (2/π³)log q_n(2 log λ_n − log q_n) = (2/π³)(1 + 2ε)log²q_n, error
O(log λ_n(log log λ_n + log(A_n + 2))) = o(log²λ_n) since log λ_n = (1 + ε)log q_n. Hence
I_{λ_n}/log²λ_n → (2/π³)(1 + 2ε)/(1 + ε)² < 2/π³ (as (1 + ε)² > 1 + 2ε).
Two sequences tending to ∞ with different limits: no limit. (The hypothesis forces μ(α) ≥ 2 + ε, since |α − p_n/q_n| < 1/(a_{n+1}q_n²)
≤ q_n^{−2−ε}; so this is a direct proof of item 4) of [NP] for this subclass only. The condition on A_n is genuinely restrictive,
e.g. a_{n+1} = q_n^n gives log A_n/log q_n → 1.) (1 + 2x)/(1 + x)² is decreasing on x > 0, so ε is the best exponent available.
**Verdict D6: VALID.**

### Comparison with the paper (read after D1–D6 were written)
- Lemma 6.2 (499–517): same Stieltjes argument; the series is obtained by Parseval against the periodization of e(ys)1_{[y₁,y₂]}
  (correct, r + s ≠ 0); |c_r| ≤ 1/(2π|r|(2|r| − 1)) and Σ_{r≥1} 1/(r(2r − 1)) = 2 log 2 ✓. Agrees with D1.
- Lemma 6.3 (519–533): (a) the majorant is even and radially nonincreasing, (2/π)(1 + log(πℓ/2)) ≤ 1 + log(1 + ℓ) for ℓ ≥ 2/π ✓;
  (b) h(τ) = 1/(e(τ) − 1) − 1/(2πiτ) is holomorphic in |τ| < 1, 0 ≤ m₂ + 1 − B < 1, 0 < m₁ − A ≤ 1, bound 2 + 2C_h ✓.
- Proposition 6.4 (536–577): Steps 1–3 coincide with my regular/irregular column analysis (X, B − B^♭, S₃, Z; for Z the paper uses
  that (t,s) ↦ qt + ps pushes Haar measure of T² to that of T, equivalent to my per-s argument) ✓. For S₁ − D̃_λ the paper uses the
  1/s representation and three s-ranges: |s| ≤ λ^{−2} (both ≤ C_Wλ²), λ^{−2} ≤ |s| ≤ s₀ = min(1/2, 1/(4A_W)) (|t + α_Γ s| ≤ 3/4, so
  Lemma 6.3(b) gives O(1/|s|), integral O(log λ)), s₀ ≤ |s| ≤ 1/2 (each part separately O(L/s₀)). This is a different route from my
  row-wise argument (D2); both are valid. Every real λ ≥ 3 is covered and C_W depends only on W (C₁ absolute, s₀ via A_W) ✓.
  The attribution sentence (line 544: NP §1 lines 496–624 for W_α, §6 lines 1210–1245 for general polygons) matches the draft ✓.
- Lemma 6.5 (581–618): same sector argument as D3, with explicit cones (θ₀, ε = sin(θ₀/4), ε′ = tan(θ₀/4) < 1/2, |y| ≤ |ξ| ≤ 2|y|),
  the boundary layers {1/2 ≤ |y| ≤ 1} ∪ {R/2 ≤ |y| ≤ R} and {R/2 ≤ |y| ≤ √2R} handled by (6.3), H − |G_Γ| ≤ |x|/(2π²|y|³) ✓,
  ∬_{Ω_Γ}H = (2/π²)∫_1^R K(ℓε′y)dy/y = (2/π³)log²R + O(log R) ✓; D̃_λ(t,s) = λ²F_W(λt, λs) ✓.
- Lemma 6.6 (622–631) and Theorem 6.7 (633–642): identical to D4, D5 (including the range 3 ≤ λ < e²) ✓.
- Remark 5.2 (475–477): the paper's bound (2/π³)(1 − (ε/(1 + ε))²) at λ = q_n^{1+ε} equals my (2/π³)(1 + 2ε)/(1 + ε)² ✓
  (the value is attained up to o(1), so "at most" is correct); q_n^{1+ε} < q_{n+1} holds as in D6 (the remark leaves this implicit).
**Verdicts for the beyond-the-list statements of my assignment:** Proposition 6.4 (general polygon, real λ ≥ 3): **VALID**;
Lemma 6.5 (general s): **VALID**; Lemma 6.6 (general polygon): **VALID**; Theorem 6.7 (general polygon): **VALID**;
Remark 5.2: **VALID**.

### N1. Numerical cross-check of Proposition 6.4 (scratch scripts `/tmp/pa1/prop64_check.py`, `/tmp/pa1/prop64_big.py`)
R_λ = D_λ − D̃_λ + Σ_Γ ε_Γ B_Γ on the grid t = j/N_g, s = (k + 1/2)/N_g of Q (N_g ≈ 10λ): D_λ by an exact separable DFT over the
lattice points of λW (boundary points included), D̃_λ by the edge formula, B_Γ by definition (ψ, open ranges, ε_Γ computed by a
point-in-polygon test). Two polygons, non-integer λ:
(P) the non-convex pentagon (0,0), (1, 1/2), (1, 1.1), (1/2, 0.6), (−0.2, 0.6 + 0.7φ⁻¹): a lower side of slope 1/2 through the origin
(lattice points on λΓ for every λ), a vertical side, a reflex vertex, an upper side of slope −φ⁻¹ and a steep lower side;
(C) a C-shaped octagon (0,0), (1, 0.1), (1.05, 0.4), (0.4, 0.4 + 0.65(√2 − 1)/4), (0.38, 0.7), (1.1, 0.7 + 0.144φ⁻¹), (1.08, 1.1),
(−0.05, 1): the lines 0.4 < x < 1.05 meet ∂W four times (columns of two intervals); irrational slopes −(√2 − 1)/4 (upper) and
φ⁻¹/5 (lower), a lower side of slope 1/10 through the origin, short steep sides (A_W = 20, so s₀ = 1/80);
(C2) a C-shaped pentagon with long, gently sloped sides, (0,0), (1, 0.1), (0.4, 0.1 + 0.6(√2 − 1)), (1, 0.7), (0, 0.7 + φ⁻¹/2): columns
of two intervals for 0.4 < x < 1, irrational slopes −(√2 − 1) (upper), 2 − √2 (lower), −φ⁻¹/2 (upper), a lower side of slope 1/10
through the origin and a vertical side (A_W = 2 − √2, so s₀ = 0.427).

| λ | (P) ∬\|R_λ\| | /log λ | (C) ∬\|R_λ\| | /log λ | (C2) ∬\|R_λ\| | /log λ | (C2) ∬\|D_λ − D̃_λ\| |
|---|---|---|---|---|---|---|---|
| 50.37 | 3.199 | 0.816 | 3.329 | 0.849 | 2.710 | 0.691 | 3.991 |
| 100.73 | 3.864 | 0.838 | 4.530 | 0.982 | 3.207 | 0.695 | 5.022 |
| 200.21 | 4.598 | 0.868 | 5.779 | 1.091 | 3.760 | 0.710 | 6.275 |
| 400.93 | 5.489 | 0.916 | 7.219 | 1.205 | 4.255 | 0.710 | 7.603 |
| 801.17 | 5.827 | 0.871 | 8.466 | 1.266 | 4.800 | 0.718 | 9.151 |
| 1602.31 | 5.994 | 0.812 | 10.101 | 1.369 | 5.339 | 0.724 | 10.868 |

N_g = 1024 and 2048 agree to 10⁻⁴ at λ = 100.73. For (C2), where the crude range s₀ ≤ |s| ≤ 1/2 of the proof is almost empty, the
increments of ∬|R_λ| per doubling of λ are 0.50, 0.55, 0.49, 0.55, 0.54 and ∬|R_λ|/log λ stays in [0.69, 0.73], while
∬|D_λ − D̃_λ| − ∬|R_λ| = 1.28, 1.81, 2.51, 3.35, 4.35, 5.53 has second differences 0.17, 0.14, 0.16, 0.18 per doubling, i.e. a
log²λ coefficient ≈ 0.17, comparable to 3·(2/π³) ≈ 0.19 for the three irrational sides: a clean confirmation of ∬|R_λ| = O(log λ)
once the boundary sums of Proposition 6.4 are removed. For (P) the increments are 0.67, 0.73, 0.89,
0.34, 0.17 and the ratio levels off. For (C) the ratio still rises slowly (increments 1.20, 1.25, 1.44, 1.25, 1.64); there more than
97% of ∬|R_λ| sits in |s| ≥ s₀ = 1/80, the range where the proof bounds S₁ and D̃_λ separately by Dirichlet-kernel norms of length
λ(b_Γ − a_Γ), and the short steep sides (lengths 0.02–0.05 in x) are still pre-asymptotic at λ ≤ 1600 (λ·0.02 ≤ 32); the values stay
far below the constant of the proof (of order N_W𝓛/(2πs₀) ≈ 100𝓛 here, 𝓛 = 1 + log(1 + λ diam W)). Evidence only; the verdict
rests on D2 and the paper's proof.

## Required changes
**R1 (line 723).** Item 1) of NP (= (iv)) is proved at draft lines 739–781, not within 785–834. Replace
"these are proved in \cite[\S3, lines 785--834]{NP}." by
"these are proved in \cite[\S3, lines 739--834]{NP}."

**R2 (line 791).** NP's formula at lines 1269–1279 already splits the boundary term into groups of parallel sides
(Σ_α ∬|Σ_{Γ:α_Γ=α} …|), while Corollary 7.8 has the single term ∬|Σ_Γ ε_Γ B_Γ|. Replace the sentence
"Corollary~\ref{cor:star-all} is the formula of \cite[\S6, lines 1269--1279]{NP}, where the remainder is $o(\log^2\lambda)$." by
"Corollary~\ref{cor:star-all} makes precise the separation of $\tD_\lambda$ from the boundary sums in \cite[\S6, lines
1256--1257]{NP}. The formula of \cite[\S6, lines 1269--1279]{NP}, with remainder $o(\log^2\lambda)$, in addition splits the second
term into the contributions $\iint_Q|\sum_{\Gamma:\,\alpha_\Gamma=\alpha}\eps_\Gamma B_\Gamma|$ of the groups of parallel sides; for
polygons without parallel sides this splitting, with remainder $O(\log^{3/2}\lambda)$, is carried out in the proof of
Theorem~\ref{thm:nopar}."

**R3 (line 905, after Question 9.3).** The paragraph should not suggest that no version of item 4) for the boundary sums is
available: NP's §6, Proposition 2, part II (lines 1521–1532) asserts it. Replace the last sentence
"In general one would need a version of item 4) of \cite{NP} for the sums $f_{\alpha,\theta,N}$, uniform in $\theta$, and control of
several slopes of exponent greater than $2$." by
"Part II of \cite[\S6, Proposition~2]{NP} (lines 1521--1532) states that the quantities $I'_\lambda(\alpha_j)$ attached there to the
slopes of $W$, which for a polygon without parallel sides equal $\frac\pi4\|\beta_\Gamma\|_1+O(\log\lambda)$, satisfy analogues of
items 1)--4). Granting this, Theorems~\ref{thm:shifted} and~\ref{thm:nopar} give a positive answer whenever exactly one slope of $W$
has irrationality exponent greater than $2$ and the other irrational slopes have exponent $2$. The argument of \cite[\S6]{NP} is only
an outline, however; a complete proof would need a version of item 4) of \cite{NP} for the sums $f_{\alpha,\theta,N}$, uniform in
$\theta$, and several slopes of exponent greater than $2$ would in addition require control of their interaction."

## Optional suggestions
- **O1 (line 70).** KL18 only state the rational-slope asymptotics as following from Skopina's result (source lines 195–199):
  "is derived in \cite[\S1]{KL18} from a result of Skopina \cite{Sk}" → "is stated in \cite[\S1]{KL18} as a consequence of a result
  of Skopina \cite{Sk}".
- **O2 (line 915).** Say on which side the factor sits. KLi21's term is $2\pi\int_{-\pi}^{\pi}|\sum_{0\le k\le n_1}\{n_2(1-k/n_1)\}
  e^{ikx}|\,dx=4\pi^2\|f_{\alpha,\theta,N}\|_1$ (source lines 337–338; their other terms $\frac{16}\pi\log n_1\log n_2$ and
  $\frac8\pi\log^2n_1$ are likewise $4\pi^2$ times ours), so e.g. "equals $4\pi^2\|f_{\alpha,\theta,N}\|_1$, that is,
  $\|f_{\alpha,\theta,N}\|_1$ in our normalization, with …"; the current "in our normalization and up to the factor $4\pi^2$" is correct
  but can be read either way.
- **O3 (Remark 5.2, line 476).** Add that q_n^{1+ε} ≤ a_{n+1}q_n < q_{n+1}, so that Theorem 1.3 applies at λ = q_n^{1+ε} with the
  same n; the value there is (2/π³)(1 − (ε/(1+ε))²) + o(1), so "at most" may be replaced by "equal to".
- **O4 (Theorem 6.7, line 634).** Write Σ over non-vertical sides in M_λ, as in Proposition 6.4 (β_Γ is defined only for
  non-vertical sides).
- **O5.** Proposition 6.4 for general polygons has no numerical companion in `code/`; a check like N1 (non-convex polygon,
  two-interval columns, lattice points on a lower side, non-integer λ) could be added to `checks.py`.

## Re-review (round 1)

Re-review by paper auditor 1, 07:09–07:17 UTC, of the revision described in `REVISIONS.md`; `AUDIT_paper_2.md` was read for this
round.

**Version checked.**
- `main.tex` md5 ae06bf845126a6ab1e3795cef2f94808 (945 lines) and `main.pdf` md5 2f104c7ef3a65bba199bdbfbb67e5f94 (20 pp.), as stated
  in the request and in `REVISIONS.md`.
- The working tree and HEAD agree for both files: `main.tex` was last committed in 897c78a, `main.pdf` in the later 89e5361.
- NP draft: the copy of `kkr.tex` used in round 0 (md5 cb6810181e5f0008c6c37b22b01bcee4, 1573 lines; line numbers are `awk` NR).
- Against the audited version (md5 53a871c2…), `diff` shows exactly 14 changed lines, each replaced by one line: 70, 136, 141, 367,
  476, 495, 644, 723, 737, 745, 791, 905, 913, 915. This is the list in `REVISIONS.md`. Nothing else changed, in particular not
  lines 5, 36 and 918.

### 1. My required changes
- **R1 (l. 723): applied correctly.** The sentence now gives one range per item, and each range is right in `kkr.tex`.
  - §3 begins at line 735.
  - Item 1) is proved at 739–781, ending "proving (1).".
  - The upper bound in item 2) is proved at 785–807 ("proving a half of (2)").
  - Item 5) is proved at 811–834 ("proving (5).").
  - This per-item form, from audit 2, is more informative than my range 739–834.
- **R2 (l. 791): applied correctly; the paragraph now says precisely what is new.** Checked against `kkr.tex`, §6:
  - The paragraph attributes each step of NP's argument to the right lines:
    - the decomposition at 1210–1244 has the remainder "small terms" (1236, 1243);
    - the separation of D̃ from the boundary sums is asserted at 1256–1257;
    - the separation of slopes is sketched at 1257–1265, with property 5) and the shear inequality;
    - the formula at 1269–1279 has Σ_α over the groups of parallel sides and the remainder o(log²λ).
  - The stated addition is a complete proof of the separation step for every polygon and every real λ ≥ 3, with the remainder
    O_W(log λ log log λ). This is exactly Corollary 7.8 (Theorem 6.7 with Lemma 7.5(i)).
  - "Up to O_W(log λ), NP's second term is Σ_α ∬_Q|Σ_{α_Γ = α} ε_Γ B_Γ|" is correct:
    - the closed range of m adds at most two terms of modulus less than 1 per side;
    - {x} = ψ(x) + 1/2 adds (1/2)e(λν_Γ s) times a Dirichlet kernel in t + α_Γ s, of L¹ norm at most (1/2)(1 + log(J + 1));
    - NP's ε(Γ), which is +1 when W and T(Γ) lie on the same side of Γ, is our ε_Γ.
  - Without parallel sides this term is Σ_Γ‖β_Γ‖₁ + O_W(log λ). Lemmas 6.5 and 7.5(ii) then turn NP's formula into the first formula
    of Theorem 7.9 with o(log²λ) in place of O(log^{3/2}λ).
  - This is consistent with the new sentence at l. 136 and with the unchanged novelty sentence (l. 143), which does not claim
    Theorem 7.9.
- **R3 (l. 905, with l. 913): applied correctly, and clearly conditional.**
  - Source: part II of Proposition 2 is at 1521–1532 (the I′_λ(α_j) "satisfy (1)-(4) and two-dimentional analog of (5)"), and 𝓜_α
    is defined at 1454–1465.
  - The only unconditional content is the evaluation for a single side, which is elementary and correct:
    - 𝓜 is the mean of |e((b_Γ − a_Γ)t) − 1| = 2|sin π(b_Γ − a_Γ)t|, i.e. 4/π; this is recalled at l. 911 ("below");
    - so I′_λ(α_Γ) = (π/4)‖Σ_{λa_Γ ≤ m ≤ λb_Γ}{α_Γm + λν_Γ}e(m·)‖₁ = (π/4)‖β_Γ‖₁ + O_W(log λ), at the same costs as in R2.
  - The consequence is introduced by "Granting item 4) for I′_λ" and followed by "We state this only conditionally, since the proof
    in [NP, §6] is an outline."
    - Its formula L_λ/log²λ = (2/π³)(s + s′ − 1) + (4/π)I′_λ(α)/log²λ + o(1) follows from both assertions of Theorem 7.9 and the
      evaluation above.
    - μ(α) > 2 gives the hypothesis of NP's item 4): |α − p/q| ≤ q^{−M} infinitely often, for some M > 2.
    - Without parallel sides, "exactly one side" means "exactly one slope". The case without other irrational slopes is included.
  - The last sentence ("rule out that the oscillations of their contributions cancel") is better than my "control of their
    interaction". By Lemma 7.7, sides of distinct slopes do not interact in L¹; what remains open is whether a sum of several
    non-convergent quotients can converge.
  - Line 913 now points to the I′_λ(α_j) recalled after Question 9.3 and keeps "their asymptotics is not determined there". This is
    consistent with the novelty claim for Theorem 1.6.

### 2. Audit 2's required changes
- **R1 (Lemma 7.5, l. 737 and 745): applied correctly, and every use satisfies the new hypothesis.**
  - The lemma is correct under λ ≥ max(3, 5/(b_Γ − a_Γ)):
    - λ(b_Γ − a_Γ) − 2 ≤ J ≤ λ(b_Γ − a_Γ) gives J ≥ 3 and J ≥ (3/5)λ(b_Γ − a_Γ), so |log J − log λ| ≤ C_W;
    - log λ > 1 absorbs the additive constants in (i)–(iii), and e^{−√log J} ≤ C_W e^{−√log λ}.
  - Uses (`grep lem:boundary-sums`: l. 644, 788, 791, 806, 810, 818):
    - l. 644 is the forward reference to M_λ ≤ C_W log²λ for λ ≥ 3, which the proof of Corollary 7.8 provides.
    - l. 788 applies (i) "for large λ". For 3 ≤ λ below max_Γ max(3, 5/(b_Γ − a_Γ)), M_λ ≤ Σ_Γ(λ(b_Γ − a_Γ) + 1)/2 is bounded, and
      log λ log log λ ≥ log 3 · log log 3 > 0.
    - l. 791 uses (ii) asymptotically.
    - l. 806 and 810 lie in the proof of Theorem 7.9, which begins "We may assume that λ is large" (l. 802).
    - l. 818 (Remark 7.10) applies the lemma at λ_n, λ′_n → ∞.
    - There is no other use.
- **R2 (l. 722/723):** the same point as my R1; applied in audit 2's per-item form (see above).
- **R3 (l. 791 and l. 136): applied correctly.**
  - Line 791: as under my R2.
  - Line 136 is accurate: "With o(log²λ) in place of O(log^{3/2}λ), this formula is, in substance, what the formula of [NP, §6,
    lines 1269–1279] gives for polygons without parallel sides". "In substance" covers the differences between {·} and ψ and
    between closed and open ranges of m, which cost O_W(log λ). The line points to the precise statement after Corollary 7.8.

### 3. Optional changes; no new unconditional claim
- **My O1 (l. 70):** correct; it matches the wording of KL18 (source lines 195–199).
- **My O2 (l. 915):** correct.
  - With x = 2πt, the term of KLi21, 2π∫_{−π}^{π}|Σ_{0≤k≤n₁}{n₂(1 − k/n₁)}e^{ikx}|dx, equals 4π²‖f_{α,θ,N}‖₁ exactly, with
    α = −n₂/n₁, θ = n₂ and N = ⌊n₁⌋.
  - §1.2 states the normalization factor 4π².
- **My O3 (Remark 5.2, l. 476):** correct.
  - For large n of the subsequence, a_{n+1} ≥ q_n^ε and q_{n+1} = a_{n+1}q_n + q_{n−1} give q_n < q_n^{1+ε} ≤ a_{n+1}q_n < q_{n+1}.
  - The values 2/π³ + o(1) and (2/π³)(1 − (ε/(1 + ε))²) + o(1) agree with D6. The error is o(log²λ) because Theorem 1.3 involves
    A_n only.
  - "At most" → "equals" is the only strengthened statement in the revision, and it is immediate from Theorem 1.3.
- **My O4 (l. 495):** correct.
  - The convention that Γ runs over non-vertical sides in Σ ε_Γ B_Γ and Σ‖β_Γ‖₁ fits every later use: M_λ, Theorem 6.7,
    Proposition 6.8, Corollary 7.8, Theorem 7.9 and Remark 7.10.
  - It does not touch sums over all sides (F_W and s in Lemma 6.5).
- **My O5:** not applied. This is acceptable: the numerics are evidence only, and N1 is recorded above.
- **Audit 2's O1 (l. 644):** correct. Lemma 7.5(i) gives the bound for large λ, and the proof of Corollary 7.8 gives it for every
  λ ≥ 3.
- **Audit 2's O3 (l. 367):** correct.
  - Bounding the ordered pairs with i > j by those with i < j justifies the factor 2.
  - 2 · 27.1 = 54.2 ≤ 55 matches the statement of Lemma 4.3 (J₁ = J + 1).
- **Audit 2's O5 (l. 141):** correct. 1246–1279 is the range used at l. 669; it covers the inhomogeneous sums (1246–1252), the
  separation (1256–1265) and the formula (1269–1279).
- **Audit 2's O2, O4 and O6:** not applied. This is acceptable: the constant in Lemma 7.2 is not used, §1.4 says that the printed
  translation was not compared, and the numerics are evidence only.
- **No new unconditional claim.**
  - The theorem-type statements are unchanged except the hypothesis of Lemma 7.5, which is strengthened, so the lemma is weaker.
  - The new unconditional sentences are:
    - the evaluation of NP's second term, and of I′_λ for a single side (elementary);
    - the identity at l. 915 (exact);
    - the value in Remark 5.2 (immediate from Theorem 1.3).
  - Every new statement about [NP] is either attributed ("asserts", "sketched") or explicitly conditional.

### 4. Build, metadata, writing rule
- **Build.** Three pdflatex passes on a copy in `/tmp/pa1/rr1/build` each exit with 0.
  - `main.log` has no warning, no undefined reference or citation, no overfull or underfull box and no error. The only
    case-insensitive hits are two occurrences of the package name `infwarerr`.
  - The PDF text has no "??".
  - The new cross-references render as intended: Corollary 7.8, Lemmas 7.4–7.7, Lemmas 6.5 and 7.5(ii), Remark 7.10,
    Theorem 7.9, Question 9.3 and §1.2.
- **Committed PDF current.** `pdftotext -layout` gives identical text for the committed `main.pdf` and for the fresh build;
  20 pages.
- **Metadata.**
  - The Title is unchanged, and the Author is exactly "Curated by Paata Ivanisvili".
  - Creator, Producer, Subject and Keywords are empty.
  - There is no XMP stream (`pdfinfo -meta` prints nothing), and all 29 fonts are embedded.
  - The `\hypersetup` line (l. 5) and `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 36) are unchanged.
- **Writing rule.**
  - In `main.tex` and in the PDF text, the only mention of tools is the prescribed acknowledgment sentence (l. 918). It is
    unchanged and still the last line before the bibliography.
  - A case-insensitive search of `REVISIONS.md`, `STATUS.md` and this report for company and product names finds nothing.

### Verdict (round 1): PASS
- My R1–R3 and audit 2's R1–R3 are applied correctly.
- The applied optional changes are correct and introduce no new error, and the reasons for the ones not applied are sound.
- No new unconditional claim was added.
- The build is clean, the committed PDF is current, and the metadata and the writing rule are respected.
- No required change remains.
