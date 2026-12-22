Curated by Paata Ivanisvili

# Paper audit 1 of `paper/bm-energy-real-variable`, version 2

Audited file: `main.tex`, md5 3c787c1e06275e42922874860520dbb2 (15 pages; same md5 at the start and at the end). Times: Pacific, 22 December 2026, 02:03–02:40.
The report and the code folder of the other auditor were not opened. Context read: `STATUS.md`, `REVISIONS.md`, the target's `AUDIT.md`.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 7. All seven concern credits and explanations; no statement, proof or constant has to be changed. The replacements are in `code_audit1_v2/fixes.diff` (tested: applies with `patch -p1`, compiles three times without warnings, 15 pages).

I re-derived every step of Sections 2–7 by hand. The two arguments that nobody but the writer had seen, Section 4 and Section 6.2, are complete and correct as printed.

## 1. Statements

| Statement | Correct as printed | Proof complete and correct | Remarks |
|---|---|---|---|
| Theorem 1.1 | yes | yes (Section 5.2), and a second time (Section 6.3) | contains both parts of the theorem quoted from the source, without the assumption Ω = 0 near 0 |
| Corollary 1.2 | yes | yes (Section 5.3) | constants checked: E(k) ≤ 2(8Λa+2a²), loss (2Λ/π) log(2+\|x\|) |
| Theorem 1.3 | yes | yes (Section 3) | K = M+6 suffices: 4 is lost in Lemma 2.3(d), 2 are kept for integrability |
| Theorem 1.4 | yes | yes (Section 4) | see 2.1 |
| Theorem 1.5 | yes | yes (Section 6.2) | see 2.2 |
| Theorem 1.6 | yes | yes (Section 7) | see 2.4 |
| Example after Theorem 1.1 | yes | the finite energy is only asserted | M5 |
| Lemma 2.1 | yes | yes | for all u ∈ L¹(P) |
| Lemmas 2.2, 2.3 | yes | yes | (c): 0 < r < 1 is used exactly where cos(πr/2) > 0 is needed |
| Lemmas 4.1, 4.2 | yes | yes | |
| Lemmas 5.1, 6.1, 6.2 | yes | yes | |
| Remarks 3.1, 6.3, 7.1 | yes | – | 7.1: argument completed by me, see 2.5 |

## 2. The points named in `STATUS.md`

**2.1 Section 4 (iteration for the odd function Ω/x).**
* *Lemma 4.1, Step 1.* ρ = F_m − P_ε∗F_m is in L² because ∫ρ² ≤ 4εℰ_ε(F_m); F_m itself is not needed in L². The cross term of ℰ_ε(F_m+φ_m) is (1/ε)∫_ℝ φ_mρ and converges absolutely by the same inequality. With (4.6) the terms ±2η∫φ_m dx/x cancel exactly, and J_ε(F_{m+1}) − J_ε(F_m) = −(1/ε)∫_X(φ_m² + φ_m P_ε∗φ_m) ≤ 0. The last sign uses φ_m ∈ 𝒪, which is shown before.
* *The bound J_0 does not depend on ε,* since P_ε(s) ≤ ε/(πs²). So (4.4) holds with the constant 1/(8π).
* *Step 2.* (4.2) is what makes the cost εη/x consistent under doubling: a solution for ε is a solution for 2ε. Minimality then gives F^{2ε} ≤ F^ε, and every F^{ε_i}, i ≥ m, satisfies the inequality for ε_m. Monotone convergence and Fatou give (4.5) and E(g) ≤ 4πJ_0.
* *Lemma 4.2, Step 1.* (4.8) is correct for odd ψ ≥ 0 on X that do not vanish near 0: ∫_Xψ dx/x is finite, and (2.4) with g ∈ L¹(P) justifies the limit.
* *Step 2.* The factor 1/2 between ϑ and its odd extension is right. The kernel bound |Hβ_z(t)| ≤ C/|t| is uniform in z, so Hg ≥ −C(η+b) with an absolute constant.
* *Step 3.* The identity (4.9) has the right sign (checked with multipliers and numerically). All three integrals converge absolutely, because ∫|g|/(1+|x|) < ∞.
* *Theorem 1.4.* b ≤ η + 4η²/(8πη) ≤ 2η. The case η = 0 is treated. The hypothesis "Ω = 0 on [−1,1]" of the target is indeed not needed.

