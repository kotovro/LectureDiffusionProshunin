#!/usr/bin/env python3
import json, time, urllib.request
from pathlib import Path

BASE = Path(r"D:\Arkhiv\sources\lecture32_sources")
HEADERS = {"User-Agent": "Mozilla/5.0 lecture32-sources-pdf-fetch/1.0"}
data = json.loads((BASE/"_download_results.json").read_text(encoding="utf-8"))
info = data["info"]

EXTRA = {
 "Hyv05": ("https://jmlr.csail.mit.edu/papers/v6/hyvarinen05a/hyvarinen05a.pdf", "Hyv05.pdf", "JMLR (издатель, открытый доступ)"),
 "PW25": ("https://people.lids.mit.edu/yp/homepage/data/itbook-export.pdf", "PW25_draft_author-copy.pdf", "авторский драфт с личной страницы Y. Polyanskiy (MIT), для личного использования по разрешению авторов; не финальная печатная версия CUP 2025"),
 "Csi75": ("https://projecteuclid.org/journals/annals-of-probability/volume-3/issue-1/I-divergence-geometry-of-probability-distributions-and-minimization-problems/10.1214/aop/1176996454.pdf", "Csi75.pdf", "Project Euclid (IMS, открытый доступ), doi:10.1214/aop/1176996454"),
 "HP86": ("https://projecteuclid.org/journals/annals-of-probability/volume-14/issue-4/Time-reversal-of-diffusions/10.1214/aop/1176992362.pdf", "HP86.pdf", "Project Euclid (IMS, открытый доступ), doi:10.1214/aop/1176992362"),
 "Rus95": ("https://projecteuclid.org/journals/annals-of-statistics/volume-23/issue-4/Convergence-of-the-iterative-proportional-fitting-procedure/10.1214/aos/1176324703.pdf", "Rus95.pdf", "Project Euclid (IMS, открытый доступ), doi:10.1214/aos/1176324703"),
}
NO_PDF = {
 "And82": "Статья Elsevier (Stochastic Processes Appl. 1982), платный доступ; в репозитории ANU файл не приложен. Открытого PDF не нашлось.",
 "FL89": "Статья Elsevier (Linear Algebra Appl. 1989), платный доступ. Открытого PDF не нашлось.",
 "AGS08": "Книга Birkhäuser/Springer 2008, платный доступ; свободного авторского PDF нет.",
 "BGL14": "Книга Springer 2014, платный доступ; свободного авторского PDF книги нет.",
 "BKRS15": "Книга AMS 2015, платный доступ; свободного авторского PDF книги нет.",
 "BLM13": "Книга OUP 2013; ссылка 'PDF' на сайте Boucheron ведёт на платный DOI издателя. Свободного PDF нет.",
 "KS91": "Книга Springer 1991, платный доступ; свободного авторского PDF нет.",
 "Oks03": "Книга Springer 2003, платный доступ; свободного авторского PDF нет.",
 "Tsy09": "Книга Springer 2009, платный доступ; свободного авторского PDF нет.",
}

def fetch(url, dest: Path):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=300) as r:
        blob = r.read()
    if blob[:4] != b"%PDF":
        raise ValueError(f"not PDF, first bytes {blob[:40]!r}, len {len(blob)}")
    dest.write_bytes(blob)
    return len(blob)

results = {}
for key, v in info.items():
    folder = BASE/key
    folder.mkdir(parents=True, exist_ok=True)
    aid = v.get("arxiv")
    if aid:
        dest = folder/f"{key}_{aid}.pdf"
        url = f"https://arxiv.org/pdf/{aid}.pdf"
        srcnote = "arXiv"
        if dest.exists() and dest.stat().st_size > 10000 and dest.read_bytes()[:4]==b"%PDF":
            results[key] = {"status":"ok_cached","file":dest.name,"bytes":dest.stat().st_size,"url":url,"source":srcnote}
            print(f"{key}: cached {dest.name}")
            continue
        for attempt in (1,2):
            try:
                n = fetch(url, dest)
                results[key] = {"status":"ok","file":dest.name,"bytes":n,"url":url,"source":srcnote}
                print(f"{key} ({aid}): OK {n} bytes")
                break
            except Exception as e:
                print(f"{key} ({aid}): attempt {attempt} FAILED {e}")
                time.sleep(3)
        else:
            results[key] = {"status":"failed","file":None,"url":url,"source":srcnote}
        time.sleep(1.0)
    elif key in EXTRA:
        url, fname, srcnote = EXTRA[key]
        dest = folder/fname
        try:
            n = fetch(url, dest)
            results[key] = {"status":"ok","file":fname,"bytes":n,"url":url,"source":srcnote}
            print(f"{key}: OK from {srcnote} {n} bytes")
        except Exception as e:
            print(f"{key}: FAILED {e} <- {url}")
            results[key] = {"status":"failed","error":str(e),"url":url,"source":srcnote}
        time.sleep(1.0)
    else:
        results[key] = {"status":"not_found","note":NO_PDF.get(key,"")}

(BASE/"_pdf_results.json").write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")

ok = [k for k,r in results.items() if r["status"].startswith("ok")]
print(f"\nPDF OK: {len(ok)}/54")
for k,r in results.items():
    if not r["status"].startswith("ok"): print("NO PDF:", k, r["status"], r.get("note","")[:100], r.get("error",""))

# --- update README ---
readme = BASE/"README.md"
text = readme.read_text(encoding="utf-8")
# strip previous PDF section if present
marker = "\n## PDF-версии"
if marker in text:
    text = text[:text.index(marker)].rstrip() + "\n"
total_bytes = sum(r.get("bytes",0) for r in results.values() if r["status"].startswith("ok"))
bullet = f"- **PDF-версии статей: {len(ok)} из 54** (суммарно {total_bytes/1e6:.0f} МБ; для arXiv-статей файл `КЛЮЧ_arXivID.pdf` в папке ключа, рядом с TeX-исходниками; для остальных — откуда удалось легально взять, см. раздел «PDF-версии» ниже).\n"
if "PDF-версии статей:" not in text:
    text = text.replace("- Служебные файлы:", bullet + "- Служебные файлы:", 1)
sec = []
sec.append("## PDF-версии")
sec.append("")
sec.append(f"PDF скачан для {len(ok)} из 54 источников. Для arXiv-статей PDF лежит рядом с TeX-исходниками (`КЛЮЧ_arXivID.pdf`). Для источников без arXiv PDF взят из открытого доступа издателя/авторов, если нашёлся; платные книги и статьи с закрытым доступом не качались с пиратских зеркал.")
sec.append("")
sec.append("| Ключ | PDF-файл | Источник | Размер МБ |")
sec.append("|---|---|---|---|")
for key in info:
    r = results[key]
    if r["status"].startswith("ok"):
        sec.append(f"| {key} | `{r['file']}` | {r['source']} | {r['bytes']/1e6:.1f} |")
    else:
        sec.append(f"| {key} | — | {r.get('note') or r.get('error') or r['status']} | |")
sec.append("")
readme.write_text(text.rstrip() + "\n\n" + "\n".join(sec) + "\n", encoding="utf-8")
print("README updated")
