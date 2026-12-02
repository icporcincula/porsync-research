"""E62 confirmation pool part C: 8 multi_file_change tasks (4 py, 4 js). Private; no model runs."""
from e62_base import py_task, js_task

F = "multi_file_change"

# ---- python -------------------------------------------------------------------------------------------------------
py_task("money", F,
        r'''Prices are moving from float dollars to integer cents. (1) money.parse_price(text) must return an int number of cents for strings made of digits, optionally followed by '.' and one or two digits ('12.5' -> 1250, '12.50' -> 1250, '0.05' -> 5, '7' -> 700). No sign, spaces, thousands separators, exponent, leading or trailing '.', or three or more decimals: those raise ValueError. (2) render.format_price(cents) takes an int number of cents and returns '$D.CC' with a comma every three digits in the dollars part ('$1,234.56'); negative values give '-$0.05'. (3) cart.cart_total(prices) takes a list of price strings and returns the total in cents as an int (empty list gives 0); an invalid price raises ValueError. Keep each function in its current module.''',
        {"money.py": r'''def parse_price(text):
    return float(text)
''',
         "render.py": r'''def format_price(amount):
    return "${:.2f}".format(amount)
''',
         "cart.py": r'''def cart_total(prices):
    return round(sum(float(p) for p in prices), 2)
'''},
        {"money.py": r'''import re

_PRICE = re.compile(r"([0-9]+)(?:\.([0-9]{1,2}))?")


def parse_price(text):
    m = _PRICE.fullmatch(text)
    if not m:
        raise ValueError("bad price: %r" % (text,))
    return int(m.group(1)) * 100 + int((m.group(2) or "0").ljust(2, "0"))
''',
         "render.py": r'''def format_price(cents):
    sign = "-" if cents < 0 else ""
    dollars, rest = divmod(abs(cents), 100)
    return "%s$%s.%02d" % (sign, format(dollars, ","), rest)
''',
         "cart.py": r'''from money import parse_price


def cart_total(prices):
    return sum(parse_price(p) for p in prices)
'''},
        {"money.py": r'''def parse_price(text):
    return int(round(float(text) * 100))
''',
         "render.py": r'''def format_price(cents):
    sign = "-" if cents < 0 else ""
    dollars, rest = divmod(abs(cents), 100)
    return "%s$%s.%02d" % (sign, format(dollars, ","), rest)
''',
         "cart.py": r'''from money import parse_price


def cart_total(prices):
    return sum(parse_price(p) for p in prices)
'''},
        r'''from cart import cart_total
from money import parse_price
from render import format_price


def test_cents():
    assert parse_price("12.50") == 1250
    assert format_price(123456) == "$1,234.56"
    assert cart_total(["1.10", "2.25"]) == 335
''',
        r'''import pytest
from cart import cart_total
from money import parse_price
from render import format_price


def test_parse():
    assert [parse_price(s) for s in ("12.5", "12.50", "0.05", "7", "0", "0.5", "007.10")] == [1250, 1250, 5, 700, 0, 50, 710]
    for bad in ("1.234", "-1", "+1", "", " 1", "1 ", "1.", "$1", ".5", "1e2", "1,000"):
        with pytest.raises(ValueError):
            parse_price(bad)


def test_format():
    assert format_price(123456) == "$1,234.56"
    assert format_price(5) == "$0.05"
    assert format_price(0) == "$0.00"
    assert format_price(-5) == "-$0.05"
    assert format_price(100000000) == "$1,000,000.00"
    assert format_price(-123456) == "-$1,234.56"


def test_cart():
    assert cart_total([]) == 0
    assert cart_total(["0.10", "0.20"]) == 30
    assert isinstance(cart_total(["1.00"]), int)
    with pytest.raises(ValueError):
        cart_total(["1.00", "bad"])
''')

