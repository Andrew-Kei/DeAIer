#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Write a copy of the DOCX with one Word comment (批注) per flagged passage.

The comment sits on the flagged sentences themselves and carries the assistant's
reference value, reason and signals. The document text is not changed: runs are
only split at the start and end of each flagged passage so the comment can cover
that text.

Requires python-docx >= 1.2 (comments support).
"""

from __future__ import annotations

import copy
import shutil
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from ai_check import (  # noqa: E402
    REPORT_MIN_VALUE,
    get_report_rows,
    hits_text,
    iter_body_paragraph_elements,
    paragraph_units,
    percent,
    w_tag,
)
from ai_rewrite_docx import XML_SPACE, locate_spans, run_of  # noqa: E402

COMMENT_AUTHOR = "DeAIer"
COMMENT_INITIALS = "AC"

VERDICT_LABELS = {
    "ai": "高 / ai",
    "suspicious": "疑似 / suspicious",
    "human": "低 / human",
}

DISCLAIMER = (
    "说明：DeAIer 写作质量自查的参考意见，"
    "不是知网、维普、Turnitin 等平台的检测结果。"
)


def _content_children(run: Any) -> list[Any]:
    return [child for child in run if child.tag != w_tag("rPr")]


def split_before_unit(paragraph: Any, index: int) -> None:
    """Make the character at index the first character of its run."""
    from docx.oxml import OxmlElement  # type: ignore

    units = paragraph_units(paragraph)

    if index <= 0 or index >= len(units):
        return

    _char, element, offset = units[index]
    run = run_of(element)

    if run is None:
        return

    children = _content_children(run)

    # Do not attempt to split elements nested inside unsupported wrappers.
    if element not in children:
        return

    position = children.index(element)

    if element.tag == w_tag("t") and offset > 0:
        text = element.text or ""

        element.text = text[:offset]
        element.set(XML_SPACE, "preserve")

        tail = OxmlElement("w:t")
        tail.text = text[offset:]
        tail.set(XML_SPACE, "preserve")

        moving = [tail, *children[position + 1 :]]

    elif position == 0:
        return

    else:
        moving = children[position:]

    new_run = OxmlElement("w:r")

    rpr = run.find(w_tag("rPr"))
    if rpr is not None:
        new_run.append(copy.deepcopy(rpr))

    for child in moving:
        new_run.append(child)

    run.addnext(new_run)


def _locate(
    paragraphs: list[Any],
    text: str,
    start_paragraph: int,
    start_offset: int = 0,
) -> tuple[int, int, int] | None:
    """Find the first match at or after a document position.

    Search is strictly forward. This prevents a missing passage from wrapping
    around to an earlier paragraph and receiving a comment at the wrong place.
    """
    if not text:
        return None

    for index in range(start_paragraph, len(paragraphs)):
        units = paragraph_units(paragraphs[index])
        spans = locate_spans(units, text)

        minimum = start_offset if index == start_paragraph else 0

        for start, end in spans:
            if start >= minimum:
                return index, start, end

    return None


def comment_lines(
    result: Any,
    first: bool,
    hits: list[str] | None = None,
) -> list[str]:
    lines = [
        f"DeAIer 参考值 {percent(result.aigcValue)}"
        f"（{VERDICT_LABELS.get(result.verdict, result.verdict)}）"
    ]

    reason = (result.reason or "").strip()
    if reason:
        lines.append(f"原因：{reason}")

    signals = [
        signal.strip()
        for signal in (result.signals or [])
        if signal and signal.strip()
    ]
    if signals:
        lines.append(f"信号：{'、'.join(signals)}")

    if hits:
        lines.append(hits_text(hits[:3]))

    if first:
        lines.append(DISCLAIMER)

    return lines


def annotate_docx(
    source: Path,
    scan: dict[str, Any],
    results: list[Any],
    output: Path,
) -> dict[str, Any]:
    try:
        from docx import Document  # type: ignore
        from docx.text.run import Run  # type: ignore
    except Exception as exc:  # pragma: no cover
        raise RuntimeError(
            'python-docx is required: '
            'python -m pip install "python-docx>=1.2"'
        ) from exc

    if source.suffix.lower() != ".docx":
        raise ValueError("annotated copies are only made for .docx sources")

    if output.resolve() == source.resolve():
        raise ValueError(
            "the annotated copy must be a new file; "
            "DeAIer never modifies the original DOCX"
        )

    if output.exists():
        raise FileExistsError(
            f"Output file already exists: {output}"
        )

    rows = get_report_rows(scan, results)

    # Combine rows belonging to the same chunk into one comment.
    groups: list[dict[str, Any]] = []

    for row in rows:
        chunk_id = str(row["chunk"].get("chunkId") or "")
        hits = row.get("hits") or []

        if groups and groups[-1]["chunkId"] == chunk_id:
            groups[-1]["fragments"].append(row["text"])
            groups[-1]["hits"] += [
                hit
                for hit in hits
                if hit not in groups[-1]["hits"]
            ]
        else:
            groups.append(
                {
                    "chunkId": chunk_id,
                    "result": row["result"],
                    "fragments": [row["text"]],
                    "hits": list(hits),
                }
            )

    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output)

    document = Document(str(output))

    if not hasattr(document, "add_comment"):
        output.unlink(missing_ok=True)
        raise RuntimeError(
            'python-docx >= 1.2 is required for Word comments: '
            'python -m pip install -U "python-docx>=1.2"'
        )

    paragraphs = list(
        iter_body_paragraph_elements(document, include_tables=True)
    )

    annotated: list[dict[str, Any]] = []
    unanchored: list[str] = []

    # Current search position, in document paragraph/character coordinates.
    cursor_paragraph = 0
    cursor_offset = 0

    for group in groups:
        fragments = [
            fragment
            for fragment in group["fragments"]
            if isinstance(fragment, str) and fragment
        ]

        if not fragments:
            unanchored.append(group["chunkId"])
            continue

        first = _locate(
            paragraphs,
            fragments[0],
            cursor_paragraph,
            cursor_offset,
        )

        if first is None:
            unanchored.append(group["chunkId"])
            continue

        first_p, start, first_end = first

        if len(fragments) > 1:
            last = _locate(
                paragraphs,
                fragments[-1],
                first_p,
                first_end,
            )
        else:
            last = first

        # If the final fragment cannot be located after the first one,
        # anchor the comment to the first fragment rather than guessing.
        if (
            last is None
            or last[0] < first_p
            or (
                last[0] == first_p
                and last[1] < first_end
            )
        ):
            last = first

        last_p, _last_start, end = last

        if (
            start < 0
            or end <= 0
            or start >= len(paragraph_units(paragraphs[first_p]))
            or end > len(paragraph_units(paragraphs[last_p]))
        ):
            unanchored.append(group["chunkId"])
            continue

        # Split the later boundary first, so the earlier unit index remains valid.
        split_before_unit(paragraphs[last_p], end)
        split_before_unit(paragraphs[first_p], start)

        first_units = paragraph_units(paragraphs[first_p])
        last_units = paragraph_units(paragraphs[last_p])

        if start >= len(first_units) or end - 1 >= len(last_units):
            unanchored.append(group["chunkId"])
            continue

        first_run = run_of(first_units[start][1])
        last_run = run_of(last_units[end - 1][1])

        if first_run is None or last_run is None:
            unanchored.append(group["chunkId"])
            continue

        lines = comment_lines(
            group["result"],
            first=not annotated,
            hits=group["hits"],
        )

        # Avoid passing the same run twice for a single-run comment.
        comment_runs = (
            [Run(first_run, None)]
            if first_run is last_run
            else [Run(first_run, None), Run(last_run, None)]
        )

        comment = document.add_comment(
            comment_runs,
            text=lines[0],
            author=COMMENT_AUTHOR,
            initials=COMMENT_INITIALS,
        )

        for line in lines[1:]:
            comment.add_paragraph(line)

        annotated.append(
            {
                "chunkId": group["chunkId"],
                "aigcValue": group["result"].aigcValue,
                "paragraphIndex": first_p,
            }
        )

        # Advance beyond the current passage to avoid anchoring later
        # repeated text to the same earlier location.
        cursor_paragraph = last_p
        cursor_offset = end

    document.save(str(output))

    return {
        "annotatedPath": str(output.resolve()),
        "commentCount": len(annotated),
        "minValue": REPORT_MIN_VALUE,
        "annotated": annotated,
        "unanchored": unanchored,
        "note": (
            "Each flagged passage carries a Word comment by DeAIer; "
            "the document text itself is unchanged."
        ),
    }
