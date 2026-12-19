# Figure and table guide

Condensed for agents from the Zhuang Liu Lab [Figure & Table Guide](https://github.com/zlab-princeton-internal/figure-guide) by Zhuang Liu, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Section order and bullet order match the upstream README, and "Fig. N" points to its numbered examples. Lab Rat rules live in [SKILL.md](../SKILL.md) and [cvpr.md](cvpr.md), and this file only links to them.

Synced with upstream commit [`fe165c7`](https://github.com/zlab-princeton-internal/figure-guide/blob/fe165c7f57435746b57cd152ecc771f93e936ebd/README.md) (2026-12-19). To resync, read the upstream diff, update the matching bullets below, then bump the commit and date:

```bash
gh api repos/zlab-princeton-internal/figure-guide/compare/fe165c7f57435746b57cd152ecc771f93e936ebd...main \
  --jq '.files[] | .filename, (select(.filename == "README.md") | .patch)'
```

Upstream examples, pinned to the synced commit (open one when a rule is unclear):

- [Fig. 1, plot text vs caption size](https://github.com/zlab-princeton-internal/figure-guide/blob/fe165c7f57435746b57cd152ecc771f93e936ebd/examples/compare_page_en.png), source [make_page_demo.py](https://github.com/zlab-princeton-internal/figure-guide/blob/fe165c7f57435746b57cd152ecc771f93e936ebd/examples/make_page_demo.py)
- [Fig. 3, crowded vs simple diagram](https://github.com/zlab-princeton-internal/figure-guide/blob/fe165c7f57435746b57cd152ecc771f93e936ebd/examples/compare_pipeline_en.png), source [simple HTML](https://github.com/zlab-princeton-internal/figure-guide/blob/fe165c7f57435746b57cd152ecc771f93e936ebd/examples/diagram_simple.html)
- [Fig. 8, plot template](https://github.com/zlab-princeton-internal/figure-guide/blob/fe165c7f57435746b57cd152ecc771f93e936ebd/examples/plot_template.png), from Wanda with the Colab template below
- [Fig. 9, bad vs good table](https://github.com/zlab-princeton-internal/figure-guide/blob/fe165c7f57435746b57cd152ecc771f93e936ebd/examples/compare_table_en.png), source [good_table.tex](https://github.com/zlab-princeton-internal/figure-guide/blob/fe165c7f57435746b57cd152ecc771f93e936ebd/examples/good_table.tex)
- [Fig. 10, AI-styled vs academic diagram](https://github.com/zlab-princeton-internal/figure-guide/blob/fe165c7f57435746b57cd152ecc771f93e936ebd/examples/compare_ai_style_en.png)

## General principle

- A reader should grasp the core claims and conclusions by scanning the key figures and tables, at most glancing at captions, without reading body text.

## Font

- Use Arial or Helvetica for all figure text (diagrams, plots, axis labels). Avoid serif fonts such as Times New Roman unless another clean font is a deliberate choice (Fig. 3).
- Size every legend, title, tick and axis label close to the caption size, slightly larger at most, never much smaller. Too-small text is the most common mistake. Check in the compiled PDF at 100% zoom (Fig. 1).

## Content

- Show concrete examples (dataset samples, environment screenshots, model outputs) so readers see what the data and results look like, especially for data-centric work.
- Vision generation work must show generation samples, not only tables and plots.
- Consider pseudocode, or real code such as PyTorch when the method is short, for the core algorithm (Fig. 2, from [Wanda](https://arxiv.org/abs/2306.11695)).

## Diagrams

- Express the core idea in one simple figure. A multi-step method can still show only the key steps, with the full pipeline in a later figure or the appendix. Do not pack every component, row, color and annotation into one diagram (Fig. 3, and [MoCo](https://arxiv.org/abs/1911.05722) Fig. 4).
- Use side-by-side comparison (old method vs yours, with concrete numbers) to make the difference immediate (Fig. 5).
- Default text, borders and arrows to pure black. Gray suits secondary elements but must not be the darkest color, or the figure looks like a webpage.
- Do not bold diagram text, except a few words for emphasis. Never bold a whole category of text.
- Keep the internal density balanced. Arrows roughly fill the gap between boxes. No distant boxes joined by a tiny arrow.
- Fit text to its box: at least top and bottom, or left and right, sit close to the edges.
- Give boxes thin black borders.
- Use thin, pure black, borderless, sharp arrows (the default thin arrow in PowerPoint or Keynote).
- Replace unnecessary dividing lines with colored background blocks and white gaps (Fig. 7).
- Consider dark box backgrounds with white text (Fig. 6, from [DyT](https://arxiv.org/abs/2503.10622)).
- Close large boxes (such as colored prompt blocks) on all four sides, even when split across pages.

## Plots (matplotlib)

- Consider matplotlib for plots.
- Set y-axis ticks manually to round values (30, 50, 70, or 7.5, 8.0, 8.5), never data-derived values such as 30.3 or 71.1.
- Make line and scatter plots slightly wider than tall. Avoid square and especially portrait shapes.
- Choose colors deliberately. Upstream recommends `#483e8c`, `#1b76d2` and `#dc8969`, plus the DyT and MoCo color schemes and the light background of Fig. 7.
- Consider faint dashed background grid lines in line plots.
- Prefer sharp rectangles for bars, no rounded corners.
- Avoid red-green heatmaps, which color-blind readers cannot separate. Consider blue-orange.
- Upstream's [Colab plot template](https://colab.research.google.com/drive/1qNRjVUKKWr_9oKR1StkBW4ojTWewuq2W?usp=sharing) shows the intended ticks, font sizes, grids and legends (Fig. 8).

## Tables

- Remove all vertical lines (Fig. 9).
- Leave enough space between rows.
- Give numeric columns the same width, and center each header above its numbers.
- Bold only the best result in each column, never whole rows or headers.
- For clean spacing, consider these commands from [MAE](https://arxiv.org/abs/2111.06377): `x{40}` is a fixed-width centered column, `\tablestyle{4pt}{1.05}` sets column padding and row spacing and centers the table in a small font, and `\shline` draws a thicker rule.

```latex
% Fixed-width centered column, e.g., x{40}
\usepackage{array}
\newcolumntype{x}[1]{>{\centering\arraybackslash}p{#1pt}}

% Thicker horizontal line, e.g., under the header
\newlength\savewidth
\newcommand\shline{\noalign{\global\savewidth\arrayrulewidth
  \global\arrayrulewidth 1pt}\hline\noalign{\global\arrayrulewidth\savewidth}}

% Column padding and row spacing, e.g., \tablestyle{4pt}{1.05}
\newcommand{\tablestyle}[2]{\setlength{\tabcolsep}{#1}%
  \renewcommand{\arraystretch}{#2}\centering\footnotesize}
```

```latex
% The good table of Fig. 9, using the commands above
\begin{table}[t]
{\tablestyle{4pt}{1.1}
\begin{tabular}{lx{54}x{54}x{54}}
method & top-1 acc. (\%) & params (M) & FLOPs (G) \\
\shline
ResNet-50 & 76.1 & 25.6 & 4.1 \\
ViT-B & 81.8 & 86.6 & 17.6 \\
ours & \textbf{83.1} & 28.4 & 4.5 \\
\shline
\end{tabular}}
\caption{Comparison with previous methods on ImageNet.}
\end{table}
```

## Captions

- Give important figures and tables detailed captions, never a one-line caption for core results.
- Set captions one or two sizes below body text, such as `\captionsetup{font=footnotesize}` or at least `font=small`, when the venue allows.
- Place captions below figures and tables unless the venue requires otherwise.
- Adjust the spacing between figure and caption, and between caption and body text, which is often too large or too small.

## Layout

- Give important figures the full width. One row conveys one concept. Do not squeeze a key figure beside unrelated plots. Pair a lone key figure with a related companion, not an unrelated ablation.
- Place figures within half a page of their first reference. Figures 1 and 2 may lead for framing, but from the experiments onward keep figures near their references.
- Reference every figure and table at least once in the text.
- Less important figures (ablations, side analyses) may share a row, two per row.
- If a figure cannot fill a row, wrap text around it with `wrapfigure` rather than forcing it.
- Center the gap between side-by-side figures on the page. Do not let y-axis labels push everything right. Shrink figures or leave right whitespace for symmetry, and center any shared caption.
- Align side-by-side subfigures so their visual centers sit level. Give them consistent structure (titles on all or none). Separate (a) and (b) captions align their first lines and have similar line counts.

## Variety and rhythm

- Vary figure types (line plots, bars, heatmaps, diagrams, qualitative samples) and table sizes naturally, without forcing variety.
- Interleave figures and tables through the paper rather than clustering them by type or front-loading one big figure.
- Avoid two consecutive pages without a figure or table. Even one such page should be rare.
- See [Cambrian-1](https://arxiv.org/abs/2406.16860) for a good arrangement.

## Tools and export

- Export plots and diagrams as vector PDF. Photos and generated samples may stay JPG or PNG.
- Crop surrounding whitespace: `bbox_inches="tight"` in matplotlib, `pdfcrop` for other PDFs.
- Consider drawing diagrams in code (HTML/CSS or Python) with the source kept beside the PDF. Fall back to PowerPoint or Keynote for heavy manual layouts. Upstream advises against Google Slides.
- Export HTML diagrams with Chrome's print-to-PDF so they stay vector. Never go HTML to PNG to PDF.
- Avoid the typical AI-generated HTML look: bold text, ALL-CAPS phrases, gray lines, gray text, shadows (Fig. 10).
- Offer 3 or 4 layout options side by side on one HTML page for the user to pick from, instead of tweaking one design step by step.
- Do not over-rely on text-to-image models to generate figures. Editing directly is usually easier than prompting.
- Suggest syncing Overleaf with Dropbox ([setup](https://www.overleaf.com/learn/how-to/Dropbox_Synchronization)) so local figures appear without manual upload.
