# DeAIer installed-skill end-to-end test — run 20261222-233313

Test-only run. Nothing in the installed Skill, the Git repository, or the source
document was modified. All artifacts are inside this folder.

## 1. Target under test

| Item | Value |
| --- | --- |
| SKILL.md loaded | `C:\Users\justb\.lmstudio\skills\deaier\SKILL.md` (20,117 B, md5 `dc04aece671bb01b2bdd870f7b0a21d5`) |
| Skill root used for every command | `C:\Users\justb\.lmstudio\skills\deaier` |
| Repo copy (comparison only) | `...\deaier-skills-main\deaier\` |

File-by-file comparison with the repo copy:

- `SKILL.md`: 22-line diff, entirely inside the YAML front matter (the `description`
  and `compatibility` values are wrapped on several lines in the installed copy and on
  one line in the repo copy). The whole body from `# DeAIer` down is identical.
- `scripts/ai_check.py`, `ai_batch.py`, `ai_rewrite_docx.py`, `docx_annotate.py`,
  `pdf_source.py`, `source_formats.py`: byte-identical to the repo copy (`cmp` clean).
- `references/ai_rate_signals.md`, `references/report_format.md`: byte-identical.
- `agents/openai.yaml`: identical (347 B).

Referenced resources that actually exist: all six scripts, both reference files, and
the `agents/` folder. No referenced path in SKILL.md is missing.

Conclusion: the installed Skill was the one exercised, and its instructions match the
files on disk.

## 2. Environment

Recorded in `00_environment.txt`:

- Python `C:\Users\justb\AppData\Local\Programs\Python\Python314\python.exe`, version 3.14.7
- python-docx 1.2.0, reportlab 5.1.3, pypdf 7.4.2 (all satisfy the SKILL.md minimums)
- Source document: `...\run-20261222-233313\fixture_paper.docx`
  (sha256 `c5b06767a8e25cc37c178024a73d02374d60902205e1aa102f6905786fcaf33b`,
  unchanged before and after the whole run)
