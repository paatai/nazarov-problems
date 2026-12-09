# AUDIT_paper_2 — paper/almost-periodic-centre

- **Paper:** "Almost periodicity at the centre from almost periodicity on the circle" (problem N231 = W001-Q3), 15 pp., commit 62ed83a7.
- **md5 checked at start:** `main.tex` a2ca6507eda1851670be5a33d8423638 (matches), `main.pdf` 27c3f094345ad5ffbb91c2a98c5102f4 (matches).
  Also matching `STATUS.md`: `code/checks.py` c6c035e6…, `code/checks_out.txt` 36d2ec40…, and all five source files
  (`constructor_B_N231.md` 14301ecf…, `audit_hostile_N231.md` 2fc03fed…, `blind_reconstruction_N231.md` 332eecd8…,
  `paper/mini-observations/main.tex` 9f389c49…, `main.pdf` e1d04a11…).
- **Independence:** independent of paper audit 1 (not read; neither `AUDIT_paper_1.md` nor `code_audit1/` was opened, and there was no coordination).
- **Status:** COMPLETE
- **Verdict:** **PASS WITH FIXES** — 1 required fix, and it does not touch `main.tex` or `main.pdf`: stale theorem numbers in the
  comments and headers of `code/checks.py`, and hence in `code/checks_out.txt` (§G). Every main result (Theorems A, R, A′, B, C,
  Corollary C, Proposition 6.1) is correct as stated. I re-derived each proof independently; details in §C.

Scratch files: `code_audit2/doi_check.txt` (DOI metadata), `code_audit2/spot_checks.py` and `code_audit2/spot_checks.txt`.
The build and the archived web page were kept in /tmp only.

---

## A. Build, metadata, author line, acknowledgment

- **Fresh build.** I copied `main.tex` to `/tmp/apc_audit2/` and ran `timeout 600 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`
  four times. All four passes exited with 0. In the final `main.log`, a case-insensitive grep for
  warning/error/overfull/underfull/undefined/multipl/rerun matches only six package-information lines: the `infwarerr` and
  `rerunfilecheck` banners, a `uniquecounter` info line naming `rerunfilecheck`, and "File `main.out' has not changed" with its
  checksum. There are no warnings, no bad boxes, and no undefined or multiply defined references or citations. The bibliography is inline.
- **Identity with the shipped PDF.** The rebuilt PDF has the same size (510194 bytes). After normalising `/CreationDate`, `/ModDate`
  and `/ID`, it is **byte-identical** to the shipped `main.pdf`, which was built at D:20261208233434Z.
- **Pages:** 15 (`pdfinfo`).
- **Metadata:** Title = paper title; Author = "Curated by Paata Ivanisvili"; Creator and Producer empty; no `PTEX` or `pdfTeX`
  string in the file (the banner is suppressed).
