"""
Check Markdown heading capitalization without touching code examples.
"""

import re
import subprocess
from pathlib import Path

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
        Markdown with ATX or Setext headings and optional fenced examples.

    Returns
    -------
    list[int]
        One-based invalid heading lines; inline code and product names are
        exempt.
    """
    lines = text.splitlines()
    errors = []
    fence = ''
    frontmatter = bool(lines and lines[0].strip() == '---')
    for index, line in enumerate(lines):
        if frontmatter:
            if index and line.strip() == '---':
                frontmatter = False
            continue
        marker = re.match(r'^\s{0,3}(`{3,}|~{3,})', line)
        if marker:
            token = marker.group(1)
            if not fence:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = ''
            continue
        if fence:
            continue
        atx = re.match(r'^\s{0,3}#{1,6}\s+(.+?)(?:\s+#+)?$', line)
        setext = index + 1 < len(lines) and bool(
            re.fullmatch(r'\s{0,3}(?:=+|-+)\s*', lines[index + 1])
        )
        if not atx and not (setext and line.strip()):
            continue
        heading = atx.group(1) if atx else line
        heading = re.sub(r'`+[^`]*`+', '', heading)
        words = re.findall(r'[A-Za-z0-9]+', heading)
        for position, word in enumerate(words):
            if word.isdigit() or word in BRANDS or word.isupper():
                continue
            if word in MINOR and position not in (0, len(words) - 1):
                continue
            if not word[0].isupper():
                errors.append(index + 1)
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
