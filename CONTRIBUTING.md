# Contributing to GGENESIS Core

Thanks for considering a contribution. This repository is an early prototype, so focused fixes and clear proposals are especially useful.

## Before making a change

- Check the current scope in the README and architecture document.
- Open an issue for a larger feature so its behavior can be discussed before implementation.
- Keep changes aligned with the current manifest and in-memory registry prototype.
- Do not add claims about completed modules, users, downloads, or integrations without evidence.

## Development setup

Use Python 3.11 or newer. From the repository root:

    python -m pip install -e .
    ggenesis validate examples/sample-module.json

Automated tests and CI are not configured yet. When proposing a change, describe the checks you ran and include regression coverage when the project test setup is established.

## Pull requests

A pull request should explain:

1. What changed.
2. Why the change is useful.
3. How it was checked.
4. Any limitations or follow-up work.

Keep pull requests focused. Do not include credentials, API keys, private user data, or unrelated generated files.

## Project conduct

Be respectful, specific, and constructive in issues and reviews. Contributions are covered by the repository MIT License.