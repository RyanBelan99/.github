---
name: docs-style
description: House style for Markdown docs in Ryan Belan's repositories. Google's developer documentation style guide for wording and Google's Markdown style guide for formatting, plus emoji headings, first person, and no em dashes. Use when writing or editing a README, a doc, or any Markdown file, and when running the docs checks.
---

# 📝 Docs style

Docs follow Google's
[developer documentation style guide](https://developers.google.com/style) for
wording and Google's
[Markdown style guide](https://google.github.io/styleguide/docguide/style.html)
for formatting, with the house changes below. In CI, Vale checks the wording and
markdownlint checks the formatting. A pull request needs zero errors and zero
warnings from both.

<a id="house"></a>

## 🏠 House changes

*   Write in the first person, such as _I review every change_. Vale's
    `Google.FirstPerson` rule is off.
*   Never use an em dash. Use a colon, a period, or parentheses instead. Vale's
    `House.EmDash` rule and the plugin's hook both enforce this.
*   Start each `##` heading with an emoji, and put a stable anchor before it, so
    links don't depend on the anchor GitHub makes from the emoji:

    ```markdown
    <a id="run-the-tests"></a>

    ## 🧪 Run the tests
    ```

*   Public repositories read as professional engineering work. Nothing in them
    reads like homework or an exercise.

<a id="wording"></a>

## ✍️ Wording that comes up most

*   Introduce examples with `such as` or `for example`, never `e.g.`.
*   Use the serial comma, as in _Java, Scala, and TypeScript_.
*   Use present tense, active voice, and second person for instructions.
*   Use `can` for ability and `because` for reasons, not `may` and `since`.

<a id="formatting"></a>

## 📐 Formatting

*   Start with one `#` title, don't skip heading levels, and keep every heading
    unique.
*   Wrap prose at 80 columns. Tables, headings, and code are exempt.
*   Start bullets with `*` and three spaces, and numbered steps with `1.` and
    two spaces. Nest lists by four spaces.
*   Name the language on every fenced code block.
*   Use `_italics_` and `**bold**`.
*   Prefer Markdown to HTML. The only HTML allowed is `<a id>` anchors and
    `<br>` in table cells.
*   Give every image alt text, and make link text say where the link goes.

<a id="check"></a>

## ✅ Check docs locally

From the repository root, run the same checks as CI:

```shell
vale sync
vale README.md docs/*.md
npx --yes markdownlint-cli2@0.24.2 \
  --config ~/.claude/plugins/marketplaces/ryanbelan/.markdownlint-cli2.yaml \
  README.md "docs/*.md"
```

The `--config` path is this plugin's marketplace, which is a clone of
`RyanBelan99/.github`. Without the plugin, point it at your own clone.
