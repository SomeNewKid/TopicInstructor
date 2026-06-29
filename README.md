# Topic Instructor

Topic Instructor is a small Python command-line sample for exploring CrewAI
Flows. It accepts a topic, runs a planning/writing/editing crew, and saves a
markdown learning guide to `output/post.md`.

> [!WARNING]
> This is an experimental project and should not be considered production-ready.

The project was created while following the CrewAI getting started flow guide.
It keeps the generated CrewAI ideas inside a conventional Python package with a
local `.venv`, `pyproject.toml`, Ruff, Pyright, and Pytest setup.

## What It Does

The CLI accepts a topic such as:

```powershell
.\.venv\Scripts\python.exe -m topic_instructor "Python decorators"
```

The CrewAI flow then:

- resolves the requested topic
- asks a planner agent to create a learning-guide outline
- asks a writer agent to draft the guide from the outline
- asks an editor agent to polish the guide
- saves the final markdown output to `output/post.md`

The flow is implemented in Python, while the agent and task prompts live in
CrewAI YAML configuration files.

## Requirements

- Python 3.11.
- PowerShell on Windows.
- An `OPENAI_API_KEY` environment variable for OpenAI model calls.

## Setup

Create the virtual environment and install the project with development
dependencies:

```powershell
.\scripts\setup-dev.ps1
```

The setup script expects Python 3.11 at the path configured in
`scripts\setup-dev.ps1`.

## Running

Run the guide creator from the repository root:

```powershell
.\.venv\Scripts\python.exe -m topic_instructor "Python decorators"
```

The generated guide is written to:

```text
output/post.md
```

You can also use the installed console script after setup:

```powershell
.\.venv\Scripts\topic-instructor.exe "Python decorators"
```

## Development Checks

Run formatting, linting, type checking, and tests:

```powershell
.\scripts\check.ps1
```

This runs:

- `ruff format .`
- `ruff check .`
- `pyright`
- `pytest`

## Project Structure

```text
src/topic_instructor/
  __init__.py                         Package initialization and local CrewAI storage setup
  __main__.py                         Package entry point for python -m topic_instructor
  cli.py                              Command-line entry point
  flow.py                             CrewAI flow orchestration
  crews/
    content_crew/
      content_crew.py                 Planner, writer, and editor crew definition
      config/
        agents.yaml                   Agent roles, goals, and backstories
        tasks.yaml                    Planning, writing, and editing task prompts

tests/
  test_smoke.py

scripts/
  setup-dev.ps1
  check.ps1
```

## Notes

This project is a CrewAI learning exercise, not a general-purpose curriculum
builder. Agent behavior and final wording can vary between runs because the
guide is model-driven. OpenAI API calls may incur usage costs.

CrewAI creates local runtime state under `.crewai/`, including local task-output
data and token-manager files. That directory is ignored by Git and should not be
committed.

The project does not use a `.env` file. Configure credentials through normal
environment variables, such as `OPENAI_API_KEY`.

## Third-Party Notices

This project has a direct runtime dependency on the `crewai` Python package.
See the package's PyPI license metadata for full license and notice terms.

## License

GNU General Public License v3.0. See the `LICENSE` file for details.
