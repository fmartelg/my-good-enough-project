# {{cookiecutter.project_name}}

Version {{cookiecutter.version}}

{{cookiecutter.project_short_description}}

## Setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run from this folder:

```shell
uv sync
```

The project uses Python {{cookiecutter.python_version}}, set in `.python-version`. uv creates `.venv/` and `uv.lock`. Commit `pyproject.toml`, `.python-version`, and `uv.lock`; keep `.venv/` out of Git.

After cloning this project with its committed lockfile, use `uv sync --locked` to recreate the environment.

## Dependencies and scripts

```shell
uv add pandas "scikit-learn>=1.2"
uv add --dev pytest
uv run python src/your_script.py
```

These are examples; replace the packages and script with your own. No environment activation is needed. Use `uv remove <package>` to remove a dependency. Keep `uv.lock` to reproduce your dependency versions.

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

## Sharing safely

`.env` files, common private-key files, and the three data subfolders above are ignored. Other locations, including `results/`, are not. Only put placeholder values in `.env.example`.

Review changes before pushing: ignore rules do not protect files already tracked by Git. If you commit a credential, revoke or rotate it; deleting it does not remove it from history.

## License and citation

Licensed under the [MIT License](LICENSE.md). See [CITATION.md](CITATION.md) for citation details.
