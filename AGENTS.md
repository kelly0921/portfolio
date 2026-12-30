# Legacy Flask portfolio

Read docs/ai/workspace.md before working. This is the Dancing Ducks/MLH portfolio, not kelly-chen-portfolio.

- Keep the existing Flask 2.0.1 dependency pins. Use an isolated compatibility environment; do not modernize silently.
- Setup: Python 3.10, then `python scripts/agent-setup.py`. Check with the resulting .venv Python: `python scripts/agent-check.py`.
- Branch from main. Six historical branches have unrelated histories; never merge/reset them as migration cleanup.
- Preserve collaborators' content. Keep .env, database files and credentials private. Checks disable dotenv loading and use no database or network.
- One writer per branch; open a PR and report actual checks and limitations. No deployment or historical content refresh in setup work.
