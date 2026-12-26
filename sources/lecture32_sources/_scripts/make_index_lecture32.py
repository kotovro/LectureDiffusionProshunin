#!/usr/bin/env python3
import re, json, shutil
from pathlib import Path

BASE = Path(r"D:\Arkhiv\sources\lecture32_sources")
data = json.loads((BASE/"_download_results.json").read_text(encoding="utf-8"))
info, results = data["info"], data["results"]

NO_TEX_NOTE = {
 "AGS08": ("Книга (Birkhäuser/Springer, 2-е изд., 2008). Публичного TeX-исходника на arXiv нет.",
           "Gradient Flows in Metric Spaces and in the Space of Probability Measures"),
 "And82": ("Статья 1982 г. (Stochastic Processes and its Applications). arXiv-версии нет.",
           "Reverse-time diffusion equation models"),
 "BGL14": ("Книга (Springer, Grundlehren 348, 2014). Публичного TeX-исходника на arXiv нет.",
           "Analysis and Geometry of Markov Diffusion Operators"),
 "BKRS15": ("Книга (AMS, Math. Surveys and Monographs 207, 2015). Публичного TeX-исходника на arXiv нет. arXiv:2109.08883 — другая, родственная статья, не эта книга.",
            "Fokker--Planck--Kolmogorov Equations"),
 "BLM13": ("Книга (Oxford University Press, 2013). Публичного TeX-исходника на arXiv нет.",
           "Concentration Inequalities: A Nonasymptotic Theory of Independence"),
 "Csi75": ("Статья 1975 г. (Annals of Probability). arXiv-версии нет.",
           "I-divergence geometry of probability distributions and minimization problems"),
 "FL89": ("Статья 1989 г. (Linear Algebra and its Applications). arXiv-версии нет.",
           "On the scaling of multidimensional matrices"),
 "HP86": ("Статья 1986 г. (Annals of Probability). arXiv-версии нет. arXiv:1411.7551 — другая статья с похожим названием, не эта.",
          "Time reversal of diffusions"),
 "Hyv05": ("Статья (JMLR 6:695--709, 2005). На arXiv нет; PDF издателя: https://jmlr.csail.mit.edu/papers/v6/hyvarinen05a.html",
           "Estimation of non-normalized statistical models by score matching"),
 "KS91": ("Книга (Springer, GTM 113, 2-е изд., 1991). Публичного TeX-исходника на arXiv нет.",
          "Brownian Motion and Stochastic Calculus"),
 "Oks03": ("Книга (Springer, 6-е изд., 2003). Публичного TeX-исходника на arXiv нет.",
           "Stochastic Differential Equations: An Introduction with Applications"),
 "PW25": ("Книга (Cambridge University Press, 2025). TeX-исходника книги на arXiv нет (есть более ранние лекционные заметки авторов по теории информации в PDF, это не текст книги).",
          "Information Theory: From Coding to Learning"),
 "Rus95": ("Статья 1995 г. (Annals of Statistics). arXiv-версии нет. arXiv:2502.20264 — свежая работа про IPF, не эта статья.",
           "Convergence of the iterative proportional fitting procedure"),
 "Tsy09": ("Книга (Springer, 2009). Публичного TeX-исходника на arXiv нет.",
           "Introduction to Nonparametric Estimation"),
}

def main_tex(folder: Path):
    cands=[]
    for p in sorted(folder.rglob("*.tex")):
        try: t=p.read_text(encoding="utf-8", errors="ignore")
        except Exception: continue
        if r"\documentclass" in t: cands.append(str(p.relative_to(folder)))
    return cands

rows=[]
for key in sorted(info, key=lambda k: list(info.keys()).index(k)):
    v=info[key]; r=results[key]; folder=BASE/key
    texs=sorted([str(p.relative_to(folder)) for p in folder.rglob("*.tex")]) if folder.exists() else []
    mains=main_tex(folder) if folder.exists() else []
    rows.append((key, v.get("arxiv"), v.get("source"), r["status"], len(texs), mains, v.get("api_title",""), v["body"]))

# stubs for no_arxiv
for key,(note,title) in NO_TEX_NOTE.items():
    folder=BASE/key; folder.mkdir(exist_ok=True)
    body=info[key]["body"]
    stub = (
        f"% {key}.tex -- ЗАГЛУШКА, НЕ ТЕКСТ ИСТОЧНИКА\n"
        f"% Публичной TeX-версии этого источника на arXiv не найдено.\n"
        f"% {note}\n%\n"
        f"% Библиографическая запись из lecture32.tex:\n"
        f"% {body}\n"
    )
    (folder/f"{key}_NO_TEX_SOURCE.tex").write_text(stub, encoding="utf-8")

