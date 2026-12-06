# {{ cookiecutter.project_name }}

{{ cookiecutter.project_short_description }}

## Setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run `uv sync` from this directory. It uses the Python version in `.python-version` and creates `.venv/` (the local environment) and `uv.lock` (the resolved dependency versions). Commit `uv.lock` and keep `.venv/` out of Git.

## Project structure

```text
.
├── .gitignore          # Files and folders Git should ignore
├── .python-version     # Python version to use
├── CITATION.md         # How to cite this project
├── LICENSE.md          # Project license
├── README.md           # Project overview and setup
├── pyproject.toml      # Project settings and dependencies
├── bin/
│   └── external/       # External tools, source code, and binaries
├── config/             # Project configuration files
├── data/
│   ├── processed/      # Final datasets used for analysis or modeling
│   ├── raw/            # Original data; leave it unchanged
│   └── temp/           # Intermediate files produced during processing
├── docs/
│   ├── manuscript/     # Manuscript source and drafts
│   ├── notes/          # Working notes and ideas
│   ├── ref/            # Background material and reference documents
│   └── reports/        # Reports and notebooks
├── results/
│   ├── figures/        # Figures for manuscripts and reports
│   └── output/         # Other analysis outputs, such as tables
└── src/                # Scripts for processing and analysis
```

Empty folders contain `.gitkeep` placeholders. `docs/notes/` and `docs/ref/` each come with a short README.

Git ignores `bin/` and the three data subfolders by default. Files in `results/` can be tracked, so check outputs for sensitive data before committing them.

## License and citation

[MIT License](LICENSE.md) · [How to cite this project](CITATION.md)
