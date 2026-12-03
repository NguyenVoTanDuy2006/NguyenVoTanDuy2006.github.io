# Book introduction implementation plan

> **For agentic workers:** Use the existing Main and QA roles. Main edits the page; QA reviews the finished source. Notebook execution and execute-build remain user-controlled.

**Goal:** Complete the current Book introduction against C.4.2 without changing its route or existing data guidance.

**Architecture:** Add four concise sections to `book/index.md` before the current dataset material. Keep the current title, student details, chapter links, source/license notes, and restore commands.

**Tech stack:** Vietnamese Markdown and MyST.

**Spec:** `docs/superpowers/specs/2026-12-02-book-intro-design.md`

## Global constraints

- Edit only `book/index.md` for the page change.
- Keep all current data, license, restore, and chapter-link content.
- Ground claims in the assignment, README, notebooks, and report.
- Describe downstream models as evaluation tools; do not claim causation or a generally best model.
- Do not run notebooks or build the Book during this edit.
- Do not change checklist wording or markers.
- Use `humanizer:humanizer` on all prose drafted for the page.

## Review focus

- **Checklist coverage:** all C.4.2 requirements appear in the page; compare each requirement against a specific paragraph.
- **Unsupported claims:** project aims and method descriptions agree with the assignment and existing experiments.
- **Scope drift:** the page describes both the time-series and text branches, with downstream models serving evaluation.
- **Existing source guidance:** dataset, license, restore details, and chapter links survive unchanged and still resolve.
- **Language and repetition:** Vietnamese prose stays clear and avoids repeating material already stated in the existing summary.

## Files

- Modify: `book/index.md`
- Review: `docs/Quality&Book.md`, `docs/preprocessing.md`, `README.md`, both notebook sources, and `book/report.md`
- No test or notebook source file is created or changed.

## Task 1: Complete the existing introduction

- [ ] **Step 1: Map C.4.2 to the page outline.** Use the design's sections for background/motivation, objectives, scope, and Decision-Driven methodology. Check that the scope names both data branches and explains the role of downstream evaluation.
- [ ] **Step 2: Draft and humanize the Vietnamese text.** Edit only `book/index.md`. Keep the current dataset, license, restore, and chapter-link content.
- [ ] **Step 3: Review claims against the source materials.** Confirm the page does not claim causal effects or model optimality and uses terms consistently with the assignment, README, notebooks, and report.
- [ ] **Step 4: Check the source diff.** Run `git diff --check -- book/index.md`; verify the four local Book links still point to existing files and `myst.yml` routes remain unchanged.
- [ ] **Step 5: Request independent QA review.** QA checks every C.4.2 item against the updated page, checks the diff for lost data/license guidance, and records the exact page hash. Leave render verification for the frozen integrated build.

## Acceptance

QA confirms all C.4.2 content requirements, source accuracy, and local links. Final visual review remains pending the integrated Book render on the frozen source.