- **Author line:** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` renders as "Curated by Paata Ivanisvili" (not uppercased),
  with no affiliation and no e-mail address.
- **Acknowledgment:** a single line under "Acknowledgments" just before the bibliography. It is the prescribed sentence, and it is the
  **only** mention of software tools in `main.tex` and in the PDF text. I scanned both for a list of tool, company and model names and
  for "@" and ".com": nothing else was found. Apart from that line, the only organisation names are publishers in bibliography entries.
- **Rerun of `code/checks.py`** (twice, `OMP_NUM_THREADS=1 nice -n 10 timeout 600`, about 3 s): the output is **byte-identical** to
  `code/checks_out.txt` (md5 36d2ec40500d8e462f95bd37d8dceafb). Its numbers agree with `STATUS.md` §"Numerical checks"
  (differences 2.5e-5 to 8.8e-5 and 7.6e-9 to 2.3e-8; 7.0e-4 at K = 1000; 4.53e-14; 0.545 and 0.562 ≤ 0.875; no violations, minimum ratio 1.2).
  **However,** the script's docstring and section headers cite non-existent or wrong items: "Remark 4.1", "Prop. 6.2" and "(6.1)".
  The paper's items are Remark 4.3, Proposition 6.1 and (6.2) (label map from `main.aux`: `rem:hyp` → 4.3, `prop:nevanlinna` → 6.1,
  `eq:mul` → 6.2). This is required fix F1 (§G).

## B. Literature, quotation, credit

**B1. The question, verbatim.** I downloaded the raw capture `web.archive.org/web/20100616231409id_/…/~nazarov/unsolvedbody.html` to /tmp.
Its body begins with "Here are some problems I tried but could not solve.", as §1.1 says. Problem "3) Almost periodic sequence of analytic functions" reads,
word for word: "Suppose that the functions f<sub>k</sub> are analytic in the unit disk and continuous up to the boundary. Suppose also that, for
each z on the unit circumference, the sequence f<sub>k</sub>(z) is almost periodic. Does it follow that the sequence f<sub>k</sub>(0) is almost periodic?"
The quote in §1.1 is identical (formulas retyped, as the paper says). It also matches the catalogue entry
`catalog/papers/W001.md` (W001-Q3, "Verbatim"). The archive's capture index lists exactly three captures: 2006-09-02, 2008-08-28 and
2010-06-16, all with content digest 7M53OGM457FUZB4BD7BGHSPVNOWVXB67. This confirms "identical archived captures of 2 September 2006,
28 August 2008 and 16 June 2010". The `[Naz]` entry (frameset URL plus archived body URL) is correct.

**B2. The earlier preprint [Pre]** (`paper/mini-observations/main.tex`). Its numbering is Lemma 4.1, Proposition 4.2 (z^k), Lemma 4.3
(outer functions), Theorem 4.4 (2-adic family, centre 1 − δ_{k0}) and Proposition 4.5 (centre 2^{ν(k)+1}, not Besicovitch). All
citations in §1.2, §6.3, §7.3 and the table are correct. The paraphrase in §1.2 is accurate: f_0 = 0, f_k = φ_{ν(k)+1}, |φ_l| = e^{−l}
off disjoint arcs J_l, and φ_l = e^{F} is outer. The last "Scope and novelty" paragraph of [Pre] says that the natural version
"remains open as far as we know, and so do the uniformly bounded versions with k≥0 for the notions of Weyl and Besicovitch",
as §1.2 states. The title in the bibliography entry matches.

**B3. Classical credits.**
- *Bohr's convolution theorem* (Corollary 2.2, "compare [Boh1, Bes]"). The function version is classical: the mean in t of f(s−t)g(t)
  has Bohr–Fourier series Σ a_λ b_λ e^{iλs}. The paper proves the discrete form completely from Lemma 2.1, so the soft "compare" citation
  is adequate.
- *de Leeuw–Glicksberg 1963, Theorem 3.1.* The remark after Lemma 3.2 states it as follows: measures whose Fourier–Stieltjes
  coefficients vanish where ψ < 0 annihilate every Borel set that meets each coset of the one-parameter subgroup in a linear null set.
  This agrees with the descriptions of [dLG] I could check, and with the hostile audit's reading (fix N3: a φ-analytic measure is
  absolutely continuous in the direction of φ). With ψ(j,n) = j on ℤ² and the subgroup t ↦ (e^{it}, 0), it is exactly Lemma 3.2:
  vanishing on {ψ < 0} means vanishing for j ≤ −1, and the cosets are the horizontal circles 𝕋 × {λ}. Sign conventions do not matter,
  because the cosets of t ↦ (e^{±it}, 0) coincide. Nothing rests on the citation, since the paper proves Lemma 3.2 in full by
  disintegration and F. and M. Riesz.
- *Forelli 1967* (Acta Math. 118, 33–59; DOI verified) proves quasi-invariance of measures analytic for a flow. It contains the dLG case,
  so "also contained in Forelli's theorem" is correct. *Asmar–Montgomery-Smith 1998* gives another proof (title, journal and pages verified).
- *Disintegration, [AFP, Theorem 2.28]:* confirmed from independent references to AFP as the disintegration theorem. Its
  conclusion (conditional measures measurable with respect to the marginal τ) is what the proof uses (fix N2).
- *F. and M. Riesz, [Rud87, Theorem 17.13]:* confirmed from independent references to the 3rd edition. The convention matches:
  vanishing of ∫ζ^p dμ for p ≥ 1 is vanishing of \hat μ(−p).
- *H^p, N⁺, N facts* [Dur Ch. 2, Gar Ch. I–II] are all standard and correctly stated: radial limits in N; N⁺ is an algebra containing
  H^∞; the characterisation of N⁺ by ∫log⁺|f(rζ)| → ∫log⁺|f*|; Smirnov's theorem (f ∈ N⁺, f* ∈ L^∞ ⇒ f ∈ H^∞, so ‖f‖_∞ = ‖f*‖_∞);
  outer functions with |O*| = w; Jensen's inequality for H^∞; Fatou's theorem; bounded harmonic f = P[f*].
- *Besicovitch* (the mean notions) and *Bochner* [Boc27, Boc33] (Definition 2.6) are appropriate. [Boh3] for exponents of AP functions in a strip is appropriate.

**B4. Bibliography and DOIs.** There are 17 entries, all cited, and every citation resolves (script check). I resolved all twelve DOIs on the
public DOI metadata registry (`code_audit2/doi_check.txt`). Titles, authors, journals, volumes, issues, pages and years match every entry:
AFP 2000; AMS Bull. Sci. Math. 122(1) 39–66 (1998); Boc27 Math. Ann. 96 119–147; Boc33 Acta 61 149–184; Boh1 Acta 45 29–127; Boh3 Acta 47
237–281; Bog 2007; dLG Acta 109 179–205; For Acta 118 33–59; Gar 2007; Kat 2004 (3rd ed.); Rud62 (1990 reprint). The German
titles match the registry, including "fast periodischen" (I) versus "fastperiodischen" (III). The entries without DOIs (Bes, Dur, Rud87,
Naz, Pre) are correctly described.

**B5. Own literature search** (web, 2026-12-08). I searched for: Nazarov's problem 3 or its solution; "almost periodic sequence of analytic
functions"; families of almost periodic sequences parametrised by boundary points (Bochner integrals, non-separable AP spaces, weakly AP
Banach-valued sequences); and analytic families of measures. I found nothing on Nazarov's question or on Theorems R, A, A′ or B. The
nearest hits were on algebras of holomorphic functions with semi-almost-periodic boundary values (arXiv 0911.0954), a survey by
Favorov (arXiv math/0701817), and weak convergence in the space of almost periodic functions on ℝ (Batt–Deshpande, 1996). None of them
transfers almost periodicity from the boundary to the interior. I also found no answers to the open questions of §8:
- Question 1: only sup_k ∫log⁺|f_k*| dm < ∞;
- Question 2: the one-sided bounded version, asked as "asymptotically almost periodic?";
- the sentence on Theorem R without any size bound;
- Question 3: singular measures.

My own quick attempts did not settle them either. For example, finite sums f_k = Σ_j a_j(e^{iλ_j}B_j)^k (k ≥ 0, B_j inner) always give
centre sequences that are almost periodic plus a null sequence, consistent with the corrected form of Question 2.
The novelty statements ("as far as we can tell"; Theorem C and Lemma 7.3 "may be folklore") are appropriately hedged.

## C. Independent re-derivation of the core

I worked through every proof myself before comparing with the sources. Below, "✓" means that I re-derived the step and found it complete.

**C0. Section 2 (sequences).** (T) ✓. Lemma 2.1 ✓: the limit-point argument; the ℓ²(𝕊) limit equals the pointwise limit; Σ|c_λ|² = M|x|².
Corollary 2.2 ✓: y_k = \overline{b_{h−k}}, the reflection-translation bookkeeping gives \overline{c_λ(y)} = e^{ihλ}c_λ(b), and the bound
Σ|c_λ(a)c_λ(b)| ≤ sup|a| sup|b|. Lemma 2.4 ✓: (a) the cell-partition argument gives relative density; (b) gives
liminf M_K(|u|²) ≥ η/(2ℓ). Lemma 2.5 ✓: density of ι(ℤ) by duality; Stone–Weierstrass; in (iii), total boundedness of translates,
subsequence limits identified by coefficients, continuity by the diagonal choice of k_n.

**C1. Theorem A in the generality stated: f_k ∈ H^∞ uniformly bounded, almost every boundary sequence Bohr AP, conclusion for every z ∈ 𝔻.**
*The proof covers this generality; no restriction to A(𝔻), to every ζ, or to z = 0 is needed.* The points where H^∞ data and an a.e.
hypothesis could fail all check out:
1. *Representative independence.* The hypothesis is about the fixed Borel radial limits f_k* (limit along r_N = 1 − 1/N, else 0).
   Changing representatives alters countably many null sets, so "a.e. ζ" is unaffected.
2. *The good set E.* The set where all radial limits exist is Borel. The exceptional set of the hypothesis is contained in a Borel null set.
   So a Borel E with m(E) = 1 exists, with a^ζ ∈ AP(ℤ) and |a^ζ| ≤ 1 on E (§4, first paragraph) ✓.
3. *Coefficient functions.* F_K is Borel and converges to a(ζ,λ) everywhere, because E is fixed and a := 0 off E. For each λ,
   G_K = (2K+1)^{−1}Σe^{−ikλ}g_k ∈ H^∞ with ‖G_K‖ ≤ 1 and G_K* → a(·,λ) on E. Lemma 3.1 (only a.e. convergence and the uniform bound)
   then gives A_λ = P[a(·,λ)] ∈ H^∞ ✓. Lemma 3.1 itself ✓: ∫G_K*ζ^p dm = (z^pG_K)(0) = 0, then dominated convergence and Fatou.
4. *From Theorem R to Theorem A.* Take E′ ⊂ E Borel of full measure on which σ(a^ζ) ⊂ Λ_0 and Γ = ⟨Λ_0⟩. Lemma 2.5(iii) gives continuous
   ã^ζ on X_Γ with |ã^ζ| ≤ 1. The sequence k_j with ι(k_j) → x depends only on x, so ζ ↦ ã^ζ(x) = lim f*_{k_j}(ζ) is Borel ✓.
   G_z(x) = ∫ã^ζ(x)P_z dm is continuous by dominated convergence and metrizability, and G_z(ι(k)) = ∫f_k*P_z dm = f_k(z) because
   m(E′) = 1 and f_k = P[f_k*] for f_k ∈ H^∞. Lemma 2.5(ii) then gives (f_k(z))_k ∈ AP(ℤ) **for every z** ✓. Coefficients: by dominated
   convergence they equal A_λ(z), which is 0 for λ ∉ Λ_0 ✓.
   (b): 𝒜: X_Γ → L^p is continuous, hence uniformly continuous on the compact group; Y(y) = (𝒜(ι(k)y))_k is continuous into
   ℓ^∞(ℤ;L^p); the translates of (f_k*) are Y(ι(n)) ✓. The Poisson map L¹ → C(r𝔻̄) has norm ≤ (1+r)/(1−r) ✓.
   The A(𝔻) statement is the case z = 0 ✓.
5. Remark 5.1 ✓: |ψ_l(ζ)| = cos(d_l/2)^{l⁴}; d_l ≥ |θ|/2 for l ≥ 2/|θ|; cos t ≤ e^{−t²/2}; limit-periodicity through the 2^M-periodic
   S_M; ‖f_q − f_0‖ = 1; and the ½-net argument. Hence AP in the norm of A(𝔻) (equivalently of L^∞) fails, as stated.

**C2. Theorem R** (one countable Λ_0 contains almost every boundary spectrum). Countability ✓: Bessel gives Σ_{λ∈Λ′}∫|a(·,λ)|² ≤ 1 for
finite Λ′, so Λ_0 = {λ: m{a(·,λ) ≠ 0} > 0} = {λ: ∫|a(·,λ)|² dm > 0} is countable.
- *First proof* ✓. c_h(ζ) = M_k(a^ζ_k a^ζ_{h−k}) = Σ_λ a(ζ,λ)²e^{ihλ} (Corollary 2.2). The G_{K,h} = (2K+1)^{−1}Σ g_k g_{h−k} lie in H^∞
  with norm ≤ 1 and G*_{K,h} → c_h on E. By Lemma 3.1, c_h has vanishing negative Fourier coefficients for every h ∈ ℤ, and
  \hat ρ_ζ(n) = c_{−n}(ζ), so Proposition 3.3 applies. Proposition 3.3 ✓: (a) the Dirichlet-kernel averages give b Borel;
  (b) countability; (c) R from the Riesz representation, extended to bounded Borel F by the functional monotone class theorem
  (C(T×𝕊) is multiplicative and generates the Borel σ-algebra), and \hat R(j,n) = 0 for j ≤ −1; (d) A_0 is Borel with null sections,
  Lemma 3.2 gives |R|(A_0) = 0, and testing with F = 1_{A_0}\bar b/|b| finishes. Lemma 3.2 ✓: w = dR/d|R| with |w| = 1; the g_p dτ have
  all Fourier–Stieltjes coefficients zero, so g_p = 0 τ-a.e.; F. and M. Riesz then gives σ_λ = |κ_λ| ≪ m on Y_0, and
  ν(A) = ∫σ_λ(A^λ)dτ = 0. The remark "σ_λ even equivalent to m" is correct, since 0 ≢ u_λ ∈ H¹ gives log|u_λ| ∈ L¹.
  Remark 3.5 ✓: for μ_ζ = N^{−1}Σ_{ξ^N=ζ}δ_{arg ξ}, \hat μ_ζ(n) = \bar ζ^{n/N}·1[N|n], analytic for n < N and not for n = N; confirmed
  numerically (§D1).
- *Second proof* (flagged as blind-only; checked in full) ✓.
  - Measurability: ρ_K = 1_{E×E}(2K+1)^{−1}Σ a^ζ_k a^ξ_{h−k} is a finite sum of products of Borel functions of ζ and of ξ. ρ is its
    pointwise limit (Corollary 2.2 on E×E, 0 elsewhere). ρ′ is a countable sum of Borel functions with partial sums ≤ 1 by
    Cauchy–Schwarz.
  - Claim ρ = ρ′ a.e.: for fixed ζ ∈ E, ρ − ρ′ ≠ 0 only on a countable union of the null sets {a(·,λ) ≠ 0}, λ ∈ σ(a^ζ)∖Λ_0; then
    Tonelli ✓.
  - Two-point limit: G_{K,h}(z) = (2K+1)^{−1}Σ_k P[f_k*](z)P[f_{h−k}*](z) = ∬P_z(ζ)P_z(ξ)ρ_K(ζ,ξ) → ∬P_zP_zρ′ = Σ_{Λ_0}e^{ihλ}A_λ(z)².
    This uses dominated convergence (twice) and Fubini per term ✓.
  - Diagonal limit: G_{K,h} = P[G*_{K,h}] (analyticity) → ∫P_zΣ_λ a(ζ,λ)²e^{ihλ} dm ✓.
  - A_λ² ∈ H^∞ gives A_λ(z)² = ∫P_z a(·,λ)² dm; subtracting gives P[d_h] ≡ 0, so d_h = 0 a.e. for all h (d_h is bounded Borel) ✓.
  - Finally, for ζ ∈ E_1 the absolutely summable family x_λ = a(ζ,λ)², λ ∈ σ(a^ζ)∖Λ_0, has Σx_λe^{ihλ} = 0 for all h; taking means in h
    gives x_μ = 0 ✓.
  - This proof is correct and self-contained. It needs neither disintegration nor de Leeuw–Glicksberg, so Theorem A does not depend on
    Lemma 3.2.
- Remark 4.3 ✓: M_k(a_ka_{k+h}) = Σc_λc_{−λ}e^{ihλ}, which vanishes for (ζ^k) unless ζ = ±1 (numerics §D2). For the harmonic family:
  c_{−1} = \bar ζ, \hat R(j,n) = δ_{j+n,0}, the two-point limit is 0, and the diagonal value is z^h.

**C3. Theorem A′** (N⁺ with ∫log⁺sup_k|f_k*| < ∞; flagged: the proof follows the blind reconstruction) ✓.
- f^♯ = sup_k|f_k*| is Borel and finite a.e. (AP sequences are bounded). w = max(1, f^♯) has log w ∈ L¹, and the outer O has |O| ≥ 1, so
  1/O ∈ H^∞.
- g_k = f_k/O ∈ N⁺ (algebra) with |g_k*| ≤ 1 a.e.; Smirnov gives ‖g_k‖_∞ ≤ 1.
- At a.e. ζ, O*(ζ) ≠ 0 and the g_k*(ζ) = f_k*(ζ)/O*(ζ) form a scalar multiple of an AP sequence. Theorem A then gives (g_k(z)) AP, and
  (f_k(z)) = O(z)(g_k(z)) for every z ✓.
- This is shorter than the hostile-audited Jensen route, and correct.
- Remark 8.1 (the Jensen reduction, used only for the open question) ✓: log⁺|u−v| ≤ log 2 + log⁺|u| + log⁺|v|; Fatou gives
  ∫log⁻|ψ_j*| → ∞; the Cauchy-subsequence step (fix N5) is present; continuity of B as in Lemma 2.5(iii).

**C4. Proposition 6.1** (failure in the Nevanlinna class; flagged example) ✓.
- φ_l = exp(2lz/(1−z)) = e^{−l}/S_l with S_l(z) = exp(−l(1+z)/(1−z)). Re(2z/(1−z)) = Re((1+z)/(1−z)) − 1 gives |φ_l| = e^{−l} on 𝕋∖{1}.
- log⁺|φ_l(rζ)| ≤ l·Re((1+rζ)/(1−rζ)) integrates to l, so φ_l ∈ N. φ_l ∉ N⁺ by Smirnov, since φ_l(0) = 1 > e^{−l}.
- f_k = Σ_l 1[k ≡ 2^{l−1} mod 2^l]φ_l is a uniformly convergent series of 2^l-periodic sequences off ζ = 1, and f_k(0) = 1 − δ_{k0}.
  "Continuous on 𝔻̄∖{1}", "limit-periodic for every ζ ≠ 1" and the e^{−1} bound are all correct.

**C5. Theorem B** (no nondecreasing Φ = o(t) suffices; check of the construction) ✓.
- μ_l exists because μΦ(2βl/μ) = 2βl·Φ(t)/t with t = 2βl/μ → ∞.
- The arcs are disjoint: J_l ⊂ [2π2^{−l}, 2π2^{−l+1}) since 4^{−l} < 2^{−l}.
- h_l = −l + c_lψ_l with ∫h_l = l(β−1) = ls and h_l ≤ c_l ≤ 2βl/μ_l. F_l = \hat h_l(0) + 2Σ_{n≥1}\hat h_l(n)z^n ∈ A(𝔻) has Re F_l = h_l,
  and φ_l(0) = e^{ls}.
- Boundary: S_M is 2^M-periodic and sup_k|f_k(ζ) − S_M(k)| ≤ e^{−M−1} for M ≥ l_0.
- Majorant: log⁺sup_k|f_k| = h_{l_0}^+ on J_{l_0} and 0 elsewhere, so ∫Φ(…) ≤ Φ(0) + Σ_l μ_lΦ(2βl/μ_l) ≤ Φ(0) + 1 (monotonicity used here).
- Centre: s = 0 gives 1 − δ_{k0}. For s = log 2, the paper's chain
  Σ_{k≤K}2^{ν(k)+1} ≥ Σ_{j≤J}(K − 2^{j+1}) ≥ (J+1)K − 2^{J+2} ≥ (J−1)K ≥ (log₂K − 3)K, with J = ⌊log₂K⌋ − 1, is correct.
  Independently, 2^{ν+1} = 1 + Σ_{j≤ν}2^j gives the exact identity S(K) = K + Σ_{j≥0}2^j⌊K/2^j⌋ ≥ ⌊log₂K⌋K + 1 ≥ (log₂K − 1)K.
  So ‖b‖_B = ∞ for every two-sided b agreeing with the centre values for k ≥ 1, and the intrinsic one-sided averages diverge too.
  Exact check up to K = 2^22 in §D3.
- Remark 6.3 ✓: ∫_{J_l}h_l = ls + l(1−μ_l), so ∫log⁺sup = ∞, consistent with Theorem A′. Φ^♯ is nondecreasing and o(t) when Φ is locally bounded.
- The table row "B, W, Bes: no" is right via the s = log 2 example: not Besicovitch AP implies not Weyl and not Bohr AP. The s = 0 example
  is Weyl AP, which the paper does not claim otherwise.

**C6. Theorem C and Corollary C** (Weyl/Besicovitch, k ∈ ℤ and k ≥ 0, no analyticity) ✓.
- Lemma 7.1 ✓: (a) retraction r, Fejér on 𝕋^J, |a − r∘P|² ≤ 2C|a − P|; (b) uniform window means; (c) the algebra property using the
  bounded approximant Q; (d) ‖·‖_2 = ‖·‖_{B²} ≤ ‖·‖_{W²}.
- Theorem C ✓: a(ω,λ) is measurable; Λ_0 is countable; D = 0 P⊗P-a.e. by Tonelli (frequencies outside Λ_0 meet only null sets);
  Fubini gives the window identity; δ_L is a countable sup, bounded, and → 0 pointwise by uniform window means; |S_n| ≤ r_n(ω)r_n(ω′)
  a.e.; ‖b − Q_n‖_{W²} ≤ ∫r_n dP → 0. The Besicovitch and ℕ_0 variants are verbatim. The remark (Bohr fails: ∫ζ^k dm = δ_{k0}, which
  is Weyl AP) ✓.
- Lemma 7.3 ✓.
  - (i) Fewer windows, and the factor 2 in the initial versus symmetric averages.
  - (ii) Weyl: blocks copied from a_{k+T_i}, with the shift T_i almost-periodic for P_1…P_i; the three-short-pieces count gives
    ‖a^♯ − P_r‖_W ≤ 2^{1−r} + ε.
  - (ii) Besicovitch (flagged bookkeeping, fix N6): P_i bounded by C + 1; L_i from the uniform window means of |P_i − P_r| < 2^{1−r};
    T_{i−1} ≥ 2^{i+2}(C+1)L_i makes the short partial block cost ≤ 2^{−i_K}K. Totals: (D_r + 3·2^{−r}K + 2^{−i_K}K) + (K+1)(2^{−r} + o(1)),
    divided by 2K + 1, give ≤ 2^{1−r}. Re-checked line by line.
- Corollary C ✓: P_z dm ~ m; a^ζ_k = f_k*(ζ)/C′ with |·| ≤ 1 everywhere, because the radial limit or 0 is bounded by sup|f_k|. The
  one-sided notions of [Pre] are handled through Lemma 7.3(i) for the hypothesis and (ii) for the bounded conclusion.

**Summary of C.** No gap. Theorem A is proved exactly as stated: H^∞, uniformly bounded, a.e. ζ, every z ∈ 𝔻, plus (b). Both proofs of
Theorem R are valid; the second, blind-only one is in fact the more elementary of the two.

## D. Own numerical and symbolic spot checks (`code_audit2/spot_checks.py` → `spot_checks.txt`, 2 s, one core)

1. **Remark 3.5:** for N = 1, 2, 3, 5 and −3 ≤ n ≤ N + 1, I computed ζ ↦ \hat μ_ζ(n) on a 2048-point grid. Its Fourier coefficients
   at −1…−5 are at most 2e-16 for every n < N. At n = N the largest one is 1.0 (also at n = 2 for N = 1, since 1 | 2). This confirms
   "analytic for every n < N, not for n = N".
2. **Remark 4.3:** M_k(a_ka_{k+h}) = Σc_λc_{−λ}e^{ihλ} for a 6-frequency polynomial with ± pairs, differences ≤ 1.1e-5 at K = 4·10⁵.
   For a = (ζ^k) the mean is ±1 at ζ = ±1 and 0 at arg ζ = 1.
3. **Theorem B counting bound,** by an exact closed form, independent of the authors' cumulative-sum method: no violation for any
   2 ≤ K ≤ 2^22. At K = 2^m, S(K) = (m+2)2^m exactly.
4. **Remark 5.1:** max(cos t − e^{−t²/2}) on [0, π/2] is 0 (attained at t = 0); min of d_l − |θ|/2 over l ≥ 2/|θ| is +9.4e-7 > 0;
   sup_{l>M}|ψ_l(e^{0.3i})| drops from 0.99 (M = 1) to 1.9e-13 (M = 8).
5. **Theorem B with a different Φ, Φ(t) = t^{3/4}, s = log 2, l = 1, 2** (2^22-point grid): (6.2) holds, the arcs are disjoint, φ_l(0) = 2.000000
   and 4.000000, max h_l ≤ 2βl/μ_l, and ||φ_l| − e^{−l}| off J_l ≤ 1.3e-13 (l = 1) and 7.4e-6 (l = 2, only 52 grid points on J_2).
   ∫Φ(log⁺max_l|φ_l|) = 0.422 ≤ Σμ_lΦ(2βl/μ_l) = 0.75.

All results agree with the paper; they are evidence only, as the paper says of its own numerics.

## E. Name scan

All personal names are spelled correctly: Ambrosio, Asmar, Banach, Besicovitch, Bessel, Bochner, Bogachev, Bohr, Borel, Cauchy–Schwarz,
Duren, Fatou, Fejér, Forelli, Fourier–Stieltjes, Fubini, Fusco, Garnett, Glicksberg, Hilbert, Jensen, Katznelson, Lebesgue, de Leeuw,
Lipschitz, Minkowski, Montgomery-Smith, Nazarov, Nevanlinna, Orlicz, Pallara, Parseval, Poisson, Pontryagin, F. and M. Riesz, Rudin,
Smirnov, Stone–Weierstrass, Tonelli, Weyl, and Ivanisvili in the author line and the [Pre] entry. Initials in the bibliography are correct.
The only product or organisation names are those in the prescribed acknowledgment line and publisher names in bibliography entries.
There are no e-mail addresses. The internal label `rem:clark` does not appear in the output.

## F. `STATUS.md`, item by item

- Header, pages, author line, metadata, acknowledgment: all confirmed (§A).
- md5 table: all four match. The note that a rebuild changes the PDF md5 is correct; the PDF is identical up to dates and /ID.
- Build recipe and log claim: confirmed exactly (only `infwarerr` and `rerunfilecheck` information lines).
- Sources: all md5s match. The Nazarov page claim was re-verified independently (§B1).
- Results table: every paper number matches the compiled labels (Lemma 2.4/2.5, Definition 2.6, Lemma 3.1/3.2, Proposition 3.3, Remark 3.5,
  Remark 4.3, Remark 5.1, §6.1, Proposition 6.1, §6.3/(6.2), Remark 6.3, Lemma 7.1, Remark 7.2, Lemma 7.3, Remark 8.1, Questions 1–3).
  The verification and novelty columns agree with `audit_hostile_N231.md` §9–§10 and the AUDIT.md verdict.
- Hostile fixes N1–N7, all applied:
  - N1: \overline{c_λ(y)} notation and "every limit point" (Lemma 2.1 and Corollary 2.2 proofs).
  - N2: τ-measurable conditional measures with the AFP citation, Borel choice via [Bog, Ch. 10] (Lemma 3.2).
  - N3: dLG Thm 3.1 with ψ(j,n) = j and t ↦ (e^{it}, 0), "even equivalent to m", Forelli 1967 (remark after Lemma 3.2).
  - N4: self-contained G_z argument (proof of Theorem A(a)).
  - N5: Cauchy-subsequence sentence (Remark 8.1).
  - N6: bounded extension with C + 1 (Lemma 7.3(ii)).
  - N7: "unless ζ = ±1" (Remark 4.3).
- Editorial changes: confirmed as described. Theorem A′ is stated for N⁺ and proved by outer division; Theorem B uses the two-parameter
  construction; Remark 6.3 has Φ^♯; Remark 3.5 is the adversarial example with "no finite set of positive indices suffices" (verified, §C2, §D1).
- Numbering map: consistent.
- Numerical checks: the description in STATUS is correct and uses the paper's numbering. **The code itself does not** (fix F1).
- Flagged items:
  1. Second proof of Theorem R: VALID, checked in full, including the two measurability points and the G_{K,h} step (§C2).
  2. Proof of Theorem A′ by outer division: VALID (§C3).
  3. Proposition 6.1: VALID (§C4).
  4. Remark 8.1: VALID (§C3).
  5. Chapter-level citations: adequate. AFP Thm 2.28, dLG Thm 3.1 and Rudin Thm 17.13 confirmed; DOIs re-resolved (§B).
  6. Open questions, including the sentence on Theorem R without any bound: my searches found no answers (§B5).
  7. Novelty wording: appropriately hedged. See optional suggestion S4 on Proposition 3.3.
  8. Lemma 7.3(ii) Besicovitch bookkeeping: VALID (§C6).
  9. Theorem B for nondecreasing Φ, extended by Remark 6.3: VALID.
  10. Remark 5.1: VALID, with independent numerics (§D4).
  11. Remark 3.5: VALID, with independent numerics (§D1).
  12. Table abbreviations: explained above the table; the table renders within the margins (page 3 inspected).
- Scope: the paper claims exactly what it proves. Theorem A is stated (and proved) in the stronger H^∞/a.e./every-z form, which
  `audit_hostile_N231.md` §11 explicitly endorses. The coordinator's verdict line in `targets/mini-observations/AUDIT.md` records the
  A(𝔻)/every-ζ/centre form only; see optional suggestion S7.
- "Consequences elsewhere" (the [Pre] correction and the openness record) are outside this audit. The note is accurate.
- Compliance: confirmed (no third-party sources stored, files small, no e-mail addresses).

## G. Fixes

### Required

**F1. Stale cross-references in the numerical-check script** (`code/checks.py`, and consequently `code/checks_out.txt`; `main.tex` and
`main.pdf` are unaffected). The compiled paper has Remark 4.3 (harmonic family), equation (6.2) (choice of μ_l) and Proposition 6.1
(Nevanlinna example). The script cites "Remark 4.1", "(6.1)" and "Prop. 6.2", none of which denotes these items in the paper.
Replace, in `code/checks.py`:

| Line | Old text | New text |
|---|---|---|
| 9 | `  3. Harmonic family: diagonal versus two-point limits     [Remark 4.1]` | `  3. Harmonic family: diagonal versus two-point limits     [Remark 4.3]` |
| 10 | `  4. Theorem B: the choice (6.1) of mu_l for Phi(t)=t/log(e+t), and the` | `  4. Theorem B: the choice (6.2) of mu_l for Phi(t)=t/log(e+t), and the` |
| 13 | `  6. The Nevanlinna example phi_l = exp(2lz/(1-z))         [Prop. 6.2]` | `  6. The Nevanlinna example phi_l = exp(2lz/(1-z))         [Prop. 6.1]` |
| 81 | `# u_k = sum_l q^l 1[k = 2^{l-1} mod 2^l] for k != 0, u_0 = 0 (cf. Prop. 6.2).` | `# u_k = sum_l q^l 1[k = 2^{l-1} mod 2^l] for k != 0, u_0 = 0 (cf. Prop. 6.1).` |
| 117 | `header("3. Harmonic family g_k = z^k (k >= 0), conj(z)^\|k\| (k < 0)  [Remark 4.1]")` | same with `[Remark 4.3]` |
| 142 | `header("4a. Theorem B: mu_l for Phi(t) = t/log(e+t)  (inequality (6.1))")` | `header("4a. Theorem B: mu_l for Phi(t) = t/log(e+t)  (inequality (6.2))")` |
| 224 | `header("6. Nevanlinna example phi_l(z) = exp(2 l z/(1-z))  [Prop. 6.2]")` | `header("6. Nevanlinna example phi_l(z) = exp(2 l z/(1-z))  [Prop. 6.1]")` |

