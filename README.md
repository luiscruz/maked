# Maked: A Command-Line Tool to Automate Markdown Processing

[![PyPI version](https://img.shields.io/pypi/v/maked)](https://pypi.org/project/maked/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![AI coding CO2e: 3.37–117 g](https://img.shields.io/badge/AI%20coding%20CO2e-3.37%E2%80%93117%20g-4c8c4a)](https://github.com/GreenSeal-dev/pegada-code/blob/main/METHODOLOGY.md)

`maked` is a CLI tool that executes shell commands embedded in the YAML front matter of Markdown files. Keep your commands co-located with your documents — no separate `Makefile` or shell script needed.

```bash
pip install maked
```

## Usage

Add a `maked` field to your Markdown file's YAML front matter:

```markdown
---
maked: 'pandoc example.md -o example.pdf'
---

# My Document

Content here.
```

Then run:

```bash
maked example.md
```

The command runs in the Markdown file's own directory, so relative paths in the front matter work no matter where you run `maked` from.

You can also pipe content via stdin:

```bash
echo -e "---\nmaked: 'pandoc example.md -o output.pdf'\n---\nSome content here" | maked
```

Preview the command without executing it:

```bash
maked --dry-run example.md
```

## Why Maked?

| | Makefile | Shell script | `maked` |
|---|---|---|---|
| Lives next to your document | ✗ | ✗ | ✓ |
| No extra syntax to learn | ✗ | ✗ | ✓ |
| Works with any shell command | ✓ | ✓ | ✓ |
| Stdin support | ✗ | ✗ | ✓ |

## Installation

```bash
pip install maked
```

Or with Poetry:

```bash
poetry add maked
```

## Using maked with AI coding agents

### Claude Code plugin

Install the bundled skill so Claude recognises `maked:` front matter and knows how to run it:

```
/plugin marketplace add luiscruz/maked
/plugin install maked-markdown@maked
```

### Any other agent

Paste this into your `CLAUDE.md`, `AGENTS.md` or similar file:

```markdown
Markdown files with a `maked:` key in their YAML front matter declare their own build command.
Run them with `maked <file>` (`pip install maked`); use `maked --dry-run <file>` to preview the command.
```

A plain-text summary for LLMs is available in [`llms.txt`](llms.txt).

## Contributing

1. Fork the repository and clone it locally.
2. Install dependencies: `poetry install --with dev`
3. Make your changes.
4. Run tests: `poetry run pytest`
5. Open a pull request.
