---
name: maked
description: Use when a Markdown file has a `maked:` key in its YAML front matter, when the user asks to "build", "run" or "render" a Markdown file that declares its own command, or when they want to attach a build/render command (e.g. pandoc, marp, mermaid) to a Markdown document. maked is a command-line tool, set up separately by the user, that runs the shell command stored in the file's front matter.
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

- The command runs through the shell (`shell=True`) in the **Markdown file's own directory**,
  so relative paths in the front matter resolve from the file, wherever you run `maked`
  from. With stdin there is no file, so it runs in the current directory.
- maked prints `Command: <cmd>` before running it.
- If the `maked` command is not available, do not try to set it up yourself. Tell the user
  it is missing, point them to the project page (github.com/luiscruz/maked), and continue
  once they have it.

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
maked: 'pandoc -t beamer slides.md -o slides.pdf'
---
```

Chain steps with `&&` in a single string. Use YAML block style for long commands:

```yaml
maked: >-
  pandoc notes.md --citeproc -o notes.pdf &&
  open notes.pdf
```
