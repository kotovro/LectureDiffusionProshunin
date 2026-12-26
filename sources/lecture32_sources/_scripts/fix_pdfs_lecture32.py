#!/usr/bin/env python3
"""Fix Hyv05 (correct JMLR URL), annotate Euclid OA articles blocked by Incapsula bot-wall,
rebuild the PDF section of README.md from _pdf_results.json."""
import json, urllib.request, shutil, os
from pathlib import Path

BASE = Path(r"D:\Arkhiv\sources\lecture32_sources")
res = json.loads((BASE/"_pdf_results.json").read_text(encoding="utf-8"))
info = json.loads((BASE/"_download_results.json").read_text(encoding="utf-8"))["info"]

# Hyv05
url = "https://jmlr.csail.mit.edu/papers/volume6/hyvarinen05a/hyvarinen05a.pdf"
dest = BASE/"Hyv05"/"Hyv05.pdf"
tmp = Path(os.environ["TEMP"])/"testpdf"/"hyv.pdf"
if tmp.exists() and tmp.read_bytes()[:4]==b"%PDF":
    shutil.copyfile(tmp, dest)
else:
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r: blob=r.read()
    assert blob[:4]==b"%PDF"
    dest.write_bytes(blob)
res["Hyv05"] = {"status":"ok","file":"Hyv05.pdf","bytes":dest.stat().st_size,"url":url,
                "source":"JMLR (издатель, открытый доступ)"}
print("Hyv05 OK", dest.stat().st_size)

EUCLID = {
 "Csi75": "https://projecteuclid.org/journals/annals-of-probability/volume-3/issue-1/I-divergence-geometry-of-probability-distributions-and-minimization-problems/10.1214/aop/1176996454.pdf",
 "HP86": "https://projecteuclid.org/journals/annals-of-probability/volume-14/issue-4/Time-reversal-of-diffusions/10.1214/aop/1176992362.pdf",
 "Rus95": "https://projecteuclid.org/journals/annals-of-statistics/volume-23/issue-4/Convergence-of-the-iterative-proportional-fitting-procedure/10.1214/aos/1176324703.pdf",
}
for k,u in EUCLID.items():
    res[k] = {"status":"oa_link_only","url":u,
              "note":f"Открытый доступ у издателя (Project Euclid, IMS): {u} — автоматически не скачивается: Incapsula отдаёт скриптам JS-капчу, в браузере открывается свободно."}
res["And82"] = {"status":"not_found","note":"Статья Elsevier, doi:10.1016/0304-4149(82)90051-5 (PII 0304414982900515), платный доступ; ScienceDirect скриптам отдаёт капчу. В репозитории ANU файл не приложен."}
res["FL89"] = {"status":"not_found","note":"Статья Elsevier (Linear Algebra Appl. 114-115:717-735, 1989; PII 0024379589904904), платный доступ; ScienceDirect скриптам отдаёт капчу. Открытого PDF не нашлось."}
(BASE/"_pdf_results.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")

ok = [k for k,r in res.items() if r["status"]=="ok"]
readme = BASE/"README.md"
text = readme.read_text(encoding="utf-8")
marker = "\n## PDF-версии"
if marker in text: text = text[:text.index(marker)].rstrip()+"\n"
import re
text = re.sub(r"- \*\*PDF-версии статей:.*?\(.*?\).*?\n", "", text, count=1)
total = sum(r.get("bytes",0) for r in res.values() if r["status"]=="ok")
bullet = (f"- **PDF-файлы локально: {len(ok)} из 54** (суммарно {total/1e6:.0f} МБ; для arXiv-статей — `КЛЮЧ_arXivID.pdf` в папке ключа рядом с TeX; ещё 3 статьи (Csi75, HP86, Rus95) — открытый доступ у Project Euclid, локально не скачаны из-за Incapsula-капчи для скриптов, прямые ссылки в разделе «PDF-версии»).\n")
text = text.replace("- Служебные файлы:", bullet+"- Служебные файлы:", 1)

sec = ["## PDF-версии", "",
 f"Локальных PDF-файлов: {len(ok)} из 54. Для arXiv-статей PDF лежит рядом с TeX-исходниками (`КЛЮЧ_arXivID.pdf`). Для остальных PDF взят из открытого доступа издателя/авторов, если нашёлся; платные книги и закрытые статьи с пиратских зеркал не качались.",
 "", "| Ключ | PDF-файл | Источник | Размер МБ |", "|---|---|---|---|"]
for key in info:
    r = res[key]
    if r["status"]=="ok":
        sec.append(f"| {key} | `{r['file']}` | {r['source']} | {r['bytes']/1e6:.1f} |")
    elif r["status"]=="oa_link_only":
        sec.append(f"| {key} | — (OA у издателя) | {r['note']} | |")
    else:
        sec.append(f"| {key} | — | {r.get('note') or r.get('error') or r['status']} | |")
sec.append("")
readme.write_text(text.rstrip()+"\n\n"+"\n".join(sec)+"\n", encoding="utf-8")
print(f"PDF ok={len(ok)} total_MB={total/1e6:.0f}; README rebuilt")
