Curated by Paata Ivanisvili

# STATUS: `paper/busemann-petty-high-dimensions`

Status: draft 2, before the paper audits

- **Title:** The fifth and eighth Busemann–Petty problems in high dimensions
- **Pages:** 16 (38 references)
- **Problems:** N112 (Problem 5), N113 (Problem 8). Both stay partial. The paper says so in the abstract, after Theorem 2 and in Section 1.5: Problem 5 is open for 3 ≤ n < n₀, Problem 8 for 5 ≤ n < n₀; n₀ is an absolute constant that is not computed.
- **Targets:** `targets/volume-product-global/` (parts A, A2, A3), `targets/busemann-petty-5-linear/` (only its two general statements)
- **History:** draft 1 (12:17 PT, `main.tex` md5 e2330b3941b529b094b874bce15d60b3) had a direct proof of Problem 8 and no Theorem 4. It is kept in `/tmp/coord/drafts_N112/busemann-petty-high-dimensions/`.

**md5**
- `main.tex`: 3a29b9c0edab567d86f652893188bf0f
- `main.pdf`: b005c6ed78952f2fedcf511742238d76

Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs in a scratch folder; no errors, no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

## What is new in draft 2

- **Theorem 4** and Section 7: for n ≥ n₀ and every origin-symmetric convex body K, 𝒟(IK) ≤ (C(log n)³/n)·𝒟(K,(IK)°), where 𝒟(·) is the deficit in the Blaschke–Santaló inequality and 𝒟(·,·) the deficit in Minkowski's first inequality; the stability estimate (1.3).
- **Theorem 2** (Problem 8) now follows from Theorem 4 (Section 7.4, half a page). The direct proof of draft 1 (four pages) is taken out.
- **Theorem 1** (Problem 5) keeps its own short proof (Section 6), which does not need transport maps.
- The seminorm 𝒩 of (4.1) replaces the energy 𝓔 in the estimates. So Proposition 5.2 has no additive error, and one computation serves Theorems 1, 3 and 4.

## State of the results

| Paper | Source | Checks of the source |
|---|---|---|
| Theorem 1 (Problem 5, n ≥ n₀) | `constructor_A.md`, Theorem 1 | hostile audit; two blind reconstructions; recorded |
| Theorem 2 (Problem 8, n ≥ n₀) | `constructor_A2.md`, Theorem 3; `constructor_A3.md`, Corollary 5(b) | two hostile audits; two blind reconstructions; recorded |
| Theorem 3 (volume product, error C(log n)²/n) | `constructor_A.md`, Theorem 2 with erratum E1 | hostile audit; two blind reconstructions; recorded |
| Theorem 4, (1.3) | `constructor_A3.md`, Theorem 4, Corollary 5(c) | with (log n)⁵: hostile audit and blind reconstruction; recorded. **With (log n)³:** the audit confirms this exponent for the constructor's proof (its Section 3, item 2), and the blind reconstruction has the stronger factor n^(−1−1/40) (one proof, read by the recorder). **The proof in the paper is a new one, see below** |
| Lemma 5.1, second form; Proposition 8.1, (8.1), (8.2) | `busemann-petty-5-linear`, Propositions 2, 3; audit, Section 3 | hostile audit; blind reconstruction |
| Proposition 8.1, last two sentences | audit of `busemann-petty-5-linear`, Section 3, items 2, 3 | audit; the blind reconstruction has the statement on the degrees ≡ 2 mod 4 (Remark 2). **Complete proof in the paper** |
| Remark 5.3(a), powers of n in Proposition 4.5 (cube) | new | **complete proof in the paper, to be checked**; the sentence on 0.54/n is marked as formal |
| Remark 5.3(b), weaker bounds than (K) are sufficient (exponent < 1/3) | new, by inspection of the proofs | to be checked |
| Remark 7.3(c), quotient 6/((n+3)(n+4)) | `constructor_A3.md`; audit; blind reconstruction | three computations by hand; `code/check_order.py` for n = 3 |

*Not in the paper:* the two stronger forms of Theorem 4 (factor n^(−1−1/40); the bound for small deficits), because they have only one proof.

Sources (md5): `constructor_A.md` 7858a6983bf5d9406e7dffcaf743bb38, `constructor_A2.md` 0d6522a2cadeb543b926f97616f755de, `constructor_A3.md` d43bed5c9c4e654998c568fd11716596 (all with errata), `audit_hostile_A.md` b42e7892926c9eda476d052c316cb83b, `audit_hostile_A2.md` 39bfddce7357e253d39a8d985d4a91de, `audit_hostile_A3.md` 0257050975bae24693dad5873fbf3123, `blind_reconstruction_A.md` b34a51cd4f55963acc4465f1a1916104, `_B` 8804663e8d2ee49975f17f4512c9d51c, `_A2` d36a431d7204eda3870587472bd04fe4, `_A3` 33714d794a9a21198c4b7d28987535ae.

## How the proofs differ from the sources

