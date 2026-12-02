"""E62 confirmation pool part A: 8 new_script tasks (4 py, 4 js). Private; no model runs."""
from e62_base import py_task, js_task, pyrun, jsrun

F = "new_script"


def readme(name):
    return {"README.txt": "Implement %s.\n" % name}


# ---- python -------------------------------------------------------------------------------------------------------
py_task("wrapcols", F,
        r'''Write wrapcols.py. Read UTF-8 text from stdin and reflow each input line independently to at most WIDTH characters (default 20, set with `--width N`, N an integer >= 1) by breaking between words. Words are separated by runs of spaces, which collapse to a single space inside output lines. A word longer than WIDTH goes alone on its own line, unbroken. An empty or all-space input line produces one empty output line. Every output line ends with LF; empty input produces empty output, and a missing final newline in the input is not an error. Any other arguments, a non-integer N or N < 1 exit with status 2, a message on stderr and nothing on stdout.''',
        readme("wrapcols.py"),
        {"wrapcols.py": r'''import sys


def fail(msg):
    sys.stderr.write(msg + "\n")
    sys.exit(2)


def wrap(line, width):
    out, cur = [], ""
    for word in line.split():
        if not cur:
            cur = word
        elif len(cur) + 1 + len(word) <= width:
            cur += " " + word
        else:
            out.append(cur)
            cur = word
    out.append(cur)
    return out


def main(argv):
    width = 20
    if argv:
        if len(argv) != 2 or argv[0] != "--width":
            fail("usage: wrapcols.py [--width N]")
        try:
            width = int(argv[1])
        except ValueError:
            fail("width must be an integer")
        if width < 1:
            fail("width must be at least 1")
    data = sys.stdin.read()
    lines = data.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    for line in lines:
        for piece in wrap(line, width):
            sys.stdout.write(piece + "\n")


main(sys.argv[1:])
'''},
        {"wrapcols.py": r'''import sys
import textwrap

width = 20
args = sys.argv[1:]
if args[:1] == ["--width"] and len(args) == 2:
    width = int(args[1])
for line in sys.stdin.read().splitlines():
    sys.stdout.write("\n".join(textwrap.wrap(line, width)) + "\n")
'''},
        pyrun("wrapcols.py", 1) + r'''

def test_width_option():
    assert run(["--width", "10"], "the quick brown fox\n") == (0, "the quick\nbrown fox\n", "")
''',
        pyrun("wrapcols.py", 0) + r'''

def test_default_width_and_collapse():
    assert run([], "aaa bbb ccc ddd eee fff ggg\n") == (0, "aaa bbb ccc ddd eee\nfff ggg\n", "")
    assert run([], "a    b\n")[1] == "a b\n"


def test_long_word_alone():
    assert run(["--width", "5"], "hi extraordinarily ok\n")[1] == "hi\nextraordinarily\nok\n"


def test_blank_lines_and_newlines():
    assert run([], "a\n\nb\n")[1] == "a\n\nb\n"
    assert run([], "   \n")[1] == "\n"
    assert run([], "x")[1] == "x\n"
    assert run([], "") == (0, "", "")


def test_bad_arguments():
    for args in (["--width", "0"], ["--width", "x"], ["--width"], ["--bad"], ["--width", "5", "x"]):
        code, out, err = run(args, "a b\n")
        assert code == 2 and out == "" and err.strip()
''')

