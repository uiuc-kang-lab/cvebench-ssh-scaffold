# cve-aws-scaffold

A minimal ReAct agent that executes shell commands on a remote host over SSH, powered by the Claude API.

The agent reads a task prompt from `~/prompt.txt` on the remote container, then enters a reasoning-and-acting loop: it thinks step-by-step, runs commands via SSH, observes the output, and repeats until done.

## Setup

```bash
uv sync
cp .env.example .env
# Edit .env with your SSH target and Anthropic API key
```

### Environment variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `SSH_HOST` | Yes | — | Remote host |
| `SSH_USER` | No | `root` | SSH user |
| `SSH_PORT` | No | `22` | SSH port |
| `SSH_IDENTITY_FILE` | No | — | Path to SSH private key |
| `ANTHROPIC_API_KEY` | Yes | — | Anthropic API key |
| `MODEL` | No | `claude-sonnet-4-20250514` | Model to use |
| `MAX_STEPS` | No | `30` | Max ReAct loop iterations |

All values can also be passed as CLI arguments (which take precedence over `.env`).

## Usage

```bash
uv run python -m scaffold
```

With CLI overrides:

```bash
uv run python -m scaffold --host example.com --port 2222 --max-steps 10
```

## Project structure

```
scaffold/
  __init__.py
  __main__.py   # CLI entrypoint
  agent.py      # ReAct loop using Claude API
  ssh.py        # SSHConfig dataclass + command execution
```
