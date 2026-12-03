# Text Candidate Audit Display Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Remove unattributed Stack Overflow excerpt text from the rendered Text audit table while preserving its numeric and classification evidence.

**Architecture:** In Text cell `56ce34a6`, keep `reviewed_candidates` and its analysis unchanged, then create a sorted display projection that excludes `First candidate` and `Context`. Clear only this cell's stale output and record the required user rerun in the existing final execution request.

**Tech Stack:** Jupyter Notebook JSON, Python/pandas display projection, static notebook validation.

**Spec:** `docs/superpowers/specs/2026-12-02-text-audit-display-design.md`

## Global Constraints

- Modify only the display projection in Text cell `56ce34a6`; do not alter sampling, labels, counts, intervals, or the JSON audit.
- Preserve the columns `Candidate type`, `Y`, `Id`, `Candidates in document`, and `Manual context label` in the existing sorted order.
- Do not execute notebook cells or build the Book; the user regenerates the output in `ER-C2-C6-01` after source freeze.

## Review Focus

- The two excerpt columns can reappear if the display uses the original dataframe; statically inspect the final display projection and verify both column names are excluded.
- Post IDs and manual labels can be lost during projection; verify all five required columns are selected.
- Candidate ordering can change; verify the existing `Candidate type`, `Y`, `Id` sort is retained.
- Analysis could change accidentally; compare all cell source outside the final display expression and preserve the summary table output.
- Old excerpts could remain in saved output; clear only cell `56ce34a6` output and count, then verify its output is empty pending user execution.

---

### Task 1: Update and statically verify the Text audit display

**Files:**
- Modify: `book/text/text_preprocessing.ipynb`, cell `56ce34a6` only.
- Modify: `docs/agent_runs/quality_assurance/execution_requests.md`, `ER-C2-C6-01` evidence requirements.

**Interfaces:**
- Consumes: `reviewed_candidates`, produced by the existing candidate audit logic in cell `56ce34a6`.
- Produces: a rendered table with `Candidate type`, `Y`, `Id`, `Candidates in document`, and `Manual context label`; the raw excerpt columns are absent.

- [x] Change only the final candidate-table display to sort by `Candidate type`, `Y`, `Id` and select the five required columns.
- [x] Clear only cell `56ce34a6` outputs and execution count so the old excerpt table is no longer publishable.
- [x] Update `ER-C2-C6-01` to require confirmation that the user-run table retains the five columns and omits `First candidate` and `Context`.
- [x] Validate notebook JSON/schema and Python AST; compare all other cell sources and outputs to the pre-edit file and confirm only the target cell source/output/count plus the execution request changed.
- [x] Record that runtime acceptance remains pending the user-run Text notebook after final source freeze.
