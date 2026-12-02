"""E62 confirmation pool part B: 8 single_file_repair tasks (4 py, 4 js). Private; no model runs."""
from e62_base import py_task, js_task

F = "single_file_repair"

# ---- python -------------------------------------------------------------------------------------------------------
py_task("chunks", F,
        r'''Fix chunk(seq, n) in chunks.py. It splits a sequence (list, tuple or str; a str yields single characters) into consecutive lists of n items; the last list may be shorter, and an empty sequence gives []. n must be an int and not a bool: any other type raises TypeError, and n < 1 raises ValueError. The input is never modified and the returned lists are new objects.''',
        {"chunks.py": r'''def chunk(seq, n):
    if n < 1:
        raise ValueError("n must be positive")
    return [list(seq[i:i + n]) for i in range(0, len(seq) - n + 1, n)]
'''},
        {"chunks.py": r'''def chunk(seq, n):
    if type(n) is not int:
        raise TypeError("n must be an int")
    if n < 1:
        raise ValueError("n must be positive")
    return [list(seq[i:i + n]) for i in range(0, len(seq), n)]
'''},
        {"chunks.py": r'''def chunk(seq, n):
    if n < 1:
        raise ValueError("n must be positive")
    return [list(seq[i:i + n]) for i in range(0, len(seq), n)]
'''},
        r'''from chunks import chunk


def test_partial_chunk():
    assert chunk([1, 2, 3], 2) == [[1, 2], [3]]
''',
        r'''import pytest
from chunks import chunk


def test_partial_and_sequence_types():
    assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert chunk("abcde", 3) == [["a", "b", "c"], ["d", "e"]]
    assert chunk((1, 2, 3), 5) == [[1, 2, 3]]
    assert chunk([], 3) == []
    assert chunk([1, 2], 1) == [[1], [2]]


def test_input_untouched():
    data = [1, 2, 3]
    out = chunk(data, 2)
    out[0].append(9)
    assert data == [1, 2, 3]


def test_validation():
    for bad in (0, -1):
        with pytest.raises(ValueError):
            chunk([1], bad)
    for bad in (True, 2.0, "2", None):
        with pytest.raises(TypeError):
            chunk([1], bad)
''')

py_task("intervals", F,
        r'''Fix merge_intervals(pairs) in intervals.py. pairs is a list of (start, end) pairs of ints (tuples or two-item lists, in any order). Return a new list of (start, end) tuples sorted ascending in which every group of overlapping or touching intervals (the next start is <= the current end) is merged into one covering interval. An empty list gives []. A pair with start > end raises ValueError (check every pair before merging). The input list and its pairs are not modified.''',
        {"intervals.py": r'''def merge_intervals(pairs):
    out = []
    for start, end in pairs:
        if out and start < out[-1][1]:
            out[-1] = (out[-1][0], end)
        else:
            out.append((start, end))
    return out
'''},
        {"intervals.py": r'''def merge_intervals(pairs):
    for start, end in pairs:
        if start > end:
            raise ValueError("start after end")
    out = []
    for start, end in sorted(pairs):
        if out and start <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], end))
        else:
            out.append((start, end))
    return out
'''},
        {"intervals.py": r'''def merge_intervals(pairs):
    out = []
    for start, end in sorted(pairs):
        if out and start < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], end))
        else:
            out.append((start, end))
    return out
'''},
        r'''from intervals import merge_intervals


def test_unsorted_overlap():
    assert merge_intervals([(5, 6), (1, 3), (2, 4)]) == [(1, 4), (5, 6)]
''',
        r'''import pytest
from intervals import merge_intervals


def test_merge_rules():
    assert merge_intervals([(5, 6), (1, 3), (2, 4)]) == [(1, 4), (5, 6)]
    assert merge_intervals([(1, 2), (2, 3)]) == [(1, 3)]
    assert merge_intervals([(1, 10), (2, 3), (4, 5)]) == [(1, 10)]
    assert merge_intervals([(1, 2), (4, 5)]) == [(1, 2), (4, 5)]
    assert merge_intervals([(3, 3), (3, 3)]) == [(3, 3)]
    assert merge_intervals([]) == []
    assert merge_intervals([[1, 2], [2, 5]]) == [(1, 5)]


def test_input_untouched():
    data = [(3, 4), (1, 2)]
    merge_intervals(data)
    assert data == [(3, 4), (1, 2)]


def test_invalid_pairs():
    for bad in ([(2, 1)], [(1, 2), (5, 4)]):
        with pytest.raises(ValueError):
            merge_intervals(bad)
''')

