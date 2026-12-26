# Источники лекции 32 — «Диффузионные модели и стохастическое исчисление»

Собрано из блока `lecturebib` в `D:\Arkhiv\latex\lectures\lecture32.tex` (54 источников).

- **TeX-исходники с arXiv скачаны и распакованы: 40** (в каждой подпапке `КЛЮЧ\` — исходное дерево arXiv e-print, включая `.tex`, `.bib`, `.sty`/`.cls`, картинки и т.д.).
- Всего `.tex`-файлов в распакованных исходниках: 270.
- **Без публичной TeX-версии: 14** — книги и старые журнальные статьи; для них в папке лежит только `КЛЮЧ_NO_TEX_SOURCE.tex` — библиографическая заглушка, не текст источника.
- `lecture32_bibliography.tex` — те же записи в виде `\bibitem` (готово к вставке в `thebibliography`).
- `lecture32_refs.bib` — компактная BibTeX-версия (`@misc` с исходной записью в поле `note` и `eprint`, где есть arXiv).
- **PDF-файлы локально: 42 из 54** (суммарно 303 МБ; для arXiv-статей — `КЛЮЧ_arXivID.pdf` в папке ключа рядом с TeX; ещё 3 статьи (Csi75, HP86, Rus95) — открытый доступ у Project Euclid, локально не скачаны из-за Incapsula-капчи для скриптов, прямые ссылки в разделе «PDF-версии»).
- Служебные файлы: `_download_results.json`, `_arxiv_search_cache.json` — результаты загрузки и поиска по arXiv API; `_scripts\` — скрипты, которыми всё собиралось. Сырые tar.gz с arXiv после распаковки удалены (дублируют распакованые папки); повторно скачиваются по arXiv ID из таблицы.

Как находили arXiv ID: сначала явные `arXiv:...` из текста лекции (28), затем поиск по точному названию через arXiv API (ещё 12: AGBRV24, CE22, Cut13, DKMD24=2409.09347 найдена веб-поиском, EAM22, EAMS22, Eld13, Leo12, Leo12b=1011.2564 найдена веб-поиском, PC19, Pid22, WWY24). Все ID сверены с названиями через arXiv API. Ложные совпадения API отброшены (BKRS15→2109.08883, HP86→1411.7551, Rus95→2502.20264 — другие работы).

| Ключ | arXiv | Статус | .tex файлов | Главный .tex (с \\documentclass) | Название (arXiv API / из лекции) |
|---|---|---|---|---|---|
| ABV23 | [2303.08797](https://arxiv.org/abs/2303.08797) | TeX (explicit) | 23 | `main.tex` | Stochastic Interpolants: A Unifying Framework for Flows and Diffusions |
| AGBRV24 | [2310.03725](https://arxiv.org/abs/2310.03725) | TeX (title-search) | 5 | `icml2024_cameraready.tex` | Stochastic interpolants with data-dependent couplings |
| AGS08 | — | нет TeX | 1 | — | Gradient Flows in Metric Spaces and in the Space of Probability Measures |
| And82 | — | нет TeX | 1 | — | Reverse-time diffusion equation models |
| AV23 | [2209.15571](https://arxiv.org/abs/2209.15571) | TeX (explicit) | 4 | `Building Normalizing Flows With Stochastic Interpolants_ICLR 2\main.tex`<br>`main.tex` | Building Normalizing Flows with Stochastic Interpolants |
| BBDM24 | [2402.18491](https://arxiv.org/abs/2402.18491) | TeX (explicit) | 4 | `No_journal\no_journal.tex`<br>`no_journal.tex` | Dynamical Regimes of Diffusion Models |
| BDD24 | [2305.16860](https://arxiv.org/abs/2305.16860) | TeX (explicit) | 5 | `main.tex` | Error Bounds for Flow Matching Methods |
| BDDD24 | [2308.03686](https://arxiv.org/abs/2308.03686) | TeX (explicit) | 8 | `arxiv.tex`<br>`iclr2024_conference.tex` | Nearly $d$-Linear Convergence Bounds for Diffusion Models via Stochastic Localization |
| BGL14 | — | нет TeX | 1 | — | Analysis and Geometry of Markov Diffusion Operators |
| BKRS15 | — | нет TeX | 1 | — | Fokker--Planck--Kolmogorov Equations |
| BLM13 | — | нет TeX | 1 | — | Concentration Inequalities: A Nonasymptotic Theory of Independence |
| BPMD25 | [2508.17689](https://arxiv.org/abs/2508.17689) | TeX (explicit) | 15 | `neurips_2025.tex` | On the Edge of Memorization in Diffusion Models |
| CCGL23 | [2104.07708](https://arxiv.org/abs/2104.07708) | TeX (explicit) | 1 | `CCGL23_2104.07708.tex` | Time reversal of diffusion processes under a finite entropy condition |
| CCH+23 | [2305.11798](https://arxiv.org/abs/2305.11798) | TeX (explicit) | 14 | `arxiv.tex` | The probability flow ODE is provably fast |
| CCL+23 | [2209.11215](https://arxiv.org/abs/2209.11215) | TeX (explicit) | 2 | `arxiv3.tex` | Sampling is as easy as learning the score: theory for diffusion models with minimal data assumptions |
| CDG25 | [2308.12240](https://arxiv.org/abs/2308.12240) | TeX (explicit) | 3 | `main.tex` | KL Convergence Guarantees for Score diffusion models under minimal data assumptions |
| CE22 | [2203.04163](https://arxiv.org/abs/2203.04163) | TeX (title-search) | 2 | `localization-mixing-june6.tex` | Localization Schemes: A Framework for Proving Mixing Bounds for Markov Chains |
| CLL23 | [2211.01916](https://arxiv.org/abs/2211.01916) | TeX (explicit) | 1 | `main.tex` | Improved Analysis of Score-based Generative Modeling: User-Friendly Bounds under Minimal Smoothness Assumptions |
| Csi75 | — | нет TeX | 1 | — | I-divergence geometry of probability distributions and minimization problems |
| Cut13 | [1306.0895](https://arxiv.org/abs/1306.0895) | TeX (title-search) | 3 | `fast4.tex` | Sinkhorn Distances: Lightspeed Computation of Optimal Transportation Distances |
| DEKRZ26 | [2512.01820](https://arxiv.org/abs/2512.01820) | TeX (explicit) | 2 | `diffusion_arxiv.tex` | Dimension-free error estimate for diffusion model and optimal scheduling |
| DKMD24 | [2409.09347](https://arxiv.org/abs/2409.09347) | TeX (title-search) | 2 | `main.tex` | Schrödinger Bridge Flow for Unpaired Data Translation |
| DTHD21 | [2106.01357](https://arxiv.org/abs/2106.01357) | TeX (explicit) | 4 | `image\tikz.tex`<br>`main.tex` | Diffusion Schrödinger Bridge with Applications to Score-Based Generative Modeling |
| EAM22 | [2109.00709](https://arxiv.org/abs/2109.00709) | TeX (title-search) | 2 | `entro2.tex` | An Information-Theoretic View of Stochastic Localization |
| EAMS22 | [2203.05093](https://arxiv.org/abs/2203.05093) | TeX (title-search) | 8 | `Feb_2024_sampling_sk_arxiv.tex` | Sampling from the Sherrington-Kirkpatrick Gibbs measure via algorithmic stochastic localization |
| Eld13 | [1203.0893](https://arxiv.org/abs/1203.0893) | TeX (title-search) | 1 | `Eld13_1203.0893.tex` | Thin shell implies spectral gap up to polylog via a stochastic localization scheme |
| FL89 | — | нет TeX | 1 | — | On the scaling of multidimensional matrices |
| FPHDP25 | [2510.02305](https://arxiv.org/abs/2510.02305) | TeX (explicit) | 7 | `arxiv.tex` | Diffusion Models and the Manifold Hypothesis: Log-Domain Smoothing is Geometry Adaptive |
| FRDD26 | [2507.03756](https://arxiv.org/abs/2507.03756) | TeX (explicit) | 13 | `main.tex` | Implicit Regularisation in Diffusion Models: An Algorithm-Dependent Generalisation Analysis |
| HJA20 | [2006.11239](https://arxiv.org/abs/2006.11239) | TeX (explicit) | 1 | `main.tex` | Denoising Diffusion Probabilistic Models |
| HP86 | — | нет TeX | 1 | — | Time reversal of diffusions |
| Hyv05 | — | нет TeX | 1 | — | Estimation of non-normalized statistical models by score matching |
| KGSM24 | [2310.02557](https://arxiv.org/abs/2310.02557) | TeX (explicit) | 2 | `main.tex` | Generalization in diffusion models arises from geometry-adaptive harmonic representations |
| KS91 | — | нет TeX | 1 | — | Brownian Motion and Stochastic Calculus |
| LCBNL23 | [2210.02747](https://arxiv.org/abs/2210.02747) | TeX (explicit) | 2 | `fm_arxiv_v2.tex` | Flow Matching for Generative Modeling |
| Leo12 | [1101.3958](https://arxiv.org/abs/1101.3958) | TeX (title-search) | 1 | `Leo12_1101.3958.tex` | Girsanov theory under a finite entropy condition |
| Leo12b | [1011.2564](https://arxiv.org/abs/1011.2564) | TeX (title-search) | 1 | `Leo12b_1011.2564.tex` | From the Schrödinger problem to the Monge-Kantorovich problem |
| Leo14 | [1308.0215](https://arxiv.org/abs/1308.0215) | TeX (explicit) | 1 | `Leo14_1308.0215.tex` | A survey of the Schrödinger problem and some of its connections with optimal transport |
| LGL23 | [2209.03003](https://arxiv.org/abs/2209.03003) | TeX (explicit) | 9 | `main.tex` | Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow |
| LLT22 | [2206.06227](https://arxiv.org/abs/2206.06227) | TeX (explicit) | 21 | `main.tex`<br>`neurips.tex` | Convergence for score-based generative modeling with polynomial complexity |
| LWCC24 | [2306.09251](https://arxiv.org/abs/2306.09251) | TeX (explicit) | 20 | `DiffusionSGM.tex` | Towards Faster Non-Asymptotic Convergence for Diffusion-Based Generative Models |
| LY24 | [2409.18959](https://arxiv.org/abs/2409.18959) | TeX (explicit) | 9 | `main.tex` | O(d/T) Convergence Theory for Diffusion Probabilistic Models under Minimal Assumptions |
| Mon23 | [2305.10690](https://arxiv.org/abs/2305.10690) | TeX (explicit) | 2 | `diff_rev.tex` | Sampling, Diffusions, and Stochastic Localization |
| OAS23 | [2303.01861](https://arxiv.org/abs/2303.01861) | TeX (explicit) | 9 | `main.tex`<br>`trash\main2022.tex` | Diffusion Models are Minimax Optimal Distribution Estimators |
| Oks03 | — | нет TeX | 1 | — | Stochastic Differential Equations: An Introduction with Applications |
| PAD25 | [2410.09046](https://arxiv.org/abs/2410.09046) | TeX (explicit) | 2 | `main.tex` | Linear Convergence of Diffusion Models Under the Manifold Hypothesis |
| PC19 | [1803.00567](https://arxiv.org/abs/1803.00567) | TeX (title-search) | 18 | `ComputationalOT.tex`<br>`logos\sample.tex` | Computational Optimal Transport |
| Pid22 | [2206.01018](https://arxiv.org/abs/2206.01018) | TeX (title-search) | 1 | `neurips_2022.tex` | Score-Based Generative Models Detect Manifolds |
| PW25 | — | нет TeX | 1 | — | Information Theory: From Coding to Learning |
| Rus95 | — | нет TeX | 1 | — | Convergence of the iterative proportional fitting procedure |
| SDCD23 | [2303.16852](https://arxiv.org/abs/2303.16852) | TeX (explicit) | 2 | `main.tex` | Diffusion Schrödinger Bridge Matching |
| SSK+21 | [2011.13456](https://arxiv.org/abs/2011.13456) | TeX (explicit) | 24 | `main.tex`<br>`score sde (v2)_arXiv\main.tex` | Score-Based Generative Modeling through Stochastic Differential Equations |
| Tsy09 | — | нет TeX | 1 | — | Introduction to Nonparametric Estimation |
| WWY24 | [2402.07747](https://arxiv.org/abs/2402.07747) | TeX (title-search) | 2 | `main.tex` | Optimal score estimation via empirical Bayes smoothing |

## Источники без TeX-версии (14)

- **AGS08** — Gradient Flows in Metric Spaces and in the Space of Probability Measures. Книга (Birkhäuser/Springer, 2-е изд., 2008). Публичного TeX-исходника на arXiv нет. Запись из лекции: L.~Ambrosio, N.~Gigli, G.~Savar\'e. \emph{Gradient Flows in Metric Spaces and in the Space of Probability Measures}. 2nd ed., Birkh\"auser, 2008.
- **And82** — Reverse-time diffusion equation models. Статья 1982 г. (Stochastic Processes and its Applications). arXiv-версии нет. Запись из лекции: B.~D.~O.~Anderson. \emph{Reverse-time diffusion equation models}. Stochastic Process. Appl. 12(3):313--326, 1982.
- **BGL14** — Analysis and Geometry of Markov Diffusion Operators. Книга (Springer, Grundlehren 348, 2014). Публичного TeX-исходника на arXiv нет. Запись из лекции: D.~Bakry, I.~Gentil, M.~Ledoux. \emph{Analysis and Geometry of Markov Diffusion Operators}. Grundlehren Math. Wiss. 348, Springer, 2014.
- **BKRS15** — Fokker--Planck--Kolmogorov Equations. Книга (AMS, Math. Surveys and Monographs 207, 2015). Публичного TeX-исходника на arXiv нет. arXiv:2109.08883 — другая, родственная статья, не эта книга. Запись из лекции: V.~I.~Bogachev, N.~V.~Krylov, M.~R\"ockner, S.~V.~Shaposhnikov. \emph{Fokker--Planck--Kolmogorov Equations}. Math. Surveys Monogr. 207, AMS, 2015.
- **BLM13** — Concentration Inequalities: A Nonasymptotic Theory of Independence. Книга (Oxford University Press, 2013). Публичного TeX-исходника на arXiv нет. Запись из лекции: S.~Boucheron, G.~Lugosi, P.~Massart. \emph{Concentration Inequalities: A Nonasymptotic Theory of Independence}. Oxford Univ. Press, 2013.
- **Csi75** — I-divergence geometry of probability distributions and minimization problems. Статья 1975 г. (Annals of Probability). arXiv-версии нет. Запись из лекции: I.~Csisz\'ar. \emph{I-divergence geometry of probability distributions and minimization problems}. Ann. Probab. 3(1):146--158, 1975.
- **FL89** — On the scaling of multidimensional matrices. Статья 1989 г. (Linear Algebra and its Applications). arXiv-версии нет. Запись из лекции: J.~Franklin, J.~Lorenz. \emph{On the scaling of multidimensional matrices}. Linear Algebra Appl. 114/115:717--735, 1989.
- **HP86** — Time reversal of diffusions. Статья 1986 г. (Annals of Probability). arXiv-версии нет. arXiv:1411.7551 — другая статья с похожим названием, не эта. Запись из лекции: U.~G.~Haussmann, \'E.~Pardoux. \emph{Time reversal of diffusions}. Ann. Probab. 14(4):1188--1205, 1986.
- **Hyv05** — Estimation of non-normalized statistical models by score matching. Статья (JMLR 6:695--709, 2005). На arXiv нет; PDF издателя: https://jmlr.csail.mit.edu/papers/v6/hyvarinen05a.html Запись из лекции: A.~Hyv\"arinen. \emph{Estimation of non-normalized statistical models by score matching}. J. Mach. Learn. Res. 6:695--709, 2005.
- **KS91** — Brownian Motion and Stochastic Calculus. Книга (Springer, GTM 113, 2-е изд., 1991). Публичного TeX-исходника на arXiv нет. Запись из лекции: I.~Karatzas, S.~E.~Shreve. \emph{Brownian Motion and Stochastic Calculus}. 2nd ed., Grad. Texts in Math. 113, Springer, 1991.
- **Oks03** — Stochastic Differential Equations: An Introduction with Applications. Книга (Springer, 6-е изд., 2003). Публичного TeX-исходника на arXiv нет. Запись из лекции: B.~\O ksendal. \emph{Stochastic Differential Equations: An Introduction with Applications}. 6th ed., Springer, 2003.
- **PW25** — Information Theory: From Coding to Learning. Книга (Cambridge University Press, 2025). TeX-исходника книги на arXiv нет (есть более ранние лекционные заметки авторов по теории информации в PDF, это не текст книги). Запись из лекции: Y.~Polyanskiy, Y.~Wu. \emph{Information Theory: From Coding to Learning}. Cambridge Univ. Press, 2025.
- **Rus95** — Convergence of the iterative proportional fitting procedure. Статья 1995 г. (Annals of Statistics). arXiv-версии нет. arXiv:2502.20264 — свежая работа про IPF, не эта статья. Запись из лекции: L.~R\"uschendorf. \emph{Convergence of the iterative proportional fitting procedure}. Ann. Statist. 23(4):1160--1174, 1995.
- **Tsy09** — Introduction to Nonparametric Estimation. Книга (Springer, 2009). Публичного TeX-исходника на arXiv нет. Запись из лекции: A.~B.~Tsybakov. \emph{Introduction to Nonparametric Estimation}. Springer, 2009.

## Примечания

- Исходники принадлежат авторам соответствующих работ; здесь они лежат для учебной работы с лекцией.
- Для части работ arXiv-версия может отличаться от журнальной (версия отправки/препринт).
- Во всех 40 arXiv-случаях e-print оказался именно TeX-исходником (tar.gz или одиночный .tex.gz); PDF-only случаев не попалось.

## PDF-версии

Локальных PDF-файлов: 42 из 54. Для arXiv-статей PDF лежит рядом с TeX-исходниками (`КЛЮЧ_arXivID.pdf`). Для остальных PDF взят из открытого доступа издателя/авторов, если нашёлся; платные книги и закрытые статьи с пиратских зеркал не качались.

| Ключ | PDF-файл | Источник | Размер МБ |
|---|---|---|---|
| ABV23 | `ABV23_2303.08797.pdf` | arXiv | 14.1 |
| AGBRV24 | `AGBRV24_2310.03725.pdf` | arXiv | 28.3 |
| AGS08 | — | Книга Birkhäuser/Springer 2008, платный доступ; свободного авторского PDF нет. | |
| And82 | — | Статья Elsevier, doi:10.1016/0304-4149(82)90051-5 (PII 0304414982900515), платный доступ; ScienceDirect скриптам отдаёт капчу. В репозитории ANU файл не приложен. | |
| AV23 | `AV23_2209.15571.pdf` | arXiv | 5.0 |
| BBDM24 | `BBDM24_2402.18491.pdf` | arXiv | 7.3 |
| BDD24 | `BDD24_2305.16860.pdf` | arXiv | 0.3 |
| BDDD24 | `BDDD24_2308.03686.pdf` | arXiv | 0.6 |
| BGL14 | — | Книга Springer 2014, платный доступ; свободного авторского PDF книги нет. | |
| BKRS15 | — | Книга AMS 2015, платный доступ; свободного авторского PDF книги нет. | |
| BLM13 | — | Книга OUP 2013; ссылка 'PDF' на сайте Boucheron ведёт на платный DOI издателя. Свободного PDF нет. | |
| BPMD25 | `BPMD25_2508.17689.pdf` | arXiv | 0.8 |
| CCGL23 | `CCGL23_2104.07708.pdf` | arXiv | 0.6 |
| CCH+23 | `CCH+23_2305.11798.pdf` | arXiv | 1.0 |
| CCL+23 | `CCL+23_2209.11215.pdf` | arXiv | 0.4 |
| CDG25 | `CDG25_2308.12240.pdf` | arXiv | 0.6 |
| CE22 | `CE22_2203.04163.pdf` | arXiv | 0.6 |
| CLL23 | `CLL23_2211.01916.pdf` | arXiv | 0.4 |
| Csi75 | — (OA у издателя) | Открытый доступ у издателя (Project Euclid, IMS): https://projecteuclid.org/journals/annals-of-probability/volume-3/issue-1/I-divergence-geometry-of-probability-distributions-and-minimization-problems/10.1214/aop/1176996454.pdf — автоматически не скачивается: Incapsula отдаёт скриптам JS-капчу, в браузере открывается свободно. | |
| Cut13 | `Cut13_1306.0895.pdf` | arXiv | 1.0 |
| DEKRZ26 | `DEKRZ26_2512.01820.pdf` | arXiv | 0.6 |
| DKMD24 | `DKMD24_2409.09347.pdf` | arXiv | 47.2 |
| DTHD21 | `DTHD21_2106.01357.pdf` | arXiv | 7.8 |
| EAM22 | `EAM22_2109.00709.pdf` | arXiv | 0.1 |
| EAMS22 | `EAMS22_2203.05093.pdf` | arXiv | 0.5 |
| Eld13 | `Eld13_1203.0893.pdf` | arXiv | 0.3 |
| FL89 | — | Статья Elsevier (Linear Algebra Appl. 114-115:717-735, 1989; PII 0024379589904904), платный доступ; ScienceDirect скриптам отдаёт капчу. Открытого PDF не нашлось. | |
| FPHDP25 | `FPHDP25_2510.02305.pdf` | arXiv | 2.2 |
| FRDD26 | `FRDD26_2507.03756.pdf` | arXiv | 1.2 |
| HJA20 | `HJA20_2006.11239.pdf` | arXiv | 10.3 |
| HP86 | — (OA у издателя) | Открытый доступ у издателя (Project Euclid, IMS): https://projecteuclid.org/journals/annals-of-probability/volume-14/issue-4/Time-reversal-of-diffusions/10.1214/aop/1176992362.pdf — автоматически не скачивается: Incapsula отдаёт скриптам JS-капчу, в браузере открывается свободно. | |
| Hyv05 | `Hyv05.pdf` | JMLR (издатель, открытый доступ) | 0.2 |
| KGSM24 | `KGSM24_2310.02557.pdf` | arXiv | 7.0 |
| KS91 | — | Книга Springer 1991, платный доступ; свободного авторского PDF нет. | |
| LCBNL23 | `LCBNL23_2210.02747.pdf` | arXiv | 25.1 |
| Leo12 | `Leo12_1101.3958.pdf` | arXiv | 0.4 |
| Leo12b | `Leo12b_1011.2564.pdf` | arXiv | 0.5 |
| Leo14 | `Leo14_1308.0215.pdf` | arXiv | 0.6 |
| LGL23 | `LGL23_2209.03003.pdf` | arXiv | 18.0 |
| LLT22 | `LLT22_2206.06227.pdf` | arXiv | 0.5 |
| LWCC24 | `LWCC24_2306.09251.pdf` | arXiv | 0.9 |
| LY24 | `LY24_2409.18959.pdf` | arXiv | 0.6 |
| Mon23 | `Mon23_2305.10690.pdf` | arXiv | 12.0 |
| OAS23 | `OAS23_2303.01861.pdf` | arXiv | 0.9 |
| Oks03 | — | Книга Springer 2003, платный доступ; свободного авторского PDF нет. | |
| PAD25 | `PAD25_2410.09046.pdf` | arXiv | 0.9 |
| PC19 | `PC19_1803.00567.pdf` | arXiv | 42.4 |
| Pid22 | `Pid22_2206.01018.pdf` | arXiv | 8.5 |
| PW25 | `PW25_draft_author-copy.pdf` | авторский драфт с личной страницы Y. Polyanskiy (MIT), для личного использования по разрешению авторов; не финальная печатная версия CUP 2025 | 5.5 |
| Rus95 | — (OA у издателя) | Открытый доступ у издателя (Project Euclid, IMS): https://projecteuclid.org/journals/annals-of-statistics/volume-23/issue-4/Convergence-of-the-iterative-proportional-fitting-procedure/10.1214/aos/1176324703.pdf — автоматически не скачивается: Incapsula отдаёт скриптам JS-капчу, в браузере открывается свободно. | |
| SDCD23 | `SDCD23_2303.16852.pdf` | arXiv | 19.9 |
| SSK+21 | `SSK+21_2011.13456.pdf` | arXiv | 26.9 |
| Tsy09 | — | Книга Springer 2009, платный доступ; свободного авторского PDF нет. | |
| WWY24 | `WWY24_2402.07747.pdf` | arXiv | 0.4 |

## DOI источников без локального PDF

- **And82** (статья, Elsevier, платный доступ): [10.1016/0304-4149(82)90051-5](https://doi.org/10.1016/0304-4149(82)90051-5)
- **Csi75** (статья, OA Project Euclid): [10.1214/aop/1176996454](https://doi.org/10.1214/aop/1176996454)
- **FL89** (статья, Elsevier, платный доступ): [10.1016/0024-3795(89)90490-4](https://doi.org/10.1016/0024-3795(89)90490-4)
- **HP86** (статья, OA Project Euclid): [10.1214/aop/1176992362](https://doi.org/10.1214/aop/1176992362)
- **Rus95** (статья, OA Project Euclid): [10.1214/aos/1176324703](https://doi.org/10.1214/aos/1176324703)
- **AGS08** (книга, Birkhäuser 2008, 2-е изд.): [10.1007/978-3-7643-8722-8](https://doi.org/10.1007/978-3-7643-8722-8)
- **BGL14** (книга, Springer 2014): [10.1007/978-3-319-00227-9](https://doi.org/10.1007/978-3-319-00227-9)
- **BKRS15** (книга, AMS 2015): [10.1090/surv/207](https://doi.org/10.1090/surv/207)
- **BLM13** (книга, OUP 2013): [10.1093/acprof:oso/9780199535255.001.0001](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001)
- **KS91** (книга, Springer 1991): [10.1007/978-1-4612-0949-2](https://doi.org/10.1007/978-1-4612-0949-2)
- **Oks03** (книга, Springer 2003, 6-е изд.; DOI на corrected printing): [10.1007/978-3-642-14394-6](https://doi.org/10.1007/978-3-642-14394-6)
- **Tsy09** (книга, Springer 2009): [10.1007/b13794](https://doi.org/10.1007/b13794)