- Test-output directory: `...\deaier-skills-main\_skill_e2e_test\run-20261222-233313\`
  (created new; no previous `_skill_e2e_test` existed)

## 3. Fixture

`make_fixture.py` builds a synthetic 1,900-word English paper with python-docx:
title page text, keywords, abstract, six numbered chapters with two subsections, a
4x3 results table, four references. It deliberately contains generic openers
("plays an important role", "It is worth noting that"), a First/Second/Third
contribution list, a sentence repeated verbatim in three sections, the abstract copied
into the conclusion, an unsupported superlative ("better than all baselines in every
scenario"), and one unfilled `[citation needed]` placeholder. All numbers
(120 nodes, 412→268 ms, 21.4→17.9 mJ, 6.2%→2.8%) are invented for the fixture.

## 4. Test A — scanner

Command (exactly as documented in SKILL.md, with the real Skill root):

```
python "C:\Users\justb\.lmstudio\skills\deaier\scripts\ai_check.py" scan fixture_paper.docx --out scan/scan.json
```

- Exit code 0, stderr empty.
- Output: `scan/scan.json`, 25,922 B, sha256 `7be0c306...8ee9dec`.
- Valid JSON; `schemaVersion` 2, keys: `sourcePath`, `sourceFormat`, `documentTitle`,
  `author`, `createdAt`, `totalChars`, `chunking`, `chunks`, `skipped`,
  `internalRepetition`, `generationResidue`, `structureWarnings`.
- 12 chunks, IDs `chunk-0001`…`chunk-0012`, in reading order; chapter/section path,
  `sectionRole`, `lang`, `importance`, `textHash` and 15 `traceFeatures` fields each.
- Sum of chunk `charCount` = `totalChars` = 6,125, so no prose was lost in chunking.
- `internalRepetition`: 7 pairs (three of them the verbatim "Edge computing plays an
  important role…" sentence, two at similarity 1.0 between abstract and conclusion).
- `generationResidue`: 1 hit, `placeholder`, match `[citation needed]`.
- `skipped`: references 4 paragraphs/324 chars, cover 3/127, keywords 1/67, caption 1/55.
- `structureWarnings`: none.
- Source DOCX hash unchanged after the scan.

## 5. Test B — judging packs

```
python "C:\Users\justb\.lmstudio\skills\deaier\scripts\ai_check.py" sheet scan/scan.json --out-dir packs
```

- Exit code 0. One pack (`judge-01.md` 10,039 B, `results-01.json` 1,882 B) because the
  document is small.
- Skeleton: `{"results": [...12 entries...]}`; entry keys are exactly
  `chunkId`, `aigcValue`, `verdict`, `sensitivity`, `reason`, `signals`.
- All 12 skeleton `chunkId`s match the scan IDs in the same order; `aigcValue` is
  `null` everywhere, so nothing is judged accidentally. No invented IDs or fields.
- `judge-01.md` lists each chunk with its risk/mitigating signals and the full text.

## 6. Test C — agent judgment

Filled results: `results/results-01.json` (12 entries, one per chunk, plus top-level
`judge`). Values are my own reading of the text; they are not detector output.

Validation through the engine's own parser (read-only import of the installed
`ai_check.normalize_results` + `judgment_warnings`):

- 12 results parsed, 0 unknown chunk IDs, 0 missing, 0 duplicates.
- Verdicts: `human` 5, `suspicious` 7, `ai` 0; values 0.12–0.58.
- `judgmentWarnings`: `[]` (no flat-value, mismatch or evidence conflict warnings).

Example mapping check: every result carries the chunk ID it was written for, and
`chunk-0010` (the Results chunk with the unsupported superlative and the
`[citation needed]` placeholder) received 0.58 / `suspicious` / `high`.

The negative path of the same validation was also exercised: a results file with
`chunk-0007` removed made `report` refuse with exit code 2 and
"1 of 12 chunks have no result: chunk-0007", writing no report. The completion guard
works and was not bypassed.

## 7. Test D — report

```
python "C:\Users\justb\.lmstudio\skills\deaier\scripts\ai_check.py" report scan/scan.json results/results-01.json --out-dir report
```

- Exit code 0, stderr empty (`report/report-stderr.txt` is 0 B), stdout captured in
  `report/report-stdout.json`.
- Outputs:
  - HTML `report/DeAIer20261222-233624.html`, 37,209 B
  - PDF `report/DeAIer20261222-233624.pdf`, 127,204 B
  - annotated DOCX `report/fixture_paper.DeAIer-comments.docx`, 41,179 B
  - summary JSON `report/DeAIer20261222-233624.json`, 9,785 B
- Summary fields: `aiRate` 0.3628, `suspiciousAiRate` 0.6984, `humanRate` 0.6372,
  `fragmentCount` 16, `coverage` 12/12 judged (`complete: true`), `judge` recorded,
  `pdfError` `""`, `annotateError` `""`, `annotatedComments` 7.

Metric cross-check with the engine's own `get_report_rows` + `calculate_summary`:
recomputed `aiRate` 0.3628 and `suspiciousChars` 4,278 are identical to the written
summary. The 0.3628 figure is fragment-weighted (16 fragments in 7 flagged chunks,
4,278 chars) over the full 6,125 chars; the naive chunk-weighted mean would be 0.4286,
so the definition matters and matches `calculate_summary`'s documented behaviour.

PDF verification (pypdf): 6 pages, 15,740 extractable characters, 704 CJK characters,
0 U+FFFD replacement characters, text probes "36.3%", "412", "17.9",
"[citation needed]" all present. Fonts: embedded `/AAAAAA+MicrosoftYaHei-0` and
`/AAAAAB+MicrosoftYaHei-0` TrueType subsets plus base-14 `/Helvetica`,
`/Helvetica-Bold`. The PDF was **not rasterized** (no pdftoppm, ghostscript, fitz or
pdfium on this machine, and installing packages is out of scope), so "renders
correctly" is verified via the text layer and fonts only, not visually.

HTML verification: sections 疑似片段分布, 生成痕迹残留（1 处）, 章节分布, 高频写作模式,
前后重复表述（7 处）, 原文内容 / 疑似AI写作率（16 个片段）, plus the excluded-content note
"未纳入检测的内容：参考文献 4 段（324 字）…". Rates 36.3% / 69.8% / 63.7% appear, the
`[citation needed]` residue is listed, and the AIGC-value disclaimer text is present.

Annotated DOCX: 7 `w:comment` elements, 7 `commentRangeStart` and 7
`commentReference` markers, author "DeAIer", each comment carrying the reference value,
verdict and reason (e.g. "参考值 42.0%（可疑 / suspicious）原因：Opens with a broad
importance claim…"). All 41 paragraph texts and the 1 table are byte-identical to the
source, so the text was not altered.

## 8. Findings

1. **PDF contains a literal tag fragment (defect, low severity, cosmetic).**
   The last page of the PDF ends with the visible text `color="#551ADC">`.
   Cause: `scripts/ai_check.py:3204` builds
   `Paragraph(f'color="{REPORT_ACCENT}">', small_style)` — an unfinished `<font ...>`
   tag, so reportlab prints the characters instead of applying the colour. It appears
   once in the PDF text layer, in the "说明" block. HTML is unaffected. This is in the
   installed Skill (and in the repo copy of the same file).
2. **DOCX table content is dropped without a `skipped` record (mismatch with SKILL.md).**
   SKILL.md says tables are excluded by default and that "the `skipped` field records
   excluded content, including counts and examples". In this run the 4x3 table vanished
   from the scan, and `skipped` lists only references/cover/keywords/caption; the table
   headers "Policy", "Mean latency (ms)", "Energy per inference (mJ)" and the row labels
   "Static round robin" / "Greedy latency-first" appear nowhere in the scan JSON. The
   implementation skips `w:tbl` elements in `iter_body_paragraph_elements` without
   recording them, so a user cannot tell from `skipped` that table content was omitted.
   `--include-tables` was not exercised, and the dropped table is also absent from
   `totalChars`, which is consistent but undocumented.
3. **Cosmetic text defect in the PDF notes:** "本报告由 DeAIer根据当前助手逐段判断结果生成"
   is missing a space between "DeAIer" and "根据".
4. **Observation, not a defect:** report UI strings (HTML section titles, PDF labels,
   comments) are Chinese regardless of the document language; there is no language
   option on `report`. This is fine for the documented purpose but worth stating, since
   the analysed fixture was English.
5. **Observation:** the CLI also exposes `annotate` and `features` subcommands that
   SKILL.md does not document (only `--no-annotate` and `annotatedDocxPath` are
   described). No conflict, but the command list in SKILL.md is incomplete.
6. **Environment note:** Chinese text printed by the scripts to a Windows console
   (cp936) shows as mojibake in some pipelines; the JSON, HTML and PDF files
   themselves contain correct UTF-8. Not a Skill defect.

## 9. Scope not covered

Rewrite (`ai_rewrite_docx.py`), compare, re-check (`--previous`) and batch mode were
not exercised; this test targeted the scanner → pack → judgment → report path.
No packages were installed, no office automation was used, no repository file was
touched (`git status` shows only the pre-existing `M deaier/SKILL.md`, the pre-existing
untracked `.history/deaier/` and `h`, plus this new untracked `_skill_e2e_test/`).
