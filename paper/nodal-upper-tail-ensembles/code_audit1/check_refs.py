# Bibliographic check against Crossref and arXiv (paper audit 1).
import json, re, sys, urllib.parse, urllib.request, time

Q = {
    "AL25": "Multijet bundles and application to the finiteness of moments for zeros of Gaussian fields Ancona Letendre",
    "Anc24": "Exponential rarefaction of maximal real algebraic hypersurfaces Ancona",
    "BDFZ20": "Exponential concentration for zeroes of stationary Gaussian processes Basu Dembo Feldheim Zeitouni",
    "BMR20": "A covariance formula for topological events of smooth Gaussian fields Beliaev Muirhead Rivera",
    "Bor75": "The Brunn-Minkowski inequality in Gauss space Borell",
    "BW18": "Volume distribution of nodal domains of random band-limited functions Beliaev Wigman",
    "DL22": "Low-Degree Approximation of Random Polynomials Diatta Lerario",
    "GS24": "The number of critical points of a Gaussian field: finiteness of moments Gass Stecconi",
    "GW11": "Exponential rarefaction of real curves with many components Gayet Welschinger",
    "Ker80": "A natural interpolation of C^K functions Kergin",
    "LP26": "Concentration for the nodal component count of Gaussian Laplace eigenfunctions Priya",
    "Mic80": "A constructive approach to Kergin interpolation in R^k multivariate B-splines and Lagrange interpolation Micchelli",
    "MM80": "A formula for Kergin interpolation in R^k Micchelli Milman",
    "MW26": "The giant component of excursion sets of spherical Gaussian ensembles existence uniqueness and volume concentration Muirhead Wigman",
    "NS09": "On the number of nodal domains of random spherical harmonics Nazarov Sodin",
    "NS16": "Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions Nazarov Sodin",
    "Roz17": "The number of nodal components of arithmetic random waves Rozenshein",
    "RV19": "Quasi-independence for nodal lines Rivera Vanneuville",
    "SC78": "Extremal properties of half-spaces for spherically invariant measures Sudakov Tsirelson",
    "Sod16": "Lectures on random nodal portraits Sodin",
    "SW19": "Topologies of nodal sets of random band-limited functions Sarnak Wigman",
}


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "refcheck/1.0"})
    return urllib.request.urlopen(req, timeout=15).read().decode("utf8", "replace")


for k, q in Q.items():
    try:
        d = json.loads(get("https://api.crossref.org/works?rows=2&query.bibliographic=" + urllib.parse.quote(q)))
        for it in d["message"]["items"][:2]:
            y = (it.get("published-print") or it.get("published") or it.get("issued") or {}).get("date-parts", [[None]])[0][0]
            print(k, "|", (it.get("title") or [""])[0][:90], "|", (it.get("container-title") or [""])[0][:60], "| vol", it.get("volume"),
                  "no", it.get("issue"), "pp", it.get("page"), "|", y, "|", ", ".join(a.get("family", "") for a in it.get("author", []))[:60])
    except Exception as e:
        print(k, "ERR", e)
    time.sleep(0.3)

ids = ["2501.10226", "2307.10659", "2009.11951", "1709.06760", "1811.08169", "1606.05766", "1812.10137", "2305.17586", "1005.3228", "2012.10302",
       "2601.04002", "2406.09659", "0706.2409", "1507.02017", "1604.00638", "1711.05009", "1510.08500"]
try:
    x = get("http://export.arxiv.org/api/query?max_results=30&id_list=" + ",".join(ids))
    for e in re.findall(r"<entry>(.*?)</entry>", x, re.S):
        i = re.search(r"<id>(.*?)</id>", e).group(1)
        t = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1))
        a = re.findall(r"<name>(.*?)</name>", e)
        print("arXiv", i.split("/")[-1], "|", t[:110], "|", ", ".join(a))
except Exception as e:
    print("arXiv ERR", e)