In each line only the bracketed or parenthesised reference changes; whitespace stays as it is. In line 117, `\|k\|` stands for `|k|`
and is escaped only because of the table syntax. Then rerun the script with the recipe in `STATUS.md` to regenerate `checks_out.txt`
(only the three header lines change), and update the two md5 entries in `STATUS.md`.

### Optional suggestions (none affects correctness)

- **S1** (§6.1, definition of f* on N). Old: `functions in $N$ have radial limits almost everywhere;` New: `functions in $N$ have radial limits almost everywhere, and for $f\in N$ we define the Borel function $f^*$ as in \S\ref{subsec:boundary};`
  §3.1 defines f* only for H^∞, while Theorem A′ and Proposition 6.1 use it for N⁺ and N. Nothing depends on the representative.
- **S2** (table in §1.3, Theorem B row, `main.tex` line 128). Theorem B is proved for nondecreasing, or (Remark 6.3) locally bounded
  Borel, Φ. Old: `$\int\Phi(\log^+\sup_k|f_k|)\dd m<\infty$, $\Phi(t)=o(t)$ & B, W, Bes` New: `$\int\Phi(\log^+\sup_k|f_k|)\dd m<\infty$, $\Phi(t)=o(t)$ nondecreasing & B, W, Bes`
  If you make this change, check that the table still fits the text width.
