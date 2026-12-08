"""Source-only function inventory and independently parsed reference-patch gold."""

from __future__ import annotations

import ast
import re
from pathlib import Path


def source_paths(root: Path):
    excluded = {"test", "tests", "testing", "doc", "docs", "__pycache__"}
    return sorted(
        p
        for p in root.rglob("*.py")
        if not any(
            x in excluded or x.startswith(".") for x in p.relative_to(root).parts
        )
        and not p.name.startswith("test_")
        and not p.name.endswith("_test.py")
        and p.name != "conftest.py"
    )


def functions(text, path):
    tree = ast.parse(text)
    result = []

    def visit(node, parents):
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                qualname = ".".join(parents + [child.name])
                if not isinstance(child, ast.ClassDef):
                    start = min(
                        [child.lineno] + [d.lineno for d in child.decorator_list]
                    )
                    result.append(
                        {
                            "id": f"{path}::{qualname}",
                            "path": path,
                            "qualname": qualname,
                            "start": start,
                            "end": child.end_lineno,
                        }
                    )
                visit(child, parents + [child.name])
            else:
                visit(child, parents)

    visit(tree, [])
    return result


def inventory(root):
    result, failures = [], []
    for path in source_paths(root):
        rel = path.relative_to(root).as_posix()
        try:
            # tokenize.open respects Python coding declarations.
            import tokenize

            with tokenize.open(path) as stream:
                text = stream.read()
            for row in functions(text, rel):
                row["body"] = "\n".join(
                    text.splitlines()[row["start"] - 1 : row["end"]]
                )
                result.append(row)
        except (SyntaxError, UnicodeError) as exc:
            failures.append({"path": rel, "error": str(exc)})
    return result, failures


def enclosing(rows, line):
    matches = [r for r in rows if r["start"] <= line <= r["end"]]
    return min(matches, key=lambda r: r["end"] - r["start"])["id"] if matches else None


def patch_gold(root, patch):
    gold, files, new_functions, module_files = set(), set(), set(), set()
    relocations = []
    blocks = re.split(r"^diff --git ", patch, flags=re.M)[1:]
    if not blocks:
        raise ValueError("no git patch blocks")
    for block in blocks:
        lines = block.splitlines()
        old_header = next((s for s in lines if s.startswith("--- ")), None)
        new_header = next((s for s in lines if s.startswith("+++ ")), None)
        if not old_header or not new_header:
            raise ValueError("unsupported binary or rename-only patch")
        old_path = old_header[4:].removeprefix("a/")
        new_path = new_header[4:].removeprefix("b/")
        path = new_path if new_path != "/dev/null" else old_path
        if not path.endswith(".py"):
            continue
        files.add(path)
        source = root / old_path
        if old_path != "/dev/null" and root.resolve() not in source.resolve().parents:
            raise ValueError("patch escaped source root")
        if old_path == "/dev/null":
            before = []
        else:
            import tokenize

            with tokenize.open(source) as stream:
                before = stream.read().splitlines()
        after, old_changed, new_changed = [], [], []
        cursor = 0
        index = 0
        while index < len(lines):
            match = re.match(
                r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", lines[index]
            )
            if not match:
                index += 1
                continue
            old_start, old_count, new_start, new_count = [
                int(v) if v is not None else 1 for v in match.groups()
            ]
            target = old_start - 1 if old_count else old_start
            original_target = target
            fragment = []
            for candidate in lines[index + 1 :]:
                if candidate.startswith("@@ "):
                    break
                if candidate.startswith((" ", "-")):
                    fragment.append(candidate[1:])
                elif not candidate.startswith(("+", "\\ No newline")):
                    break
            if before[target : target + len(fragment)] != fragment:
                # SWE-bench patches can have line offsets relative to base_commit.
                # Require exact, unique context; never fuzzy-match changed text.
                matches = (
                    [
                        i
                        for i in range(cursor, len(before) - len(fragment) + 1)
                        if before[i : i + len(fragment)] == fragment
                    ]
                    if fragment
                    else []
                )
                if len(matches) != 1:
                    raise ValueError(
                        f"patch does not apply uniquely: {path}:{target + 1}"
                    )
                target = matches[0]
                relocations.append(
                    {
                        "path": path,
                        "header_line": original_target + 1,
                        "actual_line": target + 1,
                    }
                )
            if target < cursor:
                raise ValueError("overlapping patch hunks")
            after.extend(before[cursor:target])
            cursor = target
            if (
                len(after)
                != (new_start - 1 if new_count else new_start)
                + target
                - original_target
            ):
                raise ValueError("new hunk offset mismatch")
            seen_old = seen_new = 0
            index += 1
            while index < len(lines) and not lines[index].startswith("@@ "):
                line = lines[index]
                if line.startswith("\\ No newline"):
                    index += 1
                    continue
                if not line or line[0] not in " +-":
                    break
                kind, content = line[0], line[1:]
                if kind in " -":
                    if cursor >= len(before) or before[cursor] != content:
                        raise ValueError(f"patch does not apply: {path}:{cursor + 1}")
                    if kind == "-":
                        old_changed.append(cursor + 1)
                    cursor += 1
                    seen_old += 1
                if kind in " +":
                    after.append(content)
                    if kind == "+":
                        new_changed.append(len(after))
                    seen_new += 1
                index += 1
            if (seen_old, seen_new) != (old_count, new_count):
                raise ValueError("hunk line counts mismatch")
        after.extend(before[cursor:])
        old_rows = functions("\n".join(before), path)
        new_rows = functions("\n".join(after), path)
        old_ids = {r["id"] for r in old_rows}
        for changed, rows in [(old_changed, old_rows), (new_changed, new_rows)]:
            for line in changed:
                identity = enclosing(rows, line)
                if identity is None:
                    module_files.add(path)
                elif identity in old_ids:
                    gold.add(identity)
                else:
                    new_functions.add(identity)
    result = {
        "functions": sorted(gold),
        "files": sorted(files),
        "new_functions": sorted(new_functions),
        "module_files": sorted(module_files),
    }
    if relocations:
        result["exact_context_relocations"] = relocations
    return result


def metrics(gold, submitted):
    if (
        not isinstance(submitted, list)
        or len(submitted) > 5
        or any(not isinstance(s, str) for s in submitted)
    ):
        raise ValueError("submit requires up to five strings")
    if len(set(submitted)) != len(submitted):
        raise ValueError("duplicate submissions")
    wanted = set(gold["functions"])
    hits = [s in wanted for s in submitted]
    return {
        "func_at_1": int(bool(hits and hits[0])) if wanted else None,
        "func_at_5": int(any(hits)) if wanted else None,
        "precision_submitted_at_5": sum(hits) / len(submitted)
        if submitted and wanted
        else (0 if wanted else None),
        "recall_at_5": sum(hits) / len(wanted) if wanted else None,
        "mrr": next((1 / (i + 1) for i, hit in enumerate(hits) if hit), 0)
        if wanted
        else None,
        "file_at_1": int(
            bool(submitted and submitted[0].split("::")[0] in gold["files"])
        ),
    }
