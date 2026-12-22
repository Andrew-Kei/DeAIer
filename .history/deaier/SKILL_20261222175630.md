---
name: deaier
description: Review academic papers in DOCX, Markdown, LaTeX (including multi-file projects), TXT, and text-based PDF formats. Identify vague, repetitive, formulaic, or insufficiently supported writing; generate structured HTML and PDF reports; review repeated passages and leftover assistant-generated text; apply user-confirmed revisions to new files; compare revised documents; and process multiple papers in batches. Supports Chinese and English academic writing. Use when users want to review, improve, or compare academic papers.
license: MIT
compatibility: Requires Python 3.10+, python-docx>=1.2, and reportlab>=4. PDF input additionally requires pypdf. No LibreOffice, Word automation, or network access required.
---

# DeAIer

DeAIer is an academic writing review and refinement skill.

It examines academic documents, identifies potential writing-quality issues, generates explainable reports, and assists with revisions after user confirmation.

Its purpose is to improve clarity, specificity, consistency, and academic quality. It does not estimate the probability that text was AI-generated or attempt to bypass AI detectors.

## Core Rules

- **Assistant judgment:** The assistant evaluates writing quality, explains findings, and proposes revisions. Python scripts handle document processing, deterministic text analysis, and report generation. They do not call language models or produce AI-detection probabilities.
- **Document processing:** Use `python-docx` for DOCX input and `reportlab` for PDF report generation. Do not use LibreOffice, Office automation, DOCX-to-PDF rendering, or screenshots.
- **Original-file protection:** Never modify the source document in place. Write revised documents and reports to separate files or a user-specified output directory.
- **User approval:** Obtain explicit confirmation before applying revisions.
- **Content preservation:** Preserve facts, terminology, numerical values, formulas, citations, and the original meaning. Never invent evidence, experiments, results, or references.
- **Honest reporting:** Findings are qualitative writing assessments, not definitive judgments about authorship. Never claim equivalence to CNKI, VIP, Wanfang, Turnitin, or other detection systems.

## Workflow

### 1. Scan the document

Run:

```bash
python scripts/deaier.py scan <file> --out <scan.json>
```

Supported formats:

- `.docx`
- `.md`
- `.tex`
- `.txt`
- `.pdf`

For legacy `.doc` files, ask the user to save them as `.docx`.

The scanner extracts document sections and text chunks in reading order.

It recognizes:

- Word heading styles and outline levels.
- Markdown heading levels.
- LaTeX chapter and section commands.
- Common numbered headings, such as `第一章`, `1.1`, and `Chapter 3`.

Each chunk includes its text, language, section information, and text hash.

The scanner also identifies:

- Repeated or near-identical sentences.
- Missing LaTeX includes.
- Document structure warnings.
- Skipped content and extraction limitations.

**Skipped content**

By default, the scanner excludes content that generally should not be evaluated as ordinary academic prose:

- Tables, figures, code blocks, and display equations.
- References and table-of-contents entries.
- Titles, keywords, and short metadata.
- Author information and funding declarations.
- Appendices and other back matter.

The `skipped` field records the excluded content, including counts and examples. Explain significant exclusions to the user.

Options:

```bash
--include-tables
--include-appendix
--only-section <section>
--exclude-section <section>
```

Section filters can be repeated.

**PDF limitations**

Only PDFs containing extractable text are supported. Scanned PDFs are not supported because DeAIer does not perform OCR.

The scanner attempts to remove headers, footers, page numbers, and line numbers, and to reconstruct wrapped text. Extraction may still be imperfect.

Always disclose when a report is based on PDF extraction. Prefer DOCX or LaTeX source files when available. PDF files can be reviewed but cannot be rewritten.

**LaTeX projects**

Pass the main `.tex` file containing `\documentclass`.

The scanner follows supported commands such as `\input`, `\include`, `\subfile`, `\import`, and `\subimport`.

Review `includedFiles` and `missingIncludes` in the scan output. Report missing files to the user.

### 2. Evaluate the extracted text

