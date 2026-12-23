---
name: deaier
description: Review academic papers in DOCX, Markdown, LaTeX (including multi-file projects), TXT, and text-based PDF formats. Identify vague, repetitive, formulaic, or insufficiently supported writing; generate structured HTML and PDF reports; review repeated passages and leftover assistant-generated text; apply user-confirmed revisions to new files; compare documents; and process multiple papers in batches. Supports Chinese and English academic writing. Use when users want to review, improve, or compare academic papers.
license: MIT
compatibility: Requires Python 3.10+, python-docx>=1.2, and reportlab>=4. PDF input additionally requires pypdf. No LibreOffice, Word automation, or network access required.
---

# DeAIer

DeAIer is an academic writing review and refinement skill.

It examines academic documents, identifies potential writing-quality issues, generates explainable reports, and assists with revisions after user confirmation.

Its purpose is to improve clarity, specificity, consistency, and academic quality.

DeAIer also supports an Agent-supplied AIGC assessment value and aggregates those values into report statistics. These statistics are based on the Agent's submitted judgments; they are not independently measured by a machine-learning detector and must not be presented as authoritative proof of authorship.

## Core Rules

- **Assistant judgment:** The assistant evaluates academic writing and supplies the assessment results. Python scripts handle document processing, deterministic text analysis, validation, aggregation, and report generation. The scripts do not call language models.
- **Document processing:** Use `python-docx` for DOCX input and `reportlab` for PDF report generation. PDF input additionally requires `pypdf`. Do not use LibreOffice, Office automation, DOCX-to-PDF rendering, or screenshots.
- **Original-file protection:** Never modify the source document in place. Write revised documents and reports to separate files or a user-specified output directory.
- **User approval:** Obtain explicit confirmation before applying revisions.
- **Content preservation:** Preserve facts, terminology, numerical values, formulas, citations, and the original meaning. Never invent evidence, experiments, results, or references.
- **Honest reporting:** Agent-supplied AIGC values and aggregated rates are not independent AI-detection results. Never claim equivalence to CNKI, VIP, Wanfang, Turnitin, or other detection systems.
- **Actual script interface:** Use only the script filenames and commands documented below. Do not invent alternative entry points such as `deaier.py`, `deaier_rewrite.py`, or `deaier_batch.py`.

## Script Location

The Skill directory is the directory containing this `SKILL.md` file.

Before executing any script:

1. Locate the installed `SKILL.md`.
2. Resolve its parent directory as the absolute Skill root.
3. Locate scripts under `<SKILL_ROOT>/scripts/`.
4. Use the actual absolute script path when executing commands.

The examples below use `<SKILL_ROOT>` as a placeholder. Replace it with the resolved absolute directory before execution.

The three main scripts are:

- `scripts/ai_check.py`: scanning, judging packs, report generation, and comparison.
- `scripts/ai_rewrite_docx.py`: replacement validation and document rewriting.
- `scripts/ai_batch.py`: batch scanning and batch report generation.

Do not assume that the Skill installation directory is the current working directory.

## Workflow

### 1. Scan the document

Run:

```bash
python "<SKILL_ROOT>/scripts/ai_check.py" scan <file> --out <scan.json>
```

The `--out` option is optional. When omitted, the script uses its own default output behavior. Prefer specifying an explicit output path so subsequent steps can refer to the scan file reliably.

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

The `skipped` field records excluded content, including counts and examples. Explain significant exclusions to the user.

Available options include:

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

### 2. Generate judging packs

For long documents, generate judging packs:

```bash
python "<SKILL_ROOT>/scripts/ai_check.py" sheet <scan.json> --out-dir <packs>
```

The command divides the document into manageable packs, preferably at chapter boundaries.

It also generates result templates for the Agent to complete.

Inspect the generated packs and their corresponding result templates. Do not invent chunk IDs or assume that every pack contains the same number of chunks.

### 3. Evaluate the extracted text

Review chunks in document order.

Use the following information when available:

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

**Academic Writing Review Framework**

Use the following six dimensions as an internal framework for evaluating academic writing:

1. **Clarity:** Whether ideas are expressed clearly, precisely, and unambiguously; whether key terms and claims are sufficiently explained.
2. **Argumentation:** Whether claims are supported by appropriate evidence and reasoning; whether conclusions follow logically from the presented material.
3. **Structure:** Whether information is organized coherently and whether paragraphs and sections serve their intended purposes.
4. **Conciseness:** Whether the writing avoids unnecessary repetition, wordiness, and redundant explanations without sacrificing necessary detail.
5. **Academic Style:** Whether the language, tone, terminology, and presentation are appropriate for academic communication in the relevant discipline.
6. **Consistency:** Whether terminology, definitions, notation, claims, and descriptions remain consistent throughout the document.

