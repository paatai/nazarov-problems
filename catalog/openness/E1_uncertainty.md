# Openness check E1 — uncertainty principles, exponential sums, Lebesgue constants, quasianalyticity

- Checked on 2026-12-06 by the openness-check subagent E1. All searches below are dated 2026-12-06. Hit counts are the totals reported by each API: OpenAlex `cites:` and search counts, arXiv `totalResults`, zbMATH `nr_total_results`. For WebSearch, the count is the number of results returned.
- Tools: OpenAlex API (citing works, title search, full-text search); arXiv API (search; PDFs and e-print sources downloaded and grepped); zbMATH Open API; WebSearch/WebFetch, which also covered MathOverflow; web-archive snapshots of the author's preprint page; small numerical checks with mpmath.
- WebSearch strings marked "(paraphrased)" come from an earlier part of this session; their exact wording was not preserved.
- Items marked "my remark" or "my check" are my own short derivations or computations, not results from the literature. They should be re-verified before use.
- Twins:
  - P005-Q2 duplicates P004-Q1 (one block).
  - P008 duplicates P006. P008 has no question ids of its own, so the three P006 blocks carry "/ P008".
  - P005-Q6 is "the same problem as P004-Q6" (catalogue entry of P005-Q6) and is grouped with it.
- Status counts (24 blocks, twins counted once):
  - SOLVED: 1 (P004-Q2).
  - PARTIALLY SOLVED: 2 (P004-Q1 / P005-Q2, P004-Q4).
  - STILL OPEN: 16 (P004-Q3, P004-Q5, P004-Q6 / P005-Q6, P005-Q1 in its corrected form (is π, the value for intervals, the worst case? the refutation of the literal π/2 form is a project observation, not a literature result; see the block), P005-Q3, P005-Q4, P005-Q5, P006-Q1 / P008, P006-Q2 / P008, P006-Q3 / P008, P007-Q1, P014-Q1, P014-Q2, P014-Q3, P014-Q4, P026-Q1 in its corrected form).
  - UNCLEAR: 5 (P022-Q1, P022-Q2, P022-Q3, P026-Q2, P026-Q3; all vague or underspecified).
  - Plus a note block for P017, which has no catalogued question.
- 2026-12-29: P005-Q5 is now solved by this project (the answer is yes); its literature status is unchanged (STILL OPEN), so the counts above, which are counts of the literature status, do not change. See the last line of its block.
- 2026-12-29: P005-Q4 is now solved by this project (β* = 1); its literature status is unchanged (STILL OPEN).
- 2026-12-29: P007-Q1 is now answered by this project (the answer is no); its literature status is unchanged (STILL OPEN), so the counts above do not change. See the last line of its block.

---

