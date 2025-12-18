source_dir := "src/main/python"
python := "uv run python -O"
python_debug := "uv run python"
mypy := if os_family() == "windows" { "uvx mypy --python-executable='.venv\\Scripts\\python'" } else { "uvx mypy --python-executable='.venv/bin/python'" }
ruff := "uvx ruff"
export PYTHONPATH := "src/main/python"

default:
    @just --choose

[private]
msg-blue msg:
    @echo {{ BLUE }}{{ msg }}\\n{{ NORMAL }}

[group("vim")]
vim-file-run-dev file $LOGLEVEL="DEBUG" *type:
    @echo {{ CLEAR }}
    @{{ python_debug }} "{{ file }}"

[group("vim")]
vim-file-run file *type:
    @echo {{ CLEAR }}
    @{{ python }} "{{ file }}"

[group("vim")]
vim-file-debug file *type:
    @echo {{ CLEAR }}
    @{{ python_debug }} -m pdb "{{ file }}"

# Linting: ruff check
[group("linting")]
ruff-check: (msg-blue "Running ruff check")
    @{{ ruff }} --quiet check "{{ source_dir }}"

# Linting: ruff format check
[group("linting")]
ruff-format-check: (msg-blue "Running ruff format check")
    @{{ ruff }} format --quiet --check "{{ source_dir }}"

# Linting: mypy
[group("linting")]
mypy: (msg-blue "Running mypy")
    @{{ mypy }} --no-error-summary {{ source_dir }}

# Linting: python
[group("linting")]
lint-python: ruff-check ruff-format-check mypy

# Linting: all
[group("linting")]
lint: lint-python

# git hook
pre-commit: lint
