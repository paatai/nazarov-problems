"""Equilibrium value max e^H / ||e^H||_1 (column "eq." of Table 1 and item (d)), via radial_fp.equilibrium_max."""
from radial_fp import equilibrium_max

if __name__ == "__main__":
    for g in [400.0, 1e3, 3e3, 1e4, 3e4, 1e5, 3e5, 1e6]:
        print(f"gamma={g:.0e} max e^H/||e^H||_1 = {equilibrium_max(g):.5f}", flush=True)