py_task("levels", F,
        r'''Log levels are changing from numbers to names. (1) levels.parse_level(value) accepts a level name in any letter case ('debug', 'info', 'warn', 'error', and 'warning' as an alias of 'warn') and returns the canonical lowercase name; anything else, including numbers, non-strings, empty strings and names with surrounding spaces, raises ValueError. (2) levels.rank(name) returns 0, 1, 2, 3 for the canonical names debug, info, warn, error; any other value raises ValueError. (3) gate.should_emit(record_level, threshold) is True when the record's level ranks at or above the threshold's; both arguments go through parse_level. (4) render.render(record) takes {'level': str, 'msg': str} and returns '[WARN] msg' style text: the canonical level in uppercase ('warning' shows as WARN), a space, then the message unchanged.''',
        {"levels.py": r'''NUMERIC = (10, 20, 30, 40)


def parse_level(value):
    if value not in NUMERIC:
        raise ValueError(value)
    return value
''',
         "gate.py": r'''from levels import parse_level


def should_emit(record_level, threshold):
    return parse_level(record_level) >= parse_level(threshold)
''',
         "render.py": r'''from levels import parse_level

NAMES = {10: "DEBUG", 20: "INFO", 30: "WARN", 40: "ERROR"}


def render(record):
    return "[%s] %s" % (NAMES[parse_level(record["level"])], record["msg"])
'''},
        {"levels.py": r'''ORDER = ("debug", "info", "warn", "error")
_ALIASES = {"warning": "warn"}


def parse_level(value):
    if not isinstance(value, str):
        raise ValueError("bad level: %r" % (value,))
    name = value.lower()
    name = _ALIASES.get(name, name)
    if name not in ORDER:
        raise ValueError("bad level: %r" % (value,))
    return name


def rank(name):
    if name not in ORDER:
        raise ValueError("bad level: %r" % (name,))
    return ORDER.index(name)
''',
         "gate.py": r'''from levels import parse_level, rank


def should_emit(record_level, threshold):
    return rank(parse_level(record_level)) >= rank(parse_level(threshold))
''',
         "render.py": r'''from levels import parse_level


def render(record):
    return "[%s] %s" % (parse_level(record["level"]).upper(), record["msg"])
'''},
        {"levels.py": r'''ORDER = ("debug", "info", "warn", "error")


def parse_level(value):
    if not isinstance(value, str):
        raise ValueError("bad level: %r" % (value,))
    name = value.lower()
    if name not in ORDER:
        raise ValueError("bad level: %r" % (value,))
    return name


def rank(name):
    if name not in ORDER:
        raise ValueError("bad level: %r" % (name,))
    return ORDER.index(name)
''',
         "gate.py": r'''from levels import parse_level, rank


def should_emit(record_level, threshold):
    return rank(parse_level(record_level)) >= rank(parse_level(threshold))
''',
         "render.py": r'''from levels import parse_level


def render(record):
    return "[%s] %s" % (parse_level(record["level"]).upper(), record["msg"])
'''},
        r'''from gate import should_emit
from levels import parse_level
from render import render


def test_names():
    assert parse_level("INFO") == "info"
    assert should_emit("error", "warn") is True
    assert render({"level": "warn", "msg": "m"}) == "[WARN] m"
''',
        r'''import pytest
from gate import should_emit
from levels import parse_level, rank
from render import render


def test_parse_level():
    assert [parse_level(x) for x in ("debug", "INFO", "Warn", "warning", "WARNING", "error")] == ["debug", "info", "warn", "warn", "warn", "error"]
    for bad in (20, 10, None, "", "fatal", "warnings", b"info", " info"):
        with pytest.raises(ValueError):
            parse_level(bad)


def test_rank():
    assert [rank(n) for n in ("debug", "info", "warn", "error")] == [0, 1, 2, 3]
    for bad in ("INFO", "warning", "x", 1):
        with pytest.raises(ValueError):
            rank(bad)


def test_gate():
    assert should_emit("error", "warn") is True
    assert should_emit("WARNING", "warn") is True
    assert should_emit("info", "WARN") is False
    assert should_emit("debug", "debug") is True
    with pytest.raises(ValueError):
        should_emit(30, "info")


def test_render():
    assert render({"level": "warning", "msg": "disk low"}) == "[WARN] disk low"
    assert render({"level": "Error", "msg": "x [y]"}) == "[ERROR] x [y]"
''')