### P004-Q1 / P005-Q2: Zeros of exponential sums with bounded complex frequencies in discs of radius δl
- Statement: Is there an absolute δ > 0 such that for all n, l ∈ ℕ, all λ_1, …, λ_n ∈ ℂ with |λ_k| ≤ 1 and every nonzero p(z) = Σ_{k=1}^n c_k e^{iλ_k z}, every disc of radius δl contains at most l + n − 2 zeros of p (equivalently, up to the constant, at most (n−1) + r/δ zeros in any disc of radius r)? P005-Q2 is the same statement after rescaling to |λ̃_k| ≤ n − 1.
- Status: PARTIALLY SOLVED.
- Evidence:
  - The case l = 1 ("As far as I understand, this is unclear even for l = 1") was already settled by W. K. Hayman, "Differential inequalities and local valency", Pacific J. Math. 44 (1973) 117–137. His Theorem 7: an exponential polynomial of order n whose frequencies satisfy max|ω| = Δ "has at most n − 1 zeros in |z − z_0| < Δ^{−1} × max{0.025, 0.15n^{−1/2}}". So δ = 0.025 works for l = 1.
  - Large l: Tijdeman, Nederl. Akad. Wetensch. Proc. Ser. A 74 = Indag. Math. 33 (1971) 1–7, DOI 10.1016/S1385-7258(71)80003-3 (as quoted by Hayman): any disc of radius R contains at most 3(n−1) + 4RΔ zeros. With R = δl and Δ ≤ 1 this is ≤ l + n − 2 as soon as l ≥ (2n−1)/(1−4δ). So the problem holds for l ≥ Cn (my remark).
  - Spectra of bounded path length: A. Khovanskii and S. Yakovenko, "Generalized Rolle theorem in ℝⁿ and ℂ", J. Dynam. Control Systems 2 (1996) 103–123, DOI 10.1007/BF02259625, Theorem 2. In a bounded convex domain U, a quasipolynomial of degree d with spectrum Λ has at most d − 1 + (1/π)ℓ(Λ)·diam U zeros, where ℓ(Λ) is the length of the shortest polyline through Λ, and this is < d − 1 + 2(√#Λ + 1)·diam Λ·diam U. My remark on the consequences:
    - The problem holds with an absolute δ whenever ℓ(Λ) = O(1), e.g. real frequencies or frequencies on a curve of bounded length.
    - In general it holds with δ ≍ n^{−1/2}.
    - The method goes back to Voorhoeve's index, M. Voorhoeve, Math. Z. 151 (1976) 277–294, DOI 10.1007/BF01214940.
  - What remains open: 2 ≤ l < Cn when the frequencies are spread over the unit disc (ℓ(Λ) ≫ 1).
  - Re-check of 2026-12-20 (`catalog/recheck/F.md`): Tijdeman's Theorem 1, (2.2) (restated by M. Waldschmidt, Sém. Théorie des Nombres de Bordeaux 1970–71, exposé 4, Numdam STNB_1971____A4_0) gives, for all real s > 1 and t > 0, at most (1/log s){(n−1)log((st+s+t)/t) + (st+s+2t)RΔ + 1/s} zeros in a disc of radius R; with s = t large this is (1+ε)(n−1) + C(ε)RΔ, so the problem has a positive answer for l ≥ εn (the project's Theorem D is therefore Tijdeman's). Van der Poorten, Enseign. Math. 23 (1977), p. 28 (DOI 10.5169/seals-48918), reports Voorhoeve's δ = 1/8 for l = 1 and n ≥ 4. The open range is 2 ≤ l < εn.
- Most recent confirmation of openness: No paper restating Problem 1 was found. The Khovanskii–Yakovenko bound (1996, with the √n loss) is the latest general zero count found. None of its 36 OpenAlex citing works addresses this question. All titles were scanned, and "Rolle models in the real and complex world" (2024) and "Sharp zero estimates for trajectories of polynomial vector fields" (2026) were checked on arXiv.
- Best known results now: any disc of radius r contains at most this many zeros:
  - min{3(n−1) + 4r (Tijdeman), (n−1) + (2r/π)ℓ(Λ) (Khovanskii–Yakovenko)}, where the Khovanskii–Yakovenko term is < (n−1) + 8(√n + 1)r for |λ_k| ≤ 1;
  - n − 1 for r ≤ 0.025 (Hayman);
  - 4(n−1) + 7r (P005, Lemma 4.2).
- Searches done (all 2026-12-06):
  - arXiv:
    - abs:"exponential polynomial" AND abs:zeros AND abs:disc (2)
    - abs:"valent" AND abs:"exponential polynomials" (0)
    - abs:quasipolynomial AND abs:zeros AND abs:complex (9)
    - abs:"exponential sums" AND abs:"zeros" AND abs:"disk" (5)
    - ti:"Value distribution of exponential polynomials" (1)
    - ti:"Rolle models" (5)
    - ti:"Sharp zero estimates for trajectories" (1)
  - OpenAlex:
    - cites:W2032587018 (Khovanskii–Yakovenko 1996; 36)
    - search "On the oscillation of exponential polynomials Voorhoeve" (33)
    - search "Generalized Rolle theorem in R^n and C" (3918, noise after the first page)
    - fulltext.search "Chebyshev excess" (0)
  - zbMATH: au:Voorhoeve (35).
  - WebSearch:
    - "Voorhoeve "On the oscillation of exponential polynomials" Math. Z. 151 1976 number of zeros disc bound" (5)
    - "Khovanskii Yakovenko complex Rolle theorem quasipolynomial number of zeros convex domain perimeter frequencies path length bound" (5)
    - three queries on "exponential polynomial with |λ| ≤ 1 has at most n−1 zeros in a disc" (paraphrased, 5 each)
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=the coefficient 1 in front of n−1 must survive when the frequencies fill the disc (Khovanskii–Yakovenko lose ℓ(Λ) ≍ √n, Tijdeman loses a factor 3 in front of n−1);
  suggested angle=first test numerically whether frequencies on a √n × √n grid can force (n−1) + K zeros in a disc of radius O(1) with K unbounded (this would disprove the conjecture); otherwise combine Hayman's local-valency method (l = 1) with a covering argument over scales.
- 2026-12-22 (06:39 PT): literature status unchanged: PARTIALLY SOLVED. **Solved by this project** (sheet N125; hostile audit and blind reconstruction VALID, `targets/exponential-sum-zeros-2/AUDIT.md`): a sum of n exponentials with frequencies in a disc of radius Δ has at most (n−1) + CΔr zeros, counted with multiplicity, in every disc of radius r, C absolute (C = 3500 is admissible). So Problem 1 holds for all n, l with one absolute δ > 0; the form P005-Q2 (|z−z_j| ≥ γ(j−(n−1))/(n−1)) too; and the Chebyshev excess of Khovanskii and Yakovenko (1996, §3.4) stays bounded for bounded sets of frequencies and points. Open, and stronger than the problem: at most n−1 zeros in discs of radius εn (hypothesis (H), stable non-vanishing of the HCIZ integral). Corrections to the block above: the constant in Khovanskii–Yakovenko, Theorem 2, (1.10c), is (2/π)(√#Λ + 1), not 2(√#Λ + 1); Voorhoeve's δ = 1/8 is on p. 28, not p. 29, of van der Poorten's survey. Added: Voorhoeve (Math. Z. 151 (1976)): at most 2(n−1) + (4/π)r zeros.

### P004-Q2: Level sets of Cauchy integrals of measures: projections and capacity
- Statement: Let Q_y = {z : |C_μ(z)| > y}. (a) Is m_1(P_ϰ(Q_y)) ≤ A‖μ‖/y for every finite complex measure μ on ℂ, every y > 0 and every line ϰ (P_ϰ = orthogonal projection onto ϰ)? (b) Can the capacity of Q_y be estimated in terms of ‖μ‖/y?
- Status: SOLVED. (a) is negative. (b) is positive for analytic capacity and negative for logarithmic capacity.
- Evidence:
  - (a), negative, already before the question was asked: J. M. Marstrand, "The distribution of the logarithmic derivative of a polynomial", J. London Math. Soc. 38 (1963) 495–500. He constructed polynomials Q_N of degree N (so C_μ = Q_N′/Q_N with N unit masses and ‖μ‖ = N) for which the projection of {|Q_N′/Q_N| > P} onto the real axis has measure > cP^{−1}N(log N)^{1/2}(log log N)^{−1/2} (as quoted in Anderson–Eiderman, eq. (1.3)).
  - Sharp order: J. M. Anderson and V. Ya. Eiderman, "Cauchy transforms of point masses: the logarithmic derivative of polynomials", Ann. of Math. 163 (2006) 1057–1076, DOI 10.4007/annals.2006.163.1057.
    - Theorem 2.1: the 1-dimensional Hausdorff content of {|Σ_{k≤N} 1/(z − z_k)| > P} is < cP^{−1}N(log N)^{1/2}.
    - Theorem 2.2: for every N and P there are points (corners of the squares of a four-corner Cantor set) where the content is > cP^{−1}N(log N)^{1/2}. Moreover "there is a straight line L such that |Π| > cNP^{−1}(log N)^{1/2}, where Π is the projection".
    - So no absolute A exists in (a). For measures with N atoms the optimal factor is ≍ (log N)^{1/2}.
    - The section estimate 2eN/P goes back to Macintyre–Fuchs, J. London Math. Soc. 15 (1940) 162–168.
  - (b), analytic capacity:
    - X. Tolsa, "On the analytic capacity γ+", Indiana Univ. Math. J. 51 (2002) 317–344, Proposition 2.1 (p. 321), proves the weak-type bound γ+({C_*ν > λ}) ≤ C‖ν‖/λ for the maximal Cauchy transform of a finite positive measure. For complex measures: M. Melnikov, X. Tolsa, "Estimate of the Cauchy integral over Ahlfors regular curves", Oper. Theory Adv. Appl. 158 (2005) 159–176, inequality (13).
    - X. Tolsa, "Painlevé's problem and the semiadditivity of analytic capacity", Acta Math. 190 (2003) 105–149, proves γ ≈ γ+.
    - Since |C_μ| ≤ C_*μ wherever C_μ is defined, γ(Q_y) ≤ C‖μ‖/y (my remark).
    - Cartan-type estimates for other kernels: V. Ya. Eiderman, Sb. Math. 198:8 (2007) 1175–1220.
  - (b), logarithmic capacity: no estimate in terms of ‖μ‖/y alone exists (my remark). Take μ = (1/N)Σ δ_{ω_k} over the N-th roots of unity. Then C_μ(z) = z^{N−1}/(z^N − 1), and for small c > 0, Q_y contains the lemniscate {|z^N − 1| < c/y}. Its logarithmic capacity is (c/y)^{1/N}, which tends to 1 as N → ∞ with ‖μ‖ = 1 and y fixed.
- Most recent confirmation of openness: not applicable (solved). OpenAlex lists 1 citing work of P004, unrelated to Problem 2.
- Best known results now:
  - For measures with N atoms, the projections and the Hausdorff content of Q_y are ≍ (‖μ‖/y)(log N)^{1/2} in the worst case (Anderson–Eiderman 2006, upper and lower bounds).
  - Analytic capacity: γ(Q_y) ≤ C‖μ‖/y.
- Searches done (all 2026-12-06):
  - OpenAlex cites:W1992191271 (P004; 1).
  - WebSearch "Cauchy transform level set projection length logarithmic derivative polynomial" (5, paraphrased).
  - WebSearch "analytic capacity of the set where the Cauchy integral is large weak type" (5, paraphrased).
  - Full text of Anderson–Eiderman 2006 read.
- Attack assessment: precision=semi ((a) precise, (b) vague); tractability in a 2-day intense effort=not applicable (solved); key difficulty=none left for the stated questions; the remaining vague issue is which capacity belongs in a complex Turán lemma;
  suggested angle=none.

### P004-Q3: Kislyakov-type conjecture: Λ(p)-sets versus uniform log-integrability
- Statement: For 2 < p < ∞ and ε > 0, the conjecture has two parts:
  - (i) every Λ(p)-set Λ ⊂ ℤ satisfies sup{∫_𝕋 log^{(p−2−ε)/2}(1 + 1/|f|) dμ : ‖f‖_2 = 1, spec f ⊂ Λ} < ∞;
  - (ii) uniform log^{(p−2)/2}-integrability implies the Λ(p−ε) property.
  The weakest open form singled out by the author is any implication at all between "Λ(p)" and "uniform log^q-integrability".
- Status: STILL OPEN.
- Evidence:
  - Only special classes are known. Nazarov's unpublished 1995 preprint, "Summability of large powers of logarithm of classic lacunary series and its simplest consequences" (on the author's preprint page), Theorem 2:
    - if R(Λ) < ∞ and the difference set DΛ is a Λ(p)-set, then C(E) ≤ exp{B/μ(E)^{4/p+ε}}, hence f has uniform log^{p/4−ε}-integrability;
    - the author adds that the power −4/p−ε "cannot be replaced by −1/(2p−1)+ε".
  - A refereed proof of that theorem is Theorem 4.3 and Appendix A (arXiv v3 numbering) of A. Sartori, "Asymptotic nodal length and log-integrability of toral eigenfunctions", Comm. Math. Phys. (2023), arXiv:2101.06985, DOI 10.1007/s00220-023-04752-3. The hypothesis is on DΛ, not on Λ, and the exponent p/4 is far from (p−2)/2.
  - Mikheev's theorem (1975) gives only finiteness of C(E, Λ) for each E when Λ is a Λ(p)-set (p > 2), with no uniformity.
- Most recent confirmation of openness: No paper restating the conjecture was found. Sartori 2023 (Theorem 4.3) still needs the difference-set hypothesis, which indicates that no implication from the Λ(p) property alone was available.
- Best known results now:
  - R(Λ) < ∞ and DΛ ∈ Λ(p) imply uniform log^{p/4−ε}-integrability.
  - Zygmund spectra, a special Λ(4) class: log^{1/2−ε} (P005).
  - General Λ(p)-sets: qualitative results only.
- Searches done (all 2026-12-06):
  - WebSearch "Kislyakov conjecture Lambda(p) sets log-integrability uniqueness sets of positive measure" (5, paraphrased).
  - WebSearch "Lambda(p) set logarithm integrable union of two lacunary sequences" (5).
  - OpenAlex fulltext.search "S_p-system" (1, irrelevant); fulltext.search "Mikheev's theorem" (1, irrelevant).
  - arXiv abs:"Lambda(p)" AND abs:"positive measure" (0); abs:"log-integrability" (21; Sartori is the relevant hit).
- Attack assessment: precision=semi (several variants); tractability in a 2-day intense effort=low; key difficulty=no known mechanism turns an L^p–L² inequality into uniform lower bounds for |f| on arbitrary sets of positive measure;
  suggested angle=look for a counterexample to (ii) among random sets where a Turán-type argument gives uniform log-integrability but the Λ(p) constant blows up.
- 2026-12-22 (07:22 PT): **this project: the conjecture is false as printed for every p > 4, while part (i) is open for every pair of exponents** (sheet N127; `targets/lambda-p-direction-two/AUDIT.md`; hostile audit and blind reconstruction VALID). Part (ii) fails: one Λ(4)-set has uniform log^s-integrability for every s > 0 and is not a Λ(q)-set for any q > 4, so uniform log^{(p−2)/2}-integrability does not imply Λ(p−ε) if ε < p − 4. Still open: part (i), that is, Λ(p) ⇒ uniform log^{(q−2)/2}-integrability for 2 < q < p; and uniform log^{(p−2)/2}-integrability ⇒ Λ(q) for 2 < q ≤ 4, q < p. The literature status is unchanged (STILL OPEN).
- 2026-12-29 (project result, `targets/sidon-spectra-uniform/AUDIT.md`): status word unchanged. For all Λ with a bounded Sidon constant C(E, Λ) is bounded by a function of μ(E), uniformly in Λ; no rate, so no implication of the conjecture is decided, and K_q(Λ) < ∞ is not known for Sidon sets (unless R(Λ) < ∞ and q < 3). Literature: M. Lewko, Hexagon 2612.10057 (28 December 2026, unrefereed, abstract read) announces a Λ(2)-set that is not a Λ(p)-set for any p > 2; line added to item (2) of the sheet N127.

### P004-Q4: Havin's question: log-integrability for Zygmund-lacunary spectra
- Statement: If R(Λ) = sup_{r≠0} #{(λ, λ′) ∈ Λ² : λ − λ′ = r} < ∞ and f ∈ L²(𝕋) ∖ {0} has spec f ⊂ Λ, is log|f| ∈ L¹(𝕋)?
- Status: PARTIALLY SOLVED.
- Evidence:
  - Hadamard-lacunary spectra: Nazarov's 1995 preprint (see P004-Q3) proves C(E) ≤ exp{B log^{10}(2/μ(E))} for "classic lacunary series" and deduces that every power of log(1 + 1/|f|) is integrable.
    - Verbatim: "it was conjectured that any (arbitrarily large) power of log|f| is integrable … The following modification of theorem 1 allows to prove this conjecture".
    - Also: "The power 10 isn't, of course, the best possible one, but it cannot be replaced by any number less than 2 even for arcs E".
  - Spectra with R(Λ) < ∞ and DΛ ∈ Λ(p), p > 4: uniform log^{p/4−ε}-integrability (same preprint, Theorem 2; reproved in Sartori, CMP 2023, Theorem 4.3). Since p/4 > 1, log|f| ∈ L¹, so Havin's question has a positive answer for this class.
  - General Zygmund spectra: only log^{1/2−ε} is known (P005, Corollary IV).
- Most recent confirmation of openness: Sartori, arXiv:2101.06985 (CMP 2023), proves log-integrability only under the extra hypothesis on DΛ (Theorem 4.3). No paper proving log|f| ∈ L¹ for all Zygmund spectra was found.
- Best known results now:
  - For general R(Λ) < ∞, ∫ log^{1/2−ε}(1 + 1/|f|) < ∞, via C(E) ≤ exp{B/μ(E)^{2+ε}}. Log-integrability would need C(E) ≤ exp{B/μ(E)^β} with β < 1.
  - Mandelbrojt-type examples show that C(E) cannot be better than exp{B/μ(E)^{1−ε}} on arcs, which does not rule log-integrability out.
- Searches done (all 2026-12-06):
  - arXiv abs:"log-integrability" (21); abs:lacunary AND abs:Zygmund AND abs:uniqueness (0).
  - OpenAlex fulltext.search "Zygmund lacunary" (19); fulltext.search "Havin's question" (2, unrelated); search on the title of P005 (14012, noise; first page scanned).
  - WebSearch "Havin question logarithm integrable lacunary Fourier series Zygmund condition Nazarov" (5, paraphrased).
  - The author's preprint page (web-archive snapshot) and the source of the 1995 preprint were read.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the known method gives exponent β = 2+ε in C(E) ≤ exp(B/μ(E)^β), while log-integrability needs β < 1;
  suggested angle=exploit Zygmund's condition through |f|² − ‖f‖²₂ (spectrum in DΛ with bounded multiplicity), as in the preprint, aiming first at β < 2 (P005-Q4).
- 2026-12-22: status unchanged. For Hadamard gaps the power 10 in C(E) ≤ exp{B log^{10}(2/μ(E))} can be replaced by 2, for every measurable E and with a constant that depends only on the ratio of the gaps; for the spectrum {2^k} the power 2 is optimal, even for arcs (this project: `targets/hadamard-log-power/AUDIT.md`; `paper/rademacher-fourier-exponent-two`, version 2.0, Theorem 3; sheet N080). Hence ∫|log|f||^p ≤ (Cp)^{2p} for ‖f‖_2 = 1 and p ≥ 1.
- 2026-12-29 (15:27 PT): status unchanged. Credit (sheet N128), a uniform theorem on large values: B. S. Tsirelson, Teor. Verojatnost. i Primenen. 20:3 (1975), 664–667 (English: Theory Probab. Appl. 20:3 (1975), 652–655, DOI 10.1137/1120074; abstract read): for Hadamard gaps, also with real frequencies, and a set A of positive measure there are α > 0 and one function F with ∫e^{αF} < ∞ such that |f| ≤ F a.e. for all f with this spectrum and |f| ≤ 1 a.e. on A. It says nothing on small values of f.
- 2026-12-29 (21:41 PT): status unchanged (PARTIALLY SOLVED in the literature). By the answer to P005-Q4 (sheet N133) the powers in Havin's question are settled: φ(x) = log^s(1+x) is allowed if and only if s < 1. The exact range of φ stays open.

### P004-Q5: Sharp constant in Turán's lemma
- Statement: Determine the optimal absolute constant A (at least lim sup_{n→∞} of the optimal A_n) in sup_I|p| ≤ (A|I|/|J|)^{n−1} sup_J|p| for p(t) = Σ_{k=1}^n c_k e^{iλ_k t}, λ_k ∈ ℝ, and intervals J ⊂ I (and for measurable E ⊂ I in place of J). Is A = 4, the Remez–Chebyshev value for algebraic polynomials, enough?
- Status: STILL OPEN.
- Evidence:
  - Upper bounds:
    - Turán's interval constant is 4e.
    - The first inequality in P005, eq. (1.2), is |S_0| ≤ n{2e(m+n−1)/n}^{n−1} max_{m<k≤m+n}|S_k|. Applied with step |J|/n it gives sup_I|p| ≤ n{2e(|I|/|J| + 1)}^{n−1} sup_J|p| (my remark), i.e. A ≤ 2e(1 + o(1)) when n → ∞ and |I|/|J| → ∞.
    - Measurable sets: 316 (P005, Theorem 1.5). Integer frequencies on 𝕋: 16e/π (P005, Theorem 1.4; P017).
  - Lower bound: exponential sums with frequencies kε (ε → 0) converge to algebraic polynomials of degree n − 1, and T_{n−1}(2|I|/|J| − 1) ≈ ½(4|I|/|J|)^{n−1}, so A ≥ 4.
  - O. Friedland, "A Disk-Growth Remez Principle and a Modular Proof of the Measurable Turán–Nazarov Inequality", arXiv:2606.24823 (2026), reproves the measurable inequality with the sharp exponent m − 1. He states: "No sharpness is claimed for the absolute constant in the algebraic base."
- Most recent confirmation of openness: Friedland, arXiv:2606.24823 (2026), quoted above.
- Best known results now:
  - Intervals: 4 ≤ A_∞ ≤ 2e asymptotically, and A ≤ 4e for all n.
  - Measurable E: A ≤ 316.
  - 𝕋 with integer frequencies: 16e/π.
- Searches done (all 2026-12-06):
  - arXiv:
    - abs:"Turan" AND abs:"lemma" AND abs:"exponential" (1)
    - abs:"Turan-Nazarov" (1)
    - abs:"Turan lemma" (0)
    - abs:"Turan's lemma" (0)
    - all:"Turan" AND all:"exponential sums" AND all:"sharp" (1)
    - abs:Turan AND abs:lemma AND abs:polynomials (2)
  - OpenAlex:
    - fulltext.search "Turan's lemma" (96)
    - title_and_abstract.search "Turan lemma sharp constant" (9)
    - title.search "Turan lemma complete version" (1)
    - cites:W2115704532 (P017; 20)
  - WebSearch "sharp constant Turan lemma exponential sums 4e" (5, paraphrased); "Turan-Nazarov inequality optimal constant" (5, paraphrased).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium for the asymptotic interval constant (low for measurable sets); key difficulty=the power-sum method falls short of the Chebyshev extremal (2e against 4), and complex exponentials lack the Chebyshev-system structure behind Remez's proof;
  suggested angle=numerically maximise sup_I|p|/sup_J|p| over frequencies and coefficients for small n to see whether exponential sums can beat T_{n−1}; if they cannot, try a proof via Langer's lemma (real zero counts) and interpolation at the zeros.
- **Update 2026-12-22 (01:41 PT):** for ratios r = |I|/|J| ≤ 2 the best exponent found in print is that of L. Lorch and D. Russell (Varna 1987; Sofia 1988, 297–304), Corollary 2.1: sup_I|p| ≤ Cn·e^(3.3n√(r−1))·sup_J|p|. Halász (1983), Theorem 1, has 30n²·e^(6n√(r−1)). This says nothing about A_∞. Status unchanged: STILL OPEN.
- 2026-12-29 (project result, `targets/turan-exact-l2/AUDIT.md`): status word unchanged, STILL OPEN (measurable sets); the question for two intervals is answered, sup_n A_n = lim_n A_n = 4, and (∗) holds for intervals E = J with A = 4 for every n and for complex frequencies (hostile audit VALID WITH FIXES, all carried out; blind reconstruction VALID). Main step: the exact inequality |p(0)|² ≤ κ_n(a,b)∫_a^b|p|², 0 ≤ a < b, Im λ_j ≤ 0, with the constant κ_n of the polynomials of degree n − 1. The line "Best known results now, intervals: 4 ≤ A_∞ ≤ 2e" is superseded. Measurable sets: A_2^meas = 2; for n ≥ 3 open (4 ≤ liminf A_n^meas, A_n^meas ≤ 316). Also open: A_n for fixed n ≥ 4 (for example 3.17 < A_4 < 3.31). The L² inequality answers questions in print: Halász 1983 (p. 259), Denisov 2016 (after Lemma 3.2), Erdélyi 2017 (Section 1), Zhang arXiv:2607.10501v2 (Section 1.2.4). Literature searches of 2026-12-29 (`audit_hostile_A.md`, Section 7.5): no earlier proof found for real frequencies or complex exponents; for real exponents the L² inequality is a case of a known comparison theorem (Erdélyi, Adv. Math. 208 (2007), Lemma 3.4; Smith 1978, Pinkus), and for N = n the exact power-sum inequality is classical (Makai 1958, Dancs 1958, de Bruijn 1960). Paper `paper/turan-exact-l2` (paper final, passed two independent paper audits).
- 2026-12-29 (21:48 PT; project result, sheet N129; `targets/turan-measurable-sharp/`, reports `audit_hostile_P.md`, `blind_reconstruction_P.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md`, all VALID): status word unchanged, STILL OPEN; for measurable sets and general real frequencies the constant is open for n ≥ 3. New: (1) if the n frequencies lie in an arithmetic progression with n terms, then sup_I|p| ≤ ½(4|I|/|E|)^(n−1) sup_E|p| for all measurable E ⊂ I with |E| > 0, and ½·4^(n−1) is best possible for every n, already for intervals E; so for these frequencies the best constant is 4·2^(−1/(n−1)). (2) For all real frequencies and small relative measure the constant is 4 in the limit: ((4 + η)|I|/|E|)^(n−1) for |E| ≤ δ₀(η)|I|, for all n. Literature on one full period of the circle: V. V. Andrievskii, J. Approx. Theory 116 (2002); M. I. Ganzburg, J. Approx. Theory 164 (2012); S. Tikhonov, P. Yuditskii, Constr. Approx. 52 (2020), Theorem 1.2 (sharp). Open: is sup_n A_n^meas = 4?
- 2026-12-29 (22:20 PT; project result, sheet N129, `targets/turan-measurable-sharp/AUDIT.md`): status word unchanged, STILL OPEN (measurable sets, general sums with n ≥ 3 terms). If the real frequencies belong to an arithmetic progression with n terms, n ≥ 2, then sup_I|p| ≤ ½(4|I|/|E|)^{n−1} sup_E|p| for all measurable E ⊂ I and all lengths |I|, and ½·4^{n−1} is best possible for every such n (hostile audit VALID, blind reconstruction PROVED). For products of N factors a_k + b_ke^{ih_kt} with arbitrary real h_k, sup_I|p| ≤ (4|I|/|E|)^N sup_E|p|, and 4 is best possible (hostile audit VALID; blind reconstruction PROVED). For arbitrary real frequencies the constant is 4 + o(1) as |E|/|I| → 0, uniformly in n (hostile audit VALID WITH FIXES, one step repaired; blind reconstruction PROVED; no paper yet). Literature for one period (circle): V. V. Andrievskii 2002, M. I. Ganzburg 2012, S. Tikhonov and P. Yuditskii 2020 (exact). Paper: `paper/turan-measurable-progressions`, version 1.1 (draft, paper audit pending).
- 2026-12-29 (23:46 PT): status unchanged (STILL OPEN). Literature added (sheet N129): M. I. Ganzburg, Constr. Approx. 17 (2001), 275–306, DOI 10.1007/s003650010020, Theorem 3.4: half a period, value at an end point, sharp for measurable sets. The paper `paper/turan-measurable-progressions` is final (version 1.2, two independent paper audits).
- 2026-12-30 (00:17 PT; project results, sheet N129; `targets/turan-measurable-all-ratios/AUDIT.md`, `targets/turan-measurable-sharp/blind_reconstruction_O1.md`): status word unchanged, STILL OPEN (whether 4 is the right constant for measurable sets and all real frequencies). New: (1) for all real frequencies and all measurable E ⊂ I with |E| > 0, sup_I|p| ≤ (21|I|/|E|)^(n−1) sup_E|p|, also with the geometric mean of |p| over E (hostile audit VALID; blind reconstruction with 200 in place of 21); Nazarov 1993 has 316, Friedland 2026 the geometric mean with an unspecified constant. (2) If neighbouring frequencies differ by at most 2.19/|I|, then sup_I|p| ≤ n(4|I|/|E|)^(n−1) sup_E|p|, with the exact rate of growth for every ratio |I|/|E|; for symmetric lists without the factor n and with differences up to π/|I| (hostile audit VALID, blind reconstruction PROVED). (3) The exact constants for arithmetic progressions (Theorem 10.1 of `paper/turan-measurable-progressions`) are now verified by a blind reconstruction. Open for lim sup A_n^meas = 4: lists in which the differences larger than 2.19/|I| have a total length of at least εn/|I|. Literature opened: Friedland, arXiv:2606.24823, Theorem 1.2.

### P004-Q6 / P005-Q6: One-sided uncertainty principle for decay in distribution
- Statement: Suppose f and f̂ are both small only on ℝ_−, in the sense of decreasing majorants in distribution there: e.g. decay like e^{−Bx^p} and e^{−B′x^{p′}} with B^{1/p}B′^{1/p′} large, or tails Φ, Ψ with liminf_{a,b→∞} e^{Cab}(∫_a^∞Φ² + ∫_b^∞Ψ²) = 0. Must f ≡ 0?
- Status: STILL OPEN.
- Evidence:
  - Pointwise one-sided Morgan-type theorems are known: Morgan (1934); A. Bonami and B. Demange, "A survey on uncertainty principles related to quadratic forms", Collect. Math. 2006 (extra volume) 1–36; B. Demange, "Uncertainty principles associated to non-degenerate quadratic forms", Mém. Soc. Math. Fr. 119 (2009).
  - Demange still writes "we do not know examples of solutions for ab = sin(π/p)" (the critical case of the pointwise one-sided theorem).
  - In the distributional setting only the qualitative statement of P005 §2.5 is known: μ(supp f ∩ ℝ_−) < ∞ and μ(spec f ∩ ℝ_−) < ∞ imply f ≡ 0. No quantitative one-sided result for decay in distribution was found.
- Most recent confirmation of openness: No paper stating the problem was found. The recent Morgan-type papers found are pointwise, discrete or dynamical versions, not decay in distribution: arXiv:2611.17073, arXiv:2605.03679 and arXiv:2601.16279 (2026), and arXiv:2502.02255 (2025).
- Best known results now:
  - Pointwise: one-sided Morgan theorems with the constant b_2(p), away from the critical case.
  - In distribution: only the finite-measure one-sided Amrein–Berthier theorem (P005 §2.5).
- Searches done (all 2026-12-06):
  - arXiv abs:"one-sided" AND abs:"uncertainty principle" (3); abs:"decreasing rearrangement" AND abs:"Fourier" (7); abs:"Morgan" AND abs:"uncertainty principle" (8).
  - WebSearch "one-sided Morgan theorem uncertainty principle decay in distribution rearrangement" (5, paraphrased).
- Attack assessment: precision=semi; tractability in a 2-day intense effort=low; key difficulty=smallness in distribution on a half-line gives no analyticity in a half-plane, so Phragmén–Lindelöf arguments do not apply;
  suggested angle=first try the order-level statement (1/p + 1/q < 1) by combining the one-sided Amrein–Berthier argument (P005 §2.5) with the semi-one-sided Theorem 2.4.
- **Update 2026-12-22 (04:22 PT), progress of this project:** in the form with e^{Cab}, if one of the two conditions is replaced by a condition on the L² tail (of f over (−∞,−a), or of f̂ over (−∞,−b)), the statement holds for every C > 4π² and fails for every C < 4π²; with both conditions in distribution every admissible C is at least 4π² (verified; new as far as we can tell; `targets/distributional-uncertainty-2/AUDIT.md`, sheet N130). Literature: B. Malman, "Spectral clumping for functions and distributions decreasing rapidly on a half-line" (arXiv:2310.20188; accepted by Amer. J. Math., 2026) has one-sided decay of f only and all scales. Further searches (7 web searches, arXiv listings for the uncertainty principle with half-line, one-sided, finite measure, annihilating pairs, logarithmic integral) found nothing on L² tails over two half-lines. Status unchanged: STILL OPEN.
- 2026-12-29 (project result, `targets/sidon-spectra-uniform/AUDIT.md`): status word unchanged, STILL OPEN; the one-sided questions are not affected. For majorants in distribution on the whole line (P005, Corollary 2.3) the constants 66 and 33 can be replaced by 8 log 2+δ and 4 log 2, with a constant A_δ^{−1} in place of 1/130; see P005-Q1. Paper: `paper/abn-constant`, version 2.0, Section 6 (paper final).
- 2026-12-29 (18:04 PT): status unchanged (STILL OPEN). By the answer to P005-Q5 (sheet N134, `targets/semi-one-sided-7/AUDIT.md`) the factor e^{97ab log ab} of P005, Theorem 2.4, can be replaced by e^{Cab} with an absolute constant C. So the form with e^{Cab}, and the Morgan-type form if B^{1/p}B′^{1/p′} is larger than an absolute constant, are true when Φ majorizes |f| in distribution on all of ℝ; only the case in which both conditions are on half-lines is open.
- 2026-12-29 (23:29 PT): literature status unchanged (STILL OPEN; searches of the same day found no quantitative theorem for two half-lines). **Progress of this project** (hostile audit VALID, blind reconstruction PROVED at level 1; sheet N130, `targets/one-sided-distribution-4/AUDIT.md`): a uniqueness theorem with both conditions in distribution and only on ℝ_−, without a hypothesis on the exceptional sets: if f ≢ 0, then (1+A(M))(1+B(M)) ≥ c log M for large M, where A(M), B(M) are the smallest measures of sets in ℝ_− outside of which f, f̂ have L² norm at most e^{−M} there. So majorants exp(−e^{εt^p}), exp(−e^{εt^q}) with 1/p+1/q < 1 are impossible. Open: the forms (a) e^{Cab}, (b) Morgan's rates e^{−Bx^p}, (c) the weakest form with 1/p+1/q < 1.
- 2026-12-30 (01:17 PT): literature status unchanged (STILL OPEN; further searches on 30 December found no quantitative theorem for two half-lines). **Progress of this project** (hostile audit VALID, blind reconstruction PROVED at level 1; sheet N130, `targets/one-sided-distribution-4B/AUDIT.md`): the rate of the theorem of 29 December is better. If f ≢ 0, then (1+A(M))(1+B(M)) ≥ c log² M for large M (before: c log M). So the majorants exp(−e^{εt^p}), exp(−e^{εt^q}) are impossible for 1/p+1/q < 2 (before: < 1), and question (a) is true with exp(exp(C√(ab))) in place of e^{Cab}. Open: (a) with e^{Cab}; (b) Morgan's rates, for every p and every constant; (c) every pair with 1/p+1/q < 1. No lower bound by a power of M is known, and no example shows that log² M is sharp.

### P005-Q1: Sharp exponent in the Amrein–Berthier–Nazarov inequality (π/2 conjecture)
- Statement: Is C(E, Σ) ≤ A_δ e^{(π/2+δ)|E||Σ|} for all E, Σ ⊂ ℝ of finite measure? Here C(E, Σ) is the best constant in ‖f‖²_2 ≤ C(∫_{ℝ∖E}|f|² + ∫_{ℝ∖Σ}|f̂|²) and f̂(λ) = ∫ f(x)e^{−2πiλx}dx.
- Status: STILL OPEN in the corrected form (is the exponent π — the value for intervals — the worst case?). The literal π/2 conjecture is refuted by combining classical prolate-spheroidal asymptotics (Fuchs 1964, Slepian 1965) with the two-projection formula; this refutation is our own observation (not found in the literature) and is project progress in targets/abn-constant (verified; paper final: paper/abn-constant).
- Evidence:
  - For two orthogonal projections P_E and P_Σ, the best constant is C = 1/(1 − ‖P_ΣP_E‖) = 1/(1 − √λ_0), where λ_0 is the top eigenvalue of the time–frequency limiting operator (standard two-projection fact).
  - For E = [−a, a] and Σ = [−b, b], λ_0 = λ_0(c) with c = 2πab = (π/2)|E||Σ|, and 1 − λ_0(c) ~ 4√π c^{1/2}e^{−2c}. Sources: W. H. J. Fuchs, J. Math. Anal. Appl. 9 (1964) 317–330, DOI 10.1016/0022-247X(64)90017-4; D. Slepian, J. Math. and Phys. 44 (1965) 99–140, DOI 10.1002/sapm196544199; non-asymptotic bounds in A. Bonami, P. Jaming and A. Karoui, J. Math. Phys. 62 (2021) 033511, DOI 10.1063/1.5140496.
  - Hence C(E, Σ) ~ e^{π|E||Σ|}/(π√(2|E||Σ|)): the exponent constant for intervals is π, not π/2. The Gaussian argument in P005 only gives the lower bound π/2.
  - My check (mpmath, Gauss–Legendre discretisation of the sinc kernel) for a = b = 1.5 (|E||Σ| = 9):
    - 1 − λ_0 = 1.356·10^{−11}, against the asymptotic value 1.401·10^{−11};
    - log C/(|E||Σ|) = 2.857, compared with π/2 = 1.571.
  - Upper bound: P005 Theorem 2.2 states the exponent 66. Its proof gives w = inf_{0<α<1}(2/α)log(16e/(π(1−α))) ≈ 10.59, attained at α ≈ 0.81 (my evaluation).
- Most recent confirmation of openness (corrected version): Recent papers still quote Nazarov's inequality only in the form Ce^{C′|S||Σ|} with unspecified constants:
  - W. Gan and Y. Yang, "Uncertainty principle on 𝕋^m × ℝ^n", arXiv:2611.11361 (2026): "how to control the size of the constant governing the inequality is more important" (§1 of v1, 8 Nov 2026; v2 of 7 Dec 2026 drops the sentence and says "Nazarov in one dimension and Jaming in higher dimensions gave quantitative estimates in terms of the size or geometry of the sets"; re-check of 2026-12-20, `catalog/recheck/F.md`);
  - P. Jaming, "Nazarov's uncertainty principles in higher dimension", J. Approx. Theory 149 (2007) 30–41, arXiv:math/0612367.
  - No sharp exponent for general sets was found anywhere.
- Best known results now:
  - Intervals: C ~ e^{π|E||Σ|}/(π√(2|E||Σ|)).
  - General sets: C ≤ Ae^{w|E||Σ|} with w ≈ 10.59 from the proof of P005 Theorem 2.2 (66 as stated).
- Searches done (all 2026-12-06):
  - arXiv:
    - abs:"annihilating pair" (22)
    - abs:"Amrein-Berthier" (10)
    - abs:Nazarov AND abs:"uncertainty principle" (12)
    - abs:"prolate" AND abs:"annihilating" (8)
    - abs:"strong annihilating" (12)
    - ti:"Nazarov" AND ti:"uncertainty principles" (1)
  - OpenAlex fulltext.search "Nazarov's inequality" (200); fulltext.search "Nazarov's theorem" (34); record lookups for Fuchs 1964, Slepian 1965 and Bonami–Jaming–Karoui 2021 (1 each).
  - WebSearch "sharp constant Nazarov uncertainty principle annihilating pair exponent optimal" (5, paraphrased).
- Attack assessment: precision=precise (after the correction π/2 → π); tractability in a 2-day intense effort=low; key difficulty=no rearrangement inequality is known showing that intervals maximise ‖P_ΣP_E‖ among sets of given measures;
  suggested angle=test numerically whether unions of intervals can beat a single pair of intervals (the corrected conjecture could fail as well), then attack the case where E is an interval and Σ is arbitrary.
- 2026-12-22, 07:03 PT (project result, `targets/distributional-uncertainty-3/AUDIT.md`): status word unchanged, STILL OPEN in the corrected form (is the exponent π right for all sets of finite measure?); the printed value π/2 is false (classical asymptotics for two intervals, see above). If one set is an interval, the exponent is π (`targets/abn-constant/AUDIT.md`; exactly, in the unrefereed preprint arXiv:2607.19192 of Abreu and Speckbacher). New, verified (hostile audit and blind reconstruction VALID; new as far as we can tell): if Σ is contained in at most q intervals of length ≤ b with mutual distances ≥ K(q,η)b, then C(E,Σ) ≤ C(q,η)e^{(π+η)b|E|} for every E of finite measure; if Σ is contained in at most q intervals of length ≤ b at arbitrary positions, E can be replaced by a union of at most Q₀(q,η,κ) intervals of total length ≤ |E|/(1−κ) at the cost of a factor Ce^{ηb|E|}. Open: two general sets (π ≤ κ* < 10.6), already Σ = two intervals at a distance comparable to their lengths. Credits added to the sheet: O. Kovrijkine, Proc. Amer. Math. Soc. 129 (2001), 3037–3047, Theorem 2; Donoho–Stark 1989, Theorem 10; M. Saucedo, S. Tikhonov, arXiv:2603.21950 (2026).
- 2026-12-29 (project result, `targets/sidon-spectra-uniform/AUDIT.md`): status word unchanged, STILL OPEN in the corrected form. For all sets of finite measure C(E, Σ) ≤ A_δ e^{(8 log 2+δ)|E||Σ|}, so π ≤ κ* ≤ 8 log 2 = 5.545 (before: 10.6); hostile audit and blind reconstruction VALID; new as far as we can tell. Tool: S. Akhtari, J. D. Vaaler, Int. J. Number Theory 15 (2019), Theorem 1.1. The same constants, 8 log 2+δ and 4 log 2, replace 66 and 33 in P005, Corollary 2.3. Paper: `paper/abn-constant`, version 2.0, Section 6 (paper final).
- 2026-12-29 (22:55 PT; project result, sheet N131; `targets/abn-exponent-2/AUDIT.md`): status word unchanged, STILL OPEN. If one of the two sets is a union of two intervals of equal length, at any distance, and the other one is an arbitrary set of finite positive measure, then ‖P_ΣP_E‖ ≤ ‖P_IP_J‖ for intervals with |J| = |E|, |I| = |Σ|; so C(E,Σ) ≤ C(J,I), and the exponent π is right for these pairs. New as far as we can tell; for one interval in place of two this is Theorem 1.1 of Abreu and Speckbacher (arXiv:2607.19192), with a different proof. The bounds π ≤ κ* ≤ 8 log 2 for two general sets do not change. Open already: two intervals of different lengths, or three intervals, at distances comparable to their lengths, against an arbitrary set.
- 2026-12-30 (02:02 PT; project result, sheet N131; `targets/abn-exponent-3/AUDIT.md`): status word unchanged, STILL OPEN. For every η > 0 the exponent π+η is right for every measurable E of finite measure if Σ is the union of one interval, or of two intervals of equal length, and of boundedly many intervals at arbitrary positions that are short enough, depending on η and on their number: C(E,Σ) ≤ C(q,η)·exp((π+η)b|E|) if Σ lies in an interval of length b and q intervals of length at most ρ(q,η)b (factor 2 in the exponent for two intervals of length b). For sets with boundedly many components the best exponent is attained by fixed shapes. New as far as we can tell. The bounds π ≤ κ* ≤ 8 log 2 for two general sets do not change. Missing for κ* = π: the bound κ(E,Σ) ≤ π|E||Σ| for two general finite unions of intervals (a pointwise bound of Phragmén–Lindelöf type would suffice; it is proved if one of the two sets is an interval), and then uniformity in the number of components.

### P005-Q3: Quantitative Zygmund theorem for a union of two Zygmund spectra
- Statement: If Λ = Λ_1 ∪ Λ_2 with R(Λ_1), R(Λ_2) ≤ R, is there F_R : (0, 1] → (0, ∞) with ‖f‖²_{L²(𝕋)} ≤ F_R(μ(E))∫_E|f|² for all E ⊂ 𝕋 with μ(E) > 0 and all f with spec f ⊂ Λ?
- Status: STILL OPEN.
- Evidence:
  - Λ_1 ∪ Λ_2 is a Λ(4)-set, so Mikheev's theorem gives C(E, Λ) < ∞ for each E, with no uniformity in E or Λ.
  - The union need not satisfy R(Λ) < ∞ (for Λ_2 = Λ_1 + 1 the difference 1 occurs infinitely often; my remark). So P005 Theorem 3.6, the 1995 preprint and Sartori's Theorem 4.3, which all assume R(Λ) < ∞, do not apply.
  - No later work was found.
- Most recent confirmation of openness: none found. The latest related result (Sartori, CMP 2023, Theorem 4.3) again assumes R(Λ) < ∞.
- Best known results now: for a single Zygmund spectrum, C(E, Λ) ≤ exp{B(ε, R)/μ(E)^{2+ε}} (P005 Theorem 3.6). For the union, only qualitative finiteness.
- Searches done (all 2026-12-06):
  - WebSearch "Lambda(p) set logarithm integrable union of two lacunary sequences" (5).
  - OpenAlex fulltext.search "Zygmund lacunary" (19).
  - arXiv abs:lacunary AND abs:Zygmund AND abs:uniqueness (0); abs:"log-integrability" (21); abs:"Zygmund" AND abs:"lacunary" AND abs:"Fourier" (6). The only uncertainty-principle hit is Kovrijkine, arXiv:math/0212129: a Logvinenko–Sereda-type theorem on ℝ for spectra in lacunary unions of intervals and relatively dense sets, not arbitrary sets of positive measure.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (any F_R suffices); key difficulty=the cross differences Λ_1 − Λ_2 can have unbounded multiplicity, which breaks the |f|²-based argument;
  suggested angle=start with the shifted case Λ_2 = Λ_1 + r, i.e. f = u + e^{irt}v with u, v Zygmund-lacunary on the same spectrum (a ℂ²-valued Zygmund theorem), then split general cross differences by multiplicity.
- 2026-12-22, 06:20 PT (project result, `targets/zygmund-union-2/AUDIT.md`; the words "only qualitative finiteness" above are outdated): status word unchanged, STILL OPEN. For μ(E) > 1/2 the answer is yes: if Λ lies in a union of J sets Γ_j with R(Γ_j) ≤ R, then C(E, Λ) is bounded by a function of J, R and μ(E) for every E with μ(E) > 1 − 1/J (hostile audit and blind reconstruction VALID; new as far as we can tell for J ≥ 2; proof on the sheet N132). So the open part is exactly μ(E) ≤ 1/2. Earlier partial results of the project for all μ(E) > 0 (translates of one spectrum, anchored unions, unions of k arcs, equivalence of the two forms of the question): `targets/zygmund-union/AUDIT.md`. No work on unions of Zygmund spectra was found in the literature (searches of 2026-12-22).
- 2026-12-22, 09:04 PT (project result, `targets/union-two-spectra-2/AUDIT.md`): status word unchanged, STILL OPEN; the open part is still μ(E) ≤ 1/2. New for all E of positive measure (hostile audit and blind reconstruction VALID): (1) the method of bounded clusters does not reach all unions; for the pairs {r_u + r_v : uv an edge}, {r_v} from a graph without 4-cycles and fast growing r_v, both with R = 1, every partition into sets with R ≤ R′ and at most K cross representations of each difference has R′ + 2K ≥ average degree. (2) C(E, Λ) is bounded by a function of μ(E) if all elements of Λ have at most d nonzero digits, of size at most D, with respect to a sequence N_j that grows fast enough, for example log(N_{j+1}/N_j) ≥ κ_0 j^{d+κ}; no condition on R(Λ). So such pairs, with fast growth, are not counterexamples. The tool is a dimension-free small-ball estimate for trigonometric polynomials with at most d active variables in every monomial (new as far as we can tell with a power of ε; a logarithmic form follows from Carbery and Wright, 2001). Sheet N132, items (x)–(xii).
- 2026-12-29 (project result, `targets/sidon-spectra-uniform/AUDIT.md`): status word unchanged, STILL OPEN; the open part is still μ(E) ≤ 1/2, already for two B₂-sets (R = 1). New for all E of positive measure (hostile audit and blind reconstruction VALID): C(E, Λ) is bounded by a function of S, k and μ(E) if Λ is a union of k sets with Sidon constants at most S (Σ|f̂(n)| ≤ S‖f‖_∞), without a condition on R; and for all unions of k sets with R(Λ_j) ≤ R if E lies in a fixed class of sets that are not rough. A by-product of the blind reconstruction and one corollary of the paper, both checked by the two paper audits: the same if R(Λ_j) ≤ R and ‖f‖_q ≤ aq‖f‖₂ for all even q; so the unions built from graphs without 4-cycles satisfy one uniform bound for all r_v that grow by factors of at least 3. No explicit bounds. Literature (searches of 2026-12-29): no uniform estimate of this kind in print; Z. Wang, DOI 10.5281/zenodo.25705938 (28 December 2026, unrefereed) has limit laws for Sidon sums from which a second proof follows. Sheet N132, items (xiii)–(xv); paper `paper/sidon-spectra-uniform` (paper final).
- 2026-12-29 (21:46 PT; project result, `targets/union-two-spectra-3/AUDIT.md`): status word unchanged, STILL OPEN; for general pairs the open part is still μ(E) ≤ 1/2, already for two B₂-sets (R = 1). New (hostile audit and blind reconstruction VALID), with M(k) = number of representations k = a − b, a ∈ Λ₁, b ∈ Λ₂, and R(Λ₁), R(Λ₂) ≤ R: (1) for all E of positive measure C(E, Λ₁∪Λ₂) is bounded by a function of R, D and μ(E) if the k < 0 with M(k) > R lie in at most D dyadic intervals, without a condition on the k > 0; in particular if one spectrum lies to the left of the other; version for J sets. (2) If min{M(k), M(−k)} ≤ R for all k ≥ 1, there is a bound for μ(E) > 1/3; for these pairs the open part is μ(E) ≤ 1/3. (3) Necessary properties of the families of functions that a counterexample would produce; multipliers with small Fourier coefficients need not act almost compactly between two sets with R = 1. Literature (searches of 2026-12-29): no uniform bound of this kind in print, also not for positive and negative frequencies; closest is J. J. F. Fournier, J. Math. Anal. Appl. 42 (1973), Theorem 6 (Hadamard gaps, first frequencies excluded in dependence on E). Sheet N132, items (xvi)–(xix); paper `paper/zygmund-union-few-scales` (version 1.1, final, two independent paper audits).
- 2026-12-30 (00:35 PT; project result, `targets/union-two-spectra-popular/AUDIT.md`): status word unchanged, STILL OPEN; for general pairs the open part is still μ(E) ≤ 1/2, already for two B₂-sets (R = 1). New for all E of positive measure (hostile audit and blind reconstruction VALID), A, B disjoint with R(A), R(B) ≤ R, ν_r = number of representations r = a − b in finite parts A′ ⊂ A, B′ ⊂ B, n = max(#A′, #B′): (1) C(E, A∪B) is bounded by a function of R, ε(·) and μ(E) if the r with K ≤ ν_r ≤ n/K contribute at most ε(K)n² to Σν_r² for all A′, B′, K, with ε(K) → 0; it is enough to know this on one side of 0, outside boundedly many dyadic intervals, and after a division into boundedly many pieces; for μ(E) ≥ m one K and a constant ε₀(R,m) on both sides are enough. This contains the pairs for which the pairs (a,b) with popular differences form a sparse graph. (2) The same for clusters of consecutive blocks, alternately from A and B, of any number and any lengths, if every r has at most K representations other than those from neighbouring blocks of one cluster. (3) A sequence of counterexamples contains grids of popular differences of all orders on both sides of 0 and outside any bounded number of dyadic intervals. (1) contains, for two spectra, item (xvi) of the sheet, the anchored unions and two translates; there are pairs with R = 1 for which only (1) and (2) give a bound for all E of positive measure. No explicit bounds. Literature (short search of 2026-12-29): no uniform bound for unions of two spectra in print. Sheet N132, items (xx)–(xxiii); paper `paper/zygmund-union-popular-differences` (version 1.1, final, two independent paper audits).
- 2026-12-30 (02:03 PT; project result, `targets/union-two-spectra-5/AUDIT.md`): status word unchanged, STILL OPEN; for general pairs the open part is still μ(E) ≤ 1/2, already for two B₂-sets (R = 1). New for all E of positive measure (hostile audit and blind reconstruction VALID). A family of sets of integers is called uniform if C(E, Γ) is bounded by a function of μ(E) for all its members Γ and all E. (1) Let Λ be a disjoint union of J sets with R ≤ R₀, and let special pairs of elements of different sets be given such that every finite set A contains at most d·#A of them. If the integers with more than T representations, by pairs that are not special, as a difference of elements of two of the sets lie in a member of a given uniform family, then C(E, Λ) is bounded in terms of J, R₀, T, d, the family and μ(E). For two spectra it is enough to look at the differences a − b, a ∈ Λ₁, b ∈ Λ₂; for example, the set of all k with more than T representations k = a − b may be any set with R ≤ R′. (2) A similar theorem without a condition on R for the single sets; for one set it is a short proof of Nazarov's theorem without explicit bound. (3) The same for unions of any number of clusters from a uniform family with bounded multiplicity of the differences between clusters. (1) contains the results on translates, anchored unions and unions from graphs without 4-cycles; for two spectra and a sparse graph of popular pairs, without a uniform family, it is contained in the stronger one-sided result of the entry before (comparison checked by both paper auditors). (4) A sequence of counterexamples leaves every uniform family in the sense of (1), a direct consequence. No explicit bounds. Literature (short search of 2026-12-29): no uniform bound for unions of two spectra in print. Sheet N132, Theorems A–C; paper `paper/zygmund-union-transfer` (version 1.1, final, two independent paper audits).

### P005-Q4: Optimal exponent β* in the quantitative Zygmund theorem
- Statement: Let β* = inf{β : C(E, Λ) ≤ exp(B(R(Λ), β)/μ(E)^β) for all Λ with R(Λ) < ∞ and all E}. It is known that 1 ≤ β* ≤ 2. Is β* = 1?
- Status: STILL OPEN in the literature; solved by this project (β* = 1), since 2026-12-29; see the last line of this block.
- Evidence:
  - P005 gives β* ≤ 2 (Theorem 3.6) and β* ≥ 1 (a random Zygmund set combined with Mandelbrojt's theorem, §4.3).
  - The 1995 preprint improves the exponent only for subclasses:
    - 4/p + ε when DΛ ∈ Λ(p) (the author notes that −4/p−ε "cannot be replaced by −1/(2p−1)+ε");
    - log^{10}(2/μ(E)) instead of a power for Hadamard gaps.
  - No improvement of β* ≤ 2 for the whole Zygmund class was found.
- Most recent confirmation of openness: No paper states it. Sartori (CMP 2023, Theorem 4.3, proved in Appendix A) reproduces the bound exp(C/ρ(U)^{4/p′+ε}) under the hypothesis DΛ ∈ Λ(p′), again a result for a subclass.
- Best known results now:
  - 1 ≤ β* ≤ 2.
  - β ≤ 4/p + ε when R(Λ) < ∞ and DΛ ∈ Λ(p).
  - C(E) ≤ exp{B log^{10}(2/μ(E))} for Hadamard gaps.
- Searches done (all 2026-12-06): as for P004-Q4 (same literature): arXiv abs:"log-integrability" (21); abs:"Zygmund" AND abs:"lacunary" AND abs:"Fourier" (6, nothing on β*); OpenAlex fulltext.search "Zygmund lacunary" (19); WebSearch (5, paraphrased).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the upper bound comes from a two-step Turán-type argument whose loss seems intrinsic, while the lower bound uses only arcs;
  suggested angle=look for better lower-bound examples using non-arc sets E adapted to a random Zygmund spectrum (pushing β* above 1 may be easier than lowering 2).
- 2026-12-22: status unchanged (STILL OPEN in the literature; partial results of this project on the sheet N133). Reference added: O. Kovrizhkin, J. Math. Anal. Appl. 288 (2003), 606–633, Lemma 1, has the exponent 2 with a logarithm in place of ε. This project: log C(E,Λ) ≤ C·R(Λ)²/μ(E)² with an absolute constant, so the exponent 2 holds without loss, and 4/p in place of 4/p+ε when DΛ ∈ Λ(p) (sheet N133, "The power 2 without loss"; `targets/hadamard-log-power/second_check_proposition_B.md`). β* ∈ [1,2] is unchanged.
- 2026-12-22: status unchanged (STILL OPEN in the literature; partial results of this project on the sheet N133). Sharper for two classes, with an absolute constant C: log C(E,Λ) ≤ C·(R(Λ)/μ(E))·log(2K) for unions of at most K arcs, and log C(E,Λ) ≤ C·(R(Λ)/μ(E))·log(2N) for every measurable E if Λ lies in an interval of length N (sheet N133, "Unions of arcs and bounded spectra"; `targets/zygmund-special-classes/AUDIT.md`). If the factor log(2K) can be dropped for all K, then β* = 1.
- 2026-12-22: status unchanged. In the list of subclasses, log^{10}(2/μ(E)) for Hadamard gaps is now log^2(2/μ(E)), for every measurable E (this project: `targets/hadamard-log-power/AUDIT.md`; `paper/rademacher-fourier-exponent-two`, version 2.0, Theorem 3; sheet N080).
- 2026-12-22: status unchanged (STILL OPEN in the literature; partial results of this project on the sheet N133). A growth lemma: a finite union of arcs G in which every gap is longer than θ times the total length of the two arcs next to it (0 < θ ≤ 1/16) can be enlarged to measure (1+θ/2)·|G| at the cost of a factor exp(C·R(Λ)/|G|) in ∫|f|² (sheet N133, "Unions of arcs without thin gaps"; `targets/zygmund-exponent-3/AUDIT.md`). Also log C(E,Λ) ≤ C·(R/μ)·log(2R/μ), μ = μ(E), R = R(Λ), for arcs with small periodic holes at any number of levels (exact conditions on the sheet, "Small periodic holes at many levels, and holes in dense regions"). No bound for general E is improved; β* ∈ [1,2] is unchanged. Open: filling thin gaps at many scales with an exponent below 2.
- 2026-12-22 (12:36 PT): status unchanged (STILL OPEN in the literature; partial results of this project on the sheet N133). Multi-scale dust (an arc I from which, at L scales d_1 > … > d_L with integer ratios, at most one interval of relative size ≤ ρ_j is removed from every cell of length d_j, at arbitrary positions; μ = |E|, A = |I|/μ, R = R(Λ)): for any number of scales log C(E,Λ) ≤ C·(R/μ)·(1 + A·Σρ_j + A·Σd_{j+1}/d_j)·log(2AR/μ) for d_1 ≤ μ/4, ρ_j ≤ 1/64 and ratios ≥ 16A; and log C(E,Λ) ≤ C·(R/μ)·(1 + A·Σρ_j·log(2R/μ)) for ρ_j ≤ c₀/A (c₀ an absolute constant) and all ratios ≥ 2. Problem 8.4 of the paper `zygmund-exponent` (holes of relative size 1/(n+1) at L ≍ n scales, n ≍ R/μ, at independent random positions; is log C(E,Λ) = o(n²)?) is answered completely: yes, log C(E,Λ) ≤ C_K·n·log n for L ≤ K·n and R ≤ K·n·μ, with probability at least 1 − 2·9^K/(n+1)² (n ≥ 63), uniformly in the ratio of the scales and in Λ; this removes a possible obstacle to β* < 2, but does not prove β* < 2. (Sheet N133, "Multi-scale dust"; `targets/zygmund-exponent-4/AUDIT.md`.) No bound for general E is improved; β* ∈ [1,2] is unchanged. Open: general sets. Not covered by these bounds are, for example, dust that is sparse in I (A large) and holes of relative size larger than c₀/A together with ratios below 16A.
- 2026-12-29 (15:27 PT): status unchanged (STILL OPEN). Credit (sheet N133): B. S. Tsirelson, Teor. Verojatnost. i Primenen. 20:3 (1975), 664–667 (English: Theory Probab. Appl. 20:3 (1975), 652–655, DOI 10.1137/1120074; abstract read): for Hadamard gaps, also with real frequencies, and a set A of positive measure there are α > 0 and one function F with ∫e^{αF} < ∞ such that |f| ≤ F a.e. for all f with this spectrum and |f| ≤ 1 a.e. on A. The abstract gives no dependence on the measure of A.
- 2026-12-29 (18:04 PT): status unchanged (STILL OPEN). A related inequality of this project (sheet N134, Theorem A): for functions on the circle with only n negative frequencies and arbitrary nonnegative ones there is an inequality of Turán type that costs a constant factor for each negative frequency, wherever it lies. It gives no bound for C(E, Λ), because the spectra considered here can be infinite in both directions.
- 2026-12-29 (21:41 PT): answered by this project: **β\* = 1** (sheet N133; `targets/zygmund-exponent-7/AUDIT.md`). Literature status unchanged (no published answer; searches of 29 December 2026). Theorem: log C(E,Λ) ≤ C·(R/μ(E))·log^20(2eR/μ(E)) for all measurable E with μ(E) > 0 and all Λ with R(Λ) ≤ R, R ≥ 1; C absolute. Second question of the entry: log^s(1+1/|f|) is uniformly integrable for ‖f‖₂ = 1 and spectrum in Λ if and only if s < 1 (s = 1 fails by the theorem of N128). Open, and not part of the question: whether log C(E,Λ) ≤ C(R)/μ(E). Credit found in the audits: P. Borwein, T. Erdélyi, Math. Ann. 316 (2000), 39–60, DOI 10.1007/s002080050003 (inequalities of Remez type for the span of exponentials with real exponents).
- 2026-12-29 (23:09 PT): status unchanged. The paper `paper/zygmund-exponent-one` is final (version 1.2, two independent paper audits). It has log^17 in place of log^20 in the theorem of the line above, and log^14 in the local estimate behind it, by the proof of the blind reader.

### P005-Q5: Semi-one-sided uniqueness without the logarithmic factor
- Statement: Is there an absolute C with the following property? If Φ majorizes |f| in distribution on ℝ, Ψ majorizes |f̂| in distribution on ℝ_−, and liminf_{a,b→∞} e^{Cab}(∫_a^∞Φ² + ∫_b^∞Ψ²) = 0, then f ≡ 0. (P005 Theorem 2.4 has e^{97ab log ab}.)
- Status: STILL OPEN in the literature; solved by this project (the answer is yes), since 2026-12-29; see the last line of this block.
- Evidence: No later work on uncertainty principles for decay in distribution with one-sided Fourier information was found. The pointwise one-sided theory (Bonami–Demange 2006, Demange 2009) does not cover majorants in distribution.
- Most recent confirmation of openness: No paper states it; no citing work found addresses P005 Theorem 2.4.
- Best known results now: e^{(1+ε)ab log ab} (P005 Theorem 2.4; 97 can be replaced by 1+ε). Two-sided analogue: e^{66ab} (P005 Corollary 2.3).
- Searches done (all 2026-12-06):
  - arXiv abs:"one-sided" AND abs:"uncertainty principle" (3); abs:"decreasing rearrangement" AND abs:"Fourier" (7); abs:"Morgan" AND abs:"uncertainty principle" (8, all pointwise, discrete or dynamical).
  - OpenAlex fulltext.search "Nazarov's theorem" (34).
  - WebSearch "semi one-sided uncertainty principle distribution majorant Fourier half-line" (5, paraphrased).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=the log factor comes from the H²(𝔻) Turán-type Lemma 2.5 (|c_n| ≤ e^n(1 + log(1/G))^n G), which is sharp for general small sets;
  suggested angle=replace Lemma 2.5 by an estimate that uses the extra information that the small set is a half-line (harmonic measure of a slit domain) rather than an arbitrary set of measure G.
- 2026-12-21: status unchanged (STILL OPEN in the literature; partial results of this project on the sheet N134). The question had been reduced to a lemma on H²-functions with few coefficients below a position N that are small on a set F, |F| ≥ 1/2. The lemma is now proved for all such F when the distances k_1 < … < k_n of these coefficients from N satisfy gcd(k_{j+1},…,k_n) ∤ k_j for every j < n, in particular for the lacunary pattern N − 2^j (sheet N134, item (7); `targets/semi-one-sided-2/AUDIT.md`; hostile audit and blind reconstruction passed). No new case of the question follows. Related: G. Kozma, A. Olevskii, "Perturbing PLA", J. Anal. Math. 121 (2013) 279–298, arXiv:1202.5538, end of §4: Z₊ ∪ {−2^n} is a "Privalov spectrum"; how sparse must Q be for −Q ∪ Z₊ to be one? "This problem was considered by F. Nazarov in the early 90s in an unpublished work (private communication)." The remark above that Lemma 2.5 is sharp for general small sets is proved only for n = 1 (the logarithm cannot be dropped there).
- 2026-12-22: status unchanged (STILL OPEN in the literature). New partial result of this project (sheet N134, item (8); `targets/semi-one-sided-4/AUDIT.md`; hostile audit and blind reconstruction VALID): the lemma on H²-functions holds, for sets F of measure close to 1 and without dependence on n, whenever the distances k_1 < … < k_n are lacunary with a fixed ratio θ > 1 (for k_j = ⌊(3/2)^j⌋ when |F| > 4/5). Hence no logarithm is needed when the large values of f̂ on ℝ₋ lie, up to a small L² error, in a window [−Λ,0) and in any number of intervals of length ≤ c/a at lacunary distances from 0. Open: several low coefficients in each of many scales. Related literature added: Jöricke, J. Soviet Math. 27 (1984) 2481–2486 (functions with negative spectrum −Q, q_{j+1} a multiple of q_j, that vanish on a set of positive measure are 0); Douglas–Shapiro–Shields (1970); Anderson–Clunie (1984). The remark above that Lemma 2.5 is sharp for general small sets does not exclude bounds of this type.
- 2026-12-22: status unchanged (STILL OPEN in the literature; own result unchanged: partial). New verified reduction of this project (sheet N134, item (9); `targets/semi-one-sided-5/AUDIT.md`; hostile audit and blind reconstruction VALID): for a finite positive measure μ on the circle let δ_μ = exp(−2Σ_{q≥1}μ̂(q)z^q), and for a finite set K of positive integers let cost_μ(K) be the least norm of v ∈ H² with v(0) = 1 such that δ_μv has no Taylor coefficients on K. If cost_μ(K) ≤ c_0·exp(B|K| + Aμ(𝕋)) for all μ = l·χ_E dm with |E| = β and some A < (1−β)/β, the question has a positive answer. Conjecture: cost_μ(K) is at most the cost for K = {1,…,n}, n = |K|, and a point mass of the same mass; this would give every constant C > 48 log(4√2) ≈ 83.2. It is proved for K = {1,…,n} and K = {2}, and it settles no new case of the question. For one-element sets K the conjecture is a coefficient inequality for zero-free bounded functions, related to Krzyż's conjecture (for that conjecture see the recent preprint arXiv:2612.21364, not checked here).
- 2026-12-22 (11:50 PT): status unchanged (STILL OPEN in the literature; own result unchanged: partial). Two verified additions of this project (sheet N134; hostile audits and blind reconstructions VALID). (1) Item (10), `targets/semi-one-sided-6/AUDIT.md`: for sets F of measure close to 1 the lemma on H²-functions holds when the distances of the low coefficients from N lie in clusters of bounded width w at lacunary positions (ratio θ): |ĥ(N)| ≤ √2ρ^{ν−R(θ)(w+1)(1−ν)} for |F| ≥ ν, with no dependence on the number of clusters; each cluster of larger width costs a factor 2^{width}ρ^{−3(1−ν)}. (2) Item (9)(e), (f), `targets/semi-one-sided-5/AUDIT.md`, part A2: for point masses the conjecture on cost_μ(K) follows from a bound for Laguerre polynomials with gaps (proved for K = {1,…,n−1,k}, open in general); two natural inequalities that would imply the conjecture for all measures are false. No new case of the question is claimed. Open: the conjecture, already for one-element K; the inequality cost_μ(K) ≤ c_0·exp(B|K| + Aμ(𝕋)); the lemma for many low coefficients in each of many scales. Corrected on the sheet: the best constant in the near-window theorem (sheet, item (1)) is π² (`paper/distributional-uncertainty-tail`), no longer open.
- 2026-12-22 (13:03 PT): status unchanged (STILL OPEN in the literature; own result unchanged: partial). Verified addition of this project (sheet N134, item (11); `targets/semi-one-sided-maximizers/AUDIT.md`; hostile audit and blind reconstruction VALID): for every finite set K of positive integers the largest value of cost_μ(K)² among the measures of mass M equals exp(2∫_0^M(U_K(t)−1)dt), where U_K(t) is the largest value of max|v|²/‖v‖² at the measures of mass t with the largest cost; these are sums of at most max K point masses. The question has a positive answer if U_K(t) ≤ C(1+(|K|/t)^(1−ε)) for all K (open; proved with max K in place of |K| and ε = 1/2). For K = {k} the conjecture of item (9) follows from a pointwise inequality for partial sums of δ_μ, which holds for k ≤ 2 and for point masses and is open for k ≥ 3. No new case of the question.
- 2026-12-22 (14:25 PT): status unchanged (STILL OPEN in the literature; own result unchanged: partial). Verified addition of this project (sheet N134, item (12); `targets/laguerre-gaps/AUDIT.md`; hostile audit and blind reconstruction VALID): the conjecture of item (9) holds for every point mass and every finite set K, with equality exactly for K = {1,…,|K|}. It follows from an inequality for Laguerre polynomials with gaps: if r is the residual of L_k with respect to the span of any L_j, j ∈ J ⊂ {0,…,k−1}, in L²([a,∞),e^{−(s−a)}ds), then |r(a)| ≤ ‖r‖. No new case of the question. The conjecture stays open for general measures, already for sets K with one element.
- 2026-12-22 (15:50 PT): status unchanged (STILL OPEN in the literature; own result unchanged: partial). Verified additions of this project (sheet N134, item (13); `targets/laguerre-gaps/AUDIT.md`, Part A2; hostile audit and blind reconstruction VALID). (1) For every sum Q of n Laguerre polynomials, with any gaps between the indices, |Q(a)|² ≤ n∫_a^∞|Q(s)|²e^{−(s−a)}ds, and a comparison of these norms for two end points; the constants are those of the polynomials of degree less than n. An analogous inequality for exponential sums is due to R. Zhang (arXiv:2607.10501). (2) The conjecture of item (9) holds for equal masses at the N-th roots of a number and every finite set K. (3) A bound for cost_μ(K) by the largest integral of G_ii(t) = ∫|e_i|²dμ̄ along nondecreasing index paths; a uniform improvement of the trivial bound for this integral would answer the question. This is open, and no new case of the question follows.
- 2026-12-29 (15:27 PT): status unchanged (STILL OPEN). Credit (sheet N134): for heads in one block next to N the inequality of item (4) is contained in the generalized Jensen inequality for functions with concentration at low degrees: B. Beauzamy, P. Enflo, J. Number Theory 21 (1985), 390–412 (polynomials; quoted from later papers of Beauzamy); B. Beauzamy, J. Reine Angew. Math. 433 (1992), 1–44, Lemma 3.2 (H²; read); B. Beauzamy, Illinois J. Math. 39 (1995), 196–203, Corollary 2 (bounded functions; statement read). None of these papers treats heads with gaps.
- 2026-12-29 (project result, `targets/sidon-spectra-uniform/AUDIT.md`): status word unchanged, STILL OPEN; no case of the question is settled by this. The two-sided analogue (P005, Corollary 2.3) holds with e^{(8 log 2+δ)ab} in place of e^{66ab}, with a constant A_δ^{−1} in place of 1/130; see P005-Q1. Paper: `paper/abn-constant`, version 2.0, Section 6 (paper final).
- 2026-12-29 (17:51 PT): **solved by this project: yes** (sheet N134; `targets/semi-one-sided-7/AUDIT.md`; hostile audit and blind reconstruction VALID, two different proofs). Literature status unchanged (no published answer; searches of 29 December 2026). Theorem C: there is an absolute C such that liminf e^{Cab}(∫_a^∞Φ² + ∫_b^∞Ψ²) = 0 implies f ≡ 0. Theorem A: |f̂(−k)| ≤ exp(C_A(n + ∫log⁺|f|)), k ≥ 0, for f ∈ L²(𝕋) with at most n negative frequencies. The conditions that the earlier lines of this block call open (the lemma for |F| close to 1, the inequality for cost_μ(K)) are proved; open, and not needed, are the lemma for all |F| ≥ 1/2 and the sharp conjecture. Paper: `paper/semi-one-sided-sharp` (paper final, passed two independent paper audits).

### P006-Q1 / P008: Can L_λ/log²λ converge for a polygon with an irrational slope?
- Statement: Is there a polygon W with at least one side of irrational slope for which lim_{λ→∞} L_λ(W)/log²λ exists? Equivalently: is there an irrational α for which lim I_λ(α)/log²λ exists, where I_λ(α) = ∫_0^1 |Σ_{0≤v≤λ}{αv}e^{2πivt}| dt?
- Status: STILL OPEN.
- Evidence: Yu. Kolomoitsev and T. Lomako, "On the growth of Lebesgue constants for convex polyhedra", Trans. Amer. Math. Soc. 370 (2018), arXiv:1801.00608, DOI 10.1090/tran/7225:
  - for rational slopes and no parallel sides, L(nW) = (2s/π³)log²n + O(log n) (Skopina);
  - "if W has irrational slopes of sides, then asymptotics (1.2) does not hold in general (see [13], [15])", where [13] is P006 (Nazarov–Podkorytov);
  - so only the negative direction is known.
- Most recent confirmation of openness: Yu. Kolomoitsev and E. Liflyand, "Asymptotics of the Lebesgue constants for a d-dimensional simplex", Proc. Amer. Math. Soc. 149 (2021), arXiv:2004.12236, DOI 10.1090/proc/15438:
  - "The study of exactly when this is the case, as well as of the possible upper and lower limits seriously involves number theory methods and is far from being final";
  - "even in the simpler case of Theorem C the final answer is still unknown; say, in 4) the intriguing problem is whether the numbers ω and Ω are equal or not."
- Best known results now (P006):
  - c ≤ limsup I_λ/log²λ ≤ C for every irrational α;
  - liminf > 0 if and only if α is not Liouville;
  - there is no limit when |α − p/q| ≤ q^{−M} infinitely often for some M > 2.
  - Rational slopes: (2s/π³)log²n + O(log n).
- Searches done (all 2026-12-06):
  - OpenAlex:
    - search on the P006 title (1060; first pages scanned)
    - search "Nazarov Podkorytov Lebesgue constants polygons" (11)
    - search "Lebesgue constants two-dimensional Fourier sums polygons Nazarov Podkorytov" (11)
    - title.search "Lebesgue constants polygons" (1)
    - search "Lebesgue constants rectangles double Fourier" (0)
  - arXiv ti:"Lebesgue constants" (35; all titles scanned).
  - WebSearch ×3: "Lebesgue constants polygon irrational slope asymptotics log^2", "Nazarov Podkorytov Lebesgue constants polygons liminf limsup", "Kolomoitsev Liflyand Lebesgue constants simplex omega Omega" (paraphrased, 5 each).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=I_λ(α) mixes all Ostrowski scales of α, and an asymptotic (not just two-sided bounds) is needed;
  suggested angle=take α = golden ratio (constant continued fraction, self-similar three-gap structure), compute I_λ(α) numerically along Fibonacci λ, and try to prove I_{φλ} − I_λ = A log λ + O(1) with control between scales; this gives lim I_λ/log²λ = A/(2 log φ).

### P006-Q2 / P008: Do the almost-sure liminf and limsup coincide (ω = Ω)?
- Statement: Let ω and Ω be the almost-everywhere constant values of liminf and limsup of I_λ(α)/log²λ. Is ω = Ω, i.e. does lim I_λ(α)/log²λ exist for almost every α?
- Status: STILL OPEN.
- Evidence: Kolomoitsev–Liflyand 2021 (quoted in P006-Q1): "the intriguing problem is whether the numbers ω and Ω are equal or not." No later work found.
- Most recent confirmation of openness: Kolomoitsev–Liflyand, arXiv:2004.12236 (PAMS 2021), quoted above.
- Best known results now: 0 < ω ≤ Ω < ∞ (P006).
- Searches done (all 2026-12-06): same as P006-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=one needs an almost additive decomposition of I_λ(α) over continued-fraction scales before an ergodic theorem can be applied;
  suggested angle=prove I_λ(α) = Σ_{k : q_k ≤ λ} F(T^kα)·log q_k + o(log²λ) for almost every α (T = Gauss map, F integrable); Birkhoff's theorem then gives ω = Ω and also a positive answer to P006-Q1.

### P006-Q3 / P008: Discrete versus continuous Dirichlet kernels for convex domains
- Statement: Are there absolute constants 0 < c ≤ C with the following property? For every convex W ⊂ ℝ² with 0 in its interior and all λ ≥ λ_0(W), c∫∫_{[−1/2,1/2]²}|𝒟̃_λ| ≤ ∫∫_{[−1/2,1/2]²}|𝒟_λ| ≤ C∫∫_{[−1/2,1/2]²}|𝒟̃_λ|, where 𝒟_λ = Σ_{k∈ℤ²∩λW} e^{2πi⟨k,x⟩} and 𝒟̃_λ = 1̂_{λW}.
- Status: STILL OPEN.
- Evidence:
  - Known cases: polygons (P006, Proposition 2) and the disc, where both sides are ≍ λ^{1/2} (the classical growth of Lebesgue constants for circular sums, and a direct computation for the continuous side).
  - E. Liflyand, A. Podkorytov and M. Skopina, "Matrix summation of Fourier series", J. Math. Sci. (published 22 Oct 2026), DOI 10.1007/s10958-026-08673-z, write only: "In many cases, the L¹ norm of the Dirichlet kernel is equivalent to the L¹ norm of the Fourier transform of the indicator of the corresponding set B. Therefore, it is meaningful to study …". They use the continuous integral as a model, with no general theorem.
  - Kolomoitsev–Lomako (2018) treat only polyhedra. Podkorytov's convex domains with intermediate growth rates of Lebesgue constants (1980s) are the natural test cases. No comparison theorem for general convex domains was found.
- Most recent confirmation of openness: Liflyand–Podkorytov–Skopina (2026), quoted above. The equivalence is used as a heuristic that holds "in many cases".
- Best known results now: equivalence for polygons (P006) and for the disc. Nothing for general convex domains.
- Searches done (all 2026-12-06):
  - As for P006-Q1.
  - WebSearch "L1 norm Dirichlet kernel convex domain Fourier transform indicator equivalence lattice points Lebesgue constants" (5, paraphrased).
  - arXiv abs:"Dirichlet kernel" AND abs:"convex" AND abs:"Lebesgue constants" (0).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=for convex curves with infinitely many corners or flat pieces, the lattice-point discrepancy (number theory) and the continuous oscillatory integral can decouple;
  suggested angle=test Podkorytov-type convex domains with intermediate growth, where a counterexample is most likely.

### P007-Q1: Littlewood-type L¹ inequality for 1-separated real frequencies on an interval of length exactly 1
- Statement: Is there an absolute c > 0 such that ∫_{−1/2}^{1/2} |Σ_{j=1}^N a_j e^{2πiλ_j t}| dt ≥ c Σ_{j=1}^N |a_j|/j for all N, all real λ_1 < … < λ_N with λ_{j+1} − λ_j ≥ 1 and all a_j ∈ ℂ?
- Status: STILL OPEN in the literature; answered by this project (no, Δ = 1 is not allowed), since 2026-12-29; see the last line of this block.
- Evidence:
  - P. Jaming, K. Kellay and C. Saba, "The Littlewood problem and non-harmonic Fourier series", arXiv:2303.10919 (2023): explicit constants for long intervals, and "the question of the validity of this result when T = 1 is open."
  - P. Jaming, K. Kellay, C. Saba and Y. Wang, "On L¹-norms for non-harmonic trigonometric polynomials with sparse frequencies", arXiv:2409.07093 (2024): "Also its validity for T = 1/γ is an open question."
  - P. Jaming and C. Saba, "From Ingham to Nazarov's inequality: a survey on some trigonometric inequalities", arXiv:2311.17714, §5, Question 2: "Is the condition T > 1 necessary in Nazarov's Theorem. If yes, what is the right behaviour of the constants." They add that, in view of Ingham's L² counterexample at T = 1, "it is tempting to conjecture that T > 1 is requested".
  - Integer frequencies at T = 1: McGehee–Pigno–Smith and Konyagin (1981). An unrefereed December 2026 preprint (arXiv:2612.03970) claims the strong Littlewood bound ‖1̂_A‖_1 ≥ (4/π² − o(1))log N for A ⊂ ℤ with |A| = N (previous best 0.1709… according to that preprint; confirmed by a formal proof in Lean, DOI 10.5281/zenodo.25019977, which we compiled on 28 December 2026). It does not concern real frequencies.
- Most recent confirmation of openness: Jaming–Kellay–Saba–Wang, arXiv:2409.07093 (2024), and the Jaming–Saba survey, arXiv:2311.17714 (Question 2), quoted above.
- Best known results now (Jaming–Saba survey, theorem due to Jaming–Kellay–Saba): (1/T)∫_{−T/2}^{T/2} |Σ a_k e^{2πiλ_k t}| dt ≥ C(T) Σ |a_k|/(k+1), with:
  - C(T) = 1/122 for T ≥ 72;
  - C(T) of order (T−1)^{15/2} for 1 < T ≤ 2 (written there as O((T−1)^{15/2}); the authors say δ^{15/2} can be replaced by δ^{7+η});
  - for T = 1 and real frequencies, nothing.
- Searches done (all 2026-12-06):
  - OpenAlex search "Smith Pigno McGehee Littlewood conjecture non-integer frequencies Nazarov" (67, noise); title.search for the P007 title (0).
  - arXiv:
    - ti:Littlewood AND ti:"non-harmonic" (1)
    - abs:"McGehee" AND abs:"Pigno" (4)
    - abs:"Nazarov" AND abs:"Littlewood" (7)
    - ti:"From Ingham to Nazarov" (1)
    - ti:"Strong Littlewood" (1)
    - abs:"non-harmonic trigonometric polynomials" AND abs:L1 (0)
  - WebSearch "Littlewood inequality real frequencies interval of length 1 Nazarov McGehee Pigno Smith" (5, paraphrased).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (a counterexample search is concrete); key difficulty=the McGehee–Pigno–Smith dual test functions need room T − 1 > 0 for smooth cutoffs, and Ingham's counterexample suggests the inequality may fail at T = 1;
  suggested angle=search numerically for 1-separated real frequencies (Kadec-type perturbations such as λ_j = j ± 1/4) making ∫_{−1/2}^{1/2}|Σ a_j e^{2πiλ_j t}| ≪ Σ|a_j|/j, i.e. try to disprove it first.
- 2026-12-22 (project result, `targets/mps-critical-length/AUDIT.md`; the line "for T = 1 and real frequencies, nothing" above is outdated): status word unchanged, STILL OPEN, because the question is printed for all a_j ∈ ℂ (p. 107 of the Russian original, read on 2026-12-22; it names no special case). If the arguments of the coefficients lie in an arc of length 2α < π, the answer is yes, for arbitrary real frequencies, with the constant c₀ cos α at length 1 and c₀L cos α on the interval [−L/2, L/2] for every L > 0 (wording corrected at 21:47 PT; for all coefficients in a half-plane this would be too much, because real coefficients of both signs lie in one). This follows from the inequality ∫_{−L/2}^{L/2} |Σ a_j e^{2πiλ_j t}| dt ≥ c₀ L Σ Re(ω̄a_j)/j if |ω| = 1 and all Re(ω̄a_j) ≥ 0; in particular ∫_{−1/2}^{1/2} |Σ_{j≤N} e^{2πiλ_j t}| dt ≥ c₀ log N. Hostile audit and blind reconstruction of level 1 passed. Open: arbitrary complex coefficients, equivalently real coefficients of both signs.
- 2026-12-22, 03:32 PT (project result, `targets/mps-critical-length/AUDIT.md`, second result): status word unchanged, STILL OPEN. At length 1 the inequality also holds for all complex coefficients if the 1-separated frequencies are locally sparser than ℤ (at most θR₀ of them in every interval of length R₀, θ < 1 and R₀ fixed), also for the union of such a set and boundedly many lattice runs. General theorem: a lower L² bound on a shorter interval implies the L¹ inequality with the weights 1/j; so every length above the upper uniform density of a separated set is allowed (with J.-P. Kahane, Ann. Inst. Fourier 7 (1957), Théorème 4). Hostile audit and blind reconstruction of level 1 passed. Open: all 1-separated sets with arbitrary complex coefficients.
- 2026-12-22, 04:08 PT (project result, `targets/mps-critical-length/AUDIT.md`, third result): status word unchanged, STILL OPEN. At length 1 the inequality also holds for all complex coefficients if the frequencies are 1-separated and among any K+1 consecutive ones at least one lies in a fixed coset θ+ℤ, with a constant c(K) that does not depend on the number or the lengths of the runs in the coset. Hostile audit and blind reconstruction of level 1 passed. Open: all 1-separated sets; the simplest case not covered is a union of dyadic blocks in alternating cosets ℤ and ½+ℤ.
- 2026-12-22, 04:55 PT (project result, `targets/mps-critical-length/AUDIT.md`, fourth result): status word unchanged, STILL OPEN. At length 1 the inequality also holds for all complex coefficients if the frequencies are 1-separated and, for some θ, any K+1 consecutive ones outside θ+ℤ span at least K+η (K ≥ 1 and 0 < η ≤ 1 fixed); at most K′ lattice runs in other cosets may be added. The constant c(K, K′, η) does not depend on the number or the lengths of the runs in θ+ℤ. This contains the second and the third result at length 1. Hostile audit and blind reconstruction of level 1 passed. Open: all 1-separated sets; the simplest case not covered is still a union of dyadic blocks in alternating cosets ℤ and ½+ℤ.
- 2026-12-22, 12:27 PT (project result, `targets/mps-alternating-cosets/AUDIT.md`): status word unchanged, STILL OPEN. At length 1 the inequality also holds for all complex coefficients if the frequencies are 1-separated, λ_j − λ_1 ≤ Qj, and they are a union of consecutive lattice runs in arbitrary cosets of ℤ whose starting ranks satisfy r_{i+1} ≥ (1+κ)r_i for i ≥ 2. The constant c(Q, κ) does not depend on the number or the lengths of the runs. In particular there is an absolute constant for all chains of dyadic blocks θ_i + {2^i, …, 2^(i+1)−2}, also for θ_i alternating between 0 and ½. Hostile audit and blind reconstruction (level 1) VALID; new as far as we can tell. Still open: all 1-separated sets; the simplest case is now a union of n runs of L consecutive elements, alternately in ℤ and ½+ℤ, n, L → ∞.
- 2026-12-22, 13:43 PT (project result, `targets/mps-alternating-cosets/AUDIT.md`, second result): status word unchanged, STILL OPEN. At length 1 the inequality also holds for all complex coefficients if the frequencies are 1-separated, λ_j − λ_1 ≤ Qj, and their residues modulo 1 lie in one arc of length η < ½. The constant c(η, Q) does not depend on the number, the lengths or the positions of the lattice runs. In particular this holds for all such subsets of ℤ ∪ (θ+ℤ), θ ≠ ½. Hostile audit and blind reconstruction (level 1) VALID; new as far as we can tell. Still open: all 1-separated sets; the simplest case is still a union of n runs of L consecutive elements, alternately in ℤ and ½+ℤ, n, L → ∞.
- 2026-12-28 (13:00 PT): status unchanged. A. E. Alsalem, *The strong Littlewood conjecture for every N and a simpler inverse theorem*, arXiv:2612.39753v1 (23 December 2026, unrefereed; computer-assisted, formalized; automated assistance disclosed by the author), Theorem 3.1: among the sets of N integers exactly the arithmetic progressions minimize the L¹ norm of the exponential sum. Integer frequencies and coefficients 1 only; not checked here.
- 2026-12-29, 18:03 PT (project result, `targets/mps-critical-length-2/AUDIT.md`): **disproved by this project: NO, Δ = 1 is not allowed** (sheet N138). For every ε > 0 there are rational λ_1 < … < λ_N with 1 ≤ λ_{j+1} − λ_j < 2 and real a_j, not all 0, with ∫_{−1/2}^{1/2} |Σ a_j e^{2πiλ_j t}| dt ≤ ε Σ |a_j|/j; so c(Δ) → 0 as Δ ↓ 1, and one infinite sequence of frequencies has no constant at all. Hostile audit VALID, blind reconstruction (level 1, with a different example) VALID. Status word for the literature unchanged, STILL OPEN: no answer was found in the literature (searched again on 2026-12-29 by three readers). The earlier dated lines ("Still open: all 1-separated sets …") are outdated. Still open: the order of the loss, and which sets of frequencies have the inequality at Δ = 1. For every fixed δ > 0 all gaps of the counterexamples can be required to lie in [1, 1 + δ]. Paper `mps-critical-length-counterexample`: final, two independent paper audits (evening of the same day).

### P014-Q1: Is U(𝕋) large for Bessel systems with ∫|ψ_j| ≥ β?
- Statement: Suppose real ψ_j ∈ L²(𝕋) form a Bessel system with constant 1 and ∫_𝕋 |ψ_j| dμ ≥ β > 0 for all j. Does every positive sequence (a_j) with Σ a_j² = 1 admit F ∈ U(𝕋) (uniformly convergent Fourier series) with |∫ Fψ_j dμ| ≥ a_j for all j?
- Status: STILL OPEN.
- Evidence: No later work on the coefficient problem for U(𝕋), for H^∞, or for general "large" spaces was found.
  - The only relevant recent survey is W. Verreault, "Plank theorems and their applications: a survey", arXiv:2203.05540 (v2, 2025; Bull. London Math. Soc. 2025, DOI 10.1112/blms.70230). Its §5.3 discusses Bang's lemma and Nazarov's solution of the coefficient problem but none of the four P014 questions.
  - The citing works found concern plank problems, not largeness of function spaces.
- Most recent confirmation of openness: Verreault's survey (2025), §5.3, reports no progress on these questions. No explicit statement of openness was found.
- Best known results now (P014):
  - Such an F exists when Σ a_j²|log a_j|^γ < ∞ for some γ > 2 (via Kislyakov's correction theorem).
  - The full ℓ² case is known for L^p (2 ≤ p ≤ ∞) and C(T), and for U(𝕋) when the system is orthonormal with sup_j‖ψ_j‖_∞ < ∞.
- Searches done (all 2026-12-06):
  - OpenAlex search "The Bang solution of the coefficient problem" (63425, noise; first pages scanned); title_and_abstract.search "Bang coefficient problem Nazarov" (0).
  - arXiv ti:"plank theorems" (6); abs:"coefficient problem" AND abs:plank (0); abs:"coefficient problem" AND abs:"orthonormal system" (0).
  - WebSearch "Nazarov Bang solution coefficient problem U(T) large space" (5, paraphrased); "coefficient problem uniformly convergent Fourier series Bessel system Kislyakov correction" (5, paraphrased).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=Bang's argument needs a metric projection onto the unit ball of the target space, which is not explicit for U(𝕋), and the correction theorem loses |log a_j|^{γ/2};
  suggested angle=run Bang's functional with the L^∞ truncation and correct to U(𝕋) with a loss that is summable over dyadic blocks of (a_j).
- 2026-12-22 (project result, `targets/large-spaces-2/AUDIT.md`): status word unchanged, STILL OPEN. Asked for all β > 0, the question is equivalent to its version for finite systems with a bound C(β), and it has the same answer for U(𝕋) and for the space of functions with bounded partial sums. No bound for finite systems is known. Earlier positive cases of the project: `targets/u-large-bang/AUDIT.md`.
- 2026-12-22 (project result, `targets/coefficient-problem-u/AUDIT.md`; the line above is outdated): ANSWERED by this project: yes. For every Bessel system with ∫|ψ_j| ≥ β and all a_j ≥ 0 with Σa_j² ≤ 1 there is F ∈ U(𝕋) with |(F,ψ_j)| ≥ a_j for all j and ‖F‖_U ≤ C₀β⁻³ log(2/β); hostile audit and blind reconstruction VALID. No answer in the literature was found (searches of 22 December 2026). Open: the best power of β.

### P014-Q2: Is H^∞(𝔻) large in H²(𝔻)?
- Statement: Let ψ_j ∈ H² be a Bessel system with constant 1 and ‖ψ_j‖_{(H^∞)*} ≥ β > 0, and let (a_j) satisfy Σ a_j² = 1. Is there F ∈ H^∞ with |(F, ψ_j)_{H²}| ≥ a_j for all j?
- Status: STILL OPEN.
- Evidence: as for P014-Q1. No work on the coefficient problem in H^∞ for general Bessel systems was found.
- Most recent confirmation of openness: none beyond the absence of later work (Verreault's 2025 survey, §5.3).
- Best known results now: nothing specific to H^∞ beyond what P014 states.
- Searches done (all 2026-12-06): as for P014-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=there is no explicit nonlinear projection onto the H^∞ ball (for L^∞ it is truncation);
  suggested angle=replace truncation by analytic truncation, i.e. multiplication by the outer function with modulus min(1, 1/|F|), inside Bang's functional.

### P014-Q3: Duality characterization of large spaces (believed false by the author)
- Statement: Let X ⊂ L²(T) with ‖·‖_2 ≤ ‖·‖_X, and let {ψ_j} be an orthonormal (or Bessel) system. Is "X is large" equivalent to the following: there is c > 0 such that for every (b_j) ≥ 0 with Σ b_j² = 1 there is f ∈ X, ‖f‖_X = 1, with Σ_j b_j|(f, ψ_j)| ≥ c?
- Status: STILL OPEN. The author believed it false, and no counterexample was found in the literature.
- Evidence: none found.
- Re-check of 2026-12-20 (`catalog/recheck/F.md`): still open. F. Lust-Piquard, J. Funct. Anal. 149 (1997) 352–376, DOI 10.1006/jfan.1997.3111 (Nazarov's reference [4]), last section: Example (c) restates the dual condition as ℓ² ⊂ E₀(X); Proposition 15 and her question (ii) (is N(g) = inf{‖f‖_X : |g| ≤ |f|} equivalent to a norm on finitely supported g) give the per-space form of the project's finite-dimensional question. She neither states nor settles the conjecture.
- Most recent confirmation of openness: none (no later work found).
- Best known results now: the forward implication is trivial. The converse holds in every case where largeness is known (P014).
- Searches done (all 2026-12-06): as for P014-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (finite-dimensional counterexample search); key difficulty=one needs spaces where the averaged dual condition holds uniformly but no single f handles all coordinates;
  suggested angle=search families of finite-dimensional normed spaces (ℓ^∞-sums, polytopal norms) numerically, using convex optimisation for the dual constant and combinatorial search for the coefficient constant.
- 2026-12-22 (project result, second pass, `targets/large-spaces-2/AUDIT.md`): status word unchanged, STILL OPEN. For complex scalars the conjecture is true if X = Y*, ψ_j ∈ Y and Y is 2-uniformly PL-convex (L^p, 2 ≤ p ≤ ∞, von Neumann algebras); for all X the dual condition gives largeness outside a set of indices of arbitrarily small mass; for homogeneous spaces on 𝕋 only the finite-dimensional core is left. For H^∞ and the disc algebra the conjecture holds by the answer to N140 (`targets/hinf-large/AUDIT.md`). Searches of 21–22 December 2026 (arXiv, Crossref, web, the list of works citing Ball's complex plank paper, one server for unrefereed preprints): no later work on the conjecture. Related, not cited before: K. M. Ball, Bull. London Math. Soc. 33 (2001), 433–442 (complex Hilbert spaces, best constant); W. J. Davis, D. J. H. Garling, N. Tomczak-Jaegermann, J. Funct. Anal. 55 (1984), 110–150.
- 2026-12-22 (project results; Theorem A of `targets/large-spaces-2/AUDIT.md`, and `targets/coefficient-problem-u/AUDIT.md`): status word unchanged, STILL OPEN. The conjecture is true for every Bessel system whose closed span in X* is isomorphic to a 2-uniformly PL-convex space (complex scalars), or to a subspace of L¹ or a 2-uniformly convex space (real scalars); so for all Bessel systems if X is C(T) or L^p, 2 ≤ p ≤ ∞, and for complex scalars if X is any C*-algebra. By the answer to P014-Q1 (N139) it is also true for X = U(𝕋) and all Bessel systems. Searches of 22 December 2026 (web; the works that cite Lust-Piquard 1997 and Davis–Garling–Tomczak-Jaegermann 1984): nothing on the conjecture.
- 2026-12-22 (project result; `targets/large-spaces-3/AUDIT.md`): status word unchanged, STILL OPEN. For every Banach space the conjecture is true up to a power of the logarithm: the dual condition with constant c gives solutions, with a uniform bound, for all 0 < a_j ≤ 1 with Σ a_j²(ln(e/a_j))^γ ≤ 1, γ > 2 + 4 log₂(1/c), and L(K) ≤ C(ln em)^{γ/2} in dimension m. Earlier results for every Banach space or for this class, now on the sheet: K. Ball, Invent. Math. 104 (1991), 535–543 (Σ a_j < ∞); Nazarov's Part 3, Proposition (X = U(𝕋), γ > 2). Searches of 22 December 2026 (arXiv, DataCite with Zenodo, two preprint servers, the works citing Lust-Piquard 1997 and Ball 1991, web): nothing on the conjecture.
- 2026-12-22 (project result; `targets/large-spaces-4/AUDIT.md`): status word unchanged, STILL OPEN. In finite dimension: if a symmetric convex body K in the Euclidean unit ball of ℝ^m satisfies the dual condition with the constant 1 − ε, ε small, then the coefficient problem is solvable in K with a norm bounded by an absolute constant as long as ln(em) ≤ exp(c₀/√ε), and with norm at most 1 + Cε^(1/8) if ln(em) ≤ exp(c₀ε^(−1/4)). The signs in the dual condition cannot be taken from a bounded list, even if the problem is solvable with norm 1. Open even for all bodies with one fixed dual constant c₁ < 1. No contribution to P014-Q4. Searches of 22 December 2026 (web; Nazarov's paper; Verreault's survey, arXiv:2203.05540): nothing on the conjecture.
- 2026-12-30 (00:50 PT; project results, `targets/duality-coefficient-problem-8/AUDIT.md` and `targets/duality-coefficient-problem-7/AUDIT.md`): status word unchanged, STILL OPEN. (1) The conjecture is equivalent to a finite-dimensional question: is L(K) bounded by a function of d(K) for symmetric convex bodies K in the Euclidean unit ball of ℝ^m, uniformly in m? P014-Q4 is no longer needed for this equivalence, and a positive answer would also settle P014-Q4. (2) The conjecture is true without a loss if the closed span of the ψ_j in X* is a UMD space, for X = C(T;Y) with a UMD space Y, and for real scalars for the self-adjoint part of every C*-algebra and for Banach lattices whose dual has cotype 2. (3) For every Banach space L(K) ≤ C d(K)⁻⁶ ln(em), C absolute, and L(K) ≤ C (ln(em))^(Cε) if d(K) ≥ 1 − ε, ε small. All with hostile audit and blind reconstruction (VALID; the bounds in (3): blind reconstruction with hints for the first one, two independent proofs for the second one). New as far as we can tell; known in special cases: Lust-Piquard 1997, Theorem 5 (finite trace); W. B. Johnson, MathOverflow 22587 (first power of the logarithm for equal weights). Searches of 29 December 2026 by the auditors (web and arXiv, one with about 14 queries, the others short; Verreault's survey; Lust-Piquard's paper): nothing on the conjecture. Open: the finite-dimensional question, even for one fixed dual constant c₁ < 1.
- 2026-12-30 (03:34 PT; project result, `targets/duality-coefficient-problem-9/AUDIT.md`): status word unchanged, STILL OPEN. The bound L(K) ≤ C(ln(em))^(Cε) for d(K) ≥ 1−ε comes from successive corrections; the game that describes this method costs at least c(ε)(ln m)^(ε/12), so the method alone cannot answer the finite-dimensional question, even for dual constants close to 1 (no lower bound for L(K) follows). If each index may be served by one of log*(m)+1 vectors, there is no loss. If d(K) is close to 1, most sign vectors are close to a fixed multiple of K. d(K₁∘K₂) ≥ d(K₁)d(K₂) for a composition of bodies, and a tensor power principle. Hostile audit VALID, blind reconstruction PROVED at level 1; new as far as we can tell (balancing games: Spencer 1977; entropy: Mendelson and Vershynin 2003). Open: the finite-dimensional question, also for one fixed dual constant c₁ < 1.

### P014-Q4: Is largeness determined by finite subsystems?
- Statement: Let X ↪ L²(T) be a Banach space and {ψ_j} an orthonormal system. Suppose there is C such that for every finite J and every (a_j)_{j∈J} with Σ a_j² = 1, some F ∈ X with ‖F‖_X ≤ C satisfies |(F, ψ_j)| ≥ a_j for j ∈ J. Must X be large for the whole system?
- Status: STILL OPEN.
- Evidence: none found in the literature. My remark: the answer is yes whenever the unit ball of X is closed in L² (e.g. L^p with 2 ≤ p ≤ ∞, or H^∞):
  - take F_N for J = {1, …, N}; since ‖F_N‖_2 ≤ C, a subsequence converges weakly in L²;
  - the limit F lies in the C-ball of X (a convex L²-closed set is weakly closed) and satisfies |(F, ψ_j)| ≥ a_j for every j;
  - so the question only concerns spaces such as C(T), U(𝕋) or the disc algebra, whose balls are not L²-closed. For C(T), P014 does it by hand.
- Most recent confirmation of openness: none (no later work found).
- Best known results now: yes for C(T) (P014), and for spaces with L²-closed unit balls (my remark above).
- Searches done (all 2026-12-06): as for P014-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=passing from the L²-closure of the ball (e.g. L^∞ for C(T)) back to X needs an approximation principle specific to X;
  suggested angle=adapt the C(T) argument of P014 (finite convex hulls of the truncation ball plus a weighted Bang functional) to U(𝕋) and the disc algebra; or build a counterexample in a space whose ball is L²-dense in a larger L²-closed ball but lacks a uniform approximation property.
- 2026-12-22 (project result, second pass, `targets/large-spaces-2/AUDIT.md`): status word unchanged, STILL OPEN. For homogeneous Banach spaces on 𝕋 finite largeness implies largeness if it is stable under small perturbations of the system; so a uniform constant for all finite Bessel systems with ∫|ψ_j| ≥ β′ gives largeness for all infinite ones with ∫|ψ_j| ≥ β > β′. For the disc algebra the answer is yes for all Bessel systems, by the answer to N140; for the characters it is yes in every homogeneous space (known argument, on the sheet). Open for a single general system, already for U(𝕋).
- 2026-12-22 (project results; Theorem A of `targets/large-spaces-2/AUDIT.md`, and `targets/coefficient-problem-u/AUDIT.md`; the last sentence of the line above is outdated): status word unchanged, STILL OPEN. The answer is yes if the closed span of the ψ_j in X* is of the kind described in the last line of P014-Q3; so for all Bessel systems if X is C(T) or a quotient of C(T), and for complex scalars if X is any C*-algebra. For X = U(𝕋) it is yes for all Bessel systems, by the answer to P014-Q1 (N139). Open for general spaces.
- 2026-12-22 (project result; `targets/large-spaces-3/AUDIT.md`): status word unchanged, STILL OPEN. For every Banach space the answer is yes up to a power of the logarithm: if all finite subsystems are solvable with norm at most C₀, the whole system is solvable for all 0 < a_j ≤ 1 with Σ a_j²(ln(e/a_j))^γ < ∞, γ > 2 + 4 log₂ C₀. It is yes without a loss if the finite largeness comes from uniformly bounded operators from duals of 2-uniformly PL-convex spaces (complex scalars), and false without Bessel's inequality (example in ℝ ⊕ c₀). Searches as for P014-Q3.
- 2026-12-29 (project result, `targets/sidon-spectra-uniform/AUDIT.md`): status word unchanged, STILL OPEN. For every Banach space finite largeness gives two functions F, F′ with max(|(F, ψ_j)|, |(F′, ψ_j)|) ≥ a_j for all j, the second one with arbitrarily small norm (hostile audit and blind reconstruction VALID; elementary; new as far as we can tell). Open: one function. Sheet N142, item (x); paper `paper/coefficient-problem-banach`, version 2.1, Section 8 (paper final).
- 2026-12-30 (00:50 PT; project results, `targets/duality-coefficient-problem-8/AUDIT.md` and `targets/duality-coefficient-problem-7/AUDIT.md`): status word unchanged, STILL OPEN. A positive answer to the finite-dimensional question named in the last line of P014-Q3 would give a positive answer here, too. The answer is yes without a loss, with one function, if the closed span of the ψ_j in X* is reflexive; if for every target one sequence of signs from a countable list serves all finite subsystems; for systems of eigenvectors of weakly compact operators that tend to the identity (for example eigenfunctions of the Laplacian on a closed manifold and closed subspaces of C(T) that are invariant under the heat semigroup); and for the spaces in (2) of that line. Hostile audit and blind reconstruction VALID; new as far as we can tell, by extension of known arguments (convergent convex series; multipliers with slowly decreasing coefficients). Open for general spaces, for instance for C_Λ ⊂ C(𝕋) with systems whose elements mix infinitely many frequencies.
- 2026-12-30 (03:34 PT; project result, `targets/duality-coefficient-problem-8/AUDIT.md` and `targets/duality-coefficient-problem-9/AUDIT.md`): status word unchanged, STILL OPEN. If all finite subsystems are solvable with norm at most C₀ ≤ 1/(1−ε), ε small, then the whole system is solvable in X for all (a_j) with Σ a_j² (ln(e/a_j))^(Cε) < ∞, for every Banach space (one proof, read line by line by two further readers, no blind reconstruction); before, the exponent was C√ε (Theorem 8 of `paper/coefficient-problem-banach`). For no C₀ > 1 it is known whether every such space is large.

### P022-Q1: Bounding the Bang degree by the degree or by the Bernstein degree
- Statement: Bound the Bang degree 𝔫_f of a polynomial of degree d (in a suitable Denjoy–Carleman normalization) by a function of d. Likewise, bound the Bang degree of a function analytic and bounded in a neighbourhood G of [0, 1] by a function of its Bernstein degree 𝔅_f([0,1], G) = log(‖f‖_G/‖f‖_{[0,1]}).
- Status: UNCLEAR. The question is underspecified (the answer depends on the normalization), and its crude form has an elementary answer.
- Evidence:
  - A. Rainer, "Effective quasianalytic Remez inequalities on tame sets", arXiv:2606.08183 (2026):
    - uses a variant D_μ(b) of the Bang degree (Definition 2.5; Remark 2.7 compares it with the notion of [NSV04] = P022);
    - states: "The Bang degree is however not a generalization of the polynomial degree and the analogy between the two is limited" (Example 1.4, x^k/k!);
    - Appendix A treats the analytic weight.
  - A. Rainer, "Bézout bounds and rational points on quasianalytic graphs", arXiv:2610.21725 (2026), also uses the Bang degree. Neither paper bounds the Bang degree of polynomials by the degree.
  - My remarks:
    - (i) In a fixed class, f(x) = εx has degree 1 but 𝔫_f ≈ e^{e/r}log(1/ε) → ∞ (Cauchy class M_j = j!r^{−j}). So no bound by the degree alone exists unless ‖f‖ is normalized.
    - (ii) Normalize ‖f‖_G = 1, where G is the r-neighbourhood of [0, 1], and use M_j = j!r^{−j} (Cauchy estimates). Then the definition gives 𝔫_f < (𝔅_f + 2)e^{e/r}. For polynomials, 𝔅_P ≤ C_r·deg P (Bernstein–Walsh). So the crude question has a linear answer; only sharp constants remain, and these are not formulated.
- Most recent confirmation of openness: Rainer, arXiv:2606.08183 (2026), quoted above (the analogy is "limited").
- Best known results now: 𝔫_f < (𝔅_f + 2)e^{e/r} under the normalization in (ii) (my remark). Rainer's Appendix A gives explicit Bang degrees for the analytic weight.
- Searches done (all 2026-12-06):
  - OpenAlex cites:W1902737501 (P022; 34; titles scanned, which found Rainer 2026).
  - arXiv abs:"Bang degree" (2: Rainer arXiv:2606.08183 and arXiv:2610.21725).
  - WebSearch "Bang degree quasianalytic Remez inequality polynomial degree" (5, paraphrased).
- Attack assessment: precision=vague; tractability in a 2-day intense effort=medium (once a sharp version is formulated); key difficulty=the problem must first be made precise (class, normalization);
  suggested angle=fix the Cauchy-class normalization of (ii) and ask for the optimal K(r) in 𝔫_P ≤ K(r)·deg P, testing Chebyshev polynomials as extremals.

### P022-Q2: Calculus of the Bang degree
- Statement: Estimate 𝔫_{f+g}, 𝔫_{fg}, 𝔫_{f/g} and 𝔫_{f′} in terms of 𝔫_f and 𝔫_g, for f and g in a fixed (or modified) Denjoy–Carleman class.
- Status: UNCLEAR (vague, and the naive forms fail).
- Evidence:
  - Rainer, arXiv:2606.08183, Lemma 2.8: for the shifted weight μ_{+i} (the class of i-th derivatives), D_{μ+i}(b) = D_μ(e^{−i}b) − i. This is a bookkeeping rule, not a bound of 𝔫_{f′} by 𝔫_f.
  - My remark: no bound of 𝔫_{f′} by 𝔫_f alone exists. For f = ½ + εx (Cauchy class), 𝔫_f is bounded independently of ε while 𝔫_{f′} ≈ e^{e/r}log(1/(εr)) → ∞.
  - Similarly, f = x and g = −x + εx² have bounded Bang degrees while 𝔫_{f+g} → ∞.
- Most recent confirmation of openness: Rainer (2026) has only the shift rule above.
- Best known results now: the shift rule of Rainer's Lemma 2.8.
- Searches done (all 2026-12-06): as for P022-Q1.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=cancellation makes sums and derivatives uncontrollable without lower bounds on norms;
  suggested angle=formulate the calculus for normalized quantities (e.g. relative to ‖f‖_{[0,1]}), where the Remez-type inequality of P022 (Theorem B) controls cancellation.
- 2026-12-22 (project; hostile audit and blind reconstruction VALID): answered in the natural reading. Rules for products (regular classes), quotients (classes closed under division, denominators bounded away from 0), derivatives (both directions) and linear combinations (through the Wronskian); sheet N144, `targets/bang-degree-2/AUDIT.md`. Literature added: Novikov–Yakovenko, J. London Math. Soc. 56 (1997), Theorems 4, 4′, Lemmas 3, 4 (the rules for the Bernstein degree); Rainer, arXiv:2606.08183, Corollary 1.15 (inequality of Markov type). Literature status unchanged (UNCLEAR).

### P022-Q3: Invariance of the Bang degree under real-analytic diffeomorphisms
- Statement: For a real-analytic diffeomorphism φ of [0, 1], is 𝔫_{f∘φ} ≤ C(φ)𝔫_f + C′(φ), with f∘φ taken in a suitably modified Denjoy–Carleman class?
- Status: UNCLEAR (the target class for f∘φ is not specified; no work found).
- Evidence: Closure of Denjoy–Carleman classes under analytic changes of variable is classical for log-convex weights, but no estimate of the Bang degree under composition was found. Rainer (2026) does not treat it.
- Most recent confirmation of openness: none.
- Best known results now: none.
- Searches done (all 2026-12-06): as for P022-Q1.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=medium once made precise (Faà di Bruno estimates); key difficulty=choosing the modified class so that both sides are comparable;
  suggested angle=use the Cauchy-class normalization of P022-Q1 (ii), where 𝔫 is comparable to 𝔅, and the Bernstein degree is quasi-invariant under analytic changes of variable (G ↦ φ(G)).
- 2026-12-22 (project; hostile audit and blind reconstruction VALID): answered in the natural reading. The Bang degree of f∘φ is always bounded in terms of that of f (class with K·max(A(j), j)); for all weights with M_(i+j)/(i+j)! ≥ (M_i/i!)(M_j/j!), and whenever A(j)/j is bounded or tends to ∞, a linear bound holds in some admissible class iff sup A(j)/j < ∞; for the other weights both cases occur, for every φ. Open: a criterion for them. Sheet N145, `targets/bang-degree-2/AUDIT.md`. Literature status unchanged (UNCLEAR).

### P026-Q1: Level sets of logarithmic potentials and the "ideal" bound |E|^c
- Statement: Let u = ∫ log|z − ζ| dμ(ζ) + const with μ ≥ 0 compactly supported and μ(ℂ) ≤ 1, u ≤ 0 on [0, 1], and u ≤ −δ on E ⊂ [0, 1]. Is |{x ∈ [0, 1] : u(x) ≤ −cδ}| ≥ |E|^c for 0 < c < 1? In corrected form: is it ≥ κ(c)|E|^c with κ(c) > 0?
- Status: STILL OPEN for the corrected form. The literal "ideal" bound |E|^c is false (my remark below).
- Evidence:
  - My remark, a counterexample to the literal bound: u(x) = ½log(4x(1−x)) = ½log|P| with P(x) = 4x(1 − x) (masses ½ at 0 and 1, max_{[0,1]} u = 0).
    - |{u ≤ −δ}| = (e^{−2δ}/2)(1 + o(1)) and |{u ≤ −cδ}| = (e^{−2cδ}/2)(1 + o(1)).
    - So |{u ≤ −cδ}|/|{u ≤ −δ}|^c → 2^{c−1} < 1 as δ → ∞. mpmath gives 0.7071 for c = ½ and δ = 12.
  - Unequal masses make it worse (my check). Masses m ∈ (½, 1) at 0 and 1 − m at 1 give the limit e^{−H(m)(1−c)/m}, where H(m) is the binary entropy. For c = ½, mpmath gives 0.518 (m = 0.52, δ = 60), and 0.488 when the second mass is moved to 0.83 (m = 0.52, δ = 60). So κ(½) ≤ 0.49.
  - P026 itself expects |E|^{c+ε} from its polynomial comparison lemma. No later work on this problem was found: OpenAlex lists 4 citing works of P026, none about level sets of potentials.
- Most recent confirmation of openness: none found.
- Best known results now:
  - For u = (1/n)log|P| with ‖P‖_{[−1,1]} = 1: |𝓔_P(tδ)| ≥ |𝓔_P(δ)|^{t+γ} once |𝓔_P(δ)| is small (P026 comparison lemma).
  - The literal |E|^c fails at least by the constant factors above.
- Searches done (all 2026-12-06):
  - OpenAlex cites:W1784963091 (P026; 4).
  - arXiv abs:"logarithmic potential" AND abs:"sublevel" (0); abs:Remez AND abs:subharmonic (0).
  - WebSearch "sublevel sets logarithmic potential length lower bound |E|^c Remez potential" (4, paraphrased).
- Attack assessment: precision=precise (in the corrected form ≥ κ(c)|E|^c); tractability in a 2-day intense effort=medium; key difficulty=the deepest part of the sublevel set can sit near an atom whose background potential is raised by the other masses, so the loss must be controlled over all scales;
  suggested angle=reduce to finitely many atoms and use the two-constants theorem locally: a dip of depth (1−c)δ inside {u ≤ −cδ} forces local mass m with (1−c)δ ≤ m·log(C|{u ≤ −cδ}|/|{u ≤ −δ}|). Bound the background offset by the entropy-type quantity seen in the examples, and first run a numerical search for configurations with ratio → 0.

### P026-Q2: Disc version with capacity
- Statement: For u as in P026-Q1, with u ≤ 0 on 𝔻 and u ≤ −δ on E ⊂ 𝔻, is cap{z ∈ 𝔻 : u(z) ≤ −cδ} ≥ (cap E)^c, or a similar power bound?
- Status: UNCLEAR (vague: "or a similar power bound").
- Evidence: No literature was found. My remark: without the restriction to 𝔻 the ideal bound holds for finitely many atoms.
  - Write u = U_μ − M with m = μ(ℂ) and μ finite atomic. Then (u + t)/m is the Green function of the complement of {z ∈ ℂ : u ≤ −t}, so cap{u ≤ −t} = e^{(M−t)/m} exactly.
  - M ≥ max_𝔻 U_μ ≥ ∫ log⁺|ζ| dμ ≥ 0, by Jensen's formula on the unit circle.
  - Hence cap{u ≤ −cδ} = e^{(M−cδ)/m} ≥ e^{c(M−δ)/m} ≥ (cap E)^c.
  - The open part is therefore the truncation to 𝔻 (sublevel sets near atoms on or close to ∂𝔻) and the passage to non-atomic μ.
- Most recent confirmation of openness: none.
- Best known results now: the untruncated atomic case above (my remark).
- Searches done (all 2026-12-06): as for P026-Q1.
- Attack assessment: precision=vague; tractability in a 2-day intense effort=medium (the capacity version is much closer to exact formulas than P026-Q1); key difficulty=truncation to 𝔻 destroys the exact lemniscate formula;
  suggested angle=prove the truncated version up to a constant factor, using half-disc comparison near boundary atoms.
- Update (2026-12-21 23:37 PT): solved by this project in the precise form (logarithmic potentials, δ ≥ δ₀, small cap E): cap{z ∈ 𝔻 : u ≤ −cδ} ≥ k (cap E)^c min{1, δ/log(1/cap E)}^{1−c} with an absolute constant k, hence ≥ (cap E)^{c+ε}; the exact order is known, and the ideal bound (cap E)^c is false even up to constants. Sheet N147, `targets/disc-capacity-2/AUDIT.md`. No answer in the literature was found; status word unchanged (UNCLEAR).

### P026-Q3: Constructive proof and sharp quantitative form of Beurling's theorem
- Statement: Give a proof by constructive function theory of Beurling's theorem (the Bernstein class 𝓕_{e_n} = {f ∈ C[−1, 1] : E_n(f) ≤ e_n} ∖ {0} contains no function vanishing on a set of positive measure if and only if Σ log⁻(e_n)/n² = ∞), together with a quantitative version "in a sharp form".
- Status: UNCLEAR (programmatic; "sharp form" is unspecified).
- Evidence: Rainer's 2026 papers (arXiv:2606.08183, arXiv:2610.21725) give effective Remez inequalities for quasianalytic Denjoy–Carleman classes, not for Bernstein classes 𝓕_{e_n}. No constructive proof of Beurling's theorem was found.
- Most recent confirmation of openness: none.
- Best known results now: P026 Theorem A (very lacunary sequences); Beurling's qualitative theorem.
- Searches done (all 2026-12-06):
  - OpenAlex cites:W1784963091 (4).
  - arXiv abs:"Bernstein classes" AND abs:quasianalytic (2: P022 and P026 themselves, arXiv:math/0208233 and arXiv:math/0301217).
  - WebSearch "constructive proof Beurling quasianalyticity theorem best approximation E_n(f) Bernstein class" (5, paraphrased).
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=there is no explicit target inequality;
  suggested angle=take as sharp target a Remez inequality for 𝓕_{e_n} whose exponent is governed by Σ_{n≤N} log⁻(e_n)/n², and test it on lacunary examples.

### P017 (note; no catalogued question): open remarks in the 1995 preprint of the complete Turán lemma on 𝕋
- Statement: Two remarks, made only in the preprint:
  - (i) An analogue of the theorem for exponential polynomials with real frequencies on an interval I and sets E close to I: ‖p‖_{L^q(I)} ≤ e^{A(n−1)φ(ε)}‖p‖_{L^q(E)} with φ(ε) → 0, where ε = μ(I ∖ E)/μ(I).
  - (ii) The case q > 2 with μ(𝕋 ∖ E) < log n/n on 𝕋.
- Status: UNCLEAR (not counted). The zbMATH review states no open problem. The two items are closing remarks of the 1995 preprint, which may not be in the published version.
- Evidence:
  - zbMATH 0991.42001 (read through the API) summarizes the theorem (q ∈ [0, 2], factor e^{A(n−1)μ(𝕋∖E)}) and mentions no open problem.
  - The preprint (dated 1995 on the author's preprint page) ends with:
    - "I have no idea how to get the good estimate for arbitrary exponential polynomials and sets E close to the whole interval I".
    - For q > 2 and μ(E) > 1 − log n/n: "I cannot prove as sharp estimates". The author does answer the bounded-constant question: one needs μ(𝕋 ∖ E) ≤ Const/n^{q/2} for 2 < q < ∞ and μ(𝕋 ∖ E) ≤ e^{−const n} for q = ∞.
  - My remark on (i): on intervals, a bound linear in ε is impossible. Frequencies tending to 0 give algebraic polynomials, and removing an end piece of relative length ε gives the ratio T_{n−1}((1+ε)/(1−ε)) ≈ ½e^{2(n−1)√ε}. So the right target is e^{A(n−1)√ε}, a Remez-type bound for exponential sums; I found no proof of it for complex coefficients. (Addition of 29 December 2026: for q = ∞ this can be true only with a further factor such as a power of n, or for large n; for all n at once it contradicts the threshold μ ≤ e^{−const n} of remark (ii).)
- Most recent confirmation of openness: none (the citing works of P017 quote only the theorem on 𝕋 for q ≤ 2).
- Best known results now: on intervals, Nazarov's (Aμ(I)/μ(E))^{n−1} (P005), which tends to A^{n−1} rather than 1 as ε → 0. For q > 2, the threshold result quoted above.
- Searches done (all 2026-12-06):
  - zbMATH API, document 0991.42001 (1).
  - OpenAlex cites:W2115704532 (20; titles scanned).
  - Web-archive snapshots of the author's preprint page; preprint source read.
  - WebSearch "Remez type inequality exponential sums real frequencies exp(c n sqrt(epsilon))" (5, nothing relevant); one further WebSearch on the P017 title (paraphrased, 3).
- Attack assessment: precision=semi; tractability in a 2-day intense effort=medium for (i) in the form e^{A(n−1)√ε}; key difficulty=complex exponentials are not a Chebyshev system;
  suggested angle=combine Nazarov's argument on 𝕋 (q = 2) with periodization of I and the algebraic Remez extremal near the endpoints.

- Correction (2026-12-06, link check): Sartori's locators are Theorem 4.3 and Appendix A in arXiv:2101.06985 (latest version, 2022); the earlier 'Theorem 2.6 / Appendix B / Theorem B.1' did not match it.
- **Update 2026-12-29 (17:56 PT):** remark (i) is answered by this project in the form asked for, with φ(ε) → 0: ‖p‖_(L^q(I)) ≤ e^(C_q·ψ(ε)·n)·‖p‖_(L^q(E)) for all 0 < q ≤ ∞, all real frequencies and all measurable E ⊂ I with μ(I∖E) = ε·μ(I), ε ≤ 1/10, where ψ(ε) = (log log(1/ε))²/log(1/ε) (`targets/small-exceptional-sets/AUDIT.md`, sheet N234). With the normalized norm over E the constant does not depend on q, and n can be replaced by n − 1; for q = 0 the exponent is linear in ε (`paper/small-exceptional-sets`, Proposition 8.3). For q = ∞ and all n at once the rate is optimal up to the factor (log log(1/ε))², because remark (ii) implies φ(ε) ≥ c/log(1/ε) (ibid., (1.6), with proof). The Remez-type rate √ε is not proved; for q = ∞ it is false for all n at once without a further factor. Remark (ii) for q = ∞ is carried over to the interval and to all real frequencies: the quotient of the norms stays bounded if ε ≤ e^(−const n) (ibid., Proposition 8.2), and the sums used for (1.6) show that a condition of this kind is necessary. For 2 < q < ∞ remark (ii) is not touched.
