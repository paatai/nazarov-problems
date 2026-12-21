# Literature re-check, batch G (worker bc-596916fd-a88a-5c37-90dd-f2ae85b0bf0e)

Verbatim final report of the batch worker (received 2026-12-20 20:08 PT). Verdicts are proposals; status changes are applied only after the coordinator's checks recorded in `LOG.md`.

N149: NO CHANGE - no Jacobi characterization via ⟨A(J₀)dj,dj⟩ has appeared; all 2026 work is OPUC-only (an AI-assisted unrefereed counterexample to Lukic's OPUC conjecture, one withdrawn proof claim); stays UNCLEAR.
N150: NO CHANGE - no single method for BM1 and the hard half of BM2; a 2026 survey still routes BM2 through the multiplier theorem.
N151: NO CHANGE - no real-variable proof of the energy theorem; the only new explicit-multiplier work covers Hölder-log weights, a subclass of Vasilyev's class.
N153: CLAIMED (unrefereed AI-assisted claim) - Zhang, arXiv:2611.12830 (v1, AI-assisted, unrefereed; otherwise supported only by third-party formalizations and audits) claims every n; the established record is Tao's n ≥ n₀; stays UNCLEAR.
N155: NO CHANGE - Conjecture 7.1 neither proved nor refuted; no citing work since 2017 addresses it.
N156: NO CHANGE - no closed form for μ(p) or β; all 2026 work is numerical (certified digits, ratio unimodality).
N157: NO CHANGE - the HNS characterization is still open for d=2, d=3 and the upper p-ranges for d≥4; machine-generated claims concern only Bochner–Riesz; remains PARTIALLY SOLVED.
N158: CLAIMED (unrefereed AI-assisted claim) - the October 2026 machine-generated proof for all d is still unrefereed; 2026 follow-ups confirm one auxiliary ingredient or build on the claim, but none verifies it; stays UNCLEAR.
N159: NO CHANGE - no paper proves (a) for d≥3 and 2(d+1)/(d+3)≤p<2d/(d+1), or (b) beyond d≥4, p<2(d−1)/(d+1); remains PARTIALLY SOLVED.
N160: NO CHANGE - Sph(p,d) still known only for d≥4, 1≤p<2(d−1)/(d+1).
N161: NO CHANGE - no example and no impossibility proof; no work since the 2017 source addresses uniform density.
N162: NO CHANGE - no extension of the Andrievskii–Nazarov bounds to general K⊂ℂ; 2026 work is real-line or multivariate-grid only; remains PARTIALLY SOLVED.
N164: NO CHANGE - supercritical 0<α<1/2 still open (August 2026 confirmation); the new inviscid claim (N169) concerns α=0 only.
N165: NO CHANGE - no lower bound or sharpness result for G(M) in the literature; Choi's exp(C_γM^γ) on ℝ² remains the best upper bound; remains PARTIALLY SOLVED.
N169: CLAIMED (unrefereed AI-assisted claim) - NEW: Silvestre's 14 Dec 2026 AI-produced manuscript (author will not submit it; machine-checked formalization) claims a C^∞ zero-mean datum on 𝕋² with finite-time blow-up; status should move from STILL OPEN to UNCLEAR.
N174: NO CHANGE - no probabilistic proof of the reverse-Jensen bound; a 2026 probability paper imports the analytic FNV bound instead.
N177: NO CHANGE - the only solution claim is still the July 2026 student preprint arXiv:2607.22306 (v1, unrefereed, no citing works, no journal version); stays UNCLEAR.
N180: NO CHANGE - no construction of bounded decaying solutions outside the H¹-small class; Nazarov–Zumbrun has no citing works.
N181: NO CHANGE - backward uniqueness under (1.2) still open; nothing after Nazarov–Zumbrun (2022).
N183: NO CHANGE - large-amplitude Boltzmann shock profiles still open; all 2026 work is small-amplitude; posed as open in a curated October 2026 problem list.

### N149 (P028-Q1): Jacobi counterpart of Simon's higher-order Szegő conjecture via ⟨A(J₀)dj, dj⟩
- Verdict: NO CHANGE (stays UNCLEAR)
- Citations:
  - **Source.** F. Nazarov, F. Peherstorfer, A. Volberg, P. Yuditskii, "On generalized sum rules for Jacobi matrices", Int. Math. Res. Not. 2005, no. 3, 155–186; arXiv:math/0311469; DOI 10.1155/IMRN.2005.155. It proves the sum rules for Λ_A(J) that the problem asks to turn into a quadratic-form characterization.
  - **New, OPUC only, CLAIMED-type.** J. Yan, "A Mixed-Resonance Counterexample to the Lukic Conjecture", arXiv:2607.26419 (v1 only, 29 Jul 2026; unrefereed; the author states that an AI model generated the example).
    - Theorem 1.1: Lukic's decomposition conditions do not imply the OPUC entropy condition.
    - The example: K=2, θ=(0,π/2), m=(3,3), α_n=c(n+1)^{−3/20}(1+(−i)^n), 0<c<1/2.
    - The word "Jacobi" does not occur in the paper.
  - D. Piao, "A Complete Proof of the Simon–Lukic Conjecture for Higher-Order Szegő Theorems", arXiv:2601.12332. Withdrawn in v2 (25 Jan 2026): "The proofs of Theorem 3.9 and Lemma 4.1 are incorrect".
  - D. Piao, arXiv:2604.23032 and arXiv:2605.06722 (2026): necessity of single-critical-point higher-order Szegő sum rules, OPUC only.
  - B. Missaoui, "Killip–Simon Sum Rules at Infinite Spectral Multiplicity", arXiv:2612.15714 (9 Dec 2026): block Jacobi matrices, only the Killip–Simon case A≡1 (no higher-order critical points).
  - F. Gamboa, J. Nagel, A. Rouault, arXiv:2004.13566, 2301.09473, 2509.23814: large-deviation sum rules (polynomial potentials, multi-cut regime, gateways between sum rules); no quadratic-form characterization.
- Match check: The sheet asks for a characterization of Λ_A(J)<∞ for Jacobi matrices by ⟨A(J₀)dj,dj⟩<∞ plus ℓ^p conditions, where finding the correct formulation is part of the problem.
  - No paper gives such a characterization.
  - Yan's example, if correct, shows that even Lukic's corrected OPUC formulation fails. That underlines that the formulation question is open.
  - But it is OPUC-only and an AI-assisted unrefereed claim, so it settles nothing for the Jacobi question.
- Link check:
  - https://arxiv.org/abs/math/0311469 — HTTP 200 — "On generalized sum rules for Jacobi matrices" — Nazarov, F.; Peherstorfer, F.; Volberg, A.; Yuditskii, P.
  - Crossref 10.1155/IMRN.2005.155 — HTTP 200 — IMRN 2005; authors Nazarov, Peherstorfer, Volberg, Yuditskii (the title field is empty in Crossref).
  - https://arxiv.org/abs/2607.26419 — 200 — "A Mixed-Resonance Counterexample to the Lukic Conjecture" — Yan, Jun.
  - https://arxiv.org/abs/2601.12332 — 200 — "A Complete Proof of the Simon–Lukic Conjecture for Higher-Order Szegő Theorems" — Piao, Daxiong.
  - https://arxiv.org/abs/2604.23032 — 200 — "Single-Point Higher-Order Szegő Sum Rules in OPUC: Necessity for m=1,2,3" — Piao, Daxiong.
  - https://arxiv.org/abs/2605.06722 — 200 — "Necessary Conditions for Single-Critical-Point Higher-Order Szegő Sum Rules in OPUC" — Piao, Daxiong.
  - https://arxiv.org/abs/2612.15714 — 200 — "Killip-Simon Sum Rules at Infinite Spectral Multiplicity" — Missaoui, Badr.
  - https://arxiv.org/abs/2004.13566 — 200 — "Sum rules via large deviations: extension to polynomial potentials and the multi-cut regime" — Gamboa, Fabrice; Nagel, Jan; Rouault, Alain.
  - https://arxiv.org/abs/2301.09473 — 200 — "On some gateways between sum rules" — same authors.
  - https://arxiv.org/abs/2509.23814 — 200 — "Sum rules via large deviations: polynomial potentials and multi-cut regime on the unit circle" — same authors.
- Most recent confirmation of openness:
  - Yan, arXiv:2607.26419 (Jul 2026, OPUC): "A corrected theorem will need additional mixed-frequency conditions."
  - Piao, arXiv:2605.06722 (May 2026) treats the Jacobi works only as "an important parallel perspective" (quote in the sheet).
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works: NPVY (W2126009529), 20, nothing relevant after 2021; Lukic, "On a Conjecture for Higher-Order Szegő Theorems" (W2591908457), 12; Breuer–Simon–Zeitouni, "Large deviations and the Lukic conjecture" (W2594107198), 16.
  - OpenAlex full text: "higher order Szego", 47; "Lukic conjecture", 19.
  - arXiv search: "higher order Szego", 4; "higher-order Szego", 4; Lukic conjecture, 9; "sum rules" Jacobi "higher order", 0; "sum rule" Jacobi Szego 2026, 0; Nazarov Peherstorfer Volberg Yuditskii sum rules, 1; Piao Szego, 3; "Jun Yan" sum rules, 1.
  - Web search ×2, 5 results each.
  - arXiv export API: HTTP 429 (the HTML search was used instead). zbMATH API: HTTP 502.

### N150 (P038-Q1): Common approach to BM1 (positive majorants) and BM2 (majorants vanishing on Λ)
- Verdict: NO CHANGE
- Citations:
  - **Source.** J. Mashreghi, F. Nazarov, V. Havin, "Beurling–Malliavin multiplier theorem: the seventh proof", St. Petersburg Math. J. 17 (2006) 699–744, DOI 10.1090/S1061-0022-06-00926-5. A real-variable (Hilbert-transform) proof of BM1 and the multiplier theorem.
  - **Older work not in the sheet.** B. N. Khabibullin, "Nonconstructive proofs of the Beurling–Malliavin theorem on the radius of completeness, and nonuniqueness theorems for entire functions", Russian Acad. Sci. Izv. Math. 45 (1995) 125–149, DOI 10.1070/im1995v045n01abeh001622.
    - Abstract: "Two new methods for proving the Beurling–Malliavin theorem on the radius of completeness are given".
    - Its references include the BM multiplier paper.
    - Full text not accessed; nothing indicates a joint treatment of positive majorants.
  - B. N. Khabibullin, G. R. Talipova, F. B. Khabibullin, "Subsequences of zeros for Bernstein spaces and the completeness of systems of exponentials in spaces of functions on an interval", St. Petersburg Math. J. 26 (2015) 319–340, DOI 10.1090/s1061-0022-2015-01340-x. Another proof of the radius theorem, which the authors call "neither shorter, nor simpler".
  - B. N. Khabibullin, E. G. Kudasheva, "Subharmonic additions to the Beurling–Malliavin Theorems. II. On the completeness radius", Math. Theor. Comput. Sci. 1 (2024) 105–117, DOI 10.26907/2949-3919.2023.4.105-117. Subharmonic versions of BM2; no common BM1/BM2 method.
  - A. Poltoratski, "Complex Analysis in completeness, spectral and scattering problems", arXiv:2608.28801 (Aug 2026): a survey; it still derives BM2 through the multiplier theorem (quotes below).
- Match check: The problem asks for one method covering both positive majorants (BM1) and χ_{ℝ∖Λ} (the hard half of BM2), in particular a proof of the hard half of BM2 that avoids BM1 and the multiplier theorem.
  - Khabibullin's alternative proofs (1995, 2015, 2024) are subharmonic/complex-analytic proofs of the radius theorem only.
  - The 2026 survey still passes through the multiplier theorem.
  - Nothing answers the question.
- Link check:
  - Crossref 10.1090/S1061-0022-06-00926-5 — HTTP 200 — "Beurling–Malliavin multiplier theorem: The seventh proof" — J. Mashreghi; F. L. Nazarov; V. P. Havin.
  - Crossref 10.1070/im1995v045n01abeh001622 — 200 — "Nonconstructive proofs of the Beurling-Malliavin theorem on the radius of completeness, and nonuniqueness theorems for entire functions" — B. N. Khabibullin.
  - Crossref 10.1090/s1061-0022-2015-01340-x — 200 — title as cited — B. N. Khabibullin; G. R. Talipova; F. B. Khabibullin.
  - Crossref 10.26907/2949-3919.2023.4.105-117 — 200 — title as cited — B. N. Khabibullin; E. G. Kudasheva.
  - https://arxiv.org/abs/2608.28801 — 200 — "Complex Analysis in completeness, spectral and scattering problems" — Poltoratski, Alexei.
  - https://arxiv.org/abs/1309.7130 — 200 — "The Beurling–Malliavin Multiplier Theorem and its analogs for the de Branges spaces" — Belov, Yurii; Havin, Victor.
  - https://arxiv.org/abs/2604.24900 — 200 — "The Uncertainty Principle in Harmonic Analysis — Lecture Notes on Selected Topics" — Limani, Adem.
  - https://arxiv.org/abs/math/0702497 — 200 — "Beurling-Malliavin theory for Toeplitz kernels" — Makarov, N.; Poltoratski, A.
  - https://arxiv.org/abs/2509.21229 — 200 — "Inner approximations of doubling weights with applications to Beurling-Malliavin theory in Toeplitz kernels" — Bergman, Alex.
  - https://arxiv.org/abs/2611.35593 — 200 — "Radial Beurling–Malliavin multipliers: a characterization and sharp logarithmic criteria" — Wei, Longben.
  - doi.org redirects return HTTP 0 from this machine, so Crossref records were used as the DOI check.
- Most recent confirmation of openness: Poltoratski, arXiv:2608.28801 (Aug 2026):
  - "The non-triviality half of the theory passes through a generalization of the famous Beurling–Malliavin multiplier theorem".
  - "Beurling and Malliavin proved three intermediate results that are now known as the first BM theorem, the little multiplier theorem and the big multiplier theorem".
  - Also Belov–Havin, arXiv:1309.7130: "Part (ii) is quite hard. The multiplier theorem allows to replace PW_r in (ii) by a larger class…".
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works of MNH (W1608799198): 41. The 2026 items, none relevant:
    - Bertolini–Florit-Simon–Liehr–Taylor arXiv:2609.20805;
    - Krishtal–Mashreghi–Miller arXiv:2609.22523;
    - Lissy arXiv:2608.08041;
    - a 2026 J. Spectral Theory paper on resonance sets of Schrödinger operators;
    - a 2026 J. Geom. Anal. Logvinenko–Sereda paper for lacunary spectra;
    - a 2026 repository preprint on a spectral inverse problem for free transport.
  - arXiv search: 'Beurling Malliavin', 27 (newest arXiv:2611.35593, not relevant); '"Beurling-Malliavin" energy', 0; 'Beurling Malliavin multiplier real variable', 0; 'admissible majorant Paley-Wiener', 0.
  - Web search ×3, 5 results each: "new proof Beurling-Malliavin radius of completeness without multiplier theorem 2026"; "admissible majorants vanishing on discrete set Paley-Wiener Beurling-Malliavin density unified approach real-variable Hilbert transform"; Khabibullin 1994 abstract.
  - Web fetcher on a digital-library record of Khabibullin 1995.

### N151 (P038-Q2): Real-variable proof of the Beurling–Malliavin "energy" theorem
- Verdict: NO CHANGE
- Citations:
  - **Source.** MNH (as in N150), DOI 10.1090/S1061-0022-06-00926-5.
  - P. Lissy, "Effective multipliers for weights whose log are Hölder continuous. Application to the cost of fast boundary controls for the 1D Schrödinger equation", arXiv:2502.04859 (v1 only, Feb 2025, unrefereed).
    - A short explicit proof of BM1 for weights with finite logarithmic integral whose logarithm is globally Hölder of exponent < 1.
    - Method: a modified Hilbert transform plus harmonic extension.
    - This weight class lies inside Vasilyev's V_β; it is not the energy theorem.
  - I. Vasilyev, "A generalization of the Beurling–Malliavin majorant theorem", Anal. PDE 17 (2024) 3355–3369, DOI 10.2140/apde.2024.17.3355, arXiv:2203.16674. Also Doklady Math. 107 (2023) 69–71, DOI 10.1134/s1064562423700539. This is the V_β class, already in the sheet.
  - Poltoratski, arXiv:2608.28801 (Aug 2026): the multiplier in Makarov–Poltoratski is obtained "from the solution of an extremal problem in the Dirichlet space, following an idea from de Branges' book". That is an energy/complex-analytic route, not a real-variable one.
- Match check: The problem requires a proof of the energy theorem (L(Ω)<∞ and E(Ω/x)<∞ imply nonzero functions in L^p_ω, 1≤p<∞, of arbitrarily small spectral width, plus full admissibility of ω_ε) using only the Hilbert transform.
  - Lissy treats only Hölder-log weights, which are already covered real-variably by MNH and Vasilyev.
  - Finite-energy weights in general are not treated anywhere.
- Link check:
  - https://arxiv.org/abs/2502.04859 — HTTP 200 — "Effective multipliers for weights whose log are Hölder continuous. Application to the cost of fast boundary controls for the 1D Schrödinger equation" — Lissy, Pierre.
  - https://arxiv.org/abs/2203.16674 — 200 — "A generalization of the Beurling–Malliavin Majorant theorem" — Vasilyev, Ioann.
  - Crossref 10.2140/apde.2024.17.3355 — 200 — same title — Ioann Vasilyev, Anal. PDE 17:3355-3369.
  - Crossref 10.1134/s1064562423700539 — 200 — "A Generalization of the First Beurling–Malliavin Theorem" — I. M. Vasilyev, Doklady Math. 107:69-71.
  - https://arxiv.org/abs/2306.12397 — 200 — "The Beurling and Malliavin Theorem in Several Dimensions" — Vasilyev, Ioann.
  - https://arxiv.org/abs/2512.07271 — 200 — "A remark on the Beurling-Malliavin theorem in several variables" — Bergman, Alex.
  - https://arxiv.org/abs/2604.24900 — 200 — Limani (as in N150).
  - https://arxiv.org/abs/2608.28801 — 200 — Poltoratski (as in N150).
  - Crossref 10.1007/s10688-006-0042-z — 200 — "Admissible majorants for model subspaces, and arguments of inner functions" — A. D. Baranov; V. P. Havin, Funct. Anal. Appl. 40:249-263.
- Anticipation:
  - Proposition B (the spike-train weights with finite logarithmic integral and finite energy that admit no majorant with (hΩ₁)′ bounded above, so the two-step method fails): not found in the literature.
  - The one-sided Vasilyev class V_β^→ is, as the sheet already says, known in substance from Vasilyev's V_β majorant lemma. The closest other work is Baranov–Havin 2006 (admissible majorants and arguments of inner functions), which does not contain Proposition B.
- Most recent confirmation of openness:
  - Limani, arXiv:2604.24900 (Apr 2026), on this theorem: "The proof is, again, long, and we refer the reader to [Koosis] and [Havin–Jöricke] for details."
  - Poltoratski, Aug 2026 (quoted above).
- Searches done (Dec 20-21, 2026):
  - Web search, 5 results: "elementary real-variable proof Beurling-Malliavin theorem finite energy Dirichlet integral logarithmic integral majorant 2026".
  - OpenAlex search for Vasilyev: 6.
  - OpenAlex citing works:
    - Vasilyev APDE 2024 (W4403969459): 5 (Wei arXiv:2611.35593, a 2026 repository preprint, Math. Ann. 2024, Doklady 2023 in two language versions);
    - Vasilyev, "The Beurling and Malliavin theorem in several dimensions" (W4405884948): 6 (arXiv:2611.35593, 2604.24900, 2601.19663, 2512.07271, 2406.19925, 2102.10628);
    - W4394791829: 0;
    - MNH: 41.
    - None gives a real-variable energy-theorem proof.
  - arXiv searches as listed for N150.

### N153 (P048-Q1): Erdős–Herzog–Piranian lemniscate conjecture
- Verdict: CLAIMED (unrefereed AI-assisted claim)
- Citations:
  - **The claim.** T. Zhang, "A proof of the Erdős–Herzog–Piranian lemniscate conjecture", arXiv:2611.12830 (v1 only, 9 Nov 2026, 63 pp., unrefereed; the author is a PhD student).
    - Theorem 1.3: for every n≥1 and every monic p of degree n, ℓ(∂E₁(p)) ≤ ℓ(∂E₁(zⁿ−1)), with equality iff p(z)=(z−z₀)ⁿ−e^{iθ}.
    - Method: uniform estimates for n≥256, rigorous interval arithmetic for 4≤n≤255, and n=3 via Dahlke; the degree-4 input cites online research notes of an AI company.
    - §1.5 discloses that an AI assistant was used, among other things, for "exploratory discussions of possible approaches to selected parts of this paper". The author adds that the arguments "were independently developed, checked, and written by the author".
    - Further support consists only of third-party machine-checked formalizations and script audits (an audit note of 2 Dec 2026).
  - T. Tao, "The maximal length of the Erdős–Herzog–Piranian lemniscate in high degree", arXiv:2512.12455 (v2, 22 Dec 2025; no journal reference on arXiv). Proves the conjecture for all n ≥ n₀.
  - A. Fryntov, F. Nazarov, "New estimates for the length of the Erdős–Herzog–Piranian lemniscate", arXiv:0808.0717: the source.
  - B. E. Dahlke, "The Cubic Erdős–Herzog–Piranian Lemniscate Inequality", DOI 10.5281/zenodo.20318611 (2026 repository preprint): degree 3.
  - **New (Dec 2026).** A. Ranjan, "How fast does a lemniscate shrink? Sharp stability for the Erdős–Herzog–Piranian problem", DOI 10.5281/zenodo.24894614 (v1, 6 Dec 2026, unrefereed).
    - Theorem 1 (cubics): L*−ℓ(p) ≥ 0.5 δ(p) when δ(p) ≤ 0.1.
    - "as a by-product we obtain an independent computer-assisted proof of the degree-three conjecture".
    - Refers to Zhang's proof as "announced".
  - **New (Dec 2026).** A. Uyar, DOI 10.5281/zenodo.24765134 (3 Dec 2026): an AI-produced machine-checked formalization of Tao's large-degree rigidity step. It states: "Erdős Problem 114 for every n ≥ 1 remains open."
- Match check: Zhang's Theorem 1.3 is exactly the conjecture as stated in the sheet: all n≥1, monic p, length of {|p|=1}, extremal zⁿ−1.
  - The manuscript is unrefereed and discloses AI assistance in developing approaches.
  - Its only further support is formalization and audit work by third parties; no expert assessment is recorded.
  - By policy this is CLAIMED and the status stays UNCLEAR. The established record is Tao's n ≥ n₀ plus computer-assisted small degrees.
- Link check:
  - https://arxiv.org/abs/2611.12830 — HTTP 200 — "A proof of the Erdős-Herzog-Piranian lemniscate conjecture" — Zhang, Teng.
  - https://arxiv.org/abs/2512.12455 — 200 — "The maximal length of the Erdős–Herzog–Piranian lemniscate in high degree" — Tao, Terence.
  - https://arxiv.org/abs/0808.0717 — 200 — "New estimates for the length of the Erdos-Herzog-Piranian lemniscate" — Fryntov, Alexander; Nazarov, Fedor.
  - https://arxiv.org/abs/2606.24875 — 200 — "A Degree-Four Lemniscate Path Theorem" — Pendyala, Venkata Siddharth (related; not used for the verdict).
  - DataCite 10.5281/zenodo.24894614 — 200 — "How fast does a lemniscate shrink? Sharp stability for the Erdős-Herzog-Piranian problem" — Ashish Ranjan.
  - DataCite 10.5281/zenodo.24765134 — 200 — title withheld (it names a proof-assistant product) — Uyar, Ali.
  - DataCite 10.5281/zenodo.20318611 — 200 — "The Cubic Erdős–Herzog–Piranian Lemniscate Inequality" — Dahlke, Björn Eckhard.
  - https://www.erdosproblems.com/114 — 403 to command-line clients, 200 through the web fetcher. Last edited 23 Jan 2026; credits only Tao's large-n result; the claim link awaits a curator update.
  - A public claim tracker page and an online mathematics encyclopedia page — 200 (names withheld).
- Most recent confirmation of openness:
  - Uyar (3 Dec 2026): "Erdős Problem 114 for every n ≥ 1 remains open."
  - Ranjan (6 Dec 2026) calls Zhang's proof "announced".
  - A public claim tracker: "Nobody has checked this claim yet… The paper is not refereed; erdosproblems.com still lists #114 as open".
  - An online mathematics encyclopedia (updated 16 Dec 2026): "Zhang (2026, Theorem 1.3) reports a proof for every positive polynomial degree".
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works of Fryntov–Nazarov (W4210728227): 17.
  - arXiv search 'lemniscate Erdos Herzog Piranian': 6.
  - Web search ×2, 5 results each.
  - Web fetcher: Erdős problem 114 page and repository records 24894614 and 24765134.

### N155 (P057-Q1): Structure of the Bernstein extremal entire function (Conjecture 7.1)
- Verdict: NO CHANGE
- Citations:
  - **Source.** F. Nazarov, F. Peherstorfer, A. Volberg, P. Yuditskii, "Asymptotics of the best polynomial approximation of |x|^p and of the best Laurent polynomial approximation of sgn(x) on two symmetric intervals", Constr. Approx. 29 (2009) 23–39 (online 2008), DOI 10.1007/s00365-008-9007-1. Conjecture 7.1.
  - **New 2026, not addressing it.** H. Wu, "Unimodality of a ratio of Bernstein approximation constants", DOI 10.5281/zenodo.24280405 (Nov 2026; computer-assisted). Studies the ratio of the Fourier–Chebyshev constant to the Bernstein constant.
  - Colbrook–Drysdale arXiv:2610.31546 and Yang's certificate (already in the sheet).
- Match check: No paper establishes or refutes F(z)=z^p+(−1)^{[p/2]}E cos φ(z) with the curve equation L sin ρ sinh(ρ̃+x)=x.
- Link check:
  - Crossref 10.1007/s00365-008-9007-1 — HTTP 200 — title as cited — F. Nazarov; F. Peherstorfer; A. Volberg; P. Yuditskii, Constr. Approx. 29:23-39.
  - DataCite 10.5281/zenodo.24280405 — 200 — "Unimodality of a ratio of Bernstein approximation constants" — Wu, Haoyuan.
  - https://arxiv.org/abs/2610.31546 — 200 — "Convex Bernstein limits and sharp recovery on expanding intervals" — Colbrook, Matthew J.; Drysdale, Catherine.
- Most recent confirmation of openness:
  - Source: "at the moment we are unable to find a way to get its explicit solution".
  - Lubinsky's 2017 survey, Problem 2.2 (quoted in the sheet).
  - No 2023–2026 statement either way.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works of the source (W2057446625): 6, newest 2017.
  - OpenAlex full text "Bernstein constant": 182 ("Bernstein's constant": 182).
  - arXiv search '"Bernstein constant"': 8.
  - arXiv search 'best uniform approximation |x| entire functions exponential type': 0.
  - Web search: 5.

### N156 (P057-Q2): Closed form of the Bernstein constant μ(p)
- Verdict: NO CHANGE
- Citations:
  - **Source** as N155 (DOI 10.1007/s00365-008-9007-1).
  - H. Yang, "The Bernstein constant: ten rigorously certified digits", DOI 10.5281/zenodo.22106774 (2026, v1.0.0; in the sheet): numerical only.
  - H. Wu, DOI 10.5281/zenodo.24280405 (Nov 2026): ratio unimodality, no closed form.
  - Colbrook–Drysdale, arXiv:2610.31546.
- Match check: No closed form for μ(p), or for β=μ(1), is proposed anywhere.
- Link check: DataCite 10.5281/zenodo.22106774 — HTTP 200 — "The Bernstein constant: ten rigorously certified digits" — Yang, Hanyu (version 1.0.0). The other links are as in N155.
- Most recent confirmation of openness:
  - Lubinsky 2017, Problem 2.1 (quoted in the sheet).
  - Varga–Carpenter (1985): "It remains an open question whether the constant β … can be expressed in terms of known mathematical functions and/or constants" (identifier not re-checked).
  - The 2026 works are numerical.
- Searches done (Dec 20-21, 2026): as N155.

### N157 (P062-Q1): Radial L^p multiplier characterization for all d ≥ 2, 1 < p < 2d/(d+1)
- Verdict: NO CHANGE (remains PARTIALLY SOLVED)
- Citations:
  - **Source.** Y. Heo, F. Nazarov, A. Seeger, "Radial Fourier multipliers in high dimensions", Acta Math. 206 (2011) 55–92, DOI 10.1007/s11511-011-0059-x, arXiv:0902.0943. The characterization for d≥4, 1<p<2(d−1)/(d+1).
  - L. Cladek, arXiv:1610.03201 (d=3,4).
  - Checked and not relevant: P. Chen, D. He, A. Sikora, L. Yan, "Herz versus Fefferman: Symmetric and asymmetric Bochner–Riesz theory", arXiv:2608.09247 (Aug 2026), a one-dimensional model.
  - The machine-generated 2026 manuscripts (see N158) claim only Bochner–Riesz special cases.
- Match check: The question needs every d≥2 and 1<p<2d/(d+1). Still missing, unchanged:
  - d=2;
  - d=3 (only Cladek's restricted strong type for p<13/12);
  - d=4 with 36/29≤p<8/5;
  - d≥5 with (2d−2)/(d+1)≤p<2d/(d+1).
- Link check:
  - https://arxiv.org/abs/0902.0943 — HTTP 200 — "Radial Fourier multipliers in high dimensions" — Heo, Yaryong; Nazarov, Fedor; Seeger, Andreas.
  - Crossref 10.1007/s11511-011-0059-x — 200 — same title — Heo; Nazarov; Seeger, Acta Math. 206:55-92.
  - https://arxiv.org/abs/1610.03201 — 200 — "Radial Fourier Multipliers in ℝ³ and ℝ⁴" — Cladek, Laura.
  - https://arxiv.org/abs/2608.09247 — 200 — "Herz versus Fefferman: Symmetric and asymmetric Bochner–Riesz theory" — Chen, Peng; He, Dangyang; Sikora, Adam; Yan, Lixin.
  - https://arxiv.org/abs/2502.05973 — 200 — "On local smoothing estimates for wave equations" — Gan, Shengwen; He, Danqing; Li, Xiaochun; Wu, Shukun.
  - https://arxiv.org/abs/1701.06637 — 200 — "Some Problems in Harmonic Analysis" — Grafakos, Loukas; Silva, Diogo Oliveira e; Pramanik, Malabika; Seeger, Andreas; Stovall, Betsy.
  - https://arxiv.org/abs/2410.23505 — 200 — "Multipliers for spherical harmonic expansions" — Denson, Jacob.
- Most recent confirmation of openness:
  - Gan–He–Li–Wu, arXiv:2502.05973 (2025): "It is open whether there are local smoothing estimates at the endpoint σ=1/p for dimensions n=2,3."
  - Seeger, Problem 10 in arXiv:1701.06637.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works of HNS Acta (W1987289690): 76. The 2026 items, none on the characterization: Chen's repository preprint on critical local smoothing; arXiv:2610.06886, 2609.04471, 2608.19516; J. Math. Anal. Appl. 2026; J. Geom. Anal. 2026; He–Li survey.
  - arXiv search 'radial multipliers': 307.
  - arXiv search 'radial Fourier multipliers L^p': 28.

### N158 (P062-Q2): Sogge's local smoothing conjecture
- Verdict: CLAIMED (unrefereed AI-assisted claim)
- Citations:
  - **The claim.** A machine-generated manuscript, "Local smoothing for the Euclidean wave equation" (dated 25 Oct 2026, released 26 Oct 2026 by an AI lab on a code-hosting site; unrefereed; a proof-assistant formalization is claimed).
    - Theorems 1.1–1.2: the conjecture for all d≥2 with an ε-loss, and a logarithmic bound with exponent 2/p_c at the critical exponent.
    - Status in Dec 2026, from public trackers: "No independent mathematician has checked this yet" (3 Nov); "Status: Under review … No verifications yet"; "Unverified · [proof-assistant]-formalized".
    - An online mathematics encyclopedia (edited 17 Dec 2026): "As of November 2026, the claim has not gone through academic review."
  - **New follow-ups; none verifies the whole argument.**
    - X.-N. Ma, J. Zhu, "The Dirichlet problem for quaternionic Monge–Ampère equations on flat quaternionic quotients", arXiv:2611.03214 (2 Nov 2026): "The claim [22, Theorem A.1] by [the lab] on Sogge's local smoothing conjecture is a special case of our theorem". This is independent human confirmation of one auxiliary ingredient only.
    - F. Temur, "The square function estimates for cones in arbitrary dimensions and elliptic quadrics", arXiv:2611.07085 (4 Nov 2026).
      - Claims a critical cone square-function estimate with a [log 2R]^{5/p} loss, deduced from statements in the manuscript.
      - "AI tools were used in all aspects of producing this manuscript, including discovery, writing, checking, formalization etc."
    - Dangyang He, A. Sikora, "Resolvent Growth, Bochner–Riesz Summability, and the Fefferman Obstruction", arXiv:2612.14230 (9 Dec 2026).
      - Remark 6.2: "The recent preprint [28, Theorems 1.1 and 1.2] establishes the Euclidean local smoothing conjecture with an arbitrarily small loss of derivatives and obtains a logarithmic bound with exponent 2/p_c".
      - Poses sharp logarithmic local smoothing as Conjecture 6.1.
      - It cites the claim but does not verify it.
    - X. Wang, arXiv:2611.30274 (23/24 Nov 2026; the title names the lab and is withheld): an exposition of the machine proof; the v2 comment says it was revised with an AI assistant.
    - Xi Chen, "Critical local smoothing for convex homogeneous phases", DOI 10.5281/zenodo.23683446 (v1, 27 Oct 2026; a second repository copy of 4 Nov 2026 adds restriction and Bochner–Riesz applications).
      - Theorem 1.1: the critical estimate with [log(2+N)]^{2/p_c} for real-analytic convex homogeneous phases, which include the wave equation.
      - It says the October manuscript's "construction is the starting point of the present work" and "we make no claim of priority for the already stated Euclidean specialization".
      - No AI statement. The author's works are all from 2026, so not an established researcher; unrefereed.
    - B. Deng, J. Li, Y. Liu, "Equivalent Algebraic Characterizations of Local Smoothing Estimates", arXiv:2612.13529: not the conjecture.
  - **Established partial results.** Guth–Wang–Zhang arXiv:1909.10693 (d=2); Gan–He–Li–Wu arXiv:2502.05973 (an improved range for d≥3).
- Match check: The claimed Theorem 1.1 matches the conjecture exactly (all d≥2, q>2d/(d−1), α>d(1/2−1/q)−1/2).
  - The proof exists only in an AI-generated unrefereed manuscript. Independent verification covers one auxiliary ingredient (Ma–Zhu).
  - The other follow-ups either depend on it or are AI-assisted.
  - By policy this is CLAIMED and the status stays UNCLEAR.
- Link check:
  - https://arxiv.org/abs/2611.03214 — HTTP 200 — "The Dirichlet problem for quaternionic Monge–Ampère equations on flat quaternionic quotients" — Ma, Xi-Nan; Zhu, Jingyong.
  - https://arxiv.org/abs/2611.07085 — 200 — "The square function estimates for cones in arbitrary dimensions and elliptic quadrics" — Temur, Faruk.
  - https://arxiv.org/abs/2612.14230 — 200 — "Resolvent Growth, Bochner–Riesz Summability, and the Fefferman Obstruction" — He, Dangyang; Sikora, Adam.
  - https://arxiv.org/abs/2611.30274 — 200 — title withheld (company name) — Wang, Xiangyu.
  - https://arxiv.org/abs/2612.13529 — 200 — "Equivalent Algebraic Characterizations of Local Smoothing Estimates" — Deng, Bin; Li, Jiahuan; Liu, Yilu.
  - https://arxiv.org/abs/2609.34675 — 200 — "Wave Packet Density in Local Smoothing: Refinements and Limitations" — Wang, Xiangyu.
  - https://arxiv.org/abs/1909.10693 — 200 — "A sharp square function estimate for the cone in ℝ³" — Guth, Larry; Wang, Hong; Zhang, Ruixiang.
  - https://arxiv.org/abs/2502.05973 — 200 (as in N157).
  - DataCite 10.5281/zenodo.23683446 — 200 — "Critical local smoothing for convex homogeneous phases" — Chen, Xi.
  - The manuscript's own URL is withheld (code-hosting company); the tracker and encyclopedia pages returned 200 (names withheld).
- Most recent confirmation of openness:
  - Online mathematics encyclopedia (17 Dec 2026): "As of November 2026, the claim has not gone through academic review."
  - He–Sikora (9 Dec 2026) treat the claim as established but pose the sharp logarithmic version as open (Conjecture 6.1).
- Searches done (Dec 20-21, 2026):
  - arXiv search '"local smoothing"': 748 (the Oct–Dec 2026 items were reviewed).
  - Web search ×3, 5 results each (the quaternionic query; "…resolved higher dimensions December 2026 review"; the Xi Chen query).
  - OpenAlex citing works of HNS Acta: 76.

### N159 (P065-Q1): Cone Bochner–Riesz conjecture (a) and its weak-type endpoint (b)
- Verdict: NO CHANGE (remains PARTIALLY SOLVED)
- Citations:
  - **Source.** Y. Heo, F. Nazarov, A. Seeger, "On radial and conical Fourier multipliers", J. Geom. Anal. 21 (2011) 96–117, DOI 10.1007/s12220-010-9171-y, arXiv:1001.2789. Cor. 1.3: (b) for d≥4, p<2(d−1)/(d+1).
  - **New.** Danqing He, Xiaochun Li, "A brief introduction to the cone multiplier", Sci. Sin. Math. 2026, DOI 10.1360/ssm-2026-0028. A survey; no abstract is available in Crossref/OpenAlex.
  - Temur's AI-assisted cone square-function claim (arXiv:2611.07085, see N158) states no multiplier consequence.
- Match check: No paper proves (a) for d≥3 and 2(d+1)/(d+3)≤p<2d/(d+1), or (b) for d=2,3 or for d≥4 with 2(d−1)/(d+1)≤p<2d/(d+1).
  - Square-function claims resting on the N158 manuscript could feed Mockenhaupt-type reductions toward (a), but no paper states such a consequence.
  - They would in any case be CLAIMED-type.
- Link check:
  - https://arxiv.org/abs/1001.2789 — HTTP 200 — "On radial and conical Fourier multipliers" — Heo, Yaryong; Nazarov, Fedor; Seeger, Andreas.
  - Crossref 10.1007/s12220-010-9171-y — 200 — "On Radial and Conical Fourier Multipliers" — Heo; Nazarov; Seeger, J. Geom. Anal. 21:96-117.
  - Crossref 10.1360/ssm-2026-0028 — 200 — "A brief introduction to the cone multiplier" — He Danqing; Li Xiaochun.
  - https://arxiv.org/abs/2405.02607 — 200 — "On pointwise convergence of cone multipliers" — Chen, Peng; He, Danqing; Li, Xiaochun; Yan, Lixin.
- Most recent confirmation of openness:
  - Gan–He–Li–Wu, arXiv:2502.05973 (2025): "It is open whether there are local smoothing estimates at the endpoint σ=1/p for dimensions n=2,3."
  - Seeger, Problem 10 (arXiv:1701.06637).
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works of HNS JGA (W2046144417): 22. New: only the 2026 He–Li survey; the 2025 Adv. Math. Stein-square-function paper and the JFA 2025 cone paper are not on (a)/(b).
  - arXiv search 'cone multiplier': 230.
  - arXiv search 'Bochner-Riesz cone': 4.

### N160 (P065-Q2): Range of validity of Hypothesis Sph(p, d)
- Verdict: NO CHANGE
- Citations:
  - **Source.** HNS Acta (DOI 10.1007/s11511-011-0059-x): Sph for d≥4, 1≤p<2(d−1)/(d+1).
  - J. Roos, A. Seeger, "Problems on spherical maximal functions", arXiv:2511.11283 (Nov 2025): a problem survey that does not mention Sph.
  - 2026 Bochner–Riesz items, none on Sph:
    - C. Zhang, arXiv:2612.26928 (closed manifolds);
    - T. Moreira, arXiv:2610.06181 (restriction/Kakeya in ℝ⁴);
    - R. Zhang, arXiv:2609.27045 (Stein's weighted L² conjecture).
- Match check: No new (p,d) for Sph(p,d).
- Link check:
  - https://arxiv.org/abs/2511.11283 — HTTP 200 — "Problems on spherical maximal functions" — Roos, Joris; Seeger, Andreas.
  - https://arxiv.org/abs/2612.26928 — 200 — "Bochner–Riesz means and the Lusin conjecture on closed manifolds" — Zhang, Cheng.
  - https://arxiv.org/abs/2610.06181 — 200 — "Refinements on the Restriction and Kakeya problems range in ℝ⁴" — Moreira, Tiago.
  - https://arxiv.org/abs/2609.27045 — 200 — "On C^k convex variants of Stein's Weighted L² Conjecture for Bochner-Riesz means" — Zhang, Ruixiang.
- Most recent confirmation of openness: Seeger, Problem 10 (arXiv:1701.06637): the conjecture is known only for d>(p+2)/(2−p). No later statement either way.
- Searches done (Dec 20-21, 2026):
  - arXiv search 'Bochner-Riesz conjecture': 19.
  - OpenAlex citing works of HNS Acta: 76.
  - Full text of Roos–Seeger checked for HNS/Sph: 0 mentions.

### N161 (P113-Q1): Spectrum of uniform density zero for a function supported on a set of finite measure
- Verdict: NO CHANGE
- Citations:
  - **Source.** F. Nazarov, A. Olevskii, "A function with support of finite measure and "small" spectrum", arXiv:1701.09114 (in "50 Years with Hardy Spaces", 2018). Remark: "It remains an open question, however, if Q can have uniform density 0".
  - Related, not answering: T. Amit, A. Olevskii, arXiv:1711.04131; S. V. Kislyakov, P. S. Perstneva, arXiv:2006.02561.
- Match check: No example with D*(spec F)=0 and no proof that none exists.
- Link check:
  - https://arxiv.org/abs/1701.09114 — HTTP 200 — "A function with support of finite measure and "small" spectrum" — Nazarov, Fedor; Olevskii, Alexander.
  - https://arxiv.org/abs/1711.04131 — 200 — "On the Annihilation of Thin Sets" — Amit, Tomer; Olevskii, Alexander.
  - https://arxiv.org/abs/2006.02561 — 200 — "Indicator functions with uniformly bounded Fourier sums and large gaps in the spectrum" — Kislyakov, S. V.; Perstneva, P. S.
  - Crossref 10.4064/sm-30-1-87-99 — 200 — "Spectres des mesures et mesures absolument continues" — Yves Meyer, Studia Math. 30:87-99.
- Anticipation: not found.
  - The Riesz-skeleton results (1) and (2) (no indicator spectrum in Λ+[−W,W]; no zero divisors in H_{Λ,W}) do not appear in the literature.
  - The closest classical tools are Meyer 1968 (Riesz sets, Bohr topology) and Riesz products on dissociate sets.
  - The exclusions in (3) are already credited in the sheet (Benedicks; Nazarov's lacunary theorem).
- Most recent confirmation of openness: the source remark (2017) quoted above. None of the citing works addresses uniform density.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works of the source (W2583218964): 6 (2017–2024).
  - OpenAlex full text: "spectrum of uniform density zero", 0; "uniform density zero", 29 (irrelevant); "spectrum of an indicator function", 21; "indicator function with spectral gaps", 0; "spectrum of indicator functions", 14.
  - arXiv search: 'Olevskii spectrum density', 3; 'uniform density spectrum finite measure', 11 (irrelevant).
  - Web search ×2, 5 results each.

### N162 (P129-Q1): Lebesgue constants of Leja points in the complex plane
- Verdict: NO CHANGE (remains PARTIALLY SOLVED)
- Citations:
  - **Source.** V. Andrievskii, F. Nazarov, "A simple upper bound for Lebesgue constants associated with Leja points on the real line", arXiv:2111.04607 (K⊂ℝ only).
  - C. Pouchol, "Lebesgue constants of Leja sequences: a universal lower bound and improved upper bounds on the real line", arXiv:2607.01836 (Jul 2026): real line only.
  - **New.** P.-A. Hofmann, M. Hecht, "Multivariate Lebesgue Bounds for Leja-type Lower Grids", arXiv:2610.40177 (29 Oct 2026): multivariate grids built from unit-disc Leja points and their conformal images; not Leja sequences of a general K⊂ℂ.
- Match check: No paper proves subexponential growth of Λ_n for Leja or τ-quasi-Leja sequences on a general regular K⊂ℂ, or polynomial growth for uniformly perfect K⊂ℂ.
- Link check:
  - https://arxiv.org/abs/2111.04607 — HTTP 200 — "A simple upper bound for Lebesgue constants associated with Leja points on the real line" — Andrievskii, Vladimir; Nazarov, Fedor.
  - https://arxiv.org/abs/2607.01836 — 200 — "Lebesgue constants of Leja sequences: a universal lower bound and improved upper bounds on the real line" — Pouchol, Camille.
  - https://arxiv.org/abs/2610.40177 — 200 — "Multivariate Lebesgue Bounds for Leja-type Lower Grids" — Hofmann, Phil-Alexander; Hecht, Michael.
  - https://arxiv.org/abs/1612.00519 — 200 — "On Lebesgue Constants for Interpolation Points on a Quasiconformal Arc" — Andrievskii, Vladimir.
  - https://arxiv.org/abs/1607.02006 — 200 — "A sharp bound on the Lebesgue constant for Leja points in the unit disk" — Ounaïes, Myriam.
  - https://arxiv.org/abs/1411.5527 — 200 — "A uniform bound for the Lagrange polynomials of Leja points for the unit disk and applications in multivariate Lagrange interpolation" — Irigoyen, Amadeo.
  - https://arxiv.org/abs/1503.01731 — 200 — "New bounds on the Lebesgue constants of Leja sequences on the unit disc and their projections ℜ-Leja sequences" — Chkifa, Abdellah.
  - https://arxiv.org/abs/1102.3629 — 200 — "Lagrange interpolation at real projections of Leja sequences for the unit disk" — Calvi, Jean-Paul; Van Manh, Phung.
- Anticipation: not found beyond what the sheet already credits.
  - The τ=1 case on the full unit circle is classical and already in the sheet: Leja sequences of the unit disk started on the circle (Calvi–Phung 2011; Chkifa arXiv:1503.01731; Ounaïes arXiv:1607.02006; Irigoyen arXiv:1411.5527, the latter also covering images under Alper-smooth conformal maps).
  - Not found in the literature:
    - the Möbius transfer of the Andrievskii–Nazarov Key Lemma;
    - polynomial bounds for τ-Leja sequences with τ<1, on arcs, finite unions of arcs, and Cantor subsets of circles;
    - disc Leja sequences started at interior points;
    - the Sudler-product obstruction.
  - Closest for arcs: Andrievskii, arXiv:1612.00519 gives only subexponential bounds and says "This challenging conjecture remains open still".
- Most recent confirmation of openness: Pouchol, arXiv:2607.01836 (Jul 2026): "an extension to more general regular compact sets K⊂ℂ requires significantly new ideas" (full quote in the sheet).
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works of the source (W3212549763): 10 (2026: Pouchol; an IMA J. Numer. Anal. paper on multivariate Newton interpolation).
  - arXiv search: 'Leja points', 45; 'Leja sequences Lebesgue constant', 9; 'Calvi Phung Leja', 3; 'Irigoyen Leja', 2; 'Chkifa Leja unit disk', 0.

### N164 (P039-Q1, P046-Q1, P059-Q1): Global regularity or blow-up for supercritical dissipative SQG (0<α<1/2)
- Verdict: NO CHANGE
- Citations:
  - **Context.** A. Kiselev, F. Nazarov, A. Volberg, "Global well-posedness for the critical 2D dissipative quasi-geostrophic equation", Invent. Math. 167 (2007) 445–453, DOI 10.1007/s00222-006-0020-3, arXiv:math/0604185. This is the critical case.
  - 2026 items checked, none resolving the question:
    - M. Caselli, arXiv:2608.24375: a short proof of critical global regularity.
    - U. K. Yuzbasioglu, arXiv:2612.15191: uniqueness of Leray solutions to critical SQG for rough data.
    - A. Kumar, arXiv:2608.23059: weak solutions of generalized SQG.
    - E. Cozzi, N. Harrison, Z. Radke, arXiv:2611.34893: strong ill-posedness in W^{k,1}.
    - D. Córdoba, Ó. Domínguez, J. Lucas-Manchón, L. Martínez-Zoroa, arXiv:2608.17192: forced gSQG blow-up, SQG excluded.
    - D. Guo, X. Luo, "Norm inflation for the critical SQG equation", IMRN 2026, DOI 10.1093/imrn/rnag108, arXiv:2512.08816.
    - A. Bulut, H. Dong, arXiv:2402.19439: supercritical, near radial data.
  - Silvestre's inviscid claim (N169) is for α=0 only; the manuscript does not mention dissipative or supercritical equations.
- Match check: No result gives global regularity or finite-time blow-up for general smooth data when 0<α<1/2, on 𝕋² or ℝ².
- Link check:
  - https://arxiv.org/abs/math/0604185 — HTTP 200 — "Global well-posedness for the critical 2D dissipative quasi-geostrophic equation" — Kiselev, A.; Nazarov, F.; Volberg, A.
  - Crossref 10.1007/s00222-006-0020-3 — 200 — same title — Invent. Math. 167:445-453.
  - https://arxiv.org/abs/2608.23059 — 200 — "Existence of weak solutions to the generalized SQG equations in Sobolev spaces" — Kumar, Anuj.
  - https://arxiv.org/abs/2608.24375 — 200 — "Global regularity of critical SQG via a pointwise Leibniz commutator formula" — Caselli, Michele.
  - https://arxiv.org/abs/2612.15191 — 200 — "Uniqueness of Leray Solutions to Critical Dissipative SQG for Generic Supercritical Initial Data" — Yuzbasioglu, Utku Kemal.
  - https://arxiv.org/abs/2611.34893 — 200 — "Strong Ill-Posedness for the Surface Quasi-Geostrophic Equations in W^{k,1}(ℝ²)" — Cozzi, Elaine; Harrison, Nicholas; Radke, Zachary.
  - https://arxiv.org/abs/2608.17192 — 200 — "Blow-up at finite time for the generalized SQG equations in the Sobolev well-posedness regime" — Córdoba, Diego; Domínguez, Óscar; Lucas-Manchón, José; Martínez-Zoroa, Luis.
  - https://arxiv.org/abs/2512.08816 — 200 — "Norm Inflation For The Critical SQG Equation" — Guo, Dengjun; Luo, Xiaoyutao.
  - Crossref 10.1093/imrn/rnag108 — 200 — same title — Dengjun Guo; Xiaoyutao Luo, IMRN 2026.
  - https://arxiv.org/abs/2402.19439 — 200 — "Global well-posedness for supercritical SQG with perturbations of radially symmetric data" — Bulut, Aynur; Dong, Hongjie.
  - https://arxiv.org/abs/0804.3549, /0908.0925, /1106.4591 — 200 — the Kiselev–Nazarov(–Shterenberg) papers.
- Most recent confirmation of openness: A. Kumar, arXiv:2608.23059 (24 Aug 2026): "In the supercritical regime, the global regularity of smooth solutions remains an outstanding open problem."
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works, 2026 items scanned: KNV (W2018766993), 527; Kiselev–Nazarov–Shterenberg (W2963887237), 194; Kiselev–Nazarov 2010 (W2057032629), 38; Kiselev–Nazarov energy pump (W2110486387), 44.
  - arXiv search: 'supercritical SQG', 20; 'surface quasi-geostrophic supercritical global regularity', 9; 'SQG blow-up', 18.
  - Web search ×2, 5 results each.

### N165 (P039-Q2): Sharpness of the KNV double-exponential gradient bound for critical SQG
- Verdict: NO CHANGE (remains PARTIALLY SOLVED)
- Citations:
  - **Source.** KNV (DOI 10.1007/s00222-006-0020-3): G(M) ≤ C exp exp(CM).
  - H. Choi, "Global well-posedness of slightly supercritical SQG equations and gradient estimate", arXiv:2112.06416, Main Theorem 2 (ℝ², Schwartz data): ‖∇θ‖ ≤ C_γ‖∇θ₀‖_∞ exp(C_γ‖θ₀‖_∞^γ) for every γ>1 (in the sheet).
  - Guo–Luo (IMRN 2026, arXiv:2512.08816): H¹ and H^s (s>1) norm inflation from data with large H¹ norm. This is not a lower bound for the W^{1,∞} ratio G(M) at fixed ‖θ₀‖_∞.
  - Caselli, arXiv:2608.24375: a new short proof of global regularity; no gradient-growth bound stated.
- Match check: The true growth of G(M), sharpness of the double exponential, and any nontrivial lower bound are not addressed by any paper.
- Link check:
  - https://arxiv.org/abs/2112.06416 — HTTP 200 — "Global well-posedness of slightly supercritical SQG equations and gradient estimate" — Choi, Hyungjun.
  - https://arxiv.org/abs/2611.07834 — 200 — "A Lagrangian Approach to Uniqueness for Active Scalars in Generalized Mean Oscillation Spaces" — In, Hyunjin; Kim, Dong-ha; Kim, Junha; Lee, Seungjae (a citing work of Choi).
  - Guo–Luo and KNV as in N164.
- Anticipation: not found.
  - No lower bound G(M)>1 (the project's explicit datum with d/dt log‖∇θ‖_∞|_{t=0⁺}=M/8−4/3) appears in the literature.
  - The conditional G_𝕋(M)→∞ (rescaling to viscosity 1/M plus inviscid gradient growth) was not found either.
  - Remark: if Silvestre's claimed inviscid blow-up on 𝕋² (N169, CLAIMED) is correct, the project's own rescaling argument gives G_𝕋(M)→∞ without the Drivas–Elgindi–Jeong correction. This is still conditional on an unverified claim; it gives no rate, since the claim does not specify the blow-up type.
- Most recent confirmation of openness: Choi's remark (in the sheet), "Since there is no control for constants as β^{−1}→0, we do not know how to improve it to C exp(C‖θ₀‖_{L∞})". His two citing works (arXiv:2611.07834; a 2025 Math. Ann. paper on rough Kraichnan noise) do not touch the bound.
- Searches done (Dec 20-21, 2026):
  - OpenAlex search for Choi's paper: 2 citing works.
  - OpenAlex citing works of Drivas–Elgindi–Jeong, "Twisting in Hamiltonian flows and perfect fluids" (W4401947552): 38, no critical-SQG lower bound.
  - arXiv search 'critical SQG gradient growth': 0.
  - arXiv search 'norm inflation critical SQG': search returned HTTP 400 (the paper was found through OpenAlex instead).
  - Web search: 5.

### N169 (P046-Q2, P071-Q1): Finite-time blow-up for inviscid SQG from smooth data
- Verdict: CLAIMED (unrefereed AI-assisted claim). The status should move from STILL OPEN to UNCLEAR.
- Citations:
  - **The claim.** L. Silvestre, "Formation of singularities for the surface quasi-geostrophic equation", preliminary version, December 2026 (PDF created 14 Dec 2026, 56 pp.), https://math.uchicago.edu/~luis/sqg.pdf.
    - Also deposited on 14 Dec 2026 on a mathematics preprint server as 2612.02082v1. That is NOT an arXiv identifier: arXiv searches for the title and for the author plus topic return 0 hits.
  - Theorem 1.1: "There is a function θ₀ ∈ C^∞(𝕋²) with zero average such that the maximal time of existence T* of the smooth solution of (1.1) is finite. In particular, ∫₀^{T*}‖∇θ(t,·)‖_{L^∞}dt = +∞."
    - Moreover θ₀ can be taken even, with θ₀(−x)=θ₀(x)<θ₀(0) for x≠0 and all derivatives of positive order vanishing at 0.
  - Front page: "This article was produced using AI."
  - §1.3 says:
    - AI systems produced the outline and the proof within a few days;
    - the paper was written by an AI model;
    - a machine-checked formalization was produced by AI on 13 Dec 2026;
    - "I claim no credit in coming up any of these ideas. I would welcome independent study of the argument";
    - "I have no intention to submit this paper for publication to a peer-reviewed journal."
  - The deposit's provenance statement: "The author did not come up with any significant idea". Its metadata: "Primarily AI-generated. Some parts of this contribution, but not all, have been checked and understood by a human."
- Match check: The sheet asks, on 𝕋² or ℝ², whether some smooth datum (periodic, or compactly supported with finite energy) has a classical solution that develops a singularity in finite time.
  - Theorem 1.1 answers the periodic alternative exactly: a C^∞ zero-mean datum on 𝕋² with finite maximal time of smooth existence. H^s norms (s>2) must then blow up by the local theory, and the theorem also gives ∫‖∇θ‖_∞=∞.
  - ℝ² is not treated, but the question is posed "on 𝕋² or on ℝ²".
  - However, the manuscript is AI-generated and unrefereed, the author will not submit it, and its only further support is a formalization from the same AI pipeline that nobody has independently reviewed.
  - By policy this is CLAIMED, not SOLVED.
- Link check:
  - https://math.uchicago.edu/~luis/sqg.pdf — HTTP 200 — PDF title "Formation of singularities for the surface quasi-geostrophic equation", author Luis Silvestre, created 14 Dec 2026 14:57 UTC, 56 pages.
  - Preprint-server deposit page for 2612.02082v1 — HTTP 200 — same title, "Contributed by Luis Silvestre", "Version 1 / Dec 14, 2026", no later version (server name withheld).
  - arXiv search 'Silvestre surface quasi-geostrophic singularities': 0. Exact-title arXiv search: 0.
  - Public claim trackers (HTTP 200; names withheld): "Claimed AI standalone" (14 Dec 2026); "Awaiting review … formal proof, not yet reviewed" (15 Dec 2026).
  - https://arxiv.org/abs/2610.12011 — 200 — "Instantaneous gap loss of Sobolev regularity for the surface quasi-geostrophic equation" — Chen, Qionglei; Miao, Changxing; Xie, Yaowei.
  - https://arxiv.org/abs/2608.17192 — 200 (as in N164).
  - https://arxiv.org/abs/2603.11301 — 200 — "Self-similar blow-up profile for the one-dimensional reduction of generalized SQG with infinite energy" — Hou, Thomas Y.; Qin, Xiang; Sire, Yannick; Wu, Yantao.
  - https://arxiv.org/abs/2610.32857 — 200 — "Self-similar solutions for the gSQG patch equations" — Gómez-Serrano, Javier; Pasquariello, Marcus.
  - https://arxiv.org/abs/2305.02427 — 200 — "Local regularity and finite time singularity for the generalized SQG equation on the half-plane" — Zlatos, Andrej.
  - https://arxiv.org/abs/2509.01687 — 200 — "Well-Posedness and Finite Time Singularity for Touching g-SQG Patches on the Plane" — Jeon, Junekey; Zlatos, Andrej.
- Most recent confirmation of openness:
  - Before the claim: Chen–Miao–Xie, arXiv:2610.12011 (Oct 2026): "It remains open whether solutions of the inviscid SQG equation with smooth initial data can become singular in finite time."
  - After the claim: as of 15–21 Dec 2026 no expert reaction, independent verification, error report or revised version was found.
- Searches done (Dec 20-21, 2026):
  - arXiv search: 'surface quasi-geostrophic singularity formation', 9; 'SQG blow-up', 18; 'Silvestre surface quasi-geostrophic singularities', 0; exact title, 0.
  - Web search ×3, 5 results each:
    - "inviscid surface quasi-geostrophic SQG finite-time blow-up smooth initial data proof 2026 computer-assisted claim";
    - "Silvestre SQG singularity proof AI-generated verification error gap experts reaction December 2026";
    - "Silvestre surface quasi-geostrophic singularity preprint independent check expert comment error revised version v2 December 2026".
  - The PDF was downloaded and §1 and §1.3 read.
  - OpenAlex citing works of the KNV and Kiselev–Nazarov papers, as in N164.

### N174 (P096-Q1): A probabilistic proof of the conditional-gauge upper bound (reverse Jensen)
- Verdict: NO CHANGE
- Citations:
  - **Source.** M. Frazier, F. Nazarov, I. Verbitsky, "Global estimates for kernels of Neumann series and Green's functions", J. London Math. Soc. 90 (2014) 903–918, DOI 10.1112/jlms/jdu057, arXiv:1403.3945.
    - Theorem 1.2, (1.7)–(1.8); the bound (1.10) "seems to be new. It would be interesting to see if it has a probabilistic proof."
  - **New.** G. Cai, X. Li, D. Shiraishi, A. Xia, "The boosted loop-erased random walk", arXiv:2610.32821 (23 Oct 2026). A probability paper that needs exactly this bound and imports it analytically: "For q > 0, we use the exponential upper bound for kernels of Neumann series from Frazier–Nazarov–Verbitsky [17, Corollary 3.3]".
  - M. W. Frazier, I. E. Verbitsky, arXiv:2011.04083: "Consequently, the so-called Conditional Gauge Theorem fails in this setup."
- Match check: No probabilistic proof of E_{x,y}[e^{∫q}] ≤ exp(C E_{x,y}[∫q]) under ‖T‖<1 exists in the literature found.
- Link check:
  - https://arxiv.org/abs/1403.3945 — HTTP 200 — "Global estimates for kernels of Neumann series and Green's functions" — Frazier, Michael; Nazarov, Fedor; Verbitsky, Igor.
  - Crossref 10.1112/jlms/jdu057 — 200 — same title — J. London Math. Soc. 90:903-918.
  - https://arxiv.org/abs/2610.32821 — 200 — "The boosted loop-erased random walk" — Cai, Gefei; Li, Xinyi; Shiraishi, Daisuke; Xia, Aoteng.
  - https://arxiv.org/abs/2011.04083 — 200 — "Positive solutions and harmonic measure for Schrödinger operators in uniform domains" — Frazier, Michael W.; Verbitsky, Igor E.
- Most recent confirmation of openness:
  - The FNV remark quoted above is the only explicit statement.
  - Cai–Li–Shiraishi–Xia (Oct 2026) use the analytic bound in a probabilistic setting rather than a probabilistic proof.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works of FNV (W2128340447): 25. The 2026 items (arXiv:2611.22870, 2610.32821, 2605.07283; Math. Ann. 2026): only 2610.32821 uses the bound, analytically.
  - OpenAlex full text: "conditional gauge", 411 (top hits irrelevant); "reverse Jensen inequality", 474 (irrelevant); "exponential integrability of the balayage", 11 (analytic, Verbitsky school).
  - arXiv search 'conditional gauge': 8,841 (top hits irrelevant).
  - Web search: 5.

### N177 (P124-Q1, ATT-gmn-gelfand-jet-extremal-bound): A uniform upper bound for the extremal solution of the Gelfand problem with strong advection, for general nonlinearities
- Verdict: NO CHANGE (stays UNCLEAR)
- Citations:
  - **Source.** P. V. Gordon, V. Moroz, F. Nazarov, "Gelfand-type problem for turbulent jets", J. Differential Equations 269 (2020) 5959–5996, DOI 10.1016/j.jde.2020.04.026, arXiv:1905.11504.
  - **The only solution claim.** A. Czemerinski, A. Mikheyenko, N. Tannas, P. Yao, "Gelfand-type problem for turbulent jets: sharp L^∞ bound on extremal solutions", arXiv:2607.22306 (v1 only, 24 Jul 2026, 13 pp.).
    - A 2026 REU project at Kent State; the authors thank P. Gordon and F. Nazarov "for their guidance"; no AI statement.
    - Theorem 1.1: u*_α(0) ≤ cA with f′(A)=C log α for α≥α₀, for every admissible f.
    - Theorem 1.2: the matching lower bound u*_α(0) ≥ c̃Ã with f′(Ã)=C̃ log α.
  - New 2026 citer, different question: T. Guo, P. V. Gordon, "On shifting the thermal explosion threshold by incompressible flow", arXiv:2606.07307.
- Match check: The Czemerinski–Mikheyenko–Tannas–Yao theorems match the sheet's question exactly (every admissible f; the bound u*_α(0) ≤ cA, f′(A)=C log α; a matching lower bound).
  - But the source is still a single unrefereed student preprint: v1 only, 0 citing works, no journal version in Crossref. Its authors are not established researchers.
  - It is not AI-assisted, so it is not CLAIMED-type. It also falls short of the policy's "established human researchers" threshold for SOLVED (preprint).
  - So the sheet's UNCLEAR stands. Note for the coordinator: treating the acknowledged guidance of the problem's own authors as endorsement would make SOLVED (preprint) defensible; I found no independent check.
- Link check:
  - https://arxiv.org/abs/2607.22306 — HTTP 200 — "Gelfand-type problem for turbulent jets: sharp L^∞ bound on extremal solutions" — Czemerinski, Alex; Mikheyenko, Alexander; Tannas, Noah; Yao, Philip (submission history: v1 only, 24 Jul 2026).
  - https://arxiv.org/abs/1905.11504 — 200 — "Gelfand-type problem for turbulent jets" — Gordon, Peter V.; Moroz, Vitaly; Nazarov, Fedor.
  - Crossref 10.1016/j.jde.2020.04.026 — 200 — same title — Peter V. Gordon; Vitaly Moroz; Fedor Nazarov, J. Differential Equations 269:5959-5996.
  - https://arxiv.org/abs/2606.07307 — 200 — "On shifting the thermal explosion threshold by incompressible flow" — Guo, Tianyi; Gordon, Peter V.
- Most recent confirmation of openness: no newer statement than the sheet's. The claim remains unrefereed and uncited as of 21 Dec 2026.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works of GMN (W3018416366): 11. The 2026 items: DCDS traveling fronts; this preprint; a 2026 survey by X. Cabré on stable solutions (OpenAlex record; identifier not checked); Guo–Gordon. None addresses the bound.
  - OpenAlex citing works of arXiv:2607.22306 (W7171439140): 0.
  - Crossref bibliographic search for a journal version: none.
  - arXiv search: 'Gelfand problem advection', 2; 'extremal solution advection Gelfand', 2.

### N180 (P134-Q1): Bounded decaying solutions of (Ax)'=−x+𝒢(x) that are not small in H¹
- Verdict: NO CHANGE
- Citations:
  - **Source.** F. Nazarov, K. Zumbrun, "Instantaneous smoothing and exponential decay of solutions for a degenerate evolution equation with application to Boltzmann's equation", Kinet. Relat. Models 15 (2022) 729–, DOI 10.3934/krm.2022012, arXiv:2203.14862. §5: "An interesting remaining open problem is to construct L^∞ decaying solutions of (1.1) that are not small in H¹, i.e., backward extensions of the manifold of H¹ solutions constructed in [8]."
  - A. Pogan, K. Zumbrun, arXiv:1607.03028 (stable manifolds).
  - A. Pogan, K. Zumbrun, arXiv:1612.05676 = J. Differential Equations 264 (2018) 6752–6808, DOI 10.1016/j.jde.2018.01.049 (center manifolds, small-amplitude shocks).
  - No later work on the question.
- Match check: No paper constructs bounded decaying solutions outside the H¹-small class, in particular for 𝒢(x)=B(x,x).
- Link check:
  - https://arxiv.org/abs/2203.14862 — HTTP 200 — title as cited — Nazarov, Fedor; Zumbrun, Kevin.
  - Crossref 10.3934/krm.2022012 — 200 — same title — Kinet. Relat. Models 15:729.
  - https://arxiv.org/abs/1607.03028 — 200 — "Stable manifolds for a class of degenerate evolution equations and exponential decay of kinetic shocks" — Pogan, Alin; Zumbrun, Kevin.
  - https://arxiv.org/abs/1612.05676 — 200 — "Center manifolds for a class of degenerate evolution equations and existence of small amplitude kinetic shocks" — Pogan, Alin; Zumbrun, Kevin.
  - Crossref 10.1016/j.jde.2018.01.049 — 200 — same title (small-amplitude) — J. Differential Equations 264:6752-6808.
- Anticipation: not found. The project's Lipschitz- and C¹-version results are not in the literature:
  - non-differentiable bounded decaying solutions;
  - the dense G_δ singular set;
  - the closed-range characterization;
  - the W^{1,p} thresholds.
  No paper on (1.1) with Lipschitz 𝒢 was found, and Nazarov–Zumbrun has no citing works.
- Most recent confirmation of openness: the Nazarov–Zumbrun §5 quote above (2022); nothing later.
- Searches done (Dec 20-21, 2026):
  - OpenAlex citing works of Nazarov–Zumbrun (W4293193617): 0.
  - A second citation index: HTTP 429 (unavailable).
  - arXiv search: 'degenerate evolution equations Zumbrun', 5 (all ≤2022); 'Pogan Zumbrun', 8 (all ≤2022); 'backward uniqueness degenerate evolution', 2 (irrelevant).
  - Web search, 5 results: "degenerate evolution equation backward uniqueness OR analyticity steady Boltzmann shock profile Nazarov Zumbrun instantaneous smoothing 2026".

### N181 (P134-Q2): Backward uniqueness for (Ax)'=−x+𝒢(x) under the smoothness condition (1.2)
- Verdict: NO CHANGE
- Citations: Nazarov–Zumbrun (DOI 10.3934/krm.2022012, arXiv:2203.14862), §5: "A related very interesting open problem, moving toward construction of full heteroclinic orbits, is the question of backward uniqueness of solutions of (1.1), i.e., whether L^∞(0,+∞) solutions agreeing on t ≥ t′ > 0 must agree on t > 0." No later paper on this.
- Match check: No backward-uniqueness theorem for (1.1) under (1.2) has appeared.
- Link check: as N180 (arXiv:2203.14862 — HTTP 200; Crossref 10.3934/krm.2022012 — 200).
- Anticipation: not found. The project's results have no counterpart for (1.1):
  - time-analyticity with A-independent constants;
  - backward uniqueness for analytic and quasi-analytic (Denjoy–Carleman) 𝒢;
  - the small-data bilinear corollary.
  The searches found no backward-uniqueness literature for degenerate evolution equations of this form.
- Most recent confirmation of openness: the Nazarov–Zumbrun §5 quote above; nothing later.
- Searches done (Dec 20-21, 2026): as N180, plus arXiv 'backward uniqueness degenerate evolution Boltzmann': 0.

### N183 (P134-Q4): Existence of large-amplitude Boltzmann shock profiles (the "structure problem")
- Verdict: NO CHANGE
- Citations:
  - Small-amplitude theory: Caflisch–Nicolaenko (CMP 1982); Métivier–Zumbrun; Pogan–Zumbrun (DOI 10.1016/j.jde.2018.01.049).
  - D. Wynter, arXiv:2411.00971 (non-cutoff hard potentials).
  - R. Duan, Z. Li, Z. Zhang, arXiv:2608.23056 (binary mixture, small amplitude).
  - D. Albritton, J. Bedrossian, M. Novack, arXiv:2402.01581 (Landau equation, small amplitude).
  - M. Choe, M.-J. Kang, C. Kim, arXiv:2605.24392 (v2 Aug 2026): hydrodynamic limit toward Riemann solutions with shocks. Their profile lemma (Lemma 3.3) assumes small amplitude: "For small-amplitude shocks, one constructs a local invariant/center manifold around equilibrium".
  - New, not Boltzmann: R. Duan, R. Li, "Shock profiles for the Navier–Stokes–Fourier–Poisson system under the Boltzmann relation", arXiv:2609.36567 (Sept 2026), a fluid model.
- Match check: No existence result for profiles at every Mach number M>1; all results are small-amplitude.
- Link check:
  - https://arxiv.org/abs/2411.00971 — HTTP 200 — "Shock profiles for the non-cutoff Boltzmann equation with hard potentials" — Wynter, Dominic.
  - https://arxiv.org/abs/2608.23056 — 200 — "Shock profiles for the cutoff Boltzmann equation of a binary gas mixture" — Duan, Renjun; Li, Zongguang; Zhang, Zhu.
  - https://arxiv.org/abs/2402.01581 — 200 — "Kinetic shock profiles for the Landau equation" — Albritton, Dallas; Bedrossian, Jacob; Novack, Matthew.
  - https://arxiv.org/abs/2605.24392 — 200 — "Hydrodynamic Limit of the Boltzmann Equation toward Generic Riemann Solutions with Shocks" — Choe, Mingi; Kang, Moon-Jin; Kim, Chanwoo.
  - https://arxiv.org/abs/2609.36567 — 200 — "Shock profiles for the Navier–Stokes–Fourier–Poisson system under the Boltzmann relation" — Duan, Renjun; Li, Rui.
  - https://arxiv.org/abs/1612.05676 — 200 (as in N180).
  - An online open-problem database entry OP-00577 — HTTP 200 through the web fetcher (name withheld).
- Most recent confirmation of openness: the open-problem database entry OP-00577, imported from a curated list of open applied problems by S. Brunton, M. J. Colbrook, M. V. de Hoop, G. Stepaniants, A. Townsend, R. Ward (entry 378, 15 Oct 2026). It poses: "For every 𝓜 > 1, does there exist a nonnegative profile F(z,v) … such that F(z,·) → M_± … ? The jump between the end states need not be small."
- Searches done (Dec 20-21, 2026):
  - arXiv search: 'Boltzmann shock profiles', 32; 'Boltzmann shock large amplitude', 4; 'kinetic shock profiles', 178 (the 2026 hits are numerical or astrophysical); 'Boltzmann shock existence large Mach', 2; 'strong shock profile Boltzmann', 5.
  - Web search, 5 results: "existence of Boltzmann shock profiles arbitrary Mach number large amplitude hard spheres proof 2026".
  - Web fetcher on the open-problem database entry.
  - OpenAlex citing works of Nazarov–Zumbrun: 0.