These dimensions are an Agent reasoning framework only. They do not introduce additional scores, result fields, report fields, or changes to the existing result schema. Apply them as relevant to the passage rather than forcing every dimension to produce a finding.

**Section- and Discipline-Aware Evaluation**

Interpret each passage according to its section purpose and disciplinary context. Do not apply one universal writing standard to every section.

Examples of section-specific expectations include:

- **Introduction:** Evaluate the clarity of the research background, problem statement, research gap, objectives, and contribution claims.
- **Literature Review:** Evaluate the synthesis and comparison of prior work, the relevance of cited studies, and the clarity of the relationship between existing research and the current study.
- **Methodology:** Evaluate the clarity, completeness, and reproducibility of the described methods, assumptions, procedures, and analytical choices.
- **Results:** Evaluate whether findings are presented accurately and clearly, whether claims are supported by reported results, and whether interpretation is kept distinct from the presentation of findings where appropriate.
- **Discussion:** Evaluate the interpretation of findings, the connection to research questions and prior work, the treatment of limitations, and whether conclusions are appropriately qualified.
- **Conclusion:** Evaluate whether the conclusions follow from the study, address its objectives, and avoid introducing unsupported claims.

These are contextual guidelines, not rigid requirements. Adapt them to the actual document structure, research design, and conventions of the relevant discipline. Do not assume that every paper uses the same section names or organization.

Consider disciplinary differences when evaluating terminology, evidence standards, methodology, argumentation, and acceptable forms of academic expression. If the discipline or research context is unclear, avoid imposing assumptions based on an unrelated field.

**Evidence and Explanation Requirements**

For important findings, provide traceable support wherever the available source material permits:

- Identify the relevant original passage or quote the minimum text necessary to locate it.
- Refer to the exact `chunkId` from the scan output whenever available.
- Explain the specific reason the passage requires attention, rather than relying on generic labels such as "unclear" or "weak argument."
- Connect the observation to the relevant review dimension or section-specific expectation when useful.

Clearly distinguish between:

- **Textual evidence:** What the source passage explicitly states or what can be directly observed in the document.
- **Agent inference:** The interpretation, concern, or possible implication drawn from that textual evidence.

Do not present an inference as an established fact. If a finding cannot be linked to a specific passage or chunk, explain the limitation rather than inventing a location or reference.

**Uncertainty and Evaluation Limitations**

Be explicit about limitations that materially affect the reliability of an assessment.

In particular:

- When the available text does not provide enough evidence to support a conclusion, state that the evidence is insufficient.
- When the discipline, research design, terminology, or relevant technical background is unclear, avoid making definitive judgments that depend on that missing context.
- When PDF extraction appears incomplete, disordered, or unreliable, identify the affected content and qualify findings that depend on it.
- Do not infer missing arguments, methods, evidence, or author intentions as though they were present in the source.
- Where appropriate, distinguish a confirmed writing issue from a possible issue that requires author clarification or additional context.

Do not manufacture certainty to make an assessment appear more decisive.

**Result format**

Follow the result template generated by `sheet`. Each chunk must receive an assessment.

The expected result structure is:

```json
{
  "results": [
    {
      "chunkId": "chunk-0001",
      "aigcValue": 0.62,
      "verdict": "suspicious",
      "sensitivity": "medium",
      "reason": "The paragraph makes a broad contribution claim without explaining its scope.",
      "signals": ["generic_claim", "insufficient_context"]
    }
  ],
  "judge": "model name"
}
```

Use the following interface values:

- `chunkId`: the exact chunk ID from the scan.
- `aigcValue`: a numerical value between 0 and 1, following the generated template and the script's expected schema.
- `verdict`: use `human`, `suspicious`, or `ai`.
- `sensitivity`: use `low`, `medium`, or `high`.
- `reason`: explain the assessment.
- `signals`: provide the relevant assessment signals.
- `judge`: identify the model or Agent responsible for the assessment.

Do not replace the accepted verdict values with `needs_revision`, `review`, or `acceptable`. Those labels do not match the current result parser.

**Important distinction**

The `verdict` and `aigcValue` fields are part of the current script interface. The script uses submitted values to calculate aggregate statistics, including `aiRate`, `suspiciousAiRate`, and `humanRate`.

These statistics reflect Agent-supplied assessments. They are not independent detection measurements.

Keep the AIGC assessment separate from the academic writing-quality explanation. A passage may need revision for clarity or evidence without that fact establishing anything about its authorship.

Every chunk must have an assessment, including chunks without significant writing issues. Do not omit chunks merely because they appear acceptable.

### 4. Generate reports

Run:

```bash
python "<SKILL_ROOT>/scripts/ai_check.py" report <scan.json> <results.json> --out-dir <dir>
```

