# Change Log
All notable changes to this project will be documented in this file.
This project adheres to [Semantic Versioning](http://semver.org/).

### [Unreleased][unreleased]

#### Added
- uv-managed project configuration with a configurable Python version.
- Secret-file ignore rules and public-sharing guidance for maintainers and generated projects.
- Automated template validation on Windows and Linux with Python 3.13 and 3.15.
- package files

#### Changed
- Replace the pip-tools setup workflow and empty requirements file with `pyproject.toml`, `uv sync`, and per-project lockfiles.
- Replace personal Cookiecutter defaults with generic placeholders.
