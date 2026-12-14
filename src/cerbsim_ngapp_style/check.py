"""Report literal style values in an app: python -m cerbsim_ngapp_style.check <path>"""
import pathlib
import re
import sys

RULES = [
    ("colour", re.compile(r"""["'(:\s]#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?\b""")),
    ("font size", re.compile(r"""font[_-]size\s*[=:]\s*["']?[\d.]+(px|rem|em)""")),
    ("radius", re.compile(r"""border[_-]radius\s*[=:]\s*["']?[\d.]+px""")),
    ("uppercase", re.compile(r"""text[_-]transform\s*[=:]\s*["']?uppercase""")),
    ("letter spacing", re.compile(r"""letter[_-]spacing\s*[=:]""")),
    ("font family", re.compile(r"""font[_-]family\s*[=:]\s*["'](?!var\()""")),
]


def check(path):
    found = []
    for f in sorted(pathlib.Path(path).rglob("*.py")):
        for n, line in enumerate(f.read_text(errors="replace").split("\n"), 1):
            if "style: ok" in line:
                continue
            for kind, pat in RULES:
                if pat.search(line):
                    found.append((f, n, kind, line.strip()))
    return found


if __name__ == "__main__":
    found = check(sys.argv[1] if len(sys.argv) > 1 else ".")
    for f, n, kind, line in found:
        print(f"{f}:{n}: {kind}: {line[:110]}")
    print(f"{len(found)} literal style values (guidelines of STYLE.md, mark intended lines with '# style: ok')")
