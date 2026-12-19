---
name: paper-write
description: Write, structure, revise or audit academic paper text, figures and tables against the writing and figure guides, keep notation consistent, handle CVPR presentation, and set up or fix the LaTeX build (TeX distribution, biber vs bibtex, venue templates, compilation). Use when the user says "write the abstract", "structure the methods", "improve this section", "check my paper against the writing guide", "review my figures", "fix this table", "notation consistency", "figure refinement", "paper structure", "setup latex", "biber vs bibtex", "latex compilation error", "install latex packages", "venue template", or "texlive setup".
---

# Paper Write: academic paper writing and LaTeX setup

Load the reference the task needs:

- [references/writing.md](references/writing.md): text rules for structure, language, formatting, layout, citations, appendix and submission, with upstream rule IDs (G.1, S.2, L.1).
- [references/figures.md](references/figures.md): fonts, diagrams, plots, tables, captions and float layout.
- [references/cvpr.md](references/cvpr.md): CVPR rules, first-page teaser, runnable plot templates, copyable LaTeX tables and page budget.
- [references/latex.md](references/latex.md): TeX setup, biber vs bibtex, venue templates and compilation.

writing.md and figures.md hold only rules adapted from the Zhuang Liu Lab [writing guide](https://github.com/zlab-princeton-internal/writing-guide) and [figure guide](https://github.com/zlab-princeton-internal/figure-guide), each with its resync command. Add Lab Rat rules here or in cvpr.md.

## Core Principles

1. **Precision over elegance.** Every claim traces to code, data or a cited source.
2. **Write for the reader** (G.1). Cut every word that adds no information (L.1).

## Writing Process

1. **Read first.** Always read the existing section before writing. Before planning a submission, read the venue's official dates page, author guidelines and reviewer checklist, because they fix the deadlines and the statements the paper must contain. Check the dual-submission window before targeting a workshop.
2. **Identify the claim.** What is this paragraph trying to say?
3. **Find the evidence.** Where in code/results does this come from?
4. **Write the text.** State claim, present evidence, interpret. When revising the user's text, follow LLM.1 and tag each before/after suggestion with its rule ID.
5. **Verify.** Re-read against source to catch any drift, then compile with the project pipeline from [references/latex.md](references/latex.md) Step 5 and fix any error before the next edit.
6. **Fit the page budget last** (LA.2, SUB.1). Measure free space in the built PDF before cutting, and give each new float a fallback (totals in a sentence, the full table in the supplement).

## Audit a Draft

Follow LLM.3 and LLM.4. Report each violation with its rule ID (or figures.md section), location and a concrete fix, highest reader impact first. Numbers, citation metadata, code-vs-paper and anonymity checks belong to [paper-check](../paper-check/SKILL.md).

## Section-Specific Guidance

These add to writing.md.

### Abstract

- Structure: problem → approach → key result → significance
- Include only concrete numbers needed to convey the main result (dataset size, main metric improvement)
- Every number must be traceable to a specific experiment
- No citations in abstract unless venue requires it

### Introduction

- Open with the research question and why it matters, with only a few lines of domain context. Move downstream applications to future work so the opening does not claim what was not tested.
- Each contribution must map to a section that provides evidence
- List a dataset as a contribution only when its public release by the camera-ready deadline is certain, since reviewers tie the claim to availability. Otherwise describe it fully in Experiments without claiming it.
- After adding motivation, reread the title, abstract, first paragraph and closing sentence and confirm they still state the same finding.

### Related Work

- Organize by theme/approach, not chronologically
- For each group: what they do, what's missing, how your work differs
- Be fair: acknowledge strengths of prior work, don't strawman

### Methods

- Define all notation in a single place (notation table or first-use definitions)
- Each method component should be independently understandable
- Include enough detail that someone could reimplement from the paper
- Cross-reference equations with corresponding code

### Experiments

- Dataset: source or cohort, inclusion and exclusion criteria, annotation protocol and annotator qualification, class counts, splits and preprocessing. State the unit (subjects vs examinations, images vs instances) and count repeat visits within the included set only.
- Counts: generate them from the source labels with a script that writes to the same results store as the metrics, never type them.
- Assets: cite every dataset, code base and pretrained model you use like a paper, with its license.
- Human subjects and personal data: name the approving body and the consent or waiver (anonymized for review), and say what subject data was sent to any third-party service such as a closed API.
- Metrics: define formally, explain why these metrics
- Baselines: justify selection, ensure fair comparison. Name a closed API model by the identifier and call date in the saved run records, not the provider's current documentation, which changes.
- Ablations: one factor at a time, clearly show contribution of each component

### Conclusion

- State limitations honestly, then future work and negative societal impact, and end with the take-home sentence
- Future work: specific and feasible, not vague. Name each downstream application here, say plainly that it was not tested and why the reported metric does not measure it.

## Notation Consistency Protocol

Define once, use identically everywhere. When writing or editing any section:

1. Read existing notation definitions in the paper
2. Use EXACTLY the same symbols. Do not introduce synonyms.
3. If a new symbol is needed, check it doesn't clash with existing ones
4. Maintain a notation table if the paper has one

Common pitfalls:

- Using both $x$ and $\mathbf{x}$ for the same concept
- Defining $N$ as dataset size in methods but using $n$ in experiments
- Inconsistent subscript conventions (e.g., $f_i$ vs $f(i)$)

## Figures and Tables

Style comes from figures.md. This methodology keeps revisions faithful to the data.

### 1. Specification Capture

Before generating or modifying any figure:

- What data does it show? (exact source file/variable)
- What message should the reader take away?
- What are the hard constraints? (venue/project font constraints, column width, color scheme)
- What aspects of the current version are correct and must be preserved?

### 2. Constraint Preservation

Across multiple rounds of revision, track constraints explicitly:

```
Constraints for Figure N:
- [KEEP] Y-axis range 0-100
- [KEEP] Color scheme: blue=ours, gray=baselines
- [CHANGE] Legend position: inside → outside
- [ADD] Error bars from std_results.json
```

### 3. Table Content

- Generate every cell from a results file, never from copied literals. Give display labels one owner (a label map) applied before formatting. Before and after any table edit, diff the displayed numbers and provenance and keep both identical.
- Refining figures.md Tables: bold declared numeric winners within comparable settings, including ties. A row-wise comparison (such as per-class results) bolds within rows and says so in the caption. Mark a selected configuration separately. If exposure differs, disclose it and call maxima descriptive. Include std dev or CI when available.
- Use short row labels, grouped column headers, explicit units and one precision per column. Prefer thin rules to repeated group-heading rows. Timing captions state hardware and batch size.
- Drop columns that are constant or bookkeeping (status, checkpoint) and state constants in the caption. Name the actual input source, such as the detector that produced the boxes, never internal run codes. Spell out cryptic abbreviated headers.
- Merge related ablations only while every panel stays legible.

### 4. Visual Verification

After generating any figure, ALWAYS:

- Open the rendered image and look at it
- Check data values, colors and axis ranges against the spec and constraint list above
- Verify labels, legends, and annotations are correct
- Confirm the takeaway message is clear from a glance

## Output Format

When writing paper text:

- Provide LaTeX-ready output that matches the paper's existing style
- When adding writing.md's Useful LaTeX commands, set the link colors with `\hypersetup` if the kit already loads `hyperref`, to avoid an option clash
- Include comments for any claim that needs verification: `% TODO: verify this number`
- Define identifying phrases (institution, ethics body, annotator credentials, tools tied to an employer) once as macros behind an anonymity switch with neutral review-mode text, never inside generated files. Annotator credentials and small institutions can identify authors.
- Reserve space for a pending fact, such as the ethics approval, with a clearly marked placeholder macro of the expected final length
- Update the AI usage statement whenever tool use expands, for example to literature search, translation or data auditing
- Flag any notation inconsistencies found during writing
