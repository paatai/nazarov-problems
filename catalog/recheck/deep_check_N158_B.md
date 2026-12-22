Curated by Paata Ivanisvili

# N158 (Sogge's local smoothing conjecture, Euclidean wave equation, all d >= 2): second deep reading, reader B

First version, 21 December 2026, 23:15 PT. Written before the first report was opened. WORK IN PROGRESS: the verdict below is preliminary; the parts still being re-examined are listed in Section 6.

## 0. Preliminary verdict

Source: "Local smoothing for the Euclidean wave equation", manuscript without named human authors, 25 October 2026, 59 pages (automated generation disclosed). Theorem 1.1 (local smoothing, all n >= 2, all 2 <= p < infinity, every epsilon > 0), with Theorem 1.2 (critical annular estimate with the factor (log(2+N))^{2/p_c}), Sections 2-7 and Appendix A.

**Preliminary: VALID.** One complete line-by-line pass over Sections 2-7 and Appendix A is finished. I re-derived every display. No gap was found so far; only cosmetic remarks.

## 1. Table (first pass)

| Statement | Verdict | What was checked |
|---|---|---|
| (2.1)-(2.8) null coordinates, symbol, Gaussian weight | VALID | box = 2 d_t d_{s0} + Delta_x; kappa = (xi_b+abs(xi))/sqrt2, v = xi_x/kappa; -C(p) = kappa [[abs(v)^2, -v^T],[-v, I]]; p.q = -(kappa/2) abs(zeta - vR)^2, all recomputed |
| Lemma 2.1 (four squares, zero column divergence) | VALID | D_{la} annihilates X - iq; div Z_l = 2i w_l^T P G = 0; nabla_{Z_l} conj(Z_l) = -i (real vector), so the real part of the divergence vanishes |
| Push-forward (2.13)-(2.16), chart (Y,P,S1) | VALID | Piola identity; the second-derivative term vanishes since the two state blocks are equal and the map is holomorphic; J = 4 abs(R)^{2d+2} |
| Proposition 2.2 (wave current) | VALID | chi = sum V^v iota_e(conj u) m; l(w)V^v = -(w-W).(w-v)/2; numerical test of the divergence in n = 2,3,4,5 (relative size 1e-13) |
| Lemma 3.1, 3.2, 3.3 (Hessian, Moore determinant, cofactor divergence in 3 and 4 slots) | VALID | recomputed; numerical test for m = 2,3,4 |
| Lemma 4.1 (fibre geometry) | VALID | inverse chart, H(r) = 4J*J, null line of H(r) inside ker H(abs(Phi)^2) and orthogonal to G(r), volume factor abs(sqrt2 a Y^d/(1+W.W/2))^2 |
| Proposition 4.2 (energy balance) | VALID | both identities re-derived; numerical test on moving fibres with an arbitrary potential (n = 2) |
| Lemma 4.3 (energy comparison) | VALID | beta integrals 1/(n+1), 1/(n(n+1)); constants (n-1)/(n+1) and n/(n+1) |
| Proposition 5.1 (barriers, recovery) | VALID | all powers of h, s, a recomputed: h^2 s^{2d}(hs)^{-n} = (s/h)^{n-2}; c_0 independent of gamma, C_3 independent of gamma |
| Lemma 6.1, Proposition 6.3 | VALID | radial comparison, outward and return passage, two logarithms |
| Section 7 (transfer, interpolation, summation) | VALID | kernel bounds, tiling, exponents d/2 - n/p, min{d(1-2/p), 2/p} |
| Theorem A.1 (Dirichlet problem) | VALID | continuity method, barriers, boundary second derivatives, C^{2,alpha} |

## 6. Still to be re-examined

End-to-end numerical test of the superharmonicity of the energy; hypotheses of the cited C^{2,alpha} theorem; reception; secondary task.
