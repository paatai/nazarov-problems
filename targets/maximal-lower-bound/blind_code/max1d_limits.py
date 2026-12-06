"""Interior excess vs rho = 1/m (2 levels, strong separation) and far tail vs N_1."""
from swiss import build
from max1d_split import split
p = 2.0
print("p = 2; interior excess as m grows (k=2, N=[8, 32]):")
for m in (2, 4, 8, 16, 32):
    S = build(1, m, [8, 32])
    far, inter = split(S['E'], p, s=200)
    Em = S['E'].mean()
    print(f"  m={m:3d} |E|={Em:.4f}: interior excess {inter:.4f}; far {far:.4f} "
          f"[|E|^(p-1)/(p-1)={Em ** (p - 1) / (p - 1):.4f}]")
print("far tail as N_1 grows (m=2, k=2, N_2=16):")
for N1 in (1, 4, 16, 64):
    S = build(1, 2, [N1, 16])
    far, inter = split(S['E'], p, s=200)
    Em = S['E'].mean()
    print(f"  N_1={N1:3d}: far {far:.4f} [|E|^(p-1)/(p-1)={Em ** (p - 1) / (p - 1):.4f}], interior {inter:.4f}")
