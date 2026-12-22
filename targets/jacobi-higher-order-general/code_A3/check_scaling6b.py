# Curated by Paata Ivanisvili
# Evidence only: as check_scaling6.py, smaller eps, with the correction only.
import numpy as np, sys
exec(open("check_scaling6.py").read().split("for corr in")[0].replace("w = float(sys.argv[1])", "w = float(sys.argv[1]); epss = [float(e) for e in sys.argv[2].split(',')]"))
for eps in epss:
    n = np.arange(-int(7 / eps), int(7 / eps) + 1); Z = eps * Zf(eps * n)
    al = 2 * (Z * np.exp(1j * w * n)).real - 2 * (Z ** 3 * np.exp(3j * w * n) / (4 * np.sin(w) ** 2)).real
    Hv = H_circle(al, V, 1 << 17)
    print(f"  with correction, eps={eps}: H/eps^7 = {Hv/eps**7:.4f}", flush=True)