- **S3** (notation). ψ_l denotes the functions of Remark 5.1 and also the bump functions in the proof of Theorem B. φ_l denotes both the
  Nevanlinna example (Proposition 6.1) and the A(𝔻) functions of Theorem B. Renaming the bumps (e.g. χ_l) would avoid the clash.
- **S4** (§1.4 novelty). Add, after "Proposition 3.3 … are new", that Proposition 3.3 is a short consequence of Lemma 3.2, i.e. of
  [dLG, Theorem 3.1]; this is the basis the hostile audit itself gives.
- **S5** (§8, first sentence). Old: `the gap between Theorem~\ref{thm:Aprime} and Proposition~\ref{prop:nevanlinna} concerns a uniform bound on $\int_\T\log^+|f_k^*|\dd m$, which is weaker than a bound on $\int_\T\log^+\sup_k|f_k^*|\dd m$.` New: `between Theorem~\ref{thm:Aprime} (positive for $f_k\in N^+$ with $\int_\T\log^+\sup_k|f_k^*|\dd m<\infty$) and Proposition~\ref{prop:nevanlinna} (negative in $N$) lies the case of $f_k\in H^\infty$ with only a uniform bound on $\int_\T\log^+|f_k^*|\dd m$, which is weaker than a bound on $\int_\T\log^+\sup_k|f_k^*|\dd m$.`
- **S6** (§1.4, "the classical sources treat functions on ℝ"). Optionally add that almost periodic functions and the Bohr
  compactification are also treated for locally compact abelian groups, hence for ℤ, in the books [Kat] and [Rud62] already cited.
  The self-contained proofs remain useful.
