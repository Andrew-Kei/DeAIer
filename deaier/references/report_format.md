# Report Format

## 1. Required Report Content

The report must include the following visible fields:

- **Report title:** `DeAIer Report`
- **Detection time**
- **Document title**
- **Author:** shown only when available; empty or `unknown` values must be omitted.
- **Detection type:** `AIGC check`, followed by `（model：…）` when the evaluation results include a `judge`.
- **Evaluation metrics:** AI rate, suspicious AI rate, and human-writing rate.
- **Character counts:** suspicious AI-writing character count and total character count.

### Conclusion

The conclusion block must include:

- The AI rate displayed as one large number. Use the normal text colour by default. Use green or red only when a target is specified. In that case, display `target ≤xx%，remaining percentage: xx%` or `passed` underneath.
- One summary sentence generated deterministically by the script from the evaluation results. It must include the total number of suspicious fragments and their high-, medium-, and low-risk counts. The total fragment count must match the number of suspicious fragments shown in the passages table.
- The other evaluation rates and character counts.
- Concise explanations of how the reported rates are calculated.

The model must never generate or rewrite the summary sentence or its numerical values.

## 2. Distribution and Passage Analysis

### Fragment Distribution (`Distribution`)

Display a position strip covering every detectable chunk in document order, not only flagged chunks.

- Each chunk's width is proportional to its character count.
- Colour and bar height represent its evaluation tier, using the following thresholds consistently across all report formats:

  - Not flagged: value < 0.30 (thin grey line).
  - Low risk: 0.30 ≤ value < 0.45.
  - Medium risk: 0.45 ≤ value < 0.75.
  - High risk: value ≥ 0.75.

- Unjudged chunks in a partial report must appear as dashed boxes and remain visually distinct from judged chunks that are not flagged.
- Chapter starts must be marked below the strip. Display the full chapter name, a shortened name, or the chapter number, whichever fits.
- In HTML, each flagged chunk's position block links to the corresponding first row in the passages table using a stable anchor such as `id="chunk-0001"`. No JavaScript is required.

The strip must use the same chunk boundaries, character counts, and evaluation tiers as the underlying evaluation results.

### Passages Table

Include a table titled `Original Content / Suspicious AI-Writing Rate`, with the columns:

- `Original Content`
- `Suspicious AI-Writing Rate`

Each suspicious passage row must:

- Preserve the original text.
- Display `AIGC level：0.xxx` in a stable text format.
- Show its corresponding risk label (`High Risk`, `Medium Risk`, or `Low Risk`) and a left edge in the tier colour. These visual indicators must supplement, never replace, the numeric value.
- Use the same numeric value, risk tier, and colour as the fragment distribution.
- Optionally display reason notes below the original text. Reason notes must never replace the original content.
- Display `targeted：「…」「…」` below the reason, listing up to three signal excerpts that occur within that passage. Word comments must carry the same line.

All passage counts and risk-tier counts must use the same underlying evaluation results as the conclusion and fragment distribution.

### Frequent Writing Patterns

Display frequent writing patterns detected by deterministic signals, with at most 10 rows.

Include an `Example from Original Text` column showing the words or phrases that triggered each signal (`traceFeatures.signalExamples`).

This section reports deterministic signal matches only. It must not be presented as a complete explanation of the overall evaluation result.

### Repeated Sentences

When the scan finds repeated sentences, display them under `Repeated Sentences` (`repeated`).

Label this section as an in-document repetition check, not a plagiarism detection result.

## 3. Document-Level Analysis

### Generation Residue

When the scan finds generation residue, display a section titled `Remaining Generation Residue`, including the number of detected items.

- Show one row per residue item.
- Each row must include its kind and surrounding text.
- Place this section before the chapter breakdown.

### Target and Priority

When `report --target` or `--chapter-target` is provided, display a `Target and Priority` section containing:

- The gap between the current result and the specified target.
- Chapters exceeding their chapter targets, when applicable.
- A table containing:
  - Revision order.
  - Chunk and chapter, with a text excerpt.
  - Current value.
  - Estimated overall rate after revising that chunk.
- A note explaining that these figures are estimates based on this tool's own evaluation values, not guaranteed post-revision results.

The estimated values must use the same underlying evaluation data and weighting rules as the report. They must not be presented as actual re-evaluation results.

### Chapter Breakdown (`Distribution of Chapters`)

Display one row per chapter, ranked by weighted contribution to the document-level AI rate, with at most 12 chapter rows.

Under each chapter, display up to three indented subsection rows (`tr.sub` in HTML).

Chapter-level values and rankings must use the same underlying evaluation results and weighting rules as the document-level statistics.

### Skipped Content (`Unchecked Content`)

Display skipped content in one line, listing each content type and its character count. Examples include references, appendices, declarations, acknowledgements, funding information, and author information.

When the scan includes `structureWarnings`, display the corresponding `structure hint：…` lines immediately below the skipped-content note.

## 4. Conditional Report Sections

### Partial Coverage

When `report --allow-partial` produces a report with incomplete evaluation results, display the following banner:

