# DeAIer

<div align="center">

<img src="docs/assets/banner-en.gif" alt="DeAIer — Academic Writing Review and Improvement" width="100%" />

### Make academic writing clearer, more precise, and more natural.

**An academic writing review skill for AI agents.**

Combining established writing analysis approaches with independently designed methods, DeAIer helps AI assistants review academic documents, explain potential writing issues, generate detailed reports, and support user-guided revisions.

</div>

## Features

- **Multi-format support:** Works with DOCX, Markdown, LaTeX, TXT, and PDF documents in both Chinese and English.
- **Academic structure analysis:** Recognizes chapters, sections, and common academic paper structures.
- **Writing issue analysis:** Identifies formulaic, vague, repetitive, or insufficiently supported writing while accounting for academic context and legitimate writing conventions.
- **Explainable assessment:** Combines writing-pattern analysis, contextual evidence, and the active AI agent's judgment to produce interpretable feedback.
- **Detailed reports:** Generates HTML and PDF reports with overall assessments, chapter-level breakdowns, and highlighted passages.
- **User-guided revision:** Supports confirmed rewriting while aiming to preserve original meaning, citations, equations, and document formatting.
- **Revision verification:** Compares document versions and checks revisions for potential issues.
- **Long-document support:** Handles large documents, multi-file LaTeX projects, and batch processing.
- **Agent integration:** Designed for AI agent runtimes capable of executing local scripts.

## Design Philosophy

DeAIer brings together ideas and techniques from existing writing analysis approaches while developing its own analysis methods and review workflow.

Rather than relying on a single score or detection method, it combines deterministic text analysis, document structure, contextual evidence, and AI-assisted judgment to help users understand and improve their writing.

## Safety Notes and Limitations

- Assessments and scores are indicative references, not definitive judgments of writing quality or authorship.
- DeAIer does not replace or replicate established plagiarism or AI-detection systems such as CNKI, VIP, Wanfang, or Turnitin.
- No detection result or score is guaranteed. Its purpose is writing quality improvement, not bypassing AI detectors or disguising content authorship.
- Revisions should preserve the original meaning, factual accuracy, technical terminology, formulas, numerical values, citations, and conclusions.
- Missing evidence must never be fabricated. DeAIer should not invent experiments, results, examples, or references to strengthen an argument.
- Users should review all suggested changes before accepting them.

## License

MIT