**2.2 Section 6.2, Steps 2–5.**
* *Step 2.* A maximal heavy cell is not J, its parent is long enough to be tested and is not heavy; so (6.4). A cell of length 2^(−n)|J| outside the heavy cells is not heavy; so (6.5), and the choice of n gives both |I| ≤ κ_j and ⟨Ω⟩_I < 1.
* *Step 3.* (6.7): both cases of the minimum give the constant (2^(3/2) and 2^(3/5), both < 3). (6.8): the two ranges give 2·3^(5/2) and 15. (6.9): the constants 20, 4, 16 are right; ℓ(t)²+(x−t)² ≤ 5(r_c²+(x−x_c)²) holds for t ∈ c.
* *Step 4.* μ_c(c) ≤ w(c) follows from Lemma 6.1 with β_c = ⟨Ω⟩_c+Δ_c, β_Q = Δ_Q for the other cells above the leaves, and 0 for the leaves. The leaves of the heavy cells and the light cells form a partition of J, because |c| ≥ 2^(−n)|J|. The two half-lines are covered with the right end points.
* *Step 5.* The number of common cells gives Φ ≥ (i+2)log 2, also for r_c > |c|. At most two blocks have dist(x,J) < |J|/4 (ratio 9/4 : 3/4 = 3 < 4). Sum and integral may be interchanged, because all terms are nonnegative and |D|φ is dominated by C_φP. All constants are absolute; they do not depend on η, κ_j, N.

**2.3 Lemma 6.2.** Φ − ½log(1+x^(−2)) equals log 4 − ½log(1+x²) on [−1,1] and −½log(1+x^(−2)) for |x| ≥ 2, is smooth, and satisfies (2.2). The scaling in r is right.

**2.4 Theorem 1.6.** The energy bound (7.1) is right; in fact E(m_B)/B converges as B → ∞. Lower bound for ∫_{I_j}Ω₂dP: 1/(160C₁j) for j ≥ j₀, so the integral diverges. The lemma used is Lemma 2.1 for −Ω₂, which is in L¹(P); no local L² bound is needed.

**2.5 Remark 7.1.** If Ω₁ ∈ L¹(P) and hΩ₁ is Lipschitz, take a cut-off β. H(βΩ₁) = βhΩ₁ + (a locally bounded function), and it is O(1/|x|) at infinity, so it is in L². By Kolmogorov and Smirnov βΩ₁ + iH(βΩ₁) is a boundary function of class H¹ (locally), hence βΩ₁ = −H(H(βΩ₁)) ∈ L². So the remark is correct.

**2.6 Is the proof real-variable in the sense of the source?** Yes, with the qualification that the paper itself makes in the last paragraph of Section 1.4: the first proof estimates an approximate energy of the iterates, the second one does not.

## 3. Issues (all MINOR; exact texts in `fixes.diff`)

* **M1 (credit, Section 1.4).** [JZ, Theorem 3.2] is cited as a quantitative version of the construction of *majorants* for regular weights. It is a quantitative version of the *test* [MNH, Theorem 1]: its hypothesis is a bound for the derivative of the Hilbert transform of Ω. Moved to "Real-variable tests"; [Lis, Theorem 1.3] stays (Hölder continuous weights).
* **M2 (Section 1.4).** For mainly increasing functions the source asks that πσx+hu, not hu, has bounded oscillation on the intervals. If the intervals are long the two conditions differ. Reworded.
* **M3 (Section 1.4).** The theorem in [Ko83, §5] assumes ∫Ωx^(−2)dx < ∞ (formula (5.16) there), not only L(Ω) < ∞.
* **M4 (Section 1.4).** The two parts of the energy theorem are Theorems 7.17 *and* 7.18 of the lecture notes [Li].
* **M5 (example after Theorem 1.1).** One should say why the energy is finite. For 0 < sx < x < 1/e one has 0 ≤ v(sx)−v(x) = log(1+log(1/s)/log(1/x)) ≤ log(1/s)/log(1/x), and for 1/e ≤ x < 1/(es) one has v(x) = 0, v(sx) ≤ log(1/s). As in the proof of (7.1) this gives E(v) ≤ 8∫₀¹(log²(1/s)+log³(1/s))(1−s)^(−2)ds < ∞. Then E^(1/2) is a seminorm, and 1/x is Lipschitz near the support. A half-sentence with a reference to Section 7 is added.
* **M6 (after Theorem 1.6).** The sentence about the tests of [MNH] uses their definition of hΩ₁. A reference to Remark 7.1 is added.
* **M7 (Remark 3.1).** I could not open [BaHa] and so could not confirm the number of its Theorem 1.2. The content is confirmed by [MNH, §3.5.4, formula (3.4)]; this reference is added. The writer should check the number.

