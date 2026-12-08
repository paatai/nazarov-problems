# Hostile audit — reflectionless-growth (P104-Q3 / N055)

Role: hostile auditor (ROLES.md). Audited version: `constructor_A.md` as of 2026-12-08 12:52
(file timestamp), claims 2.1–8.1 and the kernel/measure facts (K1)–(K4), (M1)–(M3); code in
`code_A/check_constants.py`. Definitions checked against [JN2] = `data/src/P104/main.tex`
(§2.1 l. 236, §2.3 l. 293–309, §10 l. 1057–1158) and [JN1] = `data/src/P097/main.tex`
(published "Part I", §3 l. 236–282, §4 l. 433–455, §5 l. 482–486; `data/src/P092/` is an
earlier arXiv version of Part I with the same definitions). Scratch code: `code_hostile/`.
Not read: `blind_reconstruction.md`, `constructor_B.md` (parallel roles).

Status: IN PROGRESS (saved incrementally).

---------------------------------------------------------------------------------------------

## 0. Definitions (NOTE §2) versus the sources

* Λ-nice: [JN2, l. 236] "µ(B(x,r)) ≤ Λr^s for every ball B(x,r)" (open balls); same in
  [JN1, l. 482]. For closed balls µ(B̄(x,r)) = lim_{r'↓r} µ(B(x,r')) ≤ Λr^s, so S(p,t) ≤ Λ
  as used by the constructor. OK.
* Diffuse: [JN2, l. 297], [JN1, Def. 3.x l. 248]: |x−y|^{1−s} ∈ L¹_loc(µ×µ). OK.
* Restricted growth at infinity: [JN2, l. 302], [JN1, l. 267], with α = smoothness exponent;
  for K(x) = x|x|^{−s−1}, α = 1. Nice ⇒ diffuse and restricted growth [JN1, l. 486]. OK.
* Pairing: [JN2, l. 298–304] exactly as in NOTE §2 (ψ ≡ 1 on a neighbourhood of supp f).
  [JN1, l. 267–270] defines it as lim_k⟨Tν,ψ_kφ⟩_µ, equivalently with ψ ≡ 1 on a
  neighbourhood of supp(ν), ν = fµ; since supp(fµ) ⊂ supp f, NOTE's choice is admissible and
  the value is independent of ψ. OK.
* Reflectionless: [JN2, l. 307–309], [JN1, l. 435–438]: ⟨T(fµ),1⟩_µ = 0 for all f ∈ Lip_0
  with ∫f dµ = 0 (vector identity for R^d-valued K). No L²(µ)-boundedness. OK.
* Verdict on NOTE §2: ACCURATE.

