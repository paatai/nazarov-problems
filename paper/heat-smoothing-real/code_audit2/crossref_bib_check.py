"""Paper auditor 2: Crossref lookup of the journal entries of the bibliography (title, journal, volume, issue, pages, year).
Usage: python3 crossref_bib_check.py   (needs network access to api.crossref.org)"""
import json, time, urllib.parse, urllib.request
Q = [("Bec75", "Inequalities in Fourier analysis", "Beckner"),
     ("Bon70", "Etude des coefficients de Fourier des fonctions de Lp(G)", "Bonami"),
     ("Cl36", "Uniformly convex spaces", "Clarkson"),
     ("Day41", "Some more uniformly convex spaces", "Day"),
     ("DDF25", "Dimension-free estimates for low degree functions on the Hamming cube", "Domelevo"),
     ("EI20", "Polynomial inequalities on the Hamming cube", "Eskenazis"),
     ("EI23", "Sharp growth of the Ornstein-Uhlenbeck operator on Gaussian tail spaces", "Eskenazis"),
     ("HMO17", "Strong contraction and influences in tail spaces", "Heilman"),
     ("IN22", "On Weissler's conjecture on the Hamming cube I", "Ivanisvili"),
     ("LP95", "Analyticity of sub-Markovian semigroups", "Liskevich"),
     ("MN14", "Nonlinear spectral calculus and super-expanders", "Mendel"),
     ("Pis82", "Holomorphic semigroups and the geometry of Banach spaces", "Pisier"),
     ("St56", "Interpolation of linear operators", "Stein"),
     ("Vol24", "Tail spaces estimates on Hamming cube and Bernstein-Markov inequality", "Volberg"),
     ("Zh23", "Heat-smoothing for holomorphic subalgebras of free group von Neumann algebras", "Zhang")]
for key, title, author in Q:
    url = "https://api.crossref.org/works?rows=1&query.bibliographic=" + urllib.parse.quote(title) + "&query.author=" + urllib.parse.quote(author)
    req = urllib.request.Request(url, headers={"User-Agent": "paper-audit/1.0 (mailto:audit@example.org)"})
    try:
        it = json.load(urllib.request.urlopen(req, timeout=30))["message"]["items"][0]
        yr = (it.get("published-print") or it.get("published-online") or it.get("issued"))["date-parts"][0][0]
        print(f"{key}: {it.get('title', ['?'])[0]} | {it.get('container-title', ['?'])[0]} | vol {it.get('volume')} | no. {it.get('issue')} | pp. {it.get('page') or it.get('article-number')} | {yr} | doi {it.get('DOI')}", flush=True)
    except Exception as e:
        print(f"{key}: lookup failed ({e})", flush=True)
    time.sleep(1)