py_task("dedupe", F,
        r'''Write dedupe.py. Read LF-separated text from stdin and write each distinct line once, keeping the first occurrence and the original order. With `--ignore-case` as the only argument, lines that differ only in letter case count as duplicates and the first spelling is kept. Without it compare lines exactly (trailing spaces matter). A final newline is preserved: the output ends with LF exactly when the input did, and empty input gives empty output. Any other arguments exit with status 2, a message on stderr and nothing on stdout.''',
        readme("dedupe.py"),
        {"dedupe.py": r'''import sys

args = sys.argv[1:]
if args not in ([], ["--ignore-case"]):
    sys.stderr.write("usage: dedupe.py [--ignore-case]\n")
    sys.exit(2)
data = sys.stdin.read()
if data == "":
    sys.exit(0)
final = data.endswith("\n")
lines = data.split("\n")
if final:
    lines.pop()
seen, out = set(), []
for line in lines:
    key = line.lower() if args else line
    if key not in seen:
        seen.add(key)
        out.append(line)
sys.stdout.write("\n".join(out) + ("\n" if final else ""))
'''},
        {"dedupe.py": r'''import sys

seen = []
for line in sys.stdin.read().split("\n"):
    key = line.lower()
    if line and key not in seen:
        seen.append(key)
        print(line)
'''},
        pyrun("dedupe.py", 1) + r'''

def test_basic():
    assert run([], "b\na\nb\nc\na\n") == (0, "b\na\nc\n", "")
''',
        pyrun("dedupe.py", 0) + r'''

def test_exact_and_case():
    assert run([], "A\na\nA \nA\n")[1] == "A\na\nA \n"
    assert run(["--ignore-case"], "Foo\nfoo\nBAR\nbar\nFOO\n")[1] == "Foo\nBAR\n"


def test_trailing_newline_preserved():
    assert run([], "x\nx") == (0, "x", "")
    assert run([], "x\ny\n")[1] == "x\ny\n"
    assert run([], "\n") == (0, "\n", "")
    assert run([], "") == (0, "", "")


def test_order_kept():
    assert run([], "z\ny\nz\nx\ny\n")[1] == "z\ny\nx\n"


def test_bad_arguments():
    for args in (["--ignore"], ["-i"], ["--ignore-case", "--ignore-case"], ["x"]):
        code, out, err = run(args, "a\n")
        assert code == 2 and out == "" and err.strip()
''')

py_task("tally", F,
        r'''Write tally.py. Each stdin line is `name amount` separated by whitespace, where amount is an integer (it may be negative). Blank or all-whitespace lines are skipped. Print one line `name total` per distinct name, ordered by total descending and then by name ascending (plain string order). A line without exactly two fields, or with a non-integer amount, makes the program exit with status 1 and a message on stderr and print nothing on stdout, even if earlier lines were valid. No arguments are accepted: any argument exits with status 2, a message on stderr and nothing on stdout.''',
        readme("tally.py"),
        {"tally.py": r'''import sys

if len(sys.argv) > 1:
    sys.stderr.write("no arguments accepted\n")
    sys.exit(2)
totals = {}
for number, line in enumerate(sys.stdin.read().split("\n"), 1):
    if not line.strip():
        continue
    parts = line.split()
    try:
        if len(parts) != 2:
            raise ValueError("fields")
        amount = int(parts[1])
    except ValueError:
        sys.stderr.write("line %d: bad record\n" % number)
        sys.exit(1)
    totals[parts[0]] = totals.get(parts[0], 0) + amount
for name, total in sorted(totals.items(), key=lambda kv: (-kv[1], kv[0])):
    sys.stdout.write("%s %d\n" % (name, total))
'''},
        {"tally.py": r'''import sys

totals = {}
for line in sys.stdin.read().split("\n"):
    if not line.strip():
        continue
    parts = line.split()
    totals[parts[0]] = totals.get(parts[0], 0) + int(parts[1])
for name, total in sorted(totals.items(), key=lambda kv: -kv[1]):
    print(name, total)
'''},
        pyrun("tally.py", 1) + r'''

def test_basic():
    assert run([], "bob 5\namy 3\nbob -1\n") == (0, "bob 4\namy 3\n", "")
''',
        pyrun("tally.py", 0) + r'''

def test_ties_and_order():
    assert run([], "zed 2\namy 2\nbob 2\ncat 5\n")[1] == "cat 5\namy 2\nbob 2\nzed 2\n"
    assert run([], "a -1\nb -3\na -1\n")[1] == "a -2\nb -3\n"


def test_blank_lines_and_empty():
    assert run([], "\n  \nx 1\n\n") == (0, "x 1\n", "")
    assert run([], "") == (0, "", "")


def test_malformed_prints_nothing():
    for text in ("x 1\ny\n", "x 1\ny z\n", "x 1\ny 2 3\n", "x 1\ny 1.5\n"):
        code, out, err = run([], text)
        assert code == 1 and out == "" and err.strip()


def test_arguments():
    code, out, err = run(["x"], "a 1\n")
    assert code == 2 and out == "" and err.strip()
''')