1. *Position (Proposition 3.1):* proof of blind reconstruction B.
2. *High degrees (Lemmas 4.1–4.3):* one kernel for both sums in (4.1); Lemma 4.3 for all f with 0 ≤ f ≤ r·1_ω and all bodies with the property (ii).
3. *Degree 4 (Lemma 4.4):* the Poincaré inequality for |x|⁻³q(x,x,e_k,e_l) and |x|⁻³q(x,x,x,e_i); no auxiliary fields.
4. *Energy inequality (Proposition 5.2):* b ≤ C𝒩(r) without additive error. The part of ΔG of the degrees ≥ 8 stays in 𝒩; for the degrees 4 and 6 Hölder's inequality with the exponent 8 and b > 𝓔 are used.
5. *The body M (Proposition 6.2):* the splitting at ξ = 1 of blind reconstruction A. Problem 5 follows in one step.
6. *Theorem 4 (Section 7):* the coupling is Lemma A of blind reconstruction A3 (truncated second moment), with s = 1. **From there on the proof is new.** Both sources treat several ranges of the deficit and very small deficits separately (a Neumann problem, or boundary terms). Here the kernel of Lemma 4.1 is used for the difference f of the two radial functions: the double integral is the mean of a second difference for two independent copies of the coupling, so it is ≤ C·τ² for all deficits at once (Proposition 7.2, Step 1). For degree 4 a crude estimate is enough (Step 2).

## What the auditors should check first

1. **Section 7.2, Step 1:** the claim (7.4), the case |X−X′| > 1, the independence used for E|D| ≤ Cτ²(EW²)^(1/2), and the powers of n in (7.3).
2. **Section 7.2, Step 2:** the part |X−X′| > 1, where E|X|⁻¹⁰Q(X)² ≤ CΛ² is used.
3. Lemma 7.1: the median argument, the approximation by smooth bodies, and (b).
4. Proposition 5.2 (absorption for b > 𝓔) and Proposition 6.2.
5. Section 7.3: L is nearly isotropic with absolute constants, so all constants of Sections 3, 4 and 6 are absolute.
6. Lemma 4.4, Lemma 3.2(f), Proposition 3.1 (Step 2).
7. The remarks marked in the table.

*Fallback:* if Section 7.2 had a gap, `constructor_A3.md` (with errata) gives Theorem 4 with (log n)⁵, and draft 1 has the direct proof of Theorem 2. Theorems 1 and 3 and Sections 2–6 and 8 do not use Section 7.

`code/` (evidence only, not mentioned in the paper): `check_kernel.py` (both sides of (4.3) for n = 14, 25, 60), `check_cube.py` (numbers of Remark 5.3(a)), `check_difference.py` ((7.4) for random vectors, n = 8, 30, 100, m = 1, 3, 4: the largest quotient |D|/(ζζ′W) is 0.11), `check_order.py` (Remark 7.3(c) for n = 3: quotient → 1/7).

## Literature

- *Opened at the source for this paper:* Klartag 2023 (Theorem 1.2, (1.1), (1.3), (1.4)); Carbery–Wright (Theorem 8); Lovász–Vempala (Theorem 5.14); Alfonseca–Kim (arXiv version: Theorem 2, Remark 3); Alfonseca–Nazarov–Ryabogin–Yaskin 2021 (Sections 1, 2); Milman–Shabelman–Yehudayoff (Section 9.2, the quotation).
- *Abstract only:* Lin–Tang, Lin–Xiong, Saroglou–Zvavitch, Klartag 2007, Song–Zhang, Bizeul–Klartag–Lehec, Balasubramanian–Kasiviswanathan. *Bibliographic data only:* Liu–Xiong–Yang, Eldan–Klartag, Figalli–Maggi–Pratelli, Caffarelli (the last three are described as in the reports of the target).
- *Not opened:* Lutwak 1986, 1988, 1993, Hensley, Fradelizi, Borell, Busemann, Schneider; Day, Petty, Balestro–Martini–Shonoda, Ivaki, Reuter, Fish–Nazarov–Ryabogin–Zvavitch are cited as in the companion papers. The two problems are quoted from Busemann–Petty 1956 as in the companion paper on Problem 8.
- Crossref agrees with the data of Lovász–Vempala, Lutwak 1986 and 1988, Hensley, Klartag 2007, Carbery–Wright, Busemann, Borell, Schneider, Caffarelli, Figalli–Maggi–Pratelli, Eldan–Klartag, Liu–Xiong–Yang.
- Searches on 22 December 2026 found no earlier result on either problem for general bodies in high dimensions, and nothing like Theorems 3 and 4 (this paper: arXiv and web, before Theorem 4 was added; for Theorem 4 the searches in `audit_hostile_A3.md` and `blind_reconstruction_A3.md`).

## Other papers that have to be adapted

- `paper/busemann-petty-8`: [Iv3] here has the title after the addition of n = 4 ("… in dimensions three and four"). The companion title in `/tmp/coord/drafts_N113/apply_changes.py` is "The fifth and the eighth Busemann–Petty problems in high dimensions"; the title of this paper has no second "the".
- `paper/busemann-petty-5` (l. 52, 1350, 1352) and `paper/busemann-petty-revolution` (Section "What stays open") say that Problem 5, or both problems, are open without symmetry in all dimensions; now this is true only for n < n₀.
