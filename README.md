# Learning-Lab

[![GitHub](https://img.shields.io/badge/GitHub-Learning--Lab-181717?logo=github)](https://github.com/hitgalani/Learning-Lab)
![Python](https://img.shields.io/badge/Python-Practice-3776AB?logo=python&logoColor=white)
![HTML](https://img.shields.io/badge/HTML-Web-E34F26?logo=html5&logoColor=white)
![R](https://img.shields.io/badge/R-Practice-276DC3?logo=r&logoColor=white)

A personal programming-learning workspace with practical exercises in Python, Java, R, machine learning, web development, CS50, and Git/GitHub. Examples are independent learning scripts rather than a single application.

## Features

- Python fundamentals, object-oriented programming, data structures, sorting, and expression conversion exercises.
- CS50 Python and AI search/minimax examples.
- EDA, regression, and classification practicals.
- Java operator and command-line examples.
- R data-frame, chart, and SQLite practicals.
- Static HTML/CSS/Bootstrap learning pages and bundled local assets.
- GitHub Actions checks for Python, selected runnable examples, Java compilation, and static web safety.

> Student forms and the login page are visual demonstrations only; they do not submit data to a backend or implement authentication. The symptom checker is not medical advice.

## Learning Areas

| Area | Existing work | Folder |
|---|---|---|
| Python fundamentals and OOP | Built-ins, arithmetic, classes, inheritance, stacks, queues, sorting and tree exercises | [Python/](Python/) |
| CS50 Python | Functions, variables, input, formatting and scope practice | [CS50/](CS50/) |
| CS50 Artificial Intelligence | DFS, BFS, greedy search, A*, minimax and alpha-beta practice | [CS50/](CS50/) |
| Machine Learning | EDA, linear regression, logistic regression, One-vs-Rest and softmax examples | [Machine-Learning/](Machine-Learning/) |
| NeuralNine | Python beginner tutorial example | [NeuralNine/](NeuralNine/) |
| Git and GitHub | Login-page project and Git practice notes | [Git-GitHub-Learning-Lab/](Git-GitHub-Learning-Lab/) |
| Web Development | HTML, CSS, Bootstrap, student registration and college-site projects | [Web/](Web/) |
| R Programming | CSV data, aggregation, plots and SQLite examples | [R/](R/) |
| Washera Academy | Hello World, built-ins and Python operators | [Washera-Academy/](Washera-Academy/) |

## Repository Structure

```text
Learning-Lab/
├── CS50/
├── Git-GitHub-Learning-Lab/
├── Machine-Learning/
├── NeuralNine/
├── Python/
├── R/
├── Washera-Academy/
├── Web/
├── LEARNING-TRACKER.md
├── requirements.txt
├── tests/
├── .github/workflows/tests.yml
├── LICENSE
├── README.md
└── .gitignore
```

`.backup-docs/` contains retained historical documentation. `Web/bootstrap/` contains local third-party Bootstrap/jQuery assets. Existing Java `.class` files are retained alongside their source examples.

## Installation

Python 3.11 is used for automated checks. Create an environment from the repository root:

```shell
python -m venv .venv
```

Activate it (`source .venv/bin/activate` on macOS/Linux, or `.\.venv\Scripts\Activate.ps1` in Windows PowerShell), then install the pinned Python dependencies:

```shell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Java examples need a JDK. The R SQLite practical needs the R packages `DBI` and `RSQLite`; install these in R before running that section. R is not required for Python/Java/web examples.

## Usage

Run examples from the repository root, for example:

```shell
python CS50/CS50-Artificial-Intelligence-with-Python/00.py
python Machine-Learning/ML1.py
python Python/oops1.py
```

Most scripts are interactive educational exercises. Some older exercises execute their menu or prompts immediately when run; use the documented input or menu exit values.

Open `Web/StudentForm.html`, `Web/Webcomplit.html`, `Web/Webside.html`, or `Git-GitHub-Learning-Lab/Login-demopice/index.html` in a browser to view the static examples.

## Results and limitations

The examples print results or show charts in the terminal/desktop. Machine-learning outputs use small teaching datasets and are not production evaluation. The HTML forms display local demo messages only; nothing is stored or sent. The R database sample uses a temporary table so an existing on-disk database is not overwritten.

## Screenshots

No browser screenshots are committed. The pages can be opened locally as described above; the existing hero image used by the college-site lesson is shown here:

![College site hero image](Web/image/hero.jpg)

## Learning Roadmap

### Foundations

- [ ] Strengthen Python fundamentals
- [ ] Practice functions and classes
- [ ] Continue data structures and algorithms exercises
- [ ] Improve R data-analysis practice

### Artificial Intelligence

- [ ] Continue CS50 AI search topics
- [ ] Study knowledge representation and machine learning concepts
- [ ] Complete practical AI experiments

### Web Development

- [ ] Improve HTML semantics and accessibility
- [ ] Practice responsive CSS and Bootstrap
- [ ] Build JavaScript interactions backed by clear project documentation

### Professional Practice

- [ ] Use focused Git branches
- [ ] Add reproducible environments
- [ ] Add tests around reusable algorithms and models

## Technologies

- Python
- R
- HTML and CSS
- Bootstrap
- JavaScript
- NumPy, pandas, Matplotlib and Seaborn
- scikit-learn
- SQLite
- Git and GitHub
- Visual Studio Code

## Tests

Run the automated checks with:

```shell
python -m unittest discover -s tests -v
```

The tests cover selected Python learning examples and static web references. GitHub Actions also compiles all Python scripts and Java examples. Tests do not load speech models or access audio devices. The R practical cannot run in CI because R and its packages are not part of this repository's Python environment.

## Projects and Notes

- [Learning progress tracker](LEARNING-TRACKER.md)
- [CS50 learning materials](CS50/README.md)
- [NeuralNine materials](NeuralNine/README.md)
- [Git and GitHub practice](Git-GitHub-Learning-Lab/README.md)

## Git Workflow

```powershell
git status
git branch --show-current
git pull --rebase origin main
git switch -c docs-or-feature-name
git add .
git diff --staged
git commit -m "docs: describe the change"
git push -u origin docs-or-feature-name
```

Never commit the local `.venv`, environment files, credentials, generated caches or large build artifacts.

## Author and license

Maintained by [Hit Galani](https://github.com/hitgalani). Code is licensed under the MIT License. Third-party Bootstrap/jQuery files and any linked external resources retain their own licenses.
