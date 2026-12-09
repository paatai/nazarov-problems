"""Paper audit 2, confirmation round: N = 32 entries of the table of Section 9(d) on finer grids.

Uses the independent solver Beltrami of fft_check.py (cutoff A, box [-8, 8)^2, two FFT workers).
Run:  python3 fft_n32_grid.py [N=..] n b1 [b2 ...]   e.g.  python3 fft_n32_grid.py 8192 0.3 -0.3   (N = 32 by default)
"""
import sys
import time

from fft_check import Beltrami


def main():
    args = sys.argv[1:]
    N = 32
    if args[0].startswith("N="):
        N = int(args.pop(0)[2:])
    n = int(args[0])
    bs = [float(a) for a in args[1:]]
    t0 = time.time()
    s = Beltrami(N, "A", n=n)
    print(f"N={N} cutoff A n={n}: setup {time.time() - t0:.1f} s", flush=True)
    for b in bs:
        t1 = time.time()
        Db, its = s.D(b)
        print(f"  D({b:+.1f}) = {Db:+.5f}  ({its} iterations, {time.time() - t1:.1f} s)", flush=True)


if __name__ == "__main__":
    main()
