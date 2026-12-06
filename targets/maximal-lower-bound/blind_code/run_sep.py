from max2d import run
p = 2.0
for m, N in [(2, [2, 8]), (2, [1, 16]), (3, [1, 8]), (2, [1, 8, 4])]:
    Sw, wh, nt, wo, est = run(m, N, nh=240, no=60, p=p)
    E = Sw['E'].mean()
    print(f"m={m} N={N} P={Sw['P']} |E|={E:.4f} lam={['%.4f' % l for l in Sw['lam']]}")
    print(f"   holes: max M/bound = {wh:.4f}  (bound<1 at {nt} sampled points)")
    print(f"   outside: max M/bound = {wo:.4f}")
    tot = 0.0
    for i, (a, mean, Dp) in est.items():
        print(f"   level {i}: hole area {a:.4f}, mean M^p {mean:.4f}, D_i^p {Dp:.4f}")
        tot += a * mean
    print(f"   int_holes M^p / |E| ~ {tot / E:.4f} ; 1/(p-1) = {1 / (p - 1):.4f}")