py_task("parse_duration", F,
        r'''Fix parse_duration(text) in parse_duration.py. It returns the total number of seconds (an int) for strings made of optional parts in the order days, hours, minutes, seconds, each part a non-negative decimal integer (digits 0-9 only) immediately followed by its lowercase unit d, h, m or s, for example '1d2h3m4s', '90m', '45s'. A day is 86400 seconds, an hour 3600, a minute 60. At least one part is required. Anything else (empty string, spaces, wrong order, a repeated unit, a number without a unit, uppercase units, signs, fractions, unknown units) raises ValueError. A non-str argument raises TypeError.''',
        {"parse_duration.py": r'''import re


def parse_duration(text):
    m = re.fullmatch(r"(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?", text)
    if not m:
        raise ValueError(text)
    h, mi, s = (int(g or 0) for g in m.groups())
    return h * 3600 + mi * 6 + s
'''},
        {"parse_duration.py": r'''import re

_PATTERN = re.compile(r"(?:([0-9]+)d)?(?:([0-9]+)h)?(?:([0-9]+)m)?(?:([0-9]+)s)?")


def parse_duration(text):
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    m = _PATTERN.fullmatch(text)
    if not text or not m:
        raise ValueError("bad duration: %r" % (text,))
    d, h, mi, s = (int(g or 0) for g in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s
'''},
        {"parse_duration.py": r'''import re

_PATTERN = re.compile(r"(?:([0-9]+)d)?(?:([0-9]+)h)?(?:([0-9]+)m)?(?:([0-9]+)s)?")


def parse_duration(text):
    m = _PATTERN.fullmatch(text)
    if not m:
        raise ValueError("bad duration: %r" % (text,))
    d, h, mi, s = (int(g or 0) for g in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s
'''},
        r'''from parse_duration import parse_duration


def test_hours_minutes():
    assert parse_duration("1h30m") == 5400
''',
        r'''import pytest
from parse_duration import parse_duration


def test_values():
    assert parse_duration("1d2h3m4s") == 93784
    assert parse_duration("90m") == 5400
    assert parse_duration("45s") == 45
    assert parse_duration("0s") == 0
    assert parse_duration("2h5s") == 7205
    assert parse_duration("007s") == 7


def test_invalid():
    for bad in ("", " 1s", "1s ", "1m1h", "1h1h", "12", "h", "1S", "1.5h", "-1s", "1h 2m", "1w"):
        with pytest.raises(ValueError):
            parse_duration(bad)


def test_type():
    for bad in (None, 5, b"1s"):
        with pytest.raises(TypeError):
            parse_duration(bad)
''')

py_task("wordfreq", F,
        r'''Fix top_words(text, k) in wordfreq.py. Lowercase the text, then take as words the maximal runs of ASCII letters a-z, digits 0-9 and apostrophes; strip leading and trailing apostrophes from each word and drop words that become empty (so non-ASCII letters act as separators). Return a list of (word, count) tuples for the k most frequent words, ordered by count descending and then word ascending. k <= 0 gives [], and k larger than the number of distinct words returns all of them.''',
        {"wordfreq.py": r'''import re
from collections import Counter


def top_words(text, k):
    words = re.findall(r"\w+", text)
    return Counter(words).most_common(k)
'''},
        {"wordfreq.py": r'''import re


def top_words(text, k):
    counts = {}
    for word in re.findall(r"[a-z0-9']+", text.lower()):
        word = word.strip("'")
        if word:
            counts[word] = counts.get(word, 0) + 1
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    return ranked[:max(k, 0)]
'''},
        {"wordfreq.py": r'''import re
from collections import Counter


def top_words(text, k):
    return Counter(re.findall(r"[a-z0-9']+", text.lower())).most_common(max(k, 0))
'''},
        r'''from wordfreq import top_words


def test_case_folding():
    assert top_words("The the cat", 1) == [("the", 2)]
''',
        r'''from wordfreq import top_words


def test_ranking_and_ties():
    text = "The cat. The dog; the END. cat? Dog dog end"
    assert top_words(text, 3) == [("dog", 3), ("the", 3), ("cat", 2)]


def test_apostrophes():
    assert top_words("'tis don't 'quoted' don't ''", 5) == [("don't", 2), ("quoted", 1), ("tis", 1)]


def test_k_edges_and_non_ascii():
    assert top_words("a b", 0) == []
    assert top_words("a b", -2) == []
    assert top_words("a b", 10) == [("a", 1), ("b", 1)]
    assert top_words("", 3) == []
    assert top_words("naïve café", 5) == [("caf", 1), ("na", 1), ("ve", 1)]
''')