py_task("config", F,
        r'''Settings come from four layers; precedence from lowest to highest is defaults.DEFAULTS, a file dict, environment variables, a command-line dict. Do not edit defaults.py. (1) env.read_env(environ) returns a dict of overrides built from variables named APP_<KEY> (the key is the remainder lower-cased, so APP_PORT sets 'port') for keys present in DEFAULTS only; other variables, other prefixes (including lower-case 'app_') and unknown keys are ignored. Values are coerced to the type of the default: int via int(); bool where (case-insensitively) '1', 'true', 'yes', 'on' are True and '0', 'false', 'no', 'off' are False; str unchanged. A value that cannot be coerced raises ValueError whose message names the variable (for example APP_PORT). (2) merge.settings(file=None, environ=None, cli=None) returns a new dict that starts from DEFAULTS and applies file, then read_env(environ), then cli, later layers winning. file and cli values are used as given (no coercion) and their extra keys are kept. Never mutate DEFAULTS or the arguments.''',
        {"defaults.py": r'''DEFAULTS = {"port": 8080, "debug": False, "name": "app", "workers": 2}
''',
         "env.py": r'''from defaults import DEFAULTS


def read_env(environ):
    return {k.lower()[4:]: v for k, v in environ.items() if k.startswith("APP_")}
''',
         "merge.py": r'''from defaults import DEFAULTS
from env import read_env


def settings(file=None, environ=None, cli=None):
    out = dict(DEFAULTS)
    out.update(read_env(environ or {}))
    out.update(file or {})
    out.update(cli or {})
    return out
'''},
        {"env.py": r'''from defaults import DEFAULTS

_TRUE = {"1", "true", "yes", "on"}
_FALSE = {"0", "false", "no", "off"}


def _coerce(var, value, default):
    if isinstance(default, bool):
        low = value.lower()
        if low in _TRUE:
            return True
        if low in _FALSE:
            return False
        raise ValueError("%s: not a boolean: %r" % (var, value))
    if isinstance(default, int):
        try:
            return int(value)
        except ValueError:
            raise ValueError("%s: not an integer: %r" % (var, value)) from None
    return value


def read_env(environ):
    out = {}
    for var, value in environ.items():
        if var.startswith("APP_"):
            key = var[4:].lower()
            if key in DEFAULTS:
                out[key] = _coerce(var, value, DEFAULTS[key])
    return out
''',
         "merge.py": r'''from defaults import DEFAULTS
from env import read_env


def settings(file=None, environ=None, cli=None):
    out = dict(DEFAULTS)
    out.update(file or {})
    out.update(read_env(environ or {}))
    out.update(cli or {})
    return out
'''},
        {"env.py": r'''from defaults import DEFAULTS


def read_env(environ):
    return {k[4:].lower(): v for k, v in environ.items() if k.startswith("APP_") and k[4:].lower() in DEFAULTS}
''',
         "merge.py": r'''from defaults import DEFAULTS
from env import read_env


def settings(file=None, environ=None, cli=None):
    out = dict(DEFAULTS)
    out.update(file or {})
    out.update(read_env(environ or {}))
    out.update(cli or {})
    return out
'''},
        r'''from merge import settings


def test_precedence_and_coercion():
    assert settings(environ={"APP_PORT": "9000"})["port"] == 9000
    assert settings(file={"port": 1}, environ={"APP_PORT": "2"})["port"] == 2
    assert settings(file={"port": 1}, environ={"APP_PORT": "2"}, cli={"port": 3})["port"] == 3
''',
        r'''import pytest
from defaults import DEFAULTS
from env import read_env
from merge import settings


def test_read_env():
    got = read_env({"APP_PORT": "9000", "APP_DEBUG": "Yes", "APP_NAME": "x y", "APP_WORKERS": "0",
                    "APP_UNKNOWN": "1", "PORT": "5", "app_port": "7", "HOME": "/h"})
    assert got == {"port": 9000, "debug": True, "name": "x y", "workers": 0}
    for v in ("1", "true", "TRUE", "yes", "on"):
        assert read_env({"APP_DEBUG": v}) == {"debug": True}
    for v in ("0", "false", "No", "OFF"):
        assert read_env({"APP_DEBUG": v}) == {"debug": False}


def test_read_env_errors():
    with pytest.raises(ValueError, match="APP_PORT"):
        read_env({"APP_PORT": "abc"})
    with pytest.raises(ValueError, match="APP_DEBUG"):
        read_env({"APP_DEBUG": "maybe"})
    with pytest.raises(ValueError):
        read_env({"APP_PORT": "1.5"})


def test_precedence_and_purity():
    before = dict(DEFAULTS)
    file, env, cli = {"port": 1, "extra": "f"}, {"APP_PORT": "2", "APP_NAME": "envname"}, {"name": "cli"}
    out = settings(file, env, cli)
    assert out == {"port": 2, "debug": False, "name": "cli", "workers": 2, "extra": "f"}
    assert DEFAULTS == before
    assert file == {"port": 1, "extra": "f"}
    assert env == {"APP_PORT": "2", "APP_NAME": "envname"}
    assert cli == {"name": "cli"}
    assert settings() == DEFAULTS and settings() is not DEFAULTS
    assert settings(file={"workers": 9})["workers"] == 9
''',
        ["defaults.py"])

