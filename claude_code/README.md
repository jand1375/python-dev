# Learning Python: DevOps and file management track

Each topic gets its own folder. Inside each folder:

- `lesson.py` is a script you read and run. It explains one idea at a time.
- `exercises.py` has small functions for you to finish. Look for `TODO`.
- `test_exercises.py` checks your answers. You don't need to edit it.

## Getting started (NixOS)

```sh
cd claude_code
nix develop          # enters a shell with python, pytest, pyright and ruff
python 01_basics/lesson.py
nvim 01_basics/exercises.py
pytest 01_basics     # run the checks; red means "not done yet", green means done
```

Tip: run `pytest 01_basics -x` to stop at the first failing check, so you can
work through the exercises one by one.

For Neovim, `pyright` gives you completions and error hints, and `ruff` can
format your code (`ruff format .`). If you use nvim-lspconfig, enable
`pyright` and `ruff` and start Neovim from inside `nix develop`.

## The plan

1. **Core language basics** (about 2 to 3 weeks): variables, strings, numbers,
   lists, dictionaries, `if`, loops, functions.
2. **Working with files and folders** (about 2 weeks): text, CSV and JSON
   files, `pathlib`, `shutil`, handling errors. Project: a Downloads sorter.
3. **Scripts that automate real tasks** (about 2 weeks): `argparse`,
   `subprocess`, environment variables, logging. Project: a backup tool.
4. **First DevOps-flavored project** (about 2 to 3 weeks): a disk or log
   checker with `pytest`, a GitHub Actions workflow, and a Dockerfile.

## Progress

- [ ] 01_basics: variables and strings
