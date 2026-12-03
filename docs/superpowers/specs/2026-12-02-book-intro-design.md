# Book introduction design — 2026-12-02

## Intent

C.4.2 requires an introduction that explains why this project studies preprocessing, what each research branch covers, and how EDA and controlled experiments inform preprocessing decisions.

## Goals

- Explain the project background and motivation in concise Vietnamese.
- State the objectives and scope of the Time Series and Text branches.
- Describe how EDA identifies a question, controlled experiments produce evidence, and that evidence informs a decision and its limits.
- Preserve the student and course information, chapter links, dataset sources, license notes, and restore instructions already on the page.

## Non-goals

- Leave both notebooks, the results report, and checklist content unchanged.
- Keep the current TOC route; do not move the dataset and license information to another page.
- Limit claims to the experiments already performed. Do not claim causation or a universally best model.
- Do not run notebooks or build the Book for this content change.

## Constraints

- Edit the existing Vietnamese `book/index.md` route and keep the current `myst.yml` TOC.
- Base claims on `docs/preprocessing.md`, README, the research notebooks, and the integrated report.
- Describe downstream models as tools for evaluating preprocessing choices. Model optimization is outside the project objective.
- Check the rendered page after the user runs the integrated build.

## Approaches

1. **Expand `book/index.md` (selected).** Add short sections for background and motivation, objectives, scope, and methodology before the existing dataset material. This keeps the current route and navigation. The user selected this approach.
2. **Add a separate introduction route.** This would require a TOC entry and link updates, while the current index already serves as the introduction and contains the dataset guidance.

## Proposed outline

1. Keep the current title and student/course information.
2. Explain why the project measures preprocessing effects.
3. State the project objectives.
4. Define the Ukraine War time-series and Stack Overflow text scopes, including how downstream evaluation fits in.
5. Describe the Decision-Driven workflow: use EDA to identify a question, compare choices in a controlled experiment, then use the evidence to choose a preprocessing step and state its limits.
6. Keep the current chapter links, dataset details, license notes, and restore instructions.

## Acceptance criteria

- The introduction addresses each C.4.2 requirement: background and motivation, objectives, both research scopes, the role of downstream models, the distinction from model optimization, and the Decision-Driven workflow.
- Its claims and terms agree with the assignment, notebooks, README, and report.
- Existing data, license, restore, and local chapter links remain correct.
- QA checks the content and local links. The final Book render is reviewed on the frozen integrated source.

## Remaining work

After the design and implementation plan are approved, edit only `book/index.md` and request QA review. Check rendering during later integrated validation.