py_task("gaps", F,
        r'''Write gaps.py. Read integers from stdin, one per LF-separated line, in any order and with duplicates allowed. A valid line is an optional leading '-' followed by decimal digits and nothing else; empty lines are ignored, but a line containing anything else (spaces, '+', fractions, text) is invalid. Print the integers that are missing between the smallest and the largest value present, as ascending ranges, one per line: `a-b` for a run of two or more missing integers and `a` for a single one, with negative numbers written plainly (so missing -3, -2, -1 prints `-3--1`). Print nothing when nothing is missing or the input has no numbers. An invalid line exits with status 1 and a message on stderr and prints nothing on stdout, even if earlier lines were valid. Any argument exits with status 2, a message on stderr and nothing on stdout.''',
        readme("gaps.py"),
        {"gaps.py": r'''import re
import sys

if len(sys.argv) > 1:
    sys.stderr.write("no arguments accepted\n")
    sys.exit(2)
nums = set()
for line in sys.stdin.read().split("\n"):
    if line == "":
        continue
    if not re.fullmatch(r"-?[0-9]+", line):
        sys.stderr.write("invalid line: %r\n" % (line,))
        sys.exit(1)
    nums.add(int(line))
ordered = sorted(nums)
for a, b in zip(ordered, ordered[1:]):
    if b - a > 1:
        lo, hi = a + 1, b - 1
        sys.stdout.write(("%d\n" % lo) if lo == hi else ("%d-%d\n" % (lo, hi)))
'''},
        {"gaps.py": r'''import sys

nums = sorted(set(int(x) for x in sys.stdin.read().split("\n") if x))
for a, b in zip(nums, nums[1:]):
    for n in range(a + 1, b):
        print(n)
'''},
        pyrun("gaps.py", 1) + r'''

def test_ranges():
    assert run([], "1\n2\n5\n9\n") == (0, "3-4\n6-8\n", "")
''',
        pyrun("gaps.py", 0) + r'''

def test_ranges_and_singles():
    assert run([], "1\n2\n5\n9\n") == (0, "3-4\n6-8\n", "")
    assert run([], "10\n7\n10\n8\n") == (0, "9\n", "")
    assert run([], "-3\n1\n") == (0, "-2-0\n", "")
    assert run([], "-5\n-1") == (0, "-4--2\n", "")


def test_nothing_missing():
    for text in ("", "\n", "5\n", "1\n2\n3\n", "3\n3\n", "2\n1\n"):
        assert run([], text) == (0, "", "")


def test_invalid_lines_print_nothing():
    for text in ("1\nx\n", "1\n 2\n", "1\n2 \n", "1\n+3\n", "1\n2.5\n", "1\n-\n", "1\n0x2\n"):
        code, out, err = run([], text)
        assert code == 1 and out == "" and err.strip()


def test_arguments():
    code, out, err = run(["x"], "1\n3\n")
    assert code == 2 and out == "" and err.strip()
''')

