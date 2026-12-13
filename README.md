# Programming Languages Lab

**Slides online: <https://vincenzoml.github.io/PLDW/>**

Slides and code on **writing interpreters for small languages** — the laboratory module of *Linguaggi di Programmazione* at the University of
Pisa (3 credits, one lecture a week). Taught by Vincenzo Ciancia (CNR-ISTI).

## What the course is about

You already know how to write a program. This course asks why anyone would build a
*language* instead, and answers by making you build one: a domain-specific language for a
domain of your choice — images, music, geometry, graphs, sound, text, 3D models — with a
parser, an interpreter, and examples that show it is good for something.

The thesis is that a language is how a person keeps control of an automatic system. AI
assistants are allowed and expected while you build; what you must own is every
primitive, every example and every design decision, because the exam is you explaining
your language in front of the class and saying where it is wrong.

## Programme

Lectures appear here as they are taught.

1. Introduction to programming language design
2. Types and structural pattern matching in Python
3. Programming language implementation: a mini interpreter
4. Semantic domains and environment-based interpreters
5. Binding and scoping
6. State and commands
7. Control flow
8. Functions

## Project

- [`project-2026/`](project-2026/README.md) — this year's project instructions (academic year 2026/2027, in Italian): the domain, the examples, the README, the oral with slides and a demo, and the evaluation criteria. Online: <https://vincenzoml.github.io/PLDW/project-2026/>
- [`project-2025/`](project-2025/README.md) — last year's project instructions (2025 edition, in Italian), for reference. Online: <https://vincenzoml.github.io/PLDW/project-2025/>

## Slides

Online at **<https://vincenzoml.github.io/PLDW/>**. They are plain HTML files: a downloaded copy of the repository opens in any browser too.

- `slides/lesson-00.html` — Lecture 0: why build a language?
- `slides/lesson-01a.html` — Lecture 1, part A: what a language is made of
- `slides/lesson-01b.html` — Lecture 1, part B: Python, with VS Code
- `slides/lesson-02.html` — Lecture 2: types and pattern matching in Python (code, exercises and solutions in `code/lesson-02/`)
- `slides/lesson-03.html` — Lecture 3: a mini interpreter, from the calculator written by hand to a parser built with Lark (code and solutions in `code/lesson-03/`)
- `slides/lesson-04.html` — Lecture 4: semantic domains, the environment as a function, and an evaluator that looks operators up by name (code in `code/lesson-04/`)
- `slides/lesson-05.html` — Lecture 5: binding and scoping, with `let`, free variables, and static against dynamic scoping (code in `code/lesson-05/`); at the end, an extra exercise on images in Python with Pillow (code and example images in `code/images/`)
- `slides/lesson-06.html` — Lecture 6: state and commands, with variables whose value changes, the store as a function from locations to values, and the commands `var`, `<-` and `print` (code in `code/lesson-06/`); the language of images with variables is in `code/images/imagestate.py`
- `slides/lesson-07.html` — Lecture 7: control flow, with booleans and operators that carry their type, `if` and `while`, and blocks whose declarations stay inside (code and solutions in `code/lesson-07/`)
- `slides/lesson-08.html` — Lecture 8: functions and closures, with static scoping, call by value, the conditional expression and recursion (code and solutions in `code/lesson-08/`)
- `slides/lesson-11.html` — Lecture 11: spatial model checking, from the logic SLCS to VoxLogicA 2.1 (code in `code/lesson-11/`: a model checker for SLCS in Python, and programs for VoxLogicA 1 and 2.1)
- `slides/ai-revision.html` — seminar: revising what an AI writes, with specifications, proofs, model checking, the harness around an agent, and NAIMA (images in `slides/assets/ai-revision/`)

## Exam

The exam rules will be published here during the course.

## Running the code

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
python3 code/01-introduction/language.py
```

Python 3.12 or later. The only library the interpreters need is `lark`.

## Layout

```
slides/     one HTML deck per lecture (reveal.js), shared theme in slides/assets/
book/       figures used by the slides
code/       the code shown in the lectures
```

## Licence

Text and figures: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
Code: [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Figures from published
papers are reproduced with the authors' permission and cited in the slides.
