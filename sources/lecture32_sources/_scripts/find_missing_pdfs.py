#!/usr/bin/env python3
"""Query OpenAlex, CORE, Unpaywall for alternate OA locations of the 12 missing PDFs."""
import urllib.request, urllib.parse, json

HEADERS = {"User-Agent": "Mozilla/5.0 lecture32-pdfs/1.0", "Accept": "application/json"}

ITEMS = {
 # key: (doi or None, title)
 "Csi75": ("10.1214/aop/1176996454", "I-divergence geometry of probability distributions and minimization problems"),
 "HP86": ("10.1214/aop/1176992362", "Time reversal of diffusions"),
 "Rus95": ("10.1214/aos/1176324703", "Convergence of the iterative proportional fitting procedure"),
 "And82": ("10.1016/0304-4149(82)90051-5", "Reverse-time diffusion equation models"),
 "FL89": (None, "On the scaling of multidimensional matrices"),
 "AGS08": ("10.1007/978-3-7643-8730-8", "Gradient Flows in Metric Spaces and in the Space of Probability Measures"),
 "BGL14": ("10.1007/978-3-319-00227-9", "Analysis and Geometry of Markov Diffusion Operators"),
 "BKRS15": ("10.1090/surv/207", "Fokker-Planck-Kolmogorov Equations"),
 "BLM13": ("10.1093/acprof:oso/9780199535255.001.0001", "Concentration Inequalities A Nonasymptotic Theory of Independence"),
 "KS91": ("10.1007/978-1-4684-0302-2", "Brownian Motion and Stochastic Calculus"),
 "Oks03": ("10.1007/978-3-642-58914-8", "Stochastic Differential Equations An Introduction with Applications"),
 "Tsy09": ("10.1007/978-0-387-79098-8", "Introduction to Nonparametric Estimation"),
}

def get(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)

out = {}
for key, (doi, title) in ITEMS.items():
    print(f"\n=== {key}: {title}")
    cands = {}
    # OpenAlex by DOI, else by title search
    try:
        if doi:
            j = get(f"https://api.openalex.org/works/doi:{doi}")
        else:
            j = get("https://api.openalex.org/works?" + urllib.parse.urlencode({"search": title, "per-page": 3}))
            j = j["results"][0] if j.get("results") else {}
        if j:
            print(" OpenAlex:", j.get("title"), "| oa:", (j.get("open_access") or {}).get("oa_url"))
            for loc in j.get("locations") or []:
                u = loc.get("pdf_url")
                if u: cands.setdefault(u, []).append("openalex:" + (loc.get("source") or {}).get("display_name",""))
            b = j.get("best_oa_location") or {}
            if b.get("pdf_url"): cands.setdefault(b["pdf_url"], []).append("openalex-best")
    except Exception as e:
        print(" OpenAlex ERR", e)
    # CORE works search by title
    try:
        q = urllib.parse.quote('"' + title + '"')
        j = get(f"https://api.core.ac.uk/v3/search/works?q={q}&limit=5")
        for w in j.get("results") or []:
            u = w.get("downloadUrl")
            if u: cands.setdefault(u, []).append("core:" + (w.get("title") or "")[:60])
            for u2 in (w.get("sourceFulltextUrls") or []):
                cands.setdefault(u2, []).append("core-fulltext")
        if j.get("results"): print(" CORE hits:", [(w.get("title") or "")[:70] for w in j["results"][:3]])
    except Exception as e:
        print(" CORE ERR", e)
    # Unpaywall if DOI
    if doi:
        try:
            j = get("https://api.unpaywall.org/v2/" + urllib.parse.quote(doi, safe="") + "?email=reader@mit.edu")
            for loc in j.get("oa_locations") or []:
                u = loc.get("url_for_pdf")
                if u: cands.setdefault(u, []).append("unpaywall")
        except Exception as e:
            print(" Unpaywall ERR", e)
    out[key] = cands
    for u, src in cands.items():
        print("  CAND", u, src)

Path = __import__("pathlib").Path
Path(r"D:\Arkhiv\sources\lecture32_sources\_missing_pdf_candidates.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
print("\nsaved _missing_pdf_candidates.json")
