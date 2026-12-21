---
name: pr-style
description: House style for commits and pull requests in Ryan Belan's repositories, based on Google's guides to writing change descriptions and keeping changes small. Use when writing a commit message, opening or describing a pull request, or deciding how to split a change.
---

# 🔀 Pull request style

Pull requests follow Google's guides to
[writing good change descriptions](https://google.github.io/eng-practices/review/developer/cl-descriptions.html)
and [keeping changes small](https://google.github.io/eng-practices/review/developer/small-cls.html).
The pull request template in `RyanBelan99/.github` applies to every repository
that doesn't have its own.

<a id="title"></a>

## 🏷️ Title

*   Write one imperative sentence that stands on its own, such as _Render
    Mermaid diagrams in project READMEs_.
*   The title becomes the commit message on a squash merge, so write it for
    someone searching the history a year from now.
*   Avoid vague titles such as _Fix bug_, _Updates_, or _Phase 1_.

<a id="description"></a>

## 📄 Description

Fill in each section of the template:

*   **What:** one or two sentences on what the change does.
*   **Why:** the problem, why this approach, known gaps, and alternatives you
    rejected. Give enough context that a reader doesn't need to open other
    links.
*   **Testing:** new or changed tests, and how you checked the change end to
    end. If no test changed, say why.

Reread the description against the final diff before you merge.

<a id="size"></a>

## ✂️ Size

*   Make one self-contained change per pull request. Refactoring goes in its
    own pull request.
*   Add or update tests with every logic change.
*   Keep the system working if only this change merges.

<a id="commits"></a>

## 📝 Commits

*   Follow the title rules: an imperative subject line, then a body that says
    why.
*   Don't add co-author lines for AI tools.
*   Changes reach the default branch only through pull requests, squash-merged
    once CI passes.