`Only XX% of the text has been evaluated (XX of XX chunks). This report is based solely on the portions that have been evaluated and may not reflect the characteristics of the entire document.`

- In both HTML and PDF, the banner must appear above the conclusion block.
- The summary JSON must carry the corresponding `coverage` information, including the evaluated chunk count, total chunk count, and coverage percentage.
- Unjudged chunks must remain distinguishable from judged chunks that are not flagged.
- All reported rates and statistics must follow the same evaluation scope and denominator rules as the underlying evaluation results. Partial results must not be presented as complete-document results.

### Re-check Comparison (`Compared to Last Time`)

When `report --previous` is provided, display:

- Overall rates before and after the re-check.
- Per-chapter rates before and after.
- Resolved, remaining, and newly flagged passages.
- Carried and re-judged chunk counts.
- Chunks that could not be reliably matched across the two runs.

Include a note explaining that this comparison covers two runs of this self-check, not results from external detectors.

All comparisons must use the same metric definitions and risk-tier thresholds. Unmatched chunks must not be automatically classified as resolved or newly flagged.

## 5. Report Section Order

HTML and PDF must follow the same logical section order:

1. Report header and metadata.
2. Partial-coverage banner, when applicable.
3. Conclusion.
4. Fragment distribution.
5. Generation residue, when applicable.
6. Target and Priority, when applicable.
7. Chapter breakdown.
8. Unchecked Content and structure hints, when applicable.
9. Frequent Writing Patterns.
10. Repeated Sentences, when applicable.
11. Passages Table.
12. Re-check Comparison, when applicable.

Conditional sections must be omitted when their corresponding data is unavailable or empty.

## 6. PDF Output

PDF output must contain selectable text. If a PDF backend is unavailable, generate the HTML report and clearly report that PDF generation was skipped.

### PDF Layout Requirements

- Generate PDFs directly with `reportlab`. Do not use LibreOffice, `soffice`, Word automation, or DOCX-to-PDF rendering.
- Use A4 pages with readable margins.
- The first page must contain a small product line, the document title above an accent rule, one metadata line, the conclusion block, and the position strip, followed by the same report sections as the HTML report.
- Repeat table headers across pages.
- Include a footer with the report name, document title, and page number. Do not use a page header.
- Use one accent colour for the title rule and links. Risk colours must be limited to the position strip, chapter bars, passage edges, and risk labels.
- There is no bold CJK font available, so establish visual hierarchy through font size and colour. Use `Helvetica-Bold` for large numeric values.
- A section title must never be left alone at the bottom of a page.
- Avoid absolute positioning for body text in report tables. Long fragments must wrap naturally.
- Keep each passage row on one page whenever possible. If a row is taller than a page, split it internally without overlapping the score column or footer.

## 7. Annotated Word Copy

For DOCX sources, `report` generates an annotated Word copy unless `--no-annotate` is specified.

- File name: `<source stem>.AI-check-comments.docx`, saved in the report folder.
- The original source DOCX must never be modified.
- Create one Word comment per flagged chunk, anchored to exactly the flagged sentences. Split runs at the required boundaries while preserving the original text and formatting.
- Comment author: `AI-check`.
- Comment text must follow this structure:
  - `AI-check reference level xx.x%（verdict）`
  - `why：…`
  - `signal：…`
- The first comment must additionally state that the result is a writing-quality reference, not a CNKI, VIP, or Turnitin result.

The comment's score, verdict, reason, and signal excerpts must match the corresponding passage in the report.

## 8. Summary JSON

Summary JSON uses the file name:

`AI-check-EasyIdea-AI-rate-summary-<time>.json`

It must preserve the following fields so that a later `report --previous` can perform comparisons:

- `chapterRates`
- `chunkValues` (`chunkId`, `textHash`, `aigcValue`, `chapter`)
- `skipped`
- `coverage`
- `createdAt`

Since version 0.6, it also includes:

- `generationResidue`
- `judgmentWarnings`
- `judge`, when provided
- `target` and `revisionPlan`, when a target is specified

The stored values must remain consistent with the corresponding HTML and PDF reports. Changes to the JSON structure must preserve compatibility with previously generated summaries used by `report --previous`.

## 9. Batch Summary

`ai_batch.py report` generates:

- `batch-summary.html`
- `batch-summary.csv`
- `batch-summary.json`

The CSV must use UTF-8 with BOM so that Excel displays Chinese text correctly.

The batch summary must contain one row per document, sorted by reference AI rate, with relative links to each document's report folder.

For documents with incomplete evaluation results:

- Calculate and report the result over the evaluated text.
- Set the status to `partial`.
- Include a coverage column.

Every row must also show the number of generation residue items (`generation trace`).

When `--target` is provided:

- The HTML table adds an `Attained` column, showing whether the target is met or, if not, the number of chunks requiring revision.
- The CSV adds `Attained/ meets target` and `need to change / chunks to revise`.

All batch metrics, statuses, and counts must be consistent with the corresponding individual reports and summary JSON files.