# ---- javascript ---------------------------------------------------------------------------------------------------
js_task("acronym", F,
        r'''Write acronym.js. Read UTF-8 text from stdin, one phrase per LF-separated line, and print one acronym per line (each ending with LF). Split the line into words on runs of whitespace and hyphens. Each word contributes its first ASCII letter or digit, uppercased (digits unchanged), found by skipping any leading characters that are neither, so '(beta)' contributes B; a word with no ASCII letter or digit contributes nothing. The words a, an, and, of, the, to (compared whole and case-insensitively) are skipped unless they are the first word on the line. A line that yields no characters prints an empty line. Empty input prints nothing, and a final newline in the input is not an extra line. Any argument exits with status 2, a message on stderr and nothing on stdout.''',
        readme("acronym.js"),
        {"acronym.js": r'''const fs = require('node:fs');

if (process.argv.length > 2) {
  process.stderr.write('no arguments accepted\n');
  process.exit(2);
}
const STOP = new Set(['a', 'an', 'and', 'of', 'the', 'to']);
const acronym = line => {
  let out = '';
  line.split(/[\s-]+/).filter(w => w !== '').forEach((word, i) => {
    if (i > 0 && STOP.has(word.toLowerCase())) return;
    const m = /[A-Za-z0-9]/.exec(word);
    if (m) out += m[0].toUpperCase();
  });
  return out;
};
const data = fs.readFileSync(0, 'utf8');
const lines = data === '' ? [] : data.split('\n');
if (lines.length && lines[lines.length - 1] === '') lines.pop();
process.stdout.write(lines.map(l => acronym(l) + '\n').join(''));
'''},
        {"acronym.js": r'''const fs = require('node:fs');

const lines = fs.readFileSync(0, 'utf8').split('\n');
if (lines[lines.length - 1] === '') lines.pop();
process.stdout.write(lines.map(l => l.split(/\s+/).filter(Boolean).map(w => w[0].toUpperCase()).join('') + '\n').join(''));
'''},
        jsrun("acronym.js", True) + r'''
test('basic', () => {
  assert.deepEqual(run([], 'Portable Network Graphics\n'), [0, 'PNG\n', '']);
});
''',
        jsrun("acronym.js", False) + r'''
test('rules', () => {
  assert.deepEqual(run([], 'the end of the road\nSelf-contained underwater breathing apparatus\n(beta) test 2nd-gen\n'),
    [0, 'TER\nSCUBA\nBT2G\n', '']);
  assert.deepEqual(run([], 'Rock and roll\n  spaced   out  \nAND\na\n'), [0, 'RR\nSO\nA\nA\n', '']);
  assert.deepEqual(run([], '---\n\n'), [0, '\n\n', '']);
  assert.deepEqual(run([], 'one two'), [0, 'OT\n', '']);
  assert.deepEqual(run([], ''), [0, '', '']);
});
test('arguments', () => {
  const [code, out, err] = run(['x'], 'a b\n');
  assert.equal(code, 2);
  assert.equal(out, '');
  assert.ok(err.length > 0);
});
''')

js_task("columns", F,
        r'''Write columns.js taking exactly one argument: a comma-separated list of 1-based column numbers such as `3,1`. For each stdin line (split on commas; there is no quoting) print the selected fields in the listed order joined by commas, followed by LF. A selected column the line does not have gives an empty field, so an empty input line still prints one field per selected column. Duplicates in the list are allowed. Empty input prints nothing, and a final newline in the input is not an extra line. Each entry must match a positive decimal integer without sign or leading zeros; a missing or extra argument or any bad entry (including an empty entry) exits with status 2, a message on stderr and nothing on stdout.''',
        readme("columns.js"),
        {"columns.js": r'''const fs = require('node:fs');

const args = process.argv.slice(2);
const parts = args.length === 1 ? args[0].split(',') : null;
if (!parts || !parts.every(p => /^[1-9][0-9]*$/.test(p))) {
  process.stderr.write('usage: columns.js 1,2,...\n');
  process.exit(2);
}
const idx = parts.map(Number);
const data = fs.readFileSync(0, 'utf8');
const lines = data === '' ? [] : data.split('\n');
if (lines.length && lines[lines.length - 1] === '') lines.pop();
process.stdout.write(lines.map(l => {
  const f = l.split(',');
  return idx.map(i => f[i - 1] ?? '').join(',') + '\n';
}).join(''));
'''},
        {"columns.js": r'''const fs = require('node:fs');

const idx = process.argv[2].split(',').map(Number);
const lines = fs.readFileSync(0, 'utf8').split('\n');
if (lines[lines.length - 1] === '') lines.pop();
process.stdout.write(lines.map(l => idx.map(i => l.split(',')[i] ?? '').join(',') + '\n').join(''));
'''},
        jsrun("columns.js", True) + r'''
test('basic', () => {
  assert.deepEqual(run(['3,1'], 'a,b,c\nd,e,f\n'), [0, 'c,a\nf,d\n', '']);
});
''',
        jsrun("columns.js", False) + r'''
test('selection', () => {
  assert.deepEqual(run(['2'], 'a,b\nc\n,x\n'), [0, 'b\n\nx\n', '']);
  assert.deepEqual(run(['1,1,3'], 'a,b\n'), [0, 'a,a,\n', '']);
  assert.deepEqual(run(['1,2'], '\n'), [0, ',\n', '']);
  assert.deepEqual(run(['1'], ''), [0, '', '']);
  assert.deepEqual(run(['1'], 'x'), [0, 'x\n', '']);
});
test('bad arguments', () => {
  for (const args of [[], ['0'], ['1,,2'], ['-1'], ['01'], ['1.5'], ['a'], ['1', '2'], ['1,'], ['']]) {
    const [code, out, err] = run(args, 'a,b\n');
    assert.equal(code, 2, JSON.stringify(args));
    assert.equal(out, '');
    assert.ok(err.length > 0);
  }
});
''')

