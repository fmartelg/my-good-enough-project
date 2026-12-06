# My Good Enough Project

A simple Cookiecutter template for research projects. Uses uv for Python dependencies and keeps code, data, notes, and results organized.

## Setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run:

```shell
uvx cookiecutter gh:fmartelg/my-good-enough-project
```

Enter your project details and choose a Python version (default: `3.13`). Cookiecutter creates a folder using the `project_slug` you choose.

Change into that folder. For example, if `project_slug` is `my-project`:

```shell
cd my-project
uv sync
git init
```

uv creates `.venv/` (the local Python environment) and `uv.lock` (exact dependency versions). Commit `pyproject.toml` (project settings and dependencies), `.python-version` (the Python version to use), and `uv.lock`. Keep `.venv/` out of Git.

## Using your project

Add the packages you need and run your scripts:

```shell
uv add pandas "scikit-learn>=1.2"
uv add --dev pytest
uv run python src/your_script.py
```

These are examples; replace the packages and script with your own. No environment activation is needed. Use `uv remove <package>` to remove a dependency.

After cloning a generated project with its committed lockfile, run `uv sync --locked` to recreate its environment.

## Project structure

```text
.
├── .gitignore
├── .python-version
├── CITATION.md
├── LICENSE.md
├── README.md
├── pyproject.toml      # Project details and dependencies
├── uv.lock             # Created by uv; commit and keep this file
├── bin/
│   └── external/       # External code and binaries; bin/ is ignored
├── config/             # Configuration files
├── data/
│   ├── processed/      # Processed data; ignored
│   ├── raw/            # Original data; ignored
│   └── temp/           # Intermediate data; ignored
├── docs/
│   ├── manuscript/
│   ├── notes/
│   ├── ref/
│   └── reports/
├── results/
│   ├── figures/
│   └── output/
└── src/                # Your scripts
```

`.env` files, common private-key files, and the three data subfolders above are ignored via `.gitignored`. Other locations, including `results/`, are not. Only put placeholder values in `.env.example`.

## Credits and license

Adapted from [good-enough-project](https://github.com/bvreede/good-enough-project) by Barbara Vreede, based on [Reproducible Science Cookiecutter](https://github.com/mkrapp/cookiecutter-reproducible-science) by Mario Krapp.

Licensed under the [MIT License](LICENSE.md).