- **S7** (records, not the paper). The coordinator's N231 verdict in `targets/mini-observations/AUDIT.md` states Theorem A in the A(𝔻) /
  every-ζ / centre form. The paper proves the H^∞ / a.e. / every-z form, and the hostile audit confirms it; the record could say so.
- **S8** (Remark 3.5). `STATUS.md` notes that the μ_ζ are the Clark measures of z^N, and the remark's label suggests it, but the text does
  not say so. Old: `the measures $\mu_\zeta=N^{-1}\sum_{\xi^N=\zeta}\delta_{\arg\xi}$ have moving atoms,` New: `the measures $\mu_\zeta=N^{-1}\sum_{\xi^N=\zeta}\delta_{\arg\xi}$ (the Clark measures of $z^N$, in the coordinate $\arg$) have moving atoms,`

## Verdict

**PASS WITH FIXES.** There is **1 required fix** (F1: stale theorem numbers in `code/checks.py` and its output; it does not change `main.tex`
or `main.pdf`) and 8 optional suggestions. All main results are true as stated and completely proved; both proofs of Theorem R are valid.
The quotation, credits, bibliography (all DOIs) and build are in order.

## Confirmation round (revision 1)

- **Revision checked:** commit 374e65bd, 16 pp.
- **md5 checked:** all four match `REVISIONS.md` and the md5 table in `STATUS.md`.
  - `main.tex` 12a446493582d2457513a7a0253985e3
  - `main.pdf` 7a1818b8d10be502af444d99ed64ae73
  - `code/checks.py` 95031fb3903df9d9b9a7c96789b0f49b
  - `code/checks_out.txt` c478c279d1d00b5604668179c4ee9c00