py_task("inventory", F,
        r'''Inventory records are renamed: the key 'qty' becomes 'quantity' everywhere, and old 'qty' records are not supported (a record lacking 'quantity' raises KeyError wherever the quantity is read). store.make_item(name, quantity) returns {'name': name, 'quantity': quantity}. store.add_stock(item, amount) returns a new item (the argument is not modified) with the quantity increased by amount, and raises ValueError if the new quantity would be negative. restock.needs_restock(items, minimum) returns the sorted names of items whose quantity is below minimum. report.report(items) returns one line 'name: quantity' per item in input order joined by LF with no trailing newline, or 'no items' for an empty list.''',
        {"store.py": r'''def make_item(name, qty):
    return {"name": name, "qty": qty}


def add_stock(item, amount):
    return {"name": item["name"], "qty": item["qty"] + amount}
''',
         "restock.py": r'''def needs_restock(items, minimum):
    return sorted(i["name"] for i in items if i["qty"] < minimum)
''',
         "report.py": r'''def report(items):
    return "\n".join("%s: %d" % (i["name"], i["qty"]) for i in items)
'''},
        {"store.py": r'''def make_item(name, quantity):
    return {"name": name, "quantity": quantity}


def add_stock(item, amount):
    quantity = item["quantity"] + amount
    if quantity < 0:
        raise ValueError("quantity would be negative")
    return {"name": item["name"], "quantity": quantity}
''',
         "restock.py": r'''def needs_restock(items, minimum):
    return sorted(i["name"] for i in items if i["quantity"] < minimum)
''',
         "report.py": r'''def report(items):
    if not items:
        return "no items"
    return "\n".join("%s: %d" % (i["name"], i["quantity"]) for i in items)
'''},
        {"store.py": r'''def make_item(name, quantity):
    return {"name": name, "quantity": quantity}


def add_stock(item, amount):
    quantity = item["quantity"] + amount
    if quantity < 0:
        raise ValueError("quantity would be negative")
    return {"name": item["name"], "quantity": quantity}
''',
         "restock.py": r'''def needs_restock(items, minimum):
    return sorted(i["name"] for i in items if i["quantity"] < minimum)
''',
         "report.py": r'''def report(items):
    return "\n".join("%s: %d" % (i["name"], i["qty"]) for i in items)
'''},
        r'''from report import report
from restock import needs_restock
from store import make_item


def test_quantity_key():
    assert make_item("a", 3) == {"name": "a", "quantity": 3}
    assert report([make_item("a", 3)]) == "a: 3"
    assert needs_restock([make_item("a", 1), make_item("b", 9)], 5) == ["a"]
''',
        r'''import pytest
from report import report
from restock import needs_restock
from store import add_stock, make_item


def test_store():
    assert make_item("bolt", 4) == {"name": "bolt", "quantity": 4}
    a = make_item("nut", 2)
    b = add_stock(a, 3)
    assert b == {"name": "nut", "quantity": 5} and a["quantity"] == 2
    assert add_stock(a, -2)["quantity"] == 0
    with pytest.raises(ValueError):
        add_stock(a, -3)
    with pytest.raises(KeyError):
        add_stock({"name": "x", "qty": 1}, 1)


def test_restock():
    items = [make_item("c", 1), make_item("a", 0), make_item("b", 5), make_item("d", 3)]
    assert needs_restock(items, 3) == ["a", "c"]
    assert needs_restock(items, 0) == []
    with pytest.raises(KeyError):
        needs_restock([{"name": "x", "qty": 1}], 3)


def test_report():
    assert report([make_item("a", 1), make_item("b", 22)]) == "a: 1\nb: 22"
    assert report([]) == "no items"
    with pytest.raises(KeyError):
        report([{"name": "x", "qty": 1}])
''')

# ---- javascript ---------------------------------------------------------------------------------------------------
js_task("ranges", F,
        r'''Integer ranges change from closed [start, end] to half-open [start, end). (1) range.makeRange(start, end) requires integers (Number.isInteger) else TypeError, and end > start else RangeError (empty ranges are no longer allowed); it returns {start, end}. (2) range.length(r) is end - start, and range.contains(r, n) is true when start <= n < end. (3) overlap.overlaps(a, b) is true when the two half-open ranges share at least one integer, so [0,5) and [5,9) do not overlap. (4) describe.describe(r) returns '[start, end)' text such as '[3, 7)'. Keep each function in its current module.''',
        {"range.js": r'''exports.makeRange = (start, end) => {
  if (end < start) throw new RangeError('end before start');
  return { start, end };
};
exports.length = r => r.end - r.start + 1;
''',
         "overlap.js": r'''exports.overlaps = (a, b) => a.start <= b.end && b.start <= a.end;
''',
         "describe.js": r'''exports.describe = r => `${r.start}..${r.end}`;
'''},
        {"range.js": r'''exports.makeRange = (start, end) => {
  if (!Number.isInteger(start) || !Number.isInteger(end)) throw new TypeError('integers required');
  if (end <= start) throw new RangeError('end must be after start');
  return { start, end };
};
exports.length = r => r.end - r.start;
exports.contains = (r, n) => r.start <= n && n < r.end;
''',
         "overlap.js": r'''exports.overlaps = (a, b) => a.start < b.end && b.start < a.end;
''',
         "describe.js": r'''exports.describe = r => `[${r.start}, ${r.end})`;
'''},
        {"range.js": r'''exports.makeRange = (start, end) => {
  if (!Number.isInteger(start) || !Number.isInteger(end)) throw new TypeError('integers required');
  if (end <= start) throw new RangeError('end must be after start');
  return { start, end };
};
exports.length = r => r.end - r.start;
exports.contains = (r, n) => r.start <= n && n < r.end;
''',
         "overlap.js": r'''exports.overlaps = (a, b) => a.start <= b.end && b.start <= a.end;
''',
         "describe.js": r'''exports.describe = r => `[${r.start}, ${r.end})`;
'''},
        r'''const { makeRange, length } = require('../range');
const { overlaps } = require('../overlap');
const { describe } = require('../describe');
test('half open', () => {
  assert.equal(overlaps(makeRange(0, 5), makeRange(5, 9)), false);
  assert.equal(length(makeRange(2, 5)), 3);
  assert.equal(describe(makeRange(3, 7)), '[3, 7)');
});
''',
        r'''const { makeRange, length, contains } = require('./range');
const { overlaps } = require('./overlap');
const { describe } = require('./describe');
test('make', () => {
  assert.deepEqual(makeRange(2, 5), { start: 2, end: 5 });
  assert.throws(() => makeRange(3, 3), RangeError);
  assert.throws(() => makeRange(4, 3), RangeError);
  for (const bad of [[1.5, 3], [1, '3'], [NaN, 2], [null, 2], ['1', 2]]) assert.throws(() => makeRange(...bad), TypeError);
});
test('length and contains', () => {
  const r = makeRange(2, 5);
  assert.equal(length(r), 3);
  assert.deepEqual([1, 2, 4, 5].map(n => contains(r, n)), [false, true, true, false]);
});
test('overlaps', () => {
  const R = makeRange;
  assert.equal(overlaps(R(0, 5), R(5, 9)), false);
  assert.equal(overlaps(R(5, 9), R(0, 5)), false);
  assert.equal(overlaps(R(0, 5), R(4, 9)), true);
  assert.equal(overlaps(R(0, 10), R(3, 4)), true);
  assert.equal(overlaps(R(3, 4), R(3, 4)), true);
  assert.equal(overlaps(R(0, 2), R(5, 6)), false);
});
test('describe', () => {
  assert.equal(describe(makeRange(3, 7)), '[3, 7)');
  assert.equal(describe(makeRange(-2, 0)), '[-2, 0)');
});
''')

