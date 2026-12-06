# Contributing to Awesome AI Tools

Thank you for helping. Readers treat an entry here as a recommendation, so the list is kept
small on purpose: a tool gets in when its claims can be checked, not when its row is well formed.

## How to Add a Tool

1. **Fork** this repository
2. **Add** your tool to the correct category in `README.md`
3. Follow the **existing table format** exactly
4. **Submit** a pull request

## Criteria for Inclusion

A tool must meet **all** of these:

1. **Track record.** It has been public for at least 30 days, counted from its first release or launch.
2. **One signal that it is real.** Any of:
   - at least 50 GitHub stars, or 1,000 downloads a month on a package registry;
   - an independent write-up (not the maker's own blog and not a paid listing);
   - it can be tried for free, and the maintainer tried it and it did what its row says.
3. **Checkable without paying.** A public pricing page, plus a free tier, a public repository or
   public documentation that shows the tool does what its row says.
4. **Someone stands behind it.** A named company or maintainer and a way to contact them.
5. **AI is the core of the tool**, not a label on something else.
6. **Actively maintained.** Last update within 6 months.
7. **Not a duplicate** of a tool already listed.

Not accepted, whatever else is true:

- crypto trading and token products;
- gambling;
- tools whose main purpose is to deceive, such as fake reviews or ghostwriting sold as undetectable.

**Submitting your own tool is fine.** Say so in the pull request, and expect the same bar as
everyone else. A paid-only tool cannot be tried for free, so it needs one of the other signals
in point 2.

**Entries are not permanent.** A tool is removed when it shuts down, goes six months without an
update, or no longer matches its row.

A pull request that follows the format but does not meet these criteria stays open with a note
on what is missing, or is closed.

## Formatting

### For tools with a website:
```markdown
| [Tool Name](https://tool-url.com) | Brief description (max 80 chars) | 💰 🌐 |
```

### For open-source tools:
```markdown
| [Tool Name](https://github.com/org/repo) | Brief description (max 80 chars) | 🟢 🔓 |
```

### Access column

Write the access marks as the emoji below. They are shorthand: `python scripts/build.py` turns them into the
drawn icons, redraws the section banners and refreshes every tool count. You don't have to run it yourself;
it runs automatically after a pull request is merged.

| Write | Shown as | When to use |
|-------|----------|-------------|
| 🟢 | ![Free](assets/access/free.svg) | Completely free, no paid tier |
| 💰 | ![Free tier](assets/access/free-tier.svg) | Has a free tier, but also paid plans |
| 💵 | ![Paid](assets/access/paid.svg) | Paid only, no free tier |
| 🔓 | ![Open source](assets/access/open-source.svg) | Open source (has public source code) |
| 🌐 | ![Web](assets/access/web.svg) | Web-based / browser |
| 🖥️ | ![Desktop](assets/access/desktop.svg) | Desktop application |
| ⌨️ | ![CLI](assets/access/cli.svg) | CLI / Terminal tool |

## Quality Standards

- Descriptions should be concise and factual
- Don't use superlatives ("best", "amazing", "revolutionary")
- Don't include referral links or affiliate URLs
- Tools should be listed alphabetically within each category unless there's a clear market leader ordering

## New Categories

If a tool doesn't fit any existing category, propose a new one in your PR description. Categories should have at least 5 tools to be added.

## Reporting Issues

- **Broken link?** Open an issue with the tool name and broken URL
- **Tool discontinued?** Open an issue or PR to remove it
- **Wrong category?** Open a PR to move it

## Code of Conduct

Be respectful. No self-promotion spam. Focus on quality over quantity.