- **Read:** `REVISIONS.md`, and `git diff 62ed83a7 374e65bd` for `main.tex` and `code/` (text files only).
  I did not read the other audit beyond what `REVISIONS.md` quotes.
- **Scope of the diff:** exactly the lines listed in `REVISIONS.md` changed, and nothing else; the line counts are unchanged (632, 253, 112).
  - `main.tex`: lines 128, 148, 227, 276, 318, 410, 438, 550, 572.
  - `code/checks.py`: lines 9, 10, 13, 81, 117, 142, 181, 183, 184, 195, 224.
  - `code/checks_out.txt`: lines 28, 39, 60–62, 66–68, 81.
- **Verdict: PASS.** No problem remains.

### 1. My required fix and the adopted suggestions

- **F1 (required): applied exactly.**
  - All seven lines of `code/checks.py` read as in my table; only the references changed.
  - Output lines 28, 39 and 81 were updated accordingly.
  - `STATUS.md` lists the new md5s (with the old ones beside them).
  - My rerun is byte-identical to the shipped output (§3).
- **S3, the rename of the bump functions: correct and complete.**
  - In `main.tex`, χ now appears only on line 438, covering all seven former ψ_l of the bump function. ψ_l now denotes only the functions
    of Remark 5.1. The symbol ψ in the remark after Lemma 3.2 (the homomorphism) and ψ_j in Remark 8.1 are different symbols, so no clash remains.
  - In the script, `psi` became `chi` in section 4b (lines 181, 183, 184, 195), and the printed label became "int chi_l dm / mu_l" on six
    output lines, with all numbers unchanged. The remaining `psi` in the script belong to section 7 (Remark 5.1), as they should.
