"""Finds what's new in a plugin version. Tablets show it before and after an update.

  python tools/notes.py weather        prints the notes of the version in weather/plugin.zip

GridWork's own plugins: the list under "### <version>" in the "## What's new" part of the plugin's
README. Everybody else: the list ("- ..." lines) in the text of their GitHub release.
It is only ever plain text: links and formatting are taken out, and the tablet checks it again.
"""
import json, re, sys, unicodedata, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_LINES, MAX_LENGTH = 6, 160
BULLET = re.compile(r"[-*+] +(.*)")


def plain(line):
    line = re.sub(r"!?\[([^\[\]]*)\]\([^()]*\)", r"\1", line)  # [text](address) becomes text
    line = re.sub(r" by @[\w-]+(\[bot\])? in https?://\S+$", "", line.strip())  # GitHub's own automatic list
    line = re.sub(r"[*`]", "", line)
    line = "".join(" " if c.isspace() else c for c in line if c.isspace() or unicodedata.category(c)[0] != "C")
    line = " ".join(line.split())
    return line if len(line) <= MAX_LENGTH else line[:MAX_LENGTH - 3].rstrip() + "..."


def bullets(text):
    """The list lines of a text; a line that carries on underneath (indented) stays one line."""
    found = []
    for line in str(text)[:20_000].splitlines():
        start = BULLET.match(line)
        if start:
            found.append(start[1])
        elif found and found[-1] and line.startswith("  ") and line.strip():
            found[-1] += " " + line.strip()
        else:
            found.append("")
    return [p for p in map(plain, found) if p][:MAX_LINES]


def readme_notes(folder, version):
    """The notes of that version from the plugin's README, or an empty list."""
    text = (ROOT / folder / "README.md").read_text(encoding="utf-8")
    part = re.search(r"^## What's new\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not part:
        return []
    one = re.search(rf"^### {re.escape(version)}\s*$(.*?)(?=^### |\Z)", part[1], re.M | re.S)
    return bullets(one[1]) if one else []


if __name__ == "__main__":
    folder = sys.argv[1]
    with zipfile.ZipFile(ROOT / folder / "plugin.zip") as z:
        version = json.loads(z.read("deskdash-plugin.json").decode("utf-8"))["version"]
    lines = readme_notes(folder, version)
    if not lines:
        sys.exit(f"Problem: {folder}/README.md has no What's new for {version}")
    print("What's new:\n" + "\n".join("- " + line for line in lines))
    print("\nInstall it on the tablet in Settings > Plugins.")
