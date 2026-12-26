#!/usr/bin/env python3
"""Parse lecturebib from lecture32.tex, resolve arXiv IDs (explicit + API title search),
download e-print TeX sources from arXiv, unpack per-key folders, write index."""
import re, os, sys, time, json, tarfile, gzip, urllib.request, urllib.parse, xml.etree.ElementTree as ET
from pathlib import Path

LECTURE = Path(r"D:\Arkhiv\latex\lectures\lecture32.tex")
BASE = Path(r"D:\Arkhiv\sources\lecture32_sources")
BASE.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "lecture32-sources-fetch/1.0 (mailto:kotvo@example.com)"}

def parse_bib():
    text = LECTURE.read_text(encoding="utf-8")
    # \bibentry{KEY}{...} with nested braces: walk braces
    entries = []
    for m in re.finditer(r"\\bibentry\{", text):
        i = m.end()
        # key up to }
        j = text.index("}", i)
        key = text[i:j].strip()
        # skip {
        k = j + 1
        assert text[k] == "{", (key, text[k:k+20])
        depth = 0; p = k; start = k+1
        while p < len(text):
            c = text[p]
            if c == "\\": p += 2; continue
            if c == "{": depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0: break
            p += 1
        body = text[start:p]
        entries.append((key, body.strip()))
    return entries

def clean_title(body):
    # strip authors up to first \emph{...}
    m = re.search(r"\\emph\{([^}]*)\}", body)
    if m: t = m.group(1)
    else:
        # remove latex accents crudely, take after first '. '
        t = re.sub(r"\\emph|\\[a-zA-Z]+", " ", body)
        t = t.split(".")[-2] if "." in t else t
    t = t.replace("$","").strip()
    t = re.sub(r"\\[\"'`^~=.]{0,2}([A-Za-z])", r"\1", t)
    t = re.sub(r"[^A-Za-z0-9 :\-']", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t

def arxiv_api_search(title, delay=3.0):
    q = "ti:" + '"' + title + '"'
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": q, "max_results": 3})
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = r.read()
    except Exception as e:
        print(f"  API err: {e}"); return None
    ns = {"a": "http://www.w3.org/2005/Atom"}
    try:
        root = ET.fromstring(data)
    except Exception as e:
        print(f"  API parse err: {e}"); return None
    time.sleep(delay)
    for e in root.findall("a:entry", ns):
        t = e.findtext("a:title", default="", namespaces=ns).strip()
        t = re.sub(r"\s+", " ", t)
        idurl = e.findtext("a:id", default="", namespaces=ns).strip()
        aid = idurl.rsplit("/",1)[-1] if idurl else ""
        # similarity: normalise
        def norm(s): return re.sub(r"[^a-z0-9]","", s.lower())
        if norm(t)[:60] == norm(title)[:60] or norm(title)[:50] in norm(t) or norm(t)[:50] in norm(title):
            return aid, t
    # return first if plausible?
    entries = root.findall("a:entry", ns)
    if entries:
        e = entries[0]
        t = re.sub(r"\s+"," ", e.findtext("a:title", default="", namespaces=ns).strip())
        aid = e.findtext("a:id", default="", namespaces=ns).strip().rsplit("/",1)[-1]
        print(f"  API first-hit (unverified): {aid} :: {t}")
        return aid, ("UNVERIFIED: "+t)
    return None

def arxiv_exists(aid):
    url = f"https://export.arxiv.org/api/query?id_list={urllib.parse.quote(aid)}"
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = r.read()
    except Exception as e:
        return None
    ns = {"a": "http://www.w3.org/2005/Atom"}
    try:
        root = ET.fromstring(data)
        for e in root.findall("a:entry", ns):
            t = re.sub(r"\s+"," ", e.findtext("a:title", default="", namespaces=ns).strip())
            if t.startswith("Error") or not t: continue
            return t
    except Exception: pass
    return None

entries = parse_bib()
print(f"Parsed {len(entries)} bibentries")
info = {}
for key, body in entries:
    arxiv = None
    m = re.search(r"arXiv:(\d{4}\.\d{4,5})(v\d+)?", body)
    if m: arxiv = m.group(1)
    title = clean_title(body)
    info[key] = {"key": key, "body": body, "title_guess": title, "arxiv_explicit": arxiv}
    print(f"{key:10s} arXiv={arxiv}  title={title[:80]}")

# For those without explicit, try API title search -- SAVE results first
missing = [k for k,v in info.items() if not v["arxiv_explicit"]]
print(f"\nMissing explicit arXiv: {len(missing)}: {missing}\n")
search_results = {}
cache = BASE / "_arxiv_search_cache.json"
if cache.exists():
    try: search_results = json.loads(cache.read_text(encoding="utf-8"))
    except: search_results = {}
for key in missing:
    if key in search_results: continue
    title = info[key]["title_guess"]
    print(f"Searching {key}: {title!r}")
    res = arxiv_api_search(title)
    search_results[key] = {"result": list(res) if res else None}
    cache.write_text(json.dumps(search_results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"  -> {res}")
print("\n=== SEARCH DONE ===")
for k,v in search_results.items():
    print(k, v)