- **S1, merged with the other audit's O2: correct.** My clause is used verbatim. It now stands before the definition of N⁺, which uses
  f*, with [Dur, Chapter 2] for the radial limits.
  - The added citations are right: two independent papers cite [Dur, Section 2.5] for N⁺ and [Dur, Theorem 2.11] for Smirnov's theorem.
  - The paper needs the case f* ∈ L^∞, which follows from the case p = 1, as `REVISIONS.md` notes.
- **S2: correct.** The words are exactly mine, and the cell is split over two lines with a nested tabular. The log has no overfull box,
  and page 3 of my build shows the table inside the margins.
- **S4, in the reviser's wording: accurate.** "Proposition 3.3 is a short consequence of Lemma 3.2, that is, of [dLG, Theorem 3.1]" is
  accurate, since Lemma 3.2 is a special case of that theorem. It is compatible with the hedged "new as far as we can tell".
- **S6, in the reviser's wording: accurate.**
  - [Kat, Section VII.5]: the publisher's table of contents for the third edition lists VII.5 "Almost-periodic functions and the Bohr
    compactification" (p. 229). Its text defines AP(G) on locally compact abelian groups and identifies it with the restrictions of
    continuous functions on the Bohr compactification.
  - [Rud62, Section 1.8]: Rudin's contents list 1.8 "The Bohr Compactification".
  - "Discussed" is an accurate verb for both.
