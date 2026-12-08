"""Paper audit 2: grid convergence of D(b) for N = 16, b = +-0.6, cutoff A (solver of fft_check.py).
Run:  python3 fft_convergence.py > fft_convergence_output.txt   (two FFT workers)
"""
import time

from fft_check import Beltrami


def main():
    t0 = time.time()
    for n in [1024, 2048, 4096]:
        s = Beltrami(16, "A", n=n)
        out = []
        for b in [0.6, -0.6]:
            Db, its = s.D(b)
            out.append(f"D({b:+.1f}) = {Db:+.5f} ({its} iterations)")
        print(f"N=16 cutoff A n={n}: " + ";  ".join(out) + "   [table at 2048^2: -1.286, +1.579]", flush=True)
    print()
    print(f"runtime {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