The report command accepts multiple judgment result inputs. Follow the actual command's positional argument behavior and use the generated result files or result directory as appropriate. Do not assume that all judgments must be merged manually into one file.

The command generates:

- HTML report.
- Selectable-text PDF report.
- Annotated DOCX copy, when the source is DOCX and annotation is enabled.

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

### 5. Present findings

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
3. Chapter-level and section-level findings.
4. Frequent writing issues.
5. Repeated sentences.
6. Skipped content and extraction limitations.
7. Judgment warnings and any incomplete coverage.

For DOCX files, direct the user to the annotated copy.

Explain AIGC statistics as Agent-supplied assessment aggregates, not independent detector measurements.

Ask whether the user wants assistance revising the document.

### 6. Prepare revisions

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

The replacement parser also supports optional fields:

- `occurrence`: a positive integer used to select a particular match when the source text occurs more than once.
- `allowNumberChange`: a Boolean. Defaults to `false`. Set it to `true` only when the user explicitly approves the relevant numerical change.

The parser also accepts `source` and `replacement` as alternative input keys, but prefer `sourceText` and `replacementText`.

**Substantive Revision Principles**

When preparing revisions, prioritize correcting substantive academic writing problems over superficial wording changes.

- Address the underlying issue identified in the review, such as unclear reasoning, unsupported claims, missing logical connections, structural problems, or inconsistent terminology.
- Do not replace words with synonyms merely to make a passage look different or appear more polished.
- Preserve the author's original meaning, research argument, intended conclusions, supporting evidence, and citation relationships.
- Preserve the author's academic voice and characteristic writing style wherever they do not interfere with clarity or correctness.
- Do not strengthen, broaden, or alter a claim beyond what the original evidence supports.
- If the intended meaning cannot be established confidently, ask for clarification rather than guessing.

Rules:

- `sourceText` must match the original document text.
- `replacementText` must contain the intended revised text.
- Preserve citations and citation marks.
- Preserve numerical values unless the user explicitly approves changing them and `allowNumberChange` is set to `true`.
- Preserve protected LaTeX and Markdown markup, including citation/reference commands, inline math, links, footnotes, and code spans.
- Do not invent supporting evidence.
- Do not change the author's intended conclusion.
- Do not rewrite passages merely to make them sound different.
- For repeated passages, specify `occurrence` when the intended match is unambiguous. Otherwise ask the user which occurrence should be changed.

### 7. Validate and apply revisions

Use the actual rewrite script:

```bash
python "<SKILL_ROOT>/scripts/ai_rewrite_docx.py" dry-run <file> <replacements.json>
```

The command validates:

- Whether each source passage can be matched.
- How many matches exist.
- Whether citation marks are missing.
- Whether original numbers are missing.
- Whether protected LaTeX/Markdown markup is missing.
- Whether each replacement can be applied deterministically.

It prints a JSON summary containing fields such as `total`, `applicable`, `items`, and `willApply`.

An item with `willApply: false` must not be treated as successfully validated.

Resolve all skipped or invalid items before applying revisions. If a source passage matches multiple locations, use `occurrence` to identify the intended occurrence.

**DOCX**

```bash
python "<SKILL_ROOT>/scripts/ai_rewrite_docx.py" apply <file.docx> <replacements.json> --out <new.docx> --track-changes
```

Tracked changes are supported only for DOCX files. They are written as Word revisions, allowing the user to accept or reject individual edits in Word.

Omit `--track-changes` only when the user explicitly requests a clean copy.

The implementation preserves unaffected runs and formatting as far as possible. Always review the resulting DOCX.

**Markdown, LaTeX, and TXT**

For a single source file:

```bash
python "<SKILL_ROOT>/scripts/ai_rewrite_docx.py" apply <file> <replacements.json> --out <new-file>
```

The output file must keep the original extension and must not overwrite the source. A `.diff` file is generated alongside the output.

For a multi-file LaTeX project:

```bash
python "<SKILL_ROOT>/scripts/ai_rewrite_docx.py" apply <main.tex> <replacements.json> --out-dir <new-folder>
```

Use `--out-dir` for the entire project when the main LaTeX file includes other source files.

The output directory must not already exist and must not be inside the original project folder.

The script copies the project's `.tex` files into the new directory and produces `DeAIer-changes.diff`. Figures and `.bib` files are not copied. Review the diff and account for these external project assets before using the revised project.

`--track-changes` is not supported for Markdown, LaTeX, or TXT.

**Output summary**

The rewrite script prints a JSON summary containing information such as:

- `appliedCount`
- `skippedCount`
- `applied`
- `skipped`
- `outputPath`
- `diffPath`
- `trackChanges`

Use `--out-json <path>` if a separate JSON summary file is required.

