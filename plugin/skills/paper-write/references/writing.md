# Writing guide

Condensed for agents from the Zhuang Liu Lab [Writing Guide](https://github.com/zlab-princeton-internal/writing-guide) by Zhuang Liu, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Rule IDs and section order match the upstream README so each rule maps back to its source. Lab Rat rules live in [SKILL.md](../SKILL.md) and [cvpr.md](cvpr.md), and this file only links to them.

Synced with upstream commit [`a597753`](https://github.com/zlab-princeton-internal/writing-guide/blob/a5977531beadef318079e446663279f99b07744d/README.md) (2026-12-19). To resync, read the upstream diff, update the matching IDs below, then bump the commit and date:

```bash
gh api repos/zlab-princeton-internal/writing-guide/compare/a5977531beadef318079e446663279f99b07744d...main \
  --jq '.files[] | select(.filename == "README.md") | .patch'
```

Upstream invites breaking any rule with good judgment. Apply these as defaults, and say which rule you depart from and why.

## General principles

- **G.1** Write for the reader, not for yourself. Do not coin or use a term unless absolutely necessary. Most good papers introduce one new term.
- **G.2** State the most significant contributions explicitly in 2 or 3 sentences in the abstract and introduction, and paraphrase them elsewhere. A bulleted contribution list is optional.
- **G.3** Tell a story with a conflict. The abstract and introduction build a real tension (an approach that falls short, two goals that seem incompatible, a belief the evidence contradicts), and the work resolves it. Examples: [ConvNeXt](https://arxiv.org/abs/2201.03545), [DyT](https://arxiv.org/abs/2503.10622), [Rethinking Pruning](https://arxiv.org/abs/1810.05270).
- **G.4** Spend most experiments on evidence for the core claims (varied datasets and settings, all essential baselines), not on side analyses.
- **G.5** Do not overclaim. Prefer a smaller, rigorous claim with explicit conditions.

## Structure

- **S.1** One point per paragraph, summarizable in one short sentence. Split otherwise.
- **S.2** Paragraphs run 5 to 8 lines in single-column format, at most about 14 lines in double-column format, excluding citations. Merge paragraphs under 3 lines.
- **S.3** Keep the abstract under 18 single-column lines. Shorter is often better ([Dataset Bias](https://arxiv.org/pdf/2403.08632) uses 10).
- **S.4** Keep method-level details (data versions, tools, hyperparameters) out of the introduction. If a phrase needs context not yet introduced, move it later.
- **S.5** Give the core-contribution section (method, benchmark construction or analysis) enough length and detail, unless the point is the method's simplicity.
- **S.6** Show failure cases, especially for VLM, VQA and generation work, in the appendix or main body.
- **S.7** Discuss limitations explicitly.
- **S.8** Place related work before the conclusion by default, so the introduction flows into the method. Put it after the introduction only when readers need that background first, and even then it usually fits in the introduction itself.
- **S.9** Keep related work to 2 or 3 paragraphs of 6 to 8 lines (4 at most), each opened with `\paragraph{}`, not a subsection.
- **S.10** The conclusion goes beyond the abstract with implications, interpretation or forward-looking discussion. Consider the title "Conclusion and Discussion".
- **S.11** Consider short, specific titles for method and analysis sections, such as a question ("What Do Normalization Layers Do?" in DyT) or a description ("Modernizing a ConvNet: a Roadmap" in ConvNeXt).
- **S.12** No subsubsections, and no section with a single subsection.

## Language

- **L.1** Cut every word or phrase that adds no meaning ("xx is a method that does" → "xx does", "in order to" → "to").
- **L.2** Do not praise your own contribution (novel, critical, great). Neutral words such as "new" are fine when true.
- **L.3** No grammar, spelling or typo errors, including captions. Recheck captions after every late edit.
- **L.4** Mix long and short sentences. Do not chain "which", "that", "and" or participle clauses (highlighting, demonstrating). Start a new sentence instead.
- **L.5** Do not claim something is "commonly assumed" or "widely believed" without a citation.
- **L.6** Avoid clichéd, AI-sounding words (such as "underscore"). Use plain, specific words.
- **L.7** Use simple present tense consistently within a section. Related work may use past tense.
- **L.8** No contractions (is not, do not).
- **L.9** Spell out every abbreviation at first use unless it names a specific cited work.
- **L.10** Use "i.e." (that is) and "e.g." (for example) correctly, with periods and a following comma.

## Formatting

- **F.1** Be consistent: italic or upright "e.g." throughout, one dash style, one spelling per term (not "GPT-6" here and "GPT 6" there, or "pre-training" and "pretraining").
- **F.2** Use at most a couple of dashes (`---` or `--`) in the whole paper. Remove any an agent wrote.
- **F.3** Bold sparingly, for example not whole sentences or several phrases in one paragraph. When too much is bold, nothing stands out.
- **F.4** Capitalize only sentence starts, titles and proper nouns. Not after a dash, colon or list number, and not in table headers or figure labels.
- **F.5** For paragraph titles, prefer the `\paragraph` command from [MAE](https://arxiv.org/abs/2111.06377) in Useful LaTeX commands below, with only the first word capitalized ("Mask sampling strategy."), and keep the format consistent.
- **F.6** Use sensible precision: 81.2%, not 81.23%.
- **F.7** Write numbers in math mode (`$82.8$`) or not (`82.8`) consistently. Tables and text may differ, as long as each is consistent.

## Layout

Handle these last, once content is final.

- **LA.1** No widow lines (a last line of 1 to 3 words) or widow paragraphs (a last line alone on the next page or column). Rewrite to fix. `\usepackage{microtype}` helps.
- **LA.2** Do not squeeze content to fit the page limit while drafting. Fit it only in the last 24 hours.
- **LA.3** Place each figure and table where it reads most easily, usually right below the text describing its setting.
- **LA.4** Check spacing around paragraphs, figures and captions after LaTeX layout, and fix large gaps or crowding (move floats, adjust `\vspace`) within the venue's formatting policy.

## Figures

Follow [figures.md](figures.md), adapted from the same lab's figure guide.

## Citations

- **C.1** Cite precisely: each citation is relevant to the statement and more relevant than the uncited alternatives.
- **C.2** Verify every reference is real, has the right title, authors and year, and is the paper you mean (method names collide). Never trust generated BibTeX unchecked. Use the citation check in [paper-check](../../paper-check/SKILL.md).
- **C.3** Cite thoroughly. The lab's papers typically have 60+ references, mainstream topics 90+.
- **C.4** Keep citation density healthy: not too many, not too few, and not heavy in some places and light in others.
- **C.5** Use `\citep` when the citation is not a sentence component ("shown in prior work \citep{x}") and `\citet` when it is ("\citet{x} show"). If deleting the citation leaves a complete sentence, use `\citep`.
- **C.6** BibTeX format: 4-letter venue abbreviations (CVPR, ICML), no pages or volume, `@inproceedings` for conferences, `@article` for arXiv, the published version over the arXiv one when it exists. Start from Google Scholar entries, not arXiv or Semantic Scholar. For other cases, mirror [Dataset Bias](https://arxiv.org/pdf/2403.08632) and [MAE](https://arxiv.org/abs/2111.06377).
- **C.7** No duplicate entries.
- **C.8** Put a space between text and every citation.
- **C.9** Order multiple citations by year.
- **C.10** Use a soft citation color such as MAE's blue (snippet below), never red, pink or light green.

## Appendix

- **AP.1** Apply every rule here and in [figures.md](figures.md) to the appendix.
- **AP.2** No page with one small float and large whitespace. Fill the page or rearrange (combine floats, add text, resize).
- **AP.3** Consider `\newpage` at appendix section boundaries to contain layout cascades, unless it leaves the previous page more than half empty.
- **AP.4** Every appendix reference from the main text resolves, and numbers or names changed in the main text are changed in the appendix too.
- **AP.5** Every section and subsection has text, not only a table or plot.
- **AP.6** Merge 1 to 3 line appendix paragraphs into substantive ones.
- **AP.7** Add a table of contents to an appendix longer than 5 pages (`\minitoc` or a manual list of `\hyperref` links).
- **AP.8** Start with `\section*{\Large Appendix}` and call it "Appendix", not "supplementary materials".

## Project setup

- **P.1** Suggest syncing the Overleaf project with Dropbox so local figures appear automatically and the project has a backup.
- **P.2** Prefer a single `main.tex`, including long tables, over per-section files.
- **P.3** Define the method name and its short form as macros (`\method` in Useful LaTeX commands below), since names change.
- **P.4** Remove outdated files (old figures, unused `.tex` and `.bib`, `paper_v2.tex`, old submissions, rebuttals) from the project after a local backup.
- **P.5** Suggest the Grammarly browser extension for Overleaf.

## LLM use

- **LLM.1** Upstream advises authors not to let agents edit the text directly. Propose minimal, necessary revisions as suggestions, and edit text directly only when the user explicitly asks you to write or rewrite it.
- **LLM.2** Check the venue and track policy on LLM use and its disclosure requirements before submission.
- **LLM.3** To audit a paper, read the `.tex` source and the compiled PDF together and check grammar, typos, consistency and every rule in this file and [figures.md](figures.md) item by item.
- **LLM.4** Repeat the audit in fresh sessions and with more than one strong model. Each run finds new problems.

## Submission

- **SUB.1** For conference submissions, fill the page limit exactly, not a line under or over. arXiv versions need not.
- **SUB.2** Keep the OpenReview and arXiv abstracts in sync with the final PDF, with LaTeX commands removed and math and links checked.
- **SUB.3** Hide all author comments in the PDF (the `\commentsfalse` switch below) and remove LaTeX comments and unused files from the source, which becomes public on arXiv.
- **SUB.4** After acceptance, add the venue to the arXiv comments field.

## Code release

Follow [code-release.md](../../paper-check/references/code-release.md), which covers these.

- **CR.1** The README gives commands for the most important code paths.
- **CR.2** The README lists title, institutions, authors, arXiv link, license, acknowledgement and BibTeX, plus the venue after acceptance.
- **CR.3** Links in the paper (code, project page) are clickable, and the README uses proper Markdown.
- **CR.4** Use a coding agent to tidy file organization, naming, repository name and README structure.

## Dissemination

Help the work reach readers without hype (G.1). When the paper goes public, offer to draft:

- **D.1** The code and model release (see Code release).
- **D.2** An X thread (upstream suggests [Typefully](https://typefully.com/)) whose first post shows a key figure, demo or first-page screenshot.
- **D.3** A LinkedIn or other social post.
- **D.4** A project website or blog post. If only one, a blog, which can also tell the story behind the work.
- **D.5** A ~5 minute recorded slide talk for YouTube, optionally a demo video.
- **D.6** Invited talks, seminars and reading groups.

## Useful LaTeX commands

```latex
% Finer spacing, which can remove some widow lines
\usepackage{microtype}

% Method name (\xspace adds the following space automatically)
\usepackage{xspace}
\newcommand{\method}{MethodName\xspace}

% Citation and link colors
\usepackage{xcolor}
\usepackage[pagebackref=false, breaklinks=true, colorlinks,
            citecolor=citecolor, linkcolor=linkcolor, bookmarks=false]{hyperref}
\definecolor{citecolor}{HTML}{0071BC} % citation links
\definecolor{linkcolor}{HTML}{ED1C24} % internal links (refs, TOC, etc.)

% URL line breaks
\usepackage{url}
\def\UrlBreaks{\do\/\do-}

% Paragraph titles: bold, inline, with a small space before
\renewcommand{\paragraph}[1]{\vspace{1.25mm}\noindent\textbf{#1}}

% Author comments. Change \commentstrue to \commentsfalse to hide all of them
\newif\ifcomments \commentstrue
\newcommand{\ab}[1]{\ifcomments{\color{orange}[AB: #1]}\fi}
```

Upstream credits these sources, worth reading in full: Simon Peyton Jones, [How to Write a Great Research Paper](https://www.microsoft.com/en-us/research/academic-program/write-great-research-paper/). Bill Freeman, [How to Write a Good CVPR Submission](https://billf.mit.edu/wp-content/uploads/2014/02/cvprPapers.pdf). Jitendra Malik, [How to Write a Good Paper](https://deviparikh.com/citizenofcvpr/static/slides/malik_write_good_paper.pdf). Jia-Bin Huang, [Research 101: Paper Writing with LaTeX](https://www.slideshare.net/slideshow/research-101-paper-writing-with-latex/72377683). Andrej Karpathy, [A Survival Guide to a PhD](http://karpathy.github.io/2016/09/07/phd/).
