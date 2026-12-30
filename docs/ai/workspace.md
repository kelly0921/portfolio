# Current asset verification

The follow-up [asset verification receipt](asset-check-followup.md) supersedes the earlier image-availability limitation: all 27 active local image references pass. The reported four-photo path defect was commented markup, not a rendered request. Application files remain unchanged.

# Shared agent workspace: legacy portfolio

Migration date: December 29, 2026. This is an archived MLH team portfolio, separate from Kelly's current personal site.

## Plan prepared before edits

Preserve main and historical branch heads; inspect pinned Flask dependencies; add shared instructions and isolated setup/check commands; run safe test-client requests; open a reviewed PR. No existing application, dependency, image, history or hosting change.

## Research applied

- [Claude Code best practices](https://code.claude.com/docs/en/best-practices) and the [AGENTS.md discussion](https://github.com/anthropics/claude-code/issues/995): keep one short shared instruction file, imported by CLAUDE.md, with reproducible checks.
- [Flask virtual environments](https://flask.palletsprojects.com/en/stable/installation/): separate project dependencies from other projects. Current documentation's package versions are not substituted for this legacy project's pins.
- [Flask testing](https://flask.palletsprojects.com/en/stable/testing/): use the built-in test client for local requests without a live server. No new test framework is needed.

## Sources and branches

main: ef8e193cec64c945d7b6d902a17953ca1bc494d9, preserved at backup/ai-workspace-2026-12-29. dev is zero commits ahead and three behind main. master, nginx, postgres, prometheus, week6 and week8 have no common ancestor with main according to GitHub comparison; their original heads remain in the central migration register. Treat them as separate historical variants. Do not infer that main contains their database or infrastructure work.

## Environment and continuation

Use Python 3.10 for this compatibility check. It is a legacy local-development environment, not a current production baseline. The exact original requirements.txt stays unchanged.

```text
python scripts/agent-setup.py
# Linux/macOS:
.venv/bin/python scripts/agent-check.py
# Windows Command Prompt:
.venv\Scripts\python.exe scripts\agent-check.py
```

Setup creates/reuses ignored .venv and installs existing requirements. Check verifies Python syntax, renders home/hobbies/map and each existing profile through Flask's test client, and reads the local stylesheet. It disables dotenv loading before importing app and uses a localhost URL. No private database, external map/CDN request or live server is involved.

Operator validation on Linux: Python 3.10.22, exact original requirements installed in .venv; syntax, all 7 HTML routes and local stylesheet passed. Images were not materialized for this scoped route check. Visual rendering, image availability, external maps/CDNs, Windows and deployment are separate checks. Preserve the old README and team content; do not replace them with Kelly's newer biography.
