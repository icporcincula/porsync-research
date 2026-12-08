import pytest

from score import functions, metrics, patch_gold


def test_nested_qualified_names():
    rows = functions(
        "class A:\n @decorator\n def method(self):\n  def inner():\n   return 1\n  return inner()\n",
        "a.py",
    )
    assert [(r["id"], r["start"], r["end"]) for r in rows] == [
        ("a.py::A.method", 2, 6),
        ("a.py::A.method.inner", 4, 5),
    ]


def test_added_and_modified_and_module(tmp_path):
    (tmp_path / "a.py").write_text(
        "x = 0\ndef first():\n return 1\ndef second():\n return 2\n"
    )
    patch = """diff --git a/a.py b/a.py
--- a/a.py
+++ b/a.py
@@ -1,5 +1,8 @@
-x = 0
+x = 1
 def first():
- return 1
+ return 3
 def second():
  return 2
+
+def new():
+ return 4
"""
    gold = patch_gold(tmp_path, patch)
    assert gold == {
        "functions": ["a.py::first"],
        "files": ["a.py"],
        "new_functions": ["a.py::new"],
        "module_files": ["a.py"],
    }


def test_added_line_in_function(tmp_path):
    (tmp_path / "a.py").write_text("def f():\n return 1\n")
    patch = "diff --git a/a.py b/a.py\n--- a/a.py\n+++ b/a.py\n@@ -1,2 +1,3 @@\n def f():\n+ x = 2\n  return 1\n"
    assert patch_gold(tmp_path, patch)["functions"] == ["a.py::f"]


def test_bad_context_rejected(tmp_path):
    (tmp_path / "a.py").write_text("def f():\n return 1\n")
    with pytest.raises(ValueError, match="does not apply"):
        patch_gold(
            tmp_path,
            "diff --git a/a.py b/a.py\n--- a/a.py\n+++ b/a.py\n@@ -1,2 +1,2 @@\n def f():\n- return 9\n+ return 2\n",
        )


def test_metrics_multi_gold_and_padding():
    gold = {"functions": ["a.py::a", "a.py::b", "a.py::c"], "files": ["a.py"]}
    row = metrics(gold, ["z::z", "z::x", "z::y", "a.py::a", "z::q"])
    assert row["func_at_5"] == 1 and row["func_at_1"] == 0
    assert row["mrr"] == 0.25 and row["precision_submitted_at_5"] == 0.2
    assert row["recall_at_5"] == pytest.approx(1 / 3)
    assert metrics(gold, [])["func_at_5"] == 0
    with pytest.raises(ValueError):
        metrics(gold, ["a.py::a", "a.py::a"])


def test_module_only_not_function_miss():
    row = metrics({"functions": [], "files": ["a.py"]}, ["a.py::<module>"])
    assert row["func_at_5"] is None and row["file_at_1"] == 1


def test_unique_exact_context_relocation(tmp_path):
    (tmp_path / "a.py").write_text("# header\n\ndef f():\n return 1\n")
    patch = "diff --git a/a.py b/a.py\n--- a/a.py\n+++ b/a.py\n@@ -1,2 +1,2 @@\n def f():\n- return 1\n+ return 2\n"
    gold = patch_gold(tmp_path, patch)
    assert gold["functions"] == ["a.py::f"]
    assert gold["exact_context_relocations"] == [
        {"path": "a.py", "header_line": 1, "actual_line": 3}
    ]
