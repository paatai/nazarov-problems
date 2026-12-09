"""Paper audit 2: compare Tables 1-3 of main.tex with the logs of a fresh rerun (directed rounding).

Usage: python3 check_tables.py LOGDIR MAIN_TEX > check_tables.txt
Lower bounds (r_in, kappa, g) must not exceed the logged lower bound; upper bounds (r_out, eps, max_j|D|, lambda,
sup|Im alpha|, M_D, 2+H_N, tail) must not be below the logged upper bound (ball midpoint + radius).
"""
import re
import sys
from decimal import Decimal as Dc
from fractions import Fraction

logdir, tex = sys.argv[1], sys.argv[2]
T = open(tex).read()


def ball_up(s):
    m = re.match(r"\[([-0-9.e+]+) \+/- ([0-9.e+-]+)\]", s.strip())
    return Dc(m.group(1)) + Dc(m.group(2))


def ball_lo(s):
    m = re.match(r"\[([-0-9.e+]+) \+/- ([0-9.e+-]+)\]", s.strip())
    return Dc(m.group(1)) - Dc(m.group(2))


def texnum(s):
    s = s.strip().strip("$")
    m = re.match(r"([0-9.]+)\\cdot10\^\{(-?[0-9]+)\}", s)
    if m:
        return Dc(m.group(1)) * Dc(10) ** int(m.group(2))
    return Dc(s)


rows1 = {}
for line in T.split("\n"):
    m = re.match(r"^(0\.[0-9]+) & ([0-9.]+) & ([0-9.]+) & ([0-9.]+) & ([0-9.]+) & (\$[^$]+\$) & (\$[^$]+\$)\\\\", line)
    if m:
        rows1[float(m.group(1))] = [texnum(x) for x in m.groups()[1:]]
tab2 = T[T.index("label{tab:cert256}"):T.index("label{tab:cert128}")]
tab3 = T[T.index("label{tab:cert128}"):T.index("end{table}", T.index("label{tab:cert128}"))]


def rows(tab):
    out = {}
    for line in tab.split("\n"):
        m = re.match(r"^(0\.[0-9]+) & ([0-9]+) & \$\(([0-9.]+),([0-9.]+)\)\$ & (\$[^$]+\$) & ([0-9.]+) & ([0-9.]+) & ([0-9.]+) & ([0-9.]+) & (\$[^$]+\$)\\\\", line)
        if m:
            g = m.groups()
            out[float(g[0])] = dict(N=int(g[1]), s=g[2], t=g[3], maxD=texnum(g[4]), lam=Dc(g[5]), ima=Dc(g[6]),
                                    MD=Dc(g[7]), LH=Dc(g[8]), tail=texnum(g[9]))
    return out


R = {256: rows(tab2), 128: rows(tab3)}
bad = 0
for d in [0.08, 0.12, 0.2, 0.25, 0.3, 0.35]:
    rin, rout, kap, gap, e128, e256 = rows1[d]
    for M, e in [(128, e128), (256, e256)]:
        r = R[M][d]
        ds = {0.08: "0.08", 0.12: "0.12", 0.2: "0.2", 0.25: "0.25", 0.3: "0.3", 0.35: "0.35"}[d]
        L = open(f"{logdir}/hp_gn_coeffs_d{ds}_M{M}_rigorous_N{r['N']}.txt").read()
        hdr = re.search(r"N=(\d+) \(n=\d+ nodes\)  s=([0-9.]+)  t=([0-9.]+)  prec=(\d+)", L).groups()
        lo_rho = ball_lo(re.search(r"\(i\).*?: (\[[^\]]+\])", L).group(1))
        lo_cv = ball_lo(re.search(r"\(ii\).*?: (\[[^\]]+\])", L).group(1))
        gp = ball_lo(re.search(r"\(iii\) rho\(0\) - rho\(pi/2\) = (\[[^\]]+\])", L).group(1))
        sab = Dc(re.search(r"sum_k \|c_k\| <= ([0-9.]+) \(exact", L).group(1))
        mD = ball_up(re.search(r"max_j \|D\(theta_j\)\| <= (\[[^\]]+\])", L).group(1))
        ivb = re.search(r"\|rho\| >= (\[[^\]]+\]), Re\(1-rho\^-2\) >= (\[[^\]]+\]), sup\|alpha'\| <= (\[[^\]]+\]), "
                        r"sup\|Im alpha\| <= (\[[^\]]+\]), sup\|E\| <= (\[[^\]]+\])", L).groups()
        minrho, minre = ball_lo(ivb[0]), ball_lo(ivb[1])
        lam, ima, supE = ball_up(ivb[2]), ball_up(ivb[3]), ball_up(ivb[4])
        MD = ball_up(re.search(r"M = sup\|D\| <= (\[[^\]]+\])", L).group(1))
        LH = ball_up(re.search(r"2 \+ H_N = (\[[^\]]+\])", L).group(1))
        tail = ball_up(re.search(r"aliasing tail <= (\[[^\]]+\])", L).group(1))
        eps = ball_up(re.search(r"RESULT: sup_theta \|ell_K - ell_RK\| <= (\[[^\]]+\])", L).group(1))
        checks = [
            ("header N,s,t matches table", hdr[0] == str(r["N"]) and Dc(hdr[1]) == Dc(r["s"]) and Dc(hdr[2]) == Dc(r["t"])),
            ("prec", hdr[3] == ("512" if M == 256 else "320")),
            ("r_in <= log", rin <= lo_rho), ("kappa <= log", kap <= lo_cv), ("g <= log", gap <= gp),
            ("r_out >= log", rout >= sab), ("maxD >= log", r["maxD"] >= mD), ("lambda >= log", r["lam"] >= lam),
            ("Im alpha >= log", r["ima"] >= ima), ("M_D >= log", r["MD"] >= MD), ("2+H_N >= log", r["LH"] >= LH),
            ("tail >= log", r["tail"] >= tail), ("eps >= log", e >= eps),
            ("recombine table: (2+H)maxD+tail <= eps", r["LH"] * r["maxD"] + r["tail"] <= e),
            ("min|rho| on U >= 1.124", minrho >= Dc("1.124")), ("min Re(1-rho^-2) >= 0.209", minre >= Dc("0.209")),
            ("margin t - s - Im alpha >= 0.0027", Dc(r["t"]) - Dc(r["s"]) - ima >= Dc("0.0027")),
            ("M_D = 4 sup|E| (log)", abs(MD - 4 * supE) < Dc("1e-4")),
        ]
        fails = [c for c, ok in checks if not ok]
        bad += len(fails)
        print(f"delta={ds:5s} M={M}: N={r['N']} s={r['s']} t={r['t']}  log: r_in>={lo_rho:.8f} kappa>={lo_cv:.8f} "
              f"g>={gp:.8f} r_out<={sab} maxD<={mD:.6e} lam<={lam:.6f} ImA<={ima:.6f} MD<={MD:.5f} 2+H<={LH:.8f} "
              f"tail<={tail:.4e} eps<={eps:.6e} min|rho|U>={minrho:.4f} minRe>={minre:.4f} "
              f"margin={Dc(r['t']) - Dc(r['s']) - ima:.4f}  -> {'OK' if not fails else 'FAIL ' + str(fails)}")
print("total failed checks:", bad)