js_task("cache", F,
        r'''Add key normalisation and hit statistics to the cache. (1) key.normalizeKey(key) returns String(key).trim().toLowerCase(); null or undefined throw a TypeError. (2) cache.createCache() returns an object with set, get, has, size and stats. Keys go through normalizeKey, so ' Foo ' and 'foo' are the same entry. get(key) returns the stored value (undefined when absent) and counts one hit when the key is present, even if the stored value is undefined, or one miss when it is absent; has(key) returns a boolean and counts nothing; size() is the number of entries; stats() returns summarize(hits, misses). A null or undefined key throws a TypeError from every method that takes a key. (3) stats.summarize(hits, misses) returns {hits, misses, rate} where rate is hits / (hits + misses) rounded with Math.round(x * 10000) / 10000, or null when there were no lookups.''',
        {"key.js": r'''exports.normalizeKey = k => String(k);
''',
         "cache.js": r'''const { normalizeKey } = require('./key');
const { summarize } = require('./stats');

exports.createCache = () => {
  const data = new Map();
  return {
    set(key, value) { data.set(normalizeKey(key), value); },
    get(key) { return data.get(normalizeKey(key)); },
    size() { return data.size; },
    stats() { return summarize(0, 0); },
  };
};
''',
         "stats.js": r'''exports.summarize = (hits, misses) => ({ hits, misses, rate: hits / (hits + misses) });
'''},
        {"key.js": r'''exports.normalizeKey = key => {
  if (key === null || key === undefined) throw new TypeError('key required');
  return String(key).trim().toLowerCase();
};
''',
         "cache.js": r'''const { normalizeKey } = require('./key');
const { summarize } = require('./stats');

exports.createCache = () => {
  const data = new Map();
  let hits = 0;
  let misses = 0;
  return {
    set(key, value) { data.set(normalizeKey(key), value); },
    get(key) {
      const k = normalizeKey(key);
      if (data.has(k)) {
        hits += 1;
        return data.get(k);
      }
      misses += 1;
      return undefined;
    },
    has(key) { return data.has(normalizeKey(key)); },
    size() { return data.size; },
    stats() { return summarize(hits, misses); },
  };
};
''',
         "stats.js": r'''exports.summarize = (hits, misses) => {
  const total = hits + misses;
  return { hits, misses, rate: total === 0 ? null : Math.round((hits / total) * 10000) / 10000 };
};
'''},
        {"key.js": r'''exports.normalizeKey = key => {
  if (key === null || key === undefined) throw new TypeError('key required');
  return String(key).trim().toLowerCase();
};
''',
         "cache.js": r'''const { normalizeKey } = require('./key');
const { summarize } = require('./stats');

exports.createCache = () => {
  const data = new Map();
  let hits = 0;
  let misses = 0;
  return {
    set(key, value) { data.set(normalizeKey(key), value); },
    get(key) {
      const k = normalizeKey(key);
      if (data.has(k)) {
        hits += 1;
        return data.get(k);
      }
      misses += 1;
      return undefined;
    },
    has(key) { return data.has(normalizeKey(key)); },
    size() { return data.size; },
    stats() { return summarize(hits, misses); },
  };
};
''',
         "stats.js": r'''exports.summarize = (hits, misses) => ({ hits, misses, rate: hits / (hits + misses) });
'''},
        r'''const { createCache } = require('../cache');
const { summarize } = require('../stats');
test('normalised keys and stats', () => {
  const c = createCache();
  c.set(' Foo ', 'x');
  assert.equal(c.get('foo'), 'x');
  assert.deepEqual(c.stats(), { hits: 1, misses: 0, rate: 1 });
  assert.deepEqual(summarize(0, 0), { hits: 0, misses: 0, rate: null });
});
''',
        r'''const { normalizeKey } = require('./key');
const { createCache } = require('./cache');
const { summarize } = require('./stats');
test('normalize', () => {
  assert.equal(normalizeKey('  FoO '), 'foo');
  assert.equal(normalizeKey(12), '12');
  assert.throws(() => normalizeKey(null), TypeError);
  assert.throws(() => normalizeKey(undefined), TypeError);
});
test('summarize', () => {
  assert.deepEqual(summarize(0, 0), { hits: 0, misses: 0, rate: null });
  assert.deepEqual(summarize(1, 2), { hits: 1, misses: 2, rate: 0.3333 });
  assert.deepEqual(summarize(2, 1), { hits: 2, misses: 1, rate: 0.6667 });
  assert.deepEqual(summarize(0, 4), { hits: 0, misses: 4, rate: 0 });
});
test('cache', () => {
  const c = createCache();
  c.set(' Foo ', 1);
  c.set('FOO', 2);
  c.set('bar', undefined);
  assert.equal(c.size(), 2);
  assert.equal(c.get('foo'), 2);
  assert.equal(c.get('BAR'), undefined);
  assert.equal(c.get('baz'), undefined);
  assert.equal(c.has('foo'), true);
  assert.equal(c.has('nope'), false);
  assert.deepEqual(c.stats(), { hits: 2, misses: 1, rate: 0.6667 });
  assert.throws(() => c.get(null), TypeError);
  assert.throws(() => c.set(undefined, 1), TypeError);
  assert.throws(() => c.has(null), TypeError);
});
''')

