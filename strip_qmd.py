"""Print the prose of a .qmd file, without the YAML header, shortcodes or math.

Meant for word counts of the actual writing:

    python strip_qmd.py second-post.qmd | wc -w
"""

import re
import sys

YAML_HEADER = re.compile(r"\A---\n.*?\n---[ \t]*\n", re.DOTALL)
SHORTCODE = re.compile(r"\{\{<.*?>\}\}", re.DOTALL)
DISPLAY_MATH = re.compile(r"\$\$.*?\$\$", re.DOTALL)
# Pandoc's rule: no space after the opening $, none before the closing $,
# and the closing $ not followed by a digit.
INLINE_MATH = re.compile(r"(?<![\\$])\$(?![\s$])(?:\\.|[^$\\])*?(?<!\s)\$(?!\d)", re.DOTALL)
ENVIRONMENT = re.compile(r"\\begin\{(\w+\*?)\}.*?\\end\{\1\}", re.DOTALL)
LATEX_COMMAND = re.compile(r"^\\\w+.*$", re.MULTILINE)
LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")


def strip(text: str) -> str:
    text = YAML_HEADER.sub("", text)
    text = SHORTCODE.sub("", text)
    text = DISPLAY_MATH.sub("", text)
    text = ENVIRONMENT.sub("", text)
    text = INLINE_MATH.sub("", text)
    text = LATEX_COMMAND.sub("", text)
    text = LINK.sub(r"\1", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("usage: python strip_qmd.py FILE.qmd")
    with open(sys.argv[1], encoding="utf-8") as f:
        sys.stdout.write(strip(f.read()))


if __name__ == "__main__":
    main()
