#!/usr/bin/env python3
import re, time, json, tarfile, gzip, io, urllib.request, urllib.parse, xml.etree.ElementTree as ET
from pathlib import Path

LECTURE = Path(r"D:\Arkhiv\latex\lectures\lecture32.tex")
BASE = Path(r"D:\Arkhiv\sources\lecture32_sources")
RAW = BASE / "_raw_downloads"
RAW.mkdir(parents=True, exist_ok=True)
HEADERS = {"User-Agent": "lecture32-sources-fetch/1.0"}

# arXiv IDs found by title search (verified by exact title match in API results or web search)
FOUND = {
 "AGBRV24": "2310.03725",
 "CE22": "2203.04163",
 "Cut13": "1306.0895",
 "DKMD24": "2409.09347",
 "EAM22": "2109.00709",
 "EAMS22": "2203.05093",
 "Eld13": "1203.0893",
 "Leo12": "1101.3958",
 "Leo12b": "1011.2564",
 "PC19": "1803.00567",
 "Pid22": "2206.01018",
 "WWY24": "2402.07747",
}
# explicitly rejected API false positives: BKRS15->2109.08883 (different paper), HP86->1411.7551, Rus95->2502.20264

def parse_bib():
    text = LECTURE.read_text(encoding="utf-8")
    out=[]
    for m in re.finditer(r"\\bibentry\{", text):
        i=m.end(); j=text.index("}",i); key=text[i:j].strip()
        k=j+1; depth=0; p=k
        while p < len(text):
            c=text[p]
            if c=="\\": p+=2; continue
            if c=="{": depth+=1
            elif c=="}":
                depth-=1
                if depth==0: break
            p+=1
        out.append((key, text[k+1:p].strip()))
    return out

entries = parse_bib()
info={}
for key, body in entries:
    m=re.search(r"arXiv:(\d{4}\.\d{4,5})", body)
    aid = m.group(1) if m else FOUND.get(key)
    info[key]={"key":key,"body":body,"arxiv":aid,"source":"explicit" if m else ("title-search" if aid else None)}

# batch-verify all arXiv IDs via API id_list
aids=[v["arxiv"] for v in info.values() if v["arxiv"]]
print(f"Total {len(info)}, with arXiv {len(aids)}")
url="https://export.arxiv.org/api/query?"+urllib.parse.urlencode({"id_list":",".join(aids),"max_results":len(aids)})
req=urllib.request.Request(url, headers=HEADERS)
with urllib.request.urlopen(req, timeout=60) as r: data=r.read()
ns={"a":"http://www.w3.org/2005/Atom"}
root=ET.fromstring(data)
api_titles={}
for e in root.findall("a:entry", ns):
    idurl=e.findtext("a:id",default="",namespaces=ns).strip()
    aid=idurl.rsplit("/",1)[-1]
    aid=re.sub(r"v\d+$","",aid)
    t=re.sub(r"\s+"," ",e.findtext("a:title",default="",namespaces=ns).strip())
    api_titles[aid]=t
BASE.mkdir(parents=True, exist_ok=True)
for k,v in info.items():
    if v["arxiv"]:
        v["api_title"]=api_titles.get(v["arxiv"],"NOT FOUND IN API")
        print(f"{k:10s} {v['arxiv']:12s} ({v['source']}) :: {v['api_title']}")

def download(aid, dest_raw):
    url=f"https://arxiv.org/e-print/{aid}"
    req=urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=180) as r:
        data=r.read(); ctype=r.headers.get_content_type()
    return data, ctype

results={}
for key, v in info.items():
    aid=v["arxiv"]
    if not aid:
        results[key]={"status":"no_arxiv","arxiv":None}
        continue
    outdir=BASE/key; outdir.mkdir(parents=True, exist_ok=True)
    raw=RAW/f"{key}_{aid}"
    data=None
    if raw.exists() and raw.stat().st_size>1000:
        data=raw.read_bytes(); print(f"{key}: using cached raw {len(data)} bytes")
    else:
        try:
            data,ctype=download(aid, raw)
            raw.write_bytes(data)
            print(f"{key} ({aid}): downloaded {len(data)} bytes")
        except Exception as e:
            print(f"{key} ({aid}): DOWNLOAD FAILED {e}")
            results[key]={"status":"download_failed","arxiv":aid,"error":str(e)}
            time.sleep(2); continue
    time.sleep(1.0)
    # detect type
    is_pdf = data[:4]==b"%PDF"
    is_gzip = data[:2]==b"\x1f\x8b"
    tex_files=[]
    status="unknown"
    if is_pdf:
        (outdir/f"{key}_{aid}.pdf").write_bytes(data)
        status="pdf_only_no_tex_source"
    elif is_gzip:
        # try tar
        bio=io.BytesIO(data)
        try:
            with tarfile.open(fileobj=bio, mode="r:gz") as tf:
                members=tf.getmembers()
                # safety
                for mem in members:
                    if mem.name.startswith("/") or ".." in Path(mem.name).parts:
                        raise ValueError(f"unsafe member {mem.name}")
                tf.extractall(outdir, filter="data")
            status="tex_source_tar_gz"
        except Exception as e:
            # single gzipped tex?
            try:
                dec=gzip.decompress(data)
                if dec[:4]==b"%PDF":
                    (outdir/f"{key}_{aid}.pdf").write_bytes(dec); status="pdf_single_gz"
                else:
                    (outdir/f"{key}_{aid}.tex").write_bytes(dec); status="tex_source_single_gz"
            except Exception as e2:
                status=f"unpack_failed: {e} / {e2}"
    else:
        # maybe plain tex?
        (outdir/f"{key}_{aid}.txt_raw").write_bytes(data)
        status=f"unknown_format_first_bytes={data[:20]!r}"
    tex_files=[str(p.relative_to(outdir)) for p in sorted(outdir.rglob("*")) if p.suffix.lower() in (".tex",".bib",".sty",".cls",".bbl")]
    pdfs=[str(p.relative_to(outdir)) for p in sorted(outdir.rglob("*")) if p.suffix.lower()==".pdf"]
    results[key]={"status":status,"arxiv":aid,"tex_like_files":tex_files,"pdfs_in_extracted":pdfs,
                  "n_files_total":sum(1 for p in outdir.rglob("*") if p.is_file())}
    print(f"  -> {status}, tex-like: {len(tex_files)}, pdfs: {pdfs}")

(BASE/"_download_results.json").write_text(json.dumps({"info":info,"results":results},indent=2,ensure_ascii=False),encoding="utf-8")
print("\nDONE")
from collections import Counter
print(Counter(r["status"] for r in results.values()))
