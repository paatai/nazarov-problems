# Status — paper/wat-conjecture

- Targets: wat-conjecture (problems **N166** and **N228**).
  - N166: the WAT Conjecture of Nazarov and Shapiro, *On the Toeplitzness of composition operators*, Complex Var. Elliptic Equ.
    52 (2007). The paper quotes it verbatim from §2, immediately after Proposition 2.1 (p. 8 of the authors' preprint dated
    December 1, 2005; `data/pdf/P044.txt`, line 373). It also quotes the sufficient condition from §2, after the proof of
    Theorem 2.2 (p. 10 of the preprint; `data/pdf/P044.txt`, lines 505–507).
  - N228: Shapiro's question, quoted verbatim from Nazarov's "Unsolved problems" page, problem 10 (anchor `#pr10`), archived
    copy of 28 August 2008 (`data/pdf/W001/unsolvedbody_20080828.html`, lines 168–176).
- Answer, with the scope of `targets/wat-conjecture/AUDIT.md` (coordinator's verdict VERIFIED): **N166 SOLVED, N228 SOLVED.**
  - Theorem A: for every holomorphic self-map φ of 𝔻 that is not a rotation, λ₀ = ψ_*(m|_E) is absolutely continuous, where
    E = {|φ| = 1} (radial limits) and ψ = ζ̄φ. Hence [z^{n−k}]φⁿ → 0 for every k, so C_φ is WAT with asymptotic symbol 0.
  - Corollary B: ∫ fⁿ ζ̄ⁿ dm → 0 for every f with |f| ≤ 1 that is not a rotation. Read literally, Shapiro's question (which excludes
    only the identity) has a negative answer for the rotations ωz with ω ≠ 1. The paper says this in §1.1, and that rotations are
    the only exceptions.
  - No rate of decay is claimed in general. Rates are listed as open (§9).
- Paper: `main.tex` / `main.pdf`, **revision 3, 12 pp.**, titled "The WAT conjecture for composition operators" (md5 as in "Status").
  - `main.tex` md5 6513adb26ac2bb355ad99d88e55bae03, `main.pdf` md5 24e420ded2d86535b487fb813b14fa59.
  - The audited original was `main.tex` md5 c045b9bd289e06dec322ae5cc7604024 and `main.pdf` md5
    d29c7ab1d52c2e3bf102b13ecca8d554. The changes are listed fix by fix in `REVISIONS.md`.
  - The author line is "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). The PDF Author is "Curated by Paata Ivanisvili",
    and Creator and Producer are empty. hyperref is loaded with `hidelinks,hypertexnames=false`.
  - Built with three pdflatex passes: no errors, no warnings, no undefined references, no overfull boxes. There are three
    underfull boxes in bibliography entries (badness 1117, 2035, 1242). Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection).
  - Structure:
    - §1: the conjecture and Shapiro's question (verbatim), known results, results, idea of the proof, credit and novelty;
    - §2: notation, boundary values, the classical theorems (F1)–(F6) with hypotheses and references, the Julia quotient
      (Lemma 2.2);
    - §3: the reduction of Nazarov and Shapiro (Lemma 3.1, Corollary 3.2) and Proposition 3.3 (k = 0 suffices, map by map);
    - §4: the set E_fin = {β < ∞} (Lemmas 4.1, 4.2, 4.4, Theorem 4.5, Remark 4.6);
    - §5: the set O_> = {β > 1} (Lemmas 5.1–5.3, Theorem 5.4, Remarks 5.5–5.6);
    - §6: proof of Theorem A and Corollary B; Remark 6.1; Proposition 6.2 (coefficients of index νn − k);
    - §7: rates (Proposition 7.1, Example 7.2, Proposition 7.3, Remark 7.4, Example 7.5, Remark 7.6);
    - §8: the Clark measure reformulation (Proposition 8.1);
    - §9: open questions (rates; other settings);
    - Appendix A: numerical checks (evidence only).
