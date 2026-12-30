#!/usr/bin/env python3
"""Deterministic readability linter for agent-generated Markdown docs.

Checks generated reference notes and reports for common readability regressions:
- raw-sha: 40-char git SHAs or repo@sha references in body prose
- audit-tag: agent verification labels like (Fact), (Unknown), (Inferred)
- table-cell-length: Markdown table cells over 25 words
- stacked-parentheticals: more than one parenthetical in a single prose sentence
- missing-mermaid: multi-hop arrow chains or long architecture docs without a Mermaid diagram

YAML frontmatter, fenced code blocks, <details> blocks, and ## Provenance sections
are excluded from body checks.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
import sys

MAX_TABLE_CELL_WORDS = 25
MAX_PARENTHETICALS_PER_SENTENCE = 1

RAW_SHA_RE = re.compile(r"(?:@[0-9a-f]{7,40}\b|\b[0-9a-f]{40}\b)")
AUDIT_TAG_RE = re.compile(r"\((?:Fact|Unknown|Inferred|Verified|Unverified)\)")
MULTI_HOP_RE = re.compile(r"(?:->|→).*(?:->|→)")
MD_LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
PAREN_GROUP_RE = re.compile(r"\([^()]*\)")
PROVENANCE_HEADING_RE = re.compile(r"^#{1,6}\s+Provenance\b", re.IGNORECASE)
HEADING_RE = re.compile(r"^(#{1,6})\s+")
TABLE_SEP_RE = re.compile(r"^\s*\|?(?:\s*:?-+:?\s*\|)+\s*:?-+:?\s*\|?\s*$")


@dataclass
class Issue:
    line: int
    rule: str
    message: str

    def format(self, path: Path) -> str:
        return f"{path}:{self.line}: [{self.rule}] {self.message}"


def strip_markdown_links(text: str) -> str:
    return MD_LINK_RE.sub(r"\1", text)


def lint_markdown(text: str) -> list[Issue]:
    issues: list[Issue] = []
    lines = text.splitlines()

    in_frontmatter = False
    in_code_fence = False
    in_details = False
    provenance_level: int | None = None
    has_mermaid = False
    has_multi_hop = False
    multi_hop_line = 1

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()

        # YAML frontmatter at top of file.
        if idx == 1 and stripped == "---":
            in_frontmatter = True
            continue
        if in_frontmatter:
            if stripped == "---":
                in_frontmatter = False
            continue

        # Fenced code blocks.
        if stripped.startswith("```"):
            if not in_code_fence and stripped.lower().startswith("```mermaid"):
                has_mermaid = True
            in_code_fence = not in_code_fence
            continue
        if in_code_fence:
            continue

        # Collapsed <details> blocks (used for Provenance/audit details).
        if "<details" in stripped.lower():
            in_details = True
            continue
        if in_details:
            if "</details>" in stripped.lower():
                in_details = False
            continue

        # ## Provenance section at bottom of doc.
        heading_match = HEADING_RE.match(stripped)
        if heading_match:
            level = len(heading_match.group(1))
            if PROVENANCE_HEADING_RE.match(stripped):
                provenance_level = level
                continue
            if provenance_level is not None and level <= provenance_level:
                provenance_level = None
        if provenance_level is not None:
            continue

        if not stripped:
            continue

        # 1. Raw git SHAs outside Markdown URLs.
        visible_text = strip_markdown_links(line)
        if RAW_SHA_RE.search(visible_text):
            issues.append(
                Issue(
                    idx,
                    "raw-sha",
                    "Raw git SHA in body prose; link a PR/branch or move SHAs to frontmatter or Provenance.",
                )
            )

        # 2. Agent audit labels in body prose.
        if AUDIT_TAG_RE.search(visible_text):
            issues.append(
                Issue(
                    idx,
                    "audit-tag",
                    "Agent verification tag like (Fact)/(Unknown) in body prose; state facts plainly or hedge inferences.",
                )
            )

        # 3. Multi-hop flow chains in prose (track for Mermaid check).
        if MULTI_HOP_RE.search(visible_text) and not has_multi_hop:
            has_multi_hop = True
            multi_hop_line = idx

        # 4. Bloated Markdown table cells.
        if stripped.startswith("|") and stripped.endswith("|"):
            if TABLE_SEP_RE.match(stripped):
                continue
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            for col_idx, cell in enumerate(cells, start=1):
                plain_cell = strip_markdown_links(cell)
                words = plain_cell.split()
                if len(words) > MAX_TABLE_CELL_WORDS:
                    issues.append(
                        Issue(
                            idx,
                            "table-cell-length",
                            f"Table column {col_idx} has {len(words)} words (max {MAX_TABLE_CELL_WORDS}); move details into bullets.",
                        )
                    )
            continue

        # 5. Stacked parentheticals in a single prose sentence.
        if heading_match:
            continue
        prose = INLINE_CODE_RE.sub("", visible_text)
        sentences = re.split(r"(?<=[.!?])\s+", prose)
        for sentence in sentences:
            parens = PAREN_GROUP_RE.findall(sentence)
            if len(parens) > MAX_PARENTHETICALS_PER_SENTENCE:
                issues.append(
                    Issue(
                        idx,
                        "stacked-parentheticals",
                        f"Sentence has {len(parens)} parentheticals (max {MAX_PARENTHETICALS_PER_SENTENCE}); split or use bullets.",
                    )
                )

    if has_multi_hop and not has_mermaid:
        issues.append(
            Issue(
                multi_hop_line,
                "missing-mermaid",
                "Multi-hop flow described in prose without a Mermaid diagram; add a flowchart after the summary.",
            )
        )

    return issues


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: doc_lint.py <markdown-file> [...]", file=sys.stderr)
        return 2

    total_issues = 0
    for arg in argv[1:]:
        path = Path(arg)
        if not path.is_file():
            print(f"{path}: file not found", file=sys.stderr)
            return 2
        issues = lint_markdown(path.read_text(encoding="utf-8"))
        for issue in issues:
            print(issue.format(path))
        total_issues += len(issues)

    if total_issues == 0:
        print("doc_lint: OK (0 issues)")
        return 0
    print(f"doc_lint: {total_issues} issue(s) found")
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
