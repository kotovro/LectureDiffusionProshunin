# Lecture 32. Диффузионные модели и стохастическое исчисление

Материалы лекции 32 курса «Математическая теория глубокого обучения»:
оригинальная лекция, дополненная («астрифицированная») версия и слайды.

## Структура

```
original/
  lecture32.tex        оригинальная лекция (глава курса, без преамбулы)
  preamble.tex         общая преамбула курса
  standalone.tex       обёртка для отдельной сборки оригинальной лекции
  lecture32.pdf        собранная оригинальная лекция, 28 с.

astrficated/
  lecture32-astrficated.tex          дополненная лекция (нужна папка fig32/)
  lecture32-astrficated.pdf           её PDF, 44 с.
  lecture32-astrficated-single.tex   та же лекция одним файлом (22 рисунка в base64)
  lecture32-astrficated-single.pdf   её PDF, 44 с.
  fig32/                             22 PNG + theorems.tex для многофайловой версии

slides/
  lecture32-slides-astrficated.tex   исходник презентации
  lecture32-slides-astrficated.pdf   её PDF, 57 с. (56 слайдов + обложка)
  fig32/                             30 PNG + theorems.tex
```

## Что нужно для сборки

- **XeLaTeX** (рекомендуется; файлы рассчитаны на `fontspec` и русский `babel`).
- Пакеты TeX: `iftex`, `fontspec`, `babel`, `geometry`, `amsmath`, `amssymb`,
  `amsthm`, `mathtools`, `bm`, `enumitem`, `booktabs`, `xcolor`, `graphicx`,
  `tikz`, `pgfplots`, `microtype`, `csquotes`, `fancyhdr`, `hyperref`,
  `cleveref`; опционально `dsfont`. В MiKTeX ставятся автоматически.
- Шрифты CMU Serif/Sans/Typewriter (`cmunrm.otf` и т. п.); при отсутствии
  преамбула откатывается на FreeSerif или Times New Roman.
- BibTeX/Biber не нужен: библиография встроена в `.tex`.
- Для однофайловой лекции дополнительно нужен `-shell-escape` (Windows:
  используются `certutil` и PowerShell для распаковки встроенных PNG).

## Сборка

Все команды выполняются из соответствующего каталога.

### 1. Оригинальная лекция

`lecture32.tex` — глава курса без преамбулы; `standalone.tex` подключает
`preamble.tex` и `lecture32.tex`.

```powershell
cd original
xelatex -jobname=lecture32 standalone.tex
xelatex -jobname=lecture32 standalone.tex
```

Результат: `original/lecture32.pdf` (28 с.).

### 2. Дополненная лекция (многофайловая)

```powershell
cd astrficated
xelatex lecture32-astrficated.tex
xelatex lecture32-astrficated.tex
```

Результат: `astrficated/lecture32-astrficated.pdf` (44 с.). Нужна папка
`fig32/` рядом с `.tex`.

### 3. Дополненная лекция одним файлом

```powershell
cd astrficated
xelatex -shell-escape lecture32-astrficated-single.tex
xelatex -shell-escape lecture32-astrficated-single.tex
```

Результат: `astrficated/lecture32-astrficated-single.pdf` (44 с.). В файле
встроены `fig32/theorems.tex` и все 22 рисунка (base64). При первой сборке
создаётся `fig32/`, PNG декодируются, временные `.b64` удаляются. Без
`-shell-escape` XeLaTeX не может извлечь двоичные данные и останавливается
с сообщением `Compile with: xelatex -shell-escape ...`.

### 4. Презентация

```powershell
cd slides
xelatex lecture32-slides-astrficated.tex
xelatex lecture32-slides-astrficated.tex
```

Результат: `slides/lecture32-slides-astrficated.pdf` (57 с.). Нужна папка
`fig32/` рядом с `.tex`. Несмотря на слово `slides`, это не класс Beamer,
а самостоятельный 16:9-шаблон на `article`.

## Примечания

- В лекции имена авторов переданы по-русски; в ссылках на слайдах —
  оригинальные английские имена (`Benton et al.`, `Song et al.` и т. п.).
- Рисунки взяты из статей и препринтов, указанных в подписях, с указанием
  номера рисунка и страницы. Для публикации стоит проверить условия
  лицензий источников или перерисовать схемы.
- Если PDF открыт в просмотрщике и XeLaTeX не может его перезаписать,
  закройте файл или соберите с другим `-jobname`.
