---
name: maked
description: Use when a Markdown file has a `maked:` key in its YAML front matter, when the user asks to "build", "run" or "render" a Markdown file that declares its own command, or when they want to attach a build/render command (e.g. pandoc, marp, mermaid) to a Markdown document. maked is a CLI (installed separately by the user) that runs the shell command stored in the file's front matter.
---

# maked: Markdown files that carry their own command

`maked` (PyPI: `maked`, repo: github.com/luiscruz/maked, formerly "makedown") reads the YAML
front matter of a Markdown file and runs the value of its `maked` key as a shell command.
The command lives in the document itself, so it needs no Makefile or separate script.

## Recognising it

```markdown
---
maked: 'pandoc report.md -o report.pdf'
---

# Report
```

If a `.md` file has a `maked:` key in its front matter, that is the intended way to build,
render or otherwise process that file. Prefer it over inventing your own command.

## Running it

```bash
maked report.md            # runs the command; exits with the command's exit code
maked --dry-run report.md  # prints the command without running it
cat report.md | maked      # reads the document from stdin
```

- The command runs through the shell (`shell=True`) in the **current working directory**,
  not in the file's directory. Relative paths in the command resolve from where you run
  `maked`, so usually `cd` into the file's directory first.
- maked prints `Command: <cmd>` before running it.
- If `maked` is not installed (`command -v maked` finds nothing), do not install it yourself.
  Tell the user it is missing and suggest `pipx install maked` (or `pip install maked`);
  it needs Python >= 3.13. Continue once they have installed it.

## Safety

The front matter holds an arbitrary shell command. Before running `maked` on a file you or the
user did not write, run `maked --dry-run <file>` (or read the front matter) and check the
command first.

## Adding it to a document

When a user wants a Markdown file to "know how to build itself", add a `maked` key to its
front matter, or create the front matter if there is none. Keep any existing front matter keys:

```markdown
---
title: Slides
maked: 'npx @marp-team/marp-cli slides.md -o slides.pdf'
---
```

Chain steps with `&&` in a single string. Use YAML block style for long commands:

```yaml
maked: >-
  pandoc notes.md --citeproc -o notes.pdf &&
  open notes.pdf
```
