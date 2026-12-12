#!/usr/bin/env python3
"""Check relative links and heading anchors in a tree of Markdown files.

For every *.md file under the directory, check that each relative link or
image target exists, and that each #fragment matches a heading in the target
Markdown file. The script only reads files and needs no network. External
targets (any URI scheme, such as https: or mailto:) and root-relative targets
(/path) are skipped.

Anchors follow GitHub's rules: lower-case the heading text, drop characters
other than letters, digits, spaces, hyphens and underscores, replace each
space with a hyphen, and add -1, -2 and so on to repeated headings. An
explicit <a id="..."> or <a name="..."> also counts as an anchor.

Limits: only ATX headings (# Heading) count, and only inline links
[text](target) and reference definitions [label]: target are read. Fenced
code blocks and inline code are ignored; indented code blocks are not. A
target that contains parentheses, and the outer link of a linked image, are
not read correctly.

Exit status: 0 if every link resolves, 1 if any is broken, 2 on bad usage.
"""

import argparse
import functools
import re
import sys
from pathlib import Path
from urllib.parse import unquote

# A fence closes on a line of at least as many of its characters and nothing
# else; a backtick fence's info string cannot contain a backtick.
FENCE = re.compile(
    r"^ {0,3}(?:(`{3,})[^`\n]*\n.*?^ {0,3}\1`*[ \t]*$|(~{3,})[^\n]*\n.*?^ {0,3}\2~*[ \t]*$)",
    re.M | re.S,
)
INLINE_CODE = re.compile(r"(`+)(?!`).*?(?<!`)\1(?!`)", re.S)
HEADING = re.compile(r"^ {0,3}#{1,6}[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$", re.M)
HTML_ANCHOR = re.compile(r"<a\s[^>]*\b(?:id|name)=[\"']([^\"']+)[\"']", re.I)
INLINE_LINK = re.compile(r"!?\[[^\]]*\]\(\s*(<[^>]*>|[^)\s]+)")
REFERENCE_DEF = re.compile(r"^ {0,3}\[(?!\^)[^\]]+\]:\s*(<[^>]*>|\S+)", re.M)
SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


def read(path):
    return path.read_text(encoding="utf-8", errors="replace")


def blank_out(pattern, text):
    """Replace each match with spaces, keeping newlines so line numbers hold."""
    return pattern.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), text)


def slug(heading):
    """Turn heading text into a GitHub-style anchor."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)  # keep link text
    text = re.sub(r"<[^>]+>", "", text).replace("`", "").lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


@functools.lru_cache(maxsize=None)
def anchors(path):
    """Return the set of anchors defined in a Markdown file."""
    text = blank_out(FENCE, read(path))
    headings, seen = set(), {}
    for match in HEADING.finditer(text):
        base = anchor = slug(match.group(1))
        while anchor in headings:
            seen[base] = seen.get(base, 0) + 1
            anchor = f"{base}-{seen[base]}"
        headings.add(anchor)
    return frozenset(headings | set(HTML_ANCHOR.findall(text)))


def problem(source, target):
    """Return why a relative target is broken, or None if it resolves."""
    file_part, _, fragment = target.partition("#")
    dest = (source.parent / unquote(file_part)).resolve() if file_part else source
    if not dest.exists():
        return "file not found"
    if fragment and dest.suffix.lower() == ".md":
        if unquote(fragment) not in anchors(dest):
            return f"no heading for #{fragment} in {dest.name}"
    return None


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("directory", nargs="?", default="docs", type=Path)
    root = parser.parse_args().directory
    if not root.is_dir():
        parser.error(f"{root} is not a directory")

    files = sorted(root.rglob("*.md"))
    checked = skipped = broken = 0
    for source in files:
        text = blank_out(INLINE_CODE, blank_out(FENCE, read(source)))
        matches = [*INLINE_LINK.finditer(text), *REFERENCE_DEF.finditer(text)]
        for match in sorted(matches, key=lambda m: m.start()):
            target = match.group(1).strip("<>")
            if SCHEME.match(target) or target.startswith("/"):
                skipped += 1
                continue
            checked += 1
            reason = problem(source, target)
            if reason:
                broken += 1
                line = text.count("\n", 0, match.start()) + 1
                print(f"{source}:{line}: broken link '{target}': {reason}")

    print(
        f"{len(files)} files, {checked} links checked, "
        f"{skipped} external or root-relative skipped, {broken} broken."
    )
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