- **S8: applied exactly.** The identification is right: for θ = z^N the Clark measure at α is N^{−1}Σ_{ξ^N=α}δ_ξ, whose coefficients
  \bar α^{n/N}·1[N | n] are the ones stated in the remark.
- **Not adopted, and acceptable:**
  - the second half of S3 (I proposed no change);
  - S5 (the same sentence was rewritten with the other audit's text; checked below);
  - S7 (outside the paper's files).

### 2. Other changes

- **New sentence after Question 3** (the other audit's required fix). **Correct, with no overclaim.** I checked it against the proof of
  Theorem A(a) (line 388 onward) and my re-derivation (§C1, item 4).
  - Setup: after normalisation, ã^ζ ∈ C(X_Γ) with |ã^ζ| ≤ 1 for ζ in the Borel set E′ of full measure, and ã^ζ = 0 off E′. For each x,
    ζ ↦ ã^ζ(x) is Borel.
  - Continuity: for any complex Borel measure μ, x ↦ ∫ã^ζ(x) dμ(ζ) is well defined and continuous on the metrizable group X_Γ, by
    dominated convergence with respect to |μ|.
  - Value at ι(k): ∫ã^ζ(ι(k)) dμ = ∫_{E′} f_k* dμ = ∫_𝕋 f_k dμ. This holds because μ ≪ m gives |μ|(𝕋∖E′) = 0, and f_k* = f_k|_𝕋 for
    f_k ∈ A(𝔻). This is exactly where μ ≪ m is used.
  - Lemma 2.5(ii) then gives Bohr almost periodicity.
  - The old sentence went through Theorem A(b), which needs the scalar converse of Bochner's criterion; the new one does not.
  - The unchanged next sentence ("If k ↦ f_k were almost periodic in the norm of A(𝔻), the answer would be positive for every μ") is still
    true and also needs no converse. Suppose ι(n_j) → 0. The proof of Theorem A(b) gives translates converging to (f_k*) in ℓ^∞(ℤ; L¹).
    Relative compactness in ℓ^∞(ℤ; A(𝔻)) then forces convergence to (f_k) in that space. So k ↦ f_k extends continuously to
    X_Γ → A(𝔻), and Lemma 2.5(ii) applies to its composition with integration against μ. Hence the remark after Definition 2.6
    ("we do not need the converse") is consistent with the revised paper.
- **First sentence of §8** (the other audit's O1 text, in place of my S5): **correct.** The open case it describes is exactly Question 1,
  because none of the three results covers it:
  - Theorem A′ needs log⁺sup_k|f_k*| integrable.
  - In the examples of Theorem B, ∫log⁺|f_k*| dm is unbounded: ∫_{J_l}h_l = ls + l(1 − μ_l) → ∞ (Remark 6.3).
  - Proposition 6.1 lives in N∖N⁺.
- **Line 227, [Rud62, Theorems 1.7.2 and 2.1.2]: confirmed.** Theorem 1.7.2 (p. 28) is the Pontryagin duality theorem. Theorem 2.1.2
  (p. 35) says that the annihilator of H is the dual of G/H, which is what Lemma 2.5(i) uses for the nontrivial character of X_Γ/H.
- **Line 276, [Kat, Section I.7]: confirmed.** In the third edition's table of contents, I.7 is "Fourier coefficients of linear
  functionals" (p. 37), the section that contains the uniqueness theorem for measures.
- **Statements and numbering:** no statement of a theorem, lemma, proposition, corollary, definition or question changed. All 46 label
  numbers in my new `main.aux` equal those of my revision-0 build.

### 3. Build, metadata and checks

- **Build:** a fresh copy in `/tmp/apc_audit2_r1/`, four passes of `timeout 600 nice -n 10 pdflatex -interaction=nonstopmode
  -halt-on-error main.tex`, all exiting 0. The final log matches only the same six package-information lines as before (`infwarerr`,
  `rerunfilecheck`, `uniquecounter`, and "File `main.out' has not changed"). There are no warnings, no overfull or underfull boxes, and
  no undefined or multiply defined references.
- **PDF:** 16 pages, 512387 bytes, byte-identical to the shipped `main.pdf` after normalising `/CreationDate`, `/ModDate` and `/ID`.
  The last four bibliography entries moved to page 16, as `REVISIONS.md` says.
- **Metadata:** Title = paper title; Author = "Curated by Paata Ivanisvili"; Creator and Producer empty; no banner string in the file.
- **Author line:** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is unchanged.
- **Acknowledgment:** the prescribed line is unchanged and is still the only mention of software tools in `main.tex` and the PDF text.
- **E-mail addresses:** none. The only "@" in `main.tex` is the column specifier `@{}l@{}` of the new nested tabular.
- **`code/checks.py` rerun** (`OMP_NUM_THREADS=1 nice -n 10 timeout 600`): exit 0, and the output is byte-identical to
  `code/checks_out.txt` (md5 c478c279d1d00b5604668179c4ee9c00).
- **Rendered pages:** page 3 (the table) and page 15 (Question 3 and the new sentence) are both fine.

Non-blocking note for the coordinator: `REVISIONS.md` §C names a publisher when it describes the cited edition of [Rud62]. This is
bibliographic context, like the bibliography itself, and it does not affect the paper.

**Confirmation verdict: PASS.**
