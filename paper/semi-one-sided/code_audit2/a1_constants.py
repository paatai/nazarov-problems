"""Audit 2, script 1: every numerical constant of main.tex, recomputed with mpmath (evidence only)."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import mpmath as mp

mp.mp.dps = 40
e = mp.e
ok = True


def chk(name, lhs, op, rhs):
    global ok
    res = {"<": lhs < rhs, "<=": lhs <= rhs, ">": lhs > rhs, ">=": lhs >= rhs}[op]
    ok &= bool(res)
    print(f"{'OK ' if res else 'BAD'} {name}: {mp.nstr(lhs, 12)} {op} {mp.nstr(rhs, 12)}")


E43 = mp.exp(4 / (3 * e))
chk("Lemma 2.9(ii) e^{4/(3e)}", E43, "<", mp.mpf("1.634"))
chk("Prop 4.1 constant", 2 * mp.sqrt(9.6) * E43 * mp.mpf(2) ** (mp.mpf(1) / 6) * (mp.mpf(5) / 3) ** (mp.mpf(1) / 12), "<", mp.mpf("11.9"))
Gd = mp.sqrt(2) * (mp.mpf(5) / 3) ** mp.mpf(0.25)
chk("Prop 5.3 G_delta constant", Gd, "<", mp.mpf("1.61"))
chk("Prop 5.3 G_delta<=1 at delta=1/20", Gd * mp.mpf(1 / 20) ** mp.mpf(0.25), "<=", 1)
chk("Prop 5.3 constant", 2 * mp.sqrt(9.6) * E43 * mp.mpf("1.61") ** (mp.mpf(1) / 3), "<", 12)
chk("Prop 5.3 bracket >= 1", e / 2 * mp.mpf(2) ** (mp.mpf(1) / 3), ">=", 1)
chk("Lemma 6.1 1+2X/d const 5+2/e", 5 + 2 / e, "<=", mp.mpf("5.74"))
chk("Lemma 6.1 6e^{4/(3e)}3^{1/6}", 6 * E43 * mp.mpf(3) ** (mp.mpf(1) / 6), "<", mp.mpf("11.8"))
chk("Lemma 6.1 5.74<16/e", mp.mpf("5.74"), "<", 16 / e)
chk("Lemma 6.1 4 sqrt3 < 7", 4 * mp.sqrt(3), "<", 7)
chk("Lemma 6.1 2*11.8", 2 * mp.mpf("11.8"), "<=", mp.mpf("23.6"))
chk("Prop 6.3 constant", 2 * mp.sqrt(9.6) * mp.mpf("23.6") * (mp.mpf(5) / 3) ** (mp.mpf(1) / 24), "<", 150)
chk("Prop 7.2 e^{4/(3e)}3^{1/6} < 2", E43 * mp.mpf(3) ** (mp.mpf(1) / 6), "<", 2)
chk("Prop 7.2 3 e^{1/100}/100 <= 0.031", 3 * mp.exp(mp.mpf(1) / 100) / 100, "<=", mp.mpf("0.031"))
chk("Prop 7.2 3+0.0303 <= 3.05", 3 + 3 * mp.exp(mp.mpf(1) / 100) / 100, "<=", mp.mpf("3.05"))
chk("Prop 7.2 1/6-0.031 > 1/8", mp.mpf(1) / 6 - mp.mpf("0.031"), ">", mp.mpf(1) / 8)
chk("Prop 7.2 1800e < 4900", 1800 * e, "<", 4900)
chk("Prop 7.2 1+4(gamma_1+1)=1+2/e+4 <= 2+4i at i=1", 1 + 4 * (1 / (2 * e) + 1), "<=", 6)
chk("Prop 7.2 (1+1/(100q))^q <= e^{1/100} (q=1)", 1 + mp.mpf(1) / 100, "<=", mp.exp(mp.mpf(1) / 100))
chk("Thm D constant", 2 * mp.sqrt(9.6) * 2 * (mp.mpf(5) / 3) ** (mp.mpf(1) / 16), "<", 13)
chk("Thm D 16*3.05", 16 * mp.mpf("3.05"), "<=", mp.mpf("48.8"))
chk("Cor D.1 needs C0/16 > 2*49 = 98, i.e. C0 > 1568", 16 * 98, "<=", 1568)
chk("Lemma 2.6(c) 3/8 + 2", mp.mpf(3) / 8 + 2, "<=", mp.mpf("2.375"))
chk("Lemma 2.7 (u/2.4)(4 delta/u) = 5/3 delta", 4 / mp.mpf("2.4"), "<=", mp.mpf(5) / 3)
# Lemma 6.1 absorption: max_l [d log(4l/d) - th*l] = d log(4/(e th))
for d in (1, 3, 10):
    for th in (mp.mpf(1) / 4, mp.mpf(1) / 12):
        f = lambda l: d * mp.log(4 * l / d) - th * l
        lstar = d / th
        chk(f"Lemma 6.1 absorption max d={d} th={mp.nstr(th,3)}", f(lstar), "<=", d * mp.log(4 / (e * th)) + mp.mpf(10) ** -30)
        chk(f"  (perturbation check)", f(lstar * mp.mpf("1.01")), "<=", f(lstar))
# Prop 4.3: c(r) = 16 log(1/r) (1+r)/(1-r)
c = lambda r: 16 * mp.log(1 / r) * (1 + r) / (1 - r)
chk("Prop 4.3 c(1/2) = 48 log 2", abs(c(mp.mpf(0.5)) - 48 * mp.log(2)), "<", mp.mpf(10) ** -30)
for s in (mp.mpf("0.1"), mp.mpf("0.01"), mp.mpf("0.001")):
    r = 1 - s
    print(f"    c(1-{mp.nstr(s,3)}) = {mp.nstr(c(r), 15)}, 32+(8/3)s^2 = {mp.nstr(32 + mp.mpf(8) / 3 * s ** 2, 15)}")
rmin = min((c(mp.mpf(k) / 1000), k) for k in range(1, 1000))
chk("Prop 4.3 c(r) > 32 on grid r=k/1000", rmin[0], ">", 32)
# Prop 5.4: log(1/G_k) >= (C/4) ab log ab - 1 given delta <= 2 exp(-C ab log ab)
chk("Prop 5.4 (1/4)log2 + log(sqrt2 (5/3)^{1/4}) <= 1", mp.log(2) / 4 + mp.log(Gd), "<=", 1)
# Lemma 5.1(ii): mu_N >= 2/e
worst = min((N * (1 - mp.mpf(N - 1) / (N + 1)) * mp.sqrt(mp.mpf(N - 1) / (N + 1)) ** (N - 1), N) for N in list(range(2, 3000)) + [10 ** k for k in range(4, 13)])
chk(f"Lemma 5.1 min mu_N over tested N (at N={worst[1]})", worst[0], ">=", 2 / e)
# Lemma 2.9(ii): log x <= x^2/(2e)
xs = [mp.mpf(k) / 100 for k in range(1, 1000)]
chk("Lemma 2.9 max(log x - x^2/(2e))", max(mp.log(x) - x * x / (2 * e) for x in xs), "<=", mp.mpf(10) ** -20)
# Lemma 6.1 Step 1: (log^+ x)^k <= (k/(2e))^k x^2
worstk = max(((mp.log(x)) ** k / x ** 2 / (k / (2 * e)) ** k) for k in (1, 2, 5, 20) for x in [mp.mpf(1) + mp.mpf(j) / 10 for j in range(1, 20000)])
chk("Lemma 6.1 max (log x)^k/(x^2 (k/2e)^k)", worstk, "<=", 1 + mp.mpf(10) ** -20)
# Lemma 2.6: sum_{x/2<m<x} 1/m <= 1 (all x>0 tested on a grid incl. near integers)
mx = 0
for j in range(1, 60001):
    x = mp.mpf(j) / 200
    s = mp.fsum(mp.mpf(1) / m for m in range(int(mp.floor(x / 2)) + 1, int(mp.ceil(x))) if x / 2 < m < x)
    mx = max(mx, s)
chk("Lemma 2.6 max_x sum_{x/2<m<x} 1/m (grid)", mx, "<=", 1)
# Remark 8.3 arithmetic: loss >= 2^{n^2}/2^{n(n+1)/2} = 2^{n(n-1)/2}
print("ALL OK" if ok else "SOME CHECK FAILED")
