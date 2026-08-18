# AGENTS.md

## Project context
This workspace is a small Python learning project comparing API-based AI usage with local-model workflows. The repo is intentionally lightweight and mainly demonstrates quick experiments around Gemini and environment configuration.

## Working conventions
- Use the project virtual environment when running Python from the terminal: `./myenv/Scripts/python.exe`.
- Keep secrets in the repository-root `.env` file and never hard-code API keys in scripts or shared output.
- Respect `python.terminal.useEnvFile`: when running Python commands in the terminal, prefer a setup that loads environment variables from `.env` automatically.
- Prefer small, focused changes; this repo is not a large application, so avoid introducing framework or project structure complexity.
- Keep dependencies explicit in [requirements.txt](requirements.txt) and avoid installing extra packages without a clear need.

## Relevant files
- [requirements.txt](requirements.txt) for project dependencies
- [README_1.md](README_1.md) for project background and setup notes
- [gemini_app.py](gemini_app.py) for the current Gemini example
- [.env](.env) for local environment variables (do not commit secrets)

## Typical commands
- Install dependencies:
  `./myenv/Scripts/python.exe -m pip install -r requirements.txt`
- Run the API example:
  `./myenv/Scripts/python.exe gemini_app.py`

## Safety and hygiene
- Do not expose or print secret values from `.env` in logs, commits, or responses.
- If a change depends on a new environment variable, document it in the README or in the relevant script and keep the key name clear.
- Prefer existing patterns over new abstractions unless a new feature clearly needs them.