Review chunks in document order.

Use the following information:

- `traceFeatures.riskSignals`
- `traceFeatures.mitigatingSignals`
- `traceFeatures.contextNotes`
- `traceFeatures.signalExamples`

These fields provide supporting evidence, not automatic conclusions.

Evaluate writing in its academic context. Consider whether the passage is:

- Vague or overly general.
- Repetitive or unnecessarily redundant.
- Formulaic in structure or sentence rhythm.
- Unsupported by specific evidence.
- Inconsistent with the terminology or context of the study.
- Excessively dependent on generic claims or transitions.

Do not treat conventional academic language, technical terminology, citations, or standard section structures as problems by themselves.

For long documents, generate judging packs:

```bash
python scripts/deaier.py sheet <scan.json> --out-dir <packs>
```

The command divides the document into manageable packs, preferably at chapter boundaries.

Review each pack and produce a corresponding results file.

Every chunk must have an assessment, including chunks without significant issues.

Example:

```json
{
  "results": [
    {
      "chunkId": "chunk-0001",
      "sensitivity": "medium",
      "verdict": "needs_revision",
      "reason": "The paragraph makes a broad contribution claim without explaining its scope.",
      "signals": ["generic_claim", "insufficient_context"]
    }
  ],
  "judge": "model name"
}
```

Use these verdicts:

- `needs_revision`
- `review`
- `acceptable`

Use `low`, `medium`, or `high` for sensitivity.

Do not produce numerical AI-generation probabilities or claim that a qualitative assessment represents an AI-detection score.

### 3. Generate reports

Run:

```bash
python scripts/deaier.py report <scan.json> <results.json> --out-dir <dir>
```

The report includes:

- Overall writing-quality summary.
- Chapter-level assessment.
- Important subsections.
- Frequent writing issues.
- Repeated sentences.
- Skipped content.
- Document structure warnings.
- Page and location information where available.

The command generates:

- HTML report.
- Selectable-text PDF report.
- Annotated DOCX copy, when the source is DOCX.

The annotated copy uses Word comments to explain flagged passages without changing their text.

Its output path is available through `annotatedDocxPath`.

Use `--no-annotate` to disable the annotated copy.

For incomplete results, the report command refuses to generate a full report.

Only when the user explicitly requests a partial report, use:

```bash
--allow-partial
```

Clearly label the report as partial and explain its coverage.

Review `judgmentWarnings` before presenting the report. Reassess contradictory or insufficiently supported judgments.

### 4. Present findings

Before presenting the report, check `generationResidue`.

This field identifies potential leftover material, including:

- Assistant reply phrases.
- Unfilled placeholders.
- Citation markers accidentally copied from chat tools.
- Unintended Markdown formatting.

Explain these separately from writing-quality findings.

Then present:

1. Report locations.
2. Overall assessment.
3. The most important chapters and sections.
4. Frequent writing issues.
5. Repeated sentences.
6. Important extraction or structure warnings.

For DOCX files, direct the user to the annotated copy.

Ask whether the user wants assistance revising the document.

### 5. Prepare revisions

Only proceed after explicit user confirmation.

Create a replacements JSON:

```json
{
  "replacements": [
    {
      "chunkId": "chunk-0001",
      "sourceText": "Exact original text copied from the source chunk.",
      "replacementText": "Revised text.",
      "reason": "Clarify the scope of the claim."
    }
  ]
}
```

Rules:

- `sourceText` must match the original document text.
- Preserve citations, numbers, formulas, and technical terminology.
- Do not invent supporting evidence.
- Do not change the author's intended conclusion.
- Do not rewrite passages merely to make them sound different.
- For repeated passages, ask the user which version should be retained when necessary.

### 6. Validate and apply revisions

First run a dry-run:

```bash
python scripts/deaier_rewrite.py dry-run <file> <replacements.json>
```

Resolve all entries where `willApply` is false before proceeding.

**DOCX**

```bash
python scripts/deaier_rewrite.py apply <file> <replacements.json> --out <new.docx> --track-changes
```