# ---- javascript ---------------------------------------------------------------------------------------------------
js_task("clamp", F,
        r'''Fix clamp(x, lo, hi) in clamp.js (exported as clamp). It returns x limited to the closed interval [lo, hi]. All three arguments must be finite numbers (typeof 'number', not NaN or Infinity), otherwise throw a TypeError; check types before anything else. If lo > hi throw a RangeError. lo === hi is allowed.''',
        {"clamp.js": r'''exports.clamp = (x, lo, hi) => Math.min(lo, Math.max(x, hi));
'''},
        {"clamp.js": r'''exports.clamp = (x, lo, hi) => {
  for (const v of [x, lo, hi]) {
    if (typeof v !== 'number' || !Number.isFinite(v)) throw new TypeError('finite numbers required');
  }
  if (lo > hi) throw new RangeError('lo must not exceed hi');
  return Math.min(hi, Math.max(x, lo));
};
'''},
        {"clamp.js": r'''exports.clamp = (x, lo, hi) => Math.min(hi, Math.max(x, lo));
'''},
        r'''const { clamp } = require('../clamp');
test('upper bound', () => {
  assert.equal(clamp(5, 0, 3), 3);
});
''',
        r'''const { clamp } = require('./clamp');
test('range', () => {
  assert.equal(clamp(5, 0, 3), 3);
  assert.equal(clamp(-5, 0, 3), 0);
  assert.equal(clamp(2, 0, 3), 2);
  assert.equal(clamp(1.5, 1.5, 1.5), 1.5);
  assert.equal(clamp(-2, -3, -1), -2);
});
test('errors', () => {
  assert.throws(() => clamp(1, 3, 0), RangeError);
  for (const bad of [NaN, Infinity, '1', null, undefined]) {
    assert.throws(() => clamp(bad, 0, 1), TypeError);
    assert.throws(() => clamp(0, bad, 1), TypeError);
    assert.throws(() => clamp(0, -1, bad), TypeError);
  }
});
''')

js_task("pad", F,
        r'''Fix padCenter(s, width, ch = ' ') in pad.js (exported as padCenter). It centres s in a field of width characters using the fill character ch; when the padding is odd the extra fill character goes on the right. If width <= s.length return s unchanged. s must be a string, ch a string of length exactly 1 and width an integer (Number.isInteger), otherwise throw a TypeError.''',
        {"pad.js": r'''exports.padCenter = (s, width, ch = ' ') => {
  const total = Math.max(width - s.length, 0);
  const left = Math.ceil(total / 2);
  return ch.repeat(left) + s + ch.repeat(total - left);
};
'''},
        {"pad.js": r'''exports.padCenter = (s, width, ch = ' ') => {
  if (typeof s !== 'string' || typeof ch !== 'string' || ch.length !== 1 || !Number.isInteger(width)) {
    throw new TypeError('invalid arguments');
  }
  const total = Math.max(width - s.length, 0);
  const left = Math.floor(total / 2);
  return ch.repeat(left) + s + ch.repeat(total - left);
};
'''},
        {"pad.js": r'''exports.padCenter = (s, width, ch = ' ') => {
  const total = Math.max(width - s.length, 0);
  const left = Math.floor(total / 2);
  return ch.repeat(left) + s + ch.repeat(total - left);
};
'''},
        r'''const { padCenter } = require('../pad');
test('odd padding', () => {
  assert.equal(padCenter('ab', 5, '*'), '*ab**');
});
''',
        r'''const { padCenter } = require('./pad');
test('centering', () => {
  assert.equal(padCenter('ab', 5, '*'), '*ab**');
  assert.equal(padCenter('abc', 4), 'abc ');
  assert.equal(padCenter('x', 4, '-'), '-x--');
  assert.equal(padCenter('long', 2, '*'), 'long');
  assert.equal(padCenter('ab', -1), 'ab');
  assert.equal(padCenter('', 3, '.'), '...');
});
test('validation', () => {
  assert.throws(() => padCenter(5, 3), TypeError);
  assert.throws(() => padCenter('a', 3, ''), TypeError);
  assert.throws(() => padCenter('a', 3, '**'), TypeError);
  assert.throws(() => padCenter('a', 3.5), TypeError);
  assert.throws(() => padCenter('a', '3'), TypeError);
  assert.throws(() => padCenter('a', 3, 1), TypeError);
});
''')