## 4. Citations

*Opened and compared:* [MNH] (text of the published translation: all quotations are literal; §§0.2, 0.5, 0.7, 1.8, 1.11, 1.14 (Theorem 1), 1.18, 2.1 (Theorem 2), (2.14), 3.1, 3.4 with pp. 729–730, 3.5, 3.5.4 are cited correctly); [Ko1] (§2, Lemma 5; §5; see M3); [MP] (arXiv version: §§5.1–5.2, functional, weak compactness, exponents p < 1, range κ ≥ 0, use of Theorem 64 of [dB]); [Th] (§9: the same dyadic iteration max(f, P_tf), t = 2^(−n), credited there to Dynkin and to Grigelionis and Shiryaev); [Coh] (Section 2.2: obstacle problem); [BeHa2]; [Va] (Hölder conditions on dyadic intervals); [JZ] (M1); [Lis]; [Li] (M4).
*Bibliographic data* confirmed by the registry for all entries with a DOI. [MNH] and [Coh] were read in text copies, because the publisher's and the repository's download pages did not serve the PDF to me. *Not opened:* [BaHa] (closed; no open copy found), and [HM], [BeHa1], [dB], [HJ], [Ko2], [Du], [BM], [Ma], [CWW], which I did not try to obtain; no proof in the paper depends on them. The numbers [BaHa, Theorem 1.4] and the content of [HM], [BeHa1] are confirmed by [MNH] and [BeHa2]. **The number [BaHa, Theorem 1.2] in Remark 3.1 could not be confirmed** (M7).
*Earlier work.* A listing search (Beurling–Malliavin, admissible majorant, multiplier theorem) found no earlier real-variable proof of the energy theorem and nothing that the paper should add. The claims of novelty are worded with "as far as we know".

## 5. Own numerical tests (`code_audit1_v2/`; evidence only)

The programs are my own; those in `code_v2/` were not used. No proof depends on them.

* `test_iteration.py` (Section 4; five functions k with spikes, jumps, a rough part and a part close to x = 0; three values of η; ε = 1, …, 1/32). J_ε never increases (up to 5·10^(−15)) and (4.4) holds in all runs; F^ε ≥ F^(2ε), and (4.5) holds up to 10^(−12), in all runs in which the function stays away from the end of the window. Hg ≥ −0.95(η+b) and (hu)′ ≥ −1.3(η+b), while (hu)′ reaches values above 30. In three runs with small η it reached the end of the window (0,16), and in two of them these inequalities were violated by up to 7·10^(−3). With the window (0,32) all three runs are clean, so this came from the truncation.
* `test_onesided.py` (Theorem 1.3; u with one to three logarithmic poles, jumps of hu up to 37.7). f computed from (3.1) has its Fourier transform in [0,σ] up to 2·10^(−5) of its maximum; this error is the interpolation error of s (1.2·10^(−3), 4.9·10^(−5), 1.2·10^(−6) for three meshes). |f|(1+|x|)^M e^(P_ε∗u) stays below 11 for ε = 1, 1/4, 1/20.
* `test_explicit.py` (Section 6.2 on one block, 12 examples; Lemma 6.1 on 400 random trees; (6.7)–(6.9) for 300 families of cells on up to 40 scales). w(c) ≤ 2.3η|c| (allowed 4), μ(c) ≤ 0.58w(c) (allowed 1), Ω₁ ≥ 1+⟨Ω⟩_I on the heavy cells, light cells as in (6.5), constant in (6.7) at most 1.9 (allowed 3), integral (6.8) at most 3.9, sum (6.9) at most 4.0, and the part of (hΩ₁)′ without the measures at least −5.7η.
* `test_misc.py`. E(m_B)/B increases from 8.8 (B = 1) to 19.6 (B = 100); the bound of M5 holds and E(v) ≈ 15.3; (4.9) and (4.2) hold up to quadrature errors below 10^(−6).

## 6. Form

Author line, PDF author, acknowledgment sentence: as prescribed. No other mention of tools, no e-mail address, no internal jargon. Abstract and introduction claim nothing beyond the theorems. No overfull or underfull boxes. The claims agree with the target's `AUDIT.md`. Only Theorem 1.4 goes beyond it (the hypothesis Ω = 0 on [−1,1] is dropped); its proof in the paper is complete.

## 7. Files

`fixes.diff` (md5 ed282429017296607849a9fd341bd059), `test_iteration.py`, `test_onesided.py`, `test_explicit.py`, `test_misc.py` with `output_*.txt`.
