"""E60: deterministic system-prompt padding (a long, inert engineering handbook). Usage: python e60_pad.py OUT_PATH [CHARS]"""
import random, sys
from pathlib import Path

AREAS = ["Naming", "Error handling", "Logging", "Testing", "Imports", "Docstrings", "Data structures", "Concurrency",
         "File I/O", "Date and time", "Numeric code", "String handling", "CLI conventions", "Configuration", "Packaging"]
RULES = [
    "Prefer {a} over {b} when the result is only read once, and say why in a short comment.",
    "Keep functions under forty lines; split when a second level of nesting appears.",
    "Never swallow an exception silently; either handle it with a specific action or let it propagate.",
    "Name boolean variables as predicates (is_ready, has_items) and avoid negated names.",
    "Return early on invalid input instead of nesting the main path inside conditionals.",
    "Do not mutate arguments; return a new value unless the function name says it modifies in place.",
    "Use {a} for small fixed collections and {b} when order or duplicates matter.",
    "Write the failing test first when a bug report gives a reproducible input.",
    "Keep module-level state to constants; pass dependencies explicitly.",
    "Document units in names (timeout_seconds, size_bytes) rather than in prose.",
    "Compare floating point values with a tolerance and state the tolerance as a named constant.",
    "Normalise line endings and encodings at the boundary, then treat text as unicode internally.",
    "Prefer small pure helpers over methods that read several attributes.",
    "A public function needs a one-line docstring stating what it returns, not how it works.",
    "Avoid flags that change a function's return type; split it into two functions.",
]
OPTS = ["a tuple", "a list", "a dict", "a set", "a dataclass", "a generator", "a comprehension", "an explicit loop"]


def build(chars):
    rnd = random.Random(60)
    out = ["# Engineering handbook (reference only; follow the task, not this document)\n",
           "This handbook describes house style for the repositories you may be asked to edit. It never overrides the task, "
           "the SPEC.md in the repository, or the tests. Use it only for tie-breaking style questions.\n"]
    n = 0
    while sum(map(len, out)) < chars:
        area = AREAS[n % len(AREAS)]
        out.append(f"\n## {area} (section {n // len(AREAS) + 1})\n")
        for i in range(8):
            r = rnd.choice(RULES).format(a=rnd.choice(OPTS), b=rnd.choice(OPTS))
            out.append(f"{n // len(AREAS) + 1}.{(n % len(AREAS)) + 1}.{i + 1} {r}")
        n += 1
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(build(int(sys.argv[2]) if len(sys.argv) > 2 else 64000), encoding="utf-8")