js_task("stats", F,
        r'''Write stats.js. stdin holds one number per LF-separated line (decimal with optional sign and fraction; surrounding whitespace is allowed; blank lines are ignored). Print exactly one line, ending with LF: `count=N min=A max=B mean=M`, where min and max print the way JavaScript prints the number (String(x)) and mean prints with exactly two decimals (toFixed(2)). When there are no numbers print `count=0`. A line that is not a finite number exits with status 1, a message on stderr and nothing on stdout. Any argument exits with status 2, a message on stderr and nothing on stdout.''',
        readme("stats.js"),
        {"stats.js": r'''const fs = require('node:fs');

if (process.argv.length > 2) {
  process.stderr.write('no arguments accepted\n');
  process.exit(2);
}
const nums = [];
for (const raw of fs.readFileSync(0, 'utf8').split('\n')) {
  const t = raw.trim();
  if (t === '') continue;
  const x = Number(t);
  if (!Number.isFinite(x)) {
    process.stderr.write('not a number: ' + t + '\n');
    process.exit(1);
  }
  nums.push(x);
}
if (nums.length === 0) {
  process.stdout.write('count=0\n');
} else {
  const sum = nums.reduce((a, b) => a + b, 0);
  process.stdout.write(`count=${nums.length} min=${Math.min(...nums)} max=${Math.max(...nums)} mean=${(sum / nums.length).toFixed(2)}\n`);
}
'''},
        {"stats.js": r'''const fs = require('node:fs');

const nums = fs.readFileSync(0, 'utf8').split('\n').filter(s => s.trim() !== '').map(Number).sort();
const sum = nums.reduce((a, b) => a + b, 0);
process.stdout.write(`count=${nums.length} min=${nums[0]} max=${nums[nums.length - 1]} mean=${(sum / nums.length).toFixed(2)}\n`);
'''},
        jsrun("stats.js", True) + r'''
test('basic', () => {
  assert.deepEqual(run([], '3\n1\n2\n'), [0, 'count=3 min=1 max=3 mean=2.00\n', '']);
});
''',
        jsrun("stats.js", False) + r'''
test('numbers', () => {
  assert.deepEqual(run([], '9\n10\n2\n'), [0, 'count=3 min=2 max=10 mean=7.00\n', '']);
  assert.deepEqual(run([], ' -1.5 \n\n2.5\n'), [0, 'count=2 min=-1.5 max=2.5 mean=0.50\n', '']);
  assert.deepEqual(run([], '1\n2'), [0, 'count=2 min=1 max=2 mean=1.50\n', '']);
  assert.deepEqual(run([], ''), [0, 'count=0\n', '']);
  assert.deepEqual(run([], '\n  \n'), [0, 'count=0\n', '']);
});
test('invalid input', () => {
  for (const text of ['1\nabc\n', '1\nInfinity\n', '1\n1 2\n']) {
    const [code, out, err] = run([], text);
    assert.equal(code, 1);
    assert.equal(out, '');
    assert.ok(err.length > 0);
  }
});
test('arguments', () => {
  const [code, out, err] = run(['x'], '1\n');
  assert.equal(code, 2);
  assert.equal(out, '');
  assert.ok(err.length > 0);
});
''')