Tracked changes allow the user to accept or reject individual edits in Word.

Omit `--track-changes` only when the user explicitly requests a clean copy.

The original document must remain unchanged.

**Markdown, LaTeX, and TXT**

```bash
python scripts/deaier_rewrite.py apply <file> <replacements.json> --out <new-file>
```

The command writes a new document and a `.diff` file.

**Multi-file LaTeX**

Use `--out-dir <folder>` instead of `--out`.

Preserve the relative paths of included files and produce a unified diff for review.

### 7. Compare revisions

Run:

```bash
python scripts/deaier.py compare <original> <revised> --out <compare.json>
```

Review:

- Resolved issues.
- Remaining issues.
- Newly introduced issues.
- Changes in sentence structure and repetition.
- Missing citations or numerical values.
- Unintended deletions.

Show all warnings to the user.

This is a document-level consistency and writing-quality check, not an external detection result.

## Re-check a Revised Version

Use this workflow when the user edits a document independently or wants to continue a previous review.

### 1. Scan with previous results

```bash
python scripts/deaier.py scan <new-file> --out <scan2.json> --previous <scan1.json> --previous-results <results1.json>
```

Unchanged chunks can reuse earlier assessments based on `textHash`.

Changed chunks must be reviewed again.

The scanner provides:

- Carried results.
- Changed chunk IDs.
- Previous assessment information where available.

### 2. Review changed chunks

```bash
python scripts/deaier.py sheet <scan2.json> --out-dir <packs> --only-changed
```

Evaluate the changed chunks and save the new results.

### 3. Generate the comparison report

```bash
python scripts/deaier.py report <scan2.json> <carried-results.json> <new-results.json> --out-dir <dir> --previous <previous-summary.json>
```

Present the changes in writing quality, chapter-level assessments, and resolved, remaining, or newly introduced issues.

Clarify that this compares two DeAIer reviews, not external detector results.

## Batch Mode

Use batch mode when the user wants to review multiple documents.

### 1. Scan a folder

```bash
python scripts/deaier_batch.py scan <folder> --out-dir <dir> [--recursive]
```

Supported formats:

- DOCX
- Markdown
- LaTeX
- TXT
- PDF

The scanner skips temporary Word files, generated DeAIer outputs, and LaTeX chapter files already included by a main document.

### 2. Evaluate documents

Evaluate each document using the standard workflow.

Save results using the paths provided by the batch scan output.

Documents without complete results remain pending.

### 3. Generate batch reports

```bash
python scripts/deaier_batch.py report <dir>
```

The command generates:

- Individual HTML reports.
- Individual PDF reports.
- Annotated DOCX copies where applicable.
- `batch-summary.html`
- `batch-summary.csv`
- `batch-summary.json`

Incomplete documents must be clearly marked as partial.

## Writing Review Guidance

- Evaluate the meaning and evidence of a passage, not isolated keywords.
- Distinguish legitimate academic conventions from unnecessary formulaic language.
- Identify vague claims, unsupported conclusions, excessive repetition, and missing contextual detail.
- Explain why a passage needs attention and what should be improved.
- Consider the document's discipline, section purpose, and language.
- Evaluate English and Chinese writing according to their respective linguistic conventions.
- Do not penalize writing simply because it is formal, technical, structured, or fluent.
- Do not assume that a passage is AI-generated based on stylistic patterns.

## Revision Guidance

- Address the specific issue identified in the report.
- Improve clarity, precision, and logical connections.
- Preserve the author's meaning and academic voice.
- Avoid unnecessary paraphrasing.
- Do not add unsupported claims or fabricated evidence.
- Preserve all citations, numerical values, formulas, and technical terminology.
- If evidence is missing, narrow the claim or explicitly acknowledge the limitation.
- Do not introduce errors, slang, filler, or artificial irregularities to make writing appear human.

## References

- Read `references/ai_rate_signals.md` when modifying shared document-analysis signals.
- Read `references/report_format.md` when modifying report structure or presentation.