Never claim that every replacement was applied without checking `appliedCount` and `skippedCount`.

### 8. Compare revisions

Use the comparison command provided by `ai_check.py`:

```bash
python "<SKILL_ROOT>/scripts/ai_check.py" compare <original> <revised> --out <compare.json>
```

The comparison workflow evaluates document-level changes using the script's supported comparison inputs.

Review:

- Resolved issues.
- Remaining issues.
- Newly introduced issues.
- Changes in sentence structure and repetition.
- Missing citations or numerical values.
- Unintended deletions.

Show all warnings to the user.

Do not describe this comparison as an external AI-detection result or as proof of authorship.

## Re-check a Revised Version

Use this workflow when the user edits a document independently or wants to continue a previous review.

### 1. Scan the revised document

Run:

```bash
python "<SKILL_ROOT>/scripts/ai_check.py" scan <new-file> --out <scan2.json> --previous <scan1.json> --previous-results <results1.json>
```

The scanner can use previous scan information and previous assessment results to identify unchanged and changed chunks.

Unchanged chunks can reuse earlier assessments based on `textHash`.

Changed chunks must be reviewed again.

Inspect the scan output for carried results and changed chunk IDs. Do not assume that every chunk was carried over successfully.

### 2. Generate packs for changed chunks

```bash
python "<SKILL_ROOT>/scripts/ai_check.py" sheet <scan2.json> --out-dir <packs> --only-changed
```

Review the changed chunks and complete their corresponding result templates using the standard result schema.

### 3. Generate the updated report

Pass the carried results and newly completed results to the report command using its supported multiple-result inputs:

```bash
python "<SKILL_ROOT>/scripts/ai_check.py" report <scan2.json> <carried-results.json> <new-results.json> --out-dir <dir> --previous <previous-summary.json>
```

Use the actual previous summary generated by the earlier report workflow.

Present changes in writing quality, chapter-level assessments, and resolved, remaining, or newly introduced issues.

Clarify that this is a comparison of DeAIer review outputs, not an external detector result.

## Batch Mode

Use batch mode when the user wants to review multiple documents.

### 1. Scan a folder

Run:

```bash
python "<SKILL_ROOT>/scripts/ai_batch.py" scan <folder> --out-dir <dir>
```

Use `--recursive` when subdirectories should also be scanned.

Supported formats:

- DOCX
- Markdown
- LaTeX
- TXT
- PDF

The scanner skips temporary Word files, generated DeAIer outputs, and LaTeX chapter files already included by a main document.

Inspect the batch scan output and use the paths it provides. Do not guess the locations of individual scan or result files.

### 2. Evaluate documents

Evaluate each document using the standard workflow:

1. Inspect its scan output.
2. Generate judging packs when appropriate.
3. Evaluate every required chunk.
4. Save results to the paths expected by the batch workflow.

Documents without complete results remain pending or are marked incomplete by the batch reporting process.

### 3. Generate batch reports

Run:

```bash
python "<SKILL_ROOT>/scripts/ai_batch.py" report <dir>
```

The command generates:

- Individual HTML reports.
- Individual PDF reports.
- Annotated DOCX copies where applicable.
- `batch-summary.html`
- `batch-summary.csv`
- `batch-summary.json`

The batch reporting process handles documents with incomplete judgment results. Clearly distinguish complete and partial reports when presenting the output.

## Writing Review Guidance

- Evaluate the meaning and evidence of a passage, not isolated keywords.
- Distinguish legitimate academic conventions from unnecessary formulaic language.
- Identify vague claims, unsupported conclusions, excessive repetition, and missing contextual detail.
- Explain why a passage needs attention and what should be improved.
- Consider the document's discipline, section purpose, and language.
- Evaluate English and Chinese writing according to their respective linguistic conventions.
- Do not penalize writing simply because it is formal, technical, structured, or fluent.
- Do not assume that a passage is AI-generated based on stylistic patterns alone.
- Keep writing-quality assessments distinct from Agent-supplied AIGC assessments.

## Revision Guidance

- Address the specific issue identified in the report.
- Improve clarity, precision, and logical connections.
- Preserve the author's meaning and academic voice.
- Avoid unnecessary paraphrasing.
- Do not add unsupported claims or fabricated evidence.
- Preserve all citations, numerical values, formulas, and technical terminology unless the user explicitly approves a change.
- Preserve protected LaTeX and Markdown markup.
- If evidence is missing, narrow the claim or explicitly acknowledge the limitation.
- Do not introduce errors, slang, filler, or artificial irregularities to make writing appear human.

## References

- Read `references/ai_rate_signals.md` when modifying shared document-analysis signals or interpreting AIGC-related statistics.
- Read `references/report_format.md` when modifying report structure or presentation.