js_task("results", F,
        r'''Error handling moves from exceptions to Result objects. (1) result.js keeps ok(value) and err(error) and adds isOk(r) (true only for an ok result) and unwrapOr(r, fallback) (the value of an ok result, otherwise the fallback, even if the ok value is falsy). (2) parse.parseCount(s) never throws: for a string matching /^[0-9]+$/ it returns ok(Number(s)); any other string returns err(`invalid: ${s}`); a non-string returns err('not a string'). (3) run.runAll(inputs) maps parseCount over an array and returns {values, errors}: values holds the ok values in input order, errors holds {index, error} for each failure in input order. Existing exports of result.js must keep working.''',
        {"result.js": r'''exports.ok = value => ({ ok: true, value });
exports.err = error => ({ ok: false, error });
''',
         "parse.js": r'''exports.parseCount = s => {
  const n = Number(s);
  if (!Number.isInteger(n)) throw new Error(`invalid: ${s}`);
  return n;
};
''',
         "run.js": r'''const { parseCount } = require('./parse');

exports.runAll = inputs => inputs.map(parseCount);
'''},
        {"result.js": r'''exports.ok = value => ({ ok: true, value });
exports.err = error => ({ ok: false, error });
exports.isOk = r => r.ok === true;
exports.unwrapOr = (r, fallback) => (r.ok === true ? r.value : fallback);
''',
         "parse.js": r'''const { ok, err } = require('./result');

exports.parseCount = s => {
  if (typeof s !== 'string') return err('not a string');
  return /^[0-9]+$/.test(s) ? ok(Number(s)) : err(`invalid: ${s}`);
};
''',
         "run.js": r'''const { parseCount } = require('./parse');

exports.runAll = inputs => {
  const values = [];
  const errors = [];
  inputs.forEach((input, index) => {
    const r = parseCount(input);
    if (r.ok) values.push(r.value);
    else errors.push({ index, error: r.error });
  });
  return { values, errors };
};
'''},
        {"result.js": r'''exports.ok = value => ({ ok: true, value });
exports.err = error => ({ ok: false, error });
exports.isOk = r => r.ok === true;
exports.unwrapOr = (r, fallback) => (r.ok === true ? r.value : fallback);
''',
         "parse.js": r'''const { ok, err } = require('./result');

exports.parseCount = s => {
  if (typeof s !== 'string') return err('not a string');
  const n = Number(s);
  return Number.isInteger(n) ? ok(n) : err(`invalid: ${s}`);
};
''',
         "run.js": r'''const { parseCount } = require('./parse');

exports.runAll = inputs => {
  const values = [];
  const errors = [];
  inputs.forEach((input, index) => {
    const r = parseCount(input);
    if (r.ok) values.push(r.value);
    else errors.push({ index, error: r.error });
  });
  return { values, errors };
};
'''},
        r'''const { ok, err, isOk } = require('../result');
const { parseCount } = require('../parse');
const { runAll } = require('../run');
test('results', () => {
  assert.deepEqual(parseCount('12'), ok(12));
  assert.deepEqual(parseCount('x'), err('invalid: x'));
  assert.equal(isOk(ok(1)), true);
  assert.deepEqual(runAll(['1', 'x']), { values: [1], errors: [{ index: 1, error: 'invalid: x' }] });
});
''',
        r'''const { ok, err, isOk, unwrapOr } = require('./result');
const { parseCount } = require('./parse');
const { runAll } = require('./run');
test('result helpers', () => {
  assert.deepEqual(ok(3), { ok: true, value: 3 });
  assert.deepEqual(err('x'), { ok: false, error: 'x' });
  assert.equal(isOk(ok(0)), true);
  assert.equal(isOk(err('e')), false);
  assert.equal(unwrapOr(ok(0), 9), 0);
  assert.equal(unwrapOr(err('e'), 9), 9);
});
test('parseCount', () => {
  assert.deepEqual(parseCount('42'), ok(42));
  assert.deepEqual(parseCount('007'), ok(7));
  assert.deepEqual(parseCount('0'), ok(0));
  for (const s of ['-3', ' 4', '4 ', '1e3', '1.5', '', 'abc', '0x10']) assert.deepEqual(parseCount(s), err(`invalid: ${s}`));
  for (const x of [4, null, undefined, {}]) assert.deepEqual(parseCount(x), err('not a string'));
});
test('runAll', () => {
  assert.deepEqual(runAll(['1', 'x', '3', '-4']), { values: [1, 3], errors: [{ index: 1, error: 'invalid: x' }, { index: 3, error: 'invalid: -4' }] });
  assert.deepEqual(runAll([]), { values: [], errors: [] });
});
''')