- Written from `targets/wat-conjecture/`: `NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md` (W1–W4), and the outputs in `code_A/`, `code_audit/`, `code_blind/`.
  - Required fixes:
    - R4 (wording of Theorem 3): Theorem 5.4(a) states only the bound ψ_*(m|_{E∩K}) ≤ C_K m for each compact K ⊂ O_>
      (the "per-arc" bound of the task).
      Remark 5.5(i) says explicitly that local boundedness of the density on the target circle is false, with the automorphism
      example of the blind reconstruction (Remark 6.4 there): the density has an inverse square-root singularity at
      ψ(e^{iθ₊}), θ₊ = arccos a.
    - R1 (Remark 3.3): corrected as Remark 5.6, via J_φ(z) = 1 + |z|(1 − |g(z)|)/(1 − |z|) with g = φ/z and the Schwarz–Pick
      bound (2.1). This gives β ≥ 1 + (1 − |φ′(0)|)/(1 + |φ′(0)|) > 1 on 𝕋.
    - R3 (numerics): Appendix A separates exact densities (computed by Newton's method in `code/lowner_sharp.py`) from 512-bin
      histogram averages (`code/lowner_check.py`, random-zero Blaschke products). The latter are called bin averages, and the
      appendix says the exact density may be unbounded near critical values. The appendix opens with "evidence only; no result
      of the paper depends on them".
    - R2 (Remark 2.5): kept, with proofs, as Remark 4.6(a)–(c).
  - Classical theorems are stated with their hypotheses in §2.3: (F1) Fatou's theorem and the Poisson representation;
    (F2) Julia–Carathéodory; (F3) Lusin–Privalov; (F4) Löwner's lemma (stated, but the local version Lemma 5.3 is proved in
    full); (F5) Lusin and Egorov; (F6) Riemann–Lebesgue. The band property of Rajchman measures is proved inside
    Proposition 3.3. The Schwarz–Pick consequence (2.1) is proved in two lines.
  - The lens map (Lemma 5.2) is the explicit Möbius–power–Cayley construction of the blind reconstruction (its Lemma 6.2), so no
    Carathéodory extension or reflection theorem is cited. The proof of Lemma 5.3 follows the constructor (continuous f, then
    open sets, then Borel sets by outer regularity).
  - Literature tags: the reduction (Lemma 3.1, Corollary 3.2) is credited to Nazarov–Shapiro. Proposition 8.1(b) is KNOWN
    (Lagrange inversion, [Ge, (2.1.4)], checked). The case φ(0) = 0 of Theorem 5.4 is called known in substance (Löwner's
    argument applied to φ/z). Theorem A and Corollary B are "new as far as we can tell", based on the hostile audit's literature
    search (21 works citing [NS], none claiming the conjecture or k = 0) and on the statements that the problem is open in
    [Sh3, p. 137], [Sh4] and [AK2, p. 2].