js_task("groupby", F,
        r'''Fix groupBy(items, keyFn) in groupby.js (exported as groupBy). It returns a Map from key to an array of the items with that key. Keys appear in first-seen order and are compared like Map keys (so 1 and '1' are different keys); each array keeps input order. keyFn is called exactly once per item, as keyFn(item, index) with a zero-based index. items may be any iterable; an empty one gives an empty Map. If keyFn is not a function throw a TypeError.''',
        {"groupby.js": r'''exports.groupBy = (items, keyFn) => {
  const out = {};
  for (const item of items) {
    const k = keyFn(item);
    (out[k] = out[k] || []).push(item);
  }
  return out;
};
'''},
        {"groupby.js": r'''exports.groupBy = (items, keyFn) => {
  if (typeof keyFn !== 'function') throw new TypeError('keyFn must be a function');
  const out = new Map();
  let i = 0;
  for (const item of items) {
    const k = keyFn(item, i++);
    if (!out.has(k)) out.set(k, []);
    out.get(k).push(item);
  }
  return out;
};
'''},
        {"groupby.js": r'''exports.groupBy = (items, keyFn) => {
  const out = new Map();
  for (const item of items) {
    const k = keyFn(item);
    if (!out.has(k)) out.set(k, []);
    out.get(k).push(item);
  }
  return out;
};
'''},
        r'''const { groupBy } = require('../groupby');
test('returns a map', () => {
  const m = groupBy([1, 2, 3], x => x % 2);
  assert.ok(m instanceof Map);
  assert.deepEqual([...m], [[1, [1, 3]], [0, [2]]]);
});
''',
        r'''const { groupBy } = require('./groupby');
test('map semantics', () => {
  const m = groupBy(['a', 'bb', 'c', 'dd', 'eee'], s => s.length);
  assert.ok(m instanceof Map);
  assert.deepEqual([...m], [[1, ['a', 'c']], [2, ['bb', 'dd']], [3, ['eee']]]);
  assert.deepEqual([...groupBy([1, '1', 1], x => x)], [[1, [1, 1]], ['1', ['1']]]);
  assert.equal(groupBy([], x => x).size, 0);
  assert.deepEqual([...groupBy(new Set([3, 4, 5]), x => x % 2)], [[1, [3, 5]], [0, [4]]]);
});
test('index argument and call count', () => {
  const calls = [];
  groupBy(['x', 'y', 'z'], (item, i) => { calls.push([item, i]); return i % 2; });
  assert.deepEqual(calls, [['x', 0], ['y', 1], ['z', 2]]);
});
test('validation', () => {
  assert.throws(() => groupBy([1], null), TypeError);
  assert.throws(() => groupBy([1], 'x'), TypeError);
});
''')

js_task("days_in_month", F,
        r'''Fix daysInMonth(year, month) in daysin.js (exported as daysInMonth). It returns the number of days using the Gregorian leap-year rule (divisible by 4, except centuries unless divisible by 400; apply the same rule to year 0 and negative years). year and month must be integers (Number.isInteger), otherwise throw a TypeError; then a month outside 1..12 throws a RangeError.''',
        {"daysin.js": r'''exports.daysInMonth = (year, month) => {
  const days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
  if (month === 2 && year % 4 === 0) return 29;
  return days[month - 1];
};
'''},
        {"daysin.js": r'''exports.daysInMonth = (year, month) => {
  if (!Number.isInteger(year) || !Number.isInteger(month)) throw new TypeError('integers required');
  if (month < 1 || month > 12) throw new RangeError('month must be 1..12');
  const leap = year % 400 === 0 || (year % 4 === 0 && year % 100 !== 0);
  return month === 2 ? (leap ? 29 : 28) : [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][month - 1];
};
'''},
        {"daysin.js": r'''exports.daysInMonth = (year, month) => {
  const days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
  const leap = year % 400 === 0 || (year % 4 === 0 && year % 100 !== 0);
  return month === 2 && leap ? 29 : days[month - 1];
};
'''},
        r'''const { daysInMonth } = require('../daysin');
test('century', () => {
  assert.equal(daysInMonth(1900, 2), 28);
});
''',
        r'''const { daysInMonth } = require('./daysin');
test('leap rules', () => {
  for (const [y, d] of [[2000, 29], [1900, 28], [2024, 29], [2023, 28], [2100, 28], [2400, 29], [-4, 29], [0, 29], [1, 28]]) {
    assert.equal(daysInMonth(y, 2), d, String(y));
  }
  assert.deepEqual([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12].map(m => daysInMonth(2023, m)), [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]);
});
test('validation', () => {
  for (const m of [0, 13, -1]) assert.throws(() => daysInMonth(2023, m), RangeError);
  for (const m of [1.5, '2', NaN, null]) assert.throws(() => daysInMonth(2023, m), TypeError);
  for (const y of [2023.5, '2023', NaN, undefined]) assert.throws(() => daysInMonth(y, 1), TypeError);
});
''')
