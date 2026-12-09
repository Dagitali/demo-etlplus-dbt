"""
Check Markdown heading capitalization without touching code examples.
"""

import re
import subprocess
from pathlib import Path

from markdown_it import MarkdownIt

MINOR = {
    'a',
    'an',
    'and',
    'as',
    'at',
    'but',
    'by',
    'for',
    'from',
    'in',
    'nor',
    'of',
    'on',
    'or',
    'per',
    'the',
    'to',
    'via',
    'vs',
    'with',
}
BRANDS = {'dbt', 'ETLPlus', 'GitHub', 'GitFlow', 'NumPy', 'DuckDB'}


def heading_errors(text: str) -> list[int]:
    """
    Locate headings that violate the repository Title Case convention.

    Parameters
    ----------
    text : str
        CommonMark text, with optional bounded key-value YAML frontmatter.

    Returns
    -------
    list[int]
        One-based invalid heading lines; inline code and product names are
        exempt.
    """
    lines = text.splitlines(keepends=True)
    # Only skip a bounded, key-value metadata header; an opening horizontal
    # rule or unterminated header must not hide the rest of the document.
    if lines and lines[0].strip() == '---':
        closing = next(
            (i for i in range(1, len(lines)) if lines[i].strip() in ('---', '...')),
            None,
        )
        if closing is not None and any(
            re.match(r'^[A-Za-z_][\w-]*\s*:', line) for line in lines[1:closing]
        ):
            text = '\n' * (closing + 1) + ''.join(lines[closing + 1 :])
    tokens = MarkdownIt('commonmark').parse(text)
    errors = []
    for index, token in enumerate(tokens):
        if token.type != 'heading_open' or token.map is None:
            continue
        inline = tokens[index + 1]
        # Keep code as a position placeholder, without inspecting identifiers.
        # Link destinations never become text tokens, unlike regex extraction.
        visible = ''.join(
            '0'
            if child.type == 'code_inline'
            else child.content
            if child.type in ('text', 'image')
            else ''
            for child in (inline.children or [])
        )
        words = re.findall(r'[A-Za-z0-9]+', visible)
        for position, word in enumerate(words):
            if word.isdigit() or word in BRANDS or word.isupper():
                continue
            if word in MINOR and position not in (0, len(words) - 1):
                continue
            if not word[0].isupper():
                errors.append(token.map[0] + 1)
                break
    return errors


def main() -> None:
    """
    Check all tracked Markdown and fail on heading capitalization drift.

    Raises
    ------
    SystemExit
        If any heading is not Title Case.
    subprocess.CalledProcessError
        If tracked files cannot be enumerated.
    OSError
        If a Markdown file cannot be read.
    """
    root = Path(__file__).resolve().parents[2]
    files = subprocess.check_output(
        ['git', 'ls-files', '*.md'], cwd=root, text=True
    ).splitlines()
    failures = [
        f'{name}:{line}: heading must use Title Case'
        for name in files
        for line in heading_errors((root / name).read_text())
    ]
    if failures:
        raise SystemExit('\n'.join(failures))
    print('PASS: tracked Markdown headings use Title Case')


if __name__ == '__main__':
    main()
