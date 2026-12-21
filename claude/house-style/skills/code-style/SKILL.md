---
name: code-style
description: House style for code and code comments in Ryan Belan's repositories. Google's Java Style Guide with 4-space indents, Prettier for TypeScript, scalafmt for Scala, and short comments that say why. Use when writing, reviewing, or restyling code or comments in these repositories.
---

# 🧑‍💻 Code style

Code follows Google's style guide for its language, with the house changes
below. Where a formatter is set up, its output wins.

<a id="languages"></a>

## 🗂️ Languages

| Language | Guide | Formatting |
| --- | --- | --- |
| Java | [Google Java Style Guide](https://google.github.io/styleguide/javaguide.html) | 4-space indents and 8-space continuations (the AOSP variant), 100 columns. |
| TypeScript | [Google TypeScript Style Guide](https://google.github.io/styleguide/tsguide.html) | Prettier with single quotes and 100 columns. |
| Scala | [Scala Style Guide](https://docs.scala-lang.org/style/) | scalafmt with Scala 3 syntax and 110 columns. |
| All files | | `.editorconfig` sets UTF-8, LF line endings, a final newline, and no trailing spaces. |

<a id="java"></a>

## ☕ Java rules that come up most

*   Imports go in one ASCII-sorted block with no wildcards and no blank lines
    between groups. Static imports, if any, come in their own block first.
*   Types are `UpperCamelCase`. Methods, fields, and variables are
    `lowerCamelCase`. `CONSTANT_CASE` is only for `static final` fields that
    can never change, so a `static final String[]` is `lowerCamelCase`.
*   Every `if`, `for`, and `while` has braces, even around one line.
*   Every override has `@Override`. Every `switch` has a `default`, unless it
    covers a sealed type.
*   A caught exception is never ignored silently. When doing nothing is right,
    a comment says why.
*   Use the modern language: records, sealed interfaces, `switch` patterns,
    `var` when the type is obvious, and `_` for unused variables.

<a id="comments"></a>

## 💬 Comments

Google's guides cover where comments go. The house rules cover what they say:

*   Each public type and member gets a one-line summary in Javadoc or JSDoc.
    It's a fragment, such as _Returns the README's summary_, not a sentence
    such as _This method returns the summary_.
*   A one-line `//` comment goes only where the reason isn't obvious from the
    code: security, an edge case, an odd constant, or a library or browser
    quirk. It says why, not what.
*   Comments never restate the code, never run to several paragraphs, and never
    hold commented-out code.
*   Comments use the same wording rules as docs: `such as` for examples, serial
    commas, and no em dashes.
*   `TODO(name): ...` marks unfinished work, with an owner.

<a id="names"></a>

## 🏷️ Names

*   Name things for what they do, such as `ActiveSectionTracker`. Avoid jokes,
    themes, and cute names such as `SectionSpy`.
*   Spell words out, such as `summary` rather than `sb`. Short names are fine
    for tiny scopes, such as a loop index.

<a id="changes"></a>

## 🔁 Changes

*   Match the style of the file you're in. A style change to code you aren't
    otherwise touching goes in its own pull request.
*   Fix lint warnings, failing tests, and flaky tests when you find them, even
    when your change didn't cause them.
