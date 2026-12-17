# maked: run Markdown files

A skill that teaches Claude to recognise Markdown files whose YAML front matter has a `maked:` key, and to run that command with the [maked](https://github.com/luiscruz/maked) command-line tool.

```markdown
---
maked: 'pandoc report.md -o report.pdf'
---

# Report
```

Ask Claude to "build report.md" and it runs `maked report.md`. Claude previews the command first when you didn't write the file yourself.

The plugin contains only this skill: it has no MCP servers or hooks, and it collects or sends no data. See the [privacy policy](https://github.com/luiscruz/maked/blob/main/PRIVACY.md).

The `maked` tool itself is set up separately. See the [project page](https://github.com/luiscruz/maked).
