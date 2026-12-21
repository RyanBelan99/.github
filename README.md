# 🧰 Engineering standards

The shared standards for my repositories: how I write code, docs, and pull
requests, and the CI that checks them. Each project uses what's here instead of
keeping its own copy, so a rule changes in one place.

This repository is named `.github` because GitHub treats a public repository
with that name as the source of account-wide defaults. Its pull request template
applies to every repository I own that doesn't have its own.

<a id="contents"></a>

## 📦 What's here

| Path | Purpose |
| --- | --- |
| `pull_request_template.md` | The default pull request template for all my repositories. |
| `.github/workflows/docs.yml` | A reusable workflow that checks Markdown docs with Vale and markdownlint. |
| `vale/HouseStyle/` | A Vale package with Google's developer documentation style guide, my own rules, and a shared vocabulary. |
| `.markdownlint-cli2.yaml` | The markdownlint rules for Google's Markdown style guide. |
| `.editorconfig` | The editor settings that each project copies. |
| `claude/house-style/` | A Claude Code plugin with the style guides as skills, a style audit agent, and a hook that blocks em dashes. |

<a id="style-guides"></a>

## 📚 Style guides

Each guide builds on Google's published style guide and adds only my changes:

*   [Code style](claude/house-style/skills/code-style/SKILL.md) covers Java,
    TypeScript, and Scala, including names and comments.
*   [Docs style](claude/house-style/skills/docs-style/SKILL.md) covers wording
    and Markdown formatting.
*   [Pull request style](claude/house-style/skills/pr-style/SKILL.md) covers
    titles, descriptions, size, and commits.

<a id="use"></a>

## 🔌 Use it in a project

1.  Check docs in CI. Call the reusable workflow from the project's workflow,
    pinned to a release commit, and list the files to check:

    ```yaml
    jobs:
      docs:
        uses: RyanBelan99/.github/.github/workflows/docs.yml@COMMIT # v1.0.0
        with:
          files: README.md docs/*.md
    ```

2.  Add a `.vale.ini` that installs Google's style and the house style, with a
    vocabulary for words only this project uses. Copy the `Packages` line from
    the latest release notes, which include both checksums:

    ```ini
    StylesPath = .vale/styles
    Packages = GOOGLE_URL#sha256:DIGEST, HOUSESTYLE_URL#sha256:DIGEST
    Vocab = Project
    ```

3.  Ignore what `vale sync` installs, but keep the project's own vocabulary:

    ```text
    .vale/styles/*
    !.vale/styles/config/
    .vale/styles/config/vocabularies/House/
    ```

4.  Copy `.editorconfig`, and add a Dependabot entry for `github-actions` so
    the workflow pin stays current.

5.  Turn on the Claude Code plugin in the project's `.claude/settings.json`:

    ```json
    {
      "extraKnownMarketplaces": {
        "ryanbelan": {
          "source": { "source": "github", "repo": "RyanBelan99/.github" }
        }
      },
      "enabledPlugins": { "house-style@ryanbelan": true }
    }
    ```

<a id="release"></a>

## 🏷️ Release a version

Changes land on `main` through pull requests, and CI checks this repository's
own docs with the new rules and workflow first. To release:

1.  Build the Vale package and publish it with a version tag:

    ```shell
    (cd vale && zip -qr -X ../HouseStyle.zip HouseStyle -x '*.DS_Store')
    gh release create v1.1.0 HouseStyle.zip --title v1.1.0 --generate-notes
    shasum -a 256 HouseStyle.zip
    ```

2.  Add the new `Packages` line, with the checksum, to the release notes.
3.  In each project, Dependabot proposes the new workflow pin. Update the
    project's `.vale.ini` to the new package in the same pull request.

<a id="plugin"></a>

## 🤖 The house-style plugin

The `house-style` plugin gives Claude Code the same standards:

*   **Skills:** `code-style`, `docs-style`, and `pr-style`, the same style
    guides.
*   **Agent:** `style-auditor`, a read-only review of files against the guides.
*   **Hook:** blocks any file edit that adds an em dash.

To install it outside a project that turns it on:

```shell
claude plugin marketplace add RyanBelan99/.github
claude plugin install house-style@ryanbelan
```