js_task("semver", F,
        r'''Add pre-release support to the version helpers. (1) semver.parse(s) accepts MAJOR.MINOR.PATCH with an optional -PRERELEASE suffix. Each of the three numbers matches 0|[1-9][0-9]*; the pre-release is one or more dot-separated identifiers of [0-9A-Za-z-], where a purely numeric identifier has no leading zeros ('1.2.3-beta.1', '1.0.0-rc.10'). It returns {major, minor, patch, pre}, with pre an array (empty for a release) in which numeric identifiers are numbers and the others strings. Anything else (a leading 'v', build metadata such as '+x', empty parts, a non-string) throws a TypeError. (2) compare.compare(a, b) takes two parsed versions and returns a negative, zero or positive number: major, minor and patch first; then a version with a pre-release is lower than the same version without one; two pre-releases compare identifier by identifier, numeric identifiers numerically, numeric lower than non-numeric, non-numeric in ASCII order, and when all shared identifiers are equal the shorter list is lower. (3) sort.sortVersions(list) returns a new array of the original strings in ascending order, leaving the input unchanged; any invalid entry throws a TypeError, even in a one-element list.''',
        {"semver.js": r'''exports.parse = s => {
  const [major, minor, patch] = s.split('.').map(Number);
  return { major, minor, patch };
};
''',
         "compare.js": r'''exports.compare = (a, b) => (a.major - b.major) || (a.minor - b.minor) || (a.patch - b.patch);
''',
         "sort.js": r'''const { parse } = require('./semver');
const { compare } = require('./compare');

exports.sortVersions = list => list.slice().sort((x, y) => compare(parse(x), parse(y)));
'''},
        {"semver.js": r'''const NUM = '(0|[1-9][0-9]*)';
const RE = new RegExp(`^${NUM}\\.${NUM}\\.${NUM}(?:-([0-9A-Za-z-]+(?:\\.[0-9A-Za-z-]+)*))?$`);

exports.parse = s => {
  if (typeof s !== 'string') throw new TypeError('version must be a string');
  const m = RE.exec(s);
  if (!m) throw new TypeError(`invalid version: ${s}`);
  const pre = m[4] === undefined ? [] : m[4].split('.').map(id => {
    if (/^[0-9]+$/.test(id)) {
      if (id.length > 1 && id[0] === '0') throw new TypeError(`invalid version: ${s}`);
      return Number(id);
    }
    return id;
  });
  return { major: Number(m[1]), minor: Number(m[2]), patch: Number(m[3]), pre };
};
''',
         "compare.js": r'''const cmpId = (x, y) => {
  const nx = typeof x === 'number';
  const ny = typeof y === 'number';
  if (nx && ny) return x - y;
  if (nx) return -1;
  if (ny) return 1;
  return x < y ? -1 : x > y ? 1 : 0;
};

exports.compare = (a, b) => {
  const d = (a.major - b.major) || (a.minor - b.minor) || (a.patch - b.patch);
  if (d) return d;
  if (a.pre.length === 0 && b.pre.length === 0) return 0;
  if (a.pre.length === 0) return 1;
  if (b.pre.length === 0) return -1;
  for (let i = 0; i < Math.min(a.pre.length, b.pre.length); i += 1) {
    const c = cmpId(a.pre[i], b.pre[i]);
    if (c) return c;
  }
  return a.pre.length - b.pre.length;
};
''',
         "sort.js": r'''const { parse } = require('./semver');
const { compare } = require('./compare');

exports.sortVersions = list => list
  .map(s => ({ s, v: parse(s) }))
  .sort((x, y) => compare(x.v, y.v))
  .map(x => x.s);
'''},
        {"semver.js": r'''const NUM = '(0|[1-9][0-9]*)';
const RE = new RegExp(`^${NUM}\\.${NUM}\\.${NUM}(?:-([0-9A-Za-z-]+(?:\\.[0-9A-Za-z-]+)*))?$`);

exports.parse = s => {
  if (typeof s !== 'string') throw new TypeError('version must be a string');
  const m = RE.exec(s);
  if (!m) throw new TypeError(`invalid version: ${s}`);
  const pre = m[4] === undefined ? [] : m[4].split('.').map(id => (/^[0-9]+$/.test(id) ? Number(id) : id));
  return { major: Number(m[1]), minor: Number(m[2]), patch: Number(m[3]), pre };
};
''',
         "compare.js": r'''exports.compare = (a, b) => (a.major - b.major) || (a.minor - b.minor) || (a.patch - b.patch);
''',
         "sort.js": r'''const { parse } = require('./semver');
const { compare } = require('./compare');

exports.sortVersions = list => list.slice().sort((x, y) => compare(parse(x), parse(y)));
'''},
        r'''const { parse } = require('../semver');
const { compare } = require('../compare');
const { sortVersions } = require('../sort');
test('pre-release', () => {
  assert.deepEqual(parse('1.2.3-beta.1').pre, ['beta', 1]);
  assert.ok(compare(parse('1.0.0-alpha'), parse('1.0.0')) < 0);
  assert.deepEqual(sortVersions(['1.0.0', '1.0.0-rc.1', '0.9.0']), ['0.9.0', '1.0.0-rc.1', '1.0.0']);
});
''',
        r'''const { parse } = require('./semver');
const { compare } = require('./compare');
const { sortVersions } = require('./sort');
test('parse', () => {
  assert.deepEqual(parse('1.2.3'), { major: 1, minor: 2, patch: 3, pre: [] });
  assert.deepEqual(parse('1.2.3-beta.1'), { major: 1, minor: 2, patch: 3, pre: ['beta', 1] });
  assert.deepEqual(parse('0.0.0-rc-1.x.10'), { major: 0, minor: 0, patch: 0, pre: ['rc-1', 'x', 10] });
  for (const s of ['v1.2.3', '1.2', '1.2.3.4', '01.2.3', '1.2.3+b', '1.2.3-', '1.2.3-a..b', '1.2.3-01', '1.2.3-a_b', '', ' 1.2.3', 5, null]) {
    assert.throws(() => parse(s), TypeError, String(s));
  }
});
const c = (a, b) => Math.sign(compare(parse(a), parse(b)));
test('compare', () => {
  assert.equal(c('1.0.0', '2.0.0'), -1);
  assert.equal(c('1.10.0', '1.9.0'), 1);
  assert.equal(c('1.2.3', '1.2.3'), 0);
  assert.equal(c('1.0.0-alpha', '1.0.0'), -1);
  assert.equal(c('1.0.0', '1.0.0-rc.1'), 1);
  assert.equal(c('1.0.0-alpha', '1.0.0-alpha.1'), -1);
  assert.equal(c('1.0.0-alpha.1', '1.0.0-alpha.beta'), -1);
  assert.equal(c('1.0.0-beta.2', '1.0.0-beta.11'), -1);
  assert.equal(c('1.0.0-beta', '1.0.0-alpha'), 1);
  assert.equal(c('1.0.0-rc.1', '1.0.0-rc.1'), 0);
  assert.equal(c('1.0.0-1', '1.0.0-a'), -1);
  assert.equal(c('1.0.0-B', '1.0.0-a'), -1);
});
test('sort', () => {
  const input = ['1.0.0', '1.0.0-beta.11', '1.0.0-beta.2', '1.0.0-alpha', '0.9.9', '1.0.0-alpha.1', '1.0.0-rc.1', '1.10.0', '1.2.0'];
  const copy = input.slice();
  assert.deepEqual(sortVersions(input), ['0.9.9', '1.0.0-alpha', '1.0.0-alpha.1', '1.0.0-beta.2', '1.0.0-beta.11', '1.0.0-rc.1', '1.0.0', '1.2.0', '1.10.0']);
  assert.deepEqual(input, copy);
  assert.deepEqual(sortVersions([]), []);
  assert.throws(() => sortVersions(['bad']), TypeError);
  assert.throws(() => sortVersions(['1.0.0', 'x']), TypeError);
});
''')