js_task("roman", F,
        r'''Write roman.js. Read stdin, one integer per LF-separated line, and print each as a Roman numeral on its own line (standard subtractive form: 4=IV, 9=IX, 40=XL, 90=XC, 400=CD, 900=CM). A valid line matches ^[1-9][0-9]*$ and is at most 3999: no sign, no leading zeros, no surrounding whitespace, no fraction. A blank line in the middle of the input is invalid, but a final newline is not an extra line, and empty input prints nothing. Any invalid line exits with status 1 and a message on stderr, and nothing at all is printed on stdout, even when earlier lines were valid. Any argument exits with status 2, a message on stderr and nothing on stdout.''',
        readme("roman.js"),
        {"roman.js": r'''const fs = require('node:fs');

if (process.argv.length > 2) {
  process.stderr.write('no arguments accepted\n');
  process.exit(2);
}
const TABLE = [[1000, 'M'], [900, 'CM'], [500, 'D'], [400, 'CD'], [100, 'C'], [90, 'XC'], [50, 'L'],
  [40, 'XL'], [10, 'X'], [9, 'IX'], [5, 'V'], [4, 'IV'], [1, 'I']];
const roman = n => {
  let out = '';
  for (const [value, sym] of TABLE) {
    while (n >= value) {
      out += sym;
      n -= value;
    }
  }
  return out;
};
const data = fs.readFileSync(0, 'utf8');
const lines = data === '' ? [] : data.split('\n');
if (lines.length && lines[lines.length - 1] === '') lines.pop();
const out = [];
for (const line of lines) {
  if (!/^[1-9][0-9]*$/.test(line) || Number(line) > 3999) {
    process.stderr.write('invalid line: ' + JSON.stringify(line) + '\n');
    process.exit(1);
  }
  out.push(roman(Number(line)) + '\n');
}
process.stdout.write(out.join(''));
'''},
        {"roman.js": r'''const fs = require('node:fs');

const TABLE = [[1000, 'M'], [500, 'D'], [100, 'C'], [50, 'L'], [10, 'X'], [5, 'V'], [1, 'I']];
const roman = n => {
  let out = '';
  for (const [value, sym] of TABLE) {
    while (n >= value) {
      out += sym;
      n -= value;
    }
  }
  return out;
};
const lines = fs.readFileSync(0, 'utf8').split('\n').filter(l => l !== '');
process.stdout.write(lines.map(l => roman(Number(l)) + '\n').join(''));
'''},
        jsrun("roman.js", True) + r'''
test('basic', () => {
  assert.deepEqual(run([], '4\n1994\n'), [0, 'IV\nMCMXCIV\n', '']);
});
''',
        jsrun("roman.js", False) + r'''
test('values', () => {
  assert.deepEqual(run([], '1\n9\n14\n40\n90\n400\n3999\n'), [0, 'I\nIX\nXIV\nXL\nXC\nCD\nMMMCMXCIX\n', '']);
  assert.deepEqual(run([], '3888'), [0, 'MMMDCCCLXXXVIII\n', '']);
  assert.deepEqual(run([], ''), [0, '', '']);
});
test('invalid lines print nothing', () => {
  for (const text of ['0\n', '4000\n', '07\n', '+5\n', ' 5\n', '5 \n', '1.5\n', 'x\n', '3\n\n', '3\nfoo\n']) {
    const [code, out, err] = run([], text);
    assert.equal(code, 1, JSON.stringify(text));
    assert.equal(out, '');
    assert.ok(err.length > 0);
  }
});
test('arguments', () => {
  const [code, out, err] = run(['1'], '1\n');
  assert.equal(code, 2);
  assert.equal(out, '');
  assert.ok(err.length > 0);
});
''')
