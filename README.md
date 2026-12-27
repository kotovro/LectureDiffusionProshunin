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
  lecture32-astrficated.pdf           её PDF, 45 с.
  lecture32-astrficated-single.tex   та же лекция одним файлом (22 рисунка в base64)
  lecture32-astrficated-single.pdf   её PDF, 45 с.
  fig32/                             22 PNG + theorems.tex для многофайловой версии

slides/
  lecture32-slides-astrficated.tex   исходник презентации
  lecture32-slides-astrficated.pdf   её PDF, 57 с. (56 слайдов + обложка)
  fig32/                             30 PNG + theorems.tex

sources/
  lecture32_sources/                материалы статей и книг из репозитория
```

Для просмотра достаточно открыть нужный PDF. Материалы в `original/` сохранены без изменений.
В дополненной лекции есть ссылки на четыре работы вне локальной подборки
(`NWB22`, `Nutz22`, `XP26`, `CH26`). Они открываются из списка литературы при подключении к интернету.

## Что нужно для сборки

- **XeLaTeX** с поддержкой кириллицы и языковыми пакетами для английского и русского.
- Пакеты TeX: `iftex`, `fontspec`, `babel`, `geometry`, `amsmath`, `amssymb`,
  `amsthm`, `mathtools`, `bm`, `enumitem`, `booktabs`, `xcolor`, `graphicx`,
  `tikz`, `pgfplots`, `microtype`, `csquotes`, `fancyhdr`, `hyperref`,
  `cleveref`. По желанию можно установить `dsfont`.
- Для воспроизведения вёрстки нужны шрифты Computer Modern Unicode (CMU Serif,
  CMU Sans Serif и CMU Typewriter Text). Для заголовков слайдов нужен Calibri или Carlito.
  При замене шрифтов разбивка на страницы может измениться.
- Библиография встроена в текст. BibTeX и Biber не нужны.
- Для однофайловой версии нужны пакеты `ifplatform` и `shellesc`.
  Рисунки извлекаются с помощью `certutil` в Windows или `base64` в Linux и macOS.

## Сборка

Кроме случая с одним файлом, начинайте каждый блок команд в корне проекта. Повторный запуск XeLaTeX обновляет
перекрёстные ссылки. Если в журнале осталась просьба повторить сборку, выполните
последнюю команду ещё раз.

### 1. Оригинальная лекция

Файл `lecture32.tex` содержит главу курса без преамбулы. Файл `standalone.tex` подключает
`preamble.tex` и `lecture32.tex`.

```powershell
cd original
xelatex -jobname=lecture32 standalone.tex
xelatex -jobname=lecture32 standalone.tex
```

Команда создаёт `original/lecture32.pdf` (28 с.).

### 2. Дополненная лекция (многофайловая)

```powershell
cd astrficated
xelatex lecture32-astrficated.tex
xelatex lecture32-astrficated.tex
```

Команда создаёт `astrficated/lecture32-astrficated.pdf` (45 с.). Нужна папка
`fig32/` рядом с `.tex`.

### 3. Дополненная лекция одним файлом

Скопируйте `astrficated/lecture32-astrficated-single.tex` в пустой каталог
и выполните в нём команды

```sh
xelatex -shell-escape lecture32-astrficated-single.tex
xelatex lecture32-astrficated-single.tex
```

Первый запуск создаёт каталог `fig32/` и извлекает 22 встроенных рисунка.
Код из `theorems.tex` уже включён в текст. Результат сборки сохраняется
в `lecture32-astrficated-single.pdf` (45 с.). Если все PNG уже лежат в `fig32/`,
можно сразу запускать XeLaTeX без `-shell-escape`. Этот параметр разрешает
выполнение команд из TeX-файла, поэтому используйте его только для доверенных файлов.

### 4. Презентация

```powershell
cd slides
xelatex lecture32-slides-astrficated.tex
xelatex lecture32-slides-astrficated.tex
```

Команда создаёт `slides/lecture32-slides-astrficated.pdf` (57 с.). Нужна папка
`fig32/` рядом с `.tex`. Презентация использует шаблон 16:9 на основе класса `article`.

## Примечания

- В тексте лекции имена авторов переданы по-русски. В ссылках на слайдах
  сохранено оригинальное написание (`Benton et al.`, `Song et al.` и т. п.).
- Рисунки взяты из статей и препринтов, указанных в подписях, с указанием
  номера рисунка и страницы. Для публикации стоит проверить условия
  лицензий источников или перерисовать схемы.
- Если PDF открыт в просмотрщике и XeLaTeX не может его перезаписать,
  закройте файл или соберите с другим `-jobname`.