- Not claimed: any rate of decay for general φ; any statement about strong asymptotic Toeplitzness; the torus case d ≥ 2.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md`: the hostile audit together with the blind
reconstruction W1–W4. "BEYOND" means beyond the verified list: these items need a check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quotes of the WAT Conjecture [NS, §2], the sufficient condition [NS, p. 10 of the preprint], Shapiro's question [Na, problem 10] | from the sources (`data/pdf/P044.txt`; `data/pdf/W001/unsolvedbody_20080828.html`) |
| §1.1 | Shapiro's question read literally fails for ωz, ω ≠ 1 | elementary (c_n = ωⁿ) |
| §1.2 | Known results: [NS] Remark (c) (nontrivial rotations only), Prop. 2.1, Prop. 3.1, Prop. 2.3 (open set V), Cor. 2.4, Thm. 2.2; \widehat{φⁿ}(n) = φ′(0)ⁿ as a direct observation; [Sh2] ((C, α) means, see [Shy, §1]); mean squares from the proof of [NS, Thm. 2.2] (see [Shy, (2)], [AK2, (1.2)]); [Shy], [AK1], [AK2] averaged rates; open-problem statements [Sh3, p. 137], [Sh4], [AK2, p. 2] | checked against `P044.txt`, the arXiv PDF of [AK2], the web PDF of [Sh4] and the author-hosted offprint of [Sh3] (p. 137); wording corrected in revision 1 (audit 1 C-1 to C-4, C-6; audit 2 C1 to C4) |
| Thm A | λ₀ ≪ m for every non-rotation; (b) WAT with symbol 0 | NEW as far as we can tell; verified (Main Theorem of the constructor; AUDIT.md) |
| Thm A(a) | ∫ φⁿ ζ̄ⁿ g dm → 0 for every g ∈ L¹(m) | BEYOND (two lines from λ_g ≪ λ₀ ≪ m) |
| Cor B | Shapiro's question: positive exactly for non-rotations | verified (N228 SOLVED); the treatment of unimodular constants is elementary |
| (2.1) | 1 − \|g(z)\| ≥ (1 − \|z\|)(1 − \|a\|)/(1 + \|a\|\|z\|), a = g(0), with a two-line proof | standard; proof as written BEYOND |
| Lemma 2.2 | β lower semicontinuous (with the neighbourhood form), O_> open, E_fin Borel ⊂ E, φ′ = βζ̄φ on E_fin, E ⊂ E_fin ∪ (E ∩ O_>) | verified (constructor F1, §3; blind §3) |
| Lemma 3.1, Cor 3.2 | NS reduction, with general g ∈ L¹ | KNOWN ([NS, proof of Thm 2.2]); the g ∈ L¹ form is BEYOND (trivial) |
| Prop 3.3 | (i) k = 0 decay ⟺ (ii) λ₀ Rajchman ⟺ (iii) all λ_g Rajchman ⟺ (iv) all diagonals decay | verified for k-diagonals (constructor Thm 1: new, elementary); the L¹(m) form of (iii), (iv) BEYOND |
| Remark 3.4 | After Theorem A, Prop 3.3 adds nothing on H²; Shayya's measure exists only for k = 0 [AK2, §1] | the [AK2] statement checked against its arXiv PDF |
| Lemma 4.1 | {β = 1} ∩ E_fin is null unless φ is a rotation (Lusin–Privalov applied to zφ′ − φ) | verified (constructor Lemma 2.1) |
| Lemma 4.2 | Relative differentiability on Lusin–Egorov compacta | verified (constructor Lemma 2.2) |
| Lemma 4.4 | Lower-Lipschitz criterion for f_*(m\|_K) ≪ m | verified (constructor Lemma 2.3; blind Lemma 5.3); the written covering argument (constant d/4) is BEYOND |
| Thm 4.5 | ψ_*(m\|_{E_fin}) ≪ m for non-rotations | verified (constructor Thm 2) |
| Remark 4.6 | (a) the setting of [NS, Prop. 2.3, Cor. 2.4] (analytic continuation across an open set V); (b) φ′ in the Nevanlinna class; (c) Blaschke products with Σ(1 − \|z_n\|)^a < ∞, a < 1/2: β < ∞ a.e. on E | statements from constructor Remark 2.5 (hostile R2); the written proofs, in particular β ≤ 8Σ_n(1 − \|z_n\|²)/\|ζ − z_n\|² in (c), are BEYOND |
| Lemma 5.1 | Near ζ₀ ∈ O_>, J > c > 1 on a lens G, so ψ = φ/z maps G into 𝔻 | verified (constructor Lemma 3.1) |
| Lemma 5.2 | Explicit conformal map of 𝔻 onto the lens, extending across the arc; change of variables; nontangential approach | verified (blind Lemma 6.2); the written proof is BEYOND as worded |
| Lemma 5.3 | Local Löwner lemma: m(E ∩ L′ ∩ ψ⁻¹(B)) ≤ M(L′)(1 + \|g(0)\|)/(1 − \|g(0)\|) m(B) | NEW as far as we can tell (local form of a classical argument); verified (constructor Lemma 3.2; blind §1.1) |
| Thm 5.4 | (a) bound ψ_*(m\|_{E∩K}) ≤ C_K m for each compact K ⊂ O_>; (b) ψ_*(m\|_{E∩O_>}) ≪ m | verified with the R4 wording (constructor Thm 3; blind W4) |
| Remark 5.5 | (i) target-side local boundedness is false (automorphism, inverse square-root singularity); (ii) constants may be large | (i) from the blind reconstruction (Remark 6.4 there, with its numerics); the explicit formulas for β and dβ/dθ are BEYOND as written |
| Remark 5.6 | φ(0) = 0: β ≥ 1 + (1 − \|φ′(0)\|)/(1 + \|φ′(0)\|), λ₀ ≤ (1 + \|φ′(0)\|)/(1 − \|φ′(0)\|) m | R1 (hostile); known in substance |
| Remark 6.1 | Non-rotation hypothesis used only in Lemma 4.1 | verified (constructor Remark 4.1) |
| Prop 6.2 | For ν ≥ 1 and φ ≠ cz^ν: (ψ_ν)_*(m\|_E) ≪ m, so [z^{νn−k}]φⁿ → 0 | BEYOND |
| Prop 7.1 | β > 1 on all of 𝕋 ⟹ \|[z^{n−k}]φⁿ\| ≤ r^k qⁿ, q < 1; and λ₀ ≤ Cm | BEYOND (from blind Remark 9.1, not in the constructor's list) |
| Example 7.2 | (a) φ(0) = 0; (b) S_w: β = 2w/\|1 − ζ\|² off 1, β(1) = ∞, so exponential decay for w > 2, and {β ≤ 1} ≠ ∅ for w ≤ 2; [Sh4] proves O(n^{−1/2}) for w = 1 | (b) BEYOND; the [Sh4] statement checked against the web PDF |
| Prop 7.3 | Lacunary products: exact formula c_n = (∏_{k>K} a_k)ⁿ[zⁿ]P_Kⁿ and \|c_n\| ≤ e^{−N_K τ_K}; β ≥ sup_k N_k(1 − a_k)/(1 + a_k) | coefficient bound verified (constructor Prop 5.1: new, elementary); the convergence argument and the β bound are BEYOND |
| Remark 7.4 | The bounds of Prop 7.3 tend to 0 only if sup_k N_k(1 − a_k) = ∞, and then β ≡ ∞ and Prop 7.1 gives exponential decay | BEYOND (new observation; it limits the interest of Prop 7.3) |
| Example 7.5 | B = ∏ M_{s_k}(z^{2^k}), s_k = 1 − 1/k²: a Blaschke product (inner by Jensen's inequality, with no singular inner factor), zeros dense on 𝕋, \|c_n\| ≤ exp(−n/(2 log₂(2n))) | verified (constructor Example 5.1′); the facts β ≡ ∞, E_fin = ∅, λ₀ ≤ Cm and exponential decay are BEYOND; the sentence proving that the singular inner factor is trivial was added in revision 1 (audit 2 M1, its text) |
| Remark 7.6 | Expected rates near critical points (n^{−1/2}; n^{−1/3} for S₂) | heuristic, tagged "We do not prove these rates"; numerics in Appendix A |
| Prop 8.1 | (a) \|Θ\| < 1; (b) Σc_n wⁿ = 1/(1 − Θ); (c) Clark measure σ = λ̄₀ + ρ, ρ ≪ m, σ̂(n) = c_n; (d) σ Rajchman ⟺ c_n → 0, σ ≪ m ⟺ λ₀ ≪ m; Θ never inner for non-rotations | (b) KNOWN (Lagrange inversion); (a), (c), (d) verified (constructor Prop 5.2); the proof of (a) via the Schwarz lemma and the written proof that Θ is not inner are BEYOND as written |
| §9 | Open questions (1)–(3); φ_t(z) = z(z + t)/(1 + tz) has c_n = tⁿ; Shayya's torus conjecture for d = 1 follows from Prop 6.2 | the example is elementary ([NS, Prop. 2.1]); the d = 1 reduction is BEYOND; both paper audits checked the formulation of Shayya's conjecture against [Shy] itself (p. 3638) |
| Appendix A | Table 1, the S_w values (Laguerre closed form, DLMF 18.12.13), exact and histogram densities, automorphism blow-up, Clark identity | evidence only; numbers copied from the outputs in `code/` |

## Statements beyond the verified list (each needs a check by the paper audits)
Both paper audits checked all 13 items line by line and found them correct (audit 1 §B, audit 2 §3). The one exception is the
claim in Example 7.5 that B is a Blaschke product: its proof was incomplete and is completed in revision 1 (audit 2 M1). The
wording of items 4 and 12 was made more precise by the optional fixes 19 and 18 of `REVISIONS.md`.
1. Theorem A(a) and Lemma 3.1 and Proposition 3.3(iii)–(iv) in the weighted form, with arbitrary g ∈ L¹(m).
2. Proposition 6.2: for an integer ν ≥ 1 and φ not of the form cz^ν, (ψ_ν)_*(m|_E) ≪ m and [z^{νn−k}]φⁿ → 0. The proof lists the
   changes: the critical set {β = ν} (Lusin–Privalov applied to zφ′ − νφ = z^{ν+1}(φ/z^ν)′), and the lens on {β > ν}, where
   1 − |φ(z)| > c(1 − |z|) ≥ 1 − |z|^ν.
3. Proposition 7.1: exponential decay when β > 1 at every point of 𝕋 (from blind Remark 9.1), with the compactness argument and
   λ₀ ≤ Cm.
4. Example 7.2(b): β = 2w/|1 − ζ|² on 𝕋 \ {1}, β(1) = ∞ via 1 − e^{−x} ≥ (1 − e^{−1})min(x, 1), and the threshold w = 2.
5. Proposition 7.3: the local uniform convergence of the product (|1 − G_k(z^{N_k})| ≤ 3(1 − a_k)/(1 − |z|)) and the bound
   β ≥ sup_k N_k(1 − a_k)/(1 + a_k).
6. Remark 7.4: n τ_K ≤ 2 sup_k N_k(1 − a_k) for n < N_{K+1}, so the bounds of Proposition 7.3 tend to 0 only when β ≡ ∞, in which
   case Proposition 7.1 gives a better rate.
7. Example 7.5: β ≥ 2^{k−1}/k², hence β ≡ ∞ and E_fin = ∅; λ₀ ≤ Cm by Theorem 5.4(a) with K = 𝕋; exponential decay. Since
   revision 1 the example also proves that the singular inner factor of B is trivial: it is that of R_K = B/P_K, so its modulus
   at 0 is at least R_K(0) → 1 (audit 2 M1).
8. Remark 4.6, the written proofs: (a) 1 − |φ(rζ)| ≤ (1 − r) max|φ′|; (b) radial limits of φ′ in the Nevanlinna class via (F1),
   (F3); (c) β ≤ 8Σ_n(1 − |z_n|²)/|ζ − z_n|² (from 1 − ∏x_n ≤ Σ(1 − x_n) and |1 − z̄_n rζ| ≥ ½|ζ − z_n|), and the integrability
   of Σ^a for a < 1/2.
9. Proposition 8.1: the proof of |Θ| < 1 (Θ(w) is the multiplier of the fixed point of F_w = wφ, which is not an automorphism),
   and the written proof that Θ is not inner (via (F3) and [ABR, Theorems 6.39, 6.42]).
10. Lemma 4.4: the covering constant (a subset of 𝕋 of chordal diameter d ≤ 1 lies in an arc of normalized length d/4).
11. Lemma 5.2: the written explicit construction (Möbius map to a sector of opening α < π, power π/α on a slightly larger
    sector, Cayley map), including h⁻¹(𝔻) = G.
12. §9: the reduction of Shayya's torus conjecture (as stated in [AK2]) in dimension d = 1 to Proposition 6.2; the remark that no
    rate is uniform over maps with φ(0) = 0 (φ_t(z) = z(z + t)/(1 + tz)); open question (3).
13. Appendix A: the explanation of the bounded exact densities of B_K (|B_K| ≤ |G| < |z| on 0.8 ≤ |z| < 1, max_{|z|=0.8}|G| = 0.736
    computed; the proof of Lemma 5.3 uses only that ψ maps the lens into 𝔻).

## References
Twenty-five items ([Kr] was added in revision 3). Bibliographic data was checked on Crossref (DOIs as printed), zbMATH, arXiv, or the source itself.
- [NS]: quotes and theorem numbers checked against the preprint text `data/pdf/P044.txt` (WAT Conjecture line 373; remark
  lines 505–507; Remark (c), Prop. 2.1, Thm. 2.2, Prop. 2.3, Cor. 2.4, §3, Prop. 3.1, Thm. 3.4; the definitions of ψ, μ, E, ν
  in lines 425–475). Page numbers in the paper are those of the preprint, as stated there. Crossref:
  doi:10.1080/17476930601065342.
- [Na]: checked against `data/pdf/W001/unsolvedbody_20080828.html`, lines 168–176; archive URL as in `NOTE.md`.
- [AK2]: arXiv:1909.06634, PDF kept in /tmp only. Checked: the abstract (Shayya's torus conjecture), "At present, it is not
  known if (1.1) is true, even when k = 0" (p. 2), (1.2), and "This measure ... is only available when k = 0" (§1).
  `NOTE.md` conflates this preprint with the journal paper [AK1]; the paper cites both separately.
- [AK1], [Sh2], [Shy], [Sh3], [BH], [Cl], [Ge], [LP], [Lö], [ABR], [CMR], [Po], [Sh1]: Crossref (DOIs as printed). The pages
  621–630 of [BH] are from the reference list of [NS] (Crossref gives only the first page).
- [Sh4]: checked against the PDF on the author's web page (dated February 9, 2012): "Open Problem [2, page 8]: If φ is not a
  rotation, do the diagonals of [Cφ] converge to zero?" and "Conclusion: d_n(φ) = O(1/√n)" for the unit singular function.
- [Sh3, p. 137]: checked for revision 1 against the publisher's free offprint on the author's web page, which carries the
  published pagination 117–139 (PDF kept in /tmp only). P. 137 reads: "I conjecture that in this result the requirement that ϕ
  fix the origin can be dropped, i.e., that every composition operator not induced by a (non-identity) rotation is weakly
  asymptotically Toeplitz, with "weak asymptotic symbol" equal to zero. This proble[m], too, appears to be open." Paper audit 2
  (§4) made the same check.
- [Sh2] and [Shy]: the descriptions in §1.2 follow the two paper audits. Audit 2 checked [Sh2] against the author-hosted PDF
  (Theorem 4: strong convergence of (C, α) means; nothing on mean squares). Both audits checked [Shy] against the full text:
  §1 describes [Sh2], (2) is the mean-square statement credited to [NS], (3) is the block-average bound, and the torus
  conjecture is on p. 3638.
- [ABR]: 1.17, Theorem 6.13(b), Corollary 6.15, Theorem 6.39 and Theorem 6.42 were checked against the authors' freely
  available PDF of the second edition (version of 17 July 2020).
- [Ge]: formula (2.1.4) checked against arXiv:1609.05988 (PDF kept in /tmp only).
- [DLMF]: equation 18.12.13 checked online.
- [Sa]: zbMATH 1148.47001 (Univ. Málaga, 2007, pp. 85–136). [Pr]: zbMATH 0073.06501 (2nd ed., Deutscher Verlag der
  Wissenschaften, 1956). [Fo]: zbMATH 0924.28001 (2nd ed., Wiley, 1999). [CL]: Cambridge Tracts 56, 1966 (zbMATH).
  [CM]: CRC Press, 1995 (zbMATH). [Ka]: 3rd ed., Cambridge, 2004 (zbMATH).
- Theorem numbers **not checked against the books** by the writer. Both paper audits found each of them corroborated by
  independent sources (audit 1 §D, audit 2 §4); audit 2 checked the chapters of [Sh1] against the publisher's table of contents,
  and audit 1 against the review MR 94k:47049. Neither audit asks for neutral wording. Since revision 1, the (F5) parenthesis says
  that [Fo, Theorem 2.33] holds on any finite measure space. The writer's original sources were citing works, course notes and
  tables of contents:
  [CM, Theorem 2.44] (Julia–Carathéodory); [Sh1, Ch. 4] (Julia–Carathéodory) and [Sh1, Ch. 1] (Littlewood; the chapter title
  was checked on Crossref); [Po, Proposition 4.15] (Löwner's lemma; the paper says "see", and proves the local version it uses);
  [Fo, Theorem 2.33] (Egorov) and [Fo, Exercise 2.44] (Lusin); [CL, p. 146] (Lusin–Privalov; from a citing paper and the
  publisher's table of contents, Ch. 8, pp. 144–166); [Ka, Ch. I, §2] (Riemann–Lebesgue, section level). The contents of [LP],
  [Pr], [Lö], [Cl], [Sa] and [CMR] were not checked; they are cited for the theorems named after their authors or as general
  references.

## Reproducibility (`code/`)
Copies of the scripts and outputs of `targets/wat-conjecture/code_A/`, `code_audit/` and `code_blind/` (68 KB in total). All
are single-threaded (`OMP_NUM_THREADS=1`) and write only to standard output. Their comments use the constructor's numbering
(for example "Prop 5.1" is Proposition 7.3 here, "Remark 6.4" is Remark 5.5(i), "Prop 5.2" is Proposition 8.1). Evidence only.
- `wat_numerics.py` → `wat_numerics_output.txt`: Table 1, the automorphism density blow-up, and the Laguerre closed form
  (mpmath, 60 digits) versus FFT.
- `lowner_check.py` → `lowner_check_out.txt`: 512-bin histogram densities of λ₀ for B_K and for random-zero Blaschke products;
  the Prop. 7.3 ratio 0.738.
- `lowner_sharp.py` → `lowner_sharp_out.txt`: the annulus constant 0.736, exact densities of λ₀ for B_K (K = 4, …, 12), the
  sharp Löwner ratio, and a negative control. `lowner_noninner.py` (imports `lowner_sharp.py`) → `lowner_noninner_out.txt`.
- `prop51_check.py` → `prop51_check_out.txt`: rerun for this paper (0.6 s); output identical.
- `genfun_decay.py` → `genfun_decay_out.txt`: the identity of Proposition 8.1(b) for φ = M_{0.6}(z²M_{0.3}(z)).

## Audit record
- Paper audit 1 (`AUDIT_paper_1.md`, 2026-12-08), on `main.tex` c045b9bd289e06dec322ae5cc7604024: **PASS WITH FIXES**.
  - No mathematical or scope problem.
  - Twelve required fixes: six citation fixes (C-1 to C-6) and six presentation fixes (P-1 to P-6).
  - Six optional suggestions (O-1 to O-6).
- Paper audit 2 (`AUDIT_paper_2.md`, 2026-12-08), on the same files: **PASS WITH FIXES**.
  - Five required fixes: M1 (Example 7.5: "Blaschke product" claimed, only "inner" proved; a side claim) and C1 to C4
    (citations).
  - Three optional suggestions (P1 to P3).
- Revision 1 (`REVISIONS.md`, 2026-12-08):
  - Every required fix of both audits is applied, with the auditors' replacement texts, merged where both audits address the
    same passage: C-1/C2, C-2/C1, C-3/C3 and C-4/C4.
  - C-6 is settled by verifying [Sh3, p. 137] (no change of text).
  - M1 keeps "Blaschke product" and adds audit 2's proof that there is no singular inner factor; this also settles P-3.
  - Optional suggestions taken, all wording only: audit 1 O-1 and O-3, audit 2 P2 and P3 (audit 2 P1 is audit 1 P-1). Audit 1
    O-6 is done in this file.
  - Optional suggestions not taken: audit 1 O-2 (new statement), O-4 (citation change, not needed after audit 2's check of
    [AK1]) and O-5 (cosmetic).
  - The theorem statements, numbering and page count are unchanged.

## Status
- Re-reviews of revision 1: audit 1 PASS; audit 2 PASS (optional, pre-existing: the proof of Lemma 5.2 overlooked the pole −i of the Cayley map).
- Revision 2 (one-clause fix in the proof of Lemma 5.2, the auditor's wording: the power map sends the rest of the sector into the closed lower
  half-plane minus [0, ∞) ∪ {−i}, since επ/α < π/2; no statement or constant changed): `main.tex` md5 cca3860f5ae7031871596cc5811f6983,
  `main.pdf` md5 899052b98d2a2cdb37ce8d7ff8375924; 12 pp.; build as before (three pre-existing underfull boxes in the bibliography, no overfull boxes).
- Revision 3 (22 December 2026, 17:28 PT; one sentence at the end of Section 8 and one reference, not read by the paper auditors): "we do not know a direct proof of this" is replaced by a
  reference to the direct proof of A. Kravatskiy (22 December 2026, not refereed, not checked by us); no theorem, proof or number changed; the acknowledgment now has the standard sentence of this project: `main.tex` md5 6212c3aaa67f94febee4f67d46468ce5,
  `main.pdf` md5 6c59369d8ac06139301b6cc4c197eced; 12 pp.; build as before.
- **FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS and both confirmations of revision 2 PASS on main.tex md5
  cca3860f…, main.pdf md5 899052b9…, 12 pp.). Credit as recorded in `targets/wat-conjecture/AUDIT.md`: Theorem A and Corollary B (the WAT conjecture
  and Shapiro's question) new as far as we can tell; N166 and N228 SOLVED; rates for general φ open. Marked final 2026-12-07 20:11 PT.

(History) **Awaiting confirmation of revision 1 by both paper auditors.** Revision 1 was written on 2026-12-08 against `AUDIT_paper_1.md`
and `AUDIT_paper_2.md`; the original was written against `AUDIT.md` (N166 and N228 SOLVED), with all verified fixes (R1–R4).
Nothing in the verified list was weakened except by the required rewording of Theorem 3 (now Theorem 5.4(a), per compact set).
The paper is not final.