# bibliography snippet (thebibliography-ready) + .bib
bib_tex=["% Сгенерировано из блока lecturebib в lecture32.tex", "% Использование: вставить внутрь \\begin{thebibliography} ... \\end{thebibliography}, либо см. lecture32_refs.bib"]
simp=[]
for key in info:
    body=info[key]["body"]
    bib_tex.append(f"\\bibitem[{key}]{{{key}}} {body}")
    aid=info[key].get("arxiv")
    eprint = f", eprint = {{arXiv:{aid}}}, archivePrefix = {{arXiv}}" if aid else ""
    note = body.replace("{","(").replace("}",")")
    simp.append(f"@misc{{{key}, note = {{{note}}}{eprint}}}")
(BASE/"lecture32_bibliography.tex").write_text("\n".join(bib_tex)+"\n", encoding="utf-8")
(BASE/"lecture32_refs.bib").write_text("\n\n".join(simp)+"\n", encoding="utf-8")

# README
n_tex=sum(1 for r in rows if r[3].startswith("tex_source"))
n_no=sum(1 for r in rows if r[3]=="no_arxiv")
total_tex=sum(r[4] for r in rows)
lines=[]
lines.append("# Источники лекции 32 — «Диффузионные модели и стохастическое исчисление»")
lines.append("")
lines.append(f"Собрано из блока `lecturebib` в `D:\\Arkhiv\\latex\\lectures\\lecture32.tex` ({len(rows)} источников).")
lines.append("")
lines.append(f"- **TeX-исходники с arXiv скачаны и распакованы: {n_tex}** (в каждой подпапке `КЛЮЧ\\` — исходное дерево arXiv e-print, включая `.tex`, `.bib`, `.sty`/`.cls`, картинки и т.д.).")
lines.append(f"- Всего `.tex`-файлов в распакованных исходниках: {total_tex}.")
lines.append(f"- **Без публичной TeX-версии: {n_no}** — книги и старые журнальные статьи; для них в папке лежит только `{ 'КЛЮЧ_NO_TEX_SOURCE.tex' }` — библиографическая заглушка, не текст источника.")
lines.append(f"- `lecture32_bibliography.tex` — те же записи в виде `\\bibitem` (готово к вставке в `thebibliography`).")
lines.append(f"- `lecture32_refs.bib` — компактная BibTeX-версия (`@misc` с исходной записью в поле `note` и `eprint`, где есть arXiv).")
lines.append(f"- Служебные файлы: `_download_results.json`, `_arxiv_search_cache.json` — результаты загрузки и поиска по arXiv API; `_scripts\\` — скрипты, которыми всё собиралось. Сырые tar.gz с arXiv после распаковки удалены (дублируют распакованые папки); повторно скачиваются по arXiv ID из таблицы.")
lines.append("")
lines.append("Как находили arXiv ID: сначала явные `arXiv:...` из текста лекции (28), затем поиск по точному названию через arXiv API (ещё 12: AGBRV24, CE22, Cut13, DKMD24=2409.09347 найдена веб-поиском, EAM22, EAMS22, Eld13, Leo12, Leo12b=1011.2564 найдена веб-поиском, PC19, Pid22, WWY24). Все ID сверены с названиями через arXiv API. Ложные совпадения API отброшены (BKRS15→2109.08883, HP86→1411.7551, Rus95→2502.20264 — другие работы).")
lines.append("")
lines.append("| Ключ | arXiv | Статус | .tex файлов | Главный .tex (с \\\\documentclass) | Название (arXiv API / из лекции) |")
lines.append("|---|---|---|---|---|---|")
for key, aid, src, status, ntx, mains, api_title, body in rows:
    if aid:
        st=f"TeX ({src})"
        title=api_title
        link=f"https://arxiv.org/abs/{aid}"
        arx=f"[{aid}]({link})"
    else:
        st="нет TeX"
        title=NO_TEX_NOTE[key][1]
        arx="—"
    mstr="<br>".join(f"`{m}`" for m in mains) if mains else "—"
    title=title.replace("|","\\|")
    lines.append(f"| {key} | {arx} | {st} | {ntx} | {mstr} | {title} |")
lines.append("")
lines.append("## Источники без TeX-версии (14)")
lines.append("")
for key,(note,title) in NO_TEX_NOTE.items():
    lines.append(f"- **{key}** — {title}. {note} Запись из лекции: {info[key]['body']}")
lines.append("")
lines.append("## Примечания")
lines.append("")
lines.append("- Исходники принадлежат авторам соответствующих работ; здесь они лежат для учебной работы с лекцией.")
lines.append("- Для части работ arXiv-версия может отличаться от журнальной (версия отправки/препринт).")
lines.append("- Во всех 40 arXiv-случаях e-print оказался именно TeX-исходником (tar.gz или одиночный .tex.gz); PDF-only случаев не попалось.")
(BASE/"README.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
print(f"rows={len(rows)} tex_sources={n_tex} no_arxiv={n_no} total_tex_files={total_tex}")
for r in rows: print(r[0], r[1], r[3], r[4], r[5